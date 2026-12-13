"""b1_wide (Kế hoạch 4, thực nghiệm bổ sung): RAG một tác nhân đọc đúng tập đoạn trích mà ba tác nhân của B2 truy xuất.

Khác B2 chỉ ở chỗ không có hai vòng tranh luận và lập trường; khác B1 chỉ ở tập đoạn trích (gộp của ba truy vấn theo vai).
"""
from legal_verify.debate import agent_retrieval
from legal_verify.pipelines.b1_rag import SYSTEM
from legal_verify.pipelines.base import Answer, case_prompt, format_context, parse_final
from legal_verify.pipelines.common import SeenArticles, TracingLLM, canonical_query
from legal_verify.qa_bridge import article_ranking


class WideRagPipeline:
    """Cấu hình b1_wide: 3 truy vấn theo vai (trúng cache của B2), truy xuất như B2, một lượt trả lời bằng prompt B1."""
    name = "b1_wide"

    def __init__(self, llm, retriever, k=5):
        self.llm, self.retriever, self.k = llm, retriever, k

    def run(self, case):
        """Trả lời case; JSON hỏng sau 2 lần thì error="invalid_json" (không ném lỗi).

        Raises:
            openai.APIError: lỗi API được để nổi lên cho vòng chạy xử lý.
        """
        before = self.llm.requests
        llm = TracingLLM(self.llm)
        first = article_ranking(self.retriever.search(canonical_query(case), self.k, date=case.event_date))
        queries, _, chunks = agent_retrieval(llm, self.retriever, case, self.k)
        messages = [{"role": "system", "content": SYSTEM},
                    {"role": "user", "content": format_context(chunks) + "\n\n" + case_prompt(case)}]
        try:
            fields = parse_final(llm.chat_json(messages))
        except ValueError:
            fields = None
        seen = SeenArticles()
        seen.add_chunks(chunks)
        claims, conclusion, abstained, reason = fields or ((), "", False, "")
        return Answer(case.id, self.name, claims, conclusion, abstained, reason,
                      None if fields else "invalid_json",
                      trace={"queries": queries, "retrieved": [c["chunk_id"] for c in chunks], "calls": llm.log},
                      seen_articles=seen.keys(), first_retrieval=tuple(first), llm_requests=self.llm.requests - before)
