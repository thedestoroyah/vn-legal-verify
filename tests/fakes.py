"""Dữ liệu giả dùng chung cho test."""
import json
import re
from collections import namedtuple
from dataclasses import replace
from types import SimpleNamespace

import httpx
import openai

from legal_verify import qa_bridge
from legal_verify.cases import Case
from legal_verify.pipelines.base import Answer
from legal_verify.prompts import ROLES
from legal_verify.qa_bridge import LLM

_VALID_CASE = Case(
    id="c1", domain="dan_su", group="single_hop", question="Lãi suất vay tối đa là bao nhiêu?",
    facts=("A vay B 100 triệu đồng.",), event_date="2023-03-01", gold_citations=("BLDS2015_Dieu468",),
    acceptable_conclusion="Không quá 20%/năm.", requires_abstention=False, source="authored",
)


# Kho có thêm hai nghị định (Kế hoạch 8): thay cho qa_bridge.LAWS bằng monkeypatch
LAWS_WITH_DECREES = {**qa_bridge.LAWS,
                     "NDKM2018": {"document": "Nghị định 81/2018/NĐ-CP về hoạt động xúc tiến thương mại", "parent_law": "LTM2005"},
                     "NDBD2021": {"document": "Nghị định 21/2021/NĐ-CP về bảo đảm thực hiện nghĩa vụ", "parent_law": "BLDS2015"}}


def make_case(**overrides):
    """Tạo Case hợp lệ (single_hop, dan_su); overrides ghi đè từng trường."""
    return replace(_VALID_CASE, **overrides)


# --- LLM giả: client trả lời theo bước (nhận bước qua câu vai trò đầu system prompt) ---

RAISE_RATE_LIMIT = object()  # phần tử hàng đợi: client ném openai.RateLimitError (429)


def _rate_limit_error():
    response = httpx.Response(429, request=httpx.Request("POST", "http://fake"))
    return openai.RateLimitError("rate limit", response=response, body=None)


def role_of(messages):
    """Tên bước đang gọi LLM, nhận ra qua câu vai trò mở đầu system prompt."""
    system = messages[0]["content"]
    return next(name for name, role in ROLES.items() if system.startswith(role))


class ScriptedClient:
    """Client openai giả: mỗi role một hàng đợi trả lời lấy lần lượt; role ngoài kịch bản thì KeyError.

    Phần tử hàng đợi: dict -> trả JSON; str -> trả nguyên văn; RAISE_RATE_LIMIT -> ném RateLimitError.
    `seen` ghi (role, messages) của từng lượt gọi.
    """

    def __init__(self, **replies):
        self.replies = {role: list(items) for role, items in replies.items()}
        self.seen = []
        self.chat = SimpleNamespace(completions=SimpleNamespace(create=self._create))

    def _create(self, model, messages, **params):
        role = role_of(messages)
        self.seen.append((role, messages))
        reply = self.replies[role].pop(0)
        if reply is RAISE_RATE_LIMIT:
            raise _rate_limit_error()
        content = reply if isinstance(reply, str) else json.dumps(reply, ensure_ascii=False)
        return SimpleNamespace(choices=[SimpleNamespace(message=SimpleNamespace(content=content))])


def make_llm(tmp_path, **replies):
    """LLM thật (cache vào tmp_path) chạy trên ScriptedClient."""
    return LLM(ScriptedClient(**replies), "fake", tmp_path)


def chunk(cid, content="nội dung"):
    """Chunk dict cùng dạng kết quả search của vn-legal-qa, dựng từ mã chunk."""
    m = re.fullmatch(r"([A-Z]+\d{4})_Dieu(\w+?)(?:_Khoan(\d+))?", cid)
    return {"chunk_id": cid, "law_id": m[1], "document": f"Văn bản {m[1]}", "article": f"Điều {m[2]}",
            "article_title": "Tiêu đề", "clause": f"Khoản {m[3]}" if m[3] else None, "content": content, "score": 0.5}


