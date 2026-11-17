"""Đọc dòng điểm hiện hành và quy mỗi case về một giá trị số cho từng chỉ số; lập cụm case không độc lập."""
import sys
from pathlib import Path

from legal_verify import score

# Cặp mà luật chuyên ngành dẫn chiếu hoặc để BLDS lấp chỗ trống (HANDOFF 4.1); các cặp khác đối đầu trực tiếp
REFERRAL_PAIRS = frozenset({"T6", "T7", "T8", "L8", "D4", "D5", "D6"})
# Case dễ tranh cãi phải đọc tay trước khi tính lỗi (HANDOFF 4.3); dùng cho phân tích độ nhạy
REVIEW_CASES = ("cf_L1_2", "cf_T4_2", "cf_T1_2", "cf_L4_2", "dn_in_08", "tm_in_06", "tm_in_09", "ld_in_10", "ds_in_08")
_PROBLEM_ERRORS = ("E1", "E2")


def load_rows(tag_dir, configs, cases_by_id):
    """Đọc dòng chấm hiện hành của từng config trong results/<tag>.

    Args:
        tag_dir: thư mục results/<tag>; configs: tên config; cases_by_id: {case_id: Case} của split cần phân tích.

    Returns:
        {config: {case_id: dòng}}; config không có scores.jsonl thì không có khoá (cảnh báo stderr). Dòng theo vân tay
        nhãn cũ và case ngoài split bị bỏ, giống `score._write_summary`.
    """
    labels = score._labels_by_id(cases_by_id)
    rows = {}
    for config in configs:
        path = Path(tag_dir) / config / "scores.jsonl"
        if not path.exists():
            print(f"Cảnh báo: không thấy {path}, bỏ qua config {config}", file=sys.stderr)
            continue
        rows[config] = {r["case_id"]: r for r in score.current_rows(path, labels)}
    return rows


def case_ok(row):
    """1.0 nếu case đúng (từ chối đúng, hoặc trả lời và giám khảo chấm đúng), 0.0 nếu sai; None khi giám khảo hỏng."""
    if row["requires_abstention"]:
        return float(not row["answered"])
    if not row["answered"]:
        return 0.0
    return None if row["reasoning_correct"] is None else float(row["reasoning_correct"] is True)


def answered(row):
    """1.0 nếu cấu hình đã trả lời (không từ chối)."""
    return float(bool(row["answered"]))


def _answered_answerable(row):
    return row["answered"] and not row["requires_abstention"]


def claim_problem(row):
    """1.0 nếu câu trả lời có mệnh đề không được hỗ trợ (F_claim < 1) hoặc lỗi E1/E2; chỉ xét ca trả lời được đã trả lời.

    Returns:
        None khi case không thuộc phạm vi xét, hoặc không có mệnh đề (F_claim None) mà không có E1/E2.
    """
    if not _answered_answerable(row):
        return None
    if row["error_type"] in _PROBLEM_ERRORS:
        return 1.0
    return None if row["f_claim"] is None else float(row["f_claim"] < 1)


def cit_precision(row):
    """Citation Precision của ca trả lời được đã trả lời; None nếu ngoài phạm vi hoặc không có số."""
    if not _answered_answerable(row) or not row.get("citation"):
        return None
    return row["citation"]["precision"]


METRICS = {"ok": case_ok, "answered": answered, "claim_problem": claim_problem, "cit_precision": cit_precision}


def pair_of(case):
    """Mã cặp xung đột (phần giữa của `cf_<cặp>_<n>`), None nếu không phải case xung đột."""
    return case.id.split("_")[1] if case.group == "conflict" else None


def cluster_of(case):
    """Cụm của case: các case cùng cặp xung đột chung một cụm; case xoá dữ kiện đi theo case cha."""
    if case.group == "conflict":
        return f"pair:{pair_of(case)}"
    return case.parent_id or case.id
