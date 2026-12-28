"""b4_v2, b4_v2x (Kế hoạch 7): bản rút gọn của B4, thay hai vòng tranh luận, tổng hợp và vòng sửa bằng một lượt phản biện độc lập."""
from dataclasses import replace

from legal_verify.debate import AGENT_SYSTEM, _ask, _missing_facts
from legal_verify.pipelines.b1_wide import WideRagPipeline
from legal_verify.pipelines.common import TracingLLM
from legal_verify.qa_bridge import load_llm


class LeanFrameworkPipeline(WideRagPipeline):
    """Cấu hình b4_v2: câu trả lời của b1_wide, rồi một tác nhân phản biện đọc cùng đoạn trích và không thấy câu trả lời.

    Từ chối khi bản trả lời tự từ chối hoặc phản biện nêu dữ kiện còn thiếu. Năm lượt gọi mỗi tình huống, bốn lượt đầu
    trùng cache của b1_wide.
    """
    name = "b4_v2"

    def __init__(self, llm, retriever, k=5, critic=None):
        super().__init__(llm, retriever, k)
        self.critic = critic or llm  # LLM của lượt phản biện

    def run(self, case):
        """Trả lời case; bản trả lời hỏng JSON thì error="invalid_json" và không gọi phản biện, phản biện hỏng JSON thì coi như không nêu gì.

        Raises:
            openai.APIError: lỗi API được để nổi lên cho vòng chạy xử lý.
        """
        before = self.llm.requests
        draft = super().run(case)
        if draft.error:
            return draft
        llm, asked = TracingLLM(self.critic), self.critic.requests
        # đúng phần đoạn trích và tình huống mà lượt trả lời đã đọc
        critic = _ask(llm, AGENT_SYSTEM["critic"], draft.trace["calls"][-1]["messages"][1]["content"])
        if self.critic is not self.llm:
            self.llm.requests += self.critic.requests - asked  # vòng chạy đếm lượt gọi qua LLM chính
        missing = _missing_facts(critic)
        trace = {**draft.trace, "calls": draft.trace["calls"] + llm.log, "critic": critic, "critic_model": self.critic.model,
                 "gate": {"model_abstained": draft.abstained, "missing_facts": list(missing)}}
        if missing and not draft.abstained:
            draft = replace(draft, abstained=True, abstain_reason="Thiếu dữ kiện: " + ", ".join(missing))
        return replace(draft, trace=trace, llm_requests=self.llm.requests - before)


class CrossCriticPipeline(LeanFrameworkPipeline):
    """Cấu hình b4_v2x: như b4_v2 nhưng lượt phản biện do một mô hình khác làm (biến môi trường CRITIC_BASE_URL, CRITIC_API_KEY, CRITIC_MODEL)."""
    name = "b4_v2x"

    def __init__(self, llm, retriever, k=5, critic=None):
        super().__init__(llm, retriever, k, critic or load_llm("CRITIC"))
