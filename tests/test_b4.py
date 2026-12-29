from dataclasses import replace
from pathlib import Path

import openai
import pytest

from fakes import (ANSWER_ABSTAIN, ANSWER_OK, ANSWER_OK_BRACKETED, CRIT, GOOD, POS, Q, RAISE_RATE_LIMIT, FakeRetriever, chunk,
                   make_answer, make_case, make_llm)
from legal_verify.pipelines.registry import CONFIGS, build_pipeline
from legal_verify.pipelines.b4_framework import FrameworkPipeline, analyze, apply_gate
from legal_verify.pipelines.base import render
from legal_verify.qa_bridge import cited_ids

ANALYSIS_CIVIL = {"facts": ["x"], "relation": "dan_su", "event_date": None}


def test_analyze_parses_and_degrades(tmp_path):
    ok = analyze(make_llm(tmp_path / "a", analyze=[ANALYSIS_CIVIL]), make_case())
    assert ok == {"facts": ["x"], "relation": "dan_su", "event_date": None}
    empty = {"facts": [], "relation": None, "event_date": None}
    assert analyze(make_llm(tmp_path / "b", analyze=[{**ANALYSIS_CIVIL, "relation": "hinh_su"}]), make_case())["relation"] is None
    assert analyze(make_llm(tmp_path / "c", analyze=["xx", "xx"]), make_case()) == empty
    assert analyze(make_llm(tmp_path / "d", analyze=[{"facts": "x", "relation": 3, "event_date": 5}]), make_case()) == empty


def test_apply_gate_rules():
    g = {"f_claim": 0.8, "conflicts_unresolved": 0, "missing_facts": [], "model_abstained": False}
    base = make_answer(trace={"gate": g})
    assert not apply_gate(base, 0.7).abstained and apply_gate(base, 0.7).trace["tau"] == 0.7
    assert apply_gate(base, 0.9).abstained and "F_claim 0.80 < τ 0.90" in apply_gate(base, 0.9).abstain_reason
    assert "Thiếu dữ kiện: ngày vay" in apply_gate(replace(base, trace={"gate": {**g, "missing_facts": ["ngày vay"]}}), 0.0).abstain_reason
    assert apply_gate(replace(base, trace={"gate": {**g, "conflicts_unresolved": 1}}), 0.0).abstained
    assert not apply_gate(replace(base, trace={"gate": {**g, "f_claim": None}}), 0.99).abstained
    own = replace(base, abstained=True, abstain_reason="thiếu ngày", trace={"gate": {**g, "model_abstained": True}})
    assert apply_gate(own, 0.0).abstain_reason == "thiếu ngày"
    assert apply_gate(make_answer(), 0.5) == make_answer()


def test_apply_gate_recomputes_from_trace_and_is_pure():
    g = {"f_claim": 0.8, "conflicts_unresolved": 0, "missing_facts": [], "model_abstained": False}
    base = make_answer(trace={"gate": g})
    strict = apply_gate(base, 0.9)
    assert base.trace == {"gate": g} and not base.abstained  # không sửa bản cũ
    loose = apply_gate(strict, 0.5)  # derive từ answers của tau khác
    assert not loose.abstained and loose.abstain_reason == "" and loose.trace["tau"] == 0.5
    assert strict.claims == base.claims and strict.conclusion == base.conclusion


def _full_llm(tmp_path, critic=POS, verify=(GOOD,), **extra):
    return make_llm(tmp_path, analyze=[ANALYSIS_CIVIL], query=[Q, Q, Q], agent_general=[POS, POS], agent_special=[POS, POS],
                    agent_critic=[critic, critic], synthesize=[ANSWER_OK], verify=list(verify), **extra)


