# Kế hoạch 3: Phân tích kết quả (đăng ký trước khi chạy tập khoá)

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Lệnh `python -m legal_verify.analysis` đọc `results/<tag>/*/scores.jsonl`, tính bảng chỉ số kèm khoảng tin cậy, kiểm định H1–H4 theo các phép so sánh đã đăng ký trước trong file này, bảng ablation, bảng xung đột gộp theo cặp, danh sách case phải đọc tay, và vẽ 4 biểu đồ cho Chương 4.

**Architecture:** Gói `legal_verify/analysis/` gồm: `outcomes.py` (đọc dòng điểm, kết quả từng case, cụm), `stats.py` (so sánh cặp có cụm, Holm), `hypotheses.py` (danh sách phép thử đăng ký trước, kết luận), `report.py` (bảng, Markdown, JSON), `figures.py` (matplotlib), `__main__.py` (CLI). Chỉ đọc file kết quả, không gọi LLM, không ghi gì ngoài thư mục `--out`.

**Tech Stack:** Python của venv `vn-legal-qa` (numpy 2.5, scipy 1.18, matplotlib 3.10 đã có), pytest.

**Spec:** `docs/specs/2026-10-21-kltn-framework-design.md` (§5⑥ τ = 0, §6 cặp xung đột, §7 chấm điểm và "phương pháp thống kê để builder chọn"); giả thuyết H1–H4 ở `docs/background/Đề cương KLTN.md` mục 6; `docs/HANDOFF.md` mục 4.1 (cặp dẫn chiếu), 4.3 (case dễ tranh cãi), 8 bước 8.

## Thiết kế phân tích (đây là bản đăng ký trước; tác giả duyệt trước khi chạy tập khoá)

**Đơn vị và kết quả từng case** (hàm ở Task 1):
- `ok`: ca phải từ chối → đúng khi đã từ chối; ca trả lời được → đúng khi đã trả lời và `reasoning_correct is True`, sai khi từ chối hoặc `reasoning_correct is False`; `reasoning_correct is None` (giám khảo hỏng) → loại khỏi phép so sánh (như `metrics.aggregate`).
- `answered`: 1 nếu đã trả lời.
- `claim_problem`: chỉ xét ca trả lời được đã trả lời; 1 nếu `error_type` là E1/E2 hoặc `f_claim < 1`; `f_claim is None` mà không có E1/E2 → loại.
- `cit_precision`: `citation.precision` của ca trả lời được đã trả lời.

**Cụm (không độc lập giữa các case):** case xung đột `cf_<cặp>_<n>` → cụm `pair:<cặp>`; case có `parent_id` → cụm của case cha; còn lại → chính id. Mọi phép thử tính trên cụm.

**Phép thử cặp:** với hai cấu hình A, B trên các case cả hai đều có giá trị: chênh lệch = trung bình(A) − trung bình(B) theo case; khoảng tin cậy 95% bằng bootstrap theo cụm (10.000 lần, percentile, seed 2026); p hai phía bằng kiểm định dấu chính xác trên cụm (`scipy.stats.binomtest`, cụm có trung bình A ≠ B). Khi mỗi cụm là một case, đây đúng là McNemar chính xác.

**Phép thử chính (một mỗi giả thuyết), hiệu chỉnh Holm trên đúng 4 p, α = 0,05** (phép thử chính thiếu dữ liệu tính p = 1 khi hiệu chỉnh, để họ phép thử luôn là 4):

| Mã | Giả thuyết | A vs B | Chỉ số | Tập case | Chiều kỳ vọng |
|---|---|---|---|---|---|
| H1 | Tranh luận hơn RAG đơn tác nhân | b2 vs b1 | ok | trả lời được | A > B |
| H2 | Kiểm chứng bằng công cụ giảm mệnh đề không căn cứ so với tự phản tỉnh | b3 vs b1plus | claim_problem | trả lời được | A < B |
| H3 | Thứ bậc luật tăng độ đúng ở ca xung đột | b4 vs b4_no_hierarchy | ok | xung đột | A > B |
| H4 | Cổng giảm trả lời sai ở ca thiếu căn cứ | b4 vs b4_no_gate | answered | thiếu căn cứ | A < B |

