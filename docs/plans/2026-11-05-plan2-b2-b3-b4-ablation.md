# Kế hoạch 2: B2, B3, B4, ablation, Batch API — Implementation Plan

> **Cập nhật 06/11/2026:** Task 1–10 đã xong, **Task 11 (Batch API) đã bỏ** (spec §3). Lần chạy tập khoá dùng API thường, 10 cấu hình × 122 case, thay cho số liệu 82 case, 9 cấu hình và Batch API ghi bên dưới. Các phần dưới đây giữ nguyên làm vết.

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Cài ba cấu hình còn lại (B2 tranh luận, B3 kiểm chứng bằng công cụ, B4 khung đề xuất) cùng 4 biến thể ablation của B4, công cụ dò τ, đo độ khớp giám khảo – người, sửa lỗi bảng tổng hợp đã park, và bộ chạy Gemini Batch API cho lần chạy tập khoá.

**Architecture:** Mỗi cấu hình là một lớp có `name` và `run(case) -> Answer` như B0/B1/B1+, đăng ký trong `legal_verify/pipelines/__init__.py`. Các khối dùng chung nằm trong module riêng: `debate.py` (②), `verify.py` (③ tầng trích dẫn và tầng mệnh đề), `hierarchy.py` (④), `refine.py` (vòng ③→⑤, K = 2). B3 = bản nháp B1 + `refine`; B2 = `debate`; B4 = ① + `debate` + `refine` (kèm ④) + cổng ⑥ (`apply_gate`, hàm thuần đọc tín hiệu trong `trace["gate"]`, nên dò τ không cần chạy lại mô hình). Batch API dùng cách "điền sẵn cache": pipeline chạy như thường trên một LLM chỉ đọc cache, lượt gọi chưa có trong cache được gom thành batch, kết quả ghi vào cache rồi chạy lại.

**Tech Stack:** Python 3.14 (venv của vn-legal-qa), pytest, openai SDK (qua `qa_bridge.LLM`), httpx (đã có), BGE-M3/BM25 retriever của vn-legal-qa.

**Spec:** `docs/specs/2026-10-21-kltn-framework-design.md` (§4 ràng buộc chung, §5 B4, §6 chia tập, §7 chấm điểm). Nền: `docs/plans/2026-10-21-plan1-foundation-benchmark-scoring.md` và sổ ruling `docs/plans/2026-10-21-plan1-progress-rulings.md` (R1–R18).

## Global Constraints

- Mọi lệnh chạy từ `Graduation_Thesis/vn-legal-verify/` với `PY="/home/thedestoroyah/0. Ton_Duc_Thang_University/HK7/IT_Project/vn-legal-qa/.venv/bin/python"` (venv của DACNTT; kiểm tra bằng `$PY -m pytest -q`, hiện 162 test đạt). Khoá API nằm trong `.env` (gitignore), không đọc, in hay chép khoá.
- Không checkout commit cũ hơn `ac5ea30`: các commit đó còn theo dõi `docs/HANDOFF.md`, git sẽ ghi đè bản HANDOFF ở máy (file bị ignore).
- Model chính `gemini-3.1-flash-lite`, temperature 0 (mặc định của `LLM.chat`); giám khảo DeepSeek qua `load_llm("JUDGE")`. Không đổi model giữa các cấu hình.
- Mọi đầu ra cuối theo schema của `BASE_RULES`: `{"claims": [{"text", "citations"}], "conclusion", "abstain", "abstain_reason"}`; mọi prompt có trích dẫn dùng nguyên văn `LAW_TABLE` và quy tắc trích dẫn 1–2 của `BASE_RULES`.
- Prompt chỉ nhận dữ liệu case qua `case_prompt(case)` (câu hỏi, dữ kiện, ngày). Không dùng `case.domain`, `case.group`, `notes`, nhãn, hay bất kỳ ví dụ nào lấy từ bộ test.
- Cùng `k` cho mỗi lượt truy xuất (CLI `--k`, mặc định 5). `first_retrieval` = `article_ranking(retriever.search(canonical_query(case), k, date=case.event_date))`, giống hệt nhau cho mọi cấu hình có RAG.
- `seen_articles` = mọi Điều (theo `article_key`, thứ tự xuất hiện đầu) đã được đưa vào bất kỳ prompt nào của case.
- B2–B4 lưu toàn bộ prompt và phản hồi của từng lượt gọi trong `trace["calls"]` (spec §4 "Lưu toàn bộ vết chạy").
- B4 không dùng `data/cases/conflict_candidates.md` hay bất kỳ bảng cặp xung đột viết tay nào (spec §3 ④).
- Đường kiểm chứng (③④ tra Điều) chỉ dùng `ArticleStore` (theo định danh), độc lập với kết quả truy xuất của bước sinh.
- 3 tác nhân × 2 vòng + tác nhân tổng hợp; vòng sửa tối đa K = 2; τ chỉ chọn trên tập dev.
- `openai.APIError` (vd 429) luôn được để nổi lên khỏi `run(case)`, không ghi câu trả lời dở (R10, `run_cases`).
- Không sửa repo vn-legal-qa; chỉ gọi qua `legal_verify/qa_bridge.py`.
- Docstring và comment viết tiếng Việt; tên biến, hàm, lớp tiếng Anh.
- Commit trên nhánh `plan2-b2-b3-b4` tách từ `main`; **không push** (tác giả tự kiểm tra rồi push).

## Review Focus

1. Truy xuất trả rỗng, kể cả khi lọc theo luật (tác nhân luật chuyên ngành ở tình huống thuần dân sự): tác nhân nhận "(không có đoạn trích)" và pipeline vẫn chạy tiếp, không ném lỗi. Test ở Task 4.
2. LLM trả JSON hỏng ở bước giữa (viết truy vấn, một tác nhân, NLI, kiểm thứ bậc, sửa): bước đó suy giảm có kiểm soát (dùng truy vấn mặc định, bỏ tác nhân, nhãn `not_enough`, không có xung đột, giữ bản nháp trước); chỉ khi bước tạo bản nháp cuối hỏng thì `Answer.error = "invalid_json"`. Test ở Task 2, 3, 4, 5.
3. Bản nháp trích mã không tồn tại hoặc luật hết hiệu lực tại ngày xảy ra: tầng trích dẫn báo lỗi, NLI không nhận văn bản của mã đó, không ném `KeyError`. Test ở Task 2.
4. Lỗi 429 giữa chừng (ví dụ ở bước NLI): `openai.RateLimitError` nổi lên khỏi `run(case)`. Test ở Task 3 và Task 6.
5. Mô hình tự từ chối ở bản nháp (không có claim): không gọi kiểm chứng, không chia cho 0, câu trả lời cuối là từ chối. Test ở Task 3 và Task 6.

---

## File Structure

