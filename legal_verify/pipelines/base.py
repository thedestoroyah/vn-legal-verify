"""Hợp đồng đầu ra chung của mọi cấu hình: Answer, render, parse_final và các hàm dựng prompt."""
from dataclasses import asdict, dataclass, field
from typing import Protocol

from legal_verify.cases import Case


@dataclass(frozen=True)
class Answer:
    """Câu trả lời của một cấu hình cho một case; bộ chấm chỉ đọc `render(answer)` và các trường đo lường."""
    case_id: str
    config: str
    claims: tuple[dict, ...]
    conclusion: str
    abstained: bool
    abstain_reason: str = ""
    error: str | None = None
    trace: dict = field(default_factory=dict)
    seen_articles: tuple[str, ...] = ()
    first_retrieval: tuple[str, ...] = ()
    llm_requests: int = 0

    def to_dict(self):
        """Đổi sang dict để ghi JSON (json.dumps tự đổi tuple thành list; `from_dict` đổi ngược lại)."""
        return asdict(self)

    @classmethod
    def from_dict(cls, d):
        """Dựng lại Answer từ `to_dict` (hoặc từ JSON đã nạp): list về lại tuple, claims là tuple các dict."""
        return cls(**{**d, "claims": tuple(dict(c) for c in d["claims"]),
                      "seen_articles": tuple(d.get("seen_articles", ())),
                      "first_retrieval": tuple(d.get("first_retrieval", ()))})


class Pipeline(Protocol):
    """Giao diện chung của mọi cấu hình."""
    name: str

    def run(self, case: Case) -> Answer: ...


def render(answer):
    """Đổi Answer thành văn bản để chấm: mỗi claim một dòng "text [mã, ...]", rồi "Kết luận: ...".

    Nếu answer.abstained thì thêm dòng đầu "KHÔNG ĐỦ CĂN CỨ: <lý do>". Claim không có mã thì không có ngoặc.
    """
    lines = [f"KHÔNG ĐỦ CĂN CỨ: {answer.abstain_reason}"] if answer.abstained else []
    for c in answer.claims:
        ids = ", ".join(c["citations"])
        lines.append(f"{c['text']} [{ids}]" if ids else c["text"])
    lines.append(f"Kết luận: {answer.conclusion}")
    return "\n".join(lines)


def case_prompt(case):
    """Phần user prompt của case; chỉ gồm câu hỏi, dữ kiện và ngày xảy ra, tuyệt đối không có nhãn."""
    facts = "\n".join(f"- {f}" for f in case.facts)
    return f"Câu hỏi: {case.question}\nDữ kiện:\n{facts}\nNgày xảy ra sự việc: {case.event_date or 'không rõ'}"


def clean_citation(cid):
    """Bỏ khoảng trắng và ngoặc vuông hai đầu mã do LLM trả: quy tắc trích dẫn yêu cầu ngoặc nên mô hình để cả ngoặc vào JSON."""
    return cid.strip(" []")


def parse_final(raw):
    """Đọc JSON đầu ra cuối của LLM thành (claims, conclusion, abstained, abstain_reason).

    Thiếu khoá thì dùng rỗng/False. Claim có `text` không phải chuỗi không rỗng bị bỏ;
    `citations` chỉ giữ phần tử là chuỗi, đã qua `clean_citation`, bỏ mã rỗng (không phải list thì coi là rỗng);
    `abstain` không phải bool thì False.
    """
    claims = tuple(
        {"text": c["text"], "citations": [clean_citation(x) for x in c["citations"] if isinstance(x, str) and clean_citation(x)]
         if isinstance(c.get("citations"), list) else []}
        for c in (raw.get("claims") if isinstance(raw.get("claims"), list) else [])
        if isinstance(c, dict) and isinstance(c.get("text"), str) and c["text"]
    )
    abstain = raw.get("abstain")
    reason, conclusion = raw.get("abstain_reason"), raw.get("conclusion")
    return (claims, conclusion if isinstance(conclusion, str) else "",
            abstain if isinstance(abstain, bool) else False, reason if isinstance(reason, str) else "")


def format_context(chunks):
    """Ghép các chunk thành khối văn bản tham chiếu, mỗi chunk một dòng "[mã] văn bản điều tiêu đề: nội dung"."""
    return "\n".join(
        f"[{c['chunk_id']}] {c['document']} {c['article']} {c['article_title']}: {c['content']}" for c in chunks)
