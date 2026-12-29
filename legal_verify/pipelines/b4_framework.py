"""B4: khung kiểm chứng đa tác nhân đầy đủ (① phân tích, ② tranh luận, ③④⑤ kiểm chứng + sửa, ⑥ cổng quyết định)."""
from dataclasses import asdict, replace

from legal_verify import debate as debate_engine
from legal_verify.hierarchy import find_conflicts
from legal_verify.pipelines.b1_rag import draft_answer
from legal_verify.pipelines.base import Answer, case_prompt, format_context, parse_final
from legal_verify.pipelines.common import RELATION_LAW, SeenArticles, TracingLLM, canonical_query
from legal_verify.prompts import ANALYZE_RULES, CONFIRM_RULES, ROLES
from legal_verify.qa_bridge import article_ranking
from legal_verify.refine import refine
from legal_verify.verify import internal_f_claim

MAX_REVISIONS = 2
MAX_CHECKS = 3  # số lần hỏi lượt kiểm điều kiện của b4_xn trước khi bác một lời từ chối


def analyze(llm, case):
    """Bước ① phân tích tình huống.

    Args:
        llm: có `chat_json`. case: Case.
    Returns:
        dict `facts` (list[str]), `relation` (khoá RELATION_LAW hoặc None), `event_date` (str hoặc None).
        JSON hỏng hoặc trường sai kiểu thì trường đó lấy giá trị rỗng/None. Lỗi `openai.APIError` nổi lên.
    """
    try:
        reply = llm.chat_json([{"role": "system", "content": ROLES["analyze"] + ANALYZE_RULES},
                               {"role": "user", "content": case_prompt(case)}])
    except ValueError:
        reply = {}
    if not isinstance(reply, dict):
        reply = {}
    facts, relation, date = reply.get("facts"), reply.get("relation"), reply.get("event_date")
    return {"facts": [f for f in facts if isinstance(f, str)] if isinstance(facts, list) else [],
            "relation": relation if isinstance(relation, str) and relation in RELATION_LAW else None,
            "event_date": date if isinstance(date, str) else None}


def apply_gate(answer, tau):
    """Cổng quyết định ⑥, hàm thuần: tính lại hoàn toàn từ `answer.trace["gate"]`.

    Args:
        answer: Answer của B4; không có `trace["gate"]` (vd tổng hợp hỏng JSON) thì trả nguyên.
        tau: ngưỡng F_claim; claim không kiểm được (`f_claim` None) thì không bị chặn bởi ngưỡng.
    Returns:
        Answer mới (claims, conclusion giữ nguyên) với `abstained`, `abstain_reason`, `trace["tau"]` đã đặt.
    """
    gate = answer.trace.get("gate")
    if gate is None:
        return answer
    f, unresolved, missing = gate["f_claim"], gate["conflicts_unresolved"], gate["missing_facts"]
    reasons = []
    if not answer.claims and not gate["model_abstained"]:
        reasons.append("Không có mệnh đề để kiểm chứng")  # câu trả lời trần không được qua cổng ở mọi τ
    if f is not None and f < tau:
        reasons.append(f"F_claim {f:.2f} < τ {tau:.2f}")
    if unresolved:
        reasons.append(f"{unresolved} xung đột luật chung – luật chuyên ngành chưa giải quyết")
    if missing:
        reasons.append("Thiếu dữ kiện: " + ", ".join(missing))
    abstained = gate["model_abstained"] or bool(reasons)
    # mô hình tự từ chối thì giữ lý do của nó (apply_gate không bao giờ ghi đè lý do đó)
    reason = answer.abstain_reason if gate["model_abstained"] else "; ".join(reasons)
    return replace(answer, abstained=abstained, abstain_reason=reason, trace={**answer.trace, "tau": tau})


