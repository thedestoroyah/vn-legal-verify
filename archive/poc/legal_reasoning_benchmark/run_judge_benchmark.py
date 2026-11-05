"""
Script thực thi Thẩm định viên Pháp lý Căn cứ Bằng chứng (Grounded Legal NLI Judge).
Chạy đánh giá chuyên sâu tính đúng đắn ngữ nghĩa và tính trung thực của trích dẫn
cho các câu trả lời trong benchmark_qa_records.csv.
"""

import os
import sys
import csv
import json
import argparse
import pandas as pd
from typing import List, Dict, Any

from configs.config import (
    DEFAULT_MODEL_NAME,
    QA_RECORDS_CSV
)
from src.core.llm_client import UnifiedLLMClient
from src.core.legal_store import StructuredLegalStore
from src.evaluation.grounded_judge import GroundedLegalJudge

EXTENDED_CORPUS_PATH = "data/corpus_extended.json"


def load_qa_records(csv_path: str) -> List[Dict[str, Any]]:
    """Đọc tệp bản ghi QA chuẩn hóa."""
    records = []
    if not os.path.exists(csv_path):
        print(f"[ERROR] {csv_path} not found.")
        return records

    with open(csv_path, "r", encoding="utf-8-sig") as f:
        reader = csv.DictReader(f)
        for r in reader:
            cid = r.get("case_id", "").strip()
            pipe = r.get("pipeline", "").strip()
            if cid and pipe and len(cid) <= 3:
                records.append(r)
    return records


def main():
    parser = argparse.ArgumentParser(description="Grounded Legal Judge Runner")
    parser.add_argument(
        "--cases",
        type=str,
        default="C5,D2,A1,B4",
        help="Danh sách mã case_id cần thẩm định, phân cách bằng dấu phẩy (hoặc 'all')"
    )
    parser.add_argument(
        "--pipelines",
        type=str,
        default="B0_Direct_LLM,B1_Naive_RAG,B4_Proposed_Framework",
        help="Danh sách pipeline cần đối chiếu"
    )
    parser.add_argument(
        "--corpus",
        type=str,
        default=EXTENDED_CORPUS_PATH,
        help="Đường dẫn tới CSDL luật nguyên bản mở rộng"
    )
    args = parser.parse_args()

    print(f"[INFO] Initializing Grounded Legal NLI Judge...")
    corpus_path = args.corpus if os.path.exists(args.corpus) else "data/corpus.json"
    legal_store = StructuredLegalStore(corpus_path=corpus_path)
    llm_client = UnifiedLLMClient(backend="gemini", model_name=DEFAULT_MODEL_NAME)
    judge = GroundedLegalJudge(llm_client=llm_client, legal_store=legal_store)

    all_records = load_qa_records(QA_RECORDS_CSV)
    print(f"[INFO] Loaded {len(all_records)} valid QA records from {QA_RECORDS_CSV}.")

    selected_cases = None if args.cases.lower() == "all" else [c.strip() for c in args.cases.split(",") if c.strip()]
    selected_pipes = [p.strip() for p in args.pipelines.split(",") if p.strip()]

    target_records = []
    for r in all_records:
        if selected_cases and r["case_id"] not in selected_cases:
            continue
        if selected_pipes and r["pipeline"] not in selected_pipes:
            continue
        target_records.append(r)

    print(f"[INFO] Selected {len(target_records)} target QA records for Grounded Evaluation.")
    if not target_records:
        print("[WARN] No records matched criteria.")
        return

    results = []
    for idx, rec in enumerate(target_records, 1):
        cid = rec["case_id"]
        pipe = rec["pipeline"]
        q = rec["question"]
        ans = rec["answer"]
        cits = [c.strip() for c in rec.get("citations", "").split(";") if c.strip()]

        print(f"\n[{idx}/{len(target_records)}] Evaluating {pipe} on Case {cid} ({len(cits)} citations)...")
        eval_res = judge.evaluate_answer(
            case_id=cid,
            question=q,
            answer=ans,
            extracted_citations=cits
        )

        res_item = {
            "case_id": cid,
            "pipeline": pipe,
            "evidence_count": eval_res["evidence_count"],
            "faithfulness_score": eval_res["faithfulness_score"],
            "relevance_score": eval_res["relevance_score"],
            "soundness_score": eval_res["soundness_score"],
            "overall_verdict": eval_res["overall_verdict"],
            "judge_summary": eval_res["judge_summary"],
            "citations_critique": json.dumps(eval_res["citations_critique"], ensure_ascii=False)
        }
        results.append(res_item)

        print(f"  -> Verdict: {eval_res['overall_verdict']} | Faithfulness: {eval_res['faithfulness_score']*100:.1f}% | Soundness: {eval_res['soundness_score']*100:.1f}%")
        print(f"  -> Critique: {eval_res['judge_summary'][:150]}...")

    # Xuất ra CSV
    out_csv = "judge_evaluation_results.csv"
    with open(out_csv, "w", encoding="utf-8-sig", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=list(results[0].keys()), quoting=csv.QUOTE_ALL)
        writer.writeheader()
        writer.writerows(results)
    print(f"\n[INFO] Successfully exported detailed Judge results to {out_csv}")

    # Bảng tổng hợp so sánh giữa các Pipeline
    df = pd.DataFrame(results)
    print("\n" + "="*80)
    print("           BẢNG TỔNG HỢP KẾT QUẢ THẨM ĐỊNH (GROUNDED LEGAL JUDGE SUMMARY)")
    print("="*80)
    summary_df = df.groupby("pipeline").agg({
        "faithfulness_score": "mean",
        "relevance_score": "mean",
        "soundness_score": "mean",
        "overall_verdict": lambda x: dict(x.value_counts())
    }).reset_index()

    print(summary_df.to_string(index=False))
    print("="*80)


if __name__ == "__main__":
    main()
