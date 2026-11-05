import openai
import pytest
from fakes import RAISE_RATE_LIMIT, FakeRetriever, chunk, make_case, make_llm

from legal_verify.hierarchy import find_conflicts
from legal_verify.prompts import ROLES

BLDS_CLAIM = {"text": "lãi chậm trả 10%", "citations": ["BLDS2015_Dieu357"]}


def test_find_conflicts_skips_civil_relation_and_claims_without_blds(tmp_path, store):
    llm, r = make_llm(tmp_path), FakeRetriever()
    blds = ({"text": "a", "citations": ["BLDS2015_Dieu357"]},)
    assert find_conflicts(llm, r, make_case(), "dan_su", blds, 5, store) == ((), [])
    assert find_conflicts(llm, r, make_case(), "thuong_mai", ({"text": "b", "citations": ["LTM2005_Dieu306"]},), 5, store) == ((), [])
    assert find_conflicts(llm, r, make_case(), None, blds, 5, store) == ((), [])
    assert llm.requests == 0 and r.searches == []


def test_find_conflicts_keeps_only_valid_conflicts(tmp_path, store):
    claims = ({"text": "lãi chậm trả 10%", "citations": ["BLDS2015_Dieu357"]}, {"text": "khác", "citations": ["LTM2005_Dieu306"]})
    reply = {"conflicts": [{"claim_index": 0, "special_citation": "LTM2005_Dieu306", "reason": "LTM có quy định riêng"},
                           {"claim_index": 1, "special_citation": "LTM2005_Dieu306", "reason": "không phải ứng viên"},
                           {"claim_index": 0, "special_citation": "LTM2005_Dieu999", "reason": "mã bịa"}]}
    r = FakeRetriever([[chunk("LTM2005_Dieu306")]])
    conflicts, shown = find_conflicts(make_llm(tmp_path, hierarchy=[reply]), r, make_case(), "thuong_mai", claims, 5, store)
    assert [(c.claim_index, c.special_citation) for c in conflicts] == [(0, "LTM2005_Dieu306")]
    assert [c["chunk_id"] for c in shown] == ["LTM2005_Dieu306"] and r.searches[0][1] == 50


def test_find_conflicts_invalid_json_means_no_conflict(tmp_path, store):
    claims = ({"text": "a", "citations": ["BLDS2015_Dieu357"]},)
    got = find_conflicts(make_llm(tmp_path, hierarchy=["x", "y"]), FakeRetriever([[chunk("LTM2005_Dieu306")]]),
                         make_case(), "thuong_mai", claims, 5, store)
    assert got[0] == ()
    assert [c["chunk_id"] for c in got[1]] == ["LTM2005_Dieu306"]


def test_find_conflicts_no_llm_when_no_candidate_has_chunks(tmp_path, store):
    llm = make_llm(tmp_path)
    assert find_conflicts(llm, FakeRetriever([[]]), make_case(), "thuong_mai", (BLDS_CLAIM,), 5, store) == ((), [])
    assert llm.requests == 0


def test_find_conflicts_matches_per_claim_by_article_and_accepts_clause_code(tmp_path, store):
    claims = (BLDS_CLAIM, {"text": "lãi 25%", "citations": ["BLDS2015_Dieu468"]}, {"text": "x", "citations": ["BLDS2015_Dieu357"]})
    r = FakeRetriever([[chunk("LTM2005_Dieu306")], [], [chunk("LTM2005_Dieu306"), chunk("LTM2005_Dieu306_Khoan1")]])
    reply = {"conflicts": [
        {"claim_index": 1, "special_citation": "LTM2005_Dieu306", "reason": "claim 1 không có chunk"},
        {"claim_index": 0, "special_citation": "LTM2005_Dieu306_Khoan1", "reason": "Khoản không tồn tại trong kho"},
        {"claim_index": 2, "special_citation": "LTM2005_Dieu306", "reason": "ok"}]}
    llm = make_llm(tmp_path, hierarchy=[reply])
    conflicts, shown = find_conflicts(llm, r, make_case(), "thuong_mai", claims, 5, store)
    assert [(c.claim_index, c.special_citation, c.reason) for c in conflicts] == [(2, "LTM2005_Dieu306", "ok")]
    assert [c["chunk_id"] for c in shown] == ["LTM2005_Dieu306", "LTM2005_Dieu306_Khoan1"]  # không trùng chunk_id
    assert llm.requests == 1


