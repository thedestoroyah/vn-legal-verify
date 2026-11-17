"""B1+: B1 cộng một lượt tự phản tỉnh nội tại (model tự chấm ngữ cảnh và claim), không công cụ ngoài."""
import json

from legal_verify.pipelines.b1_rag import draft_answer
from legal_verify.pipelines.base import Answer, case_prompt, format_context, parse_final
from legal_verify.prompts import BASE_RULES, EXCERPTS_ONLY, ROLES
from legal_verify.qa_bridge import article_ranking

REFLECT_SYSTEM = (
    ROLES["reflect"] + "\n"
    "Với từng đoạn trích [mã] hãy xét có liên quan đến tình huống không; với từng claim (đánh số từ 0) hãy xét "
    "có được các đoạn trích hỗ trợ không; và xét xem nên từ chối vì thiếu căn cứ hay không.\n"
    "Chỉ trả về một đối tượng JSON, đúng schema:\n"
    '{"irrelevant": [mã đoạn trích không liên quan], "unsupported_claims": [chỉ số claim thiếu căn cứ], '
    '"should_abstain": bool, "notes": str}\n'
)
REVISE_SYSTEM = ROLES["revise"] + BASE_RULES + EXCERPTS_ONLY


def parse_reflection(raw, retrieved_ids, n_claims):
    """Chuẩn hoá JSON phản tỉnh: trường/phần tử sai kiểu coi là rỗng/False; mã irrelevant lạ và chỉ số claim ngoài khoảng bị bỏ."""
    irrelevant, unsupported = raw.get("irrelevant"), raw.get("unsupported_claims")
    should_abstain, notes = raw.get("should_abstain"), raw.get("notes")
    return {
        "irrelevant": [x for x in irrelevant if isinstance(x, str) and x in retrieved_ids] if isinstance(irrelevant, list) else [],
        "unsupported_claims": [x for x in unsupported if type(x) is int and 0 <= x < n_claims] if isinstance(unsupported, list) else [],
        "should_abstain": should_abstain if isinstance(should_abstain, bool) else False,
        "notes": notes if isinstance(notes, str) else "",
    }


class SelfReflectPipeline:
    """Cấu hình B1+: bản nháp như B1, rồi model tự rà soát và (nếu cần) sửa; không nhận ArticleStore hay công cụ nào."""
    name = "b1plus"

    def __init__(self, llm, retriever, k=5):
        self.llm, self.retriever, self.k = llm, retriever, k

    def run(self, case):
        """Trả lời case qua nháp -> phản tỉnh -> (sửa); `llm_requests` đếm cả ba lượt.

        Phản tỉnh hỏng JSON thì giữ bản nháp (trace["reflection"]=None); nháp hoặc sửa hỏng JSON thì error="invalid_json".

        Raises:
            openai.APIError: lỗi API được để nổi lên cho vòng chạy xử lý.
        """
        before = self.llm.requests
        chunks, fields = draft_answer(self.llm, self.retriever, case, self.k)
        ranking = tuple(article_ranking(chunks))
        trace = {"retrieved": [c["chunk_id"] for c in chunks]}

        def result(parsed, final_trace, error=None):
            claims, conclusion, abstained, reason = parsed
            return Answer(case.id, self.name, claims, conclusion, abstained, reason, error, trace=final_trace,
                          seen_articles=ranking, first_retrieval=ranking, llm_requests=self.llm.requests - before)

        if fields is None:
            return result(((), "", False, ""), trace, "invalid_json")
        draft = {"claims": list(fields[0]), "conclusion": fields[1], "abstain": fields[2], "abstain_reason": fields[3]}
        trace = {**trace, "draft": draft}
        context = format_context(chunks) + "\n\n" + case_prompt(case)
        draft_text = "Bản nháp (claim đánh số từ 0):\n" + "\n".join(
            f"{i}. {c['text']} {c['citations']}" for i, c in enumerate(fields[0])
        ) + f"\nKết luận: {fields[1]}\nTừ chối: {fields[2]} {fields[3]}"
        try:
            reflection = parse_reflection(self.llm.chat_json([
                {"role": "system", "content": REFLECT_SYSTEM},
                {"role": "user", "content": context + "\n\n" + draft_text}]),
                {c["chunk_id"] for c in chunks}, len(fields[0]))
        except ValueError:
            return result(fields, {**trace, "reflection": None, "revised": False})
        trace = {**trace, "reflection": reflection}
        if not (reflection["irrelevant"] or reflection["unsupported_claims"] or reflection["should_abstain"]):
            return result(fields, {**trace, "revised": False})
        kept = [c for c in chunks if c["chunk_id"] not in reflection["irrelevant"]]
        revise_user = (format_context(kept) + "\n\n" + case_prompt(case) + "\n\n" + draft_text
                       + "\n\nNhận xét tự rà soát: " + json.dumps(
                           {k: v for k, v in reflection.items() if k != "irrelevant"}, ensure_ascii=False))
        try:
            revised = parse_final(self.llm.chat_json([
                {"role": "system", "content": REVISE_SYSTEM}, {"role": "user", "content": revise_user}]))
        except ValueError:
            # giống lượt sửa của B3/B4: bản sửa hỏng thì giữ bản nháp
            return result(fields, {**trace, "revised": True, "revise_failed": True})
        return result(revised, {**trace, "revised": True})
