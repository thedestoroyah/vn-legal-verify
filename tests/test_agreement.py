import json

import pytest

from fakes import make_answer, make_case, score_row
from legal_verify import agreement as ag, qa_bridge
from legal_verify.cases import save_cases
from legal_verify.store import ArticleStore


def claim(text="t", **kw):
    return {"text": text, "citations": ["BLDS2015_Dieu468"], "label": "supported", "quote": "q", "source": "facts",
            "quote_ok": True, **kw}


def test_agreement_and_kappa():
    got = ag.agreement([("s", "s"), ("s", "n"), ("n", "n"), ("n", "n")])
    assert got == {"n": 4, "agreement": 0.75, "kappa": 0.5}


def test_agreement_degenerate_cases():
    assert ag.agreement([]) == {"n": 0, "agreement": None, "kappa": None}
    assert ag.agreement([("s", "s"), ("s", "s")]) == {"n": 2, "agreement": 1.0, "kappa": None}


def test_sampling_is_deterministic_and_capped():
    rows = [score_row(case_id=f"c{i}", claims=[{"text": f"t{i}", "citations": [], "label": "supported", "quote": "q", "source": "facts", "quote_ok": True}]) for i in range(5)]
    assert ag.sample_claims(rows, n=50) == ag.sample_claims(rows, n=50) and len(ag.sample_claims(rows, n=50)) == 5


def test_sample_claims_fields_order_independence_and_n():
    rows = [score_row(case_id=f"c{i}", claims=[claim(f"t{i}", quote=" Không được ")]) for i in range(10)]
    got = ag.sample_claims(rows, n=3)
    assert len(got) == 3 and got == ag.sample_claims(rows[::-1], n=3)
    first = got[0]
    assert first["quote_len"] == len("không được") and first["human_label"] == "" and first["judge_label"] == "supported"
    assert {"case_id", "config", "text", "citations", "judge_label", "quote", "source", "quote_len", "human_label"} <= first.keys()


def test_sample_claims_stratified_by_quote_length():
    # 2 câu trích ngắn lẫn trong 40 câu dài: lấy ngẫu nhiên thuần thì thường mất chúng
    long_q = "x" * 40
    rows = [score_row(case_id=f"c{i}", claims=[claim(f"t{i}", quote=long_q if i >= 2 else "ab")]) for i in range(42)]
    got = ag.sample_claims(rows, n=9)
    lens = [c["quote_len"] for c in got]
    assert len(got) == 9 and lens.count(2) == 2 and len({(c["case_id"], c["text"]) for c in got}) == 9


def test_sample_answers_only_answered_with_verdict_and_known_answer():
    cases = {"c1": make_case(id="c1"), "c2": make_case(id="c2"), "c3": make_case(id="c3")}
    rows = [score_row(case_id="c1"), score_row(case_id="c2", reasoning_correct=None),
            score_row(case_id="c3", answered=False, reasoning_correct=None), score_row(case_id="c4")]
    answers = [make_answer(case_id=i) for i in ("c1", "c2", "c3", "c4")]
    got = ag.sample_answers(rows, answers, cases, n=30)
    assert got == [{"case_id": "c1", "config": "B0", "answer_text": "Lãi suất tối đa là 20%/năm. [BLDS2015_Dieu468]\nKết luận: Không quá 20%/năm.",
                    "acceptable_conclusion": "Không quá 20%/năm.", "judge_correct": True, "human_correct": ""}]


@pytest.fixture
def env(tmp_path, monkeypatch, store):
    monkeypatch.setattr(qa_bridge, "ROOT", tmp_path)
    monkeypatch.setattr(ArticleStore, "from_qa", staticmethod(lambda: store))
    cases = [make_case(id=f"c{i}") for i in range(3)]
    save_cases(cases, tmp_path / "cases.jsonl")
    d = tmp_path / "results" / "t" / "b0"
    d.mkdir(parents=True)
    (d / "answers.jsonl").write_text("".join(json.dumps(make_answer(case_id=c.id, config="b0").to_dict(), ensure_ascii=False) + "\n" for c in cases), encoding="utf-8")
    rows = [score_row(case_id="c0", config="b0", claims=[claim("cũ")]), score_row(case_id="c0", config="b0", claims=[claim("mới")]),
            score_row(case_id="c1", config="b0", claims=[claim("hai", label="contradicted")], reasoning_correct=False),
            score_row(case_id="c2", config="b0", claims=[claim("ba")])]
    (d / "scores.jsonl").write_text("".join(json.dumps(r, ensure_ascii=False) + "\n" for r in rows), encoding="utf-8")
    return tmp_path


