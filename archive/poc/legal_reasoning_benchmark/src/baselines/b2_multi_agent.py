"""
Mô-đun cài đặt Baseline 2: Multi-Agent Debate (tái lập nguyên lý Du et al., ICML 2024).
Hiển thị rõ ràng chuỗi tư duy và vết phản biện từng vòng của từng tác nhân.
"""

import re
from typing import List, Dict, Any
from src.baselines.base import BasePipeline
from src.core.llm_client import UnifiedLLMClient
from src.core.retriever import SimpleHybridRetriever
from src.models.schemas import LegalTestCase, PipelineOutput


class MultiAgentDebatePipeline(BasePipeline):
    """
    Pipeline tái lập cơ chế tranh luận đa tác nhân qua các vòng đồng thuận.
    """

    def __init__(
        self,
        llm_client: UnifiedLLMClient,
        retriever: SimpleHybridRetriever,
        num_rounds: int = 2
    ) -> None:
        """
        Khởi tạo pipeline Multi-Agent Debate.

        Args:
            llm_client (UnifiedLLMClient): Client giao tiếp LLM.
            retriever (SimpleHybridRetriever): Bộ truy xuất văn bản luật.
            num_rounds (int): Số vòng tranh luận phản biện chéo (mặc định 2 vòng).
        """
        super().__init__(name="B2_MultiAgent_Debate")
        self.llm_client = llm_client
        self.retriever = retriever
        self.num_rounds = num_rounds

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
        Kiểm tra xem câu trả lời có chứa dấu hiệu từ chối hoặc cảnh báo thiếu dữ kiện không.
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
        Thực thi quy trình tranh luận đa tác nhân trên một tình huống pháp lý.
        """
        retrieved_contexts = self.retriever.retrieve(test_case.question)
        retrieved_titles = self.retriever.retrieve_titles(test_case.question)
        formatted_context = "\n\n".join(retrieved_contexts)

        # Agent 1 (Proposer): Đề xuất câu trả lời ban đầu
        agent1_prompt = (
            f"Văn bản pháp luật tham chiếu:\n{formatted_context}\n\n"
            f"Tình huống pháp lý:\n{test_case.question}\n\n"
            f"Hãy phân tích theo từng bước (Chain-of-Thought) và đưa ra lập luận kèm điều khoản viện dẫn."
        )
        agent1_system = "Bạn là Chuyên gia Pháp lý (Agent 1 - Proposer). Hãy đưa ra phân tích chặt chẽ."
        agent1_resp = self.llm_client.generate(
            prompt=agent1_prompt,
            system_prompt=agent1_system,
            cache_key=f"B2_A1_{test_case.id}"
        )

        # Agent 2 (Challenger): Phản biện lại quan điểm của Agent 1
        agent2_prompt = (
            f"Văn bản pháp luật tham chiếu:\n{formatted_context}\n\n"
            f"Tình huống pháp lý:\n{test_case.question}\n\n"
            f"Ý kiến của Agent 1:\n{agent1_resp}\n\n"
            f"Hãy xem xét kỹ lập luận của Agent 1, chỉ ra điểm chưa chặt chẽ, mâu thuẫn hoặc thiếu sót."
        )
        agent2_system = "Bạn là Luật sư Phản biện (Agent 2 - Challenger). Nhiệm vụ của bạn là rà soát lỗ hổng logic và xung đột luật."
        agent2_resp = self.llm_client.generate(
            prompt=agent2_prompt,
            system_prompt=agent2_system,
            cache_key=f"B2_A2_{test_case.id}"
        )

        # Judge (Synthesizer): Tổng hợp và đưa ra phán quyết cuối cùng
        judge_prompt = (
            f"Văn bản pháp luật tham chiếu:\n{formatted_context}\n\n"
            f"Tình huống pháp lý:\n{test_case.question}\n\n"
            f"Biên bản tranh luận:\n"
            f"[Agent 1]:\n{agent1_resp}\n\n"
            f"[Agent 2]:\n{agent2_resp}\n\n"
            f"Hãy đưa ra: 1. So sánh đánh giá; 2. Kết luận cuối cùng."
        )
        judge_system = "Bạn là Thẩm phán Trọng tài (Judge Synthesizer). Hãy tổng hợp tranh luận và đưa ra kết luận chuẩn xác nhất."
        final_raw_answer = self.llm_client.generate(
            prompt=judge_prompt,
            system_prompt=judge_system,
            cache_key=f"B2_Judge_{test_case.id}"
        )

        # Xây dựng chuỗi agent_outputs đúng chuẩn lưu vết QA records
        agent_outputs = (
            f"[Agent 1 - Proposer]:\n{agent1_resp}\n\n"
            f"[Agent 2 - Challenger (Vòng 1)]:\n{agent2_resp}\n\n"
            f"[Judge - Synthesizer Final]:\n{final_raw_answer}"
        )

        extracted_citations = self._extract_citations(final_raw_answer)
        is_abstained = self._check_abstention(final_raw_answer)

        return PipelineOutput(
            case_id=test_case.id,
            pipeline_name=self.name,
            raw_answer=final_raw_answer,
            extracted_citations=extracted_citations,
            is_abstained=is_abstained,
            retrieved_contexts=retrieved_contexts,
            execution_trace={
                "agent_outputs": agent_outputs,
                "retrieved": "; ".join(retrieved_titles)
            }
        )