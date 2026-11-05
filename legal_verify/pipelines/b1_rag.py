"""B1: truy xuất một lần (naive RAG) rồi trả lời một lượt."""
from legal_verify.pipelines.base import Answer, case_prompt, format_context, parse_final
from legal_verify.pipelines.common import canonical_query
from legal_verify.prompts import BASE_RULES, ROLES
from legal_verify.qa_bridge import article_ranking

# Cùng prompt với B0 trừ câu "không có văn bản tham chiếu"; B1+ dùng lại nguyên văn.
SYSTEM = ROLES["answer"] + BASE_RULES + "Chỉ dựa vào các đoạn trích luật được cung cấp."


def draft_answer(llm, retriever, case, k):
    """Truy xuất rồi sinh bản nháp (bước chung của B1 và B1+).

    Args:
        llm: LLM có `chat_json`. retriever: có `search(query, k, date)`. case: Case. k: số chunk.
    Returns:
        (chunks, fields): fields là (claims, conclusion, abstained, reason) hoặc None nếu JSON hỏng 2 lần.
    Raises:
        openai.APIError: lỗi API được để nổi lên.
    """
    chunks = retriever.search(canonical_query(case), k, date=case.event_date)
    messages = [{"role": "system", "content": SYSTEM},
                {"role": "user", "content": format_context(chunks) + "\n\n" + case_prompt(case)}]
    try:
        return chunks, parse_final(llm.chat_json(messages))
    except ValueError:
        return chunks, None


class NaiveRagPipeline:
    """Cấu hình B1: tìm k chunk theo câu hỏi + dữ kiện, một lượt chat_json."""
    name = "b1"

    def __init__(self, llm, retriever, k=5):
        self.llm, self.retriever, self.k = llm, retriever, k

    def run(self, case):
        """Trả lời case; JSON hỏng sau 2 lần thì Answer có error="invalid_json" (không ném lỗi).

        Raises:
            openai.APIError: lỗi API (vd 429 hết quota) được để nổi lên cho vòng chạy xử lý.
        """
        before = self.llm.requests
        chunks, fields = draft_answer(self.llm, self.retriever, case, self.k)
        ranking = tuple(article_ranking(chunks))
        claims, conclusion, abstained, reason = fields or ((), "", False, "")
        return Answer(case.id, self.name, claims, conclusion, abstained, reason,
                      None if fields else "invalid_json",
                      trace={"retrieved": [c["chunk_id"] for c in chunks]},
                      seen_articles=ranking, first_retrieval=ranking, llm_requests=self.llm.requests - before)
