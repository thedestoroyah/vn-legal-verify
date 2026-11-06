from fakes import make_case, make_llm
from legal_verify.verify import (CitationIssue, ClaimCheck, Conflict, check_citations, internal_f_claim,
                                 issue_lines, verify_claims)


def test_check_citations_flags_missing_and_out_of_force(store):
    claims = ({"text": "a", "citations": ["BLDS2015_Dieu468", "BLDS2015_Dieu9999"]},
              {"text": "b", "citations": ["BLDS2015_Dieu357"]})
    issues = check_citations(claims, store, "2016-06-01")
    assert [(i.claim_index, i.citation) for i in issues] == [(0, "BLDS2015_Dieu468"), (0, "BLDS2015_Dieu9999"), (1, "BLDS2015_Dieu357")]
    assert "hiệu lực" in issues[0].problem and "không tồn tại" in issues[1].problem
    assert check_citations(claims[1:], store, "2024-01-01") == ()
    assert "không tồn tại" in check_citations(({"text": "c", "citations": ["XYZ2000_Dieu1"]},), store, "2024-01-01")[0].problem


def test_verify_claims_checks_quotes_against_store_and_facts(tmp_path, store):
    case = make_case(facts=("A vay B 100 triệu đồng.",))
    claims = ({"text": "Lãi tối đa 20%/năm", "citations": ["BLDS2015_Dieu468"]},
              {"text": "A vay 100 triệu", "citations": []},
              {"text": "bịa", "citations": ["BLDS2015_Dieu468"]})
    reply = {"claims": [{"index": 0, "label": "supported", "quote": "không được vượt quá 20%/năm", "source": "BLDS2015_Dieu468"},
                        {"index": 1, "label": "supported", "quote": "A vay B 100 triệu đồng", "source": "facts"},
                        {"index": 2, "label": "supported", "quote": "câu không có trong Điều", "source": "BLDS2015_Dieu468"}]}
    checks = verify_claims(make_llm(tmp_path, verify=[reply]), case, claims, store)
    assert [c.label for c in checks] == ["supported", "supported", "not_enough"] and internal_f_claim(checks) == 2 / 3


def test_verify_claims_missing_index_and_invalid_json_degrade(tmp_path, store):
    claims = ({"text": "a", "citations": ["BLDS2015_Dieu468"]}, {"text": "b", "citations": []})
    one = {"claims": [{"index": 0, "label": "supported", "quote": "không được vượt quá 20%/năm", "source": "BLDS2015_Dieu468"}]}
    partial = verify_claims(make_llm(tmp_path, verify=[one]), make_case(), claims, store)
    broken = verify_claims(make_llm(tmp_path / "b", verify=["x", "y"]), make_case(), claims, store)
    assert [c.label for c in partial] == ["supported", "not_enough"] and [c.label for c in broken] == ["not_enough"] * 2


def test_verify_claims_sends_only_existing_cited_articles(tmp_path, store):
    llm = make_llm(tmp_path, verify=[{"claims": []}])
    verify_claims(llm, make_case(), ({"text": "a", "citations": ["LTM2005_Dieu306", "BLDS2015_Dieu9999"]},), store)
    user = llm.client.seen[0][1][1]["content"]
    assert "[LTM2005_Dieu306]" in user and "Dieu9999]" not in user


def test_verify_claims_without_claims_makes_no_call(tmp_path, store):
    llm = make_llm(tmp_path)
    assert verify_claims(llm, make_case(), (), store) == () and llm.requests == 0 and internal_f_claim(()) == 0.0


def test_verify_claims_withholds_out_of_force_article(tmp_path, store):
    quote = "không được vượt quá 20%/năm"
    reply = {"claims": [{"index": 0, "label": "supported", "quote": quote, "source": "BLDS2015_Dieu468"}]}
    llm = make_llm(tmp_path, verify=[reply])
    checks = verify_claims(llm, make_case(event_date="2016-06-01"), ({"text": "a", "citations": ["BLDS2015_Dieu468"]},), store)
    assert "[BLDS2015_Dieu468]" not in llm.client.seen[0][1][1]["content"]
    assert (checks[0].label, checks[0].quote_ok) == ("not_enough", False)