def test_b4_full_flow_counts_calls_and_records_trace(tmp_path, store):
    a = FrameworkPipeline(_full_llm(tmp_path), FakeRetriever([[], [], [], []]), store, tau=0.5).run(make_case())
    assert a.config == "b4" and not a.abstained and a.llm_requests == 12 and len(a.trace["calls"]) == 12
    assert {"analysis", "debate", "rounds", "gate", "tau", "calls"} <= set(a.trace) and a.trace["gate"]["f_claim"] == 1.0


def test_b4_invalid_json_synthesis_is_error_not_abstention(tmp_path, store):
    llm = make_llm(tmp_path, analyze=[ANALYSIS_CIVIL], query=[Q, Q, Q], agent_general=[POS, POS], agent_special=[POS, POS],
                   agent_critic=[POS, POS], synthesize=["xx", "xx"])
    a = FrameworkPipeline(llm, FakeRetriever([[], [], [], []]), store, tau=0.9).run(make_case())
    assert a.error == "invalid_json" and not a.abstained
    assert "gate" not in a.trace and "tau" not in a.trace and a.trace["rounds"] == []


def test_b4_abstains_when_critic_reports_missing_facts(tmp_path, store):
    a = FrameworkPipeline(_full_llm(tmp_path, critic=CRIT), FakeRetriever([[], [], [], []]), store).run(make_case())
    assert a.abstained and "Thiếu dữ kiện: ngày vay" in a.abstain_reason


def test_b4_unresolved_conflict_after_two_revisions_abstains(tmp_path, store):
    blds = {**ANSWER_OK, "claims": [{"text": "lãi chậm trả 10%/năm", "citations": ["BLDS2015_Dieu357"]}]}
    ok357 = {"claims": [{"index": 0, "label": "supported", "quote": "Bên chậm trả tiền phải trả lãi", "source": "BLDS2015_Dieu357"}]}
    conflict = {"conflicts": [{"claim_index": 0, "special_citation": "LTM2005_Dieu306", "reason": "LTM quy định riêng"}]}
    rev = [{**blds, "conclusion": f"bản sửa {i}"} for i in (1, 2)]
    llm = make_llm(tmp_path, analyze=[{**ANALYSIS_CIVIL, "relation": "thuong_mai"}], query=[Q, Q, Q], agent_general=[POS, POS],
                   agent_special=[POS, POS], agent_critic=[POS, POS], synthesize=[blds], verify=[ok357] * 3,
                   hierarchy=[conflict] * 3, fix=rev)
    r = FakeRetriever([[], [], [], [], [chunk("LTM2005_Dieu306")], [chunk("LTM2005_Dieu306")], [chunk("LTM2005_Dieu306")]])
    a = FrameworkPipeline(llm, r, store).run(make_case())
    assert a.abstained and a.trace["gate"]["conflicts_unresolved"] == 1 and len(a.trace["rounds"]) == 3 and a.llm_requests == 19


def test_b4_ablations(tmp_path, store):
    no_verify = FrameworkPipeline(_full_llm(tmp_path / "v", verify=()), FakeRetriever([[], [], [], []]), store,
                                  tau=0.99, verify=False, name="b4_no_verify").run(make_case())
    assert no_verify.llm_requests == 11 and no_verify.trace["gate"]["f_claim"] is None and not no_verify.abstained
    assert no_verify.trace["rounds"] == []
    llm = make_llm(tmp_path / "d", analyze=[ANALYSIS_CIVIL], answer=[ANSWER_OK], verify=[GOOD])
    no_debate = FrameworkPipeline(llm, FakeRetriever([[], []]), store, debate=False, name="b4_no_debate").run(make_case())
    assert no_debate.llm_requests == 3 and no_debate.trace["gate"]["missing_facts"] == [] and "debate" not in no_debate.trace
    no_gate = FrameworkPipeline(_full_llm(tmp_path / "g", critic=CRIT), FakeRetriever([[], [], [], []]), store,
                                gate=False, name="b4_no_gate").run(make_case())
    assert not no_gate.abstained and no_gate.config == "b4_no_gate"
    assert no_gate.trace["gate"]["missing_facts"] == ["ngày vay"] and "tau" not in no_gate.trace


