import json
from dataclasses import replace

import httpx
import openai
import pytest

from legal_verify import score
from legal_verify.cases import fingerprint, freeze, load_cases, save_cases
from legal_verify.score import score_answer, write_summary_md
from legal_verify.store import ArticleStore
from fakes import CLAIM_SUPPORTED_468, RAISE_RATE_LIMIT, make_answer, make_case, make_llm, score_row

CLAIM_468 = ({"text": "x", "citations": ["BLDS2015_Dieu468"]},)


def test_score_answer_skips_judge_on_abstention(tmp_path, store):
    judge = make_llm(tmp_path)  # không kịch bản: gọi là KeyError
    row = score_answer(make_case(group="insufficient", requires_abstention=True), make_answer(abstained=True), store, judge, 5)
    assert row["abstention_outcome"] == "correct_abstain" and row["error_type"] is None
    assert row["citation"] is None and row["claims"] == [] and row["f_claim"] is None and row["reasoning_correct"] is None


def test_score_answer_skips_judge_when_answered_but_must_abstain(tmp_path, store):
    row = score_answer(make_case(requires_abstention=True), make_answer(), store, make_llm(tmp_path), 5)
    assert row["abstention_outcome"] == "false_accept" and row["error_type"] == "E5" and row["reasoning_correct"] is None


def test_score_answer_full_path(tmp_path, store):
    judge = make_llm(tmp_path, judge_claims=[{"claims": [CLAIM_SUPPORTED_468]}], judge_reasoning=[{"correct": False, "reason": "sai chiều"}])
    case = make_case(group="conflict", domain="thuong_mai", gold_citations=("BLDS2015_Dieu468",))
    row = score_answer(case, make_answer(claims=CLAIM_468, seen_articles=("a", "b"), llm_requests=3), store, judge, 5)
    assert row["f_claim"] == 1.0 and row["reasoning_correct"] is False and row["error_type"] == "E4"
    assert row["reasoning_reason"] == "sai chiều" and row["judge_error"] is None
    assert row["claims"][0]["label"] == "supported" and row["seen_articles"] == 2 and row["llm_requests"] == 3
    assert (row["group"], row["domain"], row["config"], row["case_id"]) == ("conflict", "thuong_mai", "B0", "c1")
    json.dumps(row)  # phải ghi được ra JSONL


def test_score_answer_error_row_is_wrong_without_judge(tmp_path, store):
    row = score_answer(make_case(), make_answer(claims=(), conclusion="", error="invalid_json"), store, make_llm(tmp_path), 5)
    assert row["error"] == "invalid_json" and row["reasoning_correct"] is False and row["judge_error"] is None
    assert row["answered"] is True and row["claims"] == [] and row["f_claim"] == 0.0  # trả lời hỏng = đã trả lời và sai


def test_score_answer_records_retrieval_for_every_row(tmp_path, store):
    answer = make_answer(abstained=True, first_retrieval=("BLDS2015_Dieu468_Khoan1", "LTM2005_Dieu306"))
    row = score_answer(make_case(), answer, store, make_llm(tmp_path), 5)
    assert row["retrieval_recall"] == 1.0 and row["retrieval_precision"] == 0.5


def test_score_answer_judge_invalid_json_is_recorded(tmp_path, store):
    judge = make_llm(tmp_path, judge_claims=["hỏng", "hỏng"], judge_reasoning=[{"correct": True, "reason": "ok"}])
    row = score_answer(make_case(), make_answer(claims=CLAIM_468), store, judge, 5)
    assert row["judge_error"] == "invalid_json" and row["claims"] == [] and row["f_claim"] is None
    assert row["reasoning_correct"] is True  # judge_reasoning vẫn được gọi


