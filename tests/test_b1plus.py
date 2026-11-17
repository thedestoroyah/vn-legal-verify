import inspect

from fakes import ANSWER_ABSTAIN, ANSWER_OK, FakeRetriever, chunk, make_case, make_llm
from legal_verify.pipelines.b1_rag import NaiveRagPipeline
from legal_verify.pipelines.b1plus_reflect import SelfReflectPipeline
from legal_verify.prompts import BASE_RULES, ROLES

CLEAN = {"irrelevant": [], "unsupported_claims": [], "should_abstain": False, "notes": ""}


def test_b1plus_keeps_draft_when_reflection_clean(tmp_path):
    llm = make_llm(tmp_path, answer=[ANSWER_OK], reflect=[CLEAN])
    a = SelfReflectPipeline(llm, FakeRetriever([[chunk("BLDS2015_Dieu468")]])).run(make_case())
    assert a.trace["revised"] is False and llm.requests == 2 and a.llm_requests == 2
    assert a.trace["reflection"] == CLEAN and a.trace["draft"]["conclusion"] == ANSWER_OK["conclusion"]
    assert a.claims[0]["citations"] == ["BLDS2015_Dieu468"] and a.config == "b1plus"
    assert a.first_retrieval == a.seen_articles == ("BLDS2015_Dieu468",)


def test_b1plus_draft_is_byte_identical_to_b1(tmp_path):
    chunks = [chunk("BLDS2015_Dieu468")]
    llm1 = make_llm(tmp_path / "a", answer=[ANSWER_OK])
    NaiveRagPipeline(llm1, FakeRetriever([chunks])).run(make_case())
    llm2 = make_llm(tmp_path / "b", answer=[ANSWER_OK], reflect=[CLEAN])
    SelfReflectPipeline(llm2, FakeRetriever([chunks])).run(make_case())
    assert llm1.client.seen[0] == llm2.client.seen[0]


def test_b1plus_revises_without_irrelevant_context(tmp_path):
    llm = make_llm(tmp_path, answer=[ANSWER_OK],
                   reflect=[{"irrelevant": ["LTM2005_Dieu306"], "unsupported_claims": [0], "should_abstain": False, "notes": "claim 0 không có căn cứ"}],
                   revise=[ANSWER_ABSTAIN])
    a = SelfReflectPipeline(llm, FakeRetriever([[chunk("BLDS2015_Dieu468"), chunk("LTM2005_Dieu306")]])).run(make_case())
    revise_msg = llm.client.seen[2][1][-1]["content"]
    assert "[LTM2005_Dieu306]" not in revise_msg and "claim 0 không có căn cứ" in revise_msg
    assert "[BLDS2015_Dieu468]" in revise_msg
    assert BASE_RULES in llm.client.seen[2][1][0]["content"]
    assert a.abstained and a.trace["revised"] is True and a.llm_requests == 3
    assert a.seen_articles == ("BLDS2015_Dieu468", "LTM2005_Dieu306")  # xếp hạng của chunk đã truy xuất, không phải sau lọc


def test_b1plus_ill_typed_reflection_is_clean(tmp_path):
    llm = make_llm(tmp_path, answer=[ANSWER_OK],
                   reflect=[{"irrelevant": "x", "unsupported_claims": ["0", True], "should_abstain": "yes"}])
    a = SelfReflectPipeline(llm, FakeRetriever([[chunk("BLDS2015_Dieu468")]])).run(make_case())
    assert a.trace["revised"] is False and llm.requests == 2


def test_b1plus_should_abstain_triggers_revise(tmp_path):
    llm = make_llm(tmp_path, answer=[ANSWER_OK], reflect=[{**CLEAN, "should_abstain": True}], revise=[ANSWER_ABSTAIN])
    a = SelfReflectPipeline(llm, FakeRetriever([[chunk("BLDS2015_Dieu468")]])).run(make_case())
    assert a.trace["revised"] is True and a.abstained


def test_b1plus_reflect_invalid_json_keeps_draft(tmp_path):
    llm = make_llm(tmp_path, answer=[ANSWER_OK], reflect=["hỏng", "hỏng nữa"])
    a = SelfReflectPipeline(llm, FakeRetriever([[chunk("BLDS2015_Dieu468")]])).run(make_case())
    assert a.error is None and a.trace["reflection"] is None and a.trace["revised"] is False
    assert a.claims[0]["citations"] == ["BLDS2015_Dieu468"]


def test_b1plus_draft_invalid_json_skips_reflect(tmp_path):
    llm = make_llm(tmp_path, answer=["hỏng", "hỏng nữa"])
    a = SelfReflectPipeline(llm, FakeRetriever([[chunk("BLDS2015_Dieu468")]])).run(make_case())
    assert a.error == "invalid_json" and a.llm_requests == 2 and a.claims == ()


def test_b1plus_revise_invalid_json_keeps_draft(tmp_path):
    # như lượt sửa của B3/B4: bản sửa hỏng thì giữ bản nháp, không biến thành câu trả lời rỗng
    llm = make_llm(tmp_path, answer=[ANSWER_OK], reflect=[{**CLEAN, "should_abstain": True}], revise=["hỏng", "hỏng nữa"])
    a = SelfReflectPipeline(llm, FakeRetriever([[chunk("BLDS2015_Dieu468")]])).run(make_case())
    assert a.error is None and a.claims[0]["citations"] == ["BLDS2015_Dieu468"]
    assert a.trace["revised"] is True and a.trace["revise_failed"] is True


def test_b1plus_has_no_tool_access():
    assert "store" not in inspect.signature(SelfReflectPipeline).parameters


def test_roles_are_distinct():
    assert len({ROLES["answer"], ROLES["reflect"], ROLES["revise"]}) == 3


def _run_with_reflection(tmp_path, reflection):
    llm = make_llm(tmp_path, answer=[ANSWER_OK], reflect=[reflection])
    a = SelfReflectPipeline(llm, FakeRetriever([[chunk("BLDS2015_Dieu468")]])).run(make_case())
    return a, llm


def test_b1plus_unhashable_elements_are_ignored(tmp_path):
    a, llm = _run_with_reflection(tmp_path, {**CLEAN, "irrelevant": [["a"], {"id": "a"}, None, 3]})
    assert a.trace["reflection"]["irrelevant"] == [] and a.trace["revised"] is False and llm.requests == 2


def test_b1plus_out_of_range_claim_indices_do_not_trigger_revise(tmp_path):
    a, llm = _run_with_reflection(tmp_path, {**CLEAN, "unsupported_claims": [-1, 1, 99]})
    assert a.trace["reflection"]["unsupported_claims"] == [] and a.trace["revised"] is False and llm.requests == 2


def test_b1plus_unknown_irrelevant_id_is_dropped_without_revise(tmp_path):
    a, llm = _run_with_reflection(tmp_path, {**CLEAN, "irrelevant": ["KHONG_CO_Dieu1"]})
    assert a.trace["reflection"]["irrelevant"] == [] and a.trace["revised"] is False and llm.requests == 2
