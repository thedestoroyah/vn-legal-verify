import json
from dataclasses import replace
from types import SimpleNamespace

import pytest

from legal_verify import run
from legal_verify.cases import freeze, load_cases, save_cases
from legal_verify.pipelines.b0_direct import DirectPipeline
from legal_verify.run import done_ids, run_cases
from fakes import ANSWER_OK, GOOD, POS, Q, RAISE_RATE_LIMIT, FakeRetriever, chunk, make_case, make_llm


def test_run_writes_and_skips_done(tmp_path):
    out = tmp_path / "answers.jsonl"
    llm = make_llm(tmp_path, answer=[ANSWER_OK, ANSWER_OK])
    p = DirectPipeline(llm)
    assert run_cases(p, [make_case(id="a"), make_case(id="b")], out, llm)["done"] == 2
    assert run_cases(p, [make_case(id="a"), make_case(id="b")], out, llm) == {"done": 0, "skipped": 2, "stopped": None}
    assert [json.loads(l)["llm_requests"] for l in out.read_text().splitlines()] == [1, 1]


def test_run_stamps_main_model_and_k_in_trace(tmp_path):
    out = tmp_path / "answers.jsonl"
    llm = make_llm(tmp_path, answer=[ANSWER_OK])
    run_cases(DirectPipeline(llm), [make_case(id="a")], out, llm, k=3)
    trace = json.loads(out.read_text())["trace"]
    assert trace["model"] == "fake" and trace["k"] == 3
    assert trace["corpus"] == run.qa_bridge.corpus_id()


def test_run_stops_on_api_error_and_resumes(tmp_path):
    out = tmp_path / "answers.jsonl"
    # câu hỏi khác nhau: nếu giống nhau thì case b trúng cache của a và không bao giờ chạm tới lỗi 429
    cases = [make_case(id="a", question="Câu a?"), make_case(id="b", question="Câu b?")]
    llm = make_llm(tmp_path, answer=[ANSWER_OK, RAISE_RATE_LIMIT])
    stats = run_cases(DirectPipeline(llm), cases, out, llm)
    assert stats["done"] == 1 and stats["stopped"].startswith("RateLimitError")
    assert [json.loads(l)["case_id"] for l in out.read_text().splitlines()] == ["a"]
    llm = make_llm(tmp_path, answer=[ANSWER_OK])
    assert run_cases(DirectPipeline(llm), cases, out, llm) == {"done": 1, "skipped": 1, "stopped": None}
    assert [json.loads(l)["case_id"] for l in out.read_text().splitlines()] == ["a", "b"]


def test_run_propagates_non_api_errors(tmp_path):
    llm = make_llm(tmp_path, answer=[])  # hàng đợi rỗng -> IndexError, không phải APIError
    with pytest.raises(IndexError):
        run_cases(DirectPipeline(llm), [make_case(id="a")], tmp_path / "answers.jsonl", llm)


@pytest.fixture
def cli(tmp_path, monkeypatch):
    """Dựng cases.jsonl (1 dev, 1 locked) và chặn việc tải LLM/retriever thật."""
    cases_file = tmp_path / "cases.jsonl"
    save_cases([make_case(id="d1", split="dev"), make_case(id="l1", split="locked")], cases_file)
    loaded = []
    monkeypatch.setattr(run.qa_bridge, "ROOT", tmp_path)
    monkeypatch.setattr(run.qa_bridge, "load_retriever", lambda *a, **k: loaded.append("retriever"))
    monkeypatch.setattr(run.qa_bridge, "load_llm", lambda prefix: loaded.append("llm"))
    return cases_file, loaded


def test_cli_refuses_locked_without_allow_flag(cli):
    cases_file, loaded = cli
    assert run.main(["--config", "b0", "--split", "locked", "--cases", str(cases_file)]) == 2
    assert loaded == []


def test_cli_refuses_locked_without_valid_freeze(cli, capsys):
    cases_file, loaded = cli
    assert run.main(["--config", "b0", "--split", "locked", "--allow-locked", "--cases", str(cases_file)]) == 2
    assert loaded == [] and "freeze.json" in capsys.readouterr().err