def test_score_answer_reasoning_invalid_json_is_recorded(tmp_path, store):
    judge = make_llm(tmp_path, judge_claims=[{"claims": [CLAIM_SUPPORTED_468]}], judge_reasoning=["hỏng", "hỏng"])
    row = score_answer(make_case(), make_answer(claims=CLAIM_468), store, judge, 5)
    assert row["judge_error"] == "invalid_json" and row["reasoning_correct"] is None and row["f_claim"] == 1.0


def test_summary_md_has_one_row_per_config(tmp_path):
    base = {"n": 7, "coverage": 1.0, "far": None, "frr": 0.0, "selective_accuracy": 0.5, "reasoning_accuracy": 0.25,
            "citation_precision": 0.123456, "citation_recall": 1.0, "f_claim": None, "retrieval_recall": 1.0,
            "retrieval_precision": 0.5, "mean_seen_articles": 3.0, "mean_llm_requests": 2.0,
            "errors": {"E1": 1, "E2": 0, "E3": 2, "E4": 0, "E5": 0, "OTHER": 3}, "judge_models": ["ds-v1", "ds-v2"], "main_models": ["gem", "gem2"]}
    for name in ("b0", "b1"):
        (tmp_path / name).mkdir()
        (tmp_path / name / "summary.json").write_text(json.dumps(base), encoding="utf-8")
    lines = write_summary_md(tmp_path, ["b1", "b0"]).read_text(encoding="utf-8").splitlines()
    assert "ds-v1, ds-v2" in lines[0] and "gem, gem2" in lines[0]
    table = [l for l in lines if l.startswith("|")]
    assert len(table) == 2 + 2  # tiêu đề, dòng phân cách, 2 hàng dữ liệu
    assert table[2].split("|")[1].strip() == "b1"
    assert table[0] == ("| Config | n | Coverage | FAR | FRR | Selective Acc | Reasoning Acc | Cit P | Cit R | F_claim | Recall@k "
                        "| Precision@k | Điều đã đọc TB | Lượt LLM TB | E1 | E2 | E3 | E4 | E5 | OTHER |")
    assert table[1] == "|" + "---|" * 20
    assert table[2].split("|")[2].strip() == "7" and "0.123" in table[2] and "—" in table[2] and "| 1 | 0 | 2 | 0 | 0 | 3 |" in table[2]


@pytest.fixture
def cli(tmp_path, monkeypatch, store):
    """Dựng cases.jsonl (2 dev, 1 locked), answers.jsonl cho b0, và chặn mọi lần tải/gọi LLM thật."""
    cases_file = tmp_path / "cases.jsonl"
    save_cases([make_case(id="d1", split="dev"), make_case(id="d2", split="dev", question="Câu khác?"), make_case(id="l1", split="locked")], cases_file)
    out = tmp_path / "results" / "dev" / "b0"
    out.mkdir(parents=True)
    (out / "answers.jsonl").write_text(
        "".join(json.dumps(make_answer(case_id=i, config="b0", abstained=True).to_dict()) + "\n" for i in ("d1", "d2")), encoding="utf-8")
    judge = make_llm(tmp_path / "cache")
    monkeypatch.setattr(score.qa_bridge, "ROOT", tmp_path)
    monkeypatch.setattr(score.qa_bridge, "load_llm", lambda prefix: judge)
    monkeypatch.setattr(ArticleStore, "from_qa", classmethod(lambda cls: store))
    monkeypatch.setattr(score, "model_version", lambda llm: "judge-real-v1")
    monkeypatch.setenv("LLM_MODEL", "main-x")
    return cases_file, out, judge, tmp_path


def run_cli(cases_file, *extra):
    return score.main(["--split", "dev", "--cases", str(cases_file), *extra])


def test_summary_md_adds_n_column_first():
    assert score.COLUMNS[0] == ("n", "n")


