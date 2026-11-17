"""Giám khảo LLM: NLI từng mệnh đề kèm kiểm câu trích bằng code, chấm lập luận, dò phiên bản model giám khảo."""
import re
import unicodedata
from dataclasses import dataclass

from legal_verify.pipelines.base import case_prompt
from legal_verify.prompts import JUDGE_CLAIMS_RULES, JUDGE_REASONING_RULES, ROLES
from legal_verify.qa_bridge import article_key, cited_ids

LABELS = ("supported", "contradicted", "not_enough")
_EDGE = " \t\n\"“”'‘’.,;:"
# Ngưỡng độ dài tối thiểu (sau normalize) của câu trích; 0 = không giới hạn. Tác giả chốt 0 ngày 17/11 sau `agreement report` trên dev-v3.
MIN_QUOTE_CHARS = 0


@dataclass(frozen=True)
class ClaimVerdict:
    """Kết luận của giám khảo cho một mệnh đề; `source` là mã Điều hoặc "facts"."""
    text: str
    citations: tuple[str, ...]
    label: str
    quote: str
    source: str
    quote_ok: bool


def normalize(s):
    """Chuẩn hoá để so khớp câu trích: NFC, chữ thường, gộp khoảng trắng, bỏ ngoặc kép/dấu câu ở hai đầu."""
    s = re.sub(r"\s+", " ", unicodedata.normalize("NFC", s).casefold())
    return s.strip(_EDGE)


def _articles_block(ids, store):
    """Toàn văn mỗi Điều tồn tại trong `ids` (không trùng theo article_key), mỗi Điều mở đầu bằng "[mã Điều]".

    Returns:
        (khối văn bản, tập article_key đã gửi).
    """
    texts = {}
    for cid in ids:
        key = article_key(cid)
        if key not in texts and store.exists(cid):
            texts[key] = store.article_text(cid)
    return "\n\n".join(f"[{k}] {t}" for k, t in texts.items()), frozenset(texts)


def _quote_ok(quote, source, case, store, sent):
    """Câu trích đủ dài (>= MIN_QUOTE_CHARS) và là chuỗi con (sau chuẩn hoá) của nguồn; nguồn Điều phải nằm trong các Điều đã gửi."""
    if source == "facts":
        haystack = case_prompt(case)
    else:
        haystack = store.article_text(source) if article_key(source) in sent else None
    q = normalize(quote)
    return bool(q) and len(q) >= MIN_QUOTE_CHARS and haystack is not None and q in normalize(haystack)


def _verdict(raw, case, store, sent):
    """Dựng ClaimVerdict từ một mệnh đề do model trả; None nếu mục hỏng (không phải dict hoặc thiếu text)."""
    if not isinstance(raw, dict) or not isinstance(raw.get("text"), str) or not raw["text"]:
        return None
    quote = raw["quote"] if isinstance(raw.get("quote"), str) else ""
    source = raw["source"] if isinstance(raw.get("source"), str) else ""
    label = raw.get("label") if raw.get("label") in LABELS else "not_enough"
    citations = raw["citations"] if isinstance(raw.get("citations"), list) else []
    ok = _quote_ok(quote, source, case, store, sent)
    return ClaimVerdict(raw["text"], tuple(c for c in citations if isinstance(c, str)),
                        label if ok else "not_enough", quote, source, ok)


def judge_claims(llm, case, answer_text, store):
    """Một lượt gọi giám khảo: tách câu trả lời thành mệnh đề, gán nhãn NLI rồi kiểm câu trích bằng code.

    Args:
        llm: LLM của giám khảo.
        case: Case đang chấm (chỉ dùng câu hỏi/dữ kiện, không dùng nhãn vàng).
        answer_text: `render(answer)`; các mã trong ngoặc vuông quyết định Điều nào được gửi kèm toàn văn.
        store: ArticleStore.

    Returns:
        Tuple ClaimVerdict theo thứ tự model trả; câu trích sai/rỗng/nguồn không được gửi thì nhãn hạ xuống not_enough.

    Raises:
        ValueError: giám khảo không trả JSON hợp lệ sau 2 lần.
    """
    block, sent = _articles_block(cited_ids(answer_text), store)
    user = (f"Tình huống:\n{case_prompt(case)}\n\nVăn bản luật:\n{block or '(không có)'}\n\n"
            f"Câu trả lời cần kiểm chứng:\n{answer_text}")
    reply = llm.chat_json([{"role": "system", "content": ROLES["judge_claims"] + JUDGE_CLAIMS_RULES},
                           {"role": "user", "content": user}])
    claims = reply.get("claims")
    verdicts = (_verdict(c, case, store, sent) for c in (claims if isinstance(claims, list) else []))
    return tuple(v for v in verdicts if v is not None)


def judge_reasoning(llm, case, answer_text, store):
    """Chấm lập luận của câu trả lời so với kết luận chấp nhận được và toàn văn các Điều gold.

    Returns:
        (correct, reason).

    Raises:
        ValueError: không trả JSON hợp lệ, hoặc `correct` không phải bool (Task 10 ghi judge_error).
    """
    block, _ = _articles_block(case.gold_citations, store)
    user = (f"Tình huống:\n{case_prompt(case)}\n\nKết luận chấp nhận được:\n{case.acceptable_conclusion}\n\n"
            f"Văn bản luật căn cứ:\n{block or '(không có)'}\n\nCâu trả lời cần chấm:\n{answer_text}")
    reply = llm.chat_json([{"role": "system", "content": ROLES["judge_reasoning"] + JUDGE_REASONING_RULES},
                           {"role": "user", "content": user}])
    if not isinstance(reply.get("correct"), bool):
        raise ValueError(f"giám khảo không trả 'correct' kiểu bool: {reply!r}")
    reason = reply.get("reason")
    return reply["correct"], reason if isinstance(reason, str) else ""


def f_claim(verdicts):
    """Tỉ lệ mệnh đề `supported`; None nếu không có mệnh đề nào."""
    return sum(v.label == "supported" for v in verdicts) / len(verdicts) if verdicts else None


def model_version(llm):
    """Gọi một lượt "ping" (không cache) và trả tên model thật mà máy chủ báo về, để ghi vào kết quả chấm.

    Returns:
        resp.model, kèm "@<system_fingerprint>" nếu máy chủ có trả (DeepSeek chỉ lặp lại alias nên fingerprint là dấu vết duy nhất khi backend đổi).
    """
    resp = llm.client.chat.completions.create(
        model=llm.model, messages=[{"role": "user", "content": "ping"}], max_tokens=1)
    fp = getattr(resp, "system_fingerprint", None)
    return f"{resp.model}@{fp}" if fp else resp.model
