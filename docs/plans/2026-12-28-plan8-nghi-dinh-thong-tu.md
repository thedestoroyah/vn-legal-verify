# Kế hoạch 8: thử khung khi kho có thêm nghị định, thông tư — Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

> **Trạng thái (28/12/2026):** tác giả đã duyệt thiết kế. Task 1–6 làm được ngay. **Task 7 là cổng chờ người:** 32 tình huống phải được tác giả và người học Luật kiểm rồi đóng băng, sau đó mới được chạy Task 8.

**Goal:** Đo hai việc: khi kho thiếu nghị định, thông tư thì khung có biết là mình thiếu căn cứ hay trả lời sai; và thêm 8 văn bản dưới luật vào kho thì trả lời đúng thêm được bao nhiêu.

**Architecture:** Kho luật được chọn bằng biến môi trường `LEGAL_CORPUS`; không đặt thì mọi thứ y như cũ, kể cả từng byte của prompt. Kho mở rộng là một thư mục cùng bố cục với kho cũ, có thêm trường `parent_law` nối nghị định với luật nó hướng dẫn. Bảng văn bản trong prompt, bộ lọc của tác nhân và khối thứ bậc đều suy ra từ trường đó. Chạy cùng cấu hình trên cả hai kho rồi so theo cặp.

**Tech Stack:** Python 3.14, pytest, ChromaDB, BGE-M3 (CPU), `gemini-3.1-flash-lite` (khoá miễn phí), DeepSeek `deepseek-flash`.

**Spec:** `docs/specs/2026-12-28-plan8-nghi-dinh-thong-tu-design.md`

## Global Constraints

- Mọi lệnh chạy từ gốc cây làm việc, `PYTHONPATH=.`, bằng `.venv/bin/python` của cây chính. Không đọc, in hay chép khoá trong `.env`. Không dùng khoá trả phí `LLM_API_KEY`.
- **Task 1–6 làm ở worktree `.worktrees/plan8`, nhánh `plan8-decrees`.** Chỉ gộp vào `main` khi Kế hoạch 7 xong Task 5 (đủ V1–V4), vì chuỗi của kế hoạch đó nạp mã từ cây chính.
- Không sửa `vendor/`. Không đổi kho, tình huống, nhãn hay kết quả của 150 tình huống cũ; không chạy tập kiểm thử cũ trên kho mới.
- Kho mặc định: prompt không đổi một byte (mã băm chốt ở Task 2), `corpus_id()` vẫn là `e4dcf92b8a36`.
- Mã văn bản theo dạng `[A-Z]+\d{4}`: `NDLD2020`, `NDHUU2020`, `TTHDLD2020`, `TTCTN2020`, `NDKM2018`, `NDLOG2017`, `NDBD2021`, `NDDKDN2021`.
- **Không gọi mô hình trên 32 tình huống trước khi đóng băng.** Thử mã bằng hai tình huống mẫu riêng (Task 6).
- Phép so: Holm trên đúng ba p (N1, N2, N3), α = 0,05, kiểm định dấu chính xác theo cụm, bootstrap 10.000 lần, seed 2026.
- Chỉ một tiến trình nạp mô hình truy xuất tại một thời điểm (khoảng 5 GB RAM).
- Không viết "đã phủ văn bản dưới luật". Báo tác giả trước khi sửa khoá luận. Không push. Docstring, comment tiếng Việt.

## Review Focus

1. Quên đặt `LEGAL_CORPUS` khi chạy hoặc chấm: phép so hai kho sai mà không báo. Vết ghi mã kho, bộ phân tích từ chối khi hai tag cùng một kho hoặc một tag lẫn hai kho; bộ chấm từ chối khi kho thiếu Điều căn cứ. Test ở Task 1, Task 4.
2. `LEGAL_CORPUS` trỏ nhầm thư mục: phải báo lỗi rõ, không lặng lẽ dùng kho cũ. Test ở Task 1.
3. Kho mặc định bị đổi prompt vì sửa chung một chỗ: cache và mọi số đã báo mất hiệu lực. Mã băm bốn prompt ở Task 2.
4. Mệnh đề đã trích đúng nghị định mà vẫn bị khối thứ bậc báo xung đột với chính nghị định đó: sửa vòng vô ích. Test ở Task 3.
5. Sự việc sau 01/07/2025, khi NĐ 01/2021 đã hết hiệu lực: không được truy xuất hay coi là căn cứ dùng được. Test ở Task 1.

