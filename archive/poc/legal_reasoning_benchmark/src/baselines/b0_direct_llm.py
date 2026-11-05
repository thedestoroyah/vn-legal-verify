"""
Mô-đun cài đặt Baseline 0: Direct LLM.
Thực hiện suy luận trực tiếp thông qua Chain-of-Thought không có tri thức bổ trợ ngoài.
"""

import re
from typing import List
from src.baselines.base import BasePipeline
from src.core.llm_client import UnifiedLLMClient
from src.models.schemas import LegalTestCase, PipelineOutput


class DirectLLMPipeline(BasePipeline):
    """
    Pipeline đối chứng cơ bản: Gọi trực tiếp LLM kèm CoT (Zero-shot).
    """

    def __init__(self, llm_client: UnifiedLLMClient) -> None:
        """
        Khởi tạo pipeline Direct LLM.

        Args:
            llm_client (UnifiedLLMClient): Đối tượng client điều phối LLM.
        """
        super().__init__(name="B0_Direct_LLM")
        self.llm_client = llm_client

    def _extract_citations(self, text: str) -> List[str]:
        """
        Trích xuất nhanh các số hiệu Điều/Khoản xuất hiện trong câu trả lời.
        """
        pattern = r"(Điều\s+[\d\-]+(?:\s+BLDS(?:\s+2015)?|\s+Bộ\s+luật\s+Dân\s+sự(?:\s+2015)?|\s+Luật\s+Thương\s+mại(?:\s+2005)?|\s+Luật\s+Doanh\s+nghiệp(?:\s+2020)?|\s+Bộ\s+luật\s+Lao\s+động(?:\s+2019)?|\s+BLTTDS(?:\s+2015)?)?)"
        matches = re.findall(pattern, text, flags=re.IGNORECASE)
        # Loại bỏ trùng lặp nhưng giữ thứ tự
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
        Thực thi câu hỏi pháp lý qua Direct LLM.
        """
        system_prompt = (
            "Bạn là một chuyên gia pháp lý Việt Nam. Hãy giải quyết tình huống pháp lý "
            "dưới đây bằng cách suy luận từng bước (Chain-of-Thought), chỉ rõ căn cứ "
            "Điều/Khoản và văn bản luật áp dụng."
        )

        user_prompt = f"Tình huống pháp lý:\n{test_case.question}\n\nHãy phân tích và đưa ra kết luận chính xác."

        raw_answer = self.llm_client.generate(
            prompt=user_prompt,
            system_prompt=system_prompt,
            cache_key=f"B0_{test_case.id}"
        )
        extracted_citations = self._extract_citations(raw_answer)
        is_abstained = self._check_abstention(raw_answer)

        return PipelineOutput(
            case_id=test_case.id,
            pipeline_name=self.name,
            raw_answer=raw_answer,
            extracted_citations=extracted_citations,
            is_abstained=is_abstained,
            retrieved_contexts=[],
            execution_trace={
                "system_prompt": system_prompt,
                "user_prompt": user_prompt,
                "agent_outputs": "N/A (Single-Agent Pipeline)",
                "retrieved": "N/A"
            }
        )