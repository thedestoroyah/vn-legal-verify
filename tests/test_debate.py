import json

import openai
import pytest

from fakes import ANSWER_OK, CRIT, POS, Q, RAISE_RATE_LIMIT, FakeRetriever, chunk, make_case, make_llm
from legal_verify.debate import agent_retrieval, debate
from legal_verify.pipelines.registry import build_pipeline
from legal_verify.pipelines.b2_debate import DebatePipeline
from legal_verify.prompts import AGENT_RULES, BASE_RULES, ROLES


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
    assert res.missing_facts == ("ngày vay",) and res.fields is not None  # vòng 2 sai kiểu: lùi về vòng 1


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


def _critic_debate(tmp_path, critic, general=(POS, POS)):
    llm = make_llm(tmp_path, query=[Q, Q, Q], agent_general=list(general), agent_special=[POS, POS], agent_critic=critic,
                   synthesize=[ANSWER_OK])
    return llm, debate(llm, FakeRetriever([[], [], []]), make_case(), 5)


def test_debate_critic_round2_empty_list_means_resolved(tmp_path):
    assert _critic_debate(tmp_path, [CRIT, POS])[1].missing_facts == ()


def test_debate_critic_round2_list_replaces_round1(tmp_path):
    assert _critic_debate(tmp_path, [CRIT, {**POS, "missing_facts": ["giá trị khác"]}])[1].missing_facts == ("giá trị khác",)


@pytest.mark.parametrize("round2", [["x", "y"], [{"conclusion": "k"}], [{"missing_facts": "ngày"}], [{"missing_facts": None}]],
                         ids=["dropped", "no_key", "wrong_type", "null"])
def test_debate_critic_round2_unusable_falls_back_to_round1(tmp_path, round2):
    assert _critic_debate(tmp_path, [CRIT, *round2])[1].missing_facts == ("ngày vay",)


def test_debate_only_critic_gets_missing_facts_schema(tmp_path):
    llm, _ = _critic_debate(tmp_path, [POS, POS])
    systems = {role: m[0]["content"] for role, m in llm.client.seen}
    assert "missing_facts" not in AGENT_RULES
    assert systems["agent_general"] == ROLES["agent_general"] + AGENT_RULES
    assert systems["agent_special"] == ROLES["agent_special"] + AGENT_RULES
    assert '"missing_facts": [str]' in systems["agent_critic"]


def test_critic_rules_ask_only_for_decisive_facts():
    from legal_verify.prompts import CRITIC_RULES
    for phrase in ("tình huống không nêu", "quy định mặc định của luật có trong các đoạn trích", "kết luận đổi theo chính các đoạn trích đó",
                   "thiếu căn cứ pháp lý", "chi tiết phụ", "nên biết thêm", "[]"):
        assert phrase in CRITIC_RULES
    assert ROLES["agent_critic"] == "Bạn là người phản biện, xét kết luận nào đứng vững trước dữ kiện của tình huống và các đoạn trích luật."


def test_debate_stray_missing_facts_of_other_agents_never_reach_any_prompt(tmp_path):
    stray = {**POS, "missing_facts": ["DỮ_KIỆN_LẠC"]}
    llm, res = _critic_debate(tmp_path, [POS, POS], general=(stray, stray))
    assert "DỮ_KIỆN_LẠC" not in json.dumps([m for _, m in llm.client.seen], ensure_ascii=False) and res.missing_facts == ()


def _stance_of(text):
    return {"claims": [{"text": text, "citations": []}], "conclusion": "k"}


def test_debate_round2_prompt_has_own_stance_others_and_neutral_task(tmp_path):
    from legal_verify.prompts import ROUND2_TASK
    llm = make_llm(tmp_path, query=[Q, Q, Q], agent_general=[_stance_of("LẬP_TRƯỜNG_G"), POS],
                   agent_special=[_stance_of("LẬP_TRƯỜNG_S"), POS], agent_critic=[_stance_of("LẬP_TRƯỜNG_C"), POS],
                   synthesize=[ANSWER_OK])
    debate(llm, FakeRetriever([[], [], []]), make_case(), 5)
    assert llm.requests == 10
    first, second = [m[1]["content"] for role, m in llm.client.seen if role == "agent_general"]
    assert "LẬP_TRƯỜNG" not in first and ROUND2_TASK not in first
    own, others = second.index("Lập trường vòng 1 của bạn"), second.index("Lập trường vòng 1 của các tác nhân khác")
    assert own < second.index("LẬP_TRƯỜNG_G") < others < second.index("LẬP_TRƯỜNG_S") < second.index("LẬP_TRƯỜNG_C")
    assert second.endswith(ROUND2_TASK)
    assert "giữ hoặc sửa" in ROUND2_TASK and "chỗ thay đổi" in ROUND2_TASK and "chưa chắc nằm trong" in ROUND2_TASK


def test_debate_round2_omits_own_block_when_own_round1_failed(tmp_path):
    llm = make_llm(tmp_path, query=[Q, Q, Q], agent_general=["x", "y", POS], agent_special=[POS, POS], agent_critic=[POS, POS],
                   synthesize=[ANSWER_OK])
    debate(llm, FakeRetriever([[], [], []]), make_case(), 5)
    user = [m[1]["content"] for role, m in llm.client.seen if role == "agent_general"][-1]
    assert "Lập trường vòng 1 của bạn" not in user and "Lập trường vòng 1 của các tác nhân khác" in user


def test_debate_synthesis_system_ends_with_excerpts_sentence(tmp_path):
    llm, _ = _critic_debate(tmp_path, [POS, POS])
    system = next(m[0]["content"] for role, m in llm.client.seen if role == "synthesize")
    assert system == ROLES["synthesize"] + BASE_RULES + "Chỉ dựa vào các đoạn trích luật được cung cấp."


def test_critic_rules_require_situational_facts_not_legal_provisions():
    from legal_verify.prompts import CRITIC_RULES
    for phrase in ("sự việc cụ thể của tình huống", "không phải tên hay nội dung của một quy định pháp luật",
                   "khả năng ngoại lệ mà dữ kiện không gợi ra"):
        assert phrase in CRITIC_RULES


def test_agent_retrieval_returns_queries_per_agent_filtered_chunks_and_union(tmp_path):
    llm = make_llm(tmp_path, query=[Q, Q, Q])
    r = FakeRetriever([[chunk("BLDS2015_Dieu468_Khoan1"), chunk("LTM2005_Dieu306")],
                       [chunk("LTM2005_Dieu306"), chunk("BLDS2015_Dieu357")], [chunk("BLDS2015_Dieu357")]])
    queries, own, chunks = agent_retrieval(llm, r, make_case(), 5)
    assert llm.requests == 3 and set(queries) == {"general", "special", "critic"}
    assert [c["chunk_id"] for c in own["general"]] == ["BLDS2015_Dieu468_Khoan1"]
    assert [c["chunk_id"] for c in own["special"]] == ["LTM2005_Dieu306"]
    assert [c["chunk_id"] for c in own["critic"]] == ["BLDS2015_Dieu357"]
    assert [c["chunk_id"] for c in chunks] == ["BLDS2015_Dieu468_Khoan1", "LTM2005_Dieu306", "BLDS2015_Dieu357"]
