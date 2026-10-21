"""B0: LLM trả lời trực tiếp một lượt, không có văn bản tham chiếu."""
from legal_verify.pipelines.base import Answer, case_prompt, parse_final
from legal_verify.prompts import BASE_RULES, ROLES

SYSTEM = ROLES["answer"] + BASE_RULES + "Không có văn bản tham chiếu; dùng hiểu biết của bạn."


class DirectPipeline:
    """Cấu hình B0: một lượt chat_json duy nhất."""
    name = "b0"

    def __init__(self, llm):
        self.llm = llm

    def run(self, case):
        """Trả lời case; JSON hỏng sau 2 lần thì trả Answer có error="invalid_json" (không ném lỗi).

        Raises:
            openai.APIError: lỗi API (vd 429 hết quota) được để nổi lên cho vòng chạy xử lý.
        """
        before = self.llm.requests
        messages = [{"role": "system", "content": SYSTEM}, {"role": "user", "content": case_prompt(case)}]
        try:
            claims, conclusion, abstained, reason = parse_final(self.llm.chat_json(messages))
            error = None
        except ValueError:
            claims, conclusion, abstained, reason, error = (), "", False, "", "invalid_json"
        return Answer(case.id, self.name, claims, conclusion, abstained, reason, error,
                      llm_requests=self.llm.requests - before)
