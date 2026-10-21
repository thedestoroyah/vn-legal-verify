"""Dữ liệu giả dùng chung cho test."""
from dataclasses import replace

from legal_verify.cases import Case

_VALID_CASE = Case(
    id="c1", domain="dan_su", group="single_hop", question="Lãi suất vay tối đa là bao nhiêu?",
    facts=("A vay B 100 triệu đồng.",), event_date="2023-03-01", gold_citations=("BLDS2015_Dieu468",),
    acceptable_conclusion="Không quá 20%/năm.", requires_abstention=False, source="authored",
)


def make_case(**overrides):
    """Tạo Case hợp lệ (single_hop, dan_su); overrides ghi đè từng trường."""
    return replace(_VALID_CASE, **overrides)
