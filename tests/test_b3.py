from dataclasses import replace

import openai
import pytest

from fakes import (ANSWER_ABSTAIN, ANSWER_OK, ANSWER_OK_BRACKETED, GOOD, RAISE_RATE_LIMIT, FakeRetriever, chunk, make_case,
                   make_llm)
from legal_verify.pipelines.registry import build_pipeline
from legal_verify.pipelines.b3_tools import ToolVerifyPipeline
from legal_verify.pipelines.base import render
from legal_verify.qa_bridge import cited_ids

QUOTE = "không được vượt quá 20%/năm"


def verdict(label):
    return {"claims": [{"index": 0, "label": label, "quote": QUOTE, "source": "BLDS2015_Dieu468"}]}


def revision(text):
    return {"claims": [{"text": text, "citations": ["BLDS2015_Dieu468"]}], "conclusion": "Không quá 20%/năm.",
            "abstain": False, "abstain_reason": ""}


BAD = verdict("contradicted")
REV1, REV2 = revision("Lãi suất vay tối đa 20%/năm (sửa 1)."), revision("Lãi suất vay tối đa 20%/năm (sửa 2).")


def pipeline(llm, store):
    return ToolVerifyPipeline(llm, FakeRetriever([[chunk("BLDS2015_Dieu468_Khoan1")]]), store)


def test_b3_revises_until_supported(tmp_path, store):
    llm = make_llm(tmp_path, answer=[ANSWER_OK], verify=[BAD, GOOD], fix=[REV1])
    a = ToolVerifyPipeline(llm, FakeRetriever([[chunk("BLDS2015_Dieu468_Khoan1")]]), store).run(make_case())
    assert a.config == "b3" and a.llm_requests == 4 and len(a.trace["rounds"]) == 2
    assert a.claims[0]["text"] == REV1["claims"][0]["text"] and a.first_retrieval == ("BLDS2015_Dieu468",) and len(a.trace["calls"]) == 4


def test_b3_stops_after_two_revisions(tmp_path, store):
    llm = make_llm(tmp_path, answer=[ANSWER_OK], verify=[BAD, BAD, BAD], fix=[REV1, REV2])
    a = ToolVerifyPipeline(llm, FakeRetriever([[chunk("BLDS2015_Dieu468_Khoan1")]]), store).run(make_case())
    assert len(a.trace["rounds"]) == 3 and a.llm_requests == 6


def test_b3_invalid_fix_keeps_previous_draft(tmp_path, store):
    llm = make_llm(tmp_path, answer=[ANSWER_OK], verify=[BAD], fix=["x", "y"])
    a = ToolVerifyPipeline(llm, FakeRetriever([[chunk("BLDS2015_Dieu468_Khoan1")]]), store).run(make_case())
    assert a.claims == tuple(ANSWER_OK["claims"]) and a.error is None


def test_b3_model_abstains_skips_verification(tmp_path, store):
    llm = make_llm(tmp_path, answer=[ANSWER_ABSTAIN])
    a = ToolVerifyPipeline(llm, FakeRetriever([[]]), store).run(make_case())
    assert a.abstained and a.llm_requests == 1


def test_b3_rate_limit_during_verify_propagates(tmp_path, store):
    llm = make_llm(tmp_path, answer=[ANSWER_OK], verify=[RAISE_RATE_LIMIT])
    with pytest.raises(openai.RateLimitError):
        ToolVerifyPipeline(llm, FakeRetriever([[chunk("BLDS2015_Dieu468_Khoan1")]]), store).run(make_case())


def test_build_pipeline_b3_requires_store(tmp_path):
    with pytest.raises(ValueError, match="store"):
        build_pipeline("b3", make_llm(tmp_path), FakeRetriever())


def test_b3_invalid_draft_json_is_error_without_refine(tmp_path, store):
    a = pipeline(make_llm(tmp_path, answer=["x", "y"]), store).run(make_case())
    assert a.error == "invalid_json" and a.trace["rounds"] == [] and a.llm_requests == 2


def test_b3_seen_articles_include_retrieved_then_cited(tmp_path, store):
    cited = {**ANSWER_OK, "claims": [{"text": "t", "citations": ["LTM2005_Dieu306", "BLDS2015_Dieu9999"]}]}
    ok = {"claims": [{"index": 0, "label": "supported", "quote": "Bên bị vi phạm có quyền yêu cầu tiền lãi", "source": "LTM2005_Dieu306"}]}
    llm = make_llm(tmp_path, answer=[cited], verify=[ok, GOOD], fix=[ANSWER_OK])
    a = pipeline(llm, store).run(make_case())
    assert a.seen_articles == ("BLDS2015_Dieu468", "LTM2005_Dieu306")


def test_b3_bracketed_citation_passes_check_and_reaches_nli(tmp_path, store):
    llm = make_llm(tmp_path, answer=[ANSWER_OK_BRACKETED], verify=[GOOD] * 3, fix=[ANSWER_OK_BRACKETED] * 2)
    a = pipeline(llm, store).run(make_case())
    assert a.trace["rounds"][0]["citation_issues"] == [] and a.llm_requests == 2
    verify_user = next(m for role, m in llm.client.seen if role == "verify")[1]["content"]
    assert "[BLDS2015_Dieu468] Bộ luật Dân sự 2015" in verify_user
    assert a.claims[0]["citations"] == ["BLDS2015_Dieu468"] and "[[" not in render(a)
    raw = replace(a, claims=tuple(ANSWER_OK_BRACKETED["claims"]))
    assert cited_ids(render(a)) == cited_ids(render(raw)) == ["BLDS2015_Dieu468"]


def test_b3_rate_limit_during_fix_propagates(tmp_path, store):
    llm = make_llm(tmp_path, answer=[ANSWER_OK], verify=[BAD], fix=[RAISE_RATE_LIMIT])
    with pytest.raises(openai.RateLimitError):
        pipeline(llm, store).run(make_case())