| File | Vai trò |
|---|---|
| `legal_verify/pipelines/common.py` (mới) | `canonical_query`, `search_laws`, `RELATION_LAW`, `TracingLLM`, `SeenArticles` |
| `legal_verify/prompts.py` (sửa) | Câu vai trò và luật JSON của các bước mới |
| `legal_verify/verify.py` (mới) | ③: `check_citations`, `verify_claims`, `internal_f_claim`, `issue_lines`, dataclass `CitationIssue`, `ClaimCheck`, `Conflict` |
| `legal_verify/refine.py` (mới) | Vòng ③→(④)→⑤ tối đa K lần sửa: `refine`, `RefineResult` |
| `legal_verify/debate.py` (mới) | ②: `debate`, `DebateResult` |
| `legal_verify/hierarchy.py` (mới) | ④: `find_conflicts` |
| `legal_verify/pipelines/b2_debate.py`, `b3_tools.py`, `b4_framework.py` (mới) | Ba cấu hình; B4 gồm `analyze`, `apply_gate`, `FrameworkPipeline` |
| `legal_verify/pipelines/__init__.py`, `legal_verify/run.py` (sửa) | Đăng ký cấu hình, tham số `store`, `--tau` |
| `legal_verify/tau.py` (mới) | Dò τ: dựng câu trả lời theo từng τ, xuất đường cong |
| `legal_verify/score.py` (sửa) | Sửa lỗi park: lọc dòng theo vân tay nhãn hiện tại trước khi lấy dòng mới nhất |
| `legal_verify/agreement.py` (mới) | Xuất mẫu cho người chấm, tính tỉ lệ đồng ý và κ |
| `legal_verify/batch.py` (mới) | `PendingCall`, `CollectingLLM`, `run_batch`, transport Gemini Batch |

---

### Task 1: Khối dùng chung cho các cấu hình mới

**Files:**
- Create: `legal_verify/pipelines/common.py`
- Modify: `legal_verify/pipelines/b1_rag.py` (`draft_answer` dùng `canonical_query`)
- Test: `tests/test_common.py`

**Interfaces:**
- Consumes: `qa_bridge.article_key`, `ArticleStore.exists`.
- Produces:
  - `canonical_query(case) -> str` = `case.question + " " + " ".join(case.facts)`.
  - `search_laws(retriever, query: str, k: int, date: str | None, law_ids: frozenset[str] | None = None, pool: int = 50) -> list[dict]`: không lọc thì `retriever.search(query, k, date=date)`; có lọc thì gọi `search(query, pool, date=date)`, giữ chunk có `chunk["law_id"] in law_ids`, cắt `k` phần tử đầu.
  - `RELATION_LAW = {"dan_su": "BLDS2015", "thuong_mai": "LTM2005", "lao_dong": "BLLD2019", "doanh_nghiep": "LDN2020"}`.
  - `class TracingLLM(llm)`: `chat_json(messages, **params) -> dict` gọi `llm.chat_json`, nối `{"messages": messages, "reply": dict | None}` vào `self.log` (None khi JSON hỏng, rồi ném lại `ValueError`); thuộc tính `requests`, `calls`, `model` đọc thẳng từ `llm`.
  - `class SeenArticles`: `add_chunks(chunks)`, `add_ids(ids, store)` (chỉ mã `store.exists`), `keys() -> tuple[str, ...]`.

- [ ] **Step 1: Write the failing tests**

```python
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
```

- [ ] **Step 2: Run** `$PY -m pytest tests/test_common.py -v` — Expected: FAIL (ImportError).
- [ ] **Step 3: Implement** các hàm trên trong `common.py`; trong `b1_rag.draft_answer` thay biểu thức truy vấn bằng `canonical_query(case)`.
- [ ] **Step 4: Run** `$PY -m pytest -q` — Expected: toàn bộ PASS (test B1 cũ không đổi).
- [ ] **Step 5: Commit** `git commit -m "feat: shared helpers for multi-step pipelines (tracing, law-filtered search, seen articles)"`

---

### Task 2: Kiểm chứng 2 tầng ③ (`verify.py`)

**Files:**
- Create: `legal_verify/verify.py`
- Modify: `legal_verify/prompts.py` (thêm `ROLES["verify"]`, `VERIFY_RULES`)
- Test: `tests/test_verify.py`

**Interfaces:**
- Consumes: `ArticleStore.exists/article_text/in_force/law_ids`, `case_prompt`, `scoring.judge.normalize`, `qa_bridge.article_key`.
- Produces:
  - `@dataclass(frozen=True) CitationIssue(claim_index: int, citation: str, problem: str)`
  - `@dataclass(frozen=True) ClaimCheck(index: int, label: str, quote: str, source: str, quote_ok: bool)` — `label` thuộc `("supported", "contradicted", "not_enough")`.
  - `@dataclass(frozen=True) Conflict(claim_index: int, special_citation: str, reason: str)` (Task 5 tạo, Task 3 tiêu thụ).
  - `check_citations(claims, store, date) -> tuple[CitationIssue, ...]`: mã không `store.exists` → problem chứa "không tồn tại" (không gọi `in_force`); luật không còn hiệu lực tại `date` → problem chứa "hiệu lực".
  - `verify_claims(llm, case, claims, store) -> tuple[ClaimCheck, ...]`: một lượt gọi; độ dài bằng `len(claims)`; `claims` rỗng thì trả `()` không gọi LLM; chỉ gửi toàn văn Điều tồn tại trong citations (mỗi Điều mở đầu `[<mã Điều>]`) và `case_prompt(case)`; câu trích phải là chuỗi con (sau `normalize`) của Điều đã gửi hoặc của `case_prompt` khi `source == "facts"`, sai thì hạ nhãn xuống `not_enough`; claim thiếu trong phản hồi hoặc JSON hỏng → `not_enough`.
  - `internal_f_claim(checks) -> float`: tỉ lệ `supported`; `0.0` nếu `checks` rỗng.
  - `issue_lines(claims, citation_issues, checks, conflicts=()) -> list[str]`: mỗi lỗi một dòng tiếng Việt nêu chỉ số claim, mã, nhãn hoặc lý do (dùng trong prompt sửa).
- Câu vai trò: `ROLES["verify"] = "Bạn là người kiểm chứng từng mệnh đề của bản nháp dựa trên văn bản luật và dữ kiện."`; schema trong `VERIFY_RULES`: `{"claims": [{"index": int, "label": str, "quote": str, "source": str}]}` với `source` là mã Điều hoặc `"facts"`.

- [ ] **Step 1: Write the failing tests**

```python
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
```

- [ ] **Step 2: Run** `$PY -m pytest tests/test_verify.py -v` — Expected: FAIL (ImportError).
- [ ] **Step 3: Implement** `verify.py` và hai hằng mới trong `prompts.py`. Dùng lại `normalize` của `scoring/judge.py` cho so khớp câu trích; prompt và hàm là riêng của B4/B3 (spec §7: bộ NLI chấm điểm tách khỏi bộ kiểm chứng).
- [ ] **Step 4: Run** `$PY -m pytest -q` — Expected: PASS.
- [ ] **Step 5: Commit** `git commit -m "feat: two-tier verifier (code citation check + LLM-NLI with quote check)"`

---

### Task 3: Vòng sửa ③→⑤ và cấu hình B3

**Files:**
- Create: `legal_verify/refine.py`, `legal_verify/pipelines/b3_tools.py`
- Modify: `legal_verify/prompts.py` (`ROLES["fix"]`), `legal_verify/pipelines/__init__.py`, `legal_verify/run.py`
- Test: `tests/test_refine.py`, `tests/test_b3.py`, `tests/test_run.py`

