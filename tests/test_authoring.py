import json
from dataclasses import asdict

from fakes import make_llm
from legal_verify import authoring
from legal_verify.authoring import draft_case
from legal_verify.cases import Case, validate
from legal_verify.seeds import Seed

REPLY = {"question": "Ngày 2023-03-01 A vay B... hỏi lãi?", "facts": ["A vay B"],
         "event_date": "2023-03-01", "acceptable_conclusion": "Theo Điều 468..."}


def test_draft_case_fields_and_prompt(tmp_path, store):
    llm = make_llm(tmp_path, author=[REPLY])
    seed = Seed("alqac2022:q-1", "alqac2022", "Lãi suất tối đa?", "20%/năm", "Tự luận", ("BLDS2015_Dieu468",))
    d = draft_case(seed, llm, store)
    assert d["domain"] == "dan_su" and d["source"] == "alqac" and d["gold_citations"] == ["BLDS2015_Dieu468"]
    assert d["id"] == "draft_alqac2022:q-1" and d["notes"] == "seed=alqac2022:q-1"
    assert d["checked_by"] is None and d["split"] is None and validate([Case(**{**d, "facts": tuple(d["facts"]), "gold_citations": tuple(d["gold_citations"])})], store) == []
    assert "Điều 468" in llm.client.seen[0][1][-1]["content"]


def test_draft_case_zalo_commercial_domain(tmp_path, store):
    llm = make_llm(tmp_path, author=[REPLY])
    d = draft_case(Seed("zalo:1", "zalo", "q", "a", "", ("LTM2005_Dieu306",)), llm, store)
    assert d["source"] == "zalo" and d["domain"] == "thuong_mai"


def _write_seeds(path, n_blds=3):
    seeds = [Seed(f"alqac2022:q-{i}", "alqac2022", f"câu {i}", "đáp", "", ("BLDS2015_Dieu468",)) for i in range(n_blds)]
    seeds.append(Seed("zalo:9", "zalo", "câu zalo", "đáp", "", ("LTM2005_Dieu306",)))
    path.write_text("".join(json.dumps(asdict(s), ensure_ascii=False) + "\n" for s in seeds), encoding="utf-8")


def _run_cli(monkeypatch, tmp_path, store, argv, replies):
    monkeypatch.setattr(authoring, "load_llm", lambda prefix: make_llm(tmp_path / "cache", author=replies))
    monkeypatch.setattr(authoring.ArticleStore, "from_qa", classmethod(lambda cls: store))
    authoring.main(argv)


def test_cli_appends_and_skips_existing(tmp_path, store, monkeypatch):
    seeds, out = tmp_path / "seeds.jsonl", tmp_path / "drafts.jsonl"
    _write_seeds(seeds)
    base = ["--seeds", str(seeds), "--out", str(out)]
    _run_cli(monkeypatch, tmp_path, store, base + ["--ids", "alqac2022:q-0,zalo:9"], [REPLY, REPLY])
    _run_cli(monkeypatch, tmp_path, store, base + ["--ids", "alqac2022:q-0,alqac2022:q-1"], [REPLY])
    ids = [json.loads(ln)["id"] for ln in out.read_text(encoding="utf-8").splitlines()]
    assert ids == ["draft_alqac2022:q-0", "draft_zalo:9", "draft_alqac2022:q-1"]


def test_cli_sample_picks_only_requested_law_deterministically(tmp_path, store, monkeypatch):
    seeds, out = tmp_path / "seeds.jsonl", tmp_path / "drafts.jsonl"
    _write_seeds(seeds, n_blds=5)
    _run_cli(monkeypatch, tmp_path, store, ["--seeds", str(seeds), "--out", str(out), "--sample", "2", "--law", "BLDS2015"],
             [REPLY, REPLY])
    rows = [json.loads(ln) for ln in out.read_text(encoding="utf-8").splitlines()]
    assert len(rows) == 2 and {r["domain"] for r in rows} == {"dan_su"}