## File Structure

| File | Trách nhiệm |
|---|---|
| `legal_verify/qa_bridge.py` | Kho đang dùng: `CORPUS_DIR`, `LAWS`, `corpus_id()` |
| `legal_verify/store.py`, `run.py`, `score.py` | Đọc kho đang dùng; ghi mã kho vào vết; chặn chấm nhầm kho |
| `legal_verify/prompts.py` | `law_table(laws)`, `hierarchy_rules(laws)` |
| `legal_verify/pipelines/common.py`, `debate.py`, `hierarchy.py` | `with_sub_laws`, bộ lọc của tác nhân, đích đối chiếu của khối thứ bậc |
| `legal_verify/analysis/sub_law.py` | N1–N3 và các bảng mô tả |
| `data/duoi_luat/dung_kho.py` | Dựng `data/duoi_luat/kho/` (không theo dõi trong git) |
| `docs/thesis/coverage_by_k.py` | Đo độ phủ truy xuất trên tập phát triển, kho nào cũng chạy được |
| `data/duoi_luat/{examples,cases}.jsonl`, `freeze.json`, `changelog.md` | Tình huống mẫu; 32 tình huống sau khi duyệt |

---

### Task 1: Chọn kho bằng `LEGAL_CORPUS` và ghi mã kho vào vết

**Files:**
- Modify: `legal_verify/qa_bridge.py` (sau `ensure_qa_path`, và `load_retriever`), `legal_verify/store.py` (`from_qa`), `legal_verify/run.py` (`run_cases`), `legal_verify/score.py` (`main`, `_score_all`)
- Test: tạo `tests/test_corpus.py`; sửa `tests/test_run.py`, `tests/test_score.py`

**Interfaces:**
- Produces: `qa_bridge.read_laws(corpus_dir: Path) -> dict`; `qa_bridge.CORPUS_DIR: Path`; `qa_bridge.LAWS: dict[str, dict]`; `qa_bridge.corpus_id() -> str` (12 ký tự đầu của sha256 `chunks.jsonl`); `trace["corpus"]: str` trong `answers.jsonl`.

- [x] **Step 1: Viết test hỏng**

```python
# tests/test_corpus.py
CHUNK = {"law_id": "NDDKDN2021", "document": "Nghị định 01/2021/NĐ-CP", "article": "Điều 66", "article_title": "Tạm ngừng kinh doanh",
         "clause": None, "chunk_id": "NDDKDN2021_Dieu66", "content": "Mỗi lần thông báo không quá một năm.",
         "effective_date": "2021-01-04", "expiry_date": "2025-07-01"}
LAW = {"document": CHUNK["document"], "effective_date": "2021-01-04", "expiry_date": "2025-07-01", "parent_law": "LDN2020"}
# _corpus(folder): ghi data/raw/laws.json = {"NDDKDN2021": LAW} và data/processed/chunks.jsonl = CHUNK vào folder

def test_default_corpus_is_the_vendored_copy():
    assert qa_bridge.CORPUS_DIR == qa_bridge.QA_DIR.resolve() and qa_bridge.corpus_id() == "e4dcf92b8a36"
    assert set(qa_bridge.LAWS) == {"BLDS2015", "BLLD2012", "BLLD2019", "LDN2020", "LTM2005"}

def test_read_laws_rejects_a_folder_that_is_not_a_corpus(tmp_path):
    with pytest.raises(RuntimeError, match="LEGAL_CORPUS"):
        qa_bridge.read_laws(tmp_path)

def test_legal_corpus_env_switches_store_and_corpus_id(tmp_path):  # tiến trình con, vì kho chốt lúc import
    code = ("from legal_verify import qa_bridge; from legal_verify.store import ArticleStore; s = ArticleStore.from_qa(); "
            "print(sorted(s.law_ids), s.in_force('NDDKDN2021', '2025-06-30'), s.in_force('NDDKDN2021', '2025-07-01'), qa_bridge.corpus_id())")
    # chạy code với env LEGAL_CORPUS=tmp_path, cwd=ROOT
    assert out.split("] ")[1].split()[:2] == ["True", "False"] and "e4dcf92b8a36" not in out

# tests/test_run.py, thêm vào test đọc trace["model"], trace["k"]
    assert trace["corpus"] == run.qa_bridge.corpus_id()

# tests/test_score.py
def test_cli_stops_before_judging_when_the_corpus_lacks_a_gold_article(cli, capsys, monkeypatch):
    # cases.jsonl có case dev với gold_citations=("NDKM2018_Dieu7",); load_llm bị thay bằng pytest.fail
    assert run_cli(cases_file, "--configs", "b0") == 2
    assert "LEGAL_CORPUS" in capsys.readouterr().err
```

