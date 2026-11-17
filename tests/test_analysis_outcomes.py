import json

from fakes import make_case, score_row
from legal_verify.analysis.outcomes import (METRICS, REFERRAL_PAIRS, REVIEW_CASES, case_ok, claim_problem,
                                            cluster_of, load_rows, pair_of)
from legal_verify.cases import fingerprint


def test_case_ok_covers_abstain_answer_and_judge_failure():
    assert case_ok(score_row(requires_abstention=True, answered=False)) == 1.0
    assert case_ok(score_row(requires_abstention=True, answered=True)) == 0.0
    assert case_ok(score_row(answered=False)) == 0.0
    assert case_ok(score_row(reasoning_correct=False)) == 0.0
    assert case_ok(score_row(reasoning_correct=True)) == 1.0
    assert case_ok(score_row(reasoning_correct=None)) is None


def test_claim_problem_only_on_answered_answerable():
    assert claim_problem(score_row(f_claim=1.0)) == 0.0
    assert claim_problem(score_row(f_claim=0.5)) == 1.0
    assert claim_problem(score_row(f_claim=None, error_type="E1")) == 1.0
    assert claim_problem(score_row(f_claim=1.0, error_type="E2")) == 1.0
    assert claim_problem(score_row(f_claim=None)) is None
    assert claim_problem(score_row(answered=False)) is None
    assert claim_problem(score_row(requires_abstention=True)) is None


def test_metrics_registry_and_constants():
    assert set(METRICS) == {"ok", "answered", "claim_problem", "cit_precision"}
    assert METRICS["answered"](score_row(answered=False)) == 0.0
    assert METRICS["cit_precision"](score_row(citation={"precision": 0.5, "recall": 1.0})) == 0.5
    assert METRICS["cit_precision"](score_row(answered=False)) is None
    assert REFERRAL_PAIRS == {"T6", "T7", "T8", "L8", "D4", "D5", "D6"} and len(REVIEW_CASES) == 9


def test_cluster_groups_conflict_pairs_and_parent_child():
    parent = make_case(id="ld_mh_01")
    child = make_case(id="ld_in_01", parent_id="ld_mh_01", group="insufficient")
    a, b = make_case(id="cf_T2_1", group="conflict"), make_case(id="cf_T2_3", group="conflict")
    assert cluster_of(child) == cluster_of(parent) == "ld_mh_01"
    assert cluster_of(a) == cluster_of(b) == "pair:T2" and pair_of(a) == "T2" and pair_of(parent) is None


def test_load_rows_drops_stale_fingerprint_and_out_of_split(tmp_path, capsys):
    case = make_case(id="c1")
    labels = fingerprint(case)["labels"]
    d = tmp_path / "b1"
    d.mkdir()
    rows = [score_row(case_id="c1", labels_fingerprint="cũ", reasoning_correct=True),
            score_row(case_id="c1", labels_fingerprint=labels, reasoning_correct=False),
            score_row(case_id="c9", labels_fingerprint="x")]
    (d / "scores.jsonl").write_text("".join(json.dumps(r) + "\n" for r in rows), encoding="utf-8")
    got = load_rows(tmp_path, ["b1", "b2"], {"c1": case})
    assert set(got) == {"b1"} and set(got["b1"]) == {"c1"} and got["b1"]["c1"]["reasoning_correct"] is False
    assert "b2" in capsys.readouterr().err
