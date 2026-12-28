import openai
import pytest
from fakes import LAWS_WITH_DECREES, RAISE_RATE_LIMIT, FakeRetriever, chunk, make_case, make_llm

from legal_verify import hierarchy, prompts, qa_bridge
from legal_verify.hierarchy import find_conflicts
from legal_verify.prompts import ROLES
from legal_verify.store import ArticleStore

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


@pytest.mark.parametrize("citations, relation, expected", [
    (["LTM2005_Dieu94"], "thuong_mai", {"NDKM2018"}),
    (["LTM2005_Dieu94", "NDKM2018_Dieu7"], "thuong_mai", set()),  # đã trích đúng nghị định thì không đối chiếu nữa
    (["BLDS2015_Dieu300"], "dan_su", {"NDBD2021"}),
    (["BLDS2015_Dieu300"], None, {"NDBD2021"}),
    (["BLDS2015_Dieu418"], "thuong_mai", {"LTM2005", "NDKM2018", "NDBD2021"}),
    (["BLLD2019_Dieu35"], "lao_dong", set())])  # kho giả không có văn bản hướng dẫn Bộ luật Lao động
def test_targets_with_decrees(monkeypatch, citations, relation, expected):
    monkeypatch.setattr(qa_bridge, "LAWS", LAWS_WITH_DECREES)
    assert hierarchy._targets(citations, relation) == expected


def test_targets_in_the_default_corpus_are_only_the_special_law_of_blds_claims():
    assert hierarchy._targets(["BLDS2015_Dieu418", "LTM2005_Dieu301"], "thuong_mai") == {"LTM2005"}
    assert hierarchy._targets(["BLDS2015_Dieu418"], "dan_su") == hierarchy._targets(["LTM2005_Dieu301"], "thuong_mai") == frozenset()


def test_find_conflicts_accepts_a_decree_article(tmp_path, monkeypatch):
    monkeypatch.setattr(qa_bridge, "LAWS", LAWS_WITH_DECREES)
    decree = chunk("NDKM2018_Dieu7", "Mức giảm giá tối đa không được vượt quá 50%.")
    reply = {"conflicts": [{"claim_index": 0, "special_citation": "NDKM2018_Dieu7", "reason": "nghị định giới hạn 50%"}]}
    retriever = FakeRetriever([[chunk("LTM2005_Dieu92"), decree]])  # đoạn của luật mà mệnh đề đã trích không phải đích đối chiếu
    claims = ({"text": "Được giảm giá 60%.", "citations": ["LTM2005_Dieu94"]},)
    conflicts, shown = find_conflicts(make_llm(tmp_path, hierarchy=[reply]), retriever, make_case(domain="thuong_mai"), "thuong_mai", claims, 5,
                                      ArticleStore([decree], {"NDKM2018": {}}))
    assert [(c.claim_index, c.special_citation) for c in conflicts] == [(0, "NDKM2018_Dieu7")]
    assert [c["chunk_id"] for c in shown] == ["NDKM2018_Dieu7"]


def test_hierarchy_rules_gain_one_paragraph_only_when_decrees_exist():
    assert prompts.hierarchy_rules(qa_bridge.LAWS) == prompts.HIERARCHY_RULES
    extended = prompts.hierarchy_rules(LAWS_WITH_DECREES)
    assert prompts.SUB_LAW_HIERARCHY in extended and extended.replace(prompts.SUB_LAW_HIERARCHY, "") == prompts.HIERARCHY_RULES
    assert extended.index(prompts.SUB_LAW_HIERARCHY) < extended.index("Chỉ trả về một đối tượng JSON")