- [x] **Step 2:** Run: `.venv/bin/python -m pytest -q tests/test_corpus.py tests/test_run.py tests/test_score.py`. Expected: các test mới FAIL vì chưa có `CORPUS_DIR`, `trace["corpus"]`.
- [x] **Step 3:** Cài đặt. `CORPUS_DIR = Path(os.environ.get("LEGAL_CORPUS") or QA_DIR).resolve()`; `read_laws` ném `RuntimeError` có chữ `LEGAL_CORPUS` khi thiếu `data/raw/laws.json` hoặc `data/processed/chunks.jsonl`; `load_retriever` chdir vào `CORPUS_DIR` và dùng `CORPUS_DIR/chroma_db`, thư mục cache vẫn tên `<variant>-<corpus_id()>`. Bộ chấm dựng kho trong `main`, trước khi tải giám khảo.
- [x] **Step 4:** Chạy lại lệnh ở Step 2, rồi cả bộ `pytest -q`. Expected: tất cả PASS.
- [x] **Step 5:** Commit: `feat: LEGAL_CORPUS selects the law corpus, answers record which one was used`

### Task 2: Prompt và bộ lọc của tác nhân theo kho

**Files:**
- Modify: `legal_verify/prompts.py` (`LAW_TABLE`), `legal_verify/pipelines/common.py`, `legal_verify/debate.py` (`_law_filter`)
- Test: `tests/test_corpus.py`

**Interfaces:**
- Consumes: `qa_bridge.LAWS` (Task 1).
- Produces: `prompts.law_table(laws: dict) -> str`; `common.with_sub_laws(law_ids: frozenset) -> frozenset` (đọc `qa_bridge.LAWS` lúc gọi).

- [x] **Step 1: Viết test hỏng**

```python
SUB = {**qa_bridge.LAWS, "NDKM2018": {"document": "Nghị định 81/2018/NĐ-CP về hoạt động xúc tiến thương mại", "parent_law": "LTM2005"},
       "NDBD2021": {"document": "Nghị định 21/2021/NĐ-CP về bảo đảm thực hiện nghĩa vụ", "parent_law": "BLDS2015"}}
FROZEN = {"BASE_RULES": "f7754f964aad391192d5ba0b21ce51114485dda647efecf0ca6090046f6adab9",
          "AGENT_RULES": "fb59486e97620b6d11162dd71a8e8040218275e9f0a01c1b6044f5116dc8fa1e",
          "CRITIC_RULES": "191806a378957d4d3c3859cba4794de635b8398c2be486ae51062c1bb7a22319",
          "HIERARCHY_RULES": "22dd3e413f91810b0d4f1a6f7c2030cd8448ab541e8d271be9ab0ff49c8b80d3"}

def test_default_corpus_prompts_are_byte_identical():
    assert {n: hashlib.sha256(getattr(prompts, n).encode()).hexdigest() for n in FROZEN} == FROZEN

def test_law_table_lists_sub_laws_after_the_statutes():
    assert prompts.law_table(SUB) == prompts.LAW_TABLE + (
        "- NDKM2018: Nghị định 81/2018/NĐ-CP về hoạt động xúc tiến thương mại\n"
        "- NDBD2021: Nghị định 21/2021/NĐ-CP về bảo đảm thực hiện nghĩa vụ\n")

def test_agents_read_the_sub_laws_of_their_own_statutes(monkeypatch):
    assert _law_filter("general", None) == {"BLDS2015"}
    monkeypatch.setattr(qa_bridge, "LAWS", SUB)
    assert _law_filter("general", None) == {"BLDS2015", "NDBD2021"}
    assert _law_filter("special", {"relation": "thuong_mai"}) == {"LTM2005", "NDKM2018"}
    assert _law_filter("special", None) == {"LTM2005", "LDN2020", "BLLD2019", "NDKM2018"}
    assert _law_filter("critic", None) is None
```

