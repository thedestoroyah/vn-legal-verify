import json

from fakes import make_case
from legal_verify.analysis import votes
from legal_verify.analysis.votes import curve


def _row(correct, abstain_case=False, answered=True):
    return {"requires_abstention": abstain_case, "answered": answered, "reasoning_correct": correct}


ROWS = {"a": _row(True), "b": _row(False), "c": _row(None, answered=False), "in1": _row(None, True), "in2": _row(None, True)}


def test_curve_goes_from_strictest_vote_to_any_vote():
    critics = [{"in1", "a"}, {"in1"}, {"in1", "in2"}]
    assert curve(ROWS, critics) == [
        # (số phiếu cần, từ chối đúng, từ chối nhầm, xử lý đúng); None: chỉ bản trả lời tự từ chối
        (None, 0, 1, 1), (3, 1, 1, 2), (2, 1, 1, 2), (1, 2, 2, 2)]


def test_main_reads_missing_facts_from_stored_answers(tmp_path, monkeypatch):
    monkeypatch.setattr(votes.qa_bridge, "ROOT", tmp_path)
    cases = [make_case(id="a", split="locked"), make_case(id="in1", split="locked", group="insufficient", requires_abstention=True)]
    monkeypatch.setattr(votes, "load_cases", lambda p: cases)
    monkeypatch.setattr(votes, "load_rows", lambda d, configs, by_id: {"b1_wide": {i: ROWS[i] for i in ("a", "in1")}})
    folder = tmp_path / "results" / "t" / "b4_v2"
    folder.mkdir(parents=True)
    (folder / "answers.jsonl").write_text("".join(json.dumps({"case_id": i, "trace": {"gate": {"missing_facts": m}}}) + "\n"
                                                  for i, m in (("a", []), ("in1", ["ngày"]))), encoding="utf-8")
    assert votes.main(["--split", "locked", "--wide", "t", "--critics", "t:b4_v2", "--out", "t"]) == 0
    assert "| 1 trong 1 | 1/1 | 0/1 | 2/2 |" in (tmp_path / "results" / "t" / "votes.md").read_text(encoding="utf-8")


def test_main_can_put_a_critic_on_answers_of_another_config(tmp_path, monkeypatch):
    monkeypatch.setattr(votes.qa_bridge, "ROOT", tmp_path)
    monkeypatch.setattr(votes, "load_cases", lambda p: [make_case(id="in1", split="locked", group="insufficient", requires_abstention=True)])
    monkeypatch.setattr(votes, "load_rows", lambda d, configs, by_id: {c: {"in1": ROWS["in1"]} for c in configs if c == "b4_no_gate"})
    folder = tmp_path / "results" / "t" / "b4_v2x"
    folder.mkdir(parents=True)
    (folder / "answers.jsonl").write_text(json.dumps({"case_id": "in1", "trace": {"gate": {"missing_facts": ["ngày"]}}}) + "\n", encoding="utf-8")
    args = ["--split", "locked", "--wide", "t", "--critics", "t:b4_v2x", "--out", "t"]
    assert votes.main(args) == 2  # không có b1_wide
    assert votes.main([*args, "--answers", "b4_no_gate"]) == 0


def test_main_rejects_critic_file_that_does_not_cover_all_cases(tmp_path, monkeypatch):
    monkeypatch.setattr(votes.qa_bridge, "ROOT", tmp_path)
    monkeypatch.setattr(votes, "load_cases", lambda p: [make_case(id="a", split="locked")])
    monkeypatch.setattr(votes, "load_rows", lambda d, configs, by_id: {"b1_wide": {"a": ROWS["a"]}})
    folder = tmp_path / "results" / "t" / "b4_v2"
    folder.mkdir(parents=True)
    (folder / "answers.jsonl").write_text("", encoding="utf-8")
    assert votes.main(["--split", "locked", "--wide", "t", "--critics", "t:b4_v2", "--out", "t"]) == 2


def test_panel_rows_refuse_at_threshold_and_keep_other_answers():
    from legal_verify.analysis.outcomes import case_ok
    rows = votes.panel_rows(ROWS, [{"in1", "a"}, {"in1"}, {"in1", "in2"}], need=2)
    assert {i: r["answered"] for i, r in rows.items()} == {"a": True, "b": True, "c": False, "in1": False, "in2": True}
    assert {i: case_ok(r) for i, r in rows.items()} == {"a": 1.0, "b": 0.0, "c": 0.0, "in1": 1.0, "in2": 0.0}
    assert {r["config"] for r in rows.values()} == {votes.PANEL} and ROWS["in1"]["answered"]  # không sửa dòng gốc


def test_main_writes_panel_scores_next_to_the_wide_config(tmp_path, monkeypatch):
    monkeypatch.setattr(votes.qa_bridge, "ROOT", tmp_path)
    monkeypatch.setattr(votes, "load_cases", lambda p: [make_case(id="in1", split="locked", group="insufficient", requires_abstention=True)])
    monkeypatch.setattr(votes, "load_rows", lambda d, configs, by_id: {"b1_wide": {"in1": {**ROWS["in1"], "case_id": "in1"}}})
    for name in ("b4_v2", "b4_v2x"):
        folder = tmp_path / "results" / "t" / name
        folder.mkdir(parents=True)
        (folder / "answers.jsonl").write_text(json.dumps({"case_id": "in1", "trace": {"gate": {"missing_facts": ["ngày"]}}}) + "\n", encoding="utf-8")
    assert votes.main(["--split", "locked", "--wide", "t", "--critics", "t:b4_v2,t:b4_v2x", "--out", "t", "--panel", "2"]) == 0
    row = json.loads((tmp_path / "results" / "t" / votes.PANEL / "scores.jsonl").read_text(encoding="utf-8"))
    assert row["case_id"] == "in1" and row["answered"] is False