def export(env, *extra):
    return ag.main(["export", "--tag", "t", "--configs", "b0,b1", "--out", str(env / "out"), "--cases", str(env / "cases.jsonl"), *extra])


def test_export_writes_csvs_latest_rows_blind_order_and_warns(env, capsys):
    assert export(env) == 0
    captured = capsys.readouterr()
    assert "b1" in captured.err and "ẩn" in captured.out
    text = (env / "out" / "claims.csv").read_text(encoding="utf-8-sig")
    assert text.splitlines()[0] == "case_id,text,citations,case_context,cited_text,human_label,judge_label,config,quote,source,quote_len,quote_ok"
    assert "cũ" not in text and "mới" in text
    assert (env / "out" / "answers.csv").read_text(encoding="utf-8-sig").splitlines()[0] == \
        "case_id,answer_text,acceptable_conclusion,case_context,cited_text,human_correct,judge_correct,config"


def test_export_refuses_to_overwrite_unless_forced(env, capsys):
    export(env)
    claims = env / "out" / "claims.csv"
    claims.write_text("nhãn tay", encoding="utf-8")
    assert export(env) == 1 and claims.read_text(encoding="utf-8") == "nhãn tay" and "--force" in capsys.readouterr().err
    assert export(env, "--force") == 0 and claims.read_text(encoding="utf-8-sig").startswith("case_id")


def test_export_without_any_scores_fails(env):
    assert ag.main(["export", "--tag", "t", "--configs", "b9", "--out", str(env / "out"), "--cases", str(env / "cases.jsonl")]) == 1


def label(env, name, column, values):
    path = env / "out" / name
    import csv
    with path.open(encoding="utf-8-sig", newline="") as f:
        rows = list(csv.DictReader(f))
    for row, v in zip(rows, values):
        row[column] = v
    with path.open("w", encoding="utf-8-sig", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)
    return path


def test_report_claims_by_quote_length_and_skips_unlabelled(env, capsys):
    export(env)
    path = label(env, "claims.csv", "human_label", ["supported", "not_enough", ""])
    capsys.readouterr()
    assert ag.main(["report", "--file", str(path)]) == 0
    out = capsys.readouterr().out
    assert "n=2" in out and "<10" in out and "10–29" in out and "≥30" in out


def test_report_answers_accepts_vietnamese_and_rejects_bad_values(env, capsys):
    export(env)
    path = label(env, "answers.csv", "human_correct", ["Đúng", "SAI", "true"])
    capsys.readouterr()
    assert ag.main(["report", "--file", str(path)]) == 0 and "n=3" in capsys.readouterr().out
    path = label(env, "answers.csv", "human_correct", ["đúng", "có", ""])
    assert ag.main(["report", "--file", str(path)]) == 1 and "dòng 3" in capsys.readouterr().err


def test_report_with_no_labels_fails(env, capsys):
    export(env)
    assert ag.main(["report", "--file", str(env / "out" / "claims.csv")]) == 1 and capsys.readouterr().err


def read_rows(env, name):
    import csv
    with (env / "out" / name).open(encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


def test_export_adds_case_context_and_cited_text(env, store):
    export(env)
    row = read_rows(env, "claims.csv")[0]
    assert "Câu hỏi: Lãi suất vay tối đa là bao nhiêu?" in row["case_context"]
    assert row["cited_text"] == f"[BLDS2015_Dieu468] {store.article_text('BLDS2015_Dieu468')}"
    assert read_rows(env, "answers.csv")[0]["cited_text"] == row["cited_text"]


def test_cited_text_dedups_articles_and_marks_missing(store):
    got = ag._cited_text(["BLDS2015_Dieu468_Khoan1", "BLDS2015_Dieu468", "XYZ2000_Dieu1"], store)
    assert got.count("[BLDS2015_Dieu468") == 1 and got.endswith("[XYZ2000_Dieu1] (không có trong kho)")


def test_cited_text_is_truncated_with_marker(monkeypatch, store):
    monkeypatch.setattr(ag, "MAX_CELL_CHARS", 40)
    got = ag._cited_text(["BLDS2015_Dieu468"], store)
    assert len(got) <= 40 and got.endswith(ag.TRUNCATED_MARK)
