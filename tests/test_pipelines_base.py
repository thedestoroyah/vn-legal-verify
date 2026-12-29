import json

from fakes import ANSWER_ABSTAIN, ANSWER_OK, chunk, make_case
from legal_verify.pipelines.registry import CONFIGS, build_pipeline
from legal_verify.pipelines.base import Answer, case_prompt, format_context, parse_final, render
from legal_verify.prompts import BASE_RULES, LAW_TABLE, ROLES
from legal_verify.qa_bridge import cited_ids
import pytest


def test_case_prompt_never_leaks_labels():
    c = make_case(acceptable_conclusion="KẾT_LUẬN_BÍ_MẬT", gold_citations=("BLDS2015_Dieu468",), notes="GHI_CHÚ", group="conflict")
    p = case_prompt(c)
    assert all(s not in p for s in ("KẾT_LUẬN_BÍ_MẬT", "BLDS2015_Dieu468", "GHI_CHÚ", "conflict"))
    assert c.question in p and c.facts[0] in p and c.event_date in p


def test_render_brackets_and_abstention():
    a = Answer("c1", "b0", ({"text": "Lãi tối đa 20%", "citations": ["BLDS2015_Dieu468"]},), "Hợp lệ", True, "thiếu ngày vay")
    t = render(a)
    assert t.splitlines()[0] == "KHÔNG ĐỦ CĂN CỨ: thiếu ngày vay"
    assert "Lãi tối đa 20% [BLDS2015_Dieu468]" in t and cited_ids(t) == ["BLDS2015_Dieu468"]


def test_render_claim_without_citation_has_no_brackets():
    a = Answer("c1", "b0", ({"text": "Không rõ", "citations": []},), "Xong", False)
    assert render(a) == "Không rõ\nKết luận: Xong"


def test_answer_round_trips_exactly():
    a = Answer("c1", "b1", ({"text": "x", "citations": ["A_Dieu1", "B_Dieu2"]},), "y", True, "z", error="e",
               trace={"steps": [1, 2]}, seen_articles=("A_Dieu1",), first_retrieval=("B_Dieu2",), llm_requests=3)
    assert Answer.from_dict(a.to_dict()) == a
    assert Answer.from_dict(json.loads(json.dumps(a.to_dict()))) == a
    back = Answer.from_dict(a.to_dict())
    assert isinstance(back.claims, tuple) and isinstance(back.seen_articles, tuple) and isinstance(back.first_retrieval, tuple)


def test_parse_final_valid_and_missing_keys():
    claims, conclusion, abstain, reason = parse_final(ANSWER_OK)
    assert claims == tuple(ANSWER_OK["claims"]) and conclusion == "Không quá 20%/năm." and abstain is False and reason == ""
    assert parse_final({}) == ((), "", False, "")
    assert parse_final(ANSWER_ABSTAIN)[2:] == (True, "thiếu ngày vay")


def test_parse_final_sanitizes():
    raw = {"claims": [{"text": "ok", "citations": ["A_Dieu1", 5, None]}, {"text": ""}, {"text": 3}, "x", {"citations": ["A_Dieu1"]},
                      {"text": "không list", "citations": "A_Dieu1"}],
           "abstain": "true", "conclusion": "k"}
    claims, _, abstain, _ = parse_final(raw)
    assert claims == ({"text": "ok", "citations": ["A_Dieu1"]}, {"text": "không list", "citations": []})
    assert abstain is False
    assert parse_final({"claims": "bậy"})[0] == ()


def test_parse_final_strips_brackets_and_drops_empty_citations():
    raw = {"claims": [{"text": "x", "citations": ["[BLDS2015_Dieu468]", " BLDS2015_Dieu357 ", "[ LTM2005_Dieu306 ]", "[]", "  ", ""]}]}
    assert parse_final(raw)[0][0]["citations"] == ["BLDS2015_Dieu468", "BLDS2015_Dieu357", "LTM2005_Dieu306"]


def test_format_context():
    c = chunk("BLDS2015_Dieu468", "nội dung điều")
    assert format_context([c]) == "[BLDS2015_Dieu468] Văn bản BLDS2015 Điều 468 Tiêu đề: nội dung điều"


def test_base_rules_shared_content():
    for code in ("BLDS2015", "LDN2020", "LTM2005", "BLLD2019"):
        assert code in LAW_TABLE
    assert "Bộ luật Dân sự 2015" in LAW_TABLE and "Bộ luật Lao động 2019" in LAW_TABLE
    assert "_Dieu" in BASE_RULES and "_Khoan" in BASE_RULES and "abstain_reason" in BASE_RULES
    assert "Dieu468" not in BASE_RULES
    assert ROLES["answer"] not in ROLES["author"]


def test_build_pipeline_registry():
    assert set(CONFIGS) == {"b0", "b1", "b1plus", "b2", "b3", "b4", "b4_no_debate", "b4_no_verify", "b4_no_hierarchy",
                            "b4_no_gate", "b1_wide", "b4_v2", "b4_v2x", "b4_xn"}  # b1_wide (Kế hoạch 4), b4_v2, b4_v2x (Kế hoạch 7), b4_xn (Kế hoạch 8): ngoài 10 cấu hình đăng ký trước
    assert build_pipeline("b0", llm=None, retriever=object(), k=9).name == "b0"
    with pytest.raises(ValueError):
        build_pipeline("zzz", llm=None)


def test_base_rules_bytes_are_frozen_for_cache_keys():
    import hashlib
    assert hashlib.sha256(BASE_RULES.encode()).hexdigest() == "f7754f964aad391192d5ba0b21ce51114485dda647efecf0ca6090046f6adab9"


def test_no_role_sentence_is_prefix_of_another():
    roles = list(ROLES.values())
    assert not [(a, b) for a in roles for b in roles if a != b and b.startswith(a)]


EXCERPTS_SENTENCE = "Chỉ dựa vào các đoạn trích luật được cung cấp."


def test_b1_and_b1plus_system_prompts_stay_byte_identical():
    from legal_verify.pipelines.b1_rag import SYSTEM
    from legal_verify.pipelines.b1plus_reflect import REVISE_SYSTEM
    assert SYSTEM == ROLES["answer"] + BASE_RULES + EXCERPTS_SENTENCE
    assert REVISE_SYSTEM == ROLES["revise"] + BASE_RULES + EXCERPTS_SENTENCE


def test_agent_rules_share_the_excerpts_sentence():
    from legal_verify.prompts import AGENT_RULES, CRITIC_RULES
    assert EXCERPTS_SENTENCE in AGENT_RULES and EXCERPTS_SENTENCE in CRITIC_RULES


def _prompt_constants():
    from legal_verify import prompts
    return [v for name, v in vars(prompts).items() if name.isupper() and isinstance(v, str)] + [
        *prompts.ROLES.values(), *prompts.QUERY_PERSPECTIVES.values()]


@pytest.mark.parametrize("word", ["thời hiệu", "phạt vi phạm", "lãi chậm", "bồi thường"])
def test_prompt_constants_have_no_topic_hints(word):
    assert not [p for p in _prompt_constants() if word in p]


def test_query_perspectives_list_no_topics_in_parentheses():
    from legal_verify.prompts import QUERY_PERSPECTIVES
    assert not [p for p in QUERY_PERSPECTIVES.values() if "(" in p]
