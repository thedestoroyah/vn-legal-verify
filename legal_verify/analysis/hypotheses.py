"""Các phép thử H1–H4 đăng ký trước (docs/plans/2026-11-17-plan3-analysis.md) và quy tắc kết luận.

Sửa danh sách PLANNED sau khi đã thấy kết quả tập khoá thì phải khai trong khoá luận.
"""
from dataclasses import dataclass

from legal_verify.analysis.outcomes import METRICS, REFERRAL_PAIRS, cluster_of, pair_of
from legal_verify.analysis.stats import ALPHA, COVERAGE_MARGIN, holm, paired_compare


@dataclass(frozen=True)
class PlannedTest:
    """Một phép so sánh A với B; `direction` = +1 nếu kỳ vọng A > B, −1 nếu A < B; `primary` thì vào Holm."""
    id: str
    hypothesis: str
    a: str
    b: str
    metric: str
    subset: str
    direction: int
    primary: bool
    label: str


SUBSETS = {
    "all": lambda c: True,
    "answerable": lambda c: not c.requires_abstention,
    "insufficient": lambda c: c.requires_abstention,
    "conflict": lambda c: c.group == "conflict",
    "multi_hop": lambda c: c.group == "multi_hop",
    "conflict_direct": lambda c: c.group == "conflict" and pair_of(c) not in REFERRAL_PAIRS,
    "conflict_referral": lambda c: c.group == "conflict" and pair_of(c) in REFERRAL_PAIRS,
}

_T = PlannedTest
PLANNED = (
    _T("H1", "H1", "b2", "b1", "ok", "answerable", 1, True, "Tranh luận hơn RAG đơn tác nhân"),
    _T("H1.a", "H1", "b2", "b1", "ok", "multi_hop", 1, False, "Như H1, riêng ca nhiều bước"),
    _T("H1.b", "H1", "b4", "b4_no_debate", "ok", "answerable", 1, False, "B4 có và không có tranh luận"),
    _T("H1.c", "H1", "b4", "b2", "ok", "answerable", 1, False, "Tranh luận kèm kiểm chứng hơn tranh luận đơn thuần"),
    _T("H2", "H2", "b3", "b1plus", "claim_problem", "answerable", -1, True,
       "Kiểm chứng bằng công cụ giảm mệnh đề không căn cứ so với tự phản tỉnh"),
    _T("H2.a", "H2", "b3", "b1plus", "cit_precision", "answerable", 1, False, "Citation Precision"),
    _T("H2.b", "H2", "b4", "b4_no_verify", "claim_problem", "answerable", -1, False, "B4 có và không có kiểm chứng"),
    _T("H3", "H3", "b4", "b4_no_hierarchy", "ok", "conflict", 1, True, "Thứ bậc luật tăng độ đúng ở ca xung đột"),
    _T("H3.a", "H3", "b4", "b2", "ok", "conflict", 1, False, "B4 so với tranh luận đơn thuần ở ca xung đột"),
    _T("H3.b", "H3", "b4", "b4_no_hierarchy", "ok", "conflict_direct", 1, False, "Như H3, cặp đối đầu trực tiếp"),
    _T("H3.c", "H3", "b4", "b4_no_hierarchy", "ok", "conflict_referral", 1, False, "Như H3, cặp dẫn chiếu"),
    _T("H4", "H4", "b4", "b4_no_gate", "answered", "insufficient", -1, True, "Cổng giảm trả lời sai ở ca thiếu căn cứ"),
    _T("H4.cov", "H4", "b4_no_gate", "b4", "answered", "answerable", 1, False,
       f"Độ phủ ca trả lời được giảm dưới {COVERAGE_MARGIN:.2f} (cận trên CI)"),
    _T("H4.a", "H4", "b4", "b2", "answered", "insufficient", -1, False, "B4 so với B2 ở ca thiếu căn cứ"),
    _T("H4.b", "H4", "b4", "b1", "answered", "insufficient", -1, False, "B4 so với B1 ở ca thiếu căn cứ"),
)


def _compare(test, rows, cases_by_id, exclude):
    """Comparison của một phép thử, None nếu thiếu cấu hình hoặc không còn case chung."""
    if test.a not in rows or test.b not in rows:
        return None
    ids = [i for i, c in cases_by_id.items() if SUBSETS[test.subset](c) and i not in exclude]
    metric = METRICS[test.metric]
    values = lambda cfg: {i: metric(rows[cfg][i]) for i in ids if i in rows[cfg]}  # noqa: E731
    return paired_compare(values(test.a), values(test.b), {i: cluster_of(cases_by_id[i]) for i in ids})


def _primary_verdict(test, cmp, p_holm):
    if cmp is None:
        return "thiếu dữ liệu"
    if p_holm >= ALPHA or cmp.wins_a == cmp.wins_b:
        return "chưa đủ bằng chứng"
    return "ủng hộ" if (cmp.wins_a - cmp.wins_b) * test.direction > 0 else "ngược giả thuyết"


def run_tests(rows, cases_by_id, exclude=frozenset()):
    """Chạy mọi phép thử trong PLANNED.

    Args:
        rows: {config: {case_id: dòng chấm}} từ `outcomes.load_rows`; cases_by_id: {case_id: Case} của split;
        exclude: case_id bỏ khỏi mọi phép thử (phân tích độ nhạy).

    Returns:
        list dict theo thứ tự PLANNED, khoá `test`, `cmp` (Comparison | None), `p_holm` (chỉ phép thử chính có cmp),
        `verdict`: phép thử chính "ủng hộ" | "ngược giả thuyết" | "chưa đủ bằng chứng" | "ủng hộ một phần" | "thiếu dữ liệu";
        H4.cov "đạt" | "không đạt"; phép thử phụ khác "thăm dò"; thiếu dữ liệu luôn "thiếu dữ liệu".
    """
    cmps = [_compare(t, rows, cases_by_id, exclude) for t in PLANNED]
    primary = [i for i, t in enumerate(PLANNED) if t.primary]
    # họ phép thử luôn là 4: phép thử chính thiếu dữ liệu góp p = 1 để hiệu chỉnh không phụ thuộc dữ liệu có mặt
    adjusted = dict(zip(primary, holm([cmps[i].p if cmps[i] else 1.0 for i in primary])))
    results = []
    for i, (test, cmp) in enumerate(zip(PLANNED, cmps)):
        p_holm = adjusted[i] if i in adjusted and cmp else None
        if cmp is None:
            verdict = "thiếu dữ liệu"
        elif test.primary:
            verdict = _primary_verdict(test, cmp, p_holm)
        elif test.id == "H4.cov":
            verdict = "đạt" if cmp.ci_high < COVERAGE_MARGIN else "không đạt"
        else:
            verdict = "thăm dò"
        results.append({"test": test, "cmp": cmp, "p_holm": p_holm, "verdict": verdict})
    cov = next(r for r in results if r["test"].id == "H4.cov")
    h4 = next(r for r in results if r["test"].id == "H4")
    if h4["verdict"] == "ủng hộ" and cov["verdict"] != "đạt":
        h4["verdict"] = "ủng hộ một phần"
    return results
