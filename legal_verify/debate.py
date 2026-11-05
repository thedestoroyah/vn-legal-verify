"""Động cơ tranh luận ② (spec §5): 3 tác nhân vai trò x 2 vòng, mỗi tác nhân tự truy xuất, rồi một lượt tổng hợp."""
import json
from dataclasses import dataclass

from legal_verify.pipelines.base import case_prompt, format_context, parse_final
from legal_verify.pipelines.common import RELATION_LAW, canonical_query, search_laws
from legal_verify.prompts import AGENT_RULES, BASE_RULES, QUERY_PERSPECTIVES, QUERY_RULES, ROLES

AGENTS = ("general", "special", "critic")
DEFAULT_LAWS = {"general": frozenset({"BLDS2015"}), "special": frozenset({"LTM2005", "LDN2020", "BLLD2019"}),
                "critic": None}
NO_CONTEXT = "(không có đoạn trích)"
POOL = 50  # số chunk lấy trước khi lọc theo luật


@dataclass(frozen=True)
class DebateResult:
    """Kết quả tranh luận: fields (claims, conclusion, abstained, reason) hoặc None nếu tổng hợp hỏng;
    missing_facts của critic; chunks (hợp, không trùng chunk_id); rounds (JSON hoá được, đưa vào trace)."""
    fields: tuple | None
    missing_facts: tuple[str, ...]
    chunks: list[dict]
    rounds: dict


def _law_filter(agent, analysis):
    relation = (analysis or {}).get("relation")
    if agent == "special" and relation in RELATION_LAW and relation != "dan_su":
        return frozenset({RELATION_LAW[relation]})
    return DEFAULT_LAWS[agent]


def _ask(llm, system, user):
    """Một lượt chat_json; JSON hỏng hoặc không phải dict thì None. Lỗi API nổi lên."""
    try:
        reply = llm.chat_json([{"role": "system", "content": system}, {"role": "user", "content": user}])
    except ValueError:
        return None
    return reply if isinstance(reply, dict) else None


def _query(llm, agent, case):
    reply = _ask(llm, ROLES["query"] + QUERY_PERSPECTIVES[agent] + QUERY_RULES, case_prompt(case))
    q = reply.get("query") if reply else None
    return q.strip() if isinstance(q, str) and q.strip() else canonical_query(case)


def _others_block(round1, agent):
    lines = [f"- {a}: {json.dumps(round1[a], ensure_ascii=False)}" for a in AGENTS if a != agent and a in round1]
    return "Lập trường vòng 1 của các tác nhân khác:\n" + ("\n".join(lines) if lines else "(không có)")


def _missing_facts(*positions):
    """Lấy missing_facts từ lập trường đầu tiên có mặt; chỉ giữ chuỗi không rỗng, sai kiểu coi là rỗng."""
    pos = next((p for p in positions if p is not None), {})
    raw = pos.get("missing_facts")
    return tuple(x for x in raw if isinstance(x, str) and x) if isinstance(raw, list) else ()


def debate(llm, retriever, case, k, analysis=None):
    """Chạy tranh luận 10 lượt: 3 truy vấn, 3 tác nhân vòng 1, 3 tác nhân vòng 2, 1 tổng hợp.

    Args:
        llm: có `chat_json` (thường là TracingLLM). retriever: có `search`. case: Case. k: số chunk mỗi tác nhân.
        analysis: dict có thể chứa "relation" (B4); thuộc RELATION_LAW và khác "dan_su" thì `special` chỉ lọc luật đó.
    Returns:
        DebateResult.
    Raises:
        openai.APIError: lỗi API nổi lên; chỉ ValueError (JSON hỏng) được xử lý.
    """
    queries = {a: _query(llm, a, case) for a in AGENTS}
    own = {a: search_laws(retriever, queries[a], k, case.event_date, _law_filter(a, analysis), POOL) for a in AGENTS}
    chunks = list({c["chunk_id"]: c for a in AGENTS for c in own[a]}.values())  # dict giữ thứ tự thấy đầu
    base = case_prompt(case)

    def position(agent, extra=""):
        context = format_context(own[agent]) if own[agent] else NO_CONTEXT
        return _ask(llm, ROLES[f"agent_{agent}"] + AGENT_RULES, context + "\n\n" + base + extra)

    round1 = {a: p for a in AGENTS if (p := position(a)) is not None}
    round2 = {a: p for a in AGENTS if (p := position(a, "\n\n" + _others_block(round1, a))) is not None}
    latest = {a: round2.get(a, round1.get(a)) for a in AGENTS}
    stances = "\n".join(f"- {a}: {json.dumps(p, ensure_ascii=False)}" for a, p in latest.items() if p is not None)
    user = (format_context(chunks) if chunks else NO_CONTEXT) + "\n\n" + base + "\n\nLập trường của các tác nhân:\n" + stances
    final = _ask(llm, ROLES["synthesize"] + BASE_RULES, user)
    return DebateResult(parse_final(final) if final is not None else None,
                        _missing_facts(round2.get("critic"), round1.get("critic")), chunks,
                        {"queries": queries, "round1": round1, "round2": round2})
