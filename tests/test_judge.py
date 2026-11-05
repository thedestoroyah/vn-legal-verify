import unicodedata
from types import SimpleNamespace

import pytest

from fakes import CLAIM_SUPPORTED_468, V, make_case, make_llm
from legal_verify.scoring.judge import ClaimVerdict, f_claim, judge_claims, judge_reasoning, model_version, normalize

A468 = "BLDS2015_Dieu468"


def test_quote_check_normalizes_and_rejects_paraphrase(tmp_path, store):
    exact = unicodedata.normalize("NFD", "KHÔNG ĐƯỢC  vượt quá\n20%/năm")
    llm = make_llm(tmp_path, judge_claims=[{"claims": [
        {"text": "a", "citations": [A468], "label": "supported", "quote": exact, "source": A468},
        {"text": "b", "citations": [A468], "label": "supported", "quote": "tối đa hai mươi phần trăm", "source": A468}]}])
    v = judge_claims(llm, make_case(), "a [BLDS2015_Dieu468]. b [BLDS2015_Dieu468]", store)
    assert [x.label for x in v] == ["supported", "not_enough"] and v[0].quote_ok and not v[1].quote_ok


def test_judge_claims_sends_full_article_text(tmp_path, store):
    llm = make_llm(tmp_path, judge_claims=[{"claims": []}])
    judge_claims(llm, make_case(), "x [BLDS2015_Dieu468_Khoan1]", store)
    assert store.article_text("BLDS2015_Dieu468") in llm.client.seen[0][1][-1]["content"]


def test_judge_claims_blind_and_no_gold_conclusion(tmp_path, store):
    llm = make_llm(tmp_path, judge_claims=[{"claims": []}])
    judge_claims(llm, make_case(acceptable_conclusion="ĐÁP ÁN VÀNG"), "x [BLDS2015_Dieu468]", store)
    text = " ".join(m["content"] for m in llm.client.seen[0][1])
    assert "ĐÁP ÁN VÀNG" not in text and "B0" not in text


def test_judge_claims_sends_each_article_once(tmp_path, store):
    llm = make_llm(tmp_path, judge_claims=[{"claims": []}])
    judge_claims(llm, make_case(), "x [BLDS2015_Dieu468, BLDS2015_Dieu468_Khoan2, BLDS2015_Dieu999]", store)
    assert llm.client.seen[0][1][-1]["content"].count(store.article_text(A468)) == 1


def test_judge_claims_source_rules(tmp_path, store):
    facts = {"text": "f", "citations": [], "label": "supported", "quote": "a vay b 100 triệu", "source": "facts"}
    unsent = {**CLAIM_SUPPORTED_468, "source": "LTM2005_Dieu306", "quote": "tiền lãi"}
    missing = {**CLAIM_SUPPORTED_468, "source": "BLDS2015_Dieu999"}
    empty = {**CLAIM_SUPPORTED_468, "quote": " "}
    ne = {**CLAIM_SUPPORTED_468, "label": "not_enough"}
    odd = {**CLAIM_SUPPORTED_468, "label": "maybe"}
    llm = make_llm(tmp_path, judge_claims=[{"claims": [facts, unsent, missing, empty, ne, odd]}])
    v = judge_claims(llm, make_case(), "x [BLDS2015_Dieu468]", store)
    assert [(x.label, x.quote_ok) for x in v] == [
        ("supported", True), ("not_enough", False), ("not_enough", False), ("not_enough", False),
        ("not_enough", True), ("not_enough", True)]


def test_judge_claims_cleans_entries(tmp_path, store):
    c = {**CLAIM_SUPPORTED_468, "citations": [A468, 5, None]}
    llm = make_llm(tmp_path, judge_claims=[{"claims": ["bad", {"label": "supported"}, c]}])
    v = judge_claims(llm, make_case(), "x [BLDS2015_Dieu468]", store)
    assert v == (ClaimVerdict(c["text"], (A468,), "supported", c["quote"], A468, True),)


def test_judge_claims_invalid_json_propagates(tmp_path, store):
    llm = make_llm(tmp_path, judge_claims=["hỏng", "hỏng"])
    with pytest.raises(ValueError):
        judge_claims(llm, make_case(), "x", store)


def test_judge_reasoning_uses_gold_not_answer_citations(tmp_path, store):
    llm = make_llm(tmp_path, judge_reasoning=[{"correct": True, "reason": "khớp"}])
    case = make_case(gold_citations=("LTM2005_Dieu306",), acceptable_conclusion="Áp dụng Điều 306 LTM")
    assert judge_reasoning(llm, case, "y [BLDS2015_Dieu468]", store) == (True, "khớp")
    msg = llm.client.seen[0][1][-1]["content"]
    assert "Áp dụng Điều 306 LTM" in msg and store.article_text("LTM2005_Dieu306") in msg


def test_judge_reasoning_requires_bool(tmp_path, store):
    llm = make_llm(tmp_path, judge_reasoning=[{"correct": "yes"}])
    with pytest.raises(ValueError):
        judge_reasoning(llm, make_case(), "y", store)


def test_judge_reasoning_reason_defaults_empty(tmp_path, store):
    llm = make_llm(tmp_path, judge_reasoning=[{"correct": False}])
    assert judge_reasoning(llm, make_case(), "y", store) == (False, "")


def test_f_claim():
    assert f_claim(()) is None and f_claim((V("supported"), V("not_enough"))) == 0.5


def test_normalize_strips_quotes_and_punctuation():
    assert normalize("  “Không được   vượt quá 20%/năm”; ") == "không được vượt quá 20%/năm"


def test_model_version_reports_response_model():
    calls = []

    def create(**kw):
        calls.append(kw)
        return SimpleNamespace(model="deepseek-v4-0901", system_fingerprint=None)

    llm = SimpleNamespace(model="deepseek-flash", client=SimpleNamespace(chat=SimpleNamespace(completions=SimpleNamespace(create=create))))
    assert model_version(llm) == "deepseek-v4-0901"
    assert calls == [{"model": "deepseek-flash", "messages": [{"role": "user", "content": "ping"}], "max_tokens": 1}]


def test_model_version_appends_fingerprint_when_server_echoes_alias():
    resp = SimpleNamespace(model="deepseek-flash", system_fingerprint="bc19ba97")
    llm = SimpleNamespace(model="deepseek-flash", client=SimpleNamespace(chat=SimpleNamespace(completions=SimpleNamespace(create=lambda **kw: resp))))
    assert model_version(llm) == "deepseek-flash@bc19ba97"


def test_min_quote_chars_rejects_short_quotes(monkeypatch, store):
    from legal_verify.scoring import judge
    monkeypatch.setattr(judge, "MIN_QUOTE_CHARS", 10)
    assert not judge._quote_ok("20%/năm", "BLDS2015_Dieu468", make_case(), store, frozenset({"BLDS2015_Dieu468"}))
    assert judge._quote_ok("không được vượt quá 20%/năm", "BLDS2015_Dieu468", make_case(), store, frozenset({"BLDS2015_Dieu468"}))