def test_verify_claims_tolerates_malformed_entries_and_numbers_from_zero(tmp_path, store):
    claims = ({"text": "a", "citations": ["BLDS2015_Dieu468"]}, {"text": "b", "citations": []})
    good = {"index": 0, "label": "supported", "quote": "không được vượt quá 20%/năm", "source": "BLDS2015_Dieu468"}
    reply = {"claims": ["x", {"index": "1", "label": "supported"}, {"index": 5, "label": "supported"},
                        {"index": 1, "label": "lạ", "quote": 3, "source": None}, good, {**good, "label": "contradicted"}]}
    llm = make_llm(tmp_path, verify=[reply])
    checks = verify_claims(llm, make_case(), claims, store)
    assert [c.label for c in checks] == ["supported", "not_enough"] and checks[1].quote == ""
    assert "0. a" in llm.client.seen[0][1][1]["content"]


def test_issue_lines_cover_all_issue_kinds():
    claims = ({"text": "a", "citations": []}, {"text": "b", "citations": []})
    lines = issue_lines(claims, (CitationIssue(0, "X_Dieu1", "không tồn tại"),),
                        (ClaimCheck(0, "supported", "q", "facts", True), ClaimCheck(1, "contradicted", "q", "facts", True)),
                        (Conflict(1, "LTM2005_Dieu306", "luật riêng"),))
    assert len(lines) == 3 and "X_Dieu1" in lines[0] and "contradicted" in lines[1] and "LTM2005_Dieu306" in lines[2]


def test_verify_claims_min_quote_chars_downgrades_short_quote(monkeypatch, tmp_path, store):
    from legal_verify.scoring import judge
    claims = ({"text": "a", "citations": ["BLDS2015_Dieu468"]},)
    reply = {"claims": [{"index": 0, "label": "supported", "quote": "20%/năm", "source": "BLDS2015_Dieu468"}]}
    assert verify_claims(make_llm(tmp_path / "a", verify=[reply]), make_case(), claims, store)[0].label == "supported"
    monkeypatch.setattr(judge, "MIN_QUOTE_CHARS", 10)
    got = verify_claims(make_llm(tmp_path / "b", verify=[reply]), make_case(), claims, store)[0]
    assert (got.label, got.quote_ok) == ("not_enough", False)


def test_verify_claims_normalizes_bracketed_source(tmp_path, store):
    case = make_case(facts=("A vay B 100 triệu đồng.",))
    claims = ({"text": "a", "citations": ["BLDS2015_Dieu468"]}, {"text": "b", "citations": []})
    reply = {"claims": [{"index": 0, "label": "supported", "quote": "không được vượt quá 20%/năm", "source": "[BLDS2015_Dieu468]"},
                        {"index": 1, "label": "supported", "quote": "A vay B 100 triệu đồng", "source": "[facts]"}]}
    checks = verify_claims(make_llm(tmp_path, verify=[reply]), case, claims, store)
    assert [(c.label, c.source) for c in checks] == [("supported", "BLDS2015_Dieu468"), ("supported", "facts")]


def test_quote_only_counts_when_source_is_a_usable_citation_of_the_same_claim(tmp_path, store):
    claims = ({"text": "A", "citations": ["BLDS2015_Dieu9999"]}, {"text": "B", "citations": ["BLDS2015_Dieu468"]})
    quote = "không được vượt quá 20%/năm"
    reply = {"claims": [{"index": i, "label": "supported", "quote": quote, "source": "BLDS2015_Dieu468"} for i in (0, 1)]}
    checks = verify_claims(make_llm(tmp_path, verify=[reply]), make_case(), claims, store)
    assert [(c.label, c.quote_ok) for c in checks] == [("not_enough", False), ("supported", True)]