H4 còn điều kiện "không giảm nghiêm trọng độ phủ": so `answered` của b4_no_gate vs b4 trên ca trả lời được, đạt khi cận trên CI 95% của chênh lệch < **0,10** (10 điểm phần trăm).

**Kết luận mỗi phép thử chính:** "ủng hộ" khi p Holm < 0,05 và số cụm A thắng/thua theo đúng chiều kỳ vọng; "ngược giả thuyết" khi p Holm < 0,05 và ngược chiều; còn lại "chưa đủ bằng chứng" (vẫn báo chênh lệch và CI). H4 "ủng hộ" cần thêm điều kiện độ phủ; đạt phần FAR mà không đạt độ phủ thì "ủng hộ một phần". Thiếu dữ liệu một cấu hình → "thiếu dữ liệu".

**Phép thử phụ (báo p chưa hiệu chỉnh, ghi là thăm dò):** H1: b2 vs b1 trên nhiều bước; b4 vs b4_no_debate và b4 vs b2 trên trả lời được (ok). H2: b3 vs b1plus (cit_precision, A > B); b4 vs b4_no_verify (claim_problem, A < B). H3: b4 vs b2 trên xung đột; b4 vs b4_no_hierarchy tách riêng cặp đối đầu và cặp dẫn chiếu. H4: b4 vs b2, b4 vs b1 (answered trên thiếu căn cứ, A < B).

**Cặp dẫn chiếu / lấp chỗ trống** (HANDOFF 4.1): T6, T7, T8, L8, D4, D5, D6; các cặp khác là đối đầu trực tiếp.

**Đọc tay trước khi tính lỗi** (HANDOFF 4.3): `cf_L1_2`, `cf_T4_2`, `cf_T1_2`, `cf_L4_2`, `dn_in_08`, `tm_in_06`, `tm_in_09`, `ld_in_10`, `ds_in_08`. Phân tích chính dùng điểm giám khảo như đã chấm, không sửa sau khi xem; báo cáo liệt kê kết quả từng cấu hình ở các case này và chạy lại 4 phép thử chính khi bỏ chúng (độ nhạy).

**Điểm tác giả cần duyệt:** bốn phép thử chính và chiều kỳ vọng; định nghĩa `claim_problem`; cách lập cụm; α = 0,05 với Holm trên 4 phép thử; ngưỡng độ phủ 0,10; cách xử lý 9 case đọc tay. Duyệt xong thì commit file này trước khi chạy tập khoá; sửa sau khi đã thấy kết quả tập khoá phải ghi vào khoá luận.

## Global Constraints

- Chạy bằng `PY="/home/thedestoroyah/0. Ton_Duc_Thang_University/HK7/IT_Project/vn-legal-qa/.venv/bin/python"`, `PYTHONPATH=.` từ `vn-legal-verify/`. Không cài gói mới, không sửa repo `vn-legal-qa`; statsmodels không có.
- Docstring và comment viết tiếng Việt; tên hàm, biến tiếng Anh.
- Không gọi LLM hay API; không ghi vào `results/<tag>/<config>/`.
- Hằng số: `N_BOOT = 10_000`, `SEED = 2026`, `ALPHA = 0.05`, `COVERAGE_MARGIN = 0.10`.
- Tên cấu hình đúng như `pipelines.registry.CONFIGS`: `b0, b1, b1plus, b2, b3, b4, b4_no_debate, b4_no_verify, b4_no_hierarchy, b4_no_gate`.
- Bảng in `—` cho giá trị None; không bao giờ in `nan`.

## Review Focus

1. Một cấu hình chưa chấm hoặc chấm thiếu case: so sánh chỉ trên case chung, báo n thật; cấu hình không có `scores.jsonl` thì phép thử ghi "thiếu dữ liệu", không ném lỗi. (Task 3, 6)
2. Dòng điểm theo vân tay nhãn cũ trong `scores.jsonl`: phải bị bỏ giống `score._write_summary`. (Task 1)
3. Tập con rỗng hoặc không có cụm lệch: p = 1,0, CI = (0, 0) khi có case, `None` khi không có case; không chia cho 0. (Task 2)
4. Giám khảo hỏng (`reasoning_correct is None`) ở một bên: case bị loại khỏi phép so sánh đó ở cả hai bên. (Task 1, 2)
5. Chạy trên `--split locked`: chỉ đọc kết quả nên không cần `--allow-locked`, nhưng phải dùng đúng case của split (case ngoài split trong scores bị bỏ, không làm sai n). (Task 1)

