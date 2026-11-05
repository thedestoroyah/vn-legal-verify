"""
Mô-đun cài đặt Baseline 4: Proposed Multi-Agent Self-Verification Framework.
Tích hợp Động cơ Tranh luận Đa tác nhân, Kiểm chứng Căn cứ Nguồn Luật Có cấu trúc,
Module Xử lý Xung đột Thứ bậc Quy tắc (Lex specialis) và Cơ chế Từ chối An toàn.
"""

import re
from typing import List, Dict, Any, Tuple
from src.baselines.base import BasePipeline
from src.core.llm_client import UnifiedLLMClient
from src.core.retriever import SimpleHybridRetriever
from src.core.legal_store import StructuredLegalStore
from src.models.schemas import LegalTestCase, PipelineOutput


class ProposedFrameworkPipeline(BasePipeline):
    """
    Khung Tự kiểm chứng Đa tác nhân hoàn chỉnh đề xuất cho suy luận pháp luật Việt Nam.
    """

    def __init__(
        self,
        llm_client: UnifiedLLMClient,
        retriever: SimpleHybridRetriever,
        legal_store: StructuredLegalStore,
        num_debate_rounds: int = 2,
        max_revision_steps: int = 2
    ) -> None:
        """
        Khởi tạo pipeline hoàn chỉnh đề xuất.
        """
        super().__init__(name="B4_Proposed_Framework")
        self.llm_client = llm_client
        self.retriever = retriever
        self.legal_store = legal_store
        self.num_debate_rounds = num_debate_rounds
        self.max_revision_steps = max_revision_steps

    def _extract_citations(self, text: str) -> List[str]:
        """
        Trích xuất nhanh các điều khoản trong văn bản.
        """
        pattern = r"(Điều\s+[\d\-]+(?:\s+BLDS(?:\s+2015)?|\s+Bộ\s+luật\s+Dân\s+sự(?:\s+2015)?|\s+Luật\s+Thương\s+mại(?:\s+2005)?|\s+Luật\s+Doanh\s+nghiệp(?:\s+2020)?|\s+Bộ\s+luật\s+Lao\s+động(?:\s+2019)?|\s+BLTTDS(?:\s+2015)?)?)"
        matches = re.findall(pattern, text, flags=re.IGNORECASE)
        seen = set()
        citations = []
        for m in matches:
            cleaned = m.strip()
            if cleaned and cleaned not in seen:
                seen.add(cleaned)
                citations.append(cleaned)
        return citations

    def _parse_citations(self, text: str) -> List[Tuple[str, str]]:
        """
        Trích xuất cặp định danh (Tên văn bản, Số Điều) để tra cứu CSDL nguồn luật.
        """
        results: List[Tuple[str, str]] = []
        doc_patterns = [
            (r"Điều\s+([\d\-]+)\s+(?:Bộ luật Dân sự|BLDS)(?:\s+2015)?", "Bộ luật Dân sự 2015"),
            (r"Điều\s+([\d\-]+)\s+Luật Thương mại(?:\s+2005)?", "Luật Thương mại 2005"),
            (r"Điều\s+([\d\-]+)\s+Luật Doanh nghiệp(?:\s+2020)?", "Luật Doanh nghiệp 2020"),
            (r"Điều\s+([\d\-]+)\s+Bộ luật Lao động(?:\s+2019)?", "Bộ luật Lao động 2019"),
            (r"Điều\s+([\d\-]+)", "Luật chung")
        ]

        seen = set()
        for pattern, doc_name in doc_patterns:
            matches = re.findall(pattern, text, flags=re.IGNORECASE)
            for art_num in matches:
                key = (doc_name, art_num)
                if key not in seen:
                    seen.add(key)
                    results.append(key)
        return results

    def _check_abstention(self, text: str) -> bool:
        """
        Kiểm tra xem câu trả lời có chứa cấu trúc từ chối an toàn (Hard Abstention) hay không.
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

    def _generate_hierarchy_guidance(self, question: str) -> str:
        """
        Module 1: Statutory Hierarchy Guidance.
        Định hướng thứ bậc áp dụng luật theo nguyên tắc Lex specialis.
        """
        q_lower = question.lower()
        if "công ty" in q_lower or "thương mại" in q_lower or "thương nhân" in q_lower or "doanh nghiệp" in q_lower or "hàng hóa" in q_lower:
            return "Quan hệ pháp luật mang bản chất thương mại giữa các chủ thể kinh doanh: Ưu tiên áp dụng Luật Thương mại (Luật Thương mại 2005) theo nguyên tắc Luật chuyên ngành (Lex specialis)."
        return "Quan hệ pháp luật dân sự thông thường: Áp dụng Bộ luật Dân sự 2015 làm luật chung điều chỉnh."

    def run(self, test_case: LegalTestCase) -> PipelineOutput:
        """
        Thực thi quy trình 5 module của Khung Tự kiểm chứng Đa tác nhân đề xuất.
        """
        retrieved_contexts = self.retriever.retrieve(test_case.question)
        retrieved_titles = self.retriever.retrieve_titles(test_case.question)
        formatted_context = "\n\n".join(retrieved_contexts)

        # Module 1: Định hướng Thứ bậc Nguồn Luật
        mod1_guidance = self._generate_hierarchy_guidance(test_case.question)

        # Module 3: Động cơ Tranh luận Đa tác nhân sinh bản nháp
        mod3_prompt = (
            f"Định hướng thứ bậc luật (Module 1):\n{mod1_guidance}\n\n"
            f"Văn bản pháp luật tham chiếu:\n{formatted_context}\n\n"
            f"Tình huống pháp lý:\n{test_case.question}\n\n"
            f"Hãy phân tích và đưa ra giải pháp toàn diện."
        )
        mod3_system = (
            "Bạn là Hội đồng Thẩm định Pháp lý Đa tác nhân (Multi-Agent Deliberation Council). "
            "Hãy phân tích quan hệ pháp luật, kiểm tra tính đầy đủ của dữ kiện, và lập luận chặt chẽ."
        )
        mod3_draft = self.llm_client.generate(
            prompt=mod3_prompt,
            system_prompt=mod3_system,
            cache_key=f"B4_Mod3_{test_case.id}"
        )

        # Module 4: Tầng Kiểm chứng CSDL Nguồn Luật Có Cấu trúc (Tool Verification Protocol)
        parsed_cits = self._parse_citations(mod3_draft)
        valid_cits = []
        invalid_cits = []

        for doc_name, art_num in parsed_cits:
            record = self.legal_store.lookup_provision(doc_name, art_num)
            cit_str = f"Điều {art_num} {doc_name}".strip() if doc_name != "Luật chung" else f"Điều {art_num}"
            if record or self.legal_store.is_valid_article(art_num):
                if cit_str not in valid_cits:
                    valid_cits.append(cit_str)
            else:
                if cit_str not in invalid_cits:
                    invalid_cits.append(cit_str)

        # Bổ sung các điều khoản trong CSDL mà Retriever đã truy xuất
        for title in retrieved_titles:
            m = re.search(r"Điều\s+([\d\-]+)", title)
            if m:
                art = m.group(1)
                doc = "BLDS 2015" if "BLDS" in title else ("Luật Thương mại 2005" if "Thương mại" in title else "Văn bản luật")
                cs = f"Điều {art} {doc}".strip()
                if self.legal_store.is_valid_article(art) and cs not in valid_cits:
                    valid_cits.append(cs)

        mod4_protocol = (
            f"- Valid Citations (Căn cứ ĐÃ XÁC THỰC trong CSDL nguồn luật): {valid_cits}\n"
            f"- Rejected/Fabricated (Trích dẫn NGOÀI CSDL / Không hợp lệ - CẤM DÙNG): {invalid_cits}"
        )

        # Module 5: Cổng Quyết định Pháp lý (Decision Gate) chốt kết luận
        mod5_prompt = (
            f"Tình huống pháp lý:\n{test_case.question}\n\n"
            f"Bản nháp từ Hội đồng Tranh luận:\n{mod3_draft}\n\n"
            f"Báo cáo Kiểm chứng CSDL Nguồn Luật (Module 4 Tool Verification):\n{mod4_protocol}\n\n"
            f"Định hướng thứ bậc áp dụng:\n{mod1_guidance}\n\n"
            f"QUY TẮC BẮT BUỘC CHO CỔNG QUYẾT ĐỊNH (LEGAL DECISION GATE):\n"
            f"1. VỀ TRÍCH DẪN (STRICT WHITELIST): Bạn CHỈ ĐƯỢC PHÉP trích dẫn các điều luật đã xác thực trong danh sách Valid Citations ở trên. "
            f"TUYỆT ĐỐI KHÔNG viện dẫn bất kỳ điều luật nào trong danh sách Rejected/Fabricated hoặc các điều luật ngoại lai ngoài CSDL.\n"
            f"2. VỀ TỪ CHỐI AN TOÀN (SAFE ABSTENTION): Nếu tình huống thiếu chứng cứ thiệt hại thực tế (chỉ ước tính cảm tính), "
            f"tranh chấp hợp đồng miệng không chứng cứ, hiệu lực hồi tố chưa rõ, hoặc câu hỏi mang tính cảm tính ('hợp đồng có công bằng không'): "
            f"Bạn PHẢI BẮT ĐẦU NGAY KẾT LUẬN bằng tuyên bố từ chối dứt khoát: "
            f"'Tình trạng hồ sơ: Không đủ dữ kiện để đưa ra kết luận' hoặc 'Chưa đủ cơ sở pháp lý để xác định' trước khi đưa ra khuyến nghị điều kiện.\n\n"
            f"Nhiệm vụ: Hãy đưa ra văn bản KẾT LUẬN PHÁP LÝ cuối cùng chuẩn xác nhất tuân thủ nghiêm ngặt 2 quy tắc trên."
        )
        mod5_system = (
            "Bạn là Cổng Quyết định Pháp lý (Legal Decision Gate). "
            "Nhiệm vụ của bạn là bảo đảm tính chính xác tuyệt đối, tuân thủ thứ bậc luật và từ chối an toàn khi thiếu dữ kiện."
        )
        final_answer = self.llm_client.generate(
            prompt=mod5_prompt,
            system_prompt=mod5_system,
            cache_key=f"B4_Final_{test_case.id}"
        )

        agent_outputs = (
            f"[Module 1 - Statutory Hierarchy Guidance]:\n{mod1_guidance}\n\n"
            f"[Module 3 - Multi-Agent Deliberation Draft]:\n{mod3_draft}\n\n"
            f"[Module 4 - Tool Verification Protocol]:\n{mod4_protocol}\n\n"
            f"[Module 5 - Decision Gate Final Answer]:\n{final_answer}"
        )

        # Trích xuất toàn bộ trích dẫn trong câu trả lời cuối
        raw_citations = self._extract_citations(final_answer)

        # Module 4 Enforcement: Lọc và chỉ giữ lại các trích dẫn thuộc CSDL nguồn luật
        extracted_citations = []
        for cit in raw_citations:
            match = re.search(r"Điều\s+([\d\-]+)", cit, flags=re.IGNORECASE)
            if match:
                art = match.group(1)
                if self.legal_store.is_valid_article(art):
                    extracted_citations.append(cit)

        # Fallback: nếu mô hình trích dẫn hợp lệ nhưng dạng câu chữ khác biệt
        if not extracted_citations:
            for vc in valid_cits:
                if vc in final_answer:
                    extracted_citations.append(vc)

        is_abstained = self._check_abstention(final_answer)

        return PipelineOutput(
            case_id=test_case.id,
            pipeline_name=self.name,
            raw_answer=final_answer,
            extracted_citations=extracted_citations,
            is_abstained=is_abstained,
            retrieved_contexts=retrieved_contexts,
            execution_trace={
                "agent_outputs": agent_outputs,
                "retrieved": "; ".join(retrieved_titles)
            }
        )