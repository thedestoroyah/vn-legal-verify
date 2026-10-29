# Kế hoạch 1 — Nền móng, công cụ bộ test, B0/B1/B1+ và bộ chấm

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Dựng repo `vn-legal-verify` dùng lại `vn-legal-qa`, có công cụ soạn/kiểm/đóng băng bộ test, ba cấu hình B0/B1/B1+ và bộ chấm 4 tầng chạy được đầu-cuối trên tập dev.

**Phạm vi:** Kế hoạch 1/2. Kế hoạch 2 (viết sau khi Task 11 xong): B2, B3, B4, ablation, Gemini Batch API, đo độ khớp giám khảo–người (50 cặp NLI, 30 câu), khoảng tin cậy/kiểm định cặp, bổ sung Nghị định nếu bộ test cần.

**Architecture:** Package Python `legal_verify` trong `Graduation_Thesis/vn-legal-verify/`. `qa_bridge.py` là cửa duy nhất vào `vn-legal-qa` (thêm vào `sys.path`, không sửa repo đó). Mọi cấu hình cài giao diện `Pipeline.run(case) -> Answer` và xuất cùng một JSON; bộ chấm chỉ đọc `Answer` qua `render()` nên mọi cấu hình bị chấm như nhau. Kế hoạch 2 (tháng 12) thêm B2/B3/B4, ablation, Batch API và đo độ khớp giám khảo–người.

**Tech Stack:** Python 3.14, venv có sẵn của `vn-legal-qa` (openai, chromadb, sentence-transformers, rank-bm25, pytest); Gemini `gemini-3.1-flash-lite` qua endpoint chuẩn OpenAI; DeepSeek `deepseek-flash` (V4.1-Flash-1017) làm giám khảo.

**Spec:** `docs/specs/2026-10-21-kltn-framework-design.md`

## Global Constraints

- Mọi lệnh chạy từ `Graduation_Thesis/vn-legal-verify/`. `PY=../../IT_Project/vn-legal-qa/.venv/bin/python` (dùng lại venv DACNTT, không cài thêm gói; cần gói mới thì dừng lại, tạo venv riêng).
- Không sửa bất kỳ file nào trong `../../IT_Project/vn-legal-qa`.
- Model chính `gemini-3.1-flash-lite`, temperature 0; giám khảo DeepSeek `deepseek-flash`, temperature 0; ghi phiên bản thật của giám khảo vào mọi kết quả chấm.
- API key chỉ đọc từ biến môi trường / `.env` (đã gitignore), không bao giờ ghi trong mã.
- Mã trích dẫn dùng đúng định dạng của `vn-legal-qa`: `BLDS2015_Dieu468`, `LTM2005_Dieu306_Khoan1`. Bốn mã luật: `BLDS2015`, `LDN2020`, `LTM2005`, `BLLD2019`.
- Citation Precision/Recall tính ở cấp (luật, Điều) bằng `article_key`.
- Prompt của mọi cấu hình không được chứa `acceptable_conclusion`, `gold_citations`, `group`, `notes` hay bất kỳ nội dung nào của case khác.
- Không cấu hình nào được lọc/sửa trích dẫn ở bước chấm; bộ chấm đọc `render(answer)`.
- Tập `locked` chỉ chạy được khi `freeze.json` tồn tại và `frozen_violations()` rỗng.
- Docstring và comment viết tiếng Việt; tên biến, hàm, lớp tiếng Anh.
- k mặc định = 5 cho mỗi lượt truy xuất (chỉnh trên dev, qua `--k`).

## Review Focus

1. **Hết quota free tier giữa chừng (429 sau khi SDK thử lại)** → lần chạy dừng gọn, các case đã xong vẫn còn trong `answers.jsonl`, chạy lại tiếp tục từ case kế tiếp, không ghi case lỗi API thành "câu trả lời sai". Test: Task 7 `test_run_stops_on_api_error_and_resumes`.
2. **LLM trả JSON hỏng cả 2 lần** → `Answer.error="invalid_json"`, bộ chấm tính là đã trả lời và sai, không làm sập lần chạy. Test: Task 5 `test_direct_records_invalid_json`, Task 8 `test_error_answer_counts_as_wrong`.
3. **Model trích mã không có trong kho, sai định dạng hoặc chỉ ghi "Điều 468 BLDS" trong văn xuôi** → mã có ngoặc nhưng không tồn tại = E1; văn xuôi không có ngoặc không được tính là trích dẫn (đúng như prompt nền yêu cầu). Test: Task 8 `test_citation_scores_fabricated_and_prose`.
4. **Từ chối đúng ở ca thiếu căn cứ** → không có lỗi, không bị phạt Recall; **từ chối ở ca trả lời được** → tính vào FRR, không gán E1–E5. Test: Task 8 `test_classify_error_abstention_cases`.
5. **Câu trích bằng chứng của giám khảo khác văn bản chỉ ở khoảng trắng / dạng Unicode (NFC vs NFD) / hoa-thường** → vẫn được chấp nhận; câu diễn đạt lại → bị hạ xuống `not_enough`. Test: Task 9 `test_quote_check_normalizes_and_rejects_paraphrase`.

---

## File Structure

```
vn-legal-verify/
  .gitignore  .env.example  pytest.ini  README.md
  legal_verify/
    __init__.py
    qa_bridge.py        # cửa vào vn-legal-qa: sys.path, load_llm, load_retriever, re-export tiện ích
    store.py            # ArticleStore: tồn tại mã, toàn văn Điều, hiệu lực theo ngày (không tải model)
    cases.py            # schema Case, validate, split, freeze, stats + CLI
    seeds.py            # nhập câu gốc ALQAC + Zalo + CLI
    authoring.py        # LLM soạn nháp tình huống từ câu gốc + CLI
    prompts.py          # ROLES, prompt nền và prompt từng bước
    pipelines/
      __init__.py       # CONFIGS registry, build_pipeline
      base.py           # Answer, render, case_prompt, parse_final, format_context
      b0_direct.py  b1_rag.py  b1plus_reflect.py
    run.py              # chạy một cấu hình trên một split, nối tiếp được + CLI
    scoring/
      __init__.py
      metrics.py        # chỉ số bằng code: trích dẫn, truy xuất, từ chối, lỗi E1–E5, tổng hợp
      judge.py          # giám khảo LLM: NLI từng mệnh đề + chấm suy luận, kiểm câu trích
    score.py            # chấm answers.jsonl → scores.jsonl, summary + CLI
  data/
    seeds/seeds.jsonl            # sinh bởi seeds.py
    cases/cases.jsonl            # bộ test chính thức (tác giả soạn)
    cases/examples.jsonl         # 3 case mẫu chỉ để smoke test, không bao giờ vào thực nghiệm
    cases/freeze.json  cases/changelog.md
  results/<split>/<config>/{answers,scores}.jsonl, summary.json ; results/<split>/summary.md
  tests/  (không có __init__.py)
    conftest.py fakes.py test_*.py
```