- [x] **Step 2:** Run: `.venv/bin/python -m pytest -q tests/test_corpus.py`. Expected: FAIL ở `law_table` và `_law_filter`; test mã băm PASS ngay.
- [x] **Step 3:** Cài đặt. `law_table` = bảng bốn luật hiện có cộng một dòng `- <mã>: <document>` cho mỗi văn bản có `parent_law`, theo thứ tự trong `laws.json`; `LAW_TABLE = law_table(LAWS)`.
- [x] **Step 4:** Chạy cả bộ test. Expected: PASS.
- [x] **Step 5:** Commit: `feat: prompts and agent filters include the decrees of the active corpus`

### Task 3: Khối thứ bậc đối chiếu cả nghị định, thông tư

**Files:**
- Modify: `legal_verify/prompts.py` (`HIERARCHY_RULES`), `legal_verify/hierarchy.py` (`find_conflicts`)
- Test: `tests/test_hierarchy.py`

**Interfaces:**
- Consumes: `with_sub_laws` (Task 2).
- Produces: `prompts.hierarchy_rules(laws: dict) -> str`; `hierarchy._targets(citations: list[str], relation: str | None) -> frozenset`. Chữ ký `find_conflicts` giữ nguyên.

Đích đối chiếu của một mệnh đề = (nếu trích BLDS và quan hệ là thương mại, lao động hoặc doanh nghiệp: luật của quan hệ) ∪ (nghị định, thông tư hướng dẫn mọi luật vừa nêu hoặc được mệnh đề trích, trừ văn bản mệnh đề đã trích). Rỗng thì mệnh đề không phải ứng viên. Với kho cũ, công thức này cho đúng hành vi hiện tại.

- [x] **Step 1: Viết test hỏng** (`LAWS` thay bằng `SUB` của Task 2 qua `monkeypatch`)

```python
@pytest.mark.parametrize("citations, relation, expected", [
    (["LTM2005_Dieu94"], "thuong_mai", {"NDKM2018"}),
    (["LTM2005_Dieu94", "NDKM2018_Dieu7"], "thuong_mai", set()),             # đã trích đúng nghị định
    (["BLDS2015_Dieu300"], "dan_su", {"NDBD2021"}),
    (["BLDS2015_Dieu418"], "thuong_mai", {"LTM2005", "NDKM2018", "NDBD2021"}),
    (["BLLD2019_Dieu35"], "lao_dong", set())])                               # kho không có văn bản hướng dẫn
def test_targets_with_sub_laws(monkeypatch, citations, relation, expected): ...

def test_targets_in_the_default_corpus_are_unchanged():
    assert _targets(["BLDS2015_Dieu418", "LTM2005_Dieu301"], "thuong_mai") == {"LTM2005"}
    assert _targets(["BLDS2015_Dieu418"], "dan_su") == _targets(["LTM2005_Dieu301"], "thuong_mai") == frozenset()

def test_find_conflicts_accepts_a_decree_article(tmp_path, monkeypatch):
    # kho giả có NDKM2018_Dieu7; mệnh đề trích LTM2005_Dieu94; mô hình trả special_citation NDKM2018_Dieu7
    assert [(c.claim_index, c.special_citation) for c in conflicts] == [(0, "NDKM2018_Dieu7")]

def test_hierarchy_rules_add_one_paragraph_only_when_sub_laws_exist():
    assert hierarchy_rules(qa_bridge.LAWS) == HIERARCHY_RULES
    extended = hierarchy_rules(SUB)
    assert SUB_LAW_PARAGRAPH in extended and extended.replace(SUB_LAW_PARAGRAPH, "") == HIERARCHY_RULES
```

