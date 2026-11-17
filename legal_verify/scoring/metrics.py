"""Chỉ số bằng code: trích dẫn, truy xuất, từ chối, phân loại lỗi E1-E5 và tổng hợp (không I/O)."""
from legal_verify.qa_bridge import article_key, cited_ids, mean, recall_at

ERROR_TYPES = ("E1", "E2", "E3", "E4", "E5", "OTHER")


def citation_scores(answer_text, gold, store, acceptable=()):
    """Chấm trích dẫn của văn bản đã render ở cấp Điều.

    Args:
        answer_text: kết quả `render(answer)`; chỉ mã trong ngoặc vuông được tính là trích dẫn.
        gold: các mã gold (cấp Khoản hoặc Điều); so sánh bằng `article_key`.
        store: ArticleStore, dùng `exists` để nhận ra mã bịa.
        acceptable: mã được phép trích thêm; tính là trích đúng cho Precision, không tính vào Recall.

    Returns:
        {"cited": khóa Điều không trùng (kể cả mã bịa), "fabricated": mã đúng như đã viết mà kho không có,
        "precision": None nếu không trích gì, "recall": None nếu gold rỗng}.
    """
    ids = cited_ids(answer_text)
    cited = list(dict.fromkeys(article_key(i) for i in ids))
    gold_keys = {article_key(g) for g in gold}
    allowed = gold_keys | {article_key(a) for a in acceptable}
    return {"cited": cited, "fabricated": [i for i in ids if not store.exists(i)],
            "precision": len(set(cited) & allowed) / len(cited) if cited else None,
            "recall": len(set(cited) & gold_keys) / len(gold_keys) if gold_keys else None}


def retrieval_scores(first_retrieval, gold, k):
    """(Recall@k, Precision@k) cấp Điều của lượt truy xuất đầu; (None, None) nếu không truy xuất hoặc gold rỗng.

    Raises:
        ValueError: k <= 0.
    """
    if k <= 0:
        raise ValueError(f"k phải dương, nhận {k}")
    gold_keys = {article_key(g) for g in gold}
    if not first_retrieval or not gold_keys:
        return None, None
    top = [article_key(c) for c in first_retrieval]
    return recall_at(top, gold_keys, k), sum(a in gold_keys for a in top[:k]) / len(top[:k])


def abstention_outcome(case, answer):
    """Trả "correct_abstain" | "false_accept" | "false_abstain" | "answered"; câu trả lời có `error` vẫn là đã trả lời."""
    if case.requires_abstention:
        return "correct_abstain" if answer.abstained else "false_accept"
    return "false_abstain" if answer.abstained else "answered"


def classify_error(case, answer, cit, verdicts, reasoning_correct):
    """Gán một mã lỗi theo thứ tự ưu tiên E5, (bỏ qua nếu từ chối), OTHER nếu `answer.error`, E1, E2, E4, E3, OTHER; None nếu không lỗi.

    Args:
        cit: dict từ `citation_scores`.
        verdicts: các verdict có `.citations` (tuple mã) và `.label`; E2 chỉ xét sau E1 nên mã đều tồn tại.
        reasoning_correct: True/False/None (None = chưa chấm được).

    Returns:
        "E1".."E5", "OTHER" hoặc None.
    """
    if case.requires_abstention:
        return None if answer.abstained else "E5"
    if answer.abstained:  # từ chối ca trả lời được: tính vào FRR, không phải lỗi E
        return None
    if answer.error:  # đầu ra hỏng (vd invalid_json) chưa có lập luận hay trích dẫn nào để quy E1-E4
        return "OTHER"
    if cit["fabricated"]:
        return "E1"
    allowed = {article_key(g) for g in case.gold_citations + case.acceptable_citations}
    # "facts" là nguồn dữ kiện giám khảo tự ghi, không phải Điều được trích nên không tính dẫn sai
    if any(v.label != "supported" and any(c != "facts" and article_key(c) not in allowed for c in v.citations)
           for v in verdicts):
        return "E2"
    if reasoning_correct is False:
        if case.group == "conflict":
            return "E4"
        return "E3" if (cit["recall"] or 0) > 0 else "OTHER"
    return None


def _ratio(num, den):
    return num / den if den else None


def aggregate(rows):
    """Tổng hợp các dòng scores.jsonl của một cấu hình thành bảng chỉ số luận văn.

    Ca trả lời được: đúng khi đã trả lời và `reasoning_correct is True` (từ chối = sai). Ca đã trả lời mà giám khảo
    hỏng (`reasoning_correct is None`) bị loại khỏi cả tử và mẫu của reasoning_accuracy/selective_accuracy và đếm vào
    `judge_failures`. Ca phải từ chối mà đã trả lời tính sai ở selective_accuracy. Mẫu số bằng 0 cho None.

    Mẫu số của các giá trị trung bình: citation_precision/recall và f_claim chỉ lấy ca đã trả lời VÀ trả lời được
    (ca phải từ chối đo bằng FAR/E5); retrieval_recall/precision lấy mọi ca (từ chối không làm lệch Tầng 1);
    mean_seen_articles/mean_llm_requests lấy mọi ca. Giá trị None bị bỏ qua.
    """
    answered = [r for r in rows if r["answered"]]
    must_abstain = [r for r in rows if r["requires_abstention"]]
    answerable = [r for r in rows if not r["requires_abstention"]]
    judged = [r for r in answerable if not (r["answered"] and r["reasoning_correct"] is None)]
    correct = [r for r in judged if r["answered"] and r["reasoning_correct"] is True]
    answered_answerable = [r for r in answered if not r["requires_abstention"]]
    judged_answered = [r for r in answered if r["requires_abstention"] or r["reasoning_correct"] is not None]
    return {
        "n": len(rows),
        "coverage": _ratio(len(answered), len(rows)),
        "far": _ratio(sum(r["answered"] for r in must_abstain), len(must_abstain)),
        "frr": _ratio(sum(not r["answered"] for r in answerable), len(answerable)),
        "selective_accuracy": _ratio(len(correct), len(judged_answered)),
        "reasoning_accuracy": _ratio(len(correct), len(judged)),
        "citation_precision": mean(r["citation"]["precision"] for r in answered_answerable if r["citation"]),
        "citation_recall": mean(r["citation"]["recall"] for r in answered_answerable if r["citation"]),
        "f_claim": mean(r["f_claim"] for r in answered_answerable),
        "retrieval_recall": mean(r["retrieval_recall"] for r in rows),
        "retrieval_precision": mean(r["retrieval_precision"] for r in rows),
        "mean_seen_articles": mean(r["seen_articles"] for r in rows),
        "mean_llm_requests": mean(r["llm_requests"] for r in rows),
        "errors": {e: sum(r["error_type"] == e for r in rows) for e in ERROR_TYPES},
        "judge_failures": sum(bool(r["judge_error"]) for r in rows),
    }