def test_cli_scores_and_writes_summaries(cli, capsys):
    cases_file, out, judge, tmp = cli
    assert run_cli(cases_file, "--configs", "b0,b1") == 0
    assert [json.loads(l)["case_id"] for l in (out / "scores.jsonl").read_text().splitlines()] == ["d1", "d2"]
    summary = json.loads((out / "summary.json").read_text())
    assert summary["n"] == 2 and summary["judge_model"] == "judge-real-v1" and summary["main_model"] == "main-x"
    assert len(summary["cases_file_sha256"]) == 64 and summary["scored_at"].endswith("+00:00")
    assert len([l for l in (tmp / "results/dev/summary.md").read_text().splitlines() if l.startswith("|")]) == 3  # b1 thiếu: không có hàng
    captured = capsys.readouterr()
    assert "b1" in captured.err and captured.out.splitlines()[-1] == "calls=0 requests=0"


def test_cli_stops_before_judging_when_the_corpus_lacks_a_gold_article(cli, capsys, monkeypatch):
    cases_file, *_ = cli
    save_cases([make_case(id="d1", split="dev", gold_citations=("BLDS2015_Dieu468", "NDKM2018_Dieu7")), make_case(id="d2", split="dev", question="Câu khác?")], cases_file)
    monkeypatch.setattr(score.qa_bridge, "load_llm", lambda prefix: pytest.fail("không được tải giám khảo"))
    assert run_cli(cases_file, "--configs", "b0") == 2
    err = capsys.readouterr().err
    assert "LEGAL_CORPUS" in err and "NDKM2018_Dieu7" in err and "BLDS2015_Dieu468" not in err


def test_cli_resumes_without_rescoring(cli):
    cases_file, out, _, _ = cli
    run_cli(cases_file, "--configs", "b0")
    first = (out / "scores.jsonl").read_text()
    run_cli(cases_file, "--configs", "b0")
    assert (out / "scores.jsonl").read_text() == first


def test_cli_rejects_answers_outside_split(cli, capsys):
    cases_file, out, _, _ = cli
    with (out / "answers.jsonl").open("a", encoding="utf-8") as f:
        f.write(json.dumps(make_answer(case_id="l1", config="b0", abstained=True).to_dict()) + "\n")
    assert run_cli(cases_file, "--configs", "b0") == 2
    assert "l1" in capsys.readouterr().err and not (out / "scores.jsonl").exists()


def test_cli_stops_on_api_error_and_keeps_done_rows(cli, capsys, store):
    cases_file, out, judge, _ = cli
    answers = [make_answer(case_id=i, config="b0", claims=CLAIM_468) for i in ("d1", "d2")]
    (out / "answers.jsonl").write_text("".join(json.dumps(a.to_dict()) + "\n" for a in answers), encoding="utf-8")
    judge.client.replies.update(judge_claims=[{"claims": [CLAIM_SUPPORTED_468]}, RAISE_RATE_LIMIT],
                                judge_reasoning=[{"correct": True, "reason": "ok"}])
    assert run_cli(cases_file, "--configs", "b0") == 3
    assert [json.loads(l)["case_id"] for l in (out / "scores.jsonl").read_text().splitlines()] == ["d1"]
    captured = capsys.readouterr()
    assert "--tag dev" in captured.out and not (out / "summary.json").exists()
    assert captured.out.splitlines()[-1].startswith("calls=")


def test_summary_md_shows_dash_for_unset_main_model(tmp_path):
    (tmp_path / "b0").mkdir()
    (tmp_path / "b0" / "summary.json").write_text(json.dumps({**{k: None for _, k in score.COLUMNS}, "judge_models": ["j"], "main_models": [],
                                                              "errors": dict.fromkeys(score.ERROR_TYPES, 0)}), encoding="utf-8")
    assert "Model chính: —" in write_summary_md(tmp_path, ["b0"]).read_text(encoding="utf-8").splitlines()[0]


