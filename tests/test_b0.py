from fakes import ANSWER_ABSTAIN, ANSWER_OK, make_case, make_llm
from legal_verify.pipelines.b0_direct import DirectPipeline
from legal_verify.prompts import BASE_RULES, ROLES


def test_direct_parses_answer(tmp_path):
    llm = make_llm(tmp_path, answer=[{"claims": [{"text": "x", "citations": ["BLDS2015_Dieu468"]}], "conclusion": "y", "abstain": False}])
    a = DirectPipeline(llm).run(make_case())
    assert a.config == "b0" and a.claims[0]["citations"] == ["BLDS2015_Dieu468"] and a.error is None
    assert a.case_id == "c1" and a.llm_requests == 1


def test_direct_records_invalid_json(tmp_path):
    a = DirectPipeline(make_llm(tmp_path, answer=["không phải json", "vẫn không"])).run(make_case())
    assert a.error == "invalid_json" and not a.abstained and a.claims == ()
    assert a.llm_requests == 2


def test_direct_abstains(tmp_path):
    a = DirectPipeline(make_llm(tmp_path, answer=[ANSWER_ABSTAIN])).run(make_case())
    assert a.abstained and a.abstain_reason == "thiếu ngày vay"


def test_direct_system_prompt(tmp_path):
    llm = make_llm(tmp_path, answer=[ANSWER_OK])
    DirectPipeline(llm).run(make_case())
    system = llm.client.seen[0][1][0]["content"]
    assert system.startswith(ROLES["answer"]) and BASE_RULES in system and "Không có văn bản tham chiếu" in system