---

### Task 1: Đọc dòng điểm và kết quả từng case

**Files:**
- Modify: `legal_verify/score.py` (tách `current_rows` từ `_write_summary`)
- Create: `legal_verify/analysis/__init__.py` (một dòng docstring), `legal_verify/analysis/outcomes.py`
- Test: `tests/test_analysis_outcomes.py`

**Interfaces:**
- Produces: `score.current_rows(scores_path: Path, labels: dict[str, str]) -> list[dict]` (mỗi case dòng mới nhất có vân tay khớp; case không có trong `labels` bị bỏ). `_write_summary` gọi lại hàm này.
- Produces trong `outcomes.py`: `load_rows(tag_dir: Path, configs: list[str], cases_by_id: dict[str, Case]) -> dict[str, dict[str, dict]]` ({config: {case_id: row}}; config thiếu `scores.jsonl` thì không có khoá, cảnh báo stderr); `case_ok(row) -> float | None`; `answered(row) -> float`; `claim_problem(row) -> float | None`; `cit_precision(row) -> float | None`; `cluster_of(case: Case) -> str`; `pair_of(case: Case) -> str | None`; `REFERRAL_PAIRS: frozenset[str]`; `REVIEW_CASES: tuple[str, ...]`; `METRICS: dict[str, Callable[[dict], float | None]]` với khoá `"ok", "answered", "claim_problem", "cit_precision"`.

- [ ] **Step 1: Viết test**

```python
def test_case_ok_covers_abstain_answer_and_judge_failure():
    assert case_ok(score_row(requires_abstention=True, answered=False)) == 1.0
    assert case_ok(score_row(requires_abstention=True, answered=True)) == 0.0
    assert case_ok(score_row(answered=False)) == 0.0
    assert case_ok(score_row(reasoning_correct=False)) == 0.0
    assert case_ok(score_row(reasoning_correct=None)) is None

def test_claim_problem_only_on_answered_answerable():
    assert claim_problem(score_row(f_claim=1.0)) == 0.0
    assert claim_problem(score_row(f_claim=0.5)) == 1.0
    assert claim_problem(score_row(f_claim=None, error_type="E1")) == 1.0
    assert claim_problem(score_row(f_claim=None)) is None
    assert claim_problem(score_row(answered=False)) is None
    assert claim_problem(score_row(requires_abstention=True)) is None

def test_cluster_groups_conflict_pairs_and_parent_child():
    parent = make_case(id="ld_mh_01"); child = make_case(id="ld_in_01", parent_id="ld_mh_01", group="insufficient")
    a, b = make_case(id="cf_T2_1", group="conflict"), make_case(id="cf_T2_3", group="conflict")
    assert cluster_of(child) == cluster_of(parent) == "ld_mh_01"
    assert cluster_of(a) == cluster_of(b) == "pair:T2" and pair_of(a) == "T2" and pair_of(parent) is None

def test_load_rows_drops_stale_fingerprint_and_out_of_split(tmp_path):
    # cases_by_id = {"c1": make_case(id="c1")}; results/t/b1/scores.jsonl có 3 dòng theo thứ tự:
    # score_row(case_id="c1", labels_fingerprint="cũ", reasoning_correct=True),
    # score_row(case_id="c1", labels_fingerprint=<vân tay thật của c1>, reasoning_correct=False),
    # score_row(case_id="c9", labels_fingerprint="x")  (case ngoài split)
    got = load_rows(tmp_path / "results" / "t", ["b1", "b2"], cases_by_id)
    assert set(got["b1"]) == {"c1"} and got["b1"]["c1"]["reasoning_correct"] is False
    assert "b2" not in got  # không có scores.jsonl
```
Dùng `make_case`, `score_row` của `tests/fakes.py`; vân tay lấy bằng `cases.fingerprint(case)["labels"]`.