def test_cli_runs_b0_without_retriever_and_exits_3_on_quota(cli, tmp_path, monkeypatch, capsys):
    cases_file, loaded = cli
    llm = make_llm(tmp_path / "cache", answer=[RAISE_RATE_LIMIT])
    monkeypatch.setattr(run.qa_bridge, "load_llm", lambda prefix: llm)
    assert run.main(["--config", "b0", "--split", "dev", "--cases", str(cases_file)]) == 3
    out = capsys.readouterr().out
    assert "--config b0 --split dev" in out and out.splitlines()[-1] == "calls=0 requests=1"
    assert loaded == []  # b0 không tải retriever
    assert (tmp_path / "results" / "dev" / "b0" / "answers.jsonl").exists()


def test_resume_reruns_truncated_last_line(tmp_path):
    out = tmp_path / "answers.jsonl"
    cases = [make_case(id="a", question="Câu a?"), make_case(id="b", question="Câu b?")]
    llm = make_llm(tmp_path, answer=[ANSWER_OK, ANSWER_OK])
    run_cases(DirectPipeline(llm), cases, out, llm)
    first = out.read_text().splitlines()[0]
    out.write_text(first + "\n" + '{"case_id": "b", "conf')  # bị ngắt giữa chừng
    llm = make_llm(tmp_path / "again", answer=[ANSWER_OK])
    assert run_cases(DirectPipeline(llm), cases, out, llm) == {"done": 1, "skipped": 1, "stopped": None}
    assert [json.loads(l)["case_id"] for l in out.read_text().splitlines()] == ["a", "b"]


def test_done_ids_adds_missing_newline_and_raises_on_corrupt_middle(tmp_path):
    path = tmp_path / "x.jsonl"
    path.write_text('{"case_id": "a"}')
    assert done_ids(path) == {"a"} and path.read_text() == '{"case_id": "a"}\n'
    path.write_text('{"case_id": "a"}\nnot json\n{"case_id": "c"}\n')
    with pytest.raises(ValueError, match=r"x\.jsonl:2"):
        done_ids(path)
    assert done_ids(tmp_path / "missing.jsonl") == set()


def _freeze_and_run(cli, tmp_path, monkeypatch, mutate=False):
    cases_file, loaded = cli
    freeze(load_cases(cases_file), cases_file.parent / "freeze.json")
    if mutate:
        save_cases([c if c.id != "l1" else replace(c, question="đã bị sửa") for c in load_cases(cases_file)], cases_file)
    llm = make_llm(tmp_path / "cache", answer=[ANSWER_OK])
    monkeypatch.setattr(run.qa_bridge, "load_llm", lambda prefix: llm)
    return run.main(["--config", "b0", "--split", "locked", "--allow-locked", "--cases", str(cases_file)])


def test_cli_locked_with_valid_freeze_runs(cli, tmp_path, monkeypatch, capsys):
    assert _freeze_and_run(cli, tmp_path, monkeypatch) == 0
    assert capsys.readouterr().out.splitlines()[-1] == "calls=1 requests=1"
    lines = (tmp_path / "results" / "locked" / "b0" / "answers.jsonl").read_text().splitlines()
    assert [json.loads(l)["case_id"] for l in lines] == ["l1"]


def test_cli_locked_with_freeze_violations_exits_2(cli, tmp_path, monkeypatch, capsys):
    assert _freeze_and_run(cli, tmp_path, monkeypatch, mutate=True) == 2
    assert "content đã đổi" in capsys.readouterr().err
    assert not (tmp_path / "results").exists()


def test_cli_dev_success_exits_0(cli, tmp_path, monkeypatch):
    llm = make_llm(tmp_path / "cache", answer=[ANSWER_OK])
    monkeypatch.setattr(run.qa_bridge, "load_llm", lambda prefix: llm)
    assert run.main(["--config", "b0", "--split", "dev", "--cases", str(cli[0])]) == 0


def test_cli_b3_loads_article_store_once(cli, tmp_path, monkeypatch, store):
    llm = make_llm(tmp_path / "cache", answer=[ANSWER_OK], verify=[{"claims": [{"index": 0, "label": "supported", "quote": "không được vượt quá 20%/năm", "source": "BLDS2015_Dieu468"}]}])
    monkeypatch.setattr(run.qa_bridge, "load_llm", lambda prefix: llm)
    retriever = FakeRetriever([[chunk("BLDS2015_Dieu468")]])
    monkeypatch.setattr(run.qa_bridge, "load_retriever", lambda *a, **k: retriever)
    loads = []
    monkeypatch.setattr(run.ArticleStore, "from_qa", classmethod(lambda cls: loads.append(1) or store))
    assert run.main(["--config", "b3", "--split", "dev", "--cases", str(cli[0]), "--k", "1"]) == 0
    assert loads == [1]


