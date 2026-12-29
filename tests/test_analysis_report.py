import json

import pytest

from fakes import make_case, score_row
from legal_verify.analysis.report import build_report

SECTIONS = ("## Bảng chính", "## Theo nhóm", "## Theo luật", "## Kiểm định giả thuyết", "## Ablation",
            "## Xung đột theo cặp", "## Đọc tay", "## Độ nhạy")


@pytest.fixture
def tiny():
    cases = {c.id: c for c in [
        make_case(id="a1"), make_case(id="a2", domain="lao_dong"),
        make_case(id="i1", group="insufficient", requires_abstention=True, parent_id="a1"),
        make_case(id="cf_T6_1", group="conflict", domain="thuong_mai"),
        make_case(id="cf_T6_2", group="conflict", domain="thuong_mai"),
        make_case(id="cf_L1_2", group="conflict", domain="lao_dong")]}

    def rows(cfg, wrong=()):
        return {cid: score_row(case_id=cid, config=cfg, group=c.group, domain=c.domain,
                               requires_abstention=c.requires_abstention, answered=not c.requires_abstention,
                               reasoning_correct=cid not in wrong, judge_model="judge@x")
                for cid, c in cases.items()}

    return {"b1": rows("b1", wrong={"a2", "cf_T6_1"}), "b2": rows("b2"), "b4": rows("b4", wrong={"cf_L1_2"})}, cases


def test_report_sections_and_no_nan(tiny):
    rows, cases = tiny
    md, data = build_report(rows, cases, "t")
    for head in SECTIONS:
        assert head in md
    assert "nan" not in md.lower() and json.loads(json.dumps(data)) == data
    assert data["configs"] == ["b1", "b2", "b4"] and "judge@x" in md
    assert data["overall"]["b2"]["ok"][0] == pytest.approx(1.0) and data["overall"]["b2"]["coverage"] == pytest.approx(5 / 6)
    assert data["groups"]["b1"]["conflict"] == pytest.approx(2 / 3) and data["groups"]["b1"]["multi_hop"] is None


def test_pair_table_groups_cases_of_one_pair(tiny):
    rows, cases = tiny
    _, data = build_report(rows, cases, "t")
    assert data["pairs"]["T6"]["kind"] == "dẫn chiếu" and data["pairs"]["T6"]["n"] == 2
    assert data["pairs"]["T6"]["ok"]["b1"] == pytest.approx(0.5) and data["pairs"]["L1"]["kind"] == "đối đầu"
    assert data["pair_kinds"]["dẫn chiếu"]["b1"] == pytest.approx(0.5)


def test_review_list_marks_outcomes(tiny):
    rows, cases = tiny
    md, data = build_report(rows, cases, "t")
    assert data["review"] == {"cf_L1_2": {"b1": "✓", "b2": "✓", "b4": "✗"}}


def test_missing_config_shows_dash(tiny):
    rows, cases = tiny
    md, data = build_report(rows, cases, "t")
    assert data["overall"]["b4_no_gate"] is None and data["ablation"]["b4_no_gate"] is None
    tests = {t["id"]: t for t in data["tests"]}
    assert tests["H4"]["verdict"] == "thiếu dữ liệu" and tests["H4"]["cmp"] is None
    assert "| b4_no_gate | — |" in md
    assert set(data["ablation"]) == {"b4_no_debate", "b4_no_verify", "b4_no_hierarchy", "b4_no_gate"}  # biến thể thêm sau không vào bảng đăng ký trước
    assert {t["id"] for t in data["sensitivity"]} == {"H1", "H2", "H3", "H4"}


def test_main_table_shows_n_and_judge_failures(tiny):
    rows, cases = tiny
    rows["b2"] = {k: v for k, v in rows["b2"].items() if k != "a1"}
    rows["b4"]["a2"] = {**rows["b4"]["a2"], "reasoning_correct": None, "judge_error": "boom"}
    md, _ = build_report(rows, cases, "t")
    head = next(line for line in md.splitlines() if line.startswith("| Config | n |"))
    assert "Giám khảo hỏng" in head
    assert any(line.startswith("| b2 | 5 |") for line in md.splitlines())
    assert any(line.startswith("| b4 | 6 |") and line.rstrip().endswith("| 1 |") for line in md.splitlines())