def test_b4_no_verify_still_runs_hierarchy_once_on_draft(tmp_path, store):
    blds = {**ANSWER_OK, "claims": [{"text": "lãi chậm trả 10%/năm", "citations": ["BLDS2015_Dieu357"]}]}
    conflict = {"conflicts": [{"claim_index": 0, "special_citation": "LTM2005_Dieu306", "reason": "riêng"}]}
    llm = make_llm(tmp_path, analyze=[{**ANALYSIS_CIVIL, "relation": "thuong_mai"}], query=[Q, Q, Q], agent_general=[POS, POS],
                   agent_special=[POS, POS], agent_critic=[POS, POS], synthesize=[blds], hierarchy=[conflict])
    r = FakeRetriever([[], [], [], [], [chunk("LTM2005_Dieu306")]])
    a = FrameworkPipeline(llm, r, store, verify=False, name="b4_no_verify").run(make_case())
    assert a.trace["gate"]["conflicts_unresolved"] == 1 and a.abstained and a.trace["rounds"] == []
    assert a.llm_requests == 12 and "LTM2005_Dieu306" in a.seen_articles


def test_b4_rate_limit_propagates_and_model_abstain_short_circuits(tmp_path, store):
    with pytest.raises(openai.RateLimitError):
        FrameworkPipeline(make_llm(tmp_path, analyze=[RAISE_RATE_LIMIT]), FakeRetriever([[]]), store).run(make_case())
    llm = make_llm(tmp_path / "a", analyze=[ANALYSIS_CIVIL], query=[Q, Q, Q], agent_general=[POS, POS], agent_special=[POS, POS],
                   agent_critic=[POS, POS], synthesize=[ANSWER_ABSTAIN])
    a = FrameworkPipeline(llm, FakeRetriever([[], [], [], []]), store).run(make_case())
    assert a.abstained and a.abstain_reason == ANSWER_ABSTAIN["abstain_reason"] and a.llm_requests == 11


def _run_xn(tmp_path, store, debate_critic=POS, own_critic=POS, synthesis=ANSWER_OK, checks=()):
    """Chạy b4_xn: phản biện trong tranh luận, phản biện độc lập, bản tổng hợp, rồi các lượt kiểm điều kiện (role "answer")."""
    llm = make_llm(tmp_path, analyze=[ANALYSIS_CIVIL], query=[Q, Q, Q], agent_general=[POS, POS], agent_special=[POS, POS],
                   agent_critic=[debate_critic, debate_critic, own_critic], synthesize=[synthesis], answer=list(checks),
                   **({} if synthesis["abstain"] else {"verify": [GOOD]}))
    return build_pipeline("b4_xn", llm, FakeRetriever([[], [chunk("BLDS2015_Dieu468")], [], []]), 5, store).run(make_case()), llm


@pytest.mark.parametrize("own_critic", [POS, CRIT])
@pytest.mark.parametrize("checks, refused, asked", [([ANSWER_OK] * 3, False, 3), ([ANSWER_ABSTAIN], True, 1), ([ANSWER_OK, ANSWER_ABSTAIN], True, 2),
                                                     ([{"claims": []}], True, 1), (["xx", "xx"], True, 2)])
def test_b4_xn_keeps_the_critics_refusal_only_if_a_check_agrees(tmp_path, store, own_critic, checks, refused, asked):
    # hai phản biện dùng chung một prompt nên trùng ý vẫn chưa đủ; lượt kiểm hỏng thì giữ lời từ chối
    a, llm = _run_xn(tmp_path, store, CRIT, own_critic, checks=checks)
    assert a.config == "b4_xn" and a.abstained is refused and a.llm_requests == 12 + 1 + asked
    assert a.trace["gate_signals"] == {"model_abstained": False, "conflicts_unresolved": 0, "missing_facts": ["ngày vay"]}
    assert a.conclusion == ANSWER_OK["conclusion"]
    asked_with = {role: m[1]["content"] for role, m in llm.client.seen}
    # cả hai lượt đọc đúng đoạn trích của bước tổng hợp, không thấy lập trường của tác nhân nào
    assert "BLDS2015_Dieu468" in asked_with["answer"] and asked_with["agent_critic"] == asked_with["answer"]
    assert asked_with["synthesize"].startswith(asked_with["answer"] + "\n\nLập trường của các tác nhân:")