- [x] **Step 2:** Run: `.venv/bin/python -m pytest -q tests/test_hierarchy.py`. Expected: test mới FAIL, test cũ PASS.
- [x] **Step 3:** Cài đặt. Đoạn thêm vào prompt, đặt ngay trước câu "Chỉ trả về một đối tượng JSON":

```text
Kho này có thêm nghị định, thông tư (mã bắt đầu bằng ND hoặc TT), mỗi văn bản quy định chi tiết một luật. Mệnh đề trích luật nào thì các đoạn kèm theo có thể là đoạn của nghị định, thông tư hướng dẫn luật đó; xét chúng như đoạn luật chuyên ngành. Báo xung đột khi luật giao Chính phủ hoặc Bộ quy định, hoặc luật chỉ nêu chung, mà đoạn nghị định, thông tư quy định cụ thể về đúng điểm đó khiến mệnh đề không còn đúng. Nghị định, thông tư trái với luật thì áp dụng luật, không báo xung đột.
```

- [x] **Step 4:** Chạy cả bộ test. Expected: PASS, kể cả mọi test cũ của `test_hierarchy.py`, `test_b4.py`.
- [x] **Step 5:** Commit: `feat: hierarchy check compares a statute claim with the decrees that detail it`

### Task 4: Phân tích N1–N3

**Files:**
- Create: `legal_verify/analysis/sub_law.py`
- Test: `tests/test_analysis_sub_law.py`

**Interfaces:**
- Consumes: `load_rows`, `case_ok`, `cluster_of` (`analysis.outcomes`), `paired_compare`, `holm`, `ALPHA` (`analysis.stats`), `trace["corpus"]` (Task 1).
- Produces: CLI `python -m legal_verify.analysis.sub_law --cases <file> --old <tag> --new <tag>` ghi `results/<new>/sub_law.md`; mã thoát 2 khi thiếu dữ liệu hoặc nhầm kho. `wrong_answer(row) -> float | None`; `compare(old, new, cases_by_id) -> list[tuple[str, Comparison | None, float, str]]`, trong đó `old`, `new` là `{cấu hình: {case_id: dòng chấm}}`.

| Mã | A − B | Chỉ số | Case | Đạt khi |
|---|---|---|---|---|
| N1 | B4 kho mới − B4 kho cũ | `case_ok` | trả lời được | p Holm < 0,05 và chênh > 0 |
| N2 | B4 − B1, kho cũ | `wrong_answer` | trả lời được | p Holm < 0,05 và chênh < 0 |
| N3 | B4 − `b1_wide`, kho mới | `case_ok` | tất cả | p Holm < 0,05 và chênh > 0 |

Cách đọc in ra: `đạt`; `trái chiều` (p Holm < 0,05 nhưng ngược dấu); `chưa đủ bằng chứng`; `thiếu dữ liệu`.

- [x] **Step 1: Viết test hỏng**

```python
def test_wrong_answer_counts_refusal_as_not_wrong():
    assert wrong_answer(_row(answered=False)) == 0.0 and wrong_answer(_row(correct=False)) == 1.0
    assert wrong_answer(_row(correct=True)) == 0.0 and wrong_answer(_row(correct=None)) is None

def test_compare_reads_each_test_in_its_own_direction():
    # 12 case: kho cũ B4 từ chối hết, B1 trả lời sai hết; kho mới B4 đúng hết, b1_wide đúng hết
    got = {code: reading for code, _, _, reading in compare(old, new, cases)}
    assert got == {"N1": "đạt", "N2": "đạt", "N3": "chưa đủ bằng chứng"}

def test_main_refuses_when_both_tags_used_the_same_corpus(...):      # trace["corpus"] giống nhau
    assert main(ARGS) == 2 and "cùng một kho" in capsys.readouterr().err

def test_main_refuses_a_tag_that_mixes_corpora(...):
    assert main(ARGS) == 2 and "lẫn" in capsys.readouterr().err
```

