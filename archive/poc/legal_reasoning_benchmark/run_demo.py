"""
Script chạy thực nghiệm đối chứng tự động cho toàn bộ 5 cấu hình Baseline (B0 -> B4).
Tự động lưu toàn bộ kết quả chi tiết, bảng chỉ số tổng hợp và bản ghi QA ra 3 tệp CSV.
Hỗ trợ cả chế độ Live (gọi Gemini API) và Replay (tái hiện nhanh từ dữ liệu đối chứng).
"""

import os
import sys
import json
import csv
import argparse
from typing import List, Dict, Any

from configs.config import (
    CORPUS_PATH,
    CASES_PATH,
    DETAILED_RESULTS_CSV,
    SUMMARY_METRICS_CSV,
    QA_RECORDS_CSV,
    DEFAULT_MODEL_NAME,
    DEFAULT_TEMPERATURE
)
from src.core.llm_client import UnifiedLLMClient
from src.core.retriever import SimpleHybridRetriever
from src.core.legal_store import StructuredLegalStore
from src.models.schemas import LegalTestCase, PipelineOutput
from src.baselines.b0_direct_llm import DirectLLMPipeline
from src.baselines.b1_naive_rag import NaiveRAGPipeline
from src.baselines.b2_multi_agent import MultiAgentDebatePipeline
from src.baselines.b3_critic import CriticPipeline
from src.baselines.b4_proposed import ProposedFrameworkPipeline
from src.evaluation.evaluator import MultiLevelEvaluator
from src.evaluation.grounded_judge import GroundedLegalJudge


def load_test_cases(file_path: str) -> List[LegalTestCase]:
    """
    Đọc và chuẩn hóa danh sách các ca kiểm thử từ tệp JSON.
    """
    with open(file_path, "r", encoding="utf-8") as file:
        data = json.load(file)
    return [LegalTestCase(**item) for item in data]


def load_replay_cache(qa_csv_path: str) -> Dict[str, Dict[str, Any]]:
    """
    Nạp dữ liệu phản hồi đã lưu từ benchmark_qa_records.csv phục vụ chế độ replay.
    """
    cache = {}
    if os.path.exists(qa_csv_path):
        try:
            with open(qa_csv_path, "r", encoding="utf-8-sig") as f:
                reader = csv.DictReader(f)
                for r in reader:
                    pipe = r.get("pipeline", "").strip()
                    cid = r.get("case_id", "").strip()
                    if pipe and cid:
                        key = f"{pipe}#{cid}"
                        cache[key] = r
        except Exception as e:
            print(f"[WARN] Failed to load replay cache: {e}")
    return cache


def load_judge_cache(judge_csv_path: str = "judge_evaluation_results.csv") -> Dict[str, Dict[str, Any]]:
    """
    Nạp kết quả thẩm định đã lưu từ judge_evaluation_results.csv để tái hiện siêu tốc.
    """
    cache = {}
    if os.path.exists(judge_csv_path):
        try:
            with open(judge_csv_path, "r", encoding="utf-8-sig") as f:
                reader = csv.DictReader(f)
                for r in reader:
                    pipe = r.get("pipeline", "").strip()
                    cid = r.get("case_id", "").strip()
                    if pipe and cid:
                        key = f"{pipe}#{cid}"
                        cache[key] = {
                            "faithfulness_score": float(r.get("faithfulness_score", 1.0)),
                            "relevance_score": float(r.get("relevance_score", 1.0)),
                            "soundness_score": float(r.get("soundness_score", 1.0)),
                            "overall_verdict": r.get("overall_verdict", "N/A"),
                            "judge_summary": r.get("judge_summary", "")
                        }
        except Exception as e:
            print(f"[WARN] Failed to load judge cache: {e}")
    return cache


