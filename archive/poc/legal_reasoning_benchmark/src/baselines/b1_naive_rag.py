"""
Mô-đun cài đặt Baseline 1: Naive RAG.
Thực hiện truy xuất văn bản tương đồng (Hybrid Search) và đưa vào ngữ cảnh sinh câu trả lời.
"""

import re
from typing import List
from src.baselines.base import BasePipeline
from src.core.llm_client import UnifiedLLMClient
from src.core.retriever import SimpleHybridRetriever
from src.models.schemas import LegalTestCase, PipelineOutput


class NaiveRAGPipeline(BasePipeline):
    """
    Pipeline RAG truyền thống (Single-Agent, không có tầng phản biện hay kiểm chứng ngoài).
    """

    def __init__(
        self,
        llm_client: UnifiedLLMClient,
        retriever: SimpleHybridRetriever
    ) -> None:
        """
        Khởi tạo pipeline Naive RAG.

        Args:
            llm_client (UnifiedLLMClient): Client điều phối LLM.
            retriever (SimpleHybridRetriever): Bộ truy xuất văn bản luật.
        """
        super().__init__(name="B1_Naive_RAG")
        self.llm_client = llm_client
        self.retriever = retriever

    def _extract_citations(self, text: str) -> List[str]:
        """
        Trích xuất nhanh các số hiệu Điều/Khoản trong văn bản câu trả lời.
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
        Kiểm tra xem câu trả lời có từ chối an toàn (Hard Abstention) hay không.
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

    def run(self, test_case: LegalTestCase) -> PipelineOutput:
        """
        Thực thi quy trình Naive RAG cho một tình huống pháp lý.
        """
        # Bước 1: Truy xuất tài liệu liên quan
        retrieved_contexts = self.retriever.retrieve(test_case.question)
        retrieved_titles = self.retriever.retrieve_titles(test_case.question)
        formatted_context = "\n\n".join(retrieved_contexts)

        # Bước 2: Chuẩn bị Prompt ghép ngữ cảnh
        system_prompt = (
            "Bạn là một chuyên gia pháp lý Việt Nam. Hãy trả lời câu hỏi pháp lý "
            "dựa trên các đoạn văn bản luật được cung cấp dưới đây. Nếu thông tin "
            "trong ngữ cảnh không đủ để kết luận chắc chắn, hãy nêu rõ điều kiện hoặc từ chối kết luận."
        )

        user_prompt = (
            f"Văn bản pháp luật tham chiếu:\n{formatted_context}\n\n"
            f"Tình huống pháp lý:\n{test_case.question}\n\n"
            f"Hãy phân tích và đưa ra kết luận kèm theo trích dẫn chính xác."
        )

        # Bước 3: Sinh câu trả lời
        raw_answer = self.llm_client.generate(
            prompt=user_prompt,
            system_prompt=system_prompt,
            cache_key=f"B1_{test_case.id}"
        )
        extracted_citations = self._extract_citations(raw_answer)
        is_abstained = self._check_abstention(raw_answer)

        return PipelineOutput(
            case_id=test_case.id,
            pipeline_name=self.name,
            raw_answer=raw_answer,
            extracted_citations=extracted_citations,
            is_abstained=is_abstained,
            retrieved_contexts=retrieved_contexts,
            execution_trace={
                "system_prompt": system_prompt,
                "user_prompt": user_prompt,
                "retrieved_count": len(retrieved_contexts),
                "retrieved": "; ".join(retrieved_titles),
                "agent_outputs": "N/A (Single-Agent Pipeline)"
            }
        )