- [ ] **Step 2: Chạy test, phải FAIL** — `$PY -m pytest tests/test_analysis_outcomes.py -q` → ImportError.
- [ ] **Step 3: Cài đặt.** `current_rows` là đoạn lọc vân tay + dict theo case_id đang nằm trong `_write_summary`. `load_rows` gọi `current_rows(tag_dir / config / "scores.jsonl", score._labels_by_id(cases_by_id))`. `REFERRAL_PAIRS = frozenset({"T6", "T7", "T8", "L8", "D4", "D5", "D6"})`; `REVIEW_CASES` là 9 id ở mục "Đọc tay". `pair_of` lấy phần giữa của `cf_<cặp>_<n>` khi `group == "conflict"`.
- [ ] **Step 4: Chạy toàn bộ test, phải PASS** — `$PY -m pytest -q` (test cũ của `score` vẫn đạt).
- [ ] **Step 5: Commit** — `feat: analysis outcomes and shared current_rows loader`.

### Task 2: Thống kê so sánh cặp theo cụm

**Files:**
- Create: `legal_verify/analysis/stats.py`
- Test: `tests/test_analysis_stats.py`

**Interfaces:**
- Consumes: không.
- Produces: `@dataclass(frozen=True) Comparison(n: int, n_clusters: int, mean_a: float, mean_b: float, diff: float, ci_low: float, ci_high: float, wins_a: int, wins_b: int, p: float)`; `paired_compare(a: dict[str, float | None], b: dict[str, float | None], clusters: dict[str, str], n_boot: int = N_BOOT, seed: int = SEED) -> Comparison | None` (None khi không có case chung có giá trị ở cả hai bên); `rate_ci(values: dict[str, float | None], clusters: dict[str, str], n_boot=N_BOOT, seed=SEED) -> tuple[float, float, float] | None` (trung bình, cận dưới, cận trên); `holm(pvalues: list[float]) -> list[float]`; hằng `N_BOOT`, `SEED`, `ALPHA`, `COVERAGE_MARGIN`.

- [ ] **Step 1: Viết test**

```python
def test_independent_cases_reduce_to_exact_mcnemar():
    a = {f"c{i}": 1.0 for i in range(7)}; b = {f"c{i}": 0.0 for i in range(7)}
    got = paired_compare(a, b, {k: k for k in a}, n_boot=200)
    assert (got.wins_a, got.wins_b, got.diff) == (7, 0, 1.0) and got.p == pytest.approx(0.015625)

def test_cases_in_one_cluster_count_once():
    a = {"x1": 1.0, "x2": 1.0, "y": 0.0}; b = {"x1": 0.0, "x2": 0.0, "y": 1.0}
    got = paired_compare(a, b, {"x1": "X", "x2": "X", "y": "y"}, n_boot=200)
    assert (got.n, got.n_clusters, got.wins_a, got.wins_b) == (3, 2, 1, 1) and got.p == 1.0

def test_none_values_and_missing_ids_are_dropped_on_both_sides():
    got = paired_compare({"a": 1.0, "b": None, "c": 1.0}, {"a": 0.0, "b": 1.0}, {"a": "a", "b": "b", "c": "c"}, n_boot=50)
    assert got.n == 1

def test_no_discordance_and_empty():
    same = {"a": 1.0, "b": 0.0}
    got = paired_compare(same, dict(same), {"a": "a", "b": "b"}, n_boot=50)
    assert got.p == 1.0 and (got.ci_low, got.ci_high) == (0.0, 0.0)
    assert paired_compare({}, {}, {}) is None and rate_ci({}, {}) is None

def test_bootstrap_is_deterministic_and_brackets_diff():
    a = {f"c{i}": float(i % 2) for i in range(20)}; b = {f"c{i}": 0.0 for i in range(20)}
    cl = {k: k for k in a}
    one, two = paired_compare(a, b, cl), paired_compare(a, b, cl)
    assert one == two and one.ci_low <= one.diff <= one.ci_high

def test_holm():
    assert holm([0.01, 0.04, 0.03, 0.2]) == pytest.approx([0.04, 0.09, 0.09, 0.2])
```