---

### Task 1: Khung repo, cầu nối vn-legal-qa và ArticleStore

**Files:**
- Create: `.gitignore` (`.env`, `.cache/`, `__pycache__/`, `.pytest_cache/`), `.env.example`, `pytest.ini` (`[pytest]\npythonpath = .\ntestpaths = tests`), `README.md`, `legal_verify/__init__.py`, `legal_verify/qa_bridge.py`, `legal_verify/store.py`
- Test: `tests/test_store.py`, `tests/conftest.py`

**Interfaces:**
- Produces:
  - `qa_bridge.ROOT: Path` (gốc vn-legal-verify), `qa_bridge.QA_DIR: Path` (env `VN_LEGAL_QA_DIR`, mặc định `ROOT/"../../IT_Project/vn-legal-qa"` đã resolve).
  - `qa_bridge.ensure_qa_path() -> Path` — chèn `QA_DIR` vào đầu `sys.path`; `RuntimeError` nếu `QA_DIR/"src"` không tồn tại. Gọi khi import module.
  - Re-export: `LLM`, `parse_json` (từ `src.generation.llm`), `cited_ids` (`src.generation.citations`), `article_key`, `article_chunks` (`src.ingestion.legal_chunker`), `article_ranking`, `recall_at`, `mean` (`eval.metrics`).
  - `qa_bridge.load_llm(prefix: str) -> LLM` — `from_env(prefix, cache_dir=ROOT/".cache"/prefix.lower(), env_path=ROOT/".env")`.
  - `qa_bridge.load_retriever(variant="clause_header")` — gọi `load_retriever(variant, db_path=QA_DIR/"chroma_db")` bên trong `contextlib.chdir(QA_DIR)` (đường dẫn dữ liệu của vn-legal-qa là tương đối).
  - `store.ArticleStore(chunks: list[dict], laws: dict[str, dict])`; `ArticleStore.from_qa() -> ArticleStore` (đọc `QA_DIR/data/processed/chunks.jsonl`, `QA_DIR/data/raw/laws.json`); `.exists(cid: str) -> bool` (mã Khoản hoặc mã Điều); `.article_text(cid: str) -> str | None` (toàn văn Điều chứa mã, mở đầu `"{document} Điều N. {article_title}\n"`); `.in_force(law_id: str, date: str | None) -> bool` (`None` → `expiry_date is None`; còn lại `effective_date <= date` và (`expiry_date` None hoặc `date < expiry_date`)); `.law_ids: frozenset[str]`.

`.env.example`:
```
LLM_BASE_URL=https://generativelanguage.googleapis.com/v1beta/openai/
LLM_API_KEY=
LLM_MODEL=gemini-3.1-flash-lite
LLM_MIN_INTERVAL=4.2
JUDGE_BASE_URL=https://api.deepseek.com
JUDGE_API_KEY=
JUDGE_MODEL=deepseek-flash
# VN_LEGAL_QA_DIR=../../IT_Project/vn-legal-qa
```

- [ ] **Step 1: `git init` trong `vn-legal-verify/`, tạo các file cấu hình ở trên.**

- [ ] **Step 2: Viết test thất bại** (`tests/conftest.py` cung cấp fixture `store` dựng từ các chunk giả: `BLDS2015_Dieu468_Khoan1` (nội dung chứa "không được vượt quá 20%/năm của khoản tiền vay"), `BLDS2015_Dieu468_Khoan2`, `BLDS2015_Dieu357`, `LTM2005_Dieu306`, và `laws` có BLDS2015 `2017-01-01`/None, LTM2005 `2006-01-01`/None, `BLLD2012` `2013-05-01`/`2021-01-01`)

```python
def test_exists_accepts_clause_and_article_ids(store):
    assert store.exists("BLDS2015_Dieu468_Khoan1") and store.exists("BLDS2015_Dieu468")
    assert not store.exists("BLDS2015_Dieu999") and not store.exists("BLDS_Dieu468")

def test_article_text_joins_clauses(store):
    text = store.article_text("BLDS2015_Dieu468_Khoan2")
    assert text.startswith("Bộ luật Dân sự 2015 Điều 468.")
    assert "1. " in text and "2. " in text
    assert store.article_text("BLDS2015_Dieu999") is None

def test_in_force_window(store):
    assert store.in_force("BLDS2015", "2020-01-01") and not store.in_force("BLDS2015", "2016-12-31")
    assert not store.in_force("BLLD2012", "2021-01-01") and store.in_force("BLLD2012", "2020-12-31")
    assert store.in_force("BLDS2015", None) and not store.in_force("BLLD2012", None)

def test_from_qa_loads_four_laws():
    s = ArticleStore.from_qa()
    assert {"BLDS2015", "LDN2020", "LTM2005", "BLLD2019"} <= s.law_ids
    assert s.exists("LTM2005_Dieu319") and s.exists("BLDS2015_Dieu429")
```

- [ ] **Step 3: Chạy** `$PY -m pytest tests/test_store.py -v` → FAIL (ImportError).
- [ ] **Step 4: Cài `qa_bridge.py` và `store.py`** theo Interfaces (dùng `article_chunks` để ghép Khoản).
- [ ] **Step 5: Chạy lại** → 4 PASS.
- [ ] **Step 6: README** ghi: mục đích, quan hệ với vn-legal-qa (ghi công Hùng), lệnh `cp .env.example .env`, `set -x PY ...`, lệnh test. **Commit** `feat: scaffold vn-legal-verify with vn-legal-qa bridge and article store`.

---

### Task 2: Schema case, kiểm hợp lệ, chia tập, đóng băng

**Files:**
- Create: `legal_verify/cases.py`
- Test: `tests/test_cases.py`

