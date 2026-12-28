from fakes import ANSWER_OK, Q, FakeRetriever, chunk, make_case, make_llm
from legal_verify.debate import AGENT_SYSTEM
from legal_verify.pipelines.registry import build_pipeline

NO_MISSING = {"claims": [], "conclusion": "x", "missing_facts": []}
MISSING = {"claims": [], "conclusion": "x", "missing_facts": ["ngày giao kết hợp đồng"]}


def _retriever():
    return FakeRetriever([[chunk("BLDS2015_Dieu468")], [chunk("BLDS2015_Dieu468_Khoan1")],
                          [chunk("LTM2005_Dieu306")], [chunk("BLDS2015_Dieu357")]])


def _run(tmp_path, **replies):
    llm = make_llm(tmp_path, query=[Q, Q, Q], **replies)
    return llm, build_pipeline("b4_v2", llm, _retriever(), k=5).run(make_case())


def test_answers_when_independent_critic_lists_nothing(tmp_path):
    llm, a = _run(tmp_path, answer=[ANSWER_OK], agent_critic=[NO_MISSING])
    assert a.config == "b4_v2" and a.error is None and a.llm_requests == 5
    assert not a.abstained and a.claims == tuple(ANSWER_OK["claims"])
    assert a.trace["gate"] == {"model_abstained": False, "missing_facts": []}


def test_critic_reads_same_excerpts_and_never_sees_the_draft(tmp_path):
    llm, _ = _run(tmp_path, answer=[ANSWER_OK], agent_critic=[NO_MISSING])
    draft, critic = llm.client.seen[-2][1], llm.client.seen[-1][1]
    assert critic[0]["content"] == AGENT_SYSTEM["critic"]
    assert critic[1]["content"] == draft[1]["content"] and ANSWER_OK["conclusion"] not in critic[1]["content"]


def test_refuses_when_critic_lists_missing_fact_and_keeps_draft_text(tmp_path):
    _, a = _run(tmp_path, answer=[ANSWER_OK], agent_critic=[MISSING])
    assert a.abstained and a.abstain_reason == "Thiếu dữ kiện: ngày giao kết hợp đồng"
    assert a.conclusion == ANSWER_OK["conclusion"] and a.trace["gate"]["missing_facts"] == ["ngày giao kết hợp đồng"]


def test_draft_refusal_keeps_its_own_reason(tmp_path):
    refusal = {"claims": [], "conclusion": "", "abstain": True, "abstain_reason": "không rõ ngày"}
    _, a = _run(tmp_path, answer=[refusal], agent_critic=[NO_MISSING])
    assert a.abstained and a.abstain_reason == "không rõ ngày" and a.trace["gate"]["model_abstained"]


def test_broken_critic_json_counts_as_no_objection(tmp_path):
    _, a = _run(tmp_path, answer=[ANSWER_OK], agent_critic=["hỏng", "vẫn hỏng"])
    assert not a.abstained and a.error is None and a.trace["critic"] is None


def test_broken_draft_json_is_an_error_and_skips_the_critic(tmp_path):
    llm, a = _run(tmp_path, answer=["hỏng", "vẫn hỏng"])
    assert a.error == "invalid_json" and not a.abstained and llm.client.seen[-1][0] == "answer"


def test_cross_critic_is_asked_to_another_model_and_counted(tmp_path):
    from legal_verify.pipelines.b4_v2 import CrossCriticPipeline
    llm = make_llm(tmp_path / "a", query=[Q, Q, Q], answer=[ANSWER_OK])  # không có agent_critic: gọi nhầm sẽ KeyError
    critic = make_llm(tmp_path / "b", agent_critic=[MISSING])
    critic.model = "mô hình khác"
    a = CrossCriticPipeline(llm, _retriever(), 5, critic).run(make_case())
    assert a.config == "b4_v2x" and a.abstained and a.trace["critic_model"] == "mô hình khác"
    assert a.llm_requests == 5 and llm.requests == 5  # vòng chạy đếm lượt gọi qua LLM chính


def test_cross_critic_loads_model_from_critic_env_prefix(tmp_path, monkeypatch):
    from legal_verify.pipelines import b4_v2
    prefixes = []
    monkeypatch.setattr(b4_v2, "load_llm", lambda p: prefixes.append(p) or make_llm(tmp_path / "b", agent_critic=[NO_MISSING]))
    llm = make_llm(tmp_path / "a", query=[Q, Q, Q], answer=[ANSWER_OK])
    assert not build_pipeline("b4_v2x", llm, _retriever(), k=5).run(make_case()).abstained and prefixes == ["CRITIC"]