def test_find_conflicts_drops_malformed_items(tmp_path, store):
    good = {"claim_index": 0, "special_citation": "LTM2005_Dieu306", "reason": 5}
    reply = {"conflicts": ["x", {"claim_index": "0", "special_citation": "LTM2005_Dieu306"},
                           {"claim_index": True, "special_citation": "LTM2005_Dieu306"},
                           {"claim_index": 0, "special_citation": 7}, good]}
    conflicts, _ = find_conflicts(make_llm(tmp_path, hierarchy=[reply]), FakeRetriever([[chunk("LTM2005_Dieu306")]]),
                                  make_case(), "thuong_mai", (BLDS_CLAIM,), 5, store)
    assert [(c.claim_index, c.reason) for c in conflicts] == [(0, "")]
    got = find_conflicts(make_llm(tmp_path / "b", hierarchy=[{"conflicts": "none"}]), FakeRetriever([[chunk("LTM2005_Dieu306")]]),
                         make_case(), "thuong_mai", (BLDS_CLAIM,), 5, store)
    assert got[0] == ()


def test_find_conflicts_prompt_uses_case_prompt_and_per_claim_chunks(tmp_path, store):
    from legal_verify.pipelines.base import case_prompt
    llm = make_llm(tmp_path, hierarchy=[{"conflicts": []}])
    case = make_case()
    find_conflicts(llm, FakeRetriever([[chunk("LTM2005_Dieu306")]]), case, "thuong_mai", (BLDS_CLAIM,), 5, store)
    messages = llm.client.seen[0][1]
    assert messages[0]["content"].startswith(ROLES["hierarchy"])
    assert case_prompt(case) in messages[1]["content"] and "LTM2005_Dieu306" in messages[1]["content"]


def test_find_conflicts_lets_api_errors_propagate(tmp_path, store):
    with pytest.raises(openai.RateLimitError):
        find_conflicts(make_llm(tmp_path, hierarchy=[RAISE_RATE_LIMIT]), FakeRetriever([[chunk("LTM2005_Dieu306")]]),
                       make_case(), "thuong_mai", (BLDS_CLAIM,), 5, store)


def test_find_conflicts_normalizes_bracketed_special_citation(tmp_path, store):
    reply = {"conflicts": [{"claim_index": 0, "special_citation": "[LTM2005_Dieu306]", "reason": "riêng"}]}
    conflicts, _ = find_conflicts(make_llm(tmp_path, hierarchy=[reply]), FakeRetriever([[chunk("LTM2005_Dieu306")]]),
                                  make_case(), "thuong_mai", (BLDS_CLAIM,), 5, store)
    assert [c.special_citation for c in conflicts] == ["LTM2005_Dieu306"]


def test_find_conflicts_queries_with_case_question_and_claim_text(tmp_path, store):
    r = FakeRetriever([[]])
    find_conflicts(make_llm(tmp_path), r, make_case(question="Câu hỏi X?"), "thuong_mai", (BLDS_CLAIM,), 5, store)
    assert r.searches[0][0] == "Câu hỏi X? lãi chậm trả 10%"


def test_hierarchy_rules_exclude_inapplicable_and_referring_provisions():
    from legal_verify.prompts import HIERARCHY_RULES
    for phrase in ("không áp dụng cho chủ thể hoặc sự việc", "không nói về đúng điểm", "dẫn chiếu sang pháp luật dân sự"):
        assert phrase in HIERARCHY_RULES