- [x] **Step 2:** Run: `.venv/bin/python -m pytest -q tests/test_analysis_sub_law.py`. Expected: FAIL, chưa có module.
- [x] **Step 3:** Cài đặt. `sub_law.md` gồm: bảng ba phép so (n, cụm, trung bình A, B, chênh [CI 95%], cụm A/B, p, p Holm, đọc); bảng đếm theo (kho, cấu hình): trả lời đúng, trả lời sai, từ chối trên ca trả lời được, từ chối đúng trên ca thiếu dữ kiện, số ca đọc đủ mọi Điều dưới luật của `gold_citations` (theo `seen_articles` trong `answers.jsonl`); danh sách xung đột khối thứ bậc báo ở B4 kho mới (`case_id`, mã trích, lý do, từ `trace["rounds"][*]["conflicts"]`).
- [x] **Step 4:** Chạy cả bộ test. Expected: PASS.
- [x] **Step 5:** Commit: `feat: plan 8 analysis, extended corpus against the statutes-only corpus`

### Task 5: Dựng kho mở rộng và đo truy xuất trên tập phát triển

**Files:**
- Create: `data/duoi_luat/dung_kho.py`
- Modify: `docs/thesis/coverage_by_k.py`, `.gitignore` (`data/duoi_luat/kho/`)

**Interfaces:**
- Consumes: `data/duoi_luat/{laws.json,chunks.jsonl}`, kho cũ và `chroma_db` của nó, `build_index`, `make_embedder` (`src.ingestion.index`).
- Produces: `data/duoi_luat/kho/{data/raw/laws.json,data/processed/chunks.jsonl,chroma_db/}`: 13 văn bản, 6.102 đoạn.

- [x] **Step 1:** Viết `dung_kho.py`: gộp `laws.json`, `chunks.jsonl` (kho cũ trước, 8 văn bản sau); chép `chroma_db` nếu chưa có; chỉ nạp những `chunk_id` chưa có trong collection; cuối cùng `assert col.count() == 6102`. Chạy lại phải nạp 0 đoạn.
- [x] **Step 2:** Chờ bước 4 của chuỗi Kế hoạch 7 xong (giải phóng RAM): `grep -q "##### 5\." results/plan7-chain.log`, và `free -g` còn ít nhất 5 GB.
- [x] **Step 3:** Run (nền, khoảng 30 phút): `python data/duoi_luat/dung_kho.py`. Expected: `13 văn bản, 6102 đoạn; đã nạp 1249 đoạn mới`.
- [x] **Step 4:** Sửa `coverage_by_k.py`: phần ba truy vấn tìm lại bằng `trace["queries"]` đã lưu ở `results/dev-x/b1_wide/answers.jsonl`, qua `search_laws(..., _law_filter(agent, None), POOL)`, thay vì đọc `seen_articles`.
- [x] **Step 5:** Run với kho cũ: `python docs/thesis/coverage_by_k.py`. Expected: đúng số đã báo, 0,714 với một truy vấn k = 5 và 0,881 với ba truy vấn. Khác thì dừng, tìm nguyên nhân.
- [x] **Step 6:** Run với kho mới: `LEGAL_CORPUS=data/duoi_luat/kho python docs/thesis/coverage_by_k.py`. Ghi hai cột số vào thiết kế, mục "Phép so". Đây là số mô tả, không có ngưỡng đạt.
- [x] **Step 7:** Commit: `feat: build the extended corpus; retrieval coverage on dev for both corpora`

### Task 6: Chạy thử toàn tuyến bằng hai tình huống mẫu

**Files:**
- Create: `data/duoi_luat/examples.jsonl` (hai case `split: dev`, không thuộc 32 tình huống)

