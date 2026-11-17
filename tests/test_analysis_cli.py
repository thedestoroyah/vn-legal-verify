import json

from fakes import make_case, score_row
from legal_verify import qa_bridge
from legal_verify.analysis import __main__ as cli
from legal_verify.cases import fingerprint, save_cases


def setup(tmp_path, monkeypatch, configs):
    cases = [make_case(id="a1", split="dev"), make_case(id="a2", split="dev"), make_case(id="l1", split="locked")]
    cases_file = tmp_path / "cases.jsonl"
    save_cases(cases, cases_file)
    monkeypatch.setattr(qa_bridge, "ROOT", tmp_path)
    for cfg in configs:
        d = tmp_path / "results" / "t" / cfg
        d.mkdir(parents=True)
        rows = [score_row(case_id=c.id, config=cfg, labels_fingerprint=fingerprint(c)["labels"]) for c in cases[:2]]
        (d / "scores.jsonl").write_text("".join(json.dumps(r) + "\n" for r in rows), encoding="utf-8")
    return cases_file


def test_cli_writes_outputs(tmp_path, monkeypatch, capsys):
    cases_file = setup(tmp_path, monkeypatch, ["b1", "b2"])
    assert cli.main(["--split", "dev", "--tag", "t", "--cases", str(cases_file)]) == 0
    out = tmp_path / "results" / "t" / "analysis"
    assert {p.name for p in out.iterdir()} == {"analysis.md", "analysis.json", "fig_overall.png", "fig_groups.png",
                                               "fig_coverage.png", "fig_ablation.png"}
    data = json.loads((out / "analysis.json").read_text(encoding="utf-8"))
    assert data["n"] == 2 and data["configs"] == ["b1", "b2"]
    assert str(out / "analysis.md") in capsys.readouterr().out


def test_cli_no_scores_exits_2(tmp_path, monkeypatch, capsys):
    cases_file = setup(tmp_path, monkeypatch, [])
    assert cli.main(["--split", "dev", "--tag", "t", "--cases", str(cases_file)]) == 2
    assert "scores.jsonl" in capsys.readouterr().err


def test_cli_warns_on_partially_scored_config(tmp_path, monkeypatch, capsys):
    cases_file = setup(tmp_path, monkeypatch, ["b1"])
    path = tmp_path / "results" / "t" / "b1" / "scores.jsonl"
    path.write_text(path.read_text(encoding="utf-8").splitlines()[0] + "\n", encoding="utf-8")
    assert cli.main(["--split", "dev", "--tag", "t", "--cases", str(cases_file)]) == 0
    assert "b1: 1/2 case" in capsys.readouterr().err