def test_cli_b4_passes_tau_into_trace(cli, tmp_path, monkeypatch, store):
    llm = make_llm(tmp_path / "cache", analyze=[{"facts": [], "relation": "dan_su", "event_date": None}],
                   query=[Q] * 3, agent_general=[POS] * 2, agent_special=[POS] * 2, agent_critic=[POS] * 2,
                   synthesize=[ANSWER_OK], verify=[GOOD])
    monkeypatch.setattr(run.qa_bridge, "load_llm", lambda prefix: llm)
    monkeypatch.setattr(run.qa_bridge, "load_retriever", lambda *a, **k: FakeRetriever())
    monkeypatch.setattr(run.ArticleStore, "from_qa", classmethod(lambda cls: store))
    assert run.main(["--config", "b4", "--split", "dev", "--cases", str(cli[0]), "--tau", "0.6"]) == 0
    row = json.loads((tmp_path / "results" / "dev" / "b4" / "answers.jsonl").read_text(encoding="utf-8"))
    assert row["trace"]["tau"] == 0.6


def test_run_stamps_git_sha_in_trace(tmp_path):
    out = tmp_path / "answers.jsonl"
    llm = make_llm(tmp_path, answer=[ANSWER_OK])
    run_cases(DirectPipeline(llm), [make_case(id="a")], out, llm, k=3, git_sha="abc1234")
    assert json.loads(out.read_text())["trace"]["git_sha"] == "abc1234"


def test_cli_reads_git_sha_once_and_passes_it_down(cli, tmp_path, monkeypatch):
    reads = []
    monkeypatch.setattr(run, "_git_sha", lambda: reads.append(1) or "abc1234")
    llm = make_llm(tmp_path / "cache", answer=[ANSWER_OK])
    monkeypatch.setattr(run.qa_bridge, "load_llm", lambda prefix: llm)
    assert run.main(["--config", "b0", "--split", "dev", "--cases", str(cli[0])]) == 0
    row = json.loads((tmp_path / "results" / "dev" / "b0" / "answers.jsonl").read_text(encoding="utf-8"))
    assert row["trace"]["git_sha"] == "abc1234" and reads == [1]


@pytest.mark.parametrize("corpus, code", [("kho khác", 2), (None, 0)])  # câu ghi trước khi có trường này thì không biết kho nào, cho qua
def test_cli_refuses_to_resume_answers_from_another_corpus(cli, tmp_path, monkeypatch, capsys, corpus, code):
    out = tmp_path / "results" / "dev" / "b0" / "answers.jsonl"
    out.parent.mkdir(parents=True)
    out.write_text(json.dumps({"case_id": "đã xong", "trace": {"corpus": corpus} if corpus else {}}) + "\n", encoding="utf-8")
    llm = make_llm(tmp_path / "cache", answer=[ANSWER_OK])
    monkeypatch.setattr(run.qa_bridge, "load_llm", lambda prefix: llm)
    assert run.main(["--config", "b0", "--split", "dev", "--cases", str(cli[0])]) == code
    assert llm.requests == (0 if code else 1) and ("LEGAL_CORPUS" in capsys.readouterr().err) is bool(code)


def test_git_sha_is_short_head_or_none_without_git(monkeypatch):
    replies = [SimpleNamespace(returncode=0, stdout="abc1234\n"), SimpleNamespace(returncode=128, stdout=""), FileNotFoundError("git")]

    def fake_run(cmd, **kwargs):
        assert cmd == ["git", "rev-parse", "--short", "HEAD"] and kwargs["cwd"] == run.qa_bridge.ROOT
        reply = replies.pop(0)
        if isinstance(reply, Exception):
            raise reply
        return reply

    monkeypatch.setattr(run.subprocess, "run", fake_run)
    assert [run._git_sha() for _ in range(3)] == ["abc1234", None, None]


@pytest.mark.parametrize("tau", ["-0.1", "1.5", "nan"])
def test_cli_rejects_tau_outside_unit_interval(cli, tau, capsys):
    cases_file, loaded = cli
    with pytest.raises(SystemExit) as e:
        run.main(["--config", "b4", "--split", "dev", "--cases", str(cases_file), f"--tau={tau}"])
    assert e.value.code == 2 and "--tau" in capsys.readouterr().err and loaded == []


