"""Động cơ tranh luận ② (spec §5): 3 tác nhân vai trò x 2 vòng, mỗi tác nhân tự truy xuất, rồi một lượt tổng hợp."""
import json
from dataclasses import dataclass

from legal_verify.pipelines.base import case_prompt, format_context, parse_final
from legal_verify.pipelines.common import RELATION_LAW, canonical_query, search_laws, with_sub_laws
from legal_verify.prompts import (AGENT_RULES, BASE_RULES, CRITIC_RULES, EXCERPTS_ONLY, QUERY_PERSPECTIVES, QUERY_RULES, ROLES,
                                  ROUND2_TASK)

AGENTS = ("general", "special", "critic")
DEFAULT_LAWS = {"general": frozenset({"BLDS2015"}), "special": frozenset({"LTM2005", "LDN2020", "BLLD2019"}),
                "critic": None}
NO_CONTEXT = "(không có đoạn trích)"
POOL = 50  # số chunk lấy trước khi lọc theo luật
AGENT_SYSTEM = {"general": ROLES["agent_general"] + AGENT_RULES, "special": ROLES["agent_special"] + AGENT_RULES,
                "critic": ROLES["agent_critic"] + CRITIC_RULES}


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
        return with_sub_laws({RELATION_LAW[relation]})
    laws = DEFAULT_LAWS[agent]
    return laws and with_sub_laws(laws)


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


def _stance(agent, position):
    """JSON lập trường để đưa vào prompt; `missing_facts` chỉ thuộc critic, mô hình tự thêm ở tác nhân khác thì bỏ."""
    shown = position if agent == "critic" else {k: v for k, v in position.items() if k != "missing_facts"}
    return json.dumps(shown, ensure_ascii=False)


def _round2_block(round1, agent):
    """Phần thêm vào user prompt vòng 2: lập trường vòng 1 của chính `agent` (nếu có), của hai tác nhân kia, rồi câu nhiệm vụ."""
    own = f"Lập trường vòng 1 của bạn:\n{_stance(agent, round1[agent])}\n\n" if agent in round1 else ""
    lines = [f"- {a}: {_stance(a, round1[a])}" for a in AGENTS if a != agent and a in round1]
    others = "\n".join(lines) if lines else "(không có)"
    return f"{own}Lập trường vòng 1 của các tác nhân khác:\n{others}\n\n{ROUND2_TASK}"


def _missing_facts(*positions):
    """Lấy missing_facts từ lập trường đầu tiên có trường này dạng list (kể cả [], nghĩa là đã giải quyết).

    Args:
        positions: lập trường theo thứ tự ưu tiên; None (lượt hỏng), thiếu khoá hoặc sai kiểu thì xét lập trường kế.
    Returns:
        Tuple chuỗi không rỗng; không lập trường nào dùng được thì ().
    """
    for pos in positions:
        raw = pos.get("missing_facts") if pos else None
        if isinstance(raw, list):
            return tuple(x for x in raw if isinstance(x, str) and x)
    return ()


def agent_retrieval(llm, retriever, case, k, analysis=None):
    """Ba truy vấn theo vai rồi truy xuất riêng cho từng tác nhân (bước đầu của tranh luận, dùng lại ở `b1_wide`).

    Args:
        như `debate`.
    Returns:
        (queries, own, chunks): queries {tác nhân: truy vấn}; own {tác nhân: list chunk đã lọc theo luật};
        chunks là hợp các chunk, bỏ trùng chunk_id, giữ thứ tự thấy đầu (đúng tập bước tổng hợp nhận).
    Raises:
        openai.APIError: lỗi API nổi lên.
    """
    queries = {a: _query(llm, a, case) for a in AGENTS}
    own = {a: search_laws(retriever, queries[a], k, case.event_date, _law_filter(a, analysis), POOL) for a in AGENTS}
    chunks = list({c["chunk_id"]: c for a in AGENTS for c in own[a]}.values())  # dict giữ thứ tự thấy đầu
    return queries, own, chunks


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
    queries, own, chunks = agent_retrieval(llm, retriever, case, k, analysis)
    base = case_prompt(case)

    def position(agent, extra=""):
        context = format_context(own[agent]) if own[agent] else NO_CONTEXT
        return _ask(llm, AGENT_SYSTEM[agent], context + "\n\n" + base + extra)

    round1 = {a: p for a in AGENTS if (p := position(a)) is not None}
    round2 = {a: p for a in AGENTS if (p := position(a, "\n\n" + _round2_block(round1, a))) is not None}
    latest = {a: round2.get(a, round1.get(a)) for a in AGENTS}
    stances = "\n".join(f"- {a}: {_stance(a, p)}" for a, p in latest.items() if p is not None)
    user = (format_context(chunks) if chunks else NO_CONTEXT) + "\n\n" + base + "\n\nLập trường của các tác nhân:\n" + stances
    final = _ask(llm, ROLES["synthesize"] + BASE_RULES + EXCERPTS_ONLY, user)
    return DebateResult(parse_final(final) if final is not None else None,
                        _missing_facts(round2.get("critic"), round1.get("critic")), chunks,
                        {"queries": queries, "round1": round1, "round2": round2})