def main() -> None:
    """
    Hàm thực thi chính của luồng thực nghiệm đối chứng.
    """
    parser = argparse.ArgumentParser(description="Unified Legal Reasoning Benchmark & Grounded Judge Runner")
    parser.add_argument(
        "--mode",
        choices=["live", "replay"],
        default="replay",
        help="Chế độ thực thi: 'live' (gọi Gemini API) hoặc 'replay' (tái hiện từ QA records đối chứng)"
    )
    parser.add_argument(
        "--backend",
        choices=["gemini", "local", "replay"],
        default=None,
        help="Backend cho UnifiedLLMClient"
    )
    parser.add_argument(
        "--model",
        default=DEFAULT_MODEL_NAME,
        help="Tên mô hình (mặc định gemini-3.1-flash-lite)"
    )
    parser.add_argument(
        "--skip-judge",
        action="store_true",
        help="Bỏ qua tầng Thẩm định viên Pháp lý (Grounded Legal Judge) nếu chỉ muốn đo trích dẫn nhanh"
    )
    parser.add_argument(
        "--cases",
        type=str,
        default=None,
        help="Lọc danh sách case cần chạy (ví dụ: 'C5,D2,A1,B4'), mặc định chạy toàn bộ 20 case"
    )
    args = parser.parse_args()

    # Xác định backend
    backend = args.backend or ("replay" if args.mode == "replay" else "gemini")

    print(f"[INFO] Initializing Unified Experimental Pipeline (Mode: {args.mode.upper()}, Backend: {backend.upper()})...")

    if not os.path.exists(CORPUS_PATH) or not os.path.exists(CASES_PATH):
        print(f"[ERROR] Required data files not found: {CORPUS_PATH} or {CASES_PATH}")
        sys.exit(1)

    # Nạp kho luật cơ sở và mở rộng
    extended_corpus_path = "data/corpus_extended.json" if os.path.exists("data/corpus_extended.json") else CORPUS_PATH
    retriever = SimpleHybridRetriever(corpus_path=CORPUS_PATH, top_k=3)
    legal_store = StructuredLegalStore(corpus_path=CORPUS_PATH)
    extended_store = StructuredLegalStore(corpus_path=extended_corpus_path)

    # Khởi tạo LLM Client chính
    llm_client = UnifiedLLMClient(
        backend=backend,
        model_name=args.model,
        temperature=DEFAULT_TEMPERATURE
    )

    # Khởi tạo Thẩm định viên Pháp lý Căn cứ Bằng chứng (Grounded Legal Judge)
    judge = None
    if not args.skip_judge:
        judge_llm = UnifiedLLMClient(
            backend="gemini" if args.mode == "live" else backend,
            model_name=args.model,
            temperature=0.0
        )
        judge = GroundedLegalJudge(llm_client=judge_llm, legal_store=extended_store)

    judge_cache = load_judge_cache()
    evaluator = MultiLevelEvaluator(
        valid_articles=set(extended_store.valid_article_numbers),
        judge=judge,
        judge_cache=judge_cache
    )

    raw_test_cases = load_test_cases(CASES_PATH)
    if args.cases:
        filter_ids = set(c.strip() for c in args.cases.split(",") if c.strip())
        test_cases = [c for c in raw_test_cases if c.id in filter_ids]
    else:
        test_cases = raw_test_cases
    print(f"[INFO] Successfully loaded {len(test_cases)} test cases.")

    # Replay Cache nếu ở chế độ replay
    replay_data = load_replay_cache(QA_RECORDS_CSV) if args.mode == "replay" else {}
    if args.mode == "replay" and not replay_data:
        print(f"[WARN] {QA_RECORDS_CSV} not found or empty. Switching to live mode.")
        args.mode = "live"
        backend = "gemini"

    # Khởi tạo 5 Pipeline đối chứng
    pipelines = [
        DirectLLMPipeline(llm_client=llm_client),
        NaiveRAGPipeline(llm_client=llm_client, retriever=retriever),
        MultiAgentDebatePipeline(llm_client=llm_client, retriever=retriever, num_rounds=2),
        CriticPipeline(llm_client=llm_client, retriever=retriever, legal_store=legal_store),
        ProposedFrameworkPipeline(llm_client=llm_client, retriever=retriever, legal_store=legal_store)
    ]

    all_detailed_records: List[Dict[str, Any]] = []
    summary_table: List[Dict[str, Any]] = []

    # Chạy lần lượt từng pipeline trong cùng một luồng hợp nhất
    for pipeline in pipelines:
        print(f"\n{'#'*35} EXECUTING {pipeline.name} {'#'*35}")
        pipeline_eval_results = []

        for case in test_cases:
            if args.mode == "replay":
                cache_key = f"{pipeline.name}#{case.id}"
                cached = replay_data.get(cache_key)
                if cached:
                    cits = [c.strip() for c in cached.get("citations", "").split(";") if c.strip()]
                    is_abs = cached.get("is_abstained", "False").lower() == "true"
                    output = PipelineOutput(
                        case_id=case.id,
                        pipeline_name=pipeline.name,
                        raw_answer=cached.get("answer", ""),
                        extracted_citations=cits,
                        is_abstained=is_abs,
                        retrieved_contexts=[],
                        execution_trace={
                            "agent_outputs": cached.get("agent_outputs", "N/A"),
                            "retrieved": cached.get("retrieved", "N/A")
                        }
                    )
                else:
                    output = pipeline.run(test_case=case)
            else:
                output = pipeline.run(test_case=case)

            eval_res = evaluator.evaluate_case(test_case=case, output=output)
            pipeline_eval_results.append(eval_res)
            all_detailed_records.append(eval_res)

        # Tổng hợp chỉ số cho từng pipeline
        aggregated = evaluator.aggregate_metrics(pipeline_eval_results)
        summary_table.append({
            "Pipeline": pipeline.name,
            "Total Cases": aggregated.get("total_cases", 0),
            "Citation Precision": aggregated.get("mean_citation_precision", 0.0),
            "Citation Recall": aggregated.get("mean_citation_recall", 0.0),
            "Coverage": aggregated.get("coverage", 0.0),
            "False Acceptance Rate (FAR)": aggregated.get("false_acceptance_rate", 0.0),
            "Statutory Faithfulness": aggregated.get("mean_faithfulness", 1.0),
            "Legal Relevance": aggregated.get("mean_relevance", 1.0),
            "Soundness Score": aggregated.get("mean_soundness", 1.0),
            "Detected Errors Distribution": str(aggregated.get("error_distribution", {}))
        })

    # Xuất ra đầy đủ 3 tệp CSV chuẩn hóa
    evaluator.export_to_csv(
        detailed_records=all_detailed_records,
        summary_records=summary_table,
        detailed_file_path=DETAILED_RESULTS_CSV,
        summary_file_path=SUMMARY_METRICS_CSV,
        qa_records_file_path=QA_RECORDS_CSV
    )

    # In kết quả tóm tắt trực tiếp lên Terminal
    print(f"\n\n{'='*45} UNIFIED BENCHMARK & GROUNDED JUDGE SUMMARY {'='*45}")
    header = f"{'Pipeline':<23} | {'Prec':<6} | {'Recall':<6} | {'Cov':<5} | {'FAR':<5} | {'Faithful':<8} | {'Relevance':<9} | {'Soundness':<9} | {'Errors'}"
    print(header)
    print("-" * 125)
    for row in summary_table:
        prec_str = f"{row['Citation Precision']*100:.1f}%"
        rec_str = f"{row['Citation Recall']*100:.1f}%"
        cov_str = f"{row['Coverage']*100:.0f}%"
        far_str = f"{row['False Acceptance Rate (FAR)']*100:.0f}%"
        faith_str = f"{row['Statutory Faithfulness']*100:.1f}%"
        rel_str = f"{row['Legal Relevance']*100:.1f}%"
        sound_str = f"{row['Soundness Score']*100:.1f}%"
        print(f"{row['Pipeline']:<23} | {prec_str:<6} | {rec_str:<6} | {cov_str:<5} | {far_str:<5} | {faith_str:<8} | {rel_str:<9} | {sound_str:<9} | {row['Detected Errors Distribution']}")
    print("=" * 125)


if __name__ == "__main__":
    main()