**Interfaces:**
- Consumes: Task 1 (`TracingLLM`, `SeenArticles`, `canonical_query`), Task 2 (toàn bộ), `b1_rag.draft_answer`, `parse_final`, `format_context`.
- Produces:
  - `@dataclass(frozen=True) RefineResult(fields: tuple, checks: tuple[ClaimCheck, ...], citation_issues: tuple[CitationIssue, ...], conflicts: tuple[Conflict, ...], revisions: int, rounds: list[dict])` — `fields` cùng dạng `(claims, conclusion, abstained, reason)`.
  - `refine(llm, case, fields, chunks, store, max_revisions=2, hierarchy=None, seen=None) -> RefineResult`. `hierarchy`: `Callable[[tuple[dict, ...]], tuple[tuple[Conflict, ...], list[dict]]]` (xung đột, chunk đã hiển thị). Thuật toán:

```text
nếu fields không có claim: trả ngay (không kiểm chứng, rounds = [])
lặp r = 0..max_revisions:
    issues = check_citations(claims, store, case.event_date)
    checks = verify_claims(llm, case, claims, store)
    conflicts, shown = hierarchy(claims) nếu có hierarchy, ngược lại ((), [])
    ghi rounds[r]; thêm mã đã trích, special_citation và shown vào seen
    nếu không còn lỗi (issues rỗng, mọi check supported, conflicts rỗng) hoặc r == max_revisions: dừng
    sửa: một lượt ROLES["fix"] + BASE_RULES; user = format_context(chunks) + toàn văn các Điều liên quan từ store
         + case_prompt + bản nháp + "Lỗi cần sửa:" + issue_lines(...); JSON hỏng thì giữ bản nháp cũ và dừng
```

  - `ROLES["fix"] = "Bạn là trợ lý pháp lý sửa bản nháp theo danh sách lỗi đã kiểm chứng."`
  - `ToolVerifyPipeline(llm, retriever, store, k=5, max_revisions=2)`, `name = "b3"`: bản nháp bằng `draft_answer` (nên `first_retrieval` trùng B1), rồi `refine` không có `hierarchy`; `trace = {"retrieved", "rounds", "calls"}`.
  - `build_pipeline(name, llm, retriever=None, k=5, store=None, tau=0.0)`; `NEEDS_STORE` (tập tên cần `ArticleStore`); thiếu store thì `ValueError` có chữ "store". `run.py` nạp `ArticleStore.from_qa()` khi `args.config in NEEDS_STORE`.

- [ ] **Step 1: Write the failing tests** (trong file test, `GOOD`/`BAD` là phản hồi verify cho claim 0 trích `BLDS2015_Dieu468` với quote "không được vượt quá 20%/năm", nhãn `supported`/`contradicted`; `REV1`, `REV2` là các bản sửa hợp lệ theo schema `BASE_RULES`, mỗi bản một claim trích `BLDS2015_Dieu468` với `text` khác nhau, để prompt kiểm chứng của từng vòng khác nhau)

```python
def test_b3_revises_until_supported(tmp_path, store):
    llm = make_llm(tmp_path, answer=[ANSWER_OK], verify=[BAD, GOOD], fix=[REV1])
    a = ToolVerifyPipeline(llm, FakeRetriever([[chunk("BLDS2015_Dieu468_Khoan1")]]), store).run(make_case())
    assert a.config == "b3" and a.llm_requests == 4 and len(a.trace["rounds"]) == 2
    assert a.claims[0]["text"] == REV1["claims"][0]["text"] and a.first_retrieval == ("BLDS2015_Dieu468",) and len(a.trace["calls"]) == 4

def test_b3_stops_after_two_revisions(tmp_path, store):
    llm = make_llm(tmp_path, answer=[ANSWER_OK], verify=[BAD, BAD, BAD], fix=[REV1, REV2])
    a = ToolVerifyPipeline(llm, FakeRetriever([[chunk("BLDS2015_Dieu468_Khoan1")]]), store).run(make_case())
    assert len(a.trace["rounds"]) == 3 and a.llm_requests == 6

def test_b3_invalid_fix_keeps_previous_draft(tmp_path, store):
    llm = make_llm(tmp_path, answer=[ANSWER_OK], verify=[BAD], fix=["x", "y"])
    a = ToolVerifyPipeline(llm, FakeRetriever([[chunk("BLDS2015_Dieu468_Khoan1")]]), store).run(make_case())
    assert a.claims == tuple(ANSWER_OK["claims"]) and a.error is None

def test_b3_model_abstains_skips_verification(tmp_path, store):
    llm = make_llm(tmp_path, answer=[ANSWER_ABSTAIN])
    a = ToolVerifyPipeline(llm, FakeRetriever([[]]), store).run(make_case())
    assert a.abstained and a.llm_requests == 1

def test_b3_rate_limit_during_verify_propagates(tmp_path, store):
    llm = make_llm(tmp_path, answer=[ANSWER_OK], verify=[RAISE_RATE_LIMIT])
    with pytest.raises(openai.RateLimitError):
        ToolVerifyPipeline(llm, FakeRetriever([[chunk("BLDS2015_Dieu468_Khoan1")]]), store).run(make_case())

def test_build_pipeline_b3_requires_store(tmp_path):
    with pytest.raises(ValueError, match="store"):
        build_pipeline("b3", make_llm(tmp_path), FakeRetriever())
```

  Thêm vào `tests/test_run.py` một test theo mẫu sẵn có: `main([... "--config", "b3" ...])` với `qa_bridge.load_llm`, `load_retriever` và `ArticleStore.from_qa` được monkeypatch, kiểm `from_qa` được gọi đúng một lần.

- [ ] **Step 2: Run** `$PY -m pytest tests/test_b3.py tests/test_run.py -v` — Expected: FAIL.
- [ ] **Step 3: Implement** `refine.py`, `b3_tools.py`, đăng ký `"b3"`, sửa `build_pipeline` và `run.py` như Interfaces.
- [ ] **Step 4: Run** `$PY -m pytest -q` — Expected: PASS.
- [ ] **Step 5: Commit** `git commit -m "feat: B3 tool-verified correction loop (CRITIC-style, K=2)"`

---

### Task 4: Động cơ tranh luận ② và cấu hình B2

**Files:**
- Create: `legal_verify/debate.py`, `legal_verify/pipelines/b2_debate.py`
- Modify: `legal_verify/prompts.py`, `legal_verify/pipelines/__init__.py`
- Test: `tests/test_debate.py`

