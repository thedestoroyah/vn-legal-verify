import pytest

from fakes import ANSWER_OK, FakeRetriever, chunk, make_case, make_llm
from legal_verify.pipelines.registry import build_pipeline
from legal_verify.pipelines.b1_rag import NaiveRagPipeline
from legal_verify.prompts import BASE_RULES, ROLES


def test_b1_passes_date_and_k_and_records_ranking(tmp_path):
    r = FakeRetriever([[chunk("BLDS2015_Dieu468_Khoan1"), chunk("BLDS2015_Dieu357")]])
    llm = make_llm(tmp_path, answer=[ANSWER_OK])
    a = NaiveRagPipeline(llm, r, k=3).run(make_case(event_date="2023-03-01"))
    assert r.searches[0][1:] == (3, "2023-03-01")
    assert r.searches[0][0] == "Lãi suất vay tối đa là bao nhiêu? A vay B 100 triệu đồng."
    assert a.config == "b1" and a.llm_requests == 1 and a.error is None
    assert a.first_retrieval == a.seen_articles == ("BLDS2015_Dieu468", "BLDS2015_Dieu357")
    assert a.trace == {"retrieved": ["BLDS2015_Dieu468_Khoan1", "BLDS2015_Dieu357"]}
    assert "[BLDS2015_Dieu468_Khoan1]" in llm.client.seen[0][1][-1]["content"]


def test_b1_system_prompt_is_b0_prompt_without_no_reference_sentence(tmp_path):
    llm = make_llm(tmp_path, answer=[ANSWER_OK])
    NaiveRagPipeline(llm, FakeRetriever([[chunk("BLDS2015_Dieu468")]])).run(make_case())
    system = llm.client.seen[0][1][0]["content"]
    assert system.startswith(ROLES["answer"]) and BASE_RULES in system
    assert "Không có văn bản tham chiếu" not in system


def test_b1_records_invalid_json(tmp_path):
    llm = make_llm(tmp_path, answer=["hỏng", "vẫn hỏng"])
    a = NaiveRagPipeline(llm, FakeRetriever([[chunk("BLDS2015_Dieu468")]])).run(make_case())
    assert a.error == "invalid_json" and a.llm_requests == 2 and a.first_retrieval == ("BLDS2015_Dieu468",)


def test_build_pipeline_passes_retriever_and_k(tmp_path):
    r = FakeRetriever()
    p = build_pipeline("b1", make_llm(tmp_path), r, k=7)
    assert isinstance(p, NaiveRagPipeline) and p.retriever is r and p.k == 7
    assert build_pipeline("b1plus", make_llm(tmp_path), r).name == "b1plus"


@pytest.mark.parametrize("name", ["b1", "b1plus"])
def test_build_pipeline_requires_retriever(tmp_path, name):
    with pytest.raises(ValueError):
        build_pipeline(name, make_llm(tmp_path))
