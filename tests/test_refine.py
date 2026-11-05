import json

from fakes import ANSWER_ABSTAIN, ANSWER_OK, GOOD, chunk, make_case, make_llm
from legal_verify.pipelines.base import parse_final
from legal_verify.pipelines.common import SeenArticles, TracingLLM
from legal_verify.refine import refine
from legal_verify.verify import Conflict

GOOD_LTM = {"claims": [{"index": 0, "label": "supported", "quote": "Bên bị vi phạm có quyền yêu cầu tiền lãi", "source": "LTM2005_Dieu306"}]}
CHUNKS = [chunk("BLDS2015_Dieu468_Khoan1")]


def test_refine_abstained_draft_with_claims_is_not_verified(tmp_path, store):
    fields = (parse_final(ANSWER_OK)[0], "", True, "thiếu căn cứ")
    llm = TracingLLM(make_llm(tmp_path))
    res = refine(llm, make_case(), fields, CHUNKS, store)
    assert res.rounds == [] and res.revisions == 0 and res.checks == () and res.fields == fields and llm.log == []


def test_refine_conflict_triggers_fix_and_json_rounds(tmp_path, store):
    fix = {**ANSWER_OK, "claims": [{"text": "sửa", "citations": ["LTM2005_Dieu306"]}]}
    llm = TracingLLM(make_llm(tmp_path, verify=[GOOD, GOOD_LTM], fix=[fix]))
    seen = SeenArticles()
    conflict = Conflict(0, "BLDS2015_Dieu357", "luật riêng")
    calls = []

    def hierarchy(claims):
        calls.append(claims)
        return ((conflict,), []) if len(calls) == 1 else ((), [])

    res = refine(llm, make_case(), parse_final(ANSWER_OK), CHUNKS, store, hierarchy=hierarchy, seen=seen)
    fix_user = llm.log[1]["messages"][1]["content"]
    assert res.revisions == 1 and len(res.rounds) == 2 and res.fields[0][0]["text"] == "sửa"
    assert "xung đột với BLDS2015_Dieu357" in fix_user and "Bên chậm trả tiền phải trả lãi." in fix_user
    assert "Lãi suất tối đa là 20%/năm." in fix_user and ANSWER_OK["conclusion"] in fix_user
    assert seen.keys() == ("BLDS2015_Dieu468", "BLDS2015_Dieu357", "LTM2005_Dieu306")
    json.dumps(res.rounds)  # trace phải ghi được xuống JSONL


def test_refine_seen_skips_articles_of_law_not_in_force(tmp_path, store):
    llm = TracingLLM(make_llm(tmp_path, verify=[{"claims": []}]))
    seen = SeenArticles()
    refine(llm, make_case(event_date="2016-06-01"), parse_final(ANSWER_OK), [], store, max_revisions=0, seen=seen)
    assert seen.keys() == ()


def test_fix_system_explains_not_enough_label():
    from legal_verify.refine import FIX_SYSTEM
    for phrase in ("not_enough nghĩa là chưa tìm thấy câu nguyên văn trong Điều đã trích", "sửa mệnh đề cho khớp văn bản",
                   "trích đúng Điều", "Chỉ từ chối khi thật sự thiếu căn cứ hoặc dữ kiện"):
        assert phrase in FIX_SYSTEM


def test_fix_prompt_reports_rejected_quote(tmp_path, store):
    bad = {"claims": [{"index": 0, "label": "supported", "quote": "câu không có trong Điều", "source": "BLDS2015_Dieu468"}]}
    llm = TracingLLM(make_llm(tmp_path, verify=[bad, GOOD], fix=[ANSWER_OK]))
    refine(llm, make_case(), parse_final(ANSWER_OK), CHUNKS, store)
    assert "câu trích không được chấp nhận làm bằng chứng cho mệnh đề này" in llm.log[1]["messages"][1]["content"]


def test_fix_system_does_not_treat_unquoted_intermediate_claim_as_reason_to_abstain():
    from legal_verify.refine import FIX_SYSTEM
    assert "không phải là lý do để từ chối" in FIX_SYSTEM