**Interfaces:**
- Consumes: `ArticleStore.exists`, `.in_force`, `article_key`.
- Produces:
  - Hằng: `DOMAINS = {"dan_su","doanh_nghiep","thuong_mai","lao_dong"}`, `DOMAIN_LAW = {"dan_su":"BLDS2015","doanh_nghiep":"LDN2020","thuong_mai":"LTM2005","lao_dong":"BLLD2019"}`, `GROUPS = {"single_hop","multi_hop","conflict","insufficient"}`, `SOURCES = {"alqac","zalo","authored","conflict_pair","fact_removal"}`, `SPLITS = {"dev","locked"}`.
  - `@dataclass(frozen=True) Case`: `id: str, domain: str, group: str, question: str, facts: tuple[str, ...], event_date: str | None, gold_citations: tuple[str, ...], acceptable_conclusion: str, requires_abstention: bool, source: str, parent_id: str | None = None, checked_by: str | None = None, reviewer_checked: bool = False, notes: str = "", split: str | None = None`.
  - `load_cases(path: Path) -> list[Case]` (JSONL), `save_cases(cases, path) -> None`.
  - `validate(cases: list[Case], store: ArticleStore) -> list[str]` — mỗi lỗi dạng `"<id>: <mô tả>"`.
  - `assign_split(cases, n_dev=20, seed=2026) -> list[Case]` — chỉ gán cho case `split is None`; lấy dev phân tầng theo (domain, group) bằng `random.Random(seed)`; trả list mới.
  - `freeze(cases, path: Path) -> None` — ghi `{id: {"content": sha, "labels": sha}}` cho case `locked`; content = sha256 của JSON chuẩn hoá (`sort_keys`) gồm `question, facts, event_date, domain, group`; labels = `gold_citations, acceptable_conclusion, requires_abstention`.
  - `frozen_violations(cases, freeze_path, changelog_path) -> list[str]` — báo: case locked bị xoá/thêm, content đổi (cấm), labels đổi mà `id` không xuất hiện trong `changelog.md`.
  - `distribution(cases) -> dict[tuple[str, str], int]`.
  - CLI: `$PY -m legal_verify.cases {validate|split|freeze|stats} [--file data/cases/cases.jsonl]`; `validate` thoát mã 1 nếu có lỗi.

Luật kiểm hợp lệ (mỗi luật một test):
id trùng; domain/group/source/split ngoài tập cho phép; question rỗng; `event_date` không phải `YYYY-MM-DD`; mã gold không tồn tại; gold rỗng ở nhóm khác `insufficient`; `multi_hop` có ít hơn 2 Điều khác nhau; `group == "insufficient"` ⇔ `requires_abstention`; `source == "fact_removal"` ⇒ `parent_id` là id có trong tập và group `insufficient`; `group == "conflict"` ⇒ domain ≠ `dan_su`; có `event_date` ⇒ mọi luật trong gold `in_force` tại ngày đó.

- [ ] **Step 1: Viết test thất bại** — một test cho mỗi luật trên (dùng `make_case(**overrides)` trong `tests/fakes.py` tạo case hợp lệ), cộng:

```python
def test_valid_case_has_no_errors(store):
    assert validate([make_case()], store) == []

def test_assign_split_is_deterministic_and_stratified():
    cases = [make_case(id=f"c{i}", group=g) for i, g in enumerate(["single_hop", "multi_hop"] * 20)]
    a, b = assign_split(cases, n_dev=4), assign_split(cases, n_dev=4)
    assert [c.split for c in a] == [c.split for c in b]
    dev = [c for c in a if c.split == "dev"]
    assert len(dev) == 4 and {c.group for c in dev} == {"single_hop", "multi_hop"}

def test_freeze_detects_content_and_unlogged_label_changes(tmp_path):
    cases = [make_case(id="x1", split="locked"), make_case(id="x2", split="locked")]
    freeze(cases, tmp_path / "freeze.json")
    (tmp_path / "changelog.md").write_text("- x2: sửa kết luận theo Điều 4 LTM\n")
    edited = [replace(cases[0], question="khác"), replace(cases[1], acceptable_conclusion="mới")]
    v = frozen_violations(edited, tmp_path / "freeze.json", tmp_path / "changelog.md")
    assert any(s.startswith("x1:") for s in v) and not any(s.startswith("x2:") for s in v)
```

- [ ] **Step 2: Chạy** `$PY -m pytest tests/test_cases.py -v` → FAIL.
- [ ] **Step 3: Cài `cases.py`** theo Interfaces.
- [ ] **Step 4: Chạy lại** → PASS hết.
- [ ] **Step 5: Commit** `feat: case schema with validation, stratified split and freeze`.

---

### Task 3: Nhập câu gốc ALQAC và Zalo

**Files:**
- Create: `legal_verify/seeds.py`
- Test: `tests/test_seeds.py` (fixture: thư mục ALQAC giả tối giản trong `tmp_path`)

**Interfaces:**
- Consumes: `ArticleStore.exists`, `article_key`, `qa_bridge.QA_DIR`.
- Produces:
  - `LAW_ALIASES = {"Bộ luật dân sự": "BLDS2015", "91/2015/QH13": "BLDS2015", "45/2019/QH14": "BLLD2019"}`.
  - `@dataclass(frozen=True) Seed`: `seed_id: str, origin: str, question: str, answer: str, question_type: str, gold_citations: tuple[str, ...]`.
  - `alqac_seeds(alqac_dir: Path, store) -> list[Seed]` — đọc `ALQAC_2023|2024|2025/{train,public_test_GOLD,private_test_GOLD}.json` (file nào không có thì bỏ qua) và `additional_data/ALQAC_2022_training_data/question.json`; bỏ `question_type == "Trắc nghiệm"`; chỉ giữ câu mà **mọi** `relevant_articles` có `law_id` trong `LAW_ALIASES` và mã `f"{law}_Dieu{article_id}"` tồn tại; khử trùng theo văn bản (NFC, lower, gộp khoảng trắng); `origin` = `"alqac2022"`… ; `seed_id = f"{origin}:{question_id hoặc id}"`.
  - `zalo_seeds(qa_cases_path: Path, store) -> list[Seed]` — đọc `vn-legal-qa/eval/test_cases.json`, lấy `source == "zalo"`, gold là `article_key` của `gold_citations`.
  - CLI: `$PY -m legal_verify.seeds --alqac ../ALQAC --out data/seeds/seeds.jsonl` → in số câu theo luật.

- [ ] **Step 1: Viết test thất bại**

```python
def test_alqac_maps_laws_skips_mcq_and_unknown(alqac_dir, store):
    seeds = alqac_seeds(alqac_dir, store)
    assert {s.gold_citations for s in seeds} == {("BLDS2015_Dieu468",)}
    assert all(s.question_type != "Trắc nghiệm" for s in seeds)

def test_alqac_dedups_same_text_across_years(alqac_dir, store):
    assert len([s for s in alqac_seeds(alqac_dir, store) if "lãi suất" in s.question]) == 1
```
(fixture: 2022 có 1 câu BLDS Điều 468 + 1 câu luật hình sự `01/VBHN-VPQH`; 2024 có cùng câu Điều 468 viết hoa khác + 1 câu trắc nghiệm + 1 câu Điều 999.)

