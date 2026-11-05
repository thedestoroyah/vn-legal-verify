"""B2: tranh luận nhiều tác nhân (3 vai x 2 vòng + tổng hợp), mỗi tác nhân tự truy xuất."""
from legal_verify.debate import debate
from legal_verify.pipelines.base import Answer
from legal_verify.pipelines.common import SeenArticles, TracingLLM, canonical_query
from legal_verify.qa_bridge import article_ranking


class DebatePipeline:
    """Cấu hình B2: `first_retrieval` từ một lượt tìm chuẩn (không đưa vào prompt), rồi `debate`."""
    name = "b2"

    def __init__(self, llm, retriever, k=5):
        self.llm, self.retriever, self.k = llm, retriever, k

    def run(self, case):
        """Trả lời case; tổng hợp hỏng JSON thì error="invalid_json".

        Raises:
            openai.APIError: lỗi API được để nổi lên cho vòng chạy xử lý.
        """
        before = self.llm.requests
        llm = TracingLLM(self.llm)
        first = article_ranking(self.retriever.search(canonical_query(case), self.k, date=case.event_date))
        result = debate(llm, self.retriever, case, self.k)
        seen = SeenArticles()
        seen.add_chunks(result.chunks)
        claims, conclusion, abstained, reason = result.fields or ((), "", False, "")
        return Answer(case.id, self.name, claims, conclusion, abstained, reason,
                      None if result.fields else "invalid_json",
                      trace={"debate": result.rounds, "calls": llm.log}, seen_articles=seen.keys(),
                      first_retrieval=tuple(first), llm_requests=self.llm.requests - before)
