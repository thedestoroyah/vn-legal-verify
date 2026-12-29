"""Phân tích N1–N3 của Kế hoạch 8: kho có nghị định, thông tư so với kho chỉ có luật."""
import json

import pytest
from fakes import make_case, score_row

from legal_verify.analysis import sub_law
from legal_verify.analysis.sub_law import compare, wrong_answer
from legal_verify.cases import fingerprint, save_cases

DECREE = "NDKM2018_Dieu7"
CASES = {f"c{i}": make_case(id=f"c{i}", split="locked", gold_citations=("LTM2005_Dieu94", DECREE)) for i in range(12)}
CASES["in0"] = make_case(id="in0", split="locked", group="insufficient", requires_abstention=True, gold_citations=(), parent_id="c0", source="fact_removal")


def _rows(outcome):
    """Dòng chấm của mọi case; outcome là "đúng", "sai" hoặc "từ chối" cho ca trả lời được, ca thiếu dữ kiện luôn được từ chối."""
    return {i: score_row(case_id=i, requires_abstention=c.requires_abstention, answered=outcome != "từ chối" and not c.requires_abstention,
                         reasoning_correct=None if outcome == "từ chối" or c.requires_abstention else outcome == "đúng",
                         labels_fingerprint=fingerprint(c)["labels"], judge_model="giám khảo v1") for i, c in CASES.items()}


def test_wrong_answer_counts_refusal_as_not_wrong():
    assert wrong_answer(score_row(answered=False, reasoning_correct=None)) == 0.0
    assert wrong_answer(score_row(reasoning_correct=False)) == 1.0 and wrong_answer(score_row(reasoning_correct=True)) == 0.0
    assert wrong_answer(score_row(reasoning_correct=None)) is None


def test_compare_reads_each_test_in_its_own_direction():
    old = {"b1": _rows("sai"), "b1_wide": _rows("sai"), "b4": _rows("từ chối")}
    new = {c: _rows("đúng") for c in ("b1", "b1_wide", "b4")}
    got = {code: (reading, cmp.n) for code, cmp, _, reading in compare(old, new, CASES)}
    assert got == {"N1": ("đạt", 12), "N2": ("đạt", 12), "N3": ("chưa đủ bằng chứng", 13)}


def test_compare_calls_a_significant_difference_the_wrong_way_opposite():
    old = {"b1": _rows("từ chối"), "b1_wide": _rows("sai"), "b4": _rows("sai")}
    got = {code: reading for code, _, _, reading in compare(old, {c: _rows("sai") for c in old}, CASES)}
    assert got["N2"] == "trái chiều" and got["N1"] == "chưa đủ bằng chứng"


@pytest.fixture
def runs(tmp_path, monkeypatch):
    """Hàm ghi một cấu hình của một tag: answers.jsonl (mã kho, Điều đã đọc) và scores.jsonl; cases.jsonl có sẵn."""
    monkeypatch.setattr(sub_law.qa_bridge, "ROOT", tmp_path)
    save_cases(CASES.values(), tmp_path / "cases.jsonl")

    def write(tag, corpus, outcome, configs=("b1", "b1_wide", "b4", "b4_xn"), rounds=(), seen=(), **row):
        for config in configs:
            folder = tmp_path / "results" / tag / config
            folder.mkdir(parents=True, exist_ok=True)
            answers = [{"case_id": i, "seen_articles": list(seen), "trace": {"corpus": corpus if i != "c3" else row.get("corpus_c3", corpus),
                                                                              "rounds": list(rounds) if i == "c1" else []}} for i in CASES]
            scores = [{**r, **{k: v for k, v in row.items() if k in r}} for r in _rows(outcome).values()]
            for name, rows in (("answers", answers), ("scores", scores)):
                (folder / f"{name}.jsonl").write_text("".join(json.dumps(r, ensure_ascii=False) + "\n" for r in rows), encoding="utf-8")
    return write


def _main(tmp_path):
    return sub_law.main(["--cases", str(tmp_path / "cases.jsonl"), "--old", "cu", "--new", "moi"])


def test_main_writes_tests_counts_and_conflicts(runs, tmp_path):
    runs("cu", "khoA", "sai", seen=["LTM2005_Dieu94"])
    runs("moi", "khoB", "đúng", seen=["LTM2005_Dieu94", DECREE],
         rounds=[{"conflicts": [{"claim_index": 0, "special_citation": DECREE, "reason": "nghị định giới hạn 50%"}]}])
    assert _main(tmp_path) == 0
    md = (tmp_path / "results" / "moi" / "sub_law.md").read_text(encoding="utf-8")
    assert "| N1 | B4: kho mở rộng với kho cũ | 12 |" in md and "| đạt |" in md
    assert "| kho cũ | b4 | 0 | 12 | 0 | 1/1 | 0/12 |" in md and "| kho mở rộng | b4 | 12 | 0 | 0 | 1/1 | 12/12 |" in md
    assert f"- c1: {DECREE}, nghị định giới hạn 50%" in md
    assert "Cổng xác nhận mở lại câu B4 từ chối: không có" in md


def test_main_lists_answers_reopened_by_the_confirming_gate(runs, tmp_path):
    runs("cu", "khoA", "từ chối")
    runs("cu", "khoA", "sai", configs=("b4_xn",))
    runs("moi", "khoB", "từ chối")
    runs("moi", "khoB", "đúng", configs=("b4_xn",))
    assert _main(tmp_path) == 0
    md = (tmp_path / "results" / "moi" / "sub_law.md").read_text(encoding="utf-8")
    assert "- kho cũ, c0: sai" in md and "- kho mở rộng, c0: đúng" in md and "in0:" not in md
    assert "| kho mở rộng | b4_xn | 12 | 0 | 0 | 1/1 |" in md


@pytest.mark.parametrize("old, new, message", [
    ({"corpus": "khoA"}, {"corpus": "khoA"}, "cùng một kho"),
    ({"corpus": "khoA"}, {"corpus": "khoB", "corpus_c3": "khoA"}, "lẫn"),
    ({"corpus": "khoA"}, {"corpus": "khoB", "configs": ("b1", "b1_wide")}, "thiếu"),
    ({"corpus": "khoA"}, {"corpus": "khoB", "judge_model": "giám khảo v2"}, "giám khảo")])
def test_main_refuses_runs_that_cannot_be_compared(runs, tmp_path, capsys, old, new, message):
    runs("cu", outcome="sai", **old)
    runs("moi", outcome="đúng", **new)
    assert _main(tmp_path) == 2 and message in capsys.readouterr().err
    assert not (tmp_path / "results" / "moi" / "sub_law.md").exists()