- [ ] **Step 2: Chạy** → FAIL. **Step 3: Cài `seeds.py`.** **Step 4: Chạy** → PASS.
- [ ] **Step 5: Chạy thật** `$PY -m legal_verify.seeds --alqac ../ALQAC --out data/seeds/seeds.jsonl` → kỳ vọng BLDS2015 khoảng 300–360, BLLD2019 khoảng 80, LDN2020 khoảng 20, LTM2005 = 0. Lệch xa thì dừng và báo.
- [ ] **Step 6:** Thêm `data/seeds/` vào `.gitignore` (dữ liệu dẫn xuất từ ALQAC, không phân phối lại). **Commit** `feat: import ALQAC and Zalo seed questions for the four laws`.

---

### Task 4: Soạn nháp tình huống từ câu gốc

**Files:**
- Create: `legal_verify/prompts.py` (khởi tạo), `legal_verify/authoring.py`
- Test: `tests/test_authoring.py`, `tests/fakes.py` (thêm `ScriptedClient`, `make_llm`)

**Interfaces:**
- Consumes: `Seed`, `ArticleStore.article_text`, `LLM.chat_json`, `DOMAIN_LAW`.
- Produces:
  - `prompts.ROLES: dict[str, str]` — câu mở đầu system prompt duy nhất cho mỗi bước (test giả nhận bước qua câu này). Task này thêm `"author"`.
  - `tests/fakes.py`: `ScriptedClient(**replies)` (mỗi role một hàng đợi trả lời, nhận role qua `messages[0]["content"].startswith(ROLES[role])`; ghi `seen` là list `(role, messages)`; phần tử hàng đợi là dict → trả JSON, str → trả nguyên văn, `RAISE_RATE_LIMIT` → ném `openai.RateLimitError`), `make_llm(tmp_path, **replies) -> LLM`, `FakeRetriever(results, articles)` (mỗi `search(query, k, date)` ghi `(query, k, date)` vào `searches` và trả danh sách kế tiếp), `make_case(**overrides)` (case `single_hop` dân sự hợp lệ, gold `BLDS2015_Dieu468`, `event_date="2023-03-01"`), `chunk(cid, content)`. Các task sau thêm vào đây đúng những helper test của mình dùng: `ANSWER_OK`, `ANSWER_ABSTAIN` (Task 5–6), `make_answer(**overrides)` (Task 8), `score_row(**overrides)`, `NO_CIT`, `OK_CIT` (Task 8), `V(label)`, `CLAIM_SUPPORTED_468` (Task 9–10).
  - `draft_case(seed: Seed, llm, store) -> dict` — một lượt `chat_json`; prompt gồm câu hỏi, đáp án, toàn văn Điều gold; yêu cầu JSON `{"question", "facts": [...], "event_date", "acceptable_conclusion"}`: tình huống 2–3 câu có ngày cụ thể nằm trong thời gian hiệu lực, kết thúc bằng câu hỏi. Trả dict đủ trường của `Case` với `id=f"draft_{seed_id}"`, `group="single_hop"`, `source` = `"zalo"` nếu origin zalo, ngược lại `"alqac"`, `domain` suy từ luật của gold, `requires_abstention=False`, `checked_by=None`, `split=None`, `notes=f"seed={seed_id}"`.
  - CLI: `$PY -m legal_verify.authoring --seeds data/seeds/seeds.jsonl --ids <id,...> | --sample N --law BLDS2015 --out data/cases/drafts.jsonl` (nối thêm, bỏ seed đã có trong out).

- [ ] **Step 1: Viết test thất bại**

```python
def test_draft_case_fields_and_prompt(tmp_path, store):
    llm = make_llm(tmp_path, author=[{"question": "Ngày 2023-03-01 A vay B... hỏi lãi?", "facts": ["A vay B"],
                                      "event_date": "2023-03-01", "acceptable_conclusion": "Theo Điều 468..."}])
    seed = Seed("alqac2022:q-1", "alqac2022", "Lãi suất tối đa?", "20%/năm", "Tự luận", ("BLDS2015_Dieu468",))
    d = draft_case(seed, llm, store)
    assert d["domain"] == "dan_su" and d["source"] == "alqac" and d["gold_citations"] == ["BLDS2015_Dieu468"]
    assert d["checked_by"] is None and d["split"] is None and validate([Case(**{**d, "facts": tuple(d["facts"]), "gold_citations": tuple(d["gold_citations"])})], store) == []
    assert "Điều 468" in llm.client.seen[0][1][-1]["content"]
```

- [ ] **Step 2–4:** chạy FAIL → cài → PASS.
- [ ] **Step 5: Commit** `feat: LLM-assisted scenario drafting from seed questions`.

---

### Task 5: Hợp đồng đầu ra chung và B0 Direct LLM

**Files:**
- Create: `legal_verify/pipelines/__init__.py`, `legal_verify/pipelines/base.py`, `legal_verify/pipelines/b0_direct.py`; Modify: `legal_verify/prompts.py`
- Test: `tests/test_pipelines_base.py`, `tests/test_b0.py`

**Interfaces:**
- Consumes: `Case`, `LLM.chat_json`, `cited_ids`, `ROLES`.
- Produces:
  - `prompts.LAW_TABLE` (4 mã luật + tên), `prompts.BASE_RULES` — luật chung cho **mọi** cấu hình: chỉ trích bằng mã trong ngoặc vuông `[BLDS2015_Dieu468]` / `[LTM2005_Dieu306_Khoan1]`, mã ngoài ngoặc không được tính; được phép từ chối khi thiếu căn cứ hoặc dữ kiện; schema đầu ra `{"claims": [{"text": str, "citations": [mã]}], "conclusion": str, "abstain": bool, "abstain_reason": str}`. `ROLES["answer"]`.
  - `@dataclass(frozen=True) Answer`: `case_id: str, config: str, claims: tuple[dict, ...], conclusion: str, abstained: bool, abstain_reason: str = "", error: str | None = None, trace: dict = field(default_factory=dict), seen_articles: tuple[str, ...] = (), first_retrieval: tuple[str, ...] = (), llm_requests: int = 0`; `Answer.to_dict()` / `Answer.from_dict(d)`.
  - `render(answer: Answer) -> str` — mỗi claim một dòng `"{text} [{mã, ...}]"` (không có mã thì không ngoặc), rồi `"Kết luận: {conclusion}"`; nếu `abstained` thêm dòng đầu `"KHÔNG ĐỦ CĂN CỨ: {abstain_reason}"`.
  - `case_prompt(case: Case) -> str` — chỉ gồm `question`, `facts`, `event_date`.
  - `parse_final(raw: dict) -> tuple[tuple[dict, ...], str, bool, str]` — thiếu khoá thì dùng rỗng/False; `citations` không phải list thì bỏ.
  - `format_context(chunks: list[dict]) -> str` — mỗi chunk `"[{chunk_id}] {document} {article} {article_title}: {content}"`.
  - `class Pipeline(Protocol): name: str; def run(self, case: Case) -> Answer`.
  - `DirectPipeline(llm)` (`name="b0"`): một lượt `chat_json` [system `ROLES["answer"] + BASE_RULES + "Không có văn bản tham chiếu; dùng hiểu biết của bạn."`, user `case_prompt`]; `ValueError` → `Answer(error="invalid_json", claims=(), conclusion="", abstained=False)`.
  - `pipelines.CONFIGS: dict[str, Callable[..., Pipeline]]` — Task này đăng ký `"b0"`.