def test_b4_xn_can_refuse_what_the_debate_missed(tmp_path, store):
    a, _ = _run_xn(tmp_path / "a", store, own_critic=CRIT, checks=[ANSWER_ABSTAIN])
    assert a.abstained and "Thiếu dữ kiện: ngày vay" in a.abstain_reason and a.trace["gate_signals"]["missing_facts"] == []
    b, _ = _run_xn(tmp_path / "b", store, own_critic=CRIT, checks=[ANSWER_OK] * 3)
    assert not b.abstained


def test_b4_xn_overrules_a_self_refusal_nobody_shares(tmp_path, store):
    own = {**ANSWER_OK, "conclusion": "Lượt kiểm trả lời."}
    a, _ = _run_xn(tmp_path / "a", store, synthesis=ANSWER_ABSTAIN, checks=[own, ANSWER_OK, ANSWER_OK])
    assert not a.abstained and a.conclusion == own["conclusion"] and a.claims and a.trace["gate"]["f_claim"] is None
    assert a.trace["gate_signals"]["model_abstained"]
    kept, _ = _run_xn(tmp_path / "b", store, synthesis=ANSWER_ABSTAIN, own_critic=CRIT)  # phản biện độc lập đồng ý: không hỏi thêm
    assert kept.abstained and kept.abstain_reason == ANSWER_ABSTAIN["abstain_reason"] and kept.llm_requests == 12
    agreed, _ = _run_xn(tmp_path / "c", store, synthesis=ANSWER_ABSTAIN, checks=[ANSWER_ABSTAIN])
    assert agreed.abstained and agreed.abstain_reason == ANSWER_ABSTAIN["abstain_reason"]


def test_b4_xn_asks_only_one_extra_question_when_nobody_doubts(tmp_path, store):
    a, _ = _run_xn(tmp_path, store)
    assert not a.abstained and a.llm_requests == 13


def test_b4_xn_no_longer_refuses_for_an_unresolved_conflict(tmp_path, store):
    conflict = {"conflicts": [{"claim_index": 0, "special_citation": "LTM2005_Dieu306", "reason": "riêng"}]}
    def run(name, critics):
        llm = make_llm(tmp_path / name, analyze=[{**ANALYSIS_CIVIL, "relation": "thuong_mai"}], query=[Q, Q, Q], agent_general=[POS, POS],
                       agent_special=[POS, POS], agent_critic=[POS] * critics, synthesize=[BLDS_ANSWER], verify=[OK_357] * 3,
                       hierarchy=[conflict] * 3, fix=[{**BLDS_ANSWER, "conclusion": f"bản sửa {i}"} for i in (1, 2)])
        return build_pipeline(name, llm, FakeRetriever([[], [], [], [], *[[chunk("LTM2005_Dieu306")]] * 3]), 5, store).run(make_case())
    old, new = run("b4", 2), run("b4_xn", 3)
    assert old.abstained and not new.abstained and (new.claims, new.conclusion) == (old.claims, old.conclusion)
    assert new.trace["gate_signals"]["conflicts_unresolved"] == 1


def test_b4_sources_never_read_the_conflict_table():
    src = "".join(Path(p).read_text(encoding="utf-8") for p in
                  ("legal_verify/pipelines/b4_framework.py", "legal_verify/hierarchy.py", "legal_verify/debate.py", "legal_verify/refine.py"))
    assert "conflict_candidates" not in src