def test_cli_stamps_rows_with_judge_model_and_lists_versions(cli, capsys):
    cases_file, out, _, _ = cli
    run_cli(cases_file, "--configs", "b0")
    assert {json.loads(l)["judge_model"] for l in (out / "scores.jsonl").read_text().splitlines()} == {"judge-real-v1"}
    summary = json.loads((out / "summary.json").read_text())
    assert summary["judge_models"] == ["judge-real-v1"] and "lẫn" not in capsys.readouterr().err


def test_cli_warns_when_judge_versions_are_mixed(cli, capsys, monkeypatch):
    cases_file, out, _, _ = cli
    labels = fingerprint(make_case())["labels"]  # dòng cũ còn hiệu lực (cùng nhãn) nên không bị chấm lại
    first = json.dumps({**score_row(case_id="d1"), "judge_model": "judge-old", "labels_fingerprint": labels}) + "\n"
    (out / "scores.jsonl").write_text(first, encoding="utf-8")
    run_cli(cases_file, "--configs", "b0")
    assert json.loads((out / "summary.json").read_text())["judge_models"] == ["judge-old", "judge-real-v1"]
    assert "judge-old" in capsys.readouterr().err


def test_cli_ping_failure_stops_before_writing_anything(cli, capsys, monkeypatch):
    cases_file, out, _, _ = cli
    def boom(llm):
        raise openai.APIConnectionError(request=httpx.Request("POST", "http://fake"))
    monkeypatch.setattr(score, "model_version", boom)
    assert run_cli(cases_file, "--configs", "b0") == 3
    assert not (out / "scores.jsonl").exists() and not (out / "summary.json").exists()
    assert "Dừng do lỗi API" in capsys.readouterr().out


def test_cli_never_modifies_answers_file(cli, capsys):
    cases_file, out, _, _ = cli
    good = (out / "answers.jsonl").read_bytes()
    broken = good + b'{"case_id": "d3", "conf'  # runner bị ngắt giữa dòng
    (out / "answers.jsonl").write_bytes(broken)
    assert run_cli(cases_file, "--configs", "b0") == 0
    assert (out / "answers.jsonl").read_bytes() == broken
    assert "dòng cuối" in capsys.readouterr().err
    assert len((out / "scores.jsonl").read_text().splitlines()) == 2


def test_cli_rejects_corrupt_middle_line(cli, capsys):
    cases_file, out, _, _ = cli
    (out / "answers.jsonl").write_text("{hỏng\n" + (out / "answers.jsonl").read_text(), encoding="utf-8")
    assert run_cli(cases_file, "--configs", "b0") == 2
    assert "file đã hỏng" in capsys.readouterr().err


def test_cli_exits_1_without_any_answers_file(cli, monkeypatch, capsys):
    cases_file, _, _, _ = cli
    monkeypatch.setattr(score.qa_bridge, "load_llm", lambda prefix: pytest.fail("không được tải giám khảo"))
    assert run_cli(cases_file, "--configs", "b1,b1plus") == 1
    assert "legal_verify.run" in capsys.readouterr().err


def test_cli_locked_without_freeze_exits_2_before_loading_judge(cli, monkeypatch, capsys):
    cases_file, _, _, tmp = cli
    monkeypatch.setattr(score.qa_bridge, "load_llm", lambda prefix: pytest.fail("không được tải giám khảo"))
    monkeypatch.setattr(ArticleStore, "from_qa", classmethod(lambda cls: pytest.fail("không được tải kho")))
    assert score.main(["--split", "locked", "--cases", str(cases_file), "--configs", "b0"]) == 2
    assert "freeze.json" in capsys.readouterr().err and not (tmp / "results" / "locked").exists()