**Interfaces:**
- Consumes: Task 1 (`search_laws`, `canonical_query`, `RELATION_LAW`, `TracingLLM`, `SeenArticles`), `parse_final`, `format_context`, `case_prompt`, `article_ranking`.
- Produces:
  - `AGENTS = ("general", "special", "critic")`; lọc luật mặc định `{"general": frozenset({"BLDS2015"}), "special": frozenset({"LTM2005", "LDN2020", "BLLD2019"}), "critic": None}`; nếu `analysis["relation"]` thuộc `RELATION_LAW` và khác `"dan_su"` thì tác nhân `special` lọc theo `frozenset({RELATION_LAW[relation]})`.
  - `@dataclass(frozen=True) DebateResult(fields: tuple | None, missing_facts: tuple[str, ...], chunks: list[dict], rounds: dict)` — `chunks` là hợp các chunk các tác nhân đã thấy (không trùng `chunk_id`, theo thứ tự tác nhân); `rounds = {"queries": {agent: str}, "round1": {agent: dict}, "round2": {agent: dict}}`, tác nhân bị bỏ thì không có khoá.
  - Claim của bản tổng hợp không có trường "loại mệnh đề" (quy tắc / áp dụng dữ kiện / kết luận) như spec §5 ② gợi ý: bộ kiểm chứng ③ tự xác định nguồn bằng chứng qua `source` (mã Điều hay `"facts"`), giống giám khảo, nên trường này không được dùng ở đâu (YAGNI).
  - `debate(llm, retriever, case, k, analysis=None) -> DebateResult`. Thứ tự gọi cố định, 10 lượt: với từng tác nhân theo `AGENTS`, một lượt viết truy vấn rồi `search_laws`; vòng 1 cho 3 tác nhân; vòng 2 cho 3 tác nhân (mỗi tác nhân đọc lập trường vòng 1 của hai tác nhân kia); 1 lượt tổng hợp. Truy vấn hỏng hoặc rỗng → `canonical_query(case)`. Tác nhân trả JSON hỏng → bị bỏ ở vòng đó. Không có chunk → khối ngữ cảnh "(không có đoạn trích)". Tổng hợp hỏng → `fields = None`. `missing_facts` lấy từ `critic` vòng 2, thiếu thì vòng 1.
  - Câu vai trò: `ROLES["query"] = "Bạn là người viết truy vấn tìm kiếm văn bản luật cho một góc nhìn pháp lý."`, `ROLES["agent_general"] = "Bạn là luật sư nhìn tình huống từ Bộ luật Dân sự (luật chung)."`, `ROLES["agent_special"] = "Bạn là luật sư nhìn tình huống từ luật chuyên ngành (Thương mại, Lao động, Doanh nghiệp)."`, `ROLES["agent_critic"] = "Bạn là người phản biện, tìm dữ kiện còn thiếu và lý do nên từ chối kết luận."`, `ROLES["synthesize"] = "Bạn là người tổng hợp các lập luận thành một câu trả lời pháp lý cuối cùng."`. Schema: truy vấn `{"query": str}`; tác nhân `AGENT_RULES` = `LAW_TABLE` + quy tắc 1–2 + `{"claims": [{"text": str, "citations": [mã]}], "conclusion": str, "missing_facts": [str]}`; tổng hợp dùng `BASE_RULES`.
  - `DebatePipeline(llm, retriever, k=5)`, `name = "b2"`: `first_retrieval` từ một lượt `retriever.search(canonical_query(case), k, date)` gọi **trước** các tác nhân (không đưa vào prompt); `seen_articles` = Điều trong `DebateResult.chunks`; `trace = {"debate", "calls"}`; `fields is None` → `error="invalid_json"`.

- [ ] **Step 1: Write the failing tests** (`Q = {"query": "lãi suất"}`; `POS` là lập trường hợp lệ trích `BLDS2015_Dieu468` với `missing_facts: []`; `CRIT` như POS nhưng `missing_facts: ["ngày vay"]`)

```python
def test_debate_makes_ten_calls_filters_by_role_and_unions_context(tmp_path):
    llm = make_llm(tmp_path, query=[Q, Q, Q], agent_general=[POS, POS], agent_special=[POS, POS],
                   agent_critic=[CRIT, CRIT], synthesize=[ANSWER_OK])
    r = FakeRetriever([[chunk("BLDS2015_Dieu468_Khoan1"), chunk("LTM2005_Dieu306")],
                       [chunk("LTM2005_Dieu306"), chunk("BLDS2015_Dieu357")], []])
    res = debate(llm, r, make_case(), 5)
    assert llm.requests == 10 and res.missing_facts == ("ngày vay",) and res.fields[0] == tuple(ANSWER_OK["claims"])
    assert [c["chunk_id"] for c in res.chunks] == ["BLDS2015_Dieu468_Khoan1", "LTM2005_Dieu306"]
    assert [s[1] for s in r.searches] == [50, 50, 5]

def test_debate_relation_narrows_special_agent(tmp_path):
    llm = make_llm(tmp_path, query=[Q, Q, Q], agent_general=[POS, POS], agent_special=[POS, POS],
                   agent_critic=[POS, POS], synthesize=[ANSWER_OK])
    r = FakeRetriever([[], [chunk("LDN2020_Dieu1"), chunk("LTM2005_Dieu306")], []])
    res = debate(llm, r, make_case(), 5, analysis={"relation": "thuong_mai", "facts": [], "event_date": None})
    assert [c["chunk_id"] for c in res.chunks] == ["LTM2005_Dieu306"]

def test_debate_drops_invalid_agent_and_bad_query_falls_back(tmp_path):
    llm = make_llm(tmp_path, query=["x", "y", Q, Q], agent_general=["x", "y", POS], agent_special=[POS, POS],
                   agent_critic=[POS, POS], synthesize=[ANSWER_OK])
    r = FakeRetriever([[], [], []])
    res = debate(llm, r, make_case(question="Q?", facts=("a",)), 5)
    assert r.searches[0][0] == "Q? a" and res.fields is not None and "general" not in res.rounds["round1"]

def test_debate_invalid_synthesis_gives_no_fields(tmp_path):
    llm = make_llm(tmp_path, query=[Q, Q, Q], agent_general=[POS, POS], agent_special=[POS, POS],
                   agent_critic=[POS, POS], synthesize=["x", "y"])
    assert debate(llm, FakeRetriever([[], [], []]), make_case(), 5).fields is None

def test_b2_answer_uses_canonical_first_retrieval_and_records_calls(tmp_path):
    llm = make_llm(tmp_path, query=[Q, Q, Q], agent_general=[POS, POS], agent_special=[POS, POS],
                   agent_critic=[POS, POS], synthesize=[ANSWER_OK])
    r = FakeRetriever([[chunk("BLDS2015_Dieu357")], [chunk("BLDS2015_Dieu468_Khoan1")], [], []])
    a = DebatePipeline(llm, r, 5).run(make_case())
    assert a.config == "b2" and a.first_retrieval == ("BLDS2015_Dieu357",) and a.seen_articles == ("BLDS2015_Dieu468",)
    assert len(a.trace["calls"]) == 10 and a.llm_requests == 10
```

- [ ] **Step 2: Run** `$PY -m pytest tests/test_debate.py -v` — Expected: FAIL.
- [ ] **Step 3: Implement** `debate.py`, `b2_debate.py`, các câu vai trò và `AGENT_RULES`; đăng ký `"b2"`. Thêm vào `tests/test_pipelines_base.py` một test: không câu vai trò nào trong `ROLES` là tiền tố của câu khác.
- [ ] **Step 4: Run** `$PY -m pytest -q` — Expected: PASS.
- [ ] **Step 5: Commit** `git commit -m "feat: B2 multi-agent debate (3 role agents x 2 rounds + synthesizer, self-retrieval)"`

---

### Task 5: Kiểm thứ bậc luật ④ (`hierarchy.py`)

**Files:**
- Create: `legal_verify/hierarchy.py`
- Modify: `legal_verify/prompts.py` (`ROLES["hierarchy"]`, `HIERARCHY_RULES`)
- Test: `tests/test_hierarchy.py`