def test_registry_has_all_configs_and_store_guard(tmp_path):
    assert {"b2", "b3", "b4", "b4_no_debate", "b4_no_verify", "b4_no_hierarchy", "b4_no_gate"} <= set(CONFIGS)
    for name in ("b4", "b4_no_gate"):
        with pytest.raises(ValueError, match="store"):
            build_pipeline(name, make_llm(tmp_path), FakeRetriever())


def test_build_pipeline_sets_b4_flags_and_tau(tmp_path, store):
    p = build_pipeline("b4_no_hierarchy", make_llm(tmp_path), FakeRetriever(), 3, store, 0.6)
    assert (p.name, p.k, p.tau, p.hierarchy, p.debate, p.verify, p.gate) == ("b4_no_hierarchy", 3, 0.6, False, True, True, True)


@pytest.mark.parametrize("f_claim", [0.0, None])
def test_apply_gate_refuses_answer_without_claims(f_claim):
    g = {"f_claim": f_claim, "conflicts_unresolved": 0, "missing_facts": [], "model_abstained": False}
    a = apply_gate(make_answer(claims=(), trace={"gate": g}), 0.0)
    assert a.abstained and a.abstain_reason == "Không có mệnh đề để kiểm chứng"
    own = apply_gate(make_answer(claims=(), abstained=True, abstain_reason="thiếu ngày",
                                 trace={"gate": {**g, "model_abstained": True}}), 0.0)
    assert own.abstain_reason == "thiếu ngày"


def test_b4_abstains_when_synthesis_returns_no_claims(tmp_path, store):
    empty = {**ANSWER_OK, "claims": []}
    llm = make_llm(tmp_path, analyze=[ANALYSIS_CIVIL], query=[Q, Q, Q], agent_general=[POS, POS], agent_special=[POS, POS],
                   agent_critic=[POS, POS], synthesize=[empty])
    a = FrameworkPipeline(llm, FakeRetriever([[], [], [], []]), store, tau=0.0).run(make_case())
    assert a.abstained and a.abstain_reason == "Không có mệnh đề để kiểm chứng"


BRACKETED_POS = {**POS, "claims": [{**POS["claims"][0], "citations": ["[BLDS2015_Dieu468]"]}]}


def test_b4_real_form_reply_with_brackets_flows_through_verification(tmp_path, store):
    verdict = {"claims": [{**GOOD["claims"][0], "source": "[BLDS2015_Dieu468]"}]}
    llm = make_llm(tmp_path, analyze=[ANALYSIS_CIVIL], query=[Q, Q, Q], agent_general=[BRACKETED_POS] * 2,
                   agent_special=[BRACKETED_POS] * 2, agent_critic=[BRACKETED_POS] * 2,
                   synthesize=[ANSWER_OK_BRACKETED], verify=[verdict] * 3, fix=[ANSWER_OK_BRACKETED] * 2)
    a = FrameworkPipeline(llm, FakeRetriever([[], [], [], []]), store, tau=0.5).run(make_case())
    assert a.trace["rounds"][0]["citation_issues"] == [] and a.trace["gate"]["f_claim"] == 1.0 and not a.abstained
    verify_user = next(m for role, m in llm.client.seen if role == "verify")[1]["content"]
    assert "[BLDS2015_Dieu468] Bộ luật Dân sự 2015" in verify_user
    assert cited_ids(render(a)) == ["BLDS2015_Dieu468"] and a.seen_articles == ("BLDS2015_Dieu468",)


def test_b4_bracketed_blds_claim_still_reaches_hierarchy_check(tmp_path, store):
    conflict = {"conflicts": [{"claim_index": 0, "special_citation": "[LTM2005_Dieu306]", "reason": "riêng"}]}
    llm = make_llm(tmp_path, analyze=[{**ANALYSIS_CIVIL, "relation": "thuong_mai"}], query=[Q, Q, Q], agent_general=[POS, POS],
                   agent_special=[POS, POS], agent_critic=[POS, POS], synthesize=[ANSWER_OK_BRACKETED], hierarchy=[conflict])
    r = FakeRetriever([[], [], [], [], [chunk("LTM2005_Dieu306")]])
    a = FrameworkPipeline(llm, r, store, verify=False, name="b4_no_verify").run(make_case())
    assert a.trace["gate"]["conflicts_unresolved"] == 1 and "LTM2005_Dieu306" in a.seen_articles