def test_quote_bad_clause_code_does_not_make_sibling_article_usable(tmp_path, store):
    # mã Khoản không tồn tại của Điều 468 không biến Điều đó thành căn cứ dùng được của mệnh đề A
    claims = ({"text": "A", "citations": ["BLDS2015_Dieu468_Khoan99"]}, {"text": "B", "citations": ["BLDS2015_Dieu468"]})
    reply = {"claims": [{"index": 0, "label": "supported", "quote": "không được vượt quá 20%/năm", "source": "BLDS2015_Dieu468"}]}
    checks = verify_claims(make_llm(tmp_path, verify=[reply]), make_case(), claims, store)
    assert checks[0].label == "not_enough"


def test_claim_with_clause_citation_accepts_quote_from_article_source(tmp_path, store):
    claims = ({"text": "A", "citations": ["BLDS2015_Dieu468_Khoan1"]},)
    reply = {"claims": [{"index": 0, "label": "supported", "quote": "phần vượt không có hiệu lực", "source": "BLDS2015_Dieu468_Khoan2"}]}
    assert verify_claims(make_llm(tmp_path, verify=[reply]), make_case(), claims, store)[0].label == "supported"


def test_facts_source_needs_no_citation(tmp_path, store):
    reply = {"claims": [{"index": 0, "label": "supported", "quote": "A vay B 100 triệu đồng", "source": "facts"}]}
    claims = ({"text": "A", "citations": ["BLDS2015_Dieu9999"]},)
    assert verify_claims(make_llm(tmp_path, verify=[reply]), make_case(), claims, store)[0].label == "supported"


REJECTED = "câu trích không được chấp nhận làm bằng chứng cho mệnh đề này"


def test_issue_lines_distinguish_rejected_quote_from_model_not_enough():
    claims = tuple({"text": t, "citations": ["BLDS2015_Dieu468"]} for t in "abcdef")
    lines = issue_lines(claims, (), (ClaimCheck(0, "not_enough", "sai", "BLDS2015_Dieu468", False),
                                     ClaimCheck(1, "not_enough", "", "", False),
                                     ClaimCheck(2, "not_enough", "đúng", "BLDS2015_Dieu468", True),
                                     ClaimCheck(3, "not_enough", "lấy nhầm", "LTM2005_Dieu306", False),
                                     ClaimCheck(4, "not_enough", "không nguồn", "", False),
                                     ClaimCheck(5, "not_enough", "sai", "facts", False)))
    assert REJECTED in lines[0] and "nhãn not_enough" not in lines[0] and "sai" in lines[0]
    assert "nhãn not_enough" in lines[1] and "nhãn not_enough" in lines[2]
    assert "LTM2005_Dieu306 không thuộc các Điều mà mệnh đề đã trích" in lines[3]
    assert "thiếu nguồn" in lines[4] and "không thuộc" not in lines[4] and "không nguồn" in lines[4]
    assert REJECTED in lines[5]
    assert not [l for l in lines if "không khớp nguyên văn" in l]


def test_issue_lines_do_not_call_true_quote_of_unusable_citation_a_mismatch(tmp_path, store):
    claims = ({"text": "a", "citations": ["BLDS2015_Dieu468"]},)
    reply = {"claims": [{"index": 0, "label": "supported", "quote": "không được vượt quá 20%/năm", "source": "BLDS2015_Dieu468"}]}
    checks = verify_claims(make_llm(tmp_path, verify=[reply]), make_case(event_date="2016-06-01"), claims, store)
    line = issue_lines(claims, (), checks)[0]
    assert REJECTED in line and "không khớp nguyên văn" not in line


def test_verify_rules_separate_rule_statements_from_application():
    from legal_verify.prompts import VERIFY_RULES
    for phrase in ("Mệnh đề nêu quy định", "Mệnh đề áp dụng luật vào tình huống", "mọi điều kiện áp dụng"):
        assert phrase in VERIFY_RULES
