import json
import unicodedata

import pytest

from legal_verify.seeds import alqac_seeds, zalo_seeds, main


def _write(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, ensure_ascii=False), encoding="utf-8")


def _q(qid, text, qtype, articles):
    return {"question_id": qid, "question_type": qtype, "text": text, "answer": "Đúng", "relevant_articles": articles}


BLDS_468 = {"law_id": "Bộ luật dân sự", "article_id": "468"}


@pytest.fixture
def alqac_dir(tmp_path):
    _write(tmp_path / "additional_data/ALQAC_2022_training_data/question.json", [
        {"id": "q1", "text": "Lãi suất vay tối đa là bao nhiêu?", "answer": "20%",
         "relevant_articles": [{"law_id": "91/2015/QH13", "article_id": "468"}]},
        {"id": "q2", "text": "Tội trộm cắp bị phạt thế nào?", "answer": "x",
         "relevant_articles": [{"law_id": "01/VBHN-VPQH", "article_id": "173"}]},
    ])
    _write(tmp_path / "ALQAC_2024/train.json", [
        _q("a1", "LÃI  SUẤT vay tối đa là bao nhiêu?", "Tự luận", [BLDS_468]),
        _q("a2", "Chọn đáp án đúng về lãi suất", "Trắc nghiệm", [BLDS_468]),
        _q("a3", "Điều 999 quy định gì?", "Đúng/Sai", [{"law_id": "Bộ luật dân sự", "article_id": "999"}]),
    ])
    return tmp_path


def test_alqac_maps_laws_skips_mcq_and_unknown(alqac_dir, store):
    seeds = alqac_seeds(alqac_dir, store)
    assert {s.gold_citations for s in seeds} == {("BLDS2015_Dieu468",)}
    assert all(s.question_type != "Trắc nghiệm" for s in seeds)


def test_alqac_dedups_same_text_across_years(alqac_dir, store):
    # bản 2024 khác hoa-thường/khoảng trắng, bản 2025 ở dạng NFD: cả hai phải bị khử trùng
    _write(alqac_dir / "ALQAC_2025/train.json", [
        _q("n1", unicodedata.normalize("NFD", "Lãi suất vay tối đa là bao nhiêu?"), "Tự luận", [BLDS_468])])
    seeds = alqac_seeds(alqac_dir, store)
    assert [s.seed_id for s in seeds if s.gold_citations == ("BLDS2015_Dieu468",)] == ["alqac2022:q1"]


def test_alqac_requires_every_article_known(alqac_dir, store):
    _write(alqac_dir / "ALQAC_2023/train.json", [
        _q("m1", "Câu có một Điều lạ", "Tự luận", [BLDS_468, {"law_id": "Bộ luật hình sự", "article_id": "1"}]),
        _q("m2", "Câu hai Điều", "Tự luận", [BLDS_468, {"law_id": "Bộ luật dân sự", "article_id": "357"}]),
    ])
    got = {s.seed_id: s.gold_citations for s in alqac_seeds(alqac_dir, store)}
    assert "alqac2023:m1" not in got
    assert got["alqac2023:m2"] == ("BLDS2015_Dieu468", "BLDS2015_Dieu357")


def test_zalo_keeps_zalo_source_only(tmp_path, store):
    path = tmp_path / "test_cases.json"
    _write(path, [
        {"id": "z1", "question": "Lãi suất?", "reference_answer": "20%", "source": "zalo",
         "gold_citations": ["BLDS2015_Dieu468_Khoan1", "BLDS2015_Dieu468_Khoan2"]},
        {"id": "z2", "question": "Khác", "reference_answer": "x", "source": "manual", "gold_citations": ["BLDS2015_Dieu357"]},
        {"id": "z3", "question": "Mã lạ", "reference_answer": "x", "source": "zalo", "gold_citations": ["BLDS2015_Dieu999"]},
    ])
    seeds = zalo_seeds(path, store)
    assert [(s.seed_id, s.origin, s.question_type, s.answer, s.gold_citations) for s in seeds] == [
        ("zalo:z1", "zalo", "", "20%", ("BLDS2015_Dieu468",))]


def test_cli_writes_jsonl_and_prints_counts(alqac_dir, store, tmp_path, monkeypatch, capsys):
    monkeypatch.setattr("legal_verify.seeds.ArticleStore.from_qa", classmethod(lambda cls: store))
    out = tmp_path / "out/seeds.jsonl"
    _write(tmp_path / "none.json", [])
    main(["--alqac", str(alqac_dir), "--out", str(out), "--zalo", str(tmp_path / "none.json")])
    rows = [json.loads(line) for line in out.read_text(encoding="utf-8").splitlines()]
    assert rows[0]["seed_id"] == "alqac2022:q1"
    assert "BLDS2015" in capsys.readouterr().out


def test_cli_exits_1_when_no_alqac_files(tmp_path, store, monkeypatch, capsys):
    monkeypatch.setattr("legal_verify.seeds.ArticleStore.from_qa", classmethod(lambda cls: store))
    with pytest.raises(SystemExit) as exc:
        main(["--alqac", str(tmp_path), "--out", str(tmp_path / "o.jsonl")])
    assert exc.value.code == 1
    assert "ALQAC" in capsys.readouterr().err
