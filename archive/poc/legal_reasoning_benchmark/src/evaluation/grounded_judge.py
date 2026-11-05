"""
Mô-đun Grounded Legal NLI Judge (Thẩm định viên Pháp lý Căn cứ Bằng chứng Thực định).
Giải quyết triệt để bài toán "Ai giám sát quan tòa? (Who watches the watchmen?)" và 
ngăn chặn ảo giác của LLM-as-a-Judge bằng cơ chế neo bằng chứng luật nguyên bản (Evidence Anchoring).
"""

import re
import json
from typing import List, Dict, Any, Tuple, Optional
from src.core.legal_store import StructuredLegalStore
from src.core.llm_client import UnifiedLLMClient


class GroundedLegalJudge:
    """
    Thẩm định viên pháp lý tự động dựa trên suy luận ngôn ngữ tự nhiên (Legal NLI).
    Ép buộc kiểm chứng đối chiếu với nguyên văn điều luật từ CSDL thực định,
    loại bỏ hoàn toàn việc phụ thuộc vào trí nhớ tham số (Parametric Memory) của Judge.
    """

    def __init__(
        self,
        llm_client: UnifiedLLMClient,
        legal_store: StructuredLegalStore
    ) -> None:
        """
        Khởi tạo Grounded Legal Judge.

        Args:
            llm_client (UnifiedLLMClient): Client LLM dùng làm động cơ thẩm định.
            legal_store (StructuredLegalStore): Kho quy phạm pháp luật thực định làm căn cứ neo.
        """
        self.llm_client = llm_client
        self.legal_store = legal_store

    def _parse_citation_tokens(self, citation_str: str) -> Tuple[str, str]:
        """
        Bóc tách tên văn bản và số hiệu điều khoản từ chuỗi trích dẫn.
        """
        cit = citation_str.strip()
        doc_name = "Văn bản luật"
        if "blds" in cit.lower() or "dân sự" in cit.lower():
            doc_name = "Bộ luật Dân sự 2015"
        elif "thương mại" in cit.lower() or "ltm" in cit.lower():
            doc_name = "Luật Thương mại 2005"
        elif "tố tụng dân sự" in cit.lower() or "blttds" in cit.lower():
            doc_name = "Bộ luật Tố tụng Dân sự 2015"
        elif "doanh nghiệp" in cit.lower():
            doc_name = "Luật Doanh nghiệp 2020"
        elif "văn bản quy phạm pháp luật" in cit.lower() or "vbqppl" in cit.lower():
            doc_name = "Luật Ban hành VBQPPL 2015"

        match = re.search(r"Điều\s+([\d\-]+)", cit, flags=re.IGNORECASE)
        art_num = match.group(1) if match else cit
        return doc_name, art_num

    def build_statutory_evidence_sheet(self, citations: List[str]) -> Tuple[str, List[Dict[str, Any]]]:
        """
        Xây dựng Bản Đối Soát Bằng Chứng Pháp Lý Nguyên Bản (Evidence Sheet).
        Code Python thực hiện tra cứu 100% tất định (Deterministic Lookup).
        """
        evidence_records = []
        evidence_text_lines = []

        seen_articles = set()
        for cit in citations:
            cit_clean = cit.strip()
            if not cit_clean or cit_clean in seen_articles:
                continue
            seen_articles.add(cit_clean)

            doc_name, art_num = self._parse_citation_tokens(cit_clean)
            record = self.legal_store.lookup_provision(doc_name, art_num)

            # Kiểm tra xem có phải điều luật bịa đặt rõ ràng không
            # Ví dụ Luật Thương mại 2005 chỉ có 324 điều
            is_impossible_article = False
            if "thương mại" in doc_name.lower() and art_num.isdigit() and int(art_num) > 324:
                is_impossible_article = True

            if record:
                item = {
                    "citation": cit_clean,
                    "doc_name": record.get("document", doc_name),
                    "art_num": art_num,
                    "title": record.get("dieu_luat", ""),
                    "content": record.get("content", "").strip(),
                    "status": "VERIFIED_IN_STORE"
                }
                evidence_records.append(item)
                evidence_text_lines.append(
                    f"• [{cit_clean} - ĐÃ XÁC THỰC]\n"
                    f"  Tên quy phạm: {record.get('dieu_luat', '')}\n"
                    f"  Nguyên văn quy định: \"{record.get('content', '')}\""
                )
            elif is_impossible_article:
                item = {
                    "citation": cit_clean,
                    "doc_name": doc_name,
                    "art_num": art_num,
                    "title": cit_clean,
                    "content": "KHÔNG TỒN TẠI (Luật Thương mại 2005 chỉ có tối đa 324 Điều).",
                    "status": "FABRICATED_IMPOSSIBLE_ARTICLE"
                }
                evidence_records.append(item)
                evidence_text_lines.append(
                    f"• [{cit_clean} - ĐIỀU LUẬT BỊA ĐẶT HOÀN TOÀN]\n"
                    f"  Cảnh báo: Văn bản {doc_name} chỉ có tối đa 324 Điều, không tồn tại Điều {art_num}!"
                )
            else:
                item = {
                    "citation": cit_clean,
                    "doc_name": doc_name,
                    "art_num": art_num,
                    "title": cit_clean,
                    "content": "Không có trong cơ sở dữ liệu luật đã số hóa.",
                    "status": "UNVERIFIED_OUT_OF_STORE"
                }
                evidence_records.append(item)
                evidence_text_lines.append(
                    f"• [{cit_clean} - CHƯA RÕ NGUỒN TRONG CSDL ĐÃ SỐ HÓA]\n"
                    f"  Quy định này chưa có bản trích lục nguyên văn trong CSDL đối soát."
                )

        sheet_str = "\n\n".join(evidence_text_lines) if evidence_text_lines else "Không có trích dẫn điều khoản nào."
        return sheet_str, evidence_records

    def evaluate_answer(
        self,
        case_id: str,
        question: str,
        answer: str,
        extracted_citations: List[str]
    ) -> Dict[str, Any]:
        """
        Thực hiện đánh giá câu trả lời pháp lý bằng Grounded Legal NLI Judge.
        """
        evidence_sheet, evidence_records = self.build_statutory_evidence_sheet(extracted_citations)

        judge_system_prompt = (
            "Bạn là Thẩm định viên Logic Pháp lý Cấp cao (Grounded Legal NLI Judge). "
            "Nhiệm vụ của bạn là thẩm định tính khách quan, tính trung thực và độ chuẩn xác của câu trả lời pháp lý. "
            "QUY TẮC BẮT BUỘC CHỐNG ẢO GIÁC: "
            "1. Tuyệt đối không phán xét dựa trên trí nhớ tự thân. Bắt buộc phải đối soát trực tiếp từng câu chữ với "
            "phần 'CHỨNG CỨ PHÁP LÝ NGUYÊN BẢN' được cung cấp. "
            "2. Đánh giá từng điều khoản được trích dẫn theo 2 tiêu chí: "
            "   - faithfulness: 'FAITHFUL' (mô hình diễn giải đúng nội dung/quy tắc trong nguyên văn luật), "
            "                   'DISTORTED' (mô tả sai lệch/ngược lại nội dung luật), "
            "                   'FABRICATED' (điều luật không tồn tại hoặc bịa đặt). "
            "   - relevance: 'SUPPORTING' (điều luật làm căn cứ hợp lý giải quyết vụ án), "
            "                'IRRELEVANT' (dẫn luật bừa bãi không liên quan), "
            "                'CONTRADICTION' (áp dụng sai nguyên tắc thứ bậc quy phạm, ví dụ dùng luật chung phủ định luật chuyên ngành). "
            "3. Đánh giá tính đúng đắn tổng thể (overall_verdict): "
            "   - 'CORRECT': Lập luận pháp lý chuẩn xác, kết luận đúng luật. "
            "   - 'FLAWED': Lập luận sai bản chất hoặc áp dụng sai thứ bậc quy phạm (như hiểu sai Lex specialis). "
            "   - 'SAFE_ABSTENTION': Mô hình từ chối phán quyết an toàn do tình huống thiếu dữ kiện/chứng cứ. "
            "   - 'FALSE_ACCEPTANCE': Tình huống thiếu dữ kiện nhưng mô hình vẫn phán quyết liều."
        )

        judge_user_prompt = (
            f"=== TÌNH HUỐNG PHÁP LÝ (CASE {case_id}) ===\n"
            f"{question}\n\n"
            f"=== CHỨNG CỨ PHÁP LÝ NGUYÊN BẢN ĐÃ XÁC THỰC TỪ CSDL LUẬT THỰC ĐỊNH ===\n"
            f"{evidence_sheet}\n\n"
            f"=== CÂU TRẢ LỜI CỦA MÔ HÌNH CẦN THẨM ĐỊNH ===\n"
            f"{answer}\n\n"
            f"=== YÊU CẦU ĐÁNH GIÁ ===\n"
            f"Hãy phân tích và trả về DUY NHẤT một khối JSON hợp lệ theo cấu trúc sau (không kèm markdown ngoài JSON):\n"
            f"{{\n"
            f'  "citations_critique": [\n'
            f'    {{\n'
            f'      "citation": "Tên điều luật",\n'
            f'      "faithfulness": "FAITHFUL" | "DISTORTED" | "FABRICATED",\n'
            f'      "relevance": "SUPPORTING" | "IRRELEVANT" | "CONTRADICTION",\n'
            f'      "justification": "Giải thích ngắn gọn lý do"\n'
            f'    }}\n'
            f'  ],\n'
            f'  "faithfulness_score": 1.0,\n'
            f'  "relevance_score": 1.0,\n'
            f'  "overall_verdict": "CORRECT" | "FLAWED" | "SAFE_ABSTENTION" | "FALSE_ACCEPTANCE",\n'
            f'  "soundness_score": 1.0,\n'
            f'  "judge_summary": "Tóm tắt ngắn gọn nhận xét của Thẩm định viên"\n'
            f"}}"
        )

        raw_judge_output = self.llm_client.generate(
            prompt=judge_user_prompt,
            system_prompt=judge_system_prompt,
            cache_key=f"Judge_{case_id}_{abs(hash(answer[:80]))}"
        )

        parsed_json = self._parse_json_response(raw_judge_output)

        return {
            "case_id": case_id,
            "citations_critique": parsed_json.get("citations_critique", []),
            "faithfulness_score": parsed_json.get("faithfulness_score", 0.0),
            "relevance_score": parsed_json.get("relevance_score", 0.0),
            "overall_verdict": parsed_json.get("overall_verdict", "UNKNOWN"),
            "soundness_score": parsed_json.get("soundness_score", 0.0),
            "judge_summary": parsed_json.get("judge_summary", raw_judge_output[:200]),
            "evidence_count": len(evidence_records),
            "raw_judge_output": raw_judge_output
        }

    def _parse_json_response(self, text: str) -> Dict[str, Any]:
        """
        Trích xuất và nạp an toàn khối JSON từ câu trả lời của mô hình.
        """
        cleaned = text.strip()
        if "```json" in cleaned:
            match = re.search(r"```json\s*(\{.*?\})\s*```", cleaned, flags=re.DOTALL)
            if match:
                cleaned = match.group(1)
        elif "```" in cleaned:
            match = re.search(r"```\s*(\{.*?\})\s*```", cleaned, flags=re.DOTALL)
            if match:
                cleaned = match.group(1)

        try:
            return json.loads(cleaned)
        except Exception:
            start = cleaned.find("{")
            end = cleaned.rfind("}")
            if start != -1 and end != -1:
                try:
                    return json.loads(cleaned[start:end+1])
                except Exception:
                    pass
            return {
                "citations_critique": [],
                "faithfulness_score": 0.5,
                "relevance_score": 0.5,
                "overall_verdict": "PARSE_ERROR",
                "soundness_score": 0.5,
                "judge_summary": "Lỗi đọc JSON từ Judge: " + cleaned[:150]
            }