def two_sources(llm, case, chunks, fields, missing):
    """Cổng "hai nguồn" của b4_xn: chỉ giữ lời từ chối khi một lượt kiểm ngoài tranh luận cũng báo thiếu.

    Hai loại lượt kiểm, đều đọc đủ đoạn trích của ba tác nhân và không thấy tranh luận hay câu trả lời: một phản biện độc lập (cùng prompt
    với tác nhân phản biện), rồi lượt kiểm điều kiện `CONFIRM_RULES`. Phản biện trong và ngoài tranh luận trùng ý vẫn chưa đủ, vì cùng một prompt.

    Args:
        chunks: đoạn trích mà bước tổng hợp đã đọc. fields: (claims, conclusion, abstained, reason) sau vòng sửa.
        missing: dữ kiện thiếu do phản biện trong tranh luận nêu.
    Returns:
        (fields, missing). Cho trả lời thì `abstained` False và missing rỗng; khi bản tổng hợp tự từ chối mà không lượt nào đồng ý thì
        fields là câu trả lời của lượt kiểm điều kiện. Lỗi `openai.APIError` nổi lên.
    """
    user = f"{format_context(chunks) if chunks else debate_engine.NO_CONTEXT}\n\n{case_prompt(case)}"
    critic = debate_engine._missing_facts(debate_engine._ask(llm, debate_engine.AGENT_SYSTEM["critic"], user))
    refused = fields[2]
    if refused and critic or not (refused or missing or critic):
        return fields, missing
    replies = []
    for n in range(MAX_CHECKS):  # mô hình có lúc bỏ sót nên hỏi lại; dấu cách cuối prompt để không trúng cache của lần trước
        reply = debate_engine._ask(llm, ROLES["answer"] + CONFIRM_RULES + " " * n, user)
        if not (reply and reply.get("abstain") is False):  # cũng báo thiếu, hoặc hỏng JSON: giữ lời từ chối
            return fields, missing or critic
        replies.append(reply)
    return parse_final(replies[0]) if refused else fields, ()


class FrameworkPipeline:
    """Cấu hình B4, các biến thể ablation (tắt ② `debate`, ③⑤ `verify`, ④ `hierarchy`, ⑥ `gate`) và b4_xn (`confirm`).

    `confirm`: cổng "hai nguồn" (`two_sources`): không lần từ chối nào dựa vào một nguồn duy nhất, và xung đột luật chung – luật
    chuyên ngành không còn là lý do từ chối. Tín hiệu gốc của B4 nằm ở `trace["gate_signals"]`.
    """

    def __init__(self, llm, retriever, store, k=5, tau=0.0, debate=True, verify=True, hierarchy=True, gate=True,
                 confirm=False, name="b4"):
        self.llm, self.retriever, self.store, self.k, self.tau = llm, retriever, store, k, tau
        self.debate, self.verify, self.hierarchy, self.gate, self.name = debate, verify, hierarchy, gate, name
        self.confirm = confirm

    def run(self, case):
        """Trả lời case; tổng hợp hỏng JSON thì error="invalid_json", không refine, không cổng.

        Raises:
            openai.APIError: lỗi API được để nổi lên cho vòng chạy xử lý.
        """
        before = self.llm.requests
        llm = TracingLLM(self.llm)
        first = article_ranking(self.retriever.search(canonical_query(case), self.k, date=case.event_date))
        analysis = analyze(llm, case)
        trace = {"analysis": analysis, "rounds": []}
        if self.debate:
            result = debate_engine.debate(llm, self.retriever, case, self.k, analysis)
            chunks, fields, missing = result.chunks, result.fields, result.missing_facts
            trace["debate"] = result.rounds
        else:
            chunks, fields = draft_answer(llm, self.retriever, case, self.k)
            missing = ()
        seen = SeenArticles()
        seen.add_chunks(chunks)
        if fields is None:
            return Answer(case.id, self.name, (), "", False, "", "invalid_json", trace={**trace, "calls": llm.log},
                          seen_articles=seen.keys(), first_retrieval=tuple(first), llm_requests=self.llm.requests - before)

        def hierarchy(claims):
            return find_conflicts(llm, self.retriever, case, analysis["relation"], claims, self.k, self.store)

        f_claim, conflicts = None, ()
        if self.verify:
            result = refine(llm, case, fields, chunks, self.store, MAX_REVISIONS,
                            hierarchy=hierarchy if self.hierarchy else None, seen=seen)
            fields, conflicts, f_claim = result.fields, result.conflicts, internal_f_claim(result.checks)
            trace["rounds"] = result.rounds
        elif self.hierarchy and fields[0] and not fields[2]:
            conflicts, shown = hierarchy(fields[0])
            seen.add_chunks(shown)
            seen.add_ids([c.special_citation for c in conflicts], self.store)
            trace["conflicts"] = [asdict(c) for c in conflicts]
        if self.confirm:
            trace["gate_signals"] = {"model_abstained": fields[2], "conflicts_unresolved": len(conflicts), "missing_facts": list(missing)}
            kept, missing = two_sources(llm, case, chunks, fields, missing)
            f_claim = f_claim if kept is fields else None  # câu trả lời của lượt kiểm chưa qua ③
            fields, conflicts = kept, ()
        claims, conclusion, abstained, reason = fields
        trace["gate"] = {"f_claim": f_claim, "conflicts_unresolved": len(conflicts), "missing_facts": list(missing),
                         "model_abstained": abstained}
        answer = Answer(case.id, self.name, claims, conclusion, abstained, reason, None,
                        trace={**trace, "calls": llm.log}, seen_articles=seen.keys(), first_retrieval=tuple(first),
                        llm_requests=self.llm.requests - before)
        return apply_gate(answer, self.tau) if self.gate else answer