- [ ] **Step 1: Viết test thất bại**

```python
def test_case_prompt_never_leaks_labels():
    c = make_case(acceptable_conclusion="KẾT_LUẬN_BÍ_MẬT", gold_citations=("BLDS2015_Dieu468",), notes="GHI_CHÚ", group="conflict")
    p = case_prompt(c)
    assert all(s not in p for s in ("KẾT_LUẬN_BÍ_MẬT", "BLDS2015_Dieu468", "GHI_CHÚ", "conflict"))

def test_render_brackets_and_abstention():
    a = Answer("c1", "b0", ({"text": "Lãi tối đa 20%", "citations": ["BLDS2015_Dieu468"]},), "Hợp lệ", True, "thiếu ngày vay")
    t = render(a)
    assert t.splitlines()[0] == "KHÔNG ĐỦ CĂN CỨ: thiếu ngày vay"
    assert "Lãi tối đa 20% [BLDS2015_Dieu468]" in t and cited_ids(t) == ["BLDS2015_Dieu468"]

def test_direct_parses_answer(tmp_path):
    llm = make_llm(tmp_path, answer=[{"claims": [{"text": "x", "citations": ["BLDS2015_Dieu468"]}], "conclusion": "y", "abstain": False}])
    a = DirectPipeline(llm).run(make_case())
    assert a.config == "b0" and a.claims[0]["citations"] == ["BLDS2015_Dieu468"] and a.error is None

def test_direct_records_invalid_json(tmp_path):
    a = DirectPipeline(make_llm(tmp_path, answer=["không phải json", "vẫn không"])).run(make_case())
    assert a.error == "invalid_json" and not a.abstained and a.claims == ()
```

- [ ] **Step 2–4:** FAIL → cài → PASS.
- [ ] **Step 5: Commit** `feat: shared answer contract and B0 direct LLM`.

---

### Task 6: B1 Naive RAG và B1+ tự phản tỉnh

**Files:**
- Create: `legal_verify/pipelines/b1_rag.py`, `legal_verify/pipelines/b1plus_reflect.py`; Modify: `legal_verify/prompts.py`, `legal_verify/pipelines/__init__.py`
- Test: `tests/test_b1.py`, `tests/test_b1plus.py`

**Interfaces:**
- Consumes: `Answer`, `case_prompt`, `format_context`, `parse_final`, `article_ranking`, retriever có `search(query, k, date)`.
- Produces:
  - `NaiveRagPipeline(llm, retriever, k=5)` (`name="b1"`): query = `question` + `" "` + `" ".join(facts)`; `chunks = retriever.search(query, k, date=case.event_date)`; một lượt `chat_json` [system `ROLES["answer"] + BASE_RULES`, user `format_context(chunks)` + `case_prompt`]; `first_retrieval = seen_articles = tuple(article_ranking(chunks))`; `trace={"retrieved": [chunk_id...]}`.
  - `SelfReflectPipeline(llm, retriever, k=5)` (`name="b1plus"`): bản nháp như B1 → lượt `ROLES["reflect"]` trả `{"irrelevant": [chunk_id], "unsupported_claims": [chỉ số claim], "should_abstain": bool, "notes": str}` (chính model tự chấm độ liên quan của ngữ cảnh và mức được hỗ trợ của từng claim, mô phỏng IsRel/IsSup của Self-RAG và bộ đánh giá của CRAG) → nếu cả ba trống/False thì giữ bản nháp; ngược lại lượt `ROLES["revise"]` với ngữ cảnh đã bỏ `irrelevant` + `notes`. **Không nhận và không gọi ArticleStore hay công cụ nào.** `trace={"retrieved", "draft", "reflection", "revised": bool}`.
  - Đăng ký `"b1"`, `"b1plus"` trong `CONFIGS`; `build_pipeline(name, llm, retriever, k)`.

- [ ] **Step 1: Viết test thất bại**

```python
def test_b1_passes_date_and_k_and_records_ranking(tmp_path):
    r = FakeRetriever([[chunk("BLDS2015_Dieu468_Khoan1"), chunk("BLDS2015_Dieu357")]])
    llm = make_llm(tmp_path, answer=[ANSWER_OK])
    a = NaiveRagPipeline(llm, r, k=3).run(make_case(event_date="2023-03-01"))
    assert r.searches[0][1:] == (3, "2023-03-01")
    assert a.first_retrieval == ("BLDS2015_Dieu468", "BLDS2015_Dieu357")
    assert "[BLDS2015_Dieu468_Khoan1]" in llm.client.seen[0][1][-1]["content"]

def test_b1plus_keeps_draft_when_reflection_clean(tmp_path):
    llm = make_llm(tmp_path, answer=[ANSWER_OK], reflect=[{"irrelevant": [], "unsupported_claims": [], "should_abstain": False, "notes": ""}])
    a = SelfReflectPipeline(llm, FakeRetriever([[chunk("BLDS2015_Dieu468")]])).run(make_case())
    assert a.trace["revised"] is False and llm.requests == 2

def test_b1plus_revises_without_irrelevant_context(tmp_path):
    llm = make_llm(tmp_path, answer=[ANSWER_OK],
                   reflect=[{"irrelevant": ["LTM2005_Dieu306"], "unsupported_claims": [0], "should_abstain": False, "notes": "claim 0 không có căn cứ"}],
                   revise=[ANSWER_ABSTAIN])
    a = SelfReflectPipeline(llm, FakeRetriever([[chunk("BLDS2015_Dieu468"), chunk("LTM2005_Dieu306")]])).run(make_case())
    revise_msg = llm.client.seen[2][1][-1]["content"]
    assert "[LTM2005_Dieu306]" not in revise_msg and "claim 0 không có căn cứ" in revise_msg
    assert a.abstained and a.trace["revised"] is True

def test_b1plus_has_no_tool_access():
    assert "store" not in inspect.signature(SelfReflectPipeline).parameters
```

