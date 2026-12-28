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


def test_main_rejects_critic_file_that_does_not_cover_all_cases(tmp_path, monkeypatch):
    monkeypatch.setattr(votes.qa_bridge, "ROOT", tmp_path)
    monkeypatch.setattr(votes, "load_cases", lambda p: [make_case(id="a", split="locked")])
    monkeypatch.setattr(votes, "load_rows", lambda d, configs, by_id: {"b1_wide": {"a": ROWS["a"]}})
    folder = tmp_path / "results" / "t" / "b4_v2"
    folder.mkdir(parents=True)
    (folder / "answers.jsonl").write_text("", encoding="utf-8")
    assert votes.main(["--split", "locked", "--wide", "t", "--critics", "t:b4_v2", "--out", "t"]) == 2
