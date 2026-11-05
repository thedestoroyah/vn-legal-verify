import pytest
from fakes import ANSWER_OK, FakeRetriever, chunk, make_case, make_llm

from legal_verify.pipelines.common import SeenArticles, TracingLLM, canonical_query, search_laws
from legal_verify.prompts import ROLES


def test_canonical_query_matches_b1_query():
    assert canonical_query(make_case(question="Q?", facts=("a", "b"))) == "Q? a b"


def test_search_laws_filters_by_law_and_keeps_rank():
    r = FakeRetriever([[chunk("BLDS2015_Dieu1"), chunk("LTM2005_Dieu2"), chunk("LTM2005_Dieu3")]])
    got = search_laws(r, "q", 1, "2024-01-01", frozenset({"LTM2005"}))
    assert [c["chunk_id"] for c in got] == ["LTM2005_Dieu2"] and r.searches == [("q", 50, "2024-01-01")]


def test_search_laws_without_filter_uses_k():
    r = FakeRetriever([[chunk("BLDS2015_Dieu1")]])
    assert len(search_laws(r, "q", 3, None)) == 1 and r.searches == [("q", 3, None)]


def test_tracing_llm_records_calls_and_forwards_counters(tmp_path):
    llm = make_llm(tmp_path, answer=[ANSWER_OK, "không phải json", "vẫn không"])
    t = TracingLLM(llm)
    t.chat_json([{"role": "system", "content": ROLES["answer"]}, {"role": "user", "content": "x"}])
    with pytest.raises(ValueError):
        t.chat_json([{"role": "system", "content": ROLES["answer"]}, {"role": "user", "content": "y"}])
    assert [c["reply"] is None for c in t.log] == [False, True] and t.requests == llm.requests == 3


def test_seen_articles_dedupes_by_article_in_first_seen_order(store):
    s = SeenArticles()
    s.add_chunks([chunk("BLDS2015_Dieu468_Khoan1"), chunk("BLDS2015_Dieu468_Khoan2")])
    s.add_ids(["LTM2005_Dieu306", "BLDS2015_Dieu9999", "BLDS2015_Dieu468"], store)
    assert s.keys() == ("BLDS2015_Dieu468", "LTM2005_Dieu306")