def test_b4_passes_gate_when_critic_resolves_missing_facts_in_round2(tmp_path, store):
    llm = make_llm(tmp_path, analyze=[ANALYSIS_CIVIL], query=[Q, Q, Q], agent_general=[POS, POS], agent_special=[POS, POS],
                   agent_critic=[CRIT, POS], synthesize=[ANSWER_OK], verify=[GOOD])
    a = FrameworkPipeline(llm, FakeRetriever([[], [], [], []]), store).run(make_case())
    assert not a.abstained and a.trace["gate"]["missing_facts"] == []


def _commercial_llm(tmp_path, synth, **extra):
    return make_llm(tmp_path, analyze=[{**ANALYSIS_CIVIL, "relation": "thuong_mai"}], query=[Q, Q, Q], agent_general=[POS, POS],
                    agent_special=[POS, POS], agent_critic=[POS, POS], synthesize=[synth], **extra)


BLDS_ANSWER = {**ANSWER_OK, "claims": [{"text": "lãi chậm trả 10%/năm", "citations": ["BLDS2015_Dieu357"]}]}
OK_357 = {"claims": [{"index": 0, "label": "supported", "quote": "Bên chậm trả tiền phải trả lãi", "source": "BLDS2015_Dieu357"}]}


def test_b4_no_verify_records_filtered_conflicts_in_trace(tmp_path, store):
    reply = {"conflicts": [{"claim_index": 0, "special_citation": "LTM2005_Dieu306", "reason": "riêng"},
                           {"claim_index": 0, "special_citation": "LTM2005_Dieu999", "reason": "mã bịa"}]}
    r = FakeRetriever([[], [], [], [], [chunk("LTM2005_Dieu306")]])
    a = FrameworkPipeline(_commercial_llm(tmp_path, BLDS_ANSWER, hierarchy=[reply]), r, store, verify=False, name="b4_no_verify").run(make_case())
    assert a.trace["conflicts"] == [{"claim_index": 0, "special_citation": "LTM2005_Dieu306", "reason": "riêng"}]


def test_b4_no_hierarchy_makes_no_hierarchy_call_and_no_extra_search(tmp_path, store):
    r = FakeRetriever([[], [], [], []])
    a = FrameworkPipeline(_commercial_llm(tmp_path, BLDS_ANSWER, verify=[OK_357]), r, store, hierarchy=False, name="b4_no_hierarchy").run(make_case())
    assert a.llm_requests == 12 and len(r.searches) == 4 and a.trace["gate"]["conflicts_unresolved"] == 0


def test_b4_no_verify_skips_hierarchy_when_draft_abstained(tmp_path, store):
    abstained = {**BLDS_ANSWER, "abstain": True, "abstain_reason": "thiếu căn cứ"}
    r = FakeRetriever([[], [], [], []])
    a = FrameworkPipeline(_commercial_llm(tmp_path, abstained), r, store, verify=False, name="b4_no_verify").run(make_case())
    assert a.abstained and a.llm_requests == 11 and len(r.searches) == 4 and a.abstain_reason == "thiếu căn cứ"


def test_b4_first_retrieval_does_not_enter_seen_articles(tmp_path, store):
    r = FakeRetriever([[chunk("BLDS2015_Dieu357")], [], [], []])
    a = FrameworkPipeline(_full_llm(tmp_path), r, store, tau=0.5).run(make_case())
    assert a.first_retrieval == ("BLDS2015_Dieu357",) and a.seen_articles == ("BLDS2015_Dieu468",)
