from fakes import ANSWER_OK, Q, FakeRetriever, chunk, make_case, make_llm
from legal_verify.pipelines.b1_rag import SYSTEM as B1_SYSTEM
from legal_verify.pipelines.registry import build_pipeline


def _retriever():
    # thứ tự lượt tìm: truy vấn chuẩn (first_retrieval), rồi general, special, critic như tranh luận
    return FakeRetriever([[chunk("BLDS2015_Dieu468")],
                          [chunk("BLDS2015_Dieu468_Khoan1"), chunk("LTM2005_Dieu306")],
                          [chunk("LTM2005_Dieu306")],
                          [chunk("BLDS2015_Dieu357")]])


def test_b1_wide_answers_once_with_b1_prompt_on_union_of_agent_chunks(tmp_path):
    llm = make_llm(tmp_path, query=[Q, Q, Q], answer=[ANSWER_OK])
    a = build_pipeline("b1_wide", llm, _retriever(), k=5).run(make_case())
    assert a.config == "b1_wide" and a.error is None and a.llm_requests == 4
    assert a.claims == tuple(ANSWER_OK["claims"]) and a.conclusion == ANSWER_OK["conclusion"]
    assert a.first_retrieval == ("BLDS2015_Dieu468",)
    assert a.trace["retrieved"] == ["BLDS2015_Dieu468_Khoan1", "LTM2005_Dieu306", "BLDS2015_Dieu357"]
    assert a.seen_articles == ("BLDS2015_Dieu468", "LTM2005_Dieu306", "BLDS2015_Dieu357")
    assert set(a.trace["queries"]) == {"general", "special", "critic"}
    system, user = llm.client.seen[-1][1][0]["content"], llm.client.seen[-1][1][-1]["content"]
    assert system == B1_SYSTEM
    assert all(f"[{c}]" in user for c in a.trace["retrieved"])


def test_b1_wide_records_invalid_json(tmp_path):
    llm = make_llm(tmp_path, query=[Q, Q, Q], answer=["hỏng", "vẫn hỏng"])
    a = build_pipeline("b1_wide", llm, _retriever(), k=5).run(make_case())
    assert a.error == "invalid_json" and a.claims == () and not a.abstained