**Interfaces:**
- Consumes: Task 1 (`search_laws`, `RELATION_LAW`), Task 2 (`Conflict`), `ArticleStore.exists`, `article_key`, `format_context`.
- Produces: `find_conflicts(llm, retriever, case, relation, claims, k, store) -> tuple[tuple[Conflict, ...], list[dict]]`.
  - `relation` không thuộc `RELATION_LAW` hoặc bằng `"dan_su"`, hoặc không claim nào trích mã `BLDS2015_*` → `((), [])`, không gọi LLM, không truy xuất.
  - Với mỗi claim ứng viên (trích BLDS): `search_laws(retriever, claim["text"], k, case.event_date, frozenset({RELATION_LAW[relation]}))`; một lượt LLM cho cả bản nháp.
  - Giữ xung đột khi `claim_index` là ứng viên, `store.exists(special_citation)` và Điều của nó nằm trong các chunk đã hiển thị cho claim đó; JSON hỏng → `((), chunks)`.
  - `ROLES["hierarchy"] = "Bạn là người kiểm tra thứ bậc áp dụng giữa luật chung và luật chuyên ngành."`; schema `{"conflicts": [{"claim_index": int, "special_citation": str, "reason": str}]}`. Prompt nêu quy tắc cấp văn bản (BLDS là luật chung; LTM, LDN, BLLĐ là luật chuyên ngành; luật chuyên ngành im lặng thì áp dụng BLDS), không nêu cặp Điều cụ thể nào.

- [ ] **Step 1: Write the failing tests**

```python
def test_find_conflicts_skips_civil_relation_and_claims_without_blds(tmp_path, store):
    llm, r = make_llm(tmp_path), FakeRetriever()
    blds = ({"text": "a", "citations": ["BLDS2015_Dieu357"]},)
    assert find_conflicts(llm, r, make_case(), "dan_su", blds, 5, store) == ((), [])
    assert find_conflicts(llm, r, make_case(), "thuong_mai", ({"text": "b", "citations": ["LTM2005_Dieu306"]},), 5, store) == ((), [])
    assert find_conflicts(llm, r, make_case(), None, blds, 5, store) == ((), [])
    assert llm.requests == 0 and r.searches == []

def test_find_conflicts_keeps_only_valid_conflicts(tmp_path, store):
    claims = ({"text": "lãi chậm trả 10%", "citations": ["BLDS2015_Dieu357"]}, {"text": "khác", "citations": ["LTM2005_Dieu306"]})
    reply = {"conflicts": [{"claim_index": 0, "special_citation": "LTM2005_Dieu306", "reason": "LTM có quy định riêng"},
                           {"claim_index": 1, "special_citation": "LTM2005_Dieu306", "reason": "không phải ứng viên"},
                           {"claim_index": 0, "special_citation": "LTM2005_Dieu999", "reason": "mã bịa"}]}
    r = FakeRetriever([[chunk("LTM2005_Dieu306")]])
    conflicts, shown = find_conflicts(make_llm(tmp_path, hierarchy=[reply]), r, make_case(), "thuong_mai", claims, 5, store)
    assert [(c.claim_index, c.special_citation) for c in conflicts] == [(0, "LTM2005_Dieu306")]
    assert [c["chunk_id"] for c in shown] == ["LTM2005_Dieu306"] and r.searches[0][1] == 50

def test_find_conflicts_invalid_json_means_no_conflict(tmp_path, store):
    claims = ({"text": "a", "citations": ["BLDS2015_Dieu357"]},)
    got = find_conflicts(make_llm(tmp_path, hierarchy=["x", "y"]), FakeRetriever([[chunk("LTM2005_Dieu306")]]),
                         make_case(), "thuong_mai", claims, 5, store)
    assert got[0] == ()
```

- [ ] **Step 2: Run** `$PY -m pytest tests/test_hierarchy.py -v` — Expected: FAIL.
- [ ] **Step 3: Implement** `hierarchy.py` và hằng prompt.
- [ ] **Step 4: Run** `$PY -m pytest -q` — Expected: PASS.
- [ ] **Step 5: Commit** `git commit -m "feat: lex specialis check by document-level rule plus specialised-law retrieval"`

---

### Task 6: B4, cổng quyết định ⑥ và 4 biến thể ablation

**Files:**
- Create: `legal_verify/pipelines/b4_framework.py`
- Modify: `legal_verify/prompts.py` (`ROLES["analyze"]`, `ANALYZE_RULES`), `legal_verify/pipelines/__init__.py`, `legal_verify/run.py` (`--tau`)
- Test: `tests/test_b4.py`, `tests/test_run.py`

**Interfaces:**
- Consumes: Task 1–5.
- Produces:
  - `analyze(llm, case) -> dict` với khoá `facts: list[str]`, `relation: str | None`, `event_date: str | None`; JSON hỏng hoặc `relation` ngoài `RELATION_LAW` → `relation = None`. `ROLES["analyze"] = "Bạn là người phân tích tình huống pháp lý trước khi giải quyết."`; schema `{"facts": [str], "relation": "dan_su|thuong_mai|lao_dong|doanh_nghiep", "event_date": str|null}`.
  - `apply_gate(answer, tau) -> Answer`: hàm thuần. Không có `trace["gate"]` → trả nguyên `answer`. Trả lời khi `not model_abstained` và (`f_claim is None` hoặc `f_claim >= tau`) và `conflicts_unresolved == 0` và `missing_facts` rỗng. Ngược lại `abstained = True`; nếu mô hình đã tự từ chối thì giữ `abstain_reason` của nó, không thì `abstain_reason` = các lý do nối bằng "; ": `f"F_claim {f:.2f} < τ {tau:.2f}"`, `f"{n} xung đột luật chung – luật chuyên ngành chưa giải quyết"`, `"Thiếu dữ kiện: " + ", ".join(missing)`. Ghi `trace["tau"] = tau`.
  - `FrameworkPipeline(llm, retriever, store, k=5, tau=0.0, debate=True, verify=True, hierarchy=True, gate=True, name="b4")`. Luồng: `first_retrieval` từ một lượt search chuẩn gọi trước mọi bước; ① `analyze`; ② `debate(..., analysis)` (tắt thì `draft_answer` của B1, `missing_facts = ()`); ③⑤ `refine(..., max_revisions=2, hierarchy=...)` với `hierarchy` gọi `find_conflicts` theo `analysis["relation"]` (tắt ④ thì `None`); tắt ③⑤ thì không `refine`, `f_claim = None`, ④ (nếu bật) chạy một lần trên bản nháp; `trace["gate"] = {"f_claim": float | None, "conflicts_unresolved": int, "missing_facts": list[str], "model_abstained": bool}` với `f_claim = internal_f_claim(checks)` (0.0 nếu không có claim); bật ⑥ thì trả `apply_gate(answer, tau)`, tắt thì trả quyết định của mô hình. `trace` gồm `analysis`, `debate` (khi bật), `rounds`, `gate`, `tau`, `calls`.
  - `CONFIGS` thêm `"b4"`, `"b4_no_debate"`, `"b4_no_verify"`, `"b4_no_hierarchy"`, `"b4_no_gate"`; cả 5 thuộc `NEEDS_STORE`. `run.py`: `--tau` (float, mặc định 0.0) truyền vào `build_pipeline`, có trong lệnh nối tiếp in ra khi dừng; docstring ghi "đổi --tau thì dùng --tag mới" như với `--k`.

- [ ] **Step 1: Write the failing tests** (dùng lại `Q`, `POS`, `CRIT` của Task 4 qua `tests/fakes.py` — chuyển chúng vào fakes ở bước này; `GOOD` của Task 3; `ANALYSIS_CIVIL = {"facts": ["x"], "relation": "dan_su", "event_date": None}`)

