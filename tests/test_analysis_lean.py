from fakes import make_case
from legal_verify.analysis import lean
from legal_verify.analysis.lean import compare, to_markdown


def _row(correct, abstain_case=False, answered=True):
    return {"requires_abstention": abstain_case, "answered": answered, "reasoning_correct": correct}


def _cases(n=40):
    cases = {f"c{i}": make_case(id=f"c{i}") for i in range(n)}
    cases["in0"] = make_case(id="in0", group="insufficient", requires_abstention=True)
    return cases


def _rows(cases, right, refuse_insufficient=True):
    return {i: _row(None, True, not refuse_insufficient) if c.requires_abstention else _row(right(i)) for i, c in cases.items()}


def test_equal_configs_are_not_worse_within_margin():
    cases = _cases()
    rows = {"b4": _rows(cases, lambda i: True), "b4_v2": _rows(cases, lambda i: True)}
    [(label, cmp, p, verdict)] = compare({"M": rows}, cases)
    assert label == "M" and cmp.diff == 0 and p == 1.0 and verdict == "không kém quá biên"


def test_large_loss_is_reported_as_worse_and_never_as_within_margin():
    cases = _cases()
    rows = {"b4": _rows(cases, lambda i: True), "b4_v2": _rows(cases, lambda i: int(i[1:]) % 2 == 0)}
    [(_, cmp, p, verdict)] = compare({"M": rows}, cases)
    assert cmp.diff < -0.10 and p < 0.05 and verdict == "v2 kém hơn"


def test_wide_interval_is_inconclusive():
    cases = _cases(12)
    rows = {"b4": _rows(cases, lambda i: i not in {"c0", "c1"}), "b4_v2": _rows(cases, lambda i: i not in {"c2", "c3"})}
    [(_, cmp, _, verdict)] = compare({"M": rows}, cases)
    assert cmp.diff == 0 and cmp.ci_low < -0.10 and verdict == "chưa đủ để kết luận"


def test_holm_runs_over_all_models_and_markdown_counts_refusals():
    cases = _cases()
    good = {"b4": _rows(cases, lambda i: False), "b4_v2": _rows(cases, lambda i: True)}
    same = {"b4": _rows(cases, lambda i: True), "b4_v2": _rows(cases, lambda i: True, refuse_insufficient=False)}
    results = compare({"A": good, "B": same}, cases)
    assert results[0][3] == "v2 hơn" and results[0][2] >= results[0][1].p
    md = to_markdown(results, {"A": good, "B": same}, cases)
    assert "| B | b4_v2 | 40/41 | 0/1 | 0/40 |" in md and "| B | b4 | 41/41 | 1/1 | 0/40 |" in md


def test_main_returns_2_when_scores_missing(tmp_path, monkeypatch):
    monkeypatch.setattr(lean.qa_bridge, "ROOT", tmp_path)
    (tmp_path / "results" / "t").mkdir(parents=True)
    assert lean.main(["--split", "locked", "--runs", "M=t", "--out", "t"]) == 2