- [ ] **Step 2: Chạy test, phải FAIL.**
- [ ] **Step 3: Cài đặt.** Bootstrap: `numpy.random.default_rng(seed)`, mỗi lần rút có hoàn lại `n_clusters` cụm, chênh lệch = tổng (a − b) của các case trong cụm được rút / tổng số case của các cụm đó; CI là percentile 2,5 và 97,5. p: `scipy.stats.binomtest(wins_a, wins_a + wins_b, 0.5).pvalue`, 1,0 khi không có cụm lệch. Holm: sắp p tăng dần, p_i hiệu chỉnh = max lũy tiến của min(1, (m − i)·p_i), trả theo thứ tự đầu vào.
- [ ] **Step 4: Chạy test, phải PASS.**
- [ ] **Step 5: Commit** — `feat: cluster-paired comparison, bootstrap CI and Holm`.

### Task 3: Phép thử giả thuyết đăng ký trước

**Files:**
- Create: `legal_verify/analysis/hypotheses.py`
- Test: `tests/test_analysis_hypotheses.py`

**Interfaces:**
- Consumes: `METRICS`, `cluster_of`, `pair_of`, `REFERRAL_PAIRS` (Task 1); `paired_compare`, `holm`, `ALPHA`, `COVERAGE_MARGIN` (Task 2).
- Produces: `@dataclass(frozen=True) PlannedTest(id: str, hypothesis: str, a: str, b: str, metric: str, subset: str, direction: int, primary: bool, label: str)` (`direction` = +1 nếu kỳ vọng A > B, −1 nếu A < B); `PLANNED: tuple[PlannedTest, ...]` đúng bảng chính và danh sách phụ ở phần Thiết kế (mã chính `H1`, `H2`, `H3`, `H4`; phụ `H1.a`, `H1.b`... ; kiểm độ phủ của H4 là `H4.cov` với `a="b4_no_gate"`, `b="b4"`, metric `answered`, tập `answerable`); `SUBSETS: dict[str, Callable[[Case], bool]]` với khoá `all, answerable, insufficient, conflict, multi_hop, conflict_direct, conflict_referral`; `run_tests(rows: dict[str, dict[str, dict]], cases_by_id: dict[str, Case], exclude: frozenset[str] = frozenset()) -> list[dict]` — mỗi dict có `test` (PlannedTest), `cmp` (Comparison | None), `p_holm` (float | None, chỉ phép thử chính), `verdict` (str).

- [ ] **Step 1: Viết test**

```python
def test_tests_registry_matches_preregistration():
    primary = {t.id: (t.a, t.b, t.metric, t.subset, t.direction) for t in PLANNED if t.primary}
    assert primary == {"H1": ("b2", "b1", "ok", "answerable", 1), "H2": ("b3", "b1plus", "claim_problem", "answerable", -1),
                       "H3": ("b4", "b4_no_hierarchy", "ok", "conflict", 1), "H4": ("b4", "b4_no_gate", "answered", "insufficient", -1)}

def test_supported_when_significant_in_expected_direction():
    # 8 case trả lời được độc lập: b2 đúng cả 8, b1 sai cả 8 → p = 0.0078, Holm ×4 = 0.031 (3 phép thử chính kia thiếu dữ liệu, p = 1)
    res = by_id(run_tests(rows_for({"b2": ok_all, "b1": wrong_all}), cases))
    assert res["H1"]["verdict"] == "ủng hộ" and res["H2"]["verdict"] == "thiếu dữ liệu"

def test_opposite_direction_and_inconclusive():
    # cùng 8 case nhưng b1 đúng, b2 sai → H1 "ngược giả thuyết"; chỉ 2/8 case lệch (p = 0.5) → "chưa đủ bằng chứng"
    assert ...  # hai lượt run_tests, kiểm res["H1"]["verdict"]

def test_h4_needs_coverage_margin():
    # b4 từ chối đúng 8 ca thiếu căn cứ, b4_no_gate trả lời cả 8; trên ca trả lời được b4 từ chối 5/10 mà b4_no_gate không
    assert res["H4"]["verdict"] == "ủng hộ một phần"

def test_exclude_drops_cases():
    assert by_id(run_tests(rows, cases, exclude=frozenset({"c1"})))["H1"]["cmp"].n == n - 1
```
Dựng dòng bằng `score_row(case_id=..., config=..., requires_abstention=..., answered=..., reasoning_correct=...)`.

