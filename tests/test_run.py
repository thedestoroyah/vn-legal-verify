import json

import pytest

from legal_verify import run
from legal_verify.cases import save_cases
from legal_verify.pipelines.b0_direct import DirectPipeline
from legal_verify.run import run_cases
from fakes import ANSWER_OK, RAISE_RATE_LIMIT, make_case, make_llm


def test_run_writes_and_skips_done(tmp_path):
    out = tmp_path / "answers.jsonl"
    llm = make_llm(tmp_path, answer=[ANSWER_OK, ANSWER_OK])
    p = DirectPipeline(llm)
    assert run_cases(p, [make_case(id="a"), make_case(id="b")], out, llm)["done"] == 2
    assert run_cases(p, [make_case(id="a"), make_case(id="b")], out, llm) == {"done": 0, "skipped": 2, "stopped": None}
    assert [json.loads(l)["llm_requests"] for l in out.read_text().splitlines()] == [1, 1]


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
