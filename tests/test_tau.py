import json

import pytest

from legal_verify import tau as tau_mod
from legal_verify.tau import curve_rows, derive
from fakes import make_answer, make_case


def test_derive_changes_only_gate_fields():
    g = {"f_claim": 0.6, "conflicts_unresolved": 0, "missing_facts": [], "model_abstained": False}
    a = make_answer(trace={"gate": g, "calls": []})
    lo, hi = derive([a], 0.5)[0], derive([a], 0.7)[0]
    assert not lo.abstained and hi.abstained and hi.claims == a.claims and hi.trace["calls"] == [] and hi.trace["tau"] == 0.7


def test_curve_rows_sorted_with_overall(tmp_path):
    rows = curve_rows({0.7: {"coverage": 0.5, "selective_accuracy": 1.0, "far": 0.0, "frr": 0.5, "overall": 0.75},
                       0.5: {"coverage": 1.0, "selective_accuracy": 0.5, "far": 1.0, "frr": 0.0, "overall": 0.5}})
    assert [r["tau"] for r in rows] == [0.5, 0.7]
    assert rows[0] == {"tau": 0.5, "coverage": 1.0, "selective_accuracy": 0.5, "far": 1.0, "frr": 0.0, "overall": 0.5}


GATE = {"f_claim": 0.6, "conflicts_unresolved": 0, "missing_facts": [], "model_abstained": False}


@pytest.fixture
def results(tmp_path, monkeypatch):
    monkeypatch.setattr(tau_mod.qa_bridge, "ROOT", tmp_path)
    src = tmp_path / "results" / "dev" / "b4"
    src.mkdir(parents=True)
    answers = [make_answer(case_id=i, config="b4", trace={"gate": GATE, "calls": []}) for i in ("d1", "d2")]
    (src / "answers.jsonl").write_text("".join(json.dumps(a.to_dict()) + "\n" for a in answers), encoding="utf-8")
    return tmp_path / "results" / "dev"


def test_derive_cli_writes_dirs_and_prints_score_command(results, capsys):
    assert tau_mod.main(["derive", "--tag", "dev", "--config", "b4", "--taus", "0.5,0.7"]) == 0
    out = capsys.readouterr().out
    lines = (results / "b4_tau0.70" / "answers.jsonl").read_text().splitlines()
    assert all(json.loads(l)["abstained"] for l in lines) and len(lines) == 2
    assert not json.loads((results / "b4_tau0.50" / "answers.jsonl").read_text().splitlines()[0])["abstained"]
    assert "--split dev --tag dev --configs b4_tau0.50,b4_tau0.70" in out


def test_derive_cli_errors(results, capsys):
    assert tau_mod.main(["derive", "--tag", "dev", "--config", "nope", "--taus", "0.5"]) == 1
    assert "answers.jsonl" in capsys.readouterr().err
    with pytest.raises(SystemExit):
        tau_mod.main(["derive", "--tag", "dev", "--config", "b4", "--taus", "0.5,1.5"])
    with pytest.raises(SystemExit):
        tau_mod.main(["derive", "--tag", "dev", "--config", "b4", "--taus", "abc"])


def test_derive_cli_warns_when_scores_exist(results, capsys):
    d = results / "b4_tau0.50"
    d.mkdir()
    (d / "scores.jsonl").write_text("", encoding="utf-8")
    tau_mod.main(["derive", "--tag", "dev", "--config", "b4", "--taus", "0.5"])
    err = capsys.readouterr().err
    assert "scores.jsonl" in err and "dòng cũ LUÔN được dùng lại, không so nội dung answers" in err
    assert "xoá scores.jsonl hoặc dùng --tag mới nếu muốn chấm lại" in err


def write_scored(d, rows, summary):
    d.mkdir(parents=True)
    (d / "scores.jsonl").write_text("".join(json.dumps(r) + "\n" for r in rows), encoding="utf-8")
    (d / "summary.json").write_text(json.dumps(summary), encoding="utf-8")


def row(cid, must, answered, correct):
    return {"case_id": cid, "requires_abstention": must, "answered": answered, "reasoning_correct": correct}


def test_report_writes_table_and_recommends_best_tau(results, capsys):
    s = {"coverage": 1.0, "selective_accuracy": None, "far": 0.0, "frr": 0.0}
    # tau 0.50: d1 đúng, d2 (phải từ chối) trả lời -> 0.5; dòng cũ của d2 bị dòng mới đè
    write_scored(results / "b4_tau0.50", [row("d2", True, False, None), row("d1", False, True, True), row("d2", True, True, None)], s)
    write_scored(results / "b4_tau0.70", [row("d1", False, True, True), row("d2", True, False, None)], s)
    write_scored(results / "b4_tau0.60", [row("d1", False, True, True), row("d2", True, False, None)], s)
    (results / "b4_tau0.90").mkdir()  # thiếu file: cảnh báo, bỏ qua
    assert tau_mod.main(["report", "--tag", "dev", "--config", "b4"]) == 0
    cap = capsys.readouterr()
    table = (results / "b4_tau_curve.md").read_text(encoding="utf-8").splitlines()
    assert table[0] == "| tau | coverage | selective_accuracy | far | frr | overall |"
    assert [l.split("|")[1].strip() for l in table[2:]] == ["0.5", "0.6", "0.7"]
    assert "—" in table[2] and "0.500" in table[2] and "1.000" in table[3]
    assert "0.6" in cap.out and "b4_tau0.90" in cap.err


def test_report_without_directories_exits_1(results, capsys):
    assert tau_mod.main(["report", "--tag", "dev", "--config", "zzz"]) == 1
    assert capsys.readouterr().err