| id | Nội dung | Căn cứ | Kết luận |
|---|---|---|---|
| `ex_dl_km` | Công ty tự giảm giá một nhãn hiệu tổng cộng 118 ngày trong năm 2023, muốn giảm thêm 10 ngày trong tháng 12/2023, không thuộc đợt khuyến mại tập trung | `NDKM2018_Dieu10` | Không được: 128 ngày, vượt 120 ngày một năm |
| `ex_dl_hkd` | Tháng 5/2023, thành viên hợp danh của một công ty hợp danh đăng ký thêm hộ kinh doanh, các thành viên hợp danh khác không đồng ý | `NDDKDN2021_Dieu80` | Không được |

- [x] **Step 1:** Ghi hai case. Run: `LEGAL_CORPUS=data/duoi_luat/kho python -m legal_verify.cases validate --file data/duoi_luat/examples.jsonl`. Expected: `OK: 2 case hợp lệ`.
- [x] **Step 2:** Chạy B4 bằng Qwen qua DeepInfra (khoảng 30 lượt, 0,02 USD): `LEGAL_CORPUS=data/duoi_luat/kho python -m legal_verify.run --config b4 --split dev --cases data/duoi_luat/examples.jsonl --tag smoke-nd`.
- [x] **Step 3:** Kiểm trong `answers.jsonl`: `trace["corpus"]` khác `e4dcf92b8a36`; `seen_articles` có Điều căn cứ; system prompt của tác nhân có dòng `- NDKM2018:`; `error` là None. Kết luận đúng hay sai chỉ ghi lại, không chỉnh prompt theo nó.
- [x] **Step 4:** Commit: `test: two smoke cases for the extended corpus`

**Kết quả (10:57 ngày 29/12, chạy bằng Gemini thay cho Qwen, 26 lượt gọi miễn phí):** cả hai ca có `trace["corpus"]` = `f02ba276c191`, `error` None, prompt có dòng `- NDKM2018:`.

- `ex_dl_km`: đọc được Điều 10 NĐ 81/2018, kết luận đúng (không được, vượt 120 ngày).
- `ex_dl_hkd`: **không đọc được Điều 80 NĐ 01/2021**, kết luận sai chiều rồi từ chối. Bộ lọc văn bản không sai: Điều 80 qua được bộ lọc của tác nhân chuyên ngành và tác nhân phản biện nhưng đứng hạng 7 và 10, mỗi tác nhân chỉ đọc 5 đoạn. Cả ba truy vấn do mô hình viết đều ghi tên luật; bỏ tên luật khỏi truy vấn thì Điều 80 lên hạng 1, và truy vấn của B1 (câu hỏi kèm dữ kiện) cũng cho hạng 1.
- Không chỉnh prompt theo kết quả này. Đây là một ca mẫu nên chưa nói được gì về mức độ; ghi trước đợt chạy chính như một rủi ro đã biết: B4 có thể bỏ sót nghị định khi tác nhân tự viết tên luật vào truy vấn.

### Task 7: Duyệt và đóng băng 32 tình huống (chờ người)

**Files:**
- Modify: `data/cases/drafts_duoi_luat.jsonl` (theo ý kiến)
- Create: `data/duoi_luat/cases.jsonl`, `data/duoi_luat/freeze.json`, `data/duoi_luat/changelog.md`

- [x] **Step 1 (tác giả):** (29/12: duyệt cả 32 tình huống, không sửa, đã gửi người học Luật) Đọc `docs/phieu_hoi_luat/phieu_duyet_duoi_luat.docx`, sửa tình huống nếu cần, rồi gửi người học Luật. Hạn 04/01.
- [ ] **Step 2 (người học Luật):** Điền ô "Ý kiến" cho cả 32 tình huống.
- [ ] **Step 3:** Sửa bản nháp theo phiếu. Mỗi chỗ sửa một dòng ở `changelog.md`: mã, sửa gì, theo ý kiến nào. Tình huống người học Luật ghi "Không chắc" và không có nguồn làm rõ thì bỏ, không giữ nhãn đoán.
- [ ] **Step 4:** Chép sang `cases.jsonl` với `split = "locked"`, `checked_by = "tac_gia"`, `reviewer_checked = True`. Run dưới `LEGAL_CORPUS=data/duoi_luat/kho`: `cases validate`, rồi `cases freeze`, đều với `--file data/duoi_luat/cases.jsonl`.
- [ ] **Step 5:** Chốt phép so: chép bảng N1–N3 vào thiết kế kèm số tình huống cuối cùng. Commit trước khi chạy: `data: plan 8 cases reviewed and frozen`.