```python
def test_apply_gate_rules():
    g = {"f_claim": 0.8, "conflicts_unresolved": 0, "missing_facts": [], "model_abstained": False}
    base = make_answer(trace={"gate": g})
    assert not apply_gate(base, 0.7).abstained and apply_gate(base, 0.7).trace["tau"] == 0.7
    assert apply_gate(base, 0.9).abstained and "F_claim 0.80 < τ 0.90" in apply_gate(base, 0.9).abstain_reason
    assert "Thiếu dữ kiện: ngày vay" in apply_gate(replace(base, trace={"gate": {**g, "missing_facts": ["ngày vay"]}}), 0.0).abstain_reason
    assert apply_gate(replace(base, trace={"gate": {**g, "conflicts_unresolved": 1}}), 0.0).abstained
    assert not apply_gate(replace(base, trace={"gate": {**g, "f_claim": None}}), 0.99).abstained
    own = replace(base, abstained=True, abstain_reason="thiếu ngày", trace={"gate": {**g, "model_abstained": True}})
    assert apply_gate(own, 0.0).abstain_reason == "thiếu ngày"
    assert apply_gate(make_answer(), 0.5) == make_answer()

def _full_llm(tmp_path, critic=POS, verify=(GOOD,), **extra):
    return make_llm(tmp_path, analyze=[ANALYSIS_CIVIL], query=[Q, Q, Q], agent_general=[POS, POS], agent_special=[POS, POS],
                    agent_critic=[critic, critic], synthesize=[ANSWER_OK], verify=list(verify), **extra)

def test_b4_full_flow_counts_calls_and_records_trace(tmp_path, store):
    a = FrameworkPipeline(_full_llm(tmp_path), FakeRetriever([[], [], [], []]), store, tau=0.5).run(make_case())
    assert a.config == "b4" and not a.abstained and a.llm_requests == 12 and len(a.trace["calls"]) == 12
    assert {"analysis", "debate", "rounds", "gate", "tau", "calls"} <= set(a.trace) and a.trace["gate"]["f_claim"] == 1.0

def test_b4_abstains_when_critic_reports_missing_facts(tmp_path, store):
    a = FrameworkPipeline(_full_llm(tmp_path, critic=CRIT), FakeRetriever([[], [], [], []]), store).run(make_case())
    assert a.abstained and "Thiếu dữ kiện: ngày vay" in a.abstain_reason

def test_b4_unresolved_conflict_after_two_revisions_abstains(tmp_path, store):
    blds = {**ANSWER_OK, "claims": [{"text": "lãi chậm trả 10%/năm", "citations": ["BLDS2015_Dieu357"]}]}
    ok357 = {"claims": [{"index": 0, "label": "supported", "quote": "Bên chậm trả tiền phải trả lãi", "source": "BLDS2015_Dieu357"}]}
    conflict = {"conflicts": [{"claim_index": 0, "special_citation": "LTM2005_Dieu306", "reason": "LTM quy định riêng"}]}
    rev = [{**blds, "conclusion": f"bản sửa {i}"} for i in (1, 2)]
    llm = make_llm(tmp_path, analyze=[{**ANALYSIS_CIVIL, "relation": "thuong_mai"}], query=[Q, Q, Q], agent_general=[POS, POS],
                   agent_special=[POS, POS], agent_critic=[POS, POS], synthesize=[blds], verify=[ok357] * 3,
                   hierarchy=[conflict] * 3, fix=rev)
    r = FakeRetriever([[], [], [], [], [chunk("LTM2005_Dieu306")], [chunk("LTM2005_Dieu306")], [chunk("LTM2005_Dieu306")]])
    a = FrameworkPipeline(llm, r, store).run(make_case())
    assert a.abstained and a.trace["gate"]["conflicts_unresolved"] == 1 and len(a.trace["rounds"]) == 3 and a.llm_requests == 19

def test_b4_ablations(tmp_path, store):
    no_verify = FrameworkPipeline(_full_llm(tmp_path / "v", verify=()), FakeRetriever([[], [], [], []]), store,
                                  tau=0.99, verify=False, name="b4_no_verify").run(make_case())
    assert no_verify.llm_requests == 11 and no_verify.trace["gate"]["f_claim"] is None and not no_verify.abstained
    llm = make_llm(tmp_path / "d", analyze=[ANALYSIS_CIVIL], answer=[ANSWER_OK], verify=[GOOD])
    no_debate = FrameworkPipeline(llm, FakeRetriever([[], []]), store, debate=False, name="b4_no_debate").run(make_case())
    assert no_debate.llm_requests == 3 and no_debate.trace["gate"]["missing_facts"] == []
    no_gate = FrameworkPipeline(_full_llm(tmp_path / "g", critic=CRIT), FakeRetriever([[], [], [], []]), store,
                                gate=False, name="b4_no_gate").run(make_case())
    assert not no_gate.abstained and no_gate.config == "b4_no_gate"

def test_b4_rate_limit_propagates_and_model_abstain_short_circuits(tmp_path, store):
    with pytest.raises(openai.RateLimitError):
        FrameworkPipeline(make_llm(tmp_path, analyze=[RAISE_RATE_LIMIT]), FakeRetriever([[]]), store).run(make_case())
    llm = make_llm(tmp_path / "a", analyze=[ANALYSIS_CIVIL], query=[Q, Q, Q], agent_general=[POS, POS], agent_special=[POS, POS],
                   agent_critic=[POS, POS], synthesize=[ANSWER_ABSTAIN])
    a = FrameworkPipeline(llm, FakeRetriever([[], [], [], []]), store).run(make_case())
    assert a.abstained and a.abstain_reason == ANSWER_ABSTAIN["abstain_reason"] and a.llm_requests == 11

def test_b4_sources_never_read_the_conflict_table():
    src = "".join(Path(p).read_text(encoding="utf-8") for p in
                  ("legal_verify/pipelines/b4_framework.py", "legal_verify/hierarchy.py", "legal_verify/debate.py", "legal_verify/refine.py"))
    assert "conflict_candidates" not in src

def test_registry_has_all_configs_and_store_guard(tmp_path):
    assert {"b2", "b3", "b4", "b4_no_debate", "b4_no_verify", "b4_no_hierarchy", "b4_no_gate"} <= set(CONFIGS)
    for name in ("b4", "b4_no_gate"):
        with pytest.raises(ValueError, match="store"):
            build_pipeline(name, make_llm(tmp_path), FakeRetriever())
```

  Thêm vào `tests/test_run.py`: `main([... "--config", "b4", "--tau", "0.6" ...])` với các hàm nạp được monkeypatch → dòng trong `answers.jsonl` có `trace["tau"] == 0.6`.

- [ ] **Step 2: Run** `$PY -m pytest tests/test_b4.py tests/test_run.py -v` — Expected: FAIL.
- [ ] **Step 3: Implement** `b4_framework.py`, đăng ký 5 tên, thêm `--tau`. Tham số khởi tạo `debate`, `verify`, `hierarchy`, `gate` trùng tên module, nên import module dưới tên khác (vd `from legal_verify import debate as debate_engine`). Trong test ablation, số lượt gọi tính theo cache logic (`requests`), nên prompt lặp lại giữa các vòng vẫn được đếm.
- [ ] **Step 4: Run** `$PY -m pytest -q` — Expected: PASS.
- [ ] **Step 5: Commit** `git commit -m "feat: B4 framework (analysis, debate, two-tier verification, hierarchy, K=2 repair, decision gate) and ablations"`

---

### Task 7: Dò τ và đường cong độ phủ – độ chính xác

**Files:**
- Create: `legal_verify/tau.py`
- Modify (nếu cần): `legal_verify/score.py`
- Test: `tests/test_tau.py`, `tests/test_score.py`

