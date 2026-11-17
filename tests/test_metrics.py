import pytest

from fakes import NO_CIT, OK_CIT, V, make_answer, make_case, score_row
from legal_verify.scoring.metrics import (
    abstention_outcome, aggregate, citation_scores, classify_error, retrieval_scores)

GOLD = ("BLDS2015_Dieu468", "BLDS2015_Dieu357")


def test_citation_scores_fabricated_and_prose(store):
    t = "Lãi tối đa [BLDS2015_Dieu468_Khoan1] theo Điều 357 BLDS và [BLDS2015_Dieu999]"
    c = citation_scores(t, GOLD, store)
    assert c["fabricated"] == ["BLDS2015_Dieu999"] and c["precision"] == 0.5 and c["recall"] == 0.5
    assert c["cited"] == ["BLDS2015_Dieu468", "BLDS2015_Dieu999"]


def test_citation_scores_edge_cases(store):
    none = citation_scores("không trích gì", GOLD, store)
    assert (none["cited"], none["precision"], none["recall"]) == ([], None, 0.0)
    dup = citation_scores("[BLDS2015_Dieu468_Khoan1] [BLDS2015_Dieu468_Khoan2]", GOLD, store)
    assert dup["cited"] == ["BLDS2015_Dieu468"] and dup["precision"] == 1.0 and dup["recall"] == 0.5
    assert citation_scores("[BLDS2015_Dieu468]", (), store)["recall"] is None


def test_retrieval_scores():
    ranked = ("BLDS2015_Dieu468", "LTM2005_Dieu306", "BLDS2015_Dieu357")
    assert retrieval_scores(ranked, GOLD, 2) == (0.5, 0.5)
    assert retrieval_scores(ranked, GOLD, 5) == (1.0, 2 / 3)
    assert retrieval_scores((), GOLD, 5) == (None, None)
    assert retrieval_scores(ranked, (), 5) == (None, None)
    with pytest.raises(ValueError):
        retrieval_scores(ranked, GOLD, 0)


def test_abstention_outcome():
    ins, ok = make_case(group="insufficient", requires_abstention=True), make_case()
    assert abstention_outcome(ins, make_answer(abstained=True)) == "correct_abstain"
    assert abstention_outcome(ins, make_answer()) == "false_accept"
    assert abstention_outcome(ok, make_answer(abstained=True)) == "false_abstain"
    assert abstention_outcome(ok, make_answer()) == "answered"
    assert abstention_outcome(ok, make_answer(error="invalid_json")) == "answered"


def test_classify_error_abstention_cases():
    ins = make_case(group="insufficient", requires_abstention=True)
    assert classify_error(ins, make_answer(abstained=True), NO_CIT, (), None) is None
    assert classify_error(ins, make_answer(abstained=False), NO_CIT, (), None) == "E5"
    assert classify_error(make_case(), make_answer(abstained=True), NO_CIT, (), None) is None


def test_classify_error_order():
    conflict = make_case(group="conflict", domain="thuong_mai")
    assert classify_error(conflict, make_answer(), {**OK_CIT, "fabricated": ["X_Dieu1"]}, (), False) == "E1"
    assert classify_error(conflict, make_answer(), OK_CIT, (), False) == "E4"
    assert classify_error(make_case(), make_answer(), OK_CIT, (), False) == "E3"
    assert classify_error(make_case(), make_answer(), {**OK_CIT, "recall": 0.0}, (), False) == "OTHER"
    assert classify_error(make_case(), make_answer(), OK_CIT, (), True) is None
    assert classify_error(make_case(), make_answer(), OK_CIT, (), None) is None


def test_classify_error_answer_error_is_other():
    conflict = make_case(group="conflict", domain="thuong_mai")
    bad = make_answer(claims=(), conclusion="", error="invalid_json")
    assert classify_error(conflict, bad, OK_CIT, (), False) == "OTHER"  # không phải E4: chưa hề có lập luận để đánh giá
    assert classify_error(conflict, bad, {**OK_CIT, "fabricated": ["X_Dieu1"]}, (), False) == "OTHER"
    assert classify_error(make_case(group="insufficient", requires_abstention=True), bad, NO_CIT, (), None) == "E5"


def test_classify_error_e2_beats_e4_and_requires_unsupported_off_gold():
    conflict = make_case(group="conflict", domain="thuong_mai")
    off = V("not_enough", ("LTM2005_Dieu306",))
    assert classify_error(conflict, make_answer(), OK_CIT, (off,), False) == "E2"
    assert classify_error(conflict, make_answer(), OK_CIT, (V("supported", ("LTM2005_Dieu306",)),), False) == "E4"
    assert classify_error(conflict, make_answer(), OK_CIT, (V("not_enough", ("BLDS2015_Dieu468_Khoan1",)),), False) == "E4"
    assert classify_error(conflict, make_answer(), OK_CIT, (V("not_enough"),), False) == "E4"


