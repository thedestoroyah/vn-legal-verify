"""Kiểm thứ bậc luật ④: mệnh đề dựa BLDS trong khi luật chuyên ngành có quy định riêng (lex specialis), hoặc dựa một luật trong khi
nghị định, thông tư hướng dẫn luật đó quy định cụ thể hơn (chỉ khi kho có các văn bản này)."""
from legal_verify.pipelines.base import case_prompt, clean_citation, format_context
from legal_verify.pipelines.common import RELATION_LAW, search_laws, with_sub_laws
from legal_verify.prompts import HIERARCHY_RULES, ROLES
from legal_verify.qa_bridge import article_key
from legal_verify.verify import Conflict

GENERAL_LAW = "BLDS2015"


def _targets(citations, relation):
    """Các văn bản có thể đặt quy định riêng hoặc cụ thể hơn văn bản mà mệnh đề trích; rỗng thì không phải kiểm mệnh đề đó.

    Gồm luật chuyên ngành của `relation` nếu mệnh đề trích BLDS, và nghị định, thông tư hướng dẫn luật đó hoặc luật được trích
    (trừ văn bản mệnh đề đã trích).
    """
    cited = {c.partition("_")[0] for c in citations if "_" in c}
    special = {RELATION_LAW[relation]} if GENERAL_LAW in cited and relation in RELATION_LAW and relation != "dan_su" else set()
    return frozenset(special | (with_sub_laws(cited | special) - cited - special))


def find_conflicts(llm, retriever, case, relation, claims, k, store):
    """Tìm xung đột giữa từng claim và các văn bản ở `_targets` của nó.

    Args:
        relation: quan hệ pháp lý (khoá của RELATION_LAW); None, "dan_su" hoặc ngoài RELATION_LAW thì không đối chiếu luật chuyên ngành.
        claims: các claim {"text", "citations"}.
        k: số chunk đối chiếu mỗi ứng viên.
        store: ArticleStore để xác thực mã `special_citation`.
    Returns:
        (conflicts, shown): conflicts là tuple Conflict hợp lệ; shown là list chunk đã hiển thị
        (theo thứ tự claim, không trùng chunk_id). Không gọi LLM khi không ứng viên nào có chunk.
        JSON hỏng thì conflicts rỗng. Lỗi `openai.APIError` nổi lên.
    """
    targets = {i: laws for i, c in enumerate(claims) if (laws := _targets(c["citations"], relation))}
    candidates = list(targets)
    # riêng văn bản mệnh đề thường không kéo được Điều chuyên ngành nào lọt qua bộ lọc luật; kèm câu hỏi thì có
    chunks_of = {i: search_laws(retriever, f"{case.question} {claims[i]['text']}", k, case.event_date, targets[i])
                 for i in candidates}
    shown = list({c["chunk_id"]: c for i in candidates for c in chunks_of[i]}.values())
    if not shown:
        return (), []
    # chunk liệt kê riêng từng claim để LLM và bước lọc biết Điều nào thuộc claim nào
    listing = "\n\n".join(
        f"Mệnh đề {i}: {claims[i]['text']} (trích: {', '.join(claims[i]['citations'])})\n"
        f"Đoạn luật chuyên ngành của mệnh đề {i}:\n{format_context(chunks_of[i]) or '(không có)'}" for i in candidates)
    user = f"Tình huống:\n{case_prompt(case)}\n\n{listing}"
    try:
        reply = llm.chat_json([{"role": "system", "content": ROLES["hierarchy"] + HIERARCHY_RULES},
                               {"role": "user", "content": user}])
    except ValueError:  # JSON hỏng: coi như không có xung đột
        return (), shown
    items = reply.get("conflicts") if isinstance(reply, dict) else None
    conflicts = []
    for item in items if isinstance(items, list) else []:
        if not isinstance(item, dict):
            continue
        idx, cite, reason = item.get("claim_index"), item.get("special_citation"), item.get("reason")
        if type(idx) is not int or idx not in chunks_of or not isinstance(cite, str):
            continue
        cite = clean_citation(cite)
        if not store.exists(cite):
            continue
        if article_key(cite) not in {article_key(c["chunk_id"]) for c in chunks_of[idx]}:
            continue
        conflicts.append(Conflict(idx, cite, reason if isinstance(reason, str) else ""))
    return tuple(conflicts), shown
