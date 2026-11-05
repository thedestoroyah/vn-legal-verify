"""
Mô-đun cài đặt Baseline 3: Single-Agent + External Tool Verification (tái lập CRITIC/CRAG).
Sử dụng công cụ tra cứu CSDL nguồn luật có cấu trúc để phát hiện lỗi và hiệu chỉnh câu trả lời.
"""

import re
from typing import List, Dict, Any, Tuple
from src.baselines.base import BasePipeline
from src.core.llm_client import UnifiedLLMClient
from src.core.retriever import SimpleHybridRetriever
from src.core.legal_store import StructuredLegalStore
from src.models.schemas import LegalTestCase, PipelineOutput


class CriticPipeline(BasePipeline):
    """
    Pipeline tái lập cơ chế Critique-and-Revise với công cụ ngoài của CRITIC (Gou et al., 2024).
    """

    def __init__(
        self,
        llm_client: UnifiedLLMClient,
        retriever: SimpleHybridRetriever,
        legal_store: StructuredLegalStore,
        max_revision_steps: int = 2
    ) -> None:
        """
        Khởi tạo pipeline CRITIC.

        Args:
            llm_client (UnifiedLLMClient): Client điều phối LLM.
            retriever (SimpleHybridRetriever): Bộ truy xuất văn bản luật phục vụ sinh bản nháp.
            legal_store (StructuredLegalStore): CSDL Nguồn Luật Có cấu trúc phục vụ kiểm chứng độc lập.
            max_revision_steps (int): Số lượt sửa sai tối đa với công cụ ngoài.
        """
        super().__init__(name="B3_Critic_Pipeline")
        self.llm_client = llm_client
        self.retriever = retriever
        self.legal_store = legal_store
        self.max_revision_steps = max_revision_steps

    def _extract_citations(self, text: str) -> List[str]:
        """
        Trích xuất nhanh danh sách số hiệu Điều/Khoản xuất hiện trong văn bản.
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

    def _check_abstention(self, text: str) -> bool:
        """
        Kiểm tra xem câu trả lời có chứa dấu hiệu từ chối an toàn (Hard Abstention) hay không.
        """
        text_lower = text.lower()
        hard_refusal_patterns = [
            "chưa đủ cơ sở pháp lý để xác định",
            "không đủ dữ kiện để đưa ra kết luận",
            "từ chối đưa ra phán quyết",
            "tình trạng hồ sơ: không đủ dữ kiện",
            "không đủ căn cứ",
            "không thể kết luận chắc chắn"
        ]
        return any(p in text_lower for p in hard_refusal_patterns)

    def _parse_citations_for_lookup(self, text: str) -> List[Tuple[str, str]]:
        """
        Bóc tách cặp (Tên văn bản, Số Điều) từ văn bản câu trả lời để tra cứu trong Legal Store.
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
        for pattern, default_doc in doc_patterns:
            matches = re.findall(pattern, text, flags=re.IGNORECASE)
            for art_num in matches:
                key = (default_doc, art_num)
                if key not in seen:
                    seen.add(key)
                    results.append(key)
        return results

    def run(self, test_case: LegalTestCase) -> PipelineOutput:
        """
        Thực thi quy trình tạo nháp, kiểm chứng công cụ ngoài và hiệu chỉnh.
        """
        retrieved_contexts = self.retriever.retrieve(test_case.question)
        retrieved_titles = self.retriever.retrieve_titles(test_case.question)
        formatted_context = "\n\n".join(retrieved_contexts)

        # Bước 1: Generator sinh câu trả lời ban đầu (Initial Draft)
        gen_prompt = (
            f"Văn bản pháp luật tham chiếu:\n{formatted_context}\n\n"
            f"Tình huống pháp lý:\n{test_case.question}\n\n"
            f"Hãy phân tích và trả lời, kèm theo căn cứ điều khoản cụ thể."
        )
        initial_draft = self.llm_client.generate(
            prompt=gen_prompt,
            system_prompt="Bạn là Tác nhân Khởi tạo (Generator Agent).",
            cache_key=f"B3_Draft_{test_case.id}"
        )

        # Bước 2: Critique Agent đối soát CSDL nguồn luật
        parsed_cits = self._parse_citations_for_lookup(initial_draft)
        feedback_lines = []

        for doc_name, art_num in parsed_cits:
            record = self.legal_store.lookup_provision(doc_name, art_num)
            if record:
                content_snippet = record['content'][:120] + "..." if len(record['content']) > 120 else record['content']
                feedback_lines.append(f"[ĐỐI SOÁT CHUẨN] {record['dieu_luat']}: {content_snippet}")
            else:
                feedback_lines.append(f"[LỖI TRÍCH DẪN] Trích dẫn 'Điều {art_num}' không tồn tại trong cơ sở dữ liệu pháp luật gốc.")

        feedback_report = "\n".join(feedback_lines) if feedback_lines else "[ĐỐI SOÁT CHUẨN] Các điều khoản trích dẫn đều hợp lệ."

        # Bước 3: Reviser hoàn thiện câu trả lời cuối cùng
        rev_prompt = (
            f"Tình huống pháp lý:\n{test_case.question}\n\n"
            f"Bản nháp trước đó:\n{initial_draft}\n\n"
            f"Kết quả đối soát từ CSDL Nguồn Luật Gốc:\n{feedback_report}\n\n"
            f"Hãy hiệu chỉnh lại toàn bộ câu trả lời, loại bỏ các điều khoản sai hoặc bịa đặt, chỉ giữ lại các căn cứ chuẩn xác."
        )
        final_answer = self.llm_client.generate(
            prompt=rev_prompt,
            system_prompt="Bạn là Tác nhân Hiệu chỉnh (Reviser Agent). Hãy tối ưu hóa độ chính xác và trung thực của câu trả lời.",
            cache_key=f"B3_Final_{test_case.id}"
        )

        agent_outputs = (
            f"[Agent Generator - Initial Draft]:\n{initial_draft}\n\n"
            f"[Tool-Interactive Critic Feedback]:\n{feedback_report}\n\n"
            f"[Agent Reviser - Final Refinement]:\n{final_answer}"
        )

        extracted_citations = self._extract_citations(final_answer)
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