def test_cli_locked_with_modified_case_exits_2_and_valid_freeze_scores(cli, capsys):
    cases_file, _, judge, tmp = cli
    cases = load_cases(cases_file)
    freeze(cases, cases_file.parent / "freeze.json")
    out = tmp / "results" / "locked" / "b0"
    out.mkdir(parents=True)
    (out / "answers.jsonl").write_text(json.dumps(make_answer(case_id="l1", config="b0", abstained=True).to_dict()) + "\n", encoding="utf-8")
    argv = ["--split", "locked", "--cases", str(cases_file), "--configs", "b0"]
    assert score.main(argv) == 0 and (out / "scores.jsonl").exists()
    save_cases([replace(c, question="đã bị sửa") if c.id == "l1" else c for c in cases], cases_file)
    assert score.main(argv) == 2 and "content đã đổi" in capsys.readouterr().err


def test_cli_rescores_case_whose_labels_changed(cli):
    cases_file, out, _, _ = cli
    run_cli(cases_file, "--configs", "b0")
    cases = load_cases(cases_file)
    save_cases([replace(c, gold_citations=("BLDS2015_Dieu357",)) if c.id == "d1" else c for c in cases], cases_file)
    run_cli(cases_file, "--configs", "b0")
    rows = [json.loads(l) for l in (out / "scores.jsonl").read_text().splitlines()]
    assert [r["case_id"] for r in rows] == ["d1", "d2", "d1"]  # d2 không đổi nhãn nên không chấm lại
    assert rows[0]["labels_fingerprint"] != rows[2]["labels_fingerprint"]
    assert json.loads((out / "summary.json").read_text())["n"] == 2  # dòng mới nhất mỗi case thắng
    run_cli(cases_file, "--configs", "b0")
    assert len((out / "scores.jsonl").read_text().splitlines()) == 3  # chạy lại không chấm thêm


def test_cli_warns_on_partial_run_and_summary_has_n(cli, capsys, tmp_path):
    cases_file, out, _, tmp = cli
    first = (out / "answers.jsonl").read_text().splitlines()[0]
    (out / "answers.jsonl").write_text(first + "\n", encoding="utf-8")
    assert run_cli(cases_file, "--configs", "b0") == 0
    err = capsys.readouterr().err
    assert "b0" in err and "1/2" in err
    table = [l for l in (tmp / "results/dev/summary.md").read_text().splitlines() if l.startswith("|")]
    assert table[0].split("|")[2].strip() == "n" and table[2].split("|")[2].strip() == "1"


def test_cli_complete_run_does_not_warn(cli, capsys):
    cases_file, _, _, _ = cli
    run_cli(cases_file, "--configs", "b0")
    assert "/2" not in capsys.readouterr().err


def test_versioned_judge_cache_dir_depends_on_version(cli):
    _, _, judge, tmp = cli
    a, b = score._versioned_judge(judge, "judge/v1 (x)"), score._versioned_judge(judge, "judge-v2")
    assert a.cache_dir == tmp / ".cache" / "judge" / "judge_v1__x_" and b.cache_dir != a.cache_dir
    assert (a.client, a.model, a.base_url, a.min_interval) == (judge.client, judge.model, judge.base_url, judge.min_interval)


def test_cli_judge_verdicts_are_cached_under_real_version(cli):
    cases_file, out, judge, tmp = cli
    (out / "answers.jsonl").write_text(json.dumps(make_answer(case_id="d1", config="b0", claims=CLAIM_468).to_dict()) + "\n", encoding="utf-8")
    judge.client.replies.update(judge_claims=[{"claims": [CLAIM_SUPPORTED_468]}], judge_reasoning=[{"correct": True, "reason": "ok"}])
    run_cli(cases_file, "--configs", "b0")
    assert list((tmp / ".cache" / "judge" / "judge-real-v1").glob("*.json")) and not list((tmp / "cache").glob("*.json"))


def _write_answers(out, **trace_by_case):
    lines = (make_answer(case_id=i, config="b0", abstained=True, trace=t).to_dict() for i, t in trace_by_case.items())
    (out / "answers.jsonl").write_text("".join(json.dumps(a) + "\n" for a in lines), encoding="utf-8")