- [ ] **Step 2: Chạy test, phải FAIL.**
- [ ] **Step 3: Cài đặt.** Với mỗi PlannedTest: lấy case thuộc `SUBSETS[subset]` và không thuộc `exclude`, `paired_compare` trên `METRICS[metric]` của hai cấu hình, `clusters = {id: cluster_of(case)}`. Holm trên p của 4 phép thử chính, phép thử thiếu `cmp` góp p = 1. Kết luận theo phần Thiết kế, dùng `wins_a` so với `wins_b` để xét chiều. `H4.cov` đạt khi `cmp.ci_high < COVERAGE_MARGIN`; phép thử phụ có `verdict` là `"thăm dò"`.
- [ ] **Step 4: Chạy test, phải PASS.**
- [ ] **Step 5: Commit** — `feat: preregistered H1-H4 tests with Holm and coverage margin`.

### Task 4: Bảng và báo cáo Markdown/JSON

**Files:**
- Create: `legal_verify/analysis/report.py`
- Test: `tests/test_analysis_report.py`

**Interfaces:**
- Consumes: Task 1–3; `metrics.aggregate(rows: list[dict]) -> dict`.
- Produces: `build_report(rows: dict[str, dict[str, dict]], cases_by_id: dict[str, Case], tag: str) -> tuple[str, dict]` (Markdown, dữ liệu JSON-hoá được). Khoá của dict dùng cho Task 5: `"configs"` (list tên theo thứ tự `CONFIGS`), `"overall"` ({config: {"ok": [mean, low, high] | None, **aggregate}}), `"groups"` ({config: {group: mean | None}}), `"ablation"` ({ablation: Comparison dưới dạng dict | None}), `"tests"`, `"sensitivity"`.

Nội dung Markdown, theo thứ tự: (1) đầu trang: tag, n case, giám khảo (`judge_model` khác nhau trong các dòng), câu "phép thử đăng ký trước ở docs/plans/2026-11-17-plan3-analysis.md"; (2) bảng chính: mỗi cấu hình ok [CI 95%], Coverage, FAR, FRR, Selective Acc, F_claim, Cit P, Cit R, Điều đã đọc TB, Lượt LLM TB (spec §4), E1–E5 (từ `aggregate`); (3) ok theo nhóm; (4) ok theo luật (`domain`); (5) bảng kiểm định (mã, so sánh, chỉ số, tập, n, số cụm, A, B, chênh lệch [CI], thắng A/B, p, p Holm, kết luận); (6) ablation: b4 vs từng ablation, ok trên mọi case, ghi "thăm dò"; (7) xung đột theo cặp: mỗi cặp (loại đối đầu/dẫn chiếu, số case, ok trung bình từng cấu hình), thêm hai dòng trung bình theo loại cặp; (8) đọc tay: các case `REVIEW_CASES` có trong split, ký hiệu từng cấu hình (`✓` đúng, `✗` sai, `R+` từ chối đúng, `R-` từ chối nhầm, `A!` trả lời ca phải từ chối) kèm `error_type`; (9) độ nhạy: 4 phép thử chính với `exclude=REVIEW_CASES`.

- [ ] **Step 1: Viết test**

```python
def test_report_sections_and_no_nan(tiny_rows, tiny_cases):
    md, data = build_report(tiny_rows, tiny_cases, "t")
    for head in ("## Bảng chính", "## Theo nhóm", "## Theo luật", "## Kiểm định giả thuyết", "## Ablation",
                 "## Xung đột theo cặp", "## Đọc tay", "## Độ nhạy"):
        assert head in md
    assert "nan" not in md.lower() and json.dumps(data)  # JSON-hoá được

def test_pair_table_groups_cases_of_one_pair(...):  # cf_T6_1, cf_T6_2 → một dòng T6 loại "dẫn chiếu", n case = 2

def test_missing_config_shows_dash(...):  # thiếu b4_no_gate → dòng ablation in "—", H4 "thiếu dữ liệu"
```

- [ ] **Step 2: Chạy test, phải FAIL.**
- [ ] **Step 3: Cài đặt** `build_report`; số định dạng 3 chữ số, p 4 chữ số, None → `—`.
- [ ] **Step 4: Chạy test, phải PASS.**
- [ ] **Step 5: Commit** — `feat: analysis report tables in markdown and json`.

### Task 5: Biểu đồ cho Chương 4

**Files:**
- Create: `legal_verify/analysis/figures.py`
- Test: `tests/test_analysis_figures.py`