- [ ] **Step 2–4:** FAIL → cài → PASS.
- [ ] **Step 5: Commit** `feat: B1 naive RAG and B1+ intrinsic self-reflection baselines`.

---

### Task 7: Bộ chạy nối tiếp được

**Files:**
- Create: `legal_verify/run.py`
- Test: `tests/test_run.py`

**Interfaces:**
- Consumes: `build_pipeline`, `load_cases`, `frozen_violations`, `Answer.to_dict`, `qa_bridge.load_llm`, `qa_bridge.load_retriever`.
- Produces:
  - `run_cases(pipeline, cases, out_path: Path, llm) -> dict` — bỏ case có `case_id` đã nằm trong `out_path`; mỗi case xong thì nối một dòng JSON và flush ngay; `llm_requests` = chênh lệch `llm.requests` trước/sau case; bắt `openai.APIError` (gồm `RateLimitError`) → **không ghi** case đó, dừng, trả `{"done": n, "skipped": m, "stopped": "<tên lỗi>: <thông điệp>"}`; xong hết thì `"stopped": None`.
  - CLI: `$PY -m legal_verify.run --config b1 --split dev [--cases data/cases/cases.jsonl] [--k 5] [--tag <tên>] [--allow-locked]` → `results/<tag>/<config>/answers.jsonl` (`tag` mặc định = split). Cuối lần chạy in `calls=<llm.calls> requests=<llm.requests>`. `--split locked` bắt buộc `--allow-locked` **và** `frozen_violations(...) == []`, ngược lại thoát mã 2 kèm danh sách vi phạm. Chỉ tải retriever khi cấu hình cần (`b0` thì không). Dừng do lỗi API thì in lệnh chạy lại và thoát mã 3.

- [ ] **Step 1: Viết test thất bại**

```python
def test_run_writes_and_skips_done(tmp_path):
    out = tmp_path / "answers.jsonl"
    llm = make_llm(tmp_path, answer=[ANSWER_OK, ANSWER_OK])
    p = DirectPipeline(llm)
    assert run_cases(p, [make_case(id="a"), make_case(id="b")], out, llm)["done"] == 2
    assert run_cases(p, [make_case(id="a"), make_case(id="b")], out, llm) == {"done": 0, "skipped": 2, "stopped": None}
    assert [json.loads(l)["llm_requests"] for l in out.read_text().splitlines()] == [1, 1]

def test_run_stops_on_api_error_and_resumes(tmp_path):
    out = tmp_path / "answers.jsonl"
    llm = make_llm(tmp_path, answer=[ANSWER_OK, RAISE_RATE_LIMIT])   # fakes: RAISE_RATE_LIMIT làm client ném openai.RateLimitError
    stats = run_cases(DirectPipeline(llm), [make_case(id="a"), make_case(id="b")], out, llm)
    assert stats["done"] == 1 and stats["stopped"].startswith("RateLimitError")
    assert [json.loads(l)["case_id"] for l in out.read_text().splitlines()] == ["a"]

def test_cli_refuses_locked_without_valid_freeze(tmp_path, monkeypatch):
    ...  # cases.jsonl có 1 case locked, không có freeze.json → main([...,"--split","locked","--allow-locked"]) trả 2
```

- [ ] **Step 2–4:** FAIL → cài → PASS.
- [ ] **Step 5: Commit** `feat: resumable runner with locked-split guard`.

---

### Task 8: Chỉ số bằng code (trích dẫn, truy xuất, từ chối, lỗi E1–E5, tổng hợp)

**Files:**
- Create: `legal_verify/scoring/__init__.py`, `legal_verify/scoring/metrics.py`
- Test: `tests/test_metrics.py`

**Interfaces:**
- Consumes: `render`, `cited_ids`, `article_key`, `recall_at`, `mean`, `ArticleStore.exists`.
- Produces:
  - `citation_scores(answer_text: str, gold: tuple[str, ...], store) -> dict` — `{"cited": [mã Điều không trùng], "fabricated": [mã có ngoặc nhưng không tồn tại], "precision": float | None, "recall": float}`; precision = |cited tồn tại ∩ gold Điều| / |cited| (None nếu không trích gì; mã bịa vẫn nằm trong mẫu số); recall = |cited ∩ gold Điều| / |gold Điều| (0.0 nếu gold rỗng).
  - `retrieval_scores(first_retrieval, gold, k) -> tuple[float | None, float | None]` — (Recall@k, Precision@k) cấp Điều; (None, None) nếu không truy xuất hoặc gold rỗng.
  - `abstention_outcome(case, answer) -> str` — `"correct_abstain" | "false_accept" | "false_abstain" | "answered"` (`error` vẫn tính là đã trả lời).
  - `classify_error(case, answer, cit: dict, verdicts, reasoning_correct: bool | None) -> str | None` — theo thứ tự:
    ```
    requires_abstention: "E5" nếu đã trả lời, ngược lại None
    abstained (ca trả lời được): None   # tính vào FRR
    cit["fabricated"]: "E1"
    có verdict mà mọi mã nó dẫn đều tồn tại, ít nhất một mã ∉ gold, và label != "supported": "E2"
    reasoning_correct is False và group == "conflict": "E4"
    reasoning_correct is False và cit["recall"] > 0: "E3"
    reasoning_correct is False: "OTHER"
    còn lại: None
    ```
  - `aggregate(rows: list[dict]) -> dict` — đầu vào là các dòng `scores.jsonl` (Task 10); đầu ra: `n, coverage, far, frr, selective_accuracy, reasoning_accuracy, citation_precision, citation_recall, f_claim, retrieval_recall, retrieval_precision, mean_seen_articles, mean_llm_requests, errors: {E1..E5, OTHER}`. Định nghĩa: coverage = đã trả lời / n; FAR = đã trả lời / số ca `requires_abstention`; FRR = đã từ chối / số ca trả lời được; reasoning_accuracy = số ca trả lời được mà `reasoning_correct` / số ca trả lời được (từ chối = sai); selective_accuracy = số ca trả lời được và đúng / số ca đã trả lời (trả lời ở ca phải từ chối = sai); precision/recall/f_claim lấy trung bình trên ca đã trả lời, bỏ None; mẫu số bằng 0 → None.

