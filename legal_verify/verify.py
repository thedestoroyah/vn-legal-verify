"""Kiểm chứng 2 tầng ③: kiểm mã trích dẫn bằng code, rồi NLI từng mệnh đề bằng LLM kèm kiểm câu trích."""
from dataclasses import dataclass

from legal_verify.pipelines.base import case_prompt, clean_citation
from legal_verify.prompts import ROLES, VERIFY_RULES
from legal_verify.qa_bridge import article_key
from legal_verify.scoring import judge
from legal_verify.scoring.judge import LABELS, normalize


@dataclass(frozen=True)
class CitationIssue:
    """Lỗi của một mã trích dẫn trong claim `claim_index`."""
    claim_index: int
    citation: str
    problem: str


@dataclass(frozen=True)
class ClaimCheck:
    """Kết quả kiểm chứng claim `index`; `source` là mã Điều hoặc "facts"."""
    index: int
    label: str
    quote: str
    source: str
    quote_ok: bool


@dataclass(frozen=True)
class Conflict:
    """Xung đột giữa claim `claim_index` và Điều đặc biệt `special_citation` (Task 5 tạo, Task 3 tiêu thụ)."""
    claim_index: int
    special_citation: str
    reason: str


def _law_id(cid):
    return cid.partition("_Dieu")[0]


def _usable(cid, store, date):
    """Mã tồn tại và luật còn hiệu lực tại date (kiểm exists trước để không KeyError với luật lạ)."""
    return store.exists(cid) and store.in_force(_law_id(cid), date)


def check_citations(claims, store, date):
    """Kiểm từng mã trích dẫn của từng claim bằng code.

    Args:
        claims: dãy dict có "citations".
        store: ArticleStore.
        date: ngày sự kiện YYYY-MM-DD (hoặc None).

    Returns:
        Tuple CitationIssue: mã không tồn tại ("không tồn tại") hoặc luật hết/chưa hiệu lực tại date ("hiệu lực").
    """
    issues = []
    for i, claim in enumerate(claims):
        for cid in claim["citations"]:
            if not store.exists(cid):
                issues.append(CitationIssue(i, cid, "mã trích dẫn không tồn tại trong kho văn bản"))
            elif not store.in_force(_law_id(cid), date):
                issues.append(CitationIssue(i, cid, f"luật không có hiệu lực tại ngày {date}"))
    return tuple(issues)


def _quote_ok(quote, source, facts, own):
    """Câu trích đủ dài (>= judge.MIN_QUOTE_CHARS, đọc lúc gọi) và là chuỗi con (sau chuẩn hoá) của dữ kiện hoặc của Điều trong `own`."""
    haystack = facts if source == "facts" else own.get(article_key(source))
    q = normalize(quote)
    return bool(q) and len(q) >= judge.MIN_QUOTE_CHARS and haystack is not None and q in normalize(haystack)


def _check(index, raw, facts, own):
    """ClaimCheck từ mục phản hồi (None hoặc hỏng thì not_enough rỗng); nhãn hạ về not_enough nếu câu trích sai.

    `own`: {mã Điều: toàn văn} của các Điều dùng được mà chính claim trích.
    """
    if not isinstance(raw, dict):
        return ClaimCheck(index, "not_enough", "", "", False)
    quote = raw["quote"] if isinstance(raw.get("quote"), str) else ""
    source = clean_citation(raw["source"]) if isinstance(raw.get("source"), str) else ""
    label = raw.get("label") if raw.get("label") in LABELS else "not_enough"
    ok = _quote_ok(quote, source, facts, own)
    return ClaimCheck(index, label if ok else "not_enough", quote, source, ok)


def verify_claims(llm, case, claims, store):
    """Một lượt LLM-NLI cho mọi claim; câu trích được kiểm bằng code.

    Chỉ gửi toàn văn Điều tồn tại và còn hiệu lực tại case.event_date trong citations của claims. Câu trích từ Điều
    chỉ hợp lệ nếu Điều đó thuộc các mã dùng được của chính claim, để mã bịa không qua được nhờ Điều của claim khác.

    Returns:
        Tuple ClaimCheck dài bằng len(claims); claim thiếu/hỏng trong phản hồi, hoặc JSON hỏng, thành not_enough.
        `claims` rỗng thì trả () mà không gọi LLM.
    """
    if not claims:
        return ()
    sent = {}
    for claim in claims:
        for cid in claim["citations"]:
            key = article_key(cid)
            if key not in sent and _usable(cid, store, case.event_date):
                sent[key] = store.article_text(cid)
    block = "\n\n".join(f"[{k}] {t}" for k, t in sent.items()) or "(không có)"
    listing = "\n".join(f"{i}. {c['text']} (căn cứ: {', '.join(c['citations']) or 'không có'})"
                        for i, c in enumerate(claims))
    user = f"Tình huống:\n{case_prompt(case)}\n\nVăn bản luật:\n{block}\n\nCác mệnh đề cần kiểm chứng:\n{listing}"
    facts = case_prompt(case)
    try:
        reply = llm.chat_json([{"role": "system", "content": ROLES["verify"] + VERIFY_RULES},
                               {"role": "user", "content": user}])
    except ValueError:  # JSON hỏng sau các lần thử: coi như không kiểm chứng được
        reply = {}
    items = reply.get("claims")
    by_index = {}
    for item in items if isinstance(items, list) else []:
        idx = item.get("index") if isinstance(item, dict) else None
        if type(idx) is int and 0 <= idx < len(claims):
            by_index.setdefault(idx, item)  # trùng index: lấy mục đầu
    return tuple(_check(i, by_index.get(i), facts,
                        {article_key(cid): sent[article_key(cid)] for cid in claims[i]["citations"]
                         if _usable(cid, store, case.event_date)})
                 for i in range(len(claims)))


def internal_f_claim(checks):
    """Tỉ lệ claim `supported`; 0.0 nếu checks rỗng."""
    return sum(c.label == "supported" for c in checks) / len(checks) if checks else 0.0


def _check_line(claims, c):
    """Dòng lỗi của một ClaimCheck chưa supported; lỗi câu trích do code phát hiện tách khỏi nhãn mô hình tự gán."""
    head = f"Mệnh đề {c.index} (\"{claims[c.index]['text']}\"): "
    quoted = f"câu trích: \"{c.quote}\""
    if c.quote and not c.quote_ok:
        if not c.source:
            return f"{head}câu trích thiếu nguồn, {quoted}."
        own = {article_key(cid) for cid in claims[c.index]["citations"]}
        if c.source != "facts" and article_key(c.source) not in own:
            return f"{head}nguồn {c.source} không thuộc các Điều mà mệnh đề đã trích, {quoted}."
        # quote_ok False gộp nhiều lý do (sai nguyên văn, quá ngắn, mã không dùng được) nên không khẳng định lý do nào
        return f"{head}câu trích không được chấp nhận làm bằng chứng cho mệnh đề này, {quoted}."
    return f"{head}kiểm chứng ra nhãn {c.label}" + (f", {quoted}" if c.quote else "") + "."


def issue_lines(claims, citation_issues, checks, conflicts=()):
    """Mỗi lỗi một dòng tiếng Việt (chỉ số claim, mã, nhãn hoặc lý do) để đưa vào prompt sửa."""
    lines = [f"Mệnh đề {i.claim_index}: trích dẫn {i.citation}: {i.problem}." for i in citation_issues]
    lines += [_check_line(claims, c) for c in checks if c.label != "supported"]
    lines += [f"Mệnh đề {c.claim_index}: xung đột với {c.special_citation}: {c.reason}." for c in conflicts]
    return lines