@pytest.mark.parametrize("config", ["b4", "b4_no_debate", "b4_no_gate"])
def test_cli_locked_b4_requires_explicit_tau(cli, config, capsys):
    cases_file, loaded = cli
    with pytest.raises(SystemExit) as e:
        run.main(["--config", config, "--split", "locked", "--allow-locked", "--cases", str(cases_file)])
    assert e.value.code == 2 and "--tau" in capsys.readouterr().err and loaded == []


def test_workers_run_in_parallel_but_write_in_case_order(cli, tmp_path, monkeypatch):
    save_cases([make_case(id=f"d{i}", question=f"Câu {i}?", split="dev") for i in range(4)], cli[0])
    llm = make_llm(tmp_path / "cache", answer=[ANSWER_OK] * 4)  # đúng 4 lượt thật: mỗi case chỉ chạy một lần
    monkeypatch.setattr(run.qa_bridge, "load_llm", lambda prefix: llm)
    assert run.main(["--config", "b0", "--split", "dev", "--cases", str(cli[0]), "--workers", "3"]) == 0
    rows = [json.loads(l) for l in (tmp_path / "results" / "dev" / "b0" / "answers.jsonl").read_text().splitlines()]
    assert [r["case_id"] for r in rows] == ["d0", "d1", "d2", "d3"] and len(llm.client.seen) == 4
    assert rows[0]["trace"]["model"] == "fake"


def test_prefetched_counts_logical_calls_on_the_main_llm(tmp_path):
    main_llm = make_llm(tmp_path / "main")
    out = tmp_path / "answers.jsonl"
    cases = [make_case(id="a", question="Câu a?"), make_case(id="b", question="Câu b?")]
    build = lambda: DirectPipeline(make_llm(tmp_path / "w", answer=[ANSWER_OK, ANSWER_OK]))
    with run.Prefetched(build, cases, 2, main_llm) as pipeline:
        assert run_cases(pipeline, cases, out, main_llm)["done"] == 2
    assert [json.loads(l)["llm_requests"] for l in out.read_text().splitlines()] == [1, 1] and main_llm.requests == 2


def test_api_error_in_a_worker_stops_the_run_and_can_be_resumed(cli, tmp_path, monkeypatch):
    llm = make_llm(tmp_path / "cache", answer=[RAISE_RATE_LIMIT, ANSWER_OK])
    monkeypatch.setattr(run.qa_bridge, "load_llm", lambda prefix: llm)
    argv = ["--config", "b0", "--split", "dev", "--cases", str(cli[0]), "--workers", "2"]
    assert run.main(argv) == 3 and run.main(argv) == 0
    assert len((tmp_path / "results" / "dev" / "b0" / "answers.jsonl").read_text().splitlines()) == 1


def test_drafts_option_runs_lean_config_from_stored_answers_without_retriever(cli, tmp_path, monkeypatch):
    draft = {"case_id": "d1", "config": "b1_wide", "claims": ANSWER_OK["claims"], "conclusion": "x", "abstained": False,
             "trace": {"calls": [{"messages": [{"role": "system", "content": "s"}, {"role": "user", "content": "đoạn trích"}], "reply": {}}], "model": "fake"},
             "llm_requests": 4}
    path = tmp_path / "drafts.jsonl"
    path.write_text(json.dumps(draft, ensure_ascii=False) + "\n", encoding="utf-8")
    monkeypatch.setattr(run.qa_bridge, "load_llm", lambda prefix: make_llm(tmp_path / "cache", agent_critic=[{"missing_facts": ["ngày ký"]}]))
    assert run.main(["--config", "b4_v2", "--split", "dev", "--cases", str(cli[0]), "--drafts", str(path)]) == 0
    row = json.loads((tmp_path / "results" / "dev" / "b4_v2" / "answers.jsonl").read_text(encoding="utf-8"))
    assert row["abstained"] and row["llm_requests"] == 5 and cli[1] == []  # không tải retriever


def test_drafts_option_is_only_for_lean_configs(cli, tmp_path):
    with pytest.raises(SystemExit):
        run.main(["--config", "b2", "--split", "dev", "--cases", str(cli[0]), "--drafts", str(tmp_path / "x")])