- [ ] **Step 1: Viết test thất bại**

```python
def test_citation_scores_fabricated_and_prose(store):
    t = "Lãi tối đa [BLDS2015_Dieu468_Khoan1] theo Điều 357 BLDS và [BLDS2015_Dieu999]"
    c = citation_scores(t, ("BLDS2015_Dieu468", "BLDS2015_Dieu357"), store)
    assert c["fabricated"] == ["BLDS2015_Dieu999"] and c["precision"] == 0.5 and c["recall"] == 0.5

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

def test_error_answer_counts_as_wrong():
    rows = [score_row(answered=True, reasoning_correct=False, error="invalid_json")]
    s = aggregate(rows)
    assert s["coverage"] == 1.0 and s["reasoning_accuracy"] == 0.0

def test_aggregate_far_frr():
    rows = [score_row(requires_abstention=True, answered=True), score_row(requires_abstention=True, answered=False),
            score_row(answered=False), score_row(answered=True, reasoning_correct=True)]
    s = aggregate(rows)
    assert (s["far"], s["frr"], s["coverage"], s["selective_accuracy"]) == (0.5, 0.5, 0.5, 0.5)
```

- [ ] **Step 2–4:** FAIL → cài → PASS.
- [ ] **Step 5: Commit** `feat: code-level metrics, abstention outcomes and error taxonomy`.

---

### Task 9: Giám khảo LLM (NLI từng mệnh đề, chấm suy luận, kiểm câu trích)

**Files:**
- Create: `legal_verify/scoring/judge.py`; Modify: `legal_verify/prompts.py` (`ROLES["judge_claims"]`, `ROLES["judge_reasoning"]`)
- Test: `tests/test_judge.py`

**Interfaces:**
- Consumes: `render`, `case_prompt`, `cited_ids`, `ArticleStore.article_text`, `LLM.chat_json`.
- Produces:
  - `@dataclass(frozen=True) ClaimVerdict`: `text: str, citations: tuple[str, ...], label: str, quote: str, source: str, quote_ok: bool` (`label ∈ {"supported","contradicted","not_enough"}`, `source` = mã Điều hoặc `"facts"`).
  - `normalize(s: str) -> str` — NFC, lower, gộp mọi khoảng trắng thành một dấu cách, bỏ ngoặc kép/dấu câu ở hai đầu.
  - `judge_claims(llm, case, answer_text: str, store) -> tuple[ClaimVerdict, ...]` — **một** lượt: đưa câu trả lời, `case_prompt(case)`, toàn văn mọi Điều được trích (mã tồn tại); yêu cầu tự tách câu trả lời thành mệnh đề nguyên tử, mỗi mệnh đề có `citations`, `label`, `quote` (trích nguyên văn), `source`. Code kiểm: `normalize(quote)` phải là chuỗi con của `normalize(article_text(source))` hoặc của `normalize(case_prompt(case))` khi `source == "facts"`; không khớp → `label="not_enough"`, `quote_ok=False`. JSON hỏng → để `ValueError` của `chat_json` lan lên (Task 10 bắt).
  - `judge_reasoning(llm, case, answer_text, store) -> tuple[bool, str]` — đưa `acceptable_conclusion` + toàn văn các Điều gold + câu trả lời; JSON `{"correct": bool, "reason": str}`.
  - `f_claim(verdicts) -> float | None` — tỉ lệ `supported`; None nếu rỗng.
  - `model_version(llm) -> str` — một lượt `llm.client.chat.completions.create(model=llm.model, messages=[{"role": "user", "content": "ping"}], max_tokens=1)`, trả `resp.model` (không cache).

- [ ] **Step 1: Viết test thất bại**

```python
def test_quote_check_normalizes_and_rejects_paraphrase(tmp_path, store):
    art = store.article_text("BLDS2015_Dieu468")          # fixture chứa "không được vượt quá 20%/năm"
    exact = unicodedata.normalize("NFD", "KHÔNG ĐƯỢC  vượt quá\n20%/năm")
    llm = make_llm(tmp_path, judge_claims=[{"claims": [
        {"text": "a", "citations": ["BLDS2015_Dieu468"], "label": "supported", "quote": exact, "source": "BLDS2015_Dieu468"},
        {"text": "b", "citations": ["BLDS2015_Dieu468"], "label": "supported", "quote": "tối đa hai mươi phần trăm", "source": "BLDS2015_Dieu468"}]}])
    v = judge_claims(llm, make_case(), "a [BLDS2015_Dieu468]. b [BLDS2015_Dieu468]", store)
    assert [x.label for x in v] == ["supported", "not_enough"] and v[0].quote_ok and not v[1].quote_ok

def test_judge_claims_sends_full_article_text(tmp_path, store):
    llm = make_llm(tmp_path, judge_claims=[{"claims": []}])
    judge_claims(llm, make_case(), "x [BLDS2015_Dieu468_Khoan1]", store)
    assert store.article_text("BLDS2015_Dieu468") in llm.client.seen[0][1][-1]["content"]

def test_judge_reasoning_uses_gold_not_answer_citations(tmp_path, store):
    llm = make_llm(tmp_path, judge_reasoning=[{"correct": True, "reason": "khớp"}])
    case = make_case(gold_citations=("LTM2005_Dieu306",), acceptable_conclusion="Áp dụng Điều 306 LTM")
    assert judge_reasoning(llm, case, "y [BLDS2015_Dieu468]", store) == (True, "khớp")
    msg = llm.client.seen[0][1][-1]["content"]
    assert "Áp dụng Điều 306 LTM" in msg and store.article_text("LTM2005_Dieu306") in msg

def test_f_claim():
    assert f_claim(()) is None and f_claim((V("supported"), V("not_enough"))) == 0.5
```

- [ ] **Step 2–4:** FAIL → cài → PASS.
- [ ] **Step 5: Commit** `feat: LLM judge with claim-level NLI, quote verification and reasoning check`.

---

### Task 10: Lệnh chấm và bảng tổng hợp

**Files:**
- Create: `legal_verify/score.py`
- Test: `tests/test_score.py`

