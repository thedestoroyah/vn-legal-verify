from legal_verify.drift import changes, signature


def test_signature_ignores_clause_level_and_wording():
    a = signature([{"text": "x", "citations": ["BLDS2015_Dieu468_Khoan1"]}], False)
    b = signature([{"text": "y", "citations": ["BLDS2015_Dieu468"]}], False)
    assert a == b == (False, frozenset({"BLDS2015_Dieu468"}))


def test_changes_counts_abstention_and_citation_differences_on_shared_cases():
    a = {"c1": signature([], True), "c2": signature([{"text": "x", "citations": ["LTM2005_Dieu301"]}], False), "c3": signature([], True)}
    b = {"c1": signature([], False), "c2": signature([{"text": "x", "citations": ["LTM2005_Dieu300"]}], False)}
    assert changes(a, b) == 2 and changes(a, a) == 0