**Interfaces:**
- Consumes: dict `data` của `build_report` (Task 4); `tau.curve_rows(summaries)` và `tau._collect_summaries(tag_dir, "b4")` cho đường cong τ.
- Produces: `write_figures(data: dict, tau_curve: list[dict] | None, out_dir: Path) -> list[Path]`, ghi 4 file PNG 200 dpi: `fig_overall.png` (ok mỗi cấu hình, thanh lỗi CI), `fig_groups.png` (ok theo nhóm của 6 cấu hình chính), `fig_coverage.png` (mỗi cấu hình một điểm Coverage–Selective Acc; thêm đường cong τ của B4 nếu `tau_curve` khác None), `fig_ablation.png` (chênh lệch ok của từng ablation so với b4, thanh CI ngang). Bỏ qua cấu hình thiếu dữ liệu.

Implementer nạp skill `dataviz` trước khi viết mã vẽ; backend `Agg`; nhãn tiếng Việt (font DejaVu Sans có sẵn); mỗi cấu hình một màu cố định dùng chung cho cả 4 hình.

- [ ] **Step 1: Viết test** — `test_write_figures_creates_four_pngs(tmp_path)`: với `data` nhỏ và `tau_curve=None` → 4 file tồn tại, kích thước > 0, đuôi `.png`; `test_figures_skip_missing_config`: `data["overall"]["b4_no_gate"] is None` không ném lỗi.
- [ ] **Step 2: Chạy test, phải FAIL.**
- [ ] **Step 3: Cài đặt** `write_figures`.
- [ ] **Step 4: Chạy test, phải PASS.**
- [ ] **Step 5: Commit** — `feat: chapter 4 figures`.

### Task 6: CLI, chạy thử trên `dev-v3`, tài liệu

**Files:**
- Create: `legal_verify/analysis/__main__.py`
- Modify: `README.md` (thêm lệnh), `docs/specs/2026-10-21-kltn-framework-design.md` §7 (ghi phương pháp thống kê đã chọn, trỏ về file kế hoạch này), `docs/HANDOFF.md` mục 5 và 8
- Test: `tests/test_analysis_cli.py`

**Interfaces:**
- Consumes: Task 1–5; `qa_bridge.ROOT`; `cases.load_cases`, `DEFAULT_FILE`.
- Produces: `main(argv=None) -> int`. Tham số: `--split {dev,locked}` (bắt buộc), `--tag` (mặc định bằng split, như `score`), `--cases` (mặc định `DEFAULT_FILE`), `--configs` (mặc định cả 10 cấu hình), `--out` (mặc định `results/<tag>/analysis`). Ghi `analysis.md`, `analysis.json`, 4 PNG; in đường dẫn `analysis.md`; trả 0. Không có cấu hình nào có `scores.jsonl` → in lỗi, trả 2.

- [ ] **Step 1: Viết test** — `test_cli_writes_outputs(tmp_path, monkeypatch)`: dựng `results/t/b1/scores.jsonl`, `results/t/b2/scores.jsonl` nhỏ với `qa_bridge.ROOT` trỏ vào `tmp_path` → mã 0, có `analysis.md`, `analysis.json`, 4 PNG trong `results/t/analysis`; `test_cli_no_scores_exits_2`.
- [ ] **Step 2: Chạy test, phải FAIL.**
- [ ] **Step 3: Cài đặt** `main`; đường cong τ chỉ đọc khi có thư mục `b4_tau*`.
- [ ] **Step 4: Chạy toàn bộ test, phải PASS** — `$PY -m pytest -q`.
- [ ] **Step 5: Chạy thật trên dev** — `PYTHONPATH=. $PY -m legal_verify.analysis --split dev --tag dev-v3`. Đối chiếu bằng mắt với số đã biết (HANDOFF mục 8 bước 4–5): ok/28 là b0 11, b1 16, b1plus 15, b2 24, b3 16, b4 24, b4_no_debate 16, b4_no_verify 23, b4_no_hierarchy 24, b4_no_gate 23; H3 ra "chưa đủ bằng chứng" (④ không đổi case nào). Lệch thì dừng, tìm lỗi trước khi commit.
- [ ] **Step 6: Cập nhật README, spec §7, HANDOFF; commit** — `feat: analysis CLI, preregistered method recorded in spec`.
