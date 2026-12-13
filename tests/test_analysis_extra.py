from fakes import make_case
from legal_verify.analysis.extra import compare, to_markdown


def _row(correct, abstain_case=False, answered=True):
    return {"requires_abstention": abstain_case, "answered": answered, "reasoning_correct": correct}


def test_compare_x1_clear_win_x2_tie_and_ignores_abstention_cases():
    cases = {f"c{i}": make_case(id=f"c{i}") for i in range(8)}
    cases["ins"] = make_case(id="ins", group="insufficient", requires_abstention=True, parent_id="c0")
    rows = {"b2": {i: _row(True) for i in cases if i != "ins"},
            "b1_wide": {i: _row(False) for i in cases if i != "ins"},
            "b1": {i: _row(False) for i in cases if i != "ins"}}
    rows["b2"]["ins"] = rows["b1_wide"]["ins"] = rows["b1"]["ins"] = _row(None, abstain_case=True, answered=False)
    (x1, x2) = compare(rows, cases)
    assert x1[:3] == ("X1", "b2", "b1_wide") and x1[3].n == 8 and x1[3].diff == 1.0 and x1[3].wins_a == 8
    assert x1[4] < 0.05 and x2[3].diff == 0.0 and x2[3].p == 1.0 and x2[4] == 1.0
    md = to_markdown([x1, x2], "main", "extra")
    assert "| X1 | b2 vs b1_wide | 8 |" in md and md.count("| có |") == 1


def test_compare_missing_config_gives_none_and_p_one():
    cases = {"c0": make_case(id="c0")}
    (x1, x2) = compare({"b1": {"c0": _row(True)}}, cases)
    assert x1[3] is None and x1[4] == 1.0 and "thiếu dữ liệu" in to_markdown([x1, x2], "m", "e")
