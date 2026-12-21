from fakes import make_case
from legal_verify.analysis import model2
from legal_verify.analysis.model2 import compare, describe, to_markdown


def _row(correct, abstain_case=False, answered=True):
    return {"requires_abstention": abstain_case, "answered": answered, "reasoning_correct": correct}


def _cases():
    cases = {f"c{i}": make_case(id=f"c{i}") for i in range(10)}  # 10 cụm: p dấu đủ nhỏ để qua Holm ×4
    for i in range(10):
        cases[f"in{i}"] = make_case(id=f"in{i}", group="insufficient", requires_abstention=True)
    return cases


def test_compare_ok_on_answerable_and_m4_answered_on_insufficient():
    cases = _cases()
    ans = [i for i in cases if i.startswith("c")]
    ins = [i for i in cases if i.startswith("in")]
    rows = {"b1": {**{i: _row(False) for i in ans}, **{i: _row(None, True, True) for i in ins}},
            "b1_wide": {**{i: _row(True) for i in ans}, **{i: _row(None, True, True) for i in ins}},
            "b2": {**{i: _row(True) for i in ans}, **{i: _row(None, True, True) for i in ins}},
            "b4": {**{i: _row(True) for i in ans}, **{i: _row(None, True, False) for i in ins}}}
    m1, m2, m3, m4 = compare(rows, cases)
    assert [r[0] for r in (m1, m2, m3, m4)] == ["M1", "M2", "M3", "M4"]
    assert m1[5].n == 10 and m1[5].diff == 1.0
    assert m2[5].diff == 0.0 and m2[6] == 1.0
    assert m4[5].n == 10 and m4[5].diff == -1.0 and m4[5].wins_b == 10
    md = to_markdown([m1, m2, m3, m4], {}, {}, "t", "r")
    assert md.count("| có |") == 3  # M1, M3 cao hơn; M4 thấp hơn mới là đạt


def test_compare_missing_config_gives_none_and_p_one():
    m1, *_ = compare({"b1": {"c0": _row(True)}}, {"c0": make_case(id="c0")})
    assert m1[5] is None and m1[6] == 1.0


def test_describe_ok_rate_overall_and_by_group():
    cases = _cases()
    rows = {"b2": {**{f"c{i}": _row(i < 3) for i in range(6)}, **{f"in{i}": _row(None, True, i < 3) for i in range(6)}}}
    d = describe(rows, cases)
    assert d["b2"]["all"] == 0.5 and d["b2"]["insufficient"] == 0.5 and d["b2"]["single_hop"] == 0.5
    assert "b1" not in d


def test_main_returns_2_when_scores_missing(tmp_path, monkeypatch):
    monkeypatch.setattr(model2.qa_bridge, "ROOT", tmp_path)
    (tmp_path / "results" / "t").mkdir(parents=True)
    assert model2.main(["--split", "locked", "--tag", "t", "--ref-tags", "r"]) == 2
