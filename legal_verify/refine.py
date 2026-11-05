"""Vòng sửa ③→⑤: kiểm chứng bản nháp bằng công cụ, rồi sửa theo danh sách lỗi (dùng chung B3 và B4)."""
from dataclasses import asdict, dataclass

from legal_verify.pipelines.base import case_prompt, format_context, parse_final
from legal_verify.prompts import BASE_RULES, EXCERPTS_ONLY, FIX_RULES, ROLES
from legal_verify.qa_bridge import article_key
from legal_verify.verify import _usable, check_citations, issue_lines, verify_claims

FIX_SYSTEM = ROLES["fix"] + BASE_RULES + EXCERPTS_ONLY + " " + FIX_RULES


@dataclass(frozen=True)
class RefineResult:
    """Kết quả vòng sửa: `fields` = (claims, conclusion, abstained, reason) cuối cùng; `checks`, `citation_issues`,
    `conflicts` là của vòng kiểm chứng cuối (rỗng nếu bản cuối không có claim hoặc từ chối);
    `revisions` số lượt sửa đã áp dụng; `rounds` là vết JSON hoá được của từng vòng."""
    fields: tuple
    checks: tuple
    citation_issues: tuple
    conflicts: tuple
    revisions: int
    rounds: list


def _draft_text(fields):
    claims, conclusion, abstained, reason = fields
    return "Bản nháp (claim đánh số từ 0):\n" + "\n".join(
        f"{i}. {c['text']} {c['citations']}" for i, c in enumerate(claims)
    ) + f"\nKết luận: {conclusion}\nTừ chối: {abstained} {reason}"


def _fix(llm, case, fields, chunks, store, lines, special):
    """Một lượt sửa; trả fields mới hoặc None nếu JSON hỏng (ValueError bị bắt ở đây, APIError nổi lên)."""
    ids = [cid for c in fields[0] for cid in c["citations"] if _usable(cid, store, case.event_date)]
    ids += [cid for cid in special if store.exists(cid)]
    articles = {article_key(cid): store.article_text(cid) for cid in ids}
    block = "\n\n".join(f"[{k}] {t}" for k, t in articles.items()) or "(không có)"
    user = (format_context(chunks) + "\n\nToàn văn các Điều liên quan:\n" + block + "\n\n" + case_prompt(case)
            + "\n\n" + _draft_text(fields) + "\n\nLỗi cần sửa:\n" + "\n".join(lines))
    try:
        return parse_final(llm.chat_json([{"role": "system", "content": FIX_SYSTEM},
                                          {"role": "user", "content": user}]))
    except ValueError:
        return None


def refine(llm, case, fields, chunks, store, max_revisions=2, hierarchy=None, seen=None):
    """Kiểm chứng rồi sửa bản nháp tối đa `max_revisions` lần.

    Args:
        llm: TracingLLM (hoặc LLM) có `chat_json`. fields: (claims, conclusion, abstained, reason) của bản nháp.
        chunks: chunk đã truy xuất cho bản nháp. store: ArticleStore.
        hierarchy: tuỳ chọn, claims -> (conflicts, chunk đã hiển thị).
        seen: SeenArticles tuỳ chọn, được bổ sung các Điều đã gửi vào prompt.
    Returns:
        RefineResult. Bản nháp không có claim hoặc từ chối (kể cả bản sửa chuyển sang từ chối) thì dừng,
        không kiểm chứng; lượt sửa hỏng JSON thì giữ bản trước.
    Raises:
        openai.APIError: lỗi API nổi lên nguyên vẹn.
    """
    rounds, revisions = [], 0
    issues = checks = conflicts = ()
    for r in range(max_revisions + 1):
        claims, _, abstained, _ = fields
        if not claims or abstained:
            issues = checks = conflicts = ()
            break
        issues = check_citations(claims, store, case.event_date)
        checks = verify_claims(llm, case, claims, store)
        conflicts, shown = hierarchy(claims) if hierarchy else ((), [])
        rounds.append({"claims": [{**c, "citations": list(c["citations"])} for c in claims],
                       "citation_issues": [asdict(i) for i in issues], "checks": [asdict(c) for c in checks],
                       "conflicts": [asdict(c) for c in conflicts]})
        special = [c.special_citation for c in conflicts]
        if seen is not None:
            # chỉ tính Điều thật sự được gửi: mã trích dẫn phải còn dùng được, special_citation chỉ cần tồn tại
            seen.add_ids([cid for c in claims for cid in c["citations"] if _usable(cid, store, case.event_date)]
                         + special, store)
            seen.add_chunks(shown)
        if not (issues or conflicts or any(c.label != "supported" for c in checks)) or r == max_revisions:
            break
        fixed = _fix(llm, case, fields, chunks, store, issue_lines(claims, issues, checks, conflicts), special)
        if fixed is None:
            break
        fields, revisions = fixed, revisions + 1
    return RefineResult(fields, tuple(checks), tuple(issues), tuple(conflicts), revisions, rounds)
