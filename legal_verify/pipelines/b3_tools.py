"""B3: bản nháp như B1, rồi vòng sửa có công cụ kiểm chứng (kiểu CRITIC, tối đa K lần sửa)."""
from legal_verify.pipelines.b1_rag import draft_answer
from legal_verify.pipelines.base import Answer
from legal_verify.pipelines.common import SeenArticles, TracingLLM
from legal_verify.qa_bridge import article_ranking
from legal_verify.refine import refine


class ToolVerifyPipeline:
    """Cấu hình B3: nháp (trùng B1) -> kiểm mã trích dẫn + NLI từng claim -> sửa, lặp tối đa `max_revisions` lần."""
    name = "b3"

    def __init__(self, llm, retriever, store, k=5, max_revisions=2):
        self.llm, self.retriever, self.store, self.k, self.max_revisions = llm, retriever, store, k, max_revisions

    def run(self, case):
        """Trả lời case; nháp hỏng JSON thì error="invalid_json" và không sửa.

        Raises:
            openai.APIError: lỗi API được để nổi lên cho vòng chạy xử lý.
        """
        before = self.llm.requests
        llm = TracingLLM(self.llm)
        chunks, fields = draft_answer(llm, self.retriever, case, self.k)
        seen = SeenArticles()
        seen.add_chunks(chunks)
        trace = {"retrieved": [c["chunk_id"] for c in chunks], "rounds": []}
        if fields is None:
            claims, conclusion, abstained, reason, error = (), "", False, "", "invalid_json"
        else:
            result = refine(llm, case, fields, chunks, self.store, self.max_revisions, seen=seen)
            (claims, conclusion, abstained, reason), error = result.fields, None
            trace["rounds"] = result.rounds
        return Answer(case.id, self.name, claims, conclusion, abstained, reason, error,
                      trace={**trace, "calls": llm.log}, seen_articles=seen.keys(),
                      first_retrieval=tuple(article_ranking(chunks)), llm_requests=self.llm.requests - before)
