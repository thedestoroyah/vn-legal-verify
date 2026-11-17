import pytest

from legal_verify.analysis.stats import paired_compare, rate_ci, holm


def test_independent_cases_reduce_to_exact_mcnemar():
    a = {f"c{i}": 1.0 for i in range(7)}
    b = {f"c{i}": 0.0 for i in range(7)}
    got = paired_compare(a, b, {k: k for k in a}, n_boot=200)
    assert (got.wins_a, got.wins_b, got.diff) == (7, 0, 1.0) and got.p == pytest.approx(0.015625)
    assert (got.n, got.n_clusters, got.mean_a, got.mean_b) == (7, 7, 1.0, 0.0)


def test_cases_in_one_cluster_count_once():
    a = {"x1": 1.0, "x2": 1.0, "y": 0.0}
    b = {"x1": 0.0, "x2": 0.0, "y": 1.0}
    got = paired_compare(a, b, {"x1": "X", "x2": "X", "y": "y"}, n_boot=200)
    assert (got.n, got.n_clusters, got.wins_a, got.wins_b) == (3, 2, 1, 1) and got.p == 1.0
    assert got.diff == pytest.approx(1 / 3)


def test_none_values_and_missing_ids_are_dropped_on_both_sides():
    got = paired_compare({"a": 1.0, "b": None, "c": 1.0}, {"a": 0.0, "b": 1.0}, {"a": "a", "b": "b", "c": "c"}, n_boot=50)
    assert got.n == 1


def test_no_discordance_and_empty():
    same = {"a": 1.0, "b": 0.0}
    got = paired_compare(same, dict(same), {"a": "a", "b": "b"}, n_boot=50)
    assert got.p == 1.0 and (got.ci_low, got.ci_high) == (0.0, 0.0)
    assert paired_compare({}, {}, {}) is None and rate_ci({}, {}) is None
    assert paired_compare({"a": None}, {"a": 1.0}, {"a": "a"}) is None


def test_bootstrap_is_deterministic_and_brackets_diff():
    a = {f"c{i}": float(i % 2) for i in range(20)}
    b = {f"c{i}": 0.0 for i in range(20)}
    cl = {k: k for k in a}
    one, two = paired_compare(a, b, cl), paired_compare(a, b, cl)
    assert one == two and one.ci_low <= one.diff <= one.ci_high and one.ci_low > 0


def test_rate_ci_brackets_mean():
    mean, low, high = rate_ci({f"c{i}": float(i < 6) for i in range(10)}, {f"c{i}": f"c{i}" for i in range(10)}, n_boot=500)
    assert mean == pytest.approx(0.6) and low <= mean <= high and 0.0 <= low and high <= 1.0


def test_holm():
    assert holm([0.01, 0.04, 0.03, 0.2]) == pytest.approx([0.04, 0.09, 0.09, 0.2])
    assert holm([]) == []