def test_cli_main_models_come_from_answers_and_warn_when_mixed(cli, capsys, tmp_path):
    cases_file, out, _, tmp = cli
    _write_answers(out, d1={"model": "gem-a"}, d2={"model": "gem-b"})
    run_cli(cases_file, "--configs", "b0")
    summary = json.loads((out / "summary.json").read_text())
    assert summary["main_models"] == ["gem-a", "gem-b"] and summary["main_model"] == "gem-a"
    assert "gem-a, gem-b" in capsys.readouterr().err
    first = (tmp / "results/dev/summary.md").read_text().splitlines()[0]
    assert "gem-a, gem-b" in first and "judge-real-v1" in first


def test_cli_single_main_model_has_no_warning(cli, capsys):
    cases_file, out, _, _ = cli
    _write_answers(out, d1={"model": "gem-a"}, d2={"model": "gem-a"})
    run_cli(cases_file, "--configs", "b0")
    summary = json.loads((out / "summary.json").read_text())
    assert summary["main_models"] == ["gem-a"] and summary["main_model"] == "gem-a" and "gem-a" not in capsys.readouterr().err


def test_cli_k_defaults_to_recorded_value(cli, monkeypatch):
    cases_file, out, _, _ = cli
    _write_answers(out, d1={"k": 3}, d2={"k": 3})
    seen = []
    monkeypatch.setattr(score, "score_answer", lambda case, answer, store, judge, k, with_claims: seen.append(k) or score_row(case_id=case.id))
    assert run_cli(cases_file, "--configs", "b0") == 0 and seen == [3, 3]
    assert run_cli(cases_file, "--configs", "b0", "--k", "3") == 0  # --k trùng giá trị đã ghi thì hợp lệ


def test_cli_k_conflicts_exit_2(cli, capsys):
    cases_file, out, _, _ = cli
    _write_answers(out, d1={"k": 3}, d2={"k": 5})
    assert run_cli(cases_file, "--configs", "b0") == 2 and "k" in capsys.readouterr().err
    _write_answers(out, d1={"k": 3}, d2={"k": 3})
    assert run_cli(cases_file, "--configs", "b0", "--k", "5") == 2 and not (out / "scores.jsonl").exists()
    assert "--k 5" in capsys.readouterr().err


def test_cli_k_falls_back_to_flag_or_default_without_record(cli, monkeypatch):
    cases_file, out, _, _ = cli
    seen = []
    monkeypatch.setattr(score, "score_answer", lambda case, answer, store, judge, k, with_claims: seen.append(k) or score_row(case_id=case.id))
    run_cli(cases_file, "--configs", "b0")
    assert seen == [5, 5]


def test_score_answer_handles_empty_gold_on_fact_removal_case(tmp_path, store):
    case = make_case(group="insufficient", requires_abstention=True, gold_citations=())
    row = score_answer(case, make_answer(), store, make_llm(tmp_path), 5)
    assert row["error_type"] == "E5" and row["retrieval_recall"] is None and row["citation"]["recall"] is None


def test_score_accepts_derived_config_directory(cli):
    cases_file, out, _, tmp = cli
    derived = tmp / "results" / "dev" / "b4_tau0.60"
    derived.mkdir()
    (derived / "answers.jsonl").write_text((out / "answers.jsonl").read_text(encoding="utf-8"), encoding="utf-8")
    assert run_cli(cases_file, "--configs", "b4_tau0.60") == 0
    assert json.loads((derived / "summary.json").read_text())["n"] == 2


@pytest.mark.parametrize("current_labels, expected", [("A", 1.0), ("B", 0.0)])
def test_summary_uses_row_matching_current_labels_after_revert(tmp_path, current_labels, expected):
    rows = [score_row(case_id="d1", labels_fingerprint="A", reasoning_correct=True),
            score_row(case_id="d1", labels_fingerprint="B", reasoning_correct=False)]
    (tmp_path / "scores.jsonl").write_text("".join(json.dumps(r) + "\n" for r in rows), encoding="utf-8")
    score._write_summary(tmp_path, [], "judge", "sha", labels={"d1": current_labels})
    assert json.loads((tmp_path / "summary.json").read_text(encoding="utf-8"))["reasoning_accuracy"] == expected


