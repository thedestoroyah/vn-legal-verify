import pytest

from fakes import make_case
from legal_verify.analysis import k11
from legal_verify.analysis.k11 import check_rows, compare_j, compare_k, coverage, judge_flips, to_markdown

CASES = {f"c{i}": make_case(id=f"c{i}") for i in range(8)}


def _rows(correct, judge="j@new", error=None):
    return {i: {"case_id": i, "requires_abstention": False, "answered": True, "reasoning_correct": correct,
                "judge_model": judge, "judge_error": error} for i in CASES}


def test_compare_k_directions_and_holm_over_two_tests():
    k1, k2 = compare_k({"b1": _rows(False), "b1_k11": _rows(False), "b1_wide": _rows(True)}, CASES)
    assert k1[:3] == ("K1", "b1_k11", "b1") and k1[3].diff == 0.0 and k1[4] == 1.0
    assert k2[:3] == ("K2", "b1_wide", "b1_k11") and k2[3].diff == 1.0 and k2[4] == pytest.approx(2 * 2 / 2**8)


def test_compare_j_pairs_new_with_old_and_allows_missing_b2_b4():
    new = {"b1": _rows(False), "b1_wide": _rows(True)}
    old = {"b1": _rows(True), "b1_wide": _rows(True), "b2": _rows(True), "b4": _rows(True)}
    j = {r[0]: r for r in compare_j(new, old, CASES)}
    assert list(j) == ["J1", "J2", "J3", "J4", "J5"]
    assert j["J3"][3].diff == 1.0 and j["J3"][4].diff == 0.0
    assert j["J1"][3] is None and j["J1"][4].diff == 0.0


def test_check_rows_rejects_mixed_judges_partial_scores_and_judge_errors():
    assert check_rows({"b1": _rows(True)}, 8) == "j@new"
    for bad in ({"b1": _rows(True), "b1_k11": _rows(True, judge="j@other")},
                {"b1": dict(list(_rows(True).items())[:7])}, {"b1": _rows(True, error="invalid_json")}):
        with pytest.raises(ValueError):
            check_rows(bad, 8)


def test_judge_flips_counts_only_cases_scored_by_both():
    old = _rows(True)
    old["c0"] = {**old["c0"], "reasoning_correct": None}
    assert judge_flips({"b1": _rows(False)}, {"b1": old, "b2": _rows(True)}) == {"b1": (7, 7)}


def test_coverage_counts_articles_not_clauses():
    seen = {i: ["BLDS2015_Dieu468_Khoan1", "BLDS2015_Dieu468_Khoan2", "BLDS2015_Dieu470"] for i in CASES}
    assert coverage(seen, CASES) == (2.0, 1.0)


def test_to_markdown_marks_pass_and_missing():
    new = {"b1": _rows(False), "b1_k11": _rows(False), "b1_wide": _rows(True)}
    md = to_markdown("j@new", compare_k(new, CASES), compare_j(new, new, CASES), {"b1": (0, 8)}, {"b1": (2.0, 1.0)}, {})
    assert "j@new" in md and md.count("| có |") == 1 and "không chạy" in md


def test_main_returns_2_when_scores_missing(tmp_path, monkeypatch):
    monkeypatch.setattr(k11.qa_bridge, "ROOT", tmp_path)
    (tmp_path / "results" / "t").mkdir(parents=True)
    assert k11.main(["--split", "locked", "--k11-tag", "t", "--rejudge-tags", "t", "--ref-tags", "t"]) == 2


@pytest.mark.parametrize("old", [
    {"b1": dict(list(_rows(True).items())[:7]), "b1_wide": _rows(True)},  # bản gốc thiếu case
    {"b1": _rows(True, judge="j@a"), "b1_wide": _rows(True, judge="j@b")},  # bản gốc lẫn giám khảo
    {"b1": _rows(True)},  # gõ sai tag gốc nên thiếu b1_wide
])
def test_main_rejects_incomplete_reference_scores(monkeypatch, capsys, old):
    cases = [make_case(id=i, split="locked") for i in CASES]
    monkeypatch.setattr(k11, "load_cases", lambda _: cases)
    monkeypatch.setattr(k11, "load_rows", lambda *_: {"b1": _rows(True)})
    monkeypatch.setattr(k11, "_seen", lambda *_: {i: ["BLDS2015_Dieu468"] for i in CASES})
    new = {"b1": _rows(True), "b1_wide": _rows(True)}
    monkeypatch.setattr(k11, "_load_tags", lambda tags, _: (new if tags == "n" else old, dict.fromkeys(new, "n")))
    assert k11.main(["--split", "locked", "--k11-tag", "t", "--rejudge-tags", "n", "--ref-tags", "o"]) == 2
    assert "bản gốc" in capsys.readouterr().err