**Interfaces:**
- Consumes: `apply_gate` (Task 6), `Answer.from_dict/to_dict`, thư mục `results/<tag>/<config>/` do `run.py`/`score.py` tạo.
- Produces:
  - `derive(answers: list[Answer], tau: float) -> list[Answer]` = `[apply_gate(a, tau) for a in answers]`.
  - `curve_rows(summaries: dict[float, dict]) -> list[dict]` sắp theo τ tăng dần, mỗi dòng có `tau`, `coverage`, `selective_accuracy`, `far`, `frr`, `overall` với `overall = (số ca trả lời được đã trả lời đúng + số ca phải từ chối đã từ chối) / n` (tính lại từ `scores.jsonl` của thư mục τ đó).
  - CLI `python -m legal_verify.tau derive --tag <tag> --config b4 --taus 0,0.5,0.6,0.7,0.8,0.9,1` ghi `results/<tag>/b4_tau<τ:.2f>/answers.jsonl` rồi in lệnh `score` tương ứng; `python -m legal_verify.tau report --tag <tag> --config b4` ghi `results/<tag>/b4_tau_curve.md` (bảng Markdown) và in τ có `overall` cao nhất (hoà thì τ nhỏ hơn).
  - `score.py --configs` nhận mọi tên thư mục con của `results/<tag>`, không chỉ tên trong `CONFIGS`.

- [ ] **Step 1: Write the failing tests**

```python
def test_derive_changes_only_gate_fields():
    g = {"f_claim": 0.6, "conflicts_unresolved": 0, "missing_facts": [], "model_abstained": False}
    a = make_answer(trace={"gate": g, "calls": []})
    lo, hi = derive([a], 0.5)[0], derive([a], 0.7)[0]
    assert not lo.abstained and hi.abstained and hi.claims == a.claims and hi.trace["calls"] == [] and hi.trace["tau"] == 0.7

def test_curve_rows_sorted_with_overall(tmp_path):
    rows = curve_rows({0.7: {"coverage": 0.5, "selective_accuracy": 1.0, "far": 0.0, "frr": 0.5, "overall": 0.75},
                       0.5: {"coverage": 1.0, "selective_accuracy": 0.5, "far": 1.0, "frr": 0.0, "overall": 0.5}})
    assert [r["tau"] for r in rows] == [0.5, 0.7]

def test_score_accepts_derived_config_directory(tmp_path):
    ...  # theo mẫu end-to-end sẵn có trong test_score.py: tạo results/<tag>/b4_tau0.60/answers.jsonl, chạy main(["--configs", "b4_tau0.60", ...]) với giám khảo giả, kiểm summary.json được ghi
```

- [ ] **Step 2: Run** `$PY -m pytest tests/test_tau.py tests/test_score.py -v` — Expected: FAIL.
- [ ] **Step 3: Implement** `tau.py`; nới `score.py` nếu nó đang kiểm `--configs` với `CONFIGS`.
- [ ] **Step 4: Run** `$PY -m pytest -q` — Expected: PASS.
- [ ] **Step 5: Commit** `git commit -m "feat: tau sweep from gate signals and coverage-accuracy curve"`

---

### Task 8: Sửa lỗi bảng tổng hợp đã park (đổi nhãn rồi đổi về)

**Files:**
- Modify: `legal_verify/score.py` (`_write_summary` và nơi gọi)
- Test: `tests/test_score.py`

**Interfaces:**
- Produces: `_write_summary(config_dir, answers, judge_name, cases_sha, labels: dict[str, str])` — trước khi lấy dòng mới nhất mỗi case, chỉ giữ dòng có `row["labels_fingerprint"] == labels[row["case_id"]]` (sổ ruling Plan 1, mục "Final: parked").

- [ ] **Step 1: Write the failing test**

```python
def test_summary_uses_row_matching_current_labels_after_revert(tmp_path):
    # scores.jsonl của d1: dòng nhãn A (reasoning_correct True) rồi dòng nhãn B (False); nhãn hiện tại là A
    ...
    models, _ = _write_summary(config_dir, answers, "judge", "sha", labels={"d1": "A"})
    assert json.loads((config_dir / "summary.json").read_text(encoding="utf-8"))["reasoning_accuracy"] == 1.0
```

- [ ] **Step 2: Run** `$PY -m pytest tests/test_score.py -v` — Expected: FAIL.
- [ ] **Step 3: Implement**; truyền `labels` (đã có trong `_score_config`) xuống `_write_summary`.
- [ ] **Step 4: Run** `$PY -m pytest -q` — Expected: PASS.
- [ ] **Step 5: Commit** `git commit -m "fix: summary ignores score rows whose labels fingerprint is no longer current"`

---

### Task 9: Đo độ khớp giám khảo – người và ngưỡng độ dài câu trích (R14)

**Files:**
- Create: `legal_verify/agreement.py`, thư mục `data/agreement/`
- Modify: `legal_verify/scoring/judge.py`, `legal_verify/verify.py` (hằng `MIN_QUOTE_CHARS`)
- Test: `tests/test_agreement.py`, `tests/test_judge.py`, `tests/test_verify.py`

**Interfaces:**
- Produces:
  - `sample_claims(score_rows, n=50, seed=2026) -> list[dict]` (khoá `case_id, config, text, citations, judge_label, quote, source, quote_len, human_label`), lấy ngẫu nhiên trong các mệnh đề của mọi dòng, `human_label` rỗng.
  - `sample_answers(score_rows, answers, cases_by_id, n=30, seed=2026) -> list[dict]` (khoá `case_id, config, answer_text, acceptable_conclusion, judge_correct, human_correct`), chỉ lấy dòng đã trả lời và có `reasoning_correct` khác None.
  - `agreement(pairs: list[tuple[str, str]]) -> dict` với khoá `n`, `agreement`, `kappa` (Cohen).
  - CLI `python -m legal_verify.agreement export --tag <tag> --configs b0,b1,b1plus,b2,b3,b4 --out data/agreement` ghi `claims.csv`, `answers.csv`; `report --file data/agreement/claims.csv` in tỉ lệ đồng ý, κ, và tỉ lệ đồng ý theo nhóm độ dài câu trích (`<10`, `10–29`, `≥30` ký tự sau `normalize`).
  - `MIN_QUOTE_CHARS = 0` trong `scoring/judge.py`; `_quote_ok` và `verify.verify_claims` coi câu trích có `len(normalize(quote)) < MIN_QUOTE_CHARS` là sai. Giá trị thật do tác giả quyết sau khi xem `report`.

- [ ] **Step 1: Write the failing tests**

```python
def test_agreement_and_kappa():
    got = agreement([("s", "s"), ("s", "n"), ("n", "n"), ("n", "n")])
    assert got == {"n": 4, "agreement": 0.75, "kappa": 0.5}

def test_sampling_is_deterministic_and_capped():
    rows = [score_row(case_id=f"c{i}", claims=[{"text": f"t{i}", "citations": [], "label": "supported", "quote": "q", "source": "facts", "quote_ok": True}]) for i in range(5)]
    assert sample_claims(rows, n=50) == sample_claims(rows, n=50) and len(sample_claims(rows, n=50)) == 5

def test_min_quote_chars_rejects_short_quotes(monkeypatch, store):
    monkeypatch.setattr(judge, "MIN_QUOTE_CHARS", 10)
    assert not judge._quote_ok("20%/năm", "BLDS2015_Dieu468", make_case(), store, frozenset({"BLDS2015_Dieu468"}))
    assert judge._quote_ok("không được vượt quá 20%/năm", "BLDS2015_Dieu468", make_case(), store, frozenset({"BLDS2015_Dieu468"}))
```