@pytest.mark.parametrize("shas, warned", [(("aaa1111", "bbb2222"), True), (("aaa1111", None), True),
                                          (("aaa1111", "aaa1111"), False), ((None, None), False)])
def test_cli_warns_when_answers_mix_git_shas(cli, capsys, shas, warned):
    cases_file, out, _, _ = cli
    _write_answers(out, **{i: {"git_sha": s} if s else {} for i, s in zip(("d1", "d2"), shas)})
    assert run_cli(cases_file, "--configs", "b0") == 0
    assert ("lẫn nhiều git_sha" in capsys.readouterr().err) is warned


def test_cli_rescores_rows_with_judge_error(cli):
    cases_file, out, _, _ = cli
    run_cli(cases_file, "--configs", "b0")
    lines = (out / "scores.jsonl").read_text().splitlines()
    broken = {**json.loads(lines[0]), "judge_error": "invalid_json"}
    (out / "scores.jsonl").write_text(json.dumps(broken) + "\n" + lines[1] + "\n")
    run_cli(cases_file, "--configs", "b0")
    rows = [json.loads(l) for l in (out / "scores.jsonl").read_text().splitlines()]
    assert [r["case_id"] for r in rows] == [broken["case_id"], "d2", broken["case_id"]] and rows[-1]["judge_error"] is None


def test_cli_rejects_duplicate_case_ids_in_answers(cli, capsys):
    cases_file, out, _, _ = cli
    with (out / "answers.jsonl").open("a", encoding="utf-8") as f:
        f.write(json.dumps(make_answer(case_id="d1", config="b0", abstained=True).to_dict()) + "\n")
    assert run_cli(cases_file, "--configs", "b0") == 2
    assert "d1" in capsys.readouterr().err and not (out / "scores.jsonl").exists()


def test_score_answer_without_claims_asks_only_the_reasoning_judge(tmp_path, store):
    judge = make_llm(tmp_path, judge_reasoning=[{"correct": True, "reason": "ok"}])  # không có judge_claims: gọi là KeyError
    row = score_answer(make_case(), make_answer(claims=CLAIM_468), store, judge, 5, with_claims=False)
    assert row["reasoning_correct"] is True and row["claims"] == [] and row["f_claim"] is None
    assert row["judge_error"] == score.CLAIMS_SKIPPED


def test_cli_no_claims_then_full_run_fills_claims_without_asking_reasoning_again(cli, store):
    cases_file, out, judge, _ = cli
    (out / "answers.jsonl").write_text(json.dumps(make_answer(case_id="d1", config="b0", claims=CLAIM_468).to_dict()) + "\n", encoding="utf-8")
    judge.client.replies.update(judge_reasoning=[{"correct": True, "reason": "ok"}], judge_claims=[{"claims": [CLAIM_SUPPORTED_468]}])
    assert run_cli(cases_file, "--configs", "b0", "--no-claims") == 0
    first = (out / "scores.jsonl").read_text()
    assert run_cli(cases_file, "--configs", "b0", "--no-claims") == 0 and (out / "scores.jsonl").read_text() == first  # nối tiếp: không ghi lại
    assert run_cli(cases_file, "--configs", "b0") == 0
    rows = [json.loads(l) for l in (out / "scores.jsonl").read_text().splitlines()]
    assert [r["judge_error"] for r in rows] == [score.CLAIMS_SKIPPED, None] and rows[-1]["f_claim"] == 1.0
    assert [role for role, _ in judge.client.seen] == ["judge_reasoning", "judge_claims"]