**Interfaces:**
- Consumes: Task 8 và Task 9, `Answer.from_dict`, `load_cases`, `qa_bridge.load_llm("JUDGE")`, `ArticleStore.from_qa`.
- Produces:
  - `score_answer(case, answer, store, judge, k) -> dict` — dòng `scores.jsonl`: `case_id, config, group, domain, requires_abstention, answered, abstention_outcome, error, citation (dict), retrieval_recall, retrieval_precision, claims (list verdict dict), f_claim, reasoning_correct, reasoning_reason, error_type, seen_articles (số), llm_requests, judge_error`. Không gọi giám khảo khi đã từ chối; không gọi `judge_reasoning` khi `requires_abstention`; `answer.error` → `reasoning_correct=False`, không gọi giám khảo; `ValueError` từ giám khảo → `judge_error="invalid_json"`, `reasoning_correct=None` (dòng bị loại khỏi mẫu số suy luận và được đếm riêng trong summary là `judge_failures`).
  - CLI: `$PY -m legal_verify.score --split dev [--cases ...] [--configs b0,b1,b1plus] [--k 5] [--tag <tên>]` → với mỗi config: `results/<tag>/<config>/scores.jsonl` (nối tiếp được như runner, cùng cách dừng khi `openai.APIError`) và `summary.json` (= `aggregate` + `{"judge_model": model_version(...), "main_model": env LLM_MODEL, "scored_at": ISO time, "cases_file_sha256": ...}`); rồi `results/<tag>/summary.md`; cuối lần chạy in `calls=... requests=...` của giám khảo — một bảng, mỗi hàng một config, cột theo thứ tự: Coverage, FAR, FRR, Selective Acc, Reasoning Acc, Cit P, Cit R, F_claim, Recall@k, Precision@k, Điều đã đọc TB, Lượt LLM TB, E1–E5, OTHER; số định dạng 3 chữ số thập phân, None → `—`.

- [ ] **Step 1: Viết test thất bại**

```python
def test_score_answer_skips_judge_on_abstention(tmp_path, store):
    judge = make_llm(tmp_path)                      # không kịch bản: gọi là KeyError
    row = score_answer(make_case(group="insufficient", requires_abstention=True), make_answer(abstained=True), store, judge, 5)
    assert row["abstention_outcome"] == "correct_abstain" and row["error_type"] is None

def test_score_answer_full_path(tmp_path, store):
    judge = make_llm(tmp_path, judge_claims=[{"claims": [CLAIM_SUPPORTED_468]}], judge_reasoning=[{"correct": False, "reason": "sai chiều"}])
    case = make_case(group="conflict", domain="thuong_mai", gold_citations=("BLDS2015_Dieu468",))
    row = score_answer(case, make_answer(claims=({"text": "x", "citations": ["BLDS2015_Dieu468"]},)), store, judge, 5)
    assert row["f_claim"] == 1.0 and row["reasoning_correct"] is False and row["error_type"] == "E4"

def test_summary_md_has_one_row_per_config(tmp_path):
    ...  # ghi 2 summary.json giả → write_summary_md(...) → 2 hàng dữ liệu, None hiển thị "—"
```

- [ ] **Step 2–4:** FAIL → cài → PASS.
- [ ] **Step 5: Commit** `feat: scoring CLI with per-config summaries and comparison table`.

---

### Task 11: Smoke test đầu-cuối với API thật

**Files:**
- Create: `data/cases/examples.jsonl` (3 case: một bước BLDS Điều 468 lãi suất; xung đột thời hiệu LTM Điều 319 vs BLDS Điều 429, domain `thuong_mai`; thiếu căn cứ — bồi thường mà không nêu thiệt hại thực tế), split `dev`, `notes="smoke-only"`. **Ba case này không bao giờ được đưa vào `cases.jsonl`.**
- Modify: `README.md` (mục "Chạy thử")

- [ ] **Step 1:** `$PY -m legal_verify.cases validate --file data/cases/examples.jsonl` → không lỗi.
- [ ] **Step 2:** Tác giả tạo `.env` từ `.env.example` (key Gemini mới, key DeepSeek). Kiểm DeepSeek: `$PY -c "from legal_verify.qa_bridge import load_llm; from legal_verify.scoring.judge import model_version; print(model_version(load_llm('JUDGE')))"` → in tên phiên bản (kỳ vọng chứa `V4.1-Flash` hoặc tương tự). Không ra phiên bản mong đợi thì dừng, báo tác giả.
- [ ] **Step 3:** Chạy `$PY -m legal_verify.run --config <b0|b1|b1plus> --split dev --cases data/cases/examples.jsonl --tag examples` → 3 file `answers.jsonl` mỗi file 3 dòng, `error` đều null.
- [ ] **Step 4:** `$PY -m legal_verify.score --split dev --cases data/cases/examples.jsonl --tag examples` → `results/examples/summary.md` có 3 hàng. Đọc tay: trace B1+ có `reflection`; ca thiếu căn cứ có `abstention_outcome` hợp lý; `judge_model` được ghi.
- [ ] **Step 5:** Chạy lại cả hai lệnh lần nữa → dòng cuối in `calls=0` (trừ 1 lượt `model_version` của giám khảo, không cache).
- [ ] **Step 6:** Chạy toàn bộ test `$PY -m pytest -q` → PASS. **Commit** `chore: end-to-end smoke run on example cases`.

---

### Task 12: Cập nhật đề cương theo thiết kế

**Files:**
- Modify: `../Đề cương KLTN.md` (mục 7, 9, 11); không sửa file `.docx` (tác giả tự chép sang)

- [ ] **Step 1: Mục 7** — thêm đoạn về bài *Cross-Lingual Legal QA for Vietnamese Labour Law: Retrieval, Translation, and Verifier-Guided Correction* (NLLP 2026, arXiv:2609.27376) vào Nhóm 2; thêm hàng vào ma trận khoảng trống (Tool ✓, Multi-Agent X, Legal ✓, Tiếng Việt Một phần — truy vấn tiếng Anh, Claim-level ✓, Citation ✓, Abstention X); sửa tuyên bố khoảng trống theo spec §8; thêm mục tài liệu tham khảo.
- [ ] **Step 2: Mục 9** — ma trận baseline thêm `B1+` (tự phản tỉnh nội tại, mô phỏng Self-RAG/CRAG bằng prompt, không công cụ); ghi rõ các baseline mô phỏng nguyên lý bằng prompt trên cùng mô hình nền.
- [ ] **Step 3: Mục 11** — thay "chứng minh hiệu năng vượt trội" và "kiểm chứng thành công 4 giả thuyết" bằng "đánh giá mức độ dữ liệu ủng hộ hoặc bác bỏ H1–H4"; dời mốc theo spec §10.
- [ ] **Step 4:** Tác giả đọc lại và duyệt các thay đổi (không commit — thư mục này không phải git repo).