class FakeRetriever:
    """Mỗi lượt search lấy danh sách kế tiếp trong `results` (hết thì rỗng); get_article tra trong `articles`."""

    def __init__(self, results=(), articles=None):
        self.results = list(results)
        self.articles = articles or {}
        self.searches, self.lookups = [], []

    def search(self, query, k, date=None):
        self.searches.append((query, k, date))
        return self.results.pop(0) if self.results else []

    def get_article(self, law_id, number):
        self.lookups.append((law_id, number))
        return self.articles.get(f"{law_id}_Dieu{number}")


# --- Câu trả lời cuối hợp lệ dùng chung cho test của các cấu hình ---

ANSWER_OK = {"claims": [{"text": "Lãi suất tối đa là 20%/năm.", "citations": ["BLDS2015_Dieu468"]}],
             "conclusion": "Không quá 20%/năm.", "abstain": False, "abstain_reason": ""}
ANSWER_ABSTAIN = {"claims": [], "conclusion": "", "abstain": True, "abstain_reason": "thiếu ngày vay"}
# Dạng Gemini thật trả: mã nằm trong ngoặc vuông ngay trong mảng citations
ANSWER_OK_BRACKETED = {**ANSWER_OK, "claims": [{**ANSWER_OK["claims"][0], "citations": ["[BLDS2015_Dieu468]"]}]}

# Phản hồi giả dùng chung cho B2-B4: truy vấn, lập trường tác nhân (POS/CRIT), kết quả kiểm chứng đạt (GOOD)
Q = {"query": "lãi suất"}
POS = {"claims": [{"text": "Lãi tối đa 20%/năm.", "citations": ["BLDS2015_Dieu468"]}], "conclusion": "Không quá 20%/năm.",
       "missing_facts": []}
CRIT = {**POS, "missing_facts": ["ngày vay"]}
GOOD = {"claims": [{"index": 0, "label": "supported", "quote": "không được vượt quá 20%/năm", "source": "BLDS2015_Dieu468"}]}


# --- Dữ liệu giả cho bộ chấm (Task 8) ---

def make_answer(**overrides):
    """Tạo Answer hợp lệ (đã trả lời, một claim trích BLDS2015_Dieu468, không lỗi); overrides ghi đè từng trường."""
    base = Answer(case_id="c1", config="B0", claims=({"text": "Lãi suất tối đa là 20%/năm.", "citations": ["BLDS2015_Dieu468"]},),
                  conclusion="Không quá 20%/năm.", abstained=False)
    return replace(base, **overrides)


V = namedtuple("V", ["label", "citations"], defaults=((),))  # verdict giả: chỉ cần .label và .citations

NO_CIT = {"cited": [], "fabricated": [], "precision": None, "recall": 0.0}
OK_CIT = {"cited": ["BLDS2015_Dieu468"], "fabricated": [], "precision": 1.0, "recall": 1.0}


def score_row(**overrides):
    """Dòng scores.jsonl hợp lệ mặc định: ca trả lời được, đã trả lời và đúng, precision/recall 1.0."""
    row = {"case_id": "c1", "config": "B0", "group": "single_hop", "domain": "dan_su", "requires_abstention": False,
           "answered": True, "abstention_outcome": "answered", "error": None, "citation": dict(OK_CIT),
           "retrieval_recall": 1.0, "retrieval_precision": 1.0, "claims": [], "f_claim": None,
           "reasoning_correct": True, "reasoning_reason": "", "error_type": None, "seen_articles": 1,
           "llm_requests": 1, "judge_error": None}
    return {**row, **overrides}


# --- Dữ liệu giả cho giám khảo (Task 9) ---

CLAIM_SUPPORTED_468 = {"text": "Lãi suất tối đa là 20%/năm.", "citations": ["BLDS2015_Dieu468"], "label": "supported",
                       "quote": "không được vượt quá 20%/năm", "source": "BLDS2015_Dieu468"}