- [ ] **Step 2: Run** `$PY -m pytest tests/test_agreement.py tests/test_judge.py -v` — Expected: FAIL.
- [ ] **Step 3: Implement**.
- [ ] **Step 4: Run** `$PY -m pytest -q` — Expected: PASS (mặc định `MIN_QUOTE_CHARS = 0` nên kết quả chấm cũ không đổi).
- [ ] **Step 5: Commit** `git commit -m "feat: judge-human agreement export/report and configurable minimum quote length"`

---

### Task 10: Chạy B2, B3, B4 trên tập dev và chọn τ (API thật, free tier)

**Files:**
- Modify: `docs/specs/2026-10-21-kltn-framework-design.md` (§4 số lượt gọi thực tế, §5 τ đã chọn và cách chọn), `README.md`

Không có test mới; đây là lần chạy thật. Free tier Gemini giới hạn theo phút và theo ngày: bộ chạy dừng khi gặp 429 và in lệnh nối tiếp, chạy lại lệnh đó khi quota phục hồi.

- [ ] **Step 1:** `for cfg in b2 b3 b4; do $PY -m legal_verify.run --config $cfg --split dev --tag dev-v1 --tau 0; done` — Expected: mỗi cấu hình `done=20` (có thể qua nhiều lần chạy nối tiếp).
- [ ] **Step 2:** `$PY -m legal_verify.score --split dev --tag dev-v1 --configs b0,b1,b1plus,b2,b3,b4` — Expected: `results/dev-v1/summary.md` có 6 hàng.
- [ ] **Step 3:** `$PY -m legal_verify.tau derive --tag dev-v1 --config b4 --taus 0,0.5,0.6,0.7,0.8,0.9,1`, chạy các lệnh `score` mà nó in ra, rồi `$PY -m legal_verify.tau report --tag dev-v1 --config b4` — Expected: `results/dev-v1/b4_tau_curve.md` và một τ được đề xuất theo `overall`.
- [ ] **Step 4:** Báo tác giả bảng 6 cấu hình, đường cong τ và τ đề xuất; tác giả chốt τ. Ghi τ và quy tắc chọn vào spec §5; ghi số lượt gọi trung bình thực tế của B2/B3/B4 vào spec §4.
- [ ] **Step 5: Commit** `git commit -m "docs: dev results for B2-B4, chosen tau, actual call counts"`

---

### Task 11: Bộ chạy Gemini Batch API (cần bật thanh toán)

**Files:**
- Create: `legal_verify/batch.py`
- Test: `tests/test_batch.py`

- [ ] **Step 0 (cổng):** Dừng và báo tác giả: bước này cần tài khoản Gemini đã bật thanh toán, kèm ước lượng số lượt gọi của lần chạy tập khoá (82 case × tổng lượt gọi trung bình của 9 cấu hình, lấy từ Task 10). Chỉ tiếp tục khi tác giả đồng ý.
- [ ] **Step 1 (spike):** Gửi thử 2 yêu cầu qua Batch API. Ưu tiên endpoint tương thích OpenAI của Gemini (upload file JSONL `purpose="batch"`, tạo batch `/v1/chat/completions`); nếu không được thì dùng REST gốc `models/{model}:batchGenerateContent` qua `httpx` (đổi `messages` sang `system_instruction` + `contents`, giữ `temperature: 0`). Ghi kết quả vào sổ ruling của Kế hoạch 2.

**Interfaces:**
- Consumes: `qa_bridge.LLM` (`_cache_path`, định dạng file cache `{"content": str}`), `run.done_ids`, định dạng dòng `answers.jsonl` của `run_cases` (gồm `trace["model"]`, `trace["k"]`).
- Produces:
  - `class PendingCall(Exception)` với thuộc tính `key` (đường dẫn cache), `messages`, `params`; **không** kế thừa `ValueError` hay `openai.APIError`.
  - `class CollectingLLM(LLM)`: `chat` trả từ cache nếu có, không thì ném `PendingCall`; `chat_json` như của `LLM` nhưng **không xoá** bản cache hỏng, để vòng sau không gửi lại đúng yêu cầu đó (tránh lặp vô hạn).
  - `run_batch(pipeline, cases, out_path, llm: CollectingLLM, transport, k=None, max_rounds=25) -> dict` với khoá `done`, `rounds`, `pending`: mỗi vòng chạy mọi case chưa xong; case xong thì ghi như `run_cases`; gom `PendingCall` (không trùng `key`); `transport(list[PendingCall]) -> dict[str, str]` trả nội dung theo `key`; ghi cache nguyên tử, bỏ nội dung rỗng; hết `max_rounds` thì trả số yêu cầu còn chờ.
  - CLI `python -m legal_verify.batch --config <cfg> --split locked --allow-locked [--k] [--tag] [--tau]`, dùng cùng guard tập khoá như `run.py`.

- [ ] **Step 2: Write the failing tests**

```python
def test_run_batch_fills_cache_round_by_round(tmp_path):
    # B1+ có 3 lượt gọi nối tiếp nên cần 3 vòng; transport giả trả lời theo câu vai trò
    stats = run_batch(SelfReflectPipeline(llm, retriever, 5), [make_case()], tmp_path / "a.jsonl", llm, FakeTransport(...))
    assert stats == {"done": 1, "rounds": 3, "pending": 0}

def test_invalid_reply_is_not_resubmitted(tmp_path):
    # transport trả "không phải json" cho lượt đầu: vòng sau chỉ gửi bản thử lại kèm lời nhắc JSON, không gửi lại bản đầu
    ...
    assert transport.submitted_keys_per_round[1] == [retry_key]

def test_run_batch_stops_after_max_rounds(tmp_path):
    assert run_batch(..., max_rounds=1)["pending"] > 0

def test_batch_answers_equal_sync_answers_when_cache_is_shared(tmp_path):
    # chạy đồng bộ với ScriptedClient để điền cache, rồi run_batch với transport ném lỗi nếu bị gọi: câu trả lời giống hệt
    ...
```

- [ ] **Step 3: Run** `$PY -m pytest tests/test_batch.py -v` — Expected: FAIL.
- [ ] **Step 4: Implement** `batch.py` với transport đã chọn ở Step 1.
- [ ] **Step 5: Run** `$PY -m pytest -q` — Expected: PASS. Chạy thử `--split dev` cho `b1` qua Batch với 2 case và so với câu trả lời đồng bộ đã có.
- [ ] **Step 6: Commit** `git commit -m "feat: Gemini Batch runner that fills the LLM cache round by round"`

---

## Ngoài phạm vi kế hoạch này

- Đóng băng tập khoá (`$PY -m legal_verify.cases freeze`, trước 30/11/2026) và lần chạy tập khoá một lần duy nhất cho 9 cấu hình (B0, B1, B1+, B2, B3, B4 và 4 ablation) qua Batch API: làm sau Task 10–11, khi tác giả đã chốt τ và đồng ý chi phí.
- Phân tích lỗi E1–E5, kiểm định thống kê, biểu đồ cho Chương 4.
- Bổ sung Nghị định/Thông tư vào kho: chỉ khi kết quả dev cho thấy bộ test thật sự cần (spec §11).
