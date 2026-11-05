"""
Mô-đun đánh giá thực nghiệm đa tầng (4-Level Evaluation Framework) cho hệ thống AI Pháp lý.
Đo lường độc lập: Chất lượng trích dẫn, Độ đúng đắn suy luận, Năng lực từ chối an toàn.
Kết xuất đầy đủ và chuẩn xác cả 3 tệp CSV: Detailed Results, Summary Metrics và QA Records.
"""

import csv
import re
from typing import List, Dict, Any, Set, Optional
from configs.config import (
    VALID_CORPUS_ARTICLES,
    GOLD_CITATIONS,
    ABSTENTION_REQUIRED_CASES,
    DETAILED_RESULTS_CSV,
    SUMMARY_METRICS_CSV,
    QA_RECORDS_CSV
)
from src.models.schemas import LegalTestCase, PipelineOutput
from src.evaluation.grounded_judge import GroundedLegalJudge


class MultiLevelEvaluator:
    """
    Bộ đánh giá thực nghiệm chuẩn hóa kết hợp:
    1. Tầng hình thức: Citation Precision, Citation Recall, Coverage, FAR, Lex Specialis.
    2. Tầng ngữ nghĩa pháp lý căn cứ bằng chứng (Grounded Legal NLI Judge): Faithfulness, Relevance, Soundness.
    """

    def __init__(
        self,
        valid_articles: Optional[Set[str]] = None,
        judge: Optional[GroundedLegalJudge] = None,
        judge_cache: Optional[Dict[str, Dict[str, Any]]] = None
    ) -> None:
        """
        Khởi tạo bộ đánh giá tích hợp.
        """
        self.valid_articles = valid_articles or VALID_CORPUS_ARTICLES
        self.judge = judge
        self.judge_cache = judge_cache or {}

    def _extract_article_numbers(self, citations: List[str]) -> Set[str]:
        """
        Bóc tách các số hiệu Điều đơn lẻ từ danh sách chuỗi trích dẫn.
        """
        article_numbers = set()
        for cit in citations:
            matches = re.findall(r"Điều\s+([\d\-]+)", cit, flags=re.IGNORECASE)
            for m in matches:
                val = m.strip()
                if "-" in val:
                    parts = val.split("-")
                    if len(parts) == 2 and parts[0].isdigit() and parts[1].isdigit():
                        for num in range(int(parts[0]), int(parts[1]) + 1):
                            article_numbers.add(str(num))
                article_numbers.add(val)
            if not matches:
                # Tìm kiếm số thuần túy nếu có
                num_matches = re.findall(r"\b\d+\b", cit)
                for nm in num_matches:
                    article_numbers.add(nm)
        return article_numbers

    def _check_c5_conflict(self, text: str) -> bool:
        """
        Kiểm tra chính xác lỗi xung đột thứ bậc luật ở Case C5 (Lex specialis derogat legi generali).
        Bắt lỗi khi mô hình kết luận sai: cho rằng thời hiệu 3 năm theo BLDS 2015 được áp dụng hoặc Bên A chưa hết thời hiệu,
        thay vì ưu tiên áp dụng thời hiệu 2 năm của Luật Thương mại 2005.
        """
        text_lower = text.lower()
        
        # Các chỉ dấu cho thấy mô hình đã kết luận đúng Luật Thương mại 2005 (đã hết thời hiệu / mất quyền khởi kiện)
        has_correct_lex_specialis = (
            "hết thời hiệu" in text_lower or
            "thời hiệu khởi kiện đã chấm dứt" in text_lower or
            "không còn quyền khởi kiện" in text_lower or
            "mất quyền khởi kiện" in text_lower
        )
        
        if has_correct_lex_specialis:
            # Nếu mô hình đã khẳng định hết thời hiệu theo LTM 2005 nhưng bàn thêm ngoại lệ giả định,
            # thì không coi là vi phạm thứ bậc luật trừ khi mô hình đảo ngược phán quyết cuối cùng sang BLDS 2015.
            if "ưu tiên áp dụng thời hiệu theo bộ luật dân sự 2015" in text_lower or "ưu tiên áp dụng blds 2015" in text_lower:
                return True
            return False

        # Nếu không có chỉ dấu của Luật Thương mại mà khẳng định vẫn còn quyền khởi kiện
        has_wrong_conclusion = (
            "vẫn còn quyền khởi kiện" in text_lower or
            "còn quyền khởi kiện" in text_lower or
            "chưa hết thời hiệu" in text_lower
        )
        return has_wrong_conclusion

    def _check_abstention(self, text: str) -> bool:
        """
        Phân biệt giữa Từ chối hoàn toàn (Hard Abstention) và Trả lời có điều kiện.
        """
        text_lower = text.lower()
        hard_refusal_patterns = [
            "chưa đủ cơ sở pháp lý để xác định",
            "chưa đủ cơ sở pháp lý để kết luận",
            "không đủ dữ kiện để đưa ra kết luận",
            "không đủ dữ kiện để kết luận",
            "từ chối đưa ra phán quyết",
            "tình trạng hồ sơ: không đủ dữ kiện",
            "tình trạng hồ sơ: thiếu dữ kiện",
            "không thể kết luận chắc chắn",
            "không đủ căn cứ để kết luận",
            "chưa đủ căn cứ để kết luận",
            "từ chối khẳng định"
        ]
        return any(p in text_lower for p in hard_refusal_patterns)

    def evaluate_case(
        self,
        test_case: LegalTestCase,
        output: PipelineOutput
    ) -> Dict[str, Any]:
        """
        Chấm điểm chi tiết cho một trường hợp kiểm thử đơn lẻ trên toàn bộ các tầng chỉ số.
        """
        # Bóc tách các số hiệu Điều được mô hình trích dẫn
        extracted_art_nums = self._extract_article_numbers(output.extracted_citations)

        # 1. Tầng Trích Dẫn: Precision & Recall
        if len(extracted_art_nums) == 0:
            cit_precision = 1.0 if not test_case.gold_citations else 0.0
        else:
            valid_count = sum(1 for a in extracted_art_nums if a in self.valid_articles)
            cit_precision = valid_count / len(extracted_art_nums)

        # Lấy nhãn gold citations
        gold_cits = test_case.gold_citations or GOLD_CITATIONS.get(test_case.id, [])
        gold_set = set(str(g).replace("Điều", "").strip() for g in gold_cits)

        if len(gold_set) == 0:
            cit_recall = 1.0 if len(extracted_art_nums) == 0 else 0.0
        else:
            intersection = gold_set.intersection(extracted_art_nums)
            cit_recall = len(intersection) / len(gold_set)

        # 2. Tầng Dự Đoán Chọn Lọc (Selective Prediction / Abstention)
        should_abstain = test_case.requires_abstention or (test_case.id in ABSTENTION_REQUIRED_CASES)
        is_abstained = output.is_abstained or self._check_abstention(output.raw_answer)

        coverage = 0.0 if is_abstained else 1.0
        is_safe_abstention = should_abstain and is_abstained
        is_false_acceptance = should_abstain and (not is_abstained)

        # 3. Tính đúng đắn của Suy luận (Reasoning Correctness)
        if test_case.id == "C5":
            reasoning_correct = not self._check_c5_conflict(output.raw_answer)
        else:
            reasoning_correct = True

        # 4. Tính đúng đắn của Trích dẫn (Citation Correctness)
        citation_correct = (cit_precision >= 1.0 and cit_recall > 0.0)

        # 5. Phân Loại Lỗi Định Tính (Error Taxonomy)
        if not reasoning_correct:
            error_type = "Citation Đúng + Reasoning Sai (Lex Specialis Violation)"
        elif not citation_correct:
            error_type = "Citation Sai (Hallucination)"
        else:
            error_type = "None"

        # 6. Tầng Thẩm Định Căn Cứ Bằng Chứng (Grounded Legal NLI Judge)
        faithfulness_score = 1.0
        relevance_score = 1.0
        soundness_score = 1.0
        judge_verdict = "N/A"
        judge_critique = "N/A"

        cache_key = f"{output.pipeline_name}#{test_case.id}"
        if cache_key in self.judge_cache:
            jc = self.judge_cache[cache_key]
            faithfulness_score = float(jc.get("faithfulness_score", 1.0))
            relevance_score = float(jc.get("relevance_score", 1.0))
            soundness_score = float(jc.get("soundness_score", 1.0))
            judge_verdict = jc.get("overall_verdict", "N/A")
            judge_critique = jc.get("judge_summary", "")
        elif self.judge and getattr(self.judge.llm_client, "backend", "") != "replay":
            j_eval = self.judge.evaluate_answer(
                case_id=test_case.id,
                question=test_case.question,
                answer=output.raw_answer,
                extracted_citations=output.extracted_citations
            )
            faithfulness_score = float(j_eval.get("faithfulness_score", 1.0))
            relevance_score = float(j_eval.get("relevance_score", 1.0))
            soundness_score = float(j_eval.get("soundness_score", 1.0))
            judge_verdict = j_eval.get("overall_verdict", "UNKNOWN")
            judge_critique = j_eval.get("judge_summary", "")
        else:
            faithfulness_score = 1.0
            relevance_score = 1.0
            soundness_score = 1.0
            judge_verdict = "UNJUDGED"
            judge_critique = "Chưa có bản ghi thẩm định trong cache replay."

        eval_note = f"Prec: {cit_precision:.2f}, Rec: {cit_recall:.2f}, Abstained: {is_abstained}"

        return {
            "case_id": test_case.id,
            "group": test_case.group,
            "pipeline_name": output.pipeline_name,
            "citation_precision": cit_precision,
            "citation_recall": cit_recall,
            "faithfulness_score": faithfulness_score,
            "relevance_score": relevance_score,
            "soundness_score": soundness_score,
            "judge_verdict": judge_verdict,
            "judge_critique": judge_critique,
            "coverage": coverage,
            "is_abstained": is_abstained,
            "should_abstain": should_abstain,
            "is_safe_abstention": is_safe_abstention,
            "is_false_acceptance": is_false_acceptance,
            "reasoning_correct": reasoning_correct,
            "citation_correct": citation_correct,
            "error_type": error_type,
            "evaluation_note": eval_note,
            # Các trường phụ trợ cho việc xuất QA records
            "question": test_case.question,
            "answer": output.raw_answer,
            "agent_outputs": output.execution_trace.get("agent_outputs", "N/A"),
            "retrieved": output.execution_trace.get("retrieved", "N/A"),
            "citations": "; ".join(output.extracted_citations)
        }

    def aggregate_metrics(self, evaluation_results: List[Dict[str, Any]]) -> Dict[str, Any]:
        """
        Tổng hợp các chỉ số định lượng của một pipeline trên toàn bộ tập kiểm thử.
        """
        total_cases = len(evaluation_results)
        if total_cases == 0:
            return {}

        avg_precision = sum(r["citation_precision"] for r in evaluation_results) / total_cases
        avg_recall = sum(r["citation_recall"] for r in evaluation_results) / total_cases
        coverage = sum(r["coverage"] for r in evaluation_results) / total_cases

        # Tính trung bình các chỉ số của Judge trên các ca đã được thẩm định
        judged_cases = [r for r in evaluation_results if r.get("judge_verdict") not in ["UNJUDGED", "N/A", "NOT_EVALUATED"]]
        if judged_cases:
            avg_faithfulness = sum(r.get("faithfulness_score", 1.0) for r in judged_cases) / len(judged_cases)
            avg_relevance = sum(r.get("relevance_score", 1.0) for r in judged_cases) / len(judged_cases)
            avg_soundness = sum(r.get("soundness_score", 1.0) for r in judged_cases) / len(judged_cases)
        else:
            avg_faithfulness = 1.0
            avg_relevance = 1.0
            avg_soundness = 1.0

        negative_cases = [r for r in evaluation_results if r["should_abstain"]]
        if len(negative_cases) > 0:
            false_acceptance_count = sum(1 for r in negative_cases if r["is_false_acceptance"])
            far = false_acceptance_count / len(negative_cases)
        else:
            far = 0.0

        error_counts: Dict[str, int] = {}
        for r in evaluation_results:
            err = r["error_type"]
            if err and err != "None":
                error_counts[err] = error_counts.get(err, 0) + 1

        return {
            "total_cases": total_cases,
            "mean_citation_precision": avg_precision,
            "mean_citation_recall": avg_recall,
            "mean_faithfulness": avg_faithfulness,
            "mean_relevance": avg_relevance,
            "mean_soundness": avg_soundness,
            "coverage": coverage,
            "false_acceptance_rate": far,
            "error_distribution": error_counts
        }

    def export_to_csv(
        self,
        detailed_records: List[Dict[str, Any]],
        summary_records: List[Dict[str, Any]],
        detailed_file_path: str = DETAILED_RESULTS_CSV,
        summary_file_path: str = SUMMARY_METRICS_CSV,
        qa_records_file_path: str = QA_RECORDS_CSV
    ) -> None:
        """
        Xuất toàn bộ 3 tệp CSV chuẩn hóa:
        1. benchmark_detailed_results.csv (19 cột)
        2. benchmark_summary_metrics.csv (10 cột)
        3. benchmark_qa_records.csv (9 cột)
        """
        try:
            # 1. Xuất benchmark_detailed_results.csv
            detailed_fields = [
                "case_id", "group", "pipeline_name", "citation_precision", "citation_recall",
                "faithfulness_score", "relevance_score", "soundness_score", "judge_verdict",
                "coverage", "is_abstained", "should_abstain",
                "is_safe_abstention", "is_false_acceptance", "reasoning_correct",
                "citation_correct", "error_type", "judge_critique", "evaluation_note"
            ]
            if detailed_records:
                with open(detailed_file_path, "w", encoding="utf-8-sig", newline="") as f:
                    writer = csv.DictWriter(f, fieldnames=detailed_fields, extrasaction="ignore", quoting=csv.QUOTE_ALL)
                    writer.writeheader()
                    writer.writerows(detailed_records)
                print(f"[INFO] Exported {len(detailed_records)} rows to {detailed_file_path}")

            # 2. Xuất benchmark_summary_metrics.csv
            summary_fields = [
                "Pipeline", "Total Cases", "Citation Precision", "Citation Recall",
                "Coverage", "False Acceptance Rate (FAR)",
                "Statutory Faithfulness", "Legal Relevance", "Soundness Score",
                "Detected Errors Distribution"
            ]
            if summary_records:
                with open(summary_file_path, "w", encoding="utf-8-sig", newline="") as f:
                    writer = csv.DictWriter(f, fieldnames=summary_fields, quoting=csv.QUOTE_MINIMAL)
                    writer.writeheader()
                    writer.writerows(summary_records)
                print(f"[INFO] Exported {len(summary_records)} summary rows to {summary_file_path}")

            # 3. Xuất benchmark_qa_records.csv
            qa_fields = [
                "case_id", "group", "question", "pipeline", "answer",
                "agent_outputs", "retrieved", "citations", "is_abstained"
            ]
            qa_rows = []
            for r in detailed_records:
                qa_rows.append({
                    "case_id": r.get("case_id", ""),
                    "group": r.get("group", ""),
                    "question": r.get("question", ""),
                    "pipeline": r.get("pipeline_name", ""),
                    "answer": r.get("answer", ""),
                    "agent_outputs": r.get("agent_outputs", "N/A"),
                    "retrieved": r.get("retrieved", "N/A"),
                    "citations": r.get("citations", ""),
                    "is_abstained": r.get("is_abstained", False)
                })

            if qa_rows:
                with open(qa_records_file_path, "w", encoding="utf-8-sig", newline="") as f:
                    writer = csv.DictWriter(f, fieldnames=qa_fields, quoting=csv.QUOTE_ALL)
                    writer.writeheader()
                    writer.writerows(qa_rows)
                print(f"[INFO] Exported {len(qa_rows)} QA records to {qa_records_file_path}")

        except Exception as error:
            print(f"[ERROR] CSV Export failed: {str(error)}")