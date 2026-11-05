import json

import openai
import pytest

from fakes import ANSWER_OK, RAISE_RATE_LIMIT, FakeRetriever, chunk, make_case, make_llm
from legal_verify.debate import debate
from legal_verify.pipelines import build_pipeline
from legal_verify.pipelines.b2_debate import DebatePipeline

Q = {"query": "lãi suất"}
POS = {"claims": [{"text": "Lãi tối đa 20%/năm.", "citations": ["BLDS2015_Dieu468"]}], "conclusion": "Không quá 20%/năm.",
       "missing_facts": []}
CRIT = {**POS, "missing_facts": ["ngày vay"]}


def test_debate_makes_ten_calls_filters_by_role_and_unions_context(tmp_path):
    llm = make_llm(tmp_path, query=[Q, Q, Q], agent_general=[POS, POS], agent_special=[POS, POS],
                   agent_critic=[CRIT, CRIT], synthesize=[ANSWER_OK])
    r = FakeRetriever([[chunk("BLDS2015_Dieu468_Khoan1"), chunk("LTM2005_Dieu306")],
                       [chunk("LTM2005_Dieu306"), chunk("BLDS2015_Dieu357")], []])
    res = debate(llm, r, make_case(), 5)
    assert llm.requests == 10 and res.missing_facts == ("ngày vay",) and res.fields[0] == tuple(ANSWER_OK["claims"])
    assert [c["chunk_id"] for c in res.chunks] == ["BLDS2015_Dieu468_Khoan1", "LTM2005_Dieu306"]
    assert [s[1] for s in r.searches] == [50, 50, 5]
    json.dumps(res.rounds)


def test_debate_relation_narrows_special_agent(tmp_path):
    llm = make_llm(tmp_path, query=[Q, Q, Q], agent_general=[POS, POS], agent_special=[POS, POS],
                   agent_critic=[POS, POS], synthesize=[ANSWER_OK])
    r = FakeRetriever([[], [chunk("LDN2020_Dieu1"), chunk("LTM2005_Dieu306")], []])
    res = debate(llm, r, make_case(), 5, analysis={"relation": "thuong_mai", "facts": [], "event_date": None})
    assert [c["chunk_id"] for c in res.chunks] == ["LTM2005_Dieu306"]


def test_debate_drops_invalid_agent_and_bad_query_falls_back(tmp_path):
    llm = make_llm(tmp_path, query=["x", "y", Q, Q], agent_general=["x", "y", POS], agent_special=[POS, POS],
                   agent_critic=[POS, POS], synthesize=[ANSWER_OK])
    r = FakeRetriever([[], [], []])
    res = debate(llm, r, make_case(question="Q?", facts=("a",)), 5)
    assert r.searches[0][0] == "Q? a" and res.fields is not None and "general" not in res.rounds["round1"]


def test_debate_invalid_synthesis_gives_no_fields(tmp_path):
    llm = make_llm(tmp_path, query=[Q, Q, Q], agent_general=[POS, POS], agent_special=[POS, POS],
                   agent_critic=[POS, POS], synthesize=["x", "y"])
    assert debate(llm, FakeRetriever([[], [], []]), make_case(), 5).fields is None


def test_debate_wrong_typed_fields_do_not_raise(tmp_path):
    bad = {"claims": "x", "conclusion": 3, "missing_facts": ["", 5, "ngày vay"]}
    llm = make_llm(tmp_path, query=[Q, Q, Q], agent_general=[POS, POS], agent_special=[POS, POS],
                   agent_critic=[bad, {"missing_facts": "x"}], synthesize=[ANSWER_OK])
    res = debate(llm, FakeRetriever([[], [], []]), make_case(), 5)
    assert res.missing_facts == () and res.fields is not None


def test_debate_critic_missing_facts_filtered_to_nonempty_strings(tmp_path):
    bad = {"missing_facts": ["", 5, "ngày vay"]}
    llm = make_llm(tmp_path, query=[Q, Q, Q], agent_general=[POS, POS], agent_special=[POS, POS],
                   agent_critic=[bad, "x", "y"], synthesize=[ANSWER_OK])
    assert debate(llm, FakeRetriever([[], [], []]), make_case(), 5).missing_facts == ("ngày vay",)


def test_debate_round2_prompt_shows_other_positions_and_no_labels(tmp_path):
    case = make_case(domain="DOMAIN_BÍ_MẬT", notes="GHI_CHÚ")
    llm = make_llm(tmp_path, query=[Q, Q, Q], agent_general=[POS, POS], agent_special=[POS, POS],
                   agent_critic=[CRIT, CRIT], synthesize=[ANSWER_OK])
    debate(llm, FakeRetriever([[], [], []]), case, 5)
    text = json.dumps([m for _, m in llm.client.seen], ensure_ascii=False)
    assert "DOMAIN_BÍ_MẬT" not in text and "GHI_CHÚ" not in text and "ngày vay" in text


def test_debate_rate_limit_mid_debate_propagates(tmp_path):
    llm = make_llm(tmp_path, query=[Q, Q, Q], agent_general=[POS, RAISE_RATE_LIMIT], agent_special=[POS],
                   agent_critic=[POS])
    with pytest.raises(openai.RateLimitError):
        debate(llm, FakeRetriever([[], [], []]), make_case(), 5)


def test_b2_answer_uses_canonical_first_retrieval_and_records_calls(tmp_path):
    llm = make_llm(tmp_path, query=[Q, Q, Q], agent_general=[POS, POS], agent_special=[POS, POS],
                   agent_critic=[POS, POS], synthesize=[ANSWER_OK])
    r = FakeRetriever([[chunk("BLDS2015_Dieu357")], [chunk("BLDS2015_Dieu468_Khoan1")], [], []])
    a = DebatePipeline(llm, r, 5).run(make_case())
    assert a.config == "b2" and a.first_retrieval == ("BLDS2015_Dieu357",) and a.seen_articles == ("BLDS2015_Dieu468",)
    assert len(a.trace["calls"]) == 10 and a.llm_requests == 10


def test_b2_invalid_synthesis_sets_error(tmp_path):
    llm = make_llm(tmp_path, query=[Q, Q, Q], agent_general=[POS, POS], agent_special=[POS, POS],
                   agent_critic=[POS, POS], synthesize=["x", "y"])
    a = DebatePipeline(llm, FakeRetriever([[], [], [], []]), 5).run(make_case())
    assert a.error == "invalid_json"


def test_build_pipeline_b2(tmp_path):
    assert build_pipeline("b2", make_llm(tmp_path), FakeRetriever(), 5).name == "b2"