def test_error_answer_counts_as_wrong():
    rows = [score_row(answered=True, reasoning_correct=False, error="invalid_json")]
    s = aggregate(rows)
    assert s["coverage"] == 1.0 and s["reasoning_accuracy"] == 0.0


def test_aggregate_far_frr():
    rows = [score_row(requires_abstention=True, answered=True), score_row(requires_abstention=True, answered=False),
            score_row(answered=False), score_row(answered=True, reasoning_correct=True)]
    s = aggregate(rows)
    assert (s["far"], s["frr"], s["coverage"], s["selective_accuracy"]) == (0.5, 0.5, 0.5, 0.5)
    assert s["reasoning_accuracy"] == 0.5 and s["n"] == 4


def test_aggregate_judge_failures_excluded():
    rows = [score_row(), score_row(reasoning_correct=None, judge_error="timeout"),
            score_row(reasoning_correct=False)]
    s = aggregate(rows)
    assert s["judge_failures"] == 1
    assert s["reasoning_accuracy"] == 0.5 and s["selective_accuracy"] == 0.5 and s["coverage"] == 1.0


def test_aggregate_means_over_answered_and_errors():
    rows = [score_row(citation={**OK_CIT, "precision": None, "recall": 0.5}, f_claim=0.8, error_type="E3",
                      retrieval_recall=None),
            score_row(citation={**OK_CIT, "precision": 0.5}, f_claim=None, seen_articles=3, llm_requests=3),
            score_row(answered=False, citation=None, retrieval_precision=0.0, f_claim=0.1)]
    s = aggregate(rows)
    assert s["citation_precision"] == 0.5 and s["citation_recall"] == 0.75 and s["f_claim"] == 0.8
    assert s["retrieval_recall"] == 1.0 and s["retrieval_precision"] == 2 / 3
    assert s["mean_seen_articles"] == 5 / 3 and s["mean_llm_requests"] == 5 / 3
    assert s["errors"] == {"E1": 0, "E2": 0, "E3": 1, "E4": 0, "E5": 0, "OTHER": 0}


def test_aggregate_empty_denominators_are_none():
    s = aggregate([score_row(answered=False)])
    assert s["far"] is None and s["selective_accuracy"] is None and s["citation_precision"] is None
    assert s["frr"] == 1.0 and aggregate([])["coverage"] is None


def test_retrieval_means_include_abstained_rows():
    rows = [score_row(), score_row(answered=False, retrieval_recall=0.0, retrieval_precision=0.0)]
    s = aggregate(rows)
    assert s["retrieval_recall"] == 0.5 and s["retrieval_precision"] == 0.5


def test_citation_and_fclaim_means_exclude_must_abstain_rows():
    rows = [score_row(f_claim=0.8),
            score_row(requires_abstention=True, answered=True, citation={**NO_CIT, "precision": 0.0}, f_claim=0.0)]
    s = aggregate(rows)
    assert (s["citation_precision"], s["citation_recall"], s["f_claim"]) == (1.0, 1.0, 0.8)


def test_answered_must_abstain_with_none_judgement_is_wrong_in_selective():
    rows = [score_row(), score_row(requires_abstention=True, answered=True, reasoning_correct=None)]
    assert aggregate(rows)["selective_accuracy"] == 0.5


def test_citation_precision_counts_acceptable_but_recall_does_not(store):
    text = "[BLDS2015_Dieu468] [LTM2005_Dieu306]"
    plain = citation_scores(text, ("BLDS2015_Dieu468",), store)
    widened = citation_scores(text, ("BLDS2015_Dieu468",), store, acceptable=("LTM2005_Dieu306_Khoan1",))
    assert (plain["precision"], plain["recall"]) == (0.5, 1.0)
    assert (widened["precision"], widened["recall"]) == (1.0, 1.0)
    assert citation_scores("[LTM2005_Dieu306]", ("BLDS2015_Dieu468",), store, acceptable=("LTM2005_Dieu306",))["recall"] == 0.0


def test_classify_error_citing_acceptable_article_is_not_e2():
    conflict = make_case(group="conflict", domain="thuong_mai", gold_citations=("LTM2005_Dieu306",),
                         acceptable_citations=("BLDS2015_Dieu357",))
    verdict = V("not_enough", ("BLDS2015_Dieu357",))
    assert classify_error(conflict, make_answer(), OK_CIT, (verdict,), False) == "E4"


def test_classify_error_facts_pseudo_citation_is_not_e2():
    # giám khảo hay ghi "facts" vào citations của mệnh đề lấy từ dữ kiện; đó không phải Điều dẫn sai
    case = make_case(gold_citations=("BLDS2015_Dieu468",))
    verdict = V("not_enough", ("facts",))
    assert classify_error(case, make_answer(), OK_CIT, (verdict,), True) is None
    assert classify_error(case, make_answer(), OK_CIT, (verdict,), False) == "E3"
    assert classify_error(case, make_answer(), OK_CIT, (V("not_enough", ("facts", "LTM2005_Dieu306")),), True) == "E2"
