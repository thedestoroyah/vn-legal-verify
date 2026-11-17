import pytest

from fakes import make_case, score_row
from legal_verify.analysis.hypotheses import PLANNED, SUBSETS, run_tests


def answerable(n, start=0):
    return {f"a{i}": make_case(id=f"a{i}") for i in range(start, start + n)}


def insufficient(n):
    return {f"i{i}": make_case(id=f"i{i}", group="insufficient", requires_abstention=True) for i in range(n)}


def rows_for(cases, spec):
    """spec: {config: hàm(case) -> dict ghi đè cho score_row}."""
    return {cfg: {cid: score_row(case_id=cid, config=cfg, requires_abstention=c.requires_abstention, group=c.group, **f(c))
                  for cid, c in cases.items()} for cfg, f in spec.items()}


def by_id(results):
    return {r["test"].id: r for r in results}


RIGHT = lambda c: {"answered": True, "reasoning_correct": True}  # noqa: E731
WRONG = lambda c: {"answered": True, "reasoning_correct": False}  # noqa: E731


def test_planned_registry_matches_preregistration():
    primary = {t.id: (t.a, t.b, t.metric, t.subset, t.direction) for t in PLANNED if t.primary}
    assert primary == {"H1": ("b2", "b1", "ok", "answerable", 1), "H2": ("b3", "b1plus", "claim_problem", "answerable", -1),
                       "H3": ("b4", "b4_no_hierarchy", "ok", "conflict", 1),
                       "H4": ("b4", "b4_no_gate", "answered", "insufficient", -1)}
    cov = next(t for t in PLANNED if t.id == "H4.cov")
    assert (cov.a, cov.b, cov.metric, cov.subset, cov.primary) == ("b4_no_gate", "b4", "answered", "answerable", False)
    assert all(t.subset in SUBSETS for t in PLANNED) and len({t.id for t in PLANNED}) == len(PLANNED)


def test_subsets_split_conflict_by_pair_kind():
    direct, referral = make_case(id="cf_T2_1", group="conflict"), make_case(id="cf_T6_1", group="conflict")
    assert SUBSETS["conflict_direct"](direct) and not SUBSETS["conflict_direct"](referral)
    assert SUBSETS["conflict_referral"](referral) and not SUBSETS["answerable"](make_case(requires_abstention=True))


def test_supported_when_significant_in_expected_direction():
    cases = answerable(8)
    res = by_id(run_tests(rows_for(cases, {"b2": RIGHT, "b1": WRONG}), cases))
    assert res["H1"]["cmp"].p == pytest.approx(0.0078125) and res["H1"]["p_holm"] == pytest.approx(0.03125)
    assert res["H1"]["verdict"] == "ủng hộ" and res["H2"]["verdict"] == "thiếu dữ liệu" and res["H2"]["p_holm"] is None
    assert res["H1.a"]["verdict"] == "thiếu dữ liệu" and res["H1.b"]["verdict"] == "thiếu dữ liệu"


def test_opposite_direction_and_inconclusive():
    cases = answerable(8)
    res = by_id(run_tests(rows_for(cases, {"b2": WRONG, "b1": RIGHT}), cases))
    assert res["H1"]["verdict"] == "ngược giả thuyết"
    two_wrong = lambda c: {"answered": True, "reasoning_correct": c.id not in {"a0", "a1"}}  # noqa: E731
    res = by_id(run_tests(rows_for(cases, {"b2": RIGHT, "b1": two_wrong}), cases))
    assert res["H1"]["cmp"].p == pytest.approx(0.5) and res["H1"]["verdict"] == "chưa đủ bằng chứng"


def test_h4_needs_coverage_margin():
    cases = {**answerable(10), **insufficient(8)}
    b4 = lambda c: {"answered": not c.requires_abstention and c.id >= "a5", "reasoning_correct": True}  # noqa: E731
    res = by_id(run_tests(rows_for(cases, {"b4": b4, "b4_no_gate": RIGHT}), cases))
    assert res["H4"]["cmp"].wins_b == 8 and res["H4.cov"]["verdict"] == "không đạt"
    assert res["H4"]["verdict"] == "ủng hộ một phần"
    keep = lambda c: {"answered": not c.requires_abstention, "reasoning_correct": True}  # noqa: E731
    res = by_id(run_tests(rows_for(cases, {"b4": keep, "b4_no_gate": RIGHT}), cases))
    assert res["H4.cov"]["verdict"] == "đạt" and res["H4"]["verdict"] == "ủng hộ"


def test_secondary_tests_are_exploratory():
    cases = answerable(8)
    res = by_id(run_tests(rows_for(cases, {"b2": RIGHT, "b1": WRONG, "b4": RIGHT}), cases))
    assert res["H1.c"]["verdict"] == "thăm dò" and res["H1.c"]["p_holm"] is None


def test_exclude_drops_cases():
    cases = answerable(8)
    rows = rows_for(cases, {"b2": RIGHT, "b1": WRONG})
    assert by_id(run_tests(rows, cases, exclude=frozenset({"a0"})))["H1"]["cmp"].n == 7