**Phương án lùi (đến hết 08/01 chưa có Step 2):** bỏ Task 8; chỉ báo phần kho và số của Task 5, Step 6.

### Task 8: Chạy và chấm

**Files:** `results/nd-cu/`, `results/nd-moi/` (không theo dõi trong git), `data/duoi_luat/run_nd.sh`

- [ ] **Step 1:** Nhánh `plan8-decrees` đã gộp vào `main`, cả bộ test PASS trên `main`.
- [ ] **Step 2:** Chạy `data/duoi_luat/run_nd.sh` (viết sẵn 30/12, thay cho `results/run_nd.sh` cũ chưa có `b4_xn`): với mỗi (tag, kho) trong (`nd-cu`, kho mặc định), (`nd-moi`, `LEGAL_CORPUS=data/duoi_luat/kho`), chạy tuần tự `b1`, `b1_wide`, `b4`, `b4_xn`; xoay bốn khoá miễn phí. Chạy sau 15:00, khoảng 1.300 lượt gọi; `b4_xn` dùng lại cache của `b4` nên chỉ thêm vài lượt.
- [ ] **Step 2b:** Kiểm câu trả lời của `b4_xn` trùng `b4`, với cả hai tag; Expected: chỉ lệch ở tình huống B4 tự từ chối mà `b4_xn` trả lời: `python -c "import json;L=lambda c:{r['case_id']:(r['claims'],r['conclusion']) for r in map(json.loads,open(f'results/nd-moi/{c}/answers.jsonl'))};a,b=L('b4'),L('b4_xn');print(sum(a[i]==b[i] for i in a),'/',len(a))"`
- [ ] **Step 3:** Chấm **cả hai tag dưới kho mới** (đáp án có Điều của nghị định), ngoài giờ cao điểm: `LEGAL_CORPUS=data/duoi_luat/kho python -m legal_verify.score --split locked --cases data/duoi_luat/cases.jsonl --tag <tag> --configs b1,b1_wide,b4,b4_xn --no-claims`.
- [ ] **Step 4:** Run: `python -m legal_verify.analysis.sub_law --cases data/duoi_luat/cases.jsonl --old nd-cu --new nd-moi`. Expected: mã thoát 0, `results/nd-moi/sub_law.md` có đủ ba phép so, và danh sách câu cổng xác nhận mở lại (đọc theo bảng ở phần "Phân tích phụ" của thiết kế).

### Task 9: Viết kết quả

**Files:**
- Create: `docs/plans/2027-01-06-plan8-ket-qua.md`
- Modify (sau khi tác giả đọc): `docs/thesis/chuong5.md`, `chuong6.md` (6.3 hướng 4 và 6), `docs/nop_bai/dong_goi.py` (`KEEP`, `RESULT_TAGS`)

- [ ] **Step 1:** Đọc tay từng xung đột mà khối thứ bậc báo ở B4 kho mới, đối chiếu với nguyên văn, ghi đúng hay sai và lý do.
- [ ] **Step 2:** Ghi kết quả theo đúng cách đọc ở Task 4, kèm giới hạn: 32 tình huống, 8 văn bản, một mô hình, tình huống soạn để cần nghị định nên không đại diện cho câu hỏi thực tế.
- [ ] **Step 3:** Báo tác giả. Đồng ý thì viết mục ngắn (khoảng 1,5 trang, một bảng), chạy `dem_trang.py`: không kể bảng không quá 80 trang.
- [ ] **Step 4:** Commit: `docs: plan 8 results`.
