# Kế hoạch 6: RAG một truy vấn k = 11 và chấm lại bằng giám khảo mới — Implementation Plan

> **Trạng thái (23/12/2026): TÁC GIẢ ĐÃ DUYỆT phương án đủ lúc 01:20 ngày 23/12, trước khi có kết quả nào trên tập kiểm thử.** Task 1–4 xong 04:24 cùng ngày, kết quả ở `2026-12-23-plan6-ket-qua.md`; Task 5 chờ tác giả. Bản 23/12 viết lại theo skill `writing-plans`, thay bản 22/12; các điểm đã sửa so với bản cũ ở cuối file.

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Biết phần B1 đọc rộng hơn B1 đến từ số đoạn nhiều hơn hay từ cách ba tác nhân tìm, và biết kết luận trên Gemini có giữ khi đổi phiên bản giám khảo không.

**Architecture:** Chạy lại cấu hình `b1` có sẵn với `--k 11` ở tag mới, không sửa pipeline. Chép câu trả lời Gemini cũ sang tag mới rồi chấm tất cả bằng giám khảo hiện hành, nên mọi phép so K và J nằm trong cùng một phiên bản giám khảo. Mã mới chỉ gồm một module phân tích và một công cụ kiểm lệch phiên bản Gemini.

**Tech Stack:** Python (venv của `vn-legal-qa`), pytest, `gemini-3.1-flash-lite`, DeepSeek `deepseek-flash`.

**Spec:** `docs/specs/2026-10-21-kltn-framework-design.md` (§4 ràng buộc chung, §7 chấm điểm), `docs/plans/2026-11-17-plan3-analysis.md` (phương pháp thống kê), `results/audit-2026-12-22/G2-doc-phan-bien.md` mục 4 (lỗ hổng cần bịt). Phần "Thiết kế chốt trước" dưới đây là spec riêng của kế hoạch này.

## Global Constraints

- Mọi lệnh chạy từ `vn-legal-verify/` với `PY="/home/thedestoroyah/0. Ton_Duc_Thang_University/HK7/IT_Project/vn-legal-qa/.venv/bin/python"`. Không đọc, in hay chép khoá trong `.env`. Không sửa repo `vn-legal-qa`.
- Không ghi vào `results/locked-v1`, `results/locked-v1-x`, `results/locked-m2`. Tag mới: `dev-k11`, `locked-v1-k11`, `locked-v1-j2`.
- Không đổi prompt, temperature 0, bộ truy xuất, file case, nhãn. Không thử giá trị k nào khác 11 trên tập kiểm thử.
- Chấm: **một tiến trình**, ngoài 08–11 và 13–17 giờ Việt Nam thứ Hai–Sáu; kiểm `ps -eo pid,args | grep "[l]egal_verify"` trước.
- Đây là thực nghiệm bổ sung, chạy sau khi đã thấy kết quả: không thay số ở Bảng 5.6–5.18, không đổi kết luận H1–H4 đã báo.
- Báo bảng cho tác giả **trước khi** viết vào khoá luận. Không push. Docstring, comment tiếng Việt; khoá luận không nhắc trợ lý AI.

## Thiết kế chốt trước

**Phép so sánh chính.** Tỉ lệ xử lý đúng (`case_ok`) trên 89 tình huống trả lời được, `paired_compare`, Holm trên đúng hai giá trị p, α = 0,05, đạt khi p Holm < 0,05 và A cao hơn B.

| Mã | A với B | Câu hỏi |
|---|---|---|
| K1 | B1 k = 11 với B1 k = 5 | Một truy vấn đọc nhiều đoạn hơn có giúp không? |
| K2 | B1 đọc rộng với B1 k = 11 | Cách ba tác nhân tìm có thêm gì khi số đoạn xấp xỉ nhau không? |

k = 11 vì B1 đọc rộng nhận trung bình 10,7 đoạn; B1 k = 11 vì vậy không bị thiệt về số đoạn.

**Kiểm độ nhạy theo giám khảo (J).** Tính lại trên cùng câu trả lời, chỉ đổi giám khảo, p chưa hiệu chỉnh: J1 B2 với B1, J2 B2 với B1 đọc rộng, J3 B1 đọc rộng với B1 (cả ba trên 89 tình huống trả lời được); J4 B4 với B2, J5 B4 với B1 (cả 122). Kèm số nhãn suy luận bị đổi giữa hai phiên bản. Kết luận chính giữ theo lần chấm gốc. Coi là **đổi** khi chênh lệch đổi dấu, hoặc p của J1, J3, J5 vượt 0,05 (bản gốc đều dưới 0,05).

H4, H4.a, M4 chỉ đếm trả lời hay từ chối nên không phụ thuộc giám khảo. H2, H3 không được kiểm lại vì cần chấm thêm B1+, B3 và B4 bỏ thứ bậc.

**Cách đọc K1, K2.**

| K1 | K2 | Câu được viết ở mục 5.9 |
|---|---|---|
| không đạt | đạt | Với số đoạn xấp xỉ nhau, cách ba tác nhân tìm giúp hơn một truy vấn; chưa thấy đóng góp của riêng số đoạn. |
| đạt | không đạt | Đọc nhiều đoạn hơn bằng một truy vấn đã giúp. Về ba truy vấn: chênh lệch K2 dưới 0,05 thì ghi "không phát hiện lợi ích riêng", từ 0,05 trở lên thì ghi "chưa đủ bằng chứng". |
| đạt | đạt | Cả số đoạn lẫn cách ba tác nhân tìm đều giúp. |
| không đạt | không đạt | Thực nghiệm chưa tách được hai yếu tố; giữ cách viết trung tính hiện nay. |

Nếu K1 có p Holm < 0,05 nhưng A thấp hơn B: ghi "đọc nhiều đoạn hơn bằng một truy vấn làm kết quả kém đi".

**Hai giới hạn luôn phải ghi kèm.** (a) K2 không tách được góc nhìn khỏi việc truy vấn do mô hình viết và bộ lọc luật, nên không viết "phân vai là đóng góp". (b) Bộ truy xuất chỉ xếp hạng lại 10 ứng viên đầu (`RERANK_TOP = 10`), nên k = 11 là 10 ứng viên đó cộng một đoạn theo thứ hạng gộp.

**Dự đoán ghi trước** (đo trên 21 tình huống tập phát triển, chỉ truy xuất, `docs/thesis/coverage_by_k.py`): tỉ lệ Điều căn cứ có trong prompt là 0,714 ở k = 5, 11 và 15, là 0,881 với ba truy vấn. Dự đoán K1 không đạt, K2 đạt.

## Tác giả chọn khi duyệt

Ngày 21/12 tác giả đã quyết không chấm lại Gemini; kế hoạch này xin đổi điểm đó.

| Phương án | Cấu hình chấm ở `locked-v1-j2` | Được gì | Lượt chấm tối đa | Chi phí | Thời gian chấm |
|---|---|---|---|---|---|
| **Đủ** (đề nghị) | `b1,b1_wide,b2,b4` | K1, K2, J1–J5, Bảng 5.20 cùng một giám khảo | khoảng 830 | khoảng 2,7 USD | khoảng 5,5 giờ |
| Rút gọn | `b1,b1_wide` | K1, K2, J3 | khoảng 500 | khoảng 1,6 USD | khoảng 3,5 giờ |

Ước theo `locked-m2`: 600 lượt gọi thật tốn 1,92 USD và khoảng 4 giờ. Số dư DeepSeek 4,56 USD (22/12). Gemini thêm khoảng 206 lượt, dưới 0,2 USD.

## Review Focus

1. DeepSeek đổi phiên bản giữa hai lần chấm: phân tích phải từ chối so sánh, không lặng lẽ trộn. Test ở Task 1.
2. Lượt chấm dừng giữa chừng hoặc còn dòng giám khảo hỏng: phân tích phải báo thiếu, không tính trên tập con. Test ở Task 1.
3. Gemini đã đổi từ 09/12: B1 k = 11 sinh hôm nay không còn so được với B1 k = 5 sinh hôm đó. Test và công cụ ở Task 2.
4. Chọn phương án rút gọn nên thiếu `b2`, `b4`: các dòng J tương ứng ghi "không chạy", K1 và K2 vẫn ra. Test ở Task 1.
5. Chạy nhầm k hoặc ghi đè kết quả gốc: kiểm k, 5 đoạn đầu trùng B1 và so với bản sao lưu ở Task 3, Task 4.

---

### Task 1: Module phân tích K1, K2, J

**Files:**
- Create: `legal_verify/analysis/k11.py`
- Test: `tests/test_analysis_k11.py`

**Interfaces:**
- Consumes: `load_rows`, `case_ok`, `cluster_of` (`analysis/outcomes.py`); `paired_compare`, `holm`, `ALPHA` (`analysis/stats.py`); `model2.describe`; `qa_bridge.article_key`.
- Produces:
  - `K_TESTS`, `J_TESTS`: hằng theo đúng bảng ở "Thiết kế chốt trước"; tên cấu hình của B1 k = 11 là `"b1_k11"`.
  - `check_rows(rows, n_cases) -> str`: tên giám khảo duy nhất; `ValueError` nếu cấu hình nào thiếu case, còn `judge_error`, hoặc lẫn phiên bản.
  - `compare_k(rows, cases_by_id) -> list[(mã, A, B, Comparison | None, p_holm)]`
  - `compare_j(new_rows, old_rows, cases_by_id) -> list[(mã, A, B, Comparison mới | None, Comparison cũ | None)]`
  - `judge_flips(new_rows, old_rows) -> dict[str, tuple[int, int]]`: số nhãn `reasoning_correct` đổi, số case cả hai lần đều có nhãn.
  - `coverage(seen, cases_by_id) -> tuple[float, float]`: số Điều trung bình và tỉ lệ Điều căn cứ có mặt, trên tình huống trả lời được; `seen` là `{case_id: seen_articles}`.
  - `to_markdown(judge, k_results, j_results, flips, cover, desc) -> str`: `cover` là `{cấu hình: kết quả coverage}`, `desc` là kết quả `model2.describe`.
  - CLI `python -m legal_verify.analysis.k11 --split locked --k11-tag T --rejudge-tags A,B --ref-tags C,D [--out FILE]`: in bảng; chỉ ghi file khi có `--out`; mã 2 khi thiếu `b1`, `b1_wide`, `b1_k11` hoặc `check_rows` ném lỗi.

- [ ] **Step 1: Viết test (phải đỏ)**

```python
import pytest

from fakes import make_case
from legal_verify.analysis import k11
from legal_verify.analysis.k11 import check_rows, compare_j, compare_k, coverage, judge_flips, to_markdown

CASES = {f"c{i}": make_case(id=f"c{i}") for i in range(8)}


def _rows(correct, judge="j@new", error=None):
    return {i: {"case_id": i, "requires_abstention": False, "answered": True, "reasoning_correct": correct,
                "judge_model": judge, "judge_error": error} for i in CASES}


def test_compare_k_directions_and_holm_over_two_tests():
    k1, k2 = compare_k({"b1": _rows(False), "b1_k11": _rows(False), "b1_wide": _rows(True)}, CASES)
    assert k1[:3] == ("K1", "b1_k11", "b1") and k1[3].diff == 0.0 and k1[4] == 1.0
    assert k2[:3] == ("K2", "b1_wide", "b1_k11") and k2[3].diff == 1.0 and k2[4] == pytest.approx(2 * 2 / 2**8)


def test_compare_j_pairs_new_with_old_and_allows_missing_b2_b4():
    new = {"b1": _rows(False), "b1_wide": _rows(True)}
    old = {"b1": _rows(True), "b1_wide": _rows(True), "b2": _rows(True), "b4": _rows(True)}
    j = {r[0]: r for r in compare_j(new, old, CASES)}
    assert list(j) == ["J1", "J2", "J3", "J4", "J5"]
    assert j["J3"][3].diff == 1.0 and j["J3"][4].diff == 0.0
    assert j["J1"][3] is None and j["J1"][4].diff == 0.0


def test_check_rows_rejects_mixed_judges_partial_scores_and_judge_errors():
    assert check_rows({"b1": _rows(True)}, 8) == "j@new"
    for bad in ({"b1": _rows(True), "b1_k11": _rows(True, judge="j@other")},
                {"b1": dict(list(_rows(True).items())[:7])}, {"b1": _rows(True, error="invalid_json")}):
        with pytest.raises(ValueError):
            check_rows(bad, 8)


def test_judge_flips_counts_only_cases_scored_by_both():
    old = _rows(True)
    old["c0"] = {**old["c0"], "reasoning_correct": None}
    assert judge_flips({"b1": _rows(False)}, {"b1": old, "b2": _rows(True)}) == {"b1": (7, 7)}


def test_coverage_counts_articles_not_clauses():
    seen = {i: ["BLDS2015_Dieu468_Khoan1", "BLDS2015_Dieu468_Khoan2", "BLDS2015_Dieu470"] for i in CASES}
    assert coverage(seen, CASES) == (2.0, 1.0)


def test_to_markdown_marks_pass_and_missing():
    new = {"b1": _rows(False), "b1_k11": _rows(False), "b1_wide": _rows(True)}
    md = to_markdown("j@new", compare_k(new, CASES), compare_j(new, new, CASES), {"b1": (0, 8)}, {"b1": (2.0, 1.0)}, {})
    assert "j@new" in md and md.count("| có |") == 1 and "không chạy" in md


def test_main_returns_2_when_scores_missing(tmp_path, monkeypatch):
    monkeypatch.setattr(k11.qa_bridge, "ROOT", tmp_path)
    (tmp_path / "results" / "t").mkdir(parents=True)
    assert k11.main(["--split", "locked", "--k11-tag", "t", "--rejudge-tags", "t", "--ref-tags", "t"]) == 2
```

- [ ] **Step 2: Chạy test** — `$PY -m pytest -q tests/test_analysis_k11.py`. Mong đợi: lỗi `ModuleNotFoundError: legal_verify.analysis.k11`.
- [ ] **Step 3: Cài `legal_verify/analysis/k11.py`** theo Interfaces, cùng kiểu với `analysis/model2.py`. Thứ tự phần trong bảng ra: giám khảo; K1, K2 (cột "Đạt" ghi `có` hoặc `không`); số Điều và độ phủ của `b1`, `b1_k11`, `b1_wide`; J1–J5 với cột mới và cột gốc cạnh nhau; nhãn đổi theo cấu hình; bảng `describe` theo nhóm. Ô thiếu dữ liệu ghi `không chạy`.
- [ ] **Step 4: Chạy test** — cùng lệnh, mong đợi 7 đạt; rồi `$PY -m pytest -q tests`, mong đợi 371 đạt.
- [ ] **Step 5: Chạy khô trên số liệu cũ**, coi B1 k = 5 là B1 k = 11, không ghi file:

```bash
PYTHONPATH=. $PY -m legal_verify.analysis.k11 --split locked --k11-tag locked-v1 --rejudge-tags locked-v1,locked-v1-x --ref-tags locked-v1,locked-v1-x
```

Mong đợi: K1 +0,000 (0/0, p Holm 1,0000); K2 +0,202 (22/5, p Holm 0,0030); J1 +0,247, J2 +0,045, J3 +0,202, J4 +0,033, J5 +0,246, cột mới bằng cột gốc; mọi nhãn đổi bằng 0; độ phủ `b1` 0,678, `b1_wide` 0,912. Lệch số nào thì dừng, sửa module.
- [ ] **Step 6: Commit** — `git add legal_verify/analysis/k11.py tests/test_analysis_k11.py && git commit -m "feat: analysis of single-query k=11 and re-judged Gemini answers (plan 6)"`

### Task 2: Kiểm Gemini có đổi từ 09/12 không

**Files:**
- Create: `legal_verify/drift.py`
- Test: `tests/test_drift.py`

**Interfaces:**
- Consumes: `b1_rag.draft_answer(llm, retriever, case, k) -> (chunks, fields | None)` với `fields = (claims, conclusion, abstained, reason)`; `qa_bridge.LLM(client, model, cache_dir, base_url, min_interval)`.
- Produces:
  - `signature(claims, abstained) -> tuple[bool, frozenset[str]]`: cờ từ chối và tập Điều được trích (theo `article_key`).
  - `changes(a, b) -> int`: số `case_id` chung có chữ ký khác nhau.
  - CLI `python -m legal_verify.drift --tag dev-v3 --split dev`: sinh lại B1 k = 5 hai lần trên cả 28 case của tập phát triển, mỗi lần một thư mục cache tạm mới; in `cũ–mới = x/28, mới–mới = y/28`; mã 0 khi `x − y ≤ 3`, mã 1 khi lớn hơn. Không ghi vào `results/` hay `.cache/`.

So `mới–mới` để trừ phần dao động sẵn có của Gemini ở temperature 0. Dùng tập phát triển để không chạm thêm vào tập kiểm thử: `dev-v3` sinh ngày 17/11 với đúng prompt B1 hiện nay, nên không lệch từ 17/11 thì cũng không lệch từ 09/12.

- [ ] **Step 1: Viết test (phải đỏ)**

```python
from legal_verify.drift import changes, signature


def test_signature_ignores_clause_level_and_wording():
    a = signature([{"text": "x", "citations": ["BLDS2015_Dieu468_Khoan1"]}], False)
    b = signature([{"text": "y", "citations": ["BLDS2015_Dieu468"]}], False)
    assert a == b == (False, frozenset({"BLDS2015_Dieu468"}))


def test_changes_counts_abstention_and_citation_differences_on_shared_cases():
    a = {"c1": signature([], True), "c2": signature([{"text": "x", "citations": ["LTM2005_Dieu301"]}], False), "c3": signature([], True)}
    b = {"c1": signature([], False), "c2": signature([{"text": "x", "citations": ["LTM2005_Dieu300"]}], False)}
    assert changes(a, b) == 2 and changes(a, a) == 0
```

- [ ] **Step 2: Chạy test** — `$PY -m pytest -q tests/test_drift.py`. Mong đợi: `ModuleNotFoundError: legal_verify.drift`.
- [ ] **Step 3: Cài `legal_verify/drift.py`** theo Interfaces. Câu JSON hỏng có chữ ký `None`. Lỗi `openai.APIError` để nổi lên.
- [ ] **Step 4: Chạy cả bộ test** — `$PY -m pytest -q tests`. Mong đợi 373 đạt.
- [ ] **Step 5: Commit** — `git add legal_verify/drift.py tests/test_drift.py && git commit -m "feat: check whether the generator changed since a tagged run"`

### Task 3: Sinh câu trả lời B1 k = 11

**Files:** Create (gitignore): `results/dev-k11/`, `results/locked-v1-k11/`, `results/plan6-run.log`

- [ ] **Step 1: Kiểm trước khi chạy**

```bash
git status --porcelain legal_verify   # không in gì
PYTHONPATH=. $PY -m legal_verify.preflight --tag locked-v1-k11 --dev-tag dev-v3 --configs b1
```

Mong đợi: mọi mục [ĐẠT], trừ dòng giám khảo [LỖI] vì script còn chờ phiên bản cũ. Dòng đó phải in `deepseek-flash@73542ed2c8053d571c85d712aa4ac397`; in phiên bản khác thì dừng, báo tác giả (Bảng 5.20 không còn cùng giám khảo với `locked-m2`). Số dư phải từ 3,0 USD (phương án đủ) hoặc 2,0 USD (rút gọn).
- [ ] **Step 2: Kiểm lệch phiên bản** — `PYTHONPATH=. $PY -m legal_verify.drift --tag dev-v3 --split dev` (56 lượt gọi). Mã 0 thì đi tiếp. Mã 1 thì dừng, báo tác giả hai con số; phương án khi đó là sinh lại cả B1 và B1 đọc rộng trong cùng ngày, cần tác giả đồng ý.
- [ ] **Step 3: Chạy thử tập phát triển** — `PYTHONPATH=. $PY -m legal_verify.run --config b1 --split dev --k 11 --tag dev-k11`. Mong đợi `done=28`. Không chấm.
- [ ] **Step 4: Kiểm bằng script** (dùng lại ở Step 6 với `locked-v1-k11 locked-v1 122`):

```bash
cat > results/check_k11.py <<'P'
import json, sys
new, old, n = sys.argv[1], sys.argv[2], int(sys.argv[3])
L = lambda t: {r["case_id"]: r for r in map(json.loads, open(f"results/{t}/b1/answers.jsonl", encoding="utf-8"))}
a, b = L(new), L(old)
assert len(a) == n and a.keys() == b.keys(), (len(a), n)
assert all(r["trace"]["k"] == 11 and len(r["trace"]["retrieved"]) == 11 for r in a.values()), "sai k hoặc thiếu đoạn"
assert all(a[i]["trace"]["retrieved"][:5] == b[i]["trace"]["retrieved"] for i in a), "5 đoạn đầu khác B1 k = 5"
print("ĐẠT; câu hỏng:", [i for i, r in a.items() if r["error"]])
P
$PY results/check_k11.py dev-k11 dev-v3 28
```

Mong đợi `ĐẠT; câu hỏng: []`.
- [ ] **Step 5: Chạy tập kiểm thử** (nền, khoảng 1 giờ, 122 lượt gọi):

```bash
nohup bash -c 'for i in $(seq 20); do PYTHONPATH=. "$0" -m legal_verify.run --config b1 --split locked --k 11 --tag locked-v1-k11 --allow-locked; rc=$?; [ $rc -ne 3 ] && break; sleep 120; done; echo "exit=$rc"' "$PY" > results/plan6-run.log 2>&1 &
```

Mong đợi cuối log: `exit=0`.
- [ ] **Step 6: Kiểm** — `$PY results/check_k11.py locked-v1-k11 locked-v1 122`. Có câu hỏng thì xoá các dòng đó, chạy lại Step 5 một lần. Còn hỏng 1–6 câu thì giữ (tính là sai, như B0); từ 7 câu (trên 5%) thì dừng, báo tác giả.

### Task 4: Chấm, phân tích, báo tác giả

**Files:** Create (gitignore): `results/locked-v1-j2/`, `results/plan6-score.log`, `results/locked-v1-k11/k11.md`

- [ ] **Step 1: Chép câu trả lời sang tag chấm lại** (phương án rút gọn: bỏ `b2 b4`)

```bash
for c in b1 b2 b4; do mkdir -p results/locked-v1-j2/$c && cp -n results/locked-v1/$c/answers.jsonl results/locked-v1-j2/$c/; done
mkdir -p results/locked-v1-j2/b1_wide && cp -n results/locked-v1-x/b1_wide/answers.jsonl results/locked-v1-j2/b1_wide/
wc -l results/locked-v1-j2/*/answers.jsonl   # mỗi file 122
```

- [ ] **Step 2: Chấm** (nền, bắt đầu từ 17:00 ngày thường hoặc bất kỳ lúc nào cuối tuần; phương án rút gọn: đổi `b1,b1_wide,b2,b4` thành `b1,b1_wide`):

```bash
nohup bash -c 'export PYTHONPATH=.; for t in "locked-v1-k11 b1" "locked-v1-j2 b1,b1_wide,b2,b4"; do set -- $t; for i in $(seq 20); do "$0" -m legal_verify.score --split locked --tag $1 --configs $2; rc=$?; [ $rc -ne 3 ] && break; sleep 120; done; echo "$1 exit=$rc"; done' "$PY" > results/plan6-score.log 2>&1 &
```

Mong đợi: hai dòng `exit=0`. Cảnh báo "lẫn nhiều git_sha" ở `b2` là bình thường (câu trả lời gốc chạy qua nhiều commit chỉ sửa tài liệu).
- [ ] **Step 3: Kiểm phiên bản giám khảo sau khi chấm** — chạy lại lệnh `preflight` của Task 3. Dòng giám khảo phải in cùng phiên bản như trước khi chấm; ghi lại số dư để tính chi phí thật.
- [ ] **Step 4: Phân tích**

```bash
PYTHONPATH=. $PY -m legal_verify.analysis.k11 --split locked --k11-tag locked-v1-k11 --rejudge-tags locked-v1-j2 --ref-tags locked-v1,locked-v1-x --out results/locked-v1-k11/k11.md
```

Mong đợi mã 0 và một phiên bản giám khảo. Mã 2 vì thiếu case hoặc còn dòng giám khảo hỏng: chạy lại Step 2 một lần (chỉ chấm phần còn thiếu). Mã 2 vì lẫn phiên bản: dừng, báo tác giả, không gộp.
- [ ] **Step 5: Kiểm kết quả gốc không đổi và sao lưu**

```bash
diff -rq results/locked-v1 ~/backups/locked-v1-scored-20261213/results/locked-v1
diff -rq results/locked-v1-x ~/backups/locked-v1-x-20261214/locked-v1-x
B=~/backups/plan6-$(date +%F); mkdir -p "$B" && cp -r results/locked-v1-k11 results/locked-v1-j2 results/plan6-*.log "$B"/
```

Hai lệnh `diff` không được in dòng nào.
- [ ] **Step 6: Báo tác giả** bảng K1, K2, J1–J5, nhãn đổi, chi phí thật, dòng tương ứng ở bảng "Cách đọc", và mục nào bị coi là **đổi**. **Dừng ở đây chờ tác giả.**

### Task 5: Viết vào khoá luận (sau khi tác giả xem bảng)

**Files:**
- Modify: `docs/thesis/chuong5.md` (5.4 "Độ nhạy", 5.9, 5.10, 5.11.1, 5.11.3, 5.12), `docs/thesis/chuong6.md` (RQ2, "Tóm lại", 6.2, 6.3 hướng 2), `docs/thesis/chuong1.md` (1.4.2, 1.6.1), `docs/thesis/phan_dau.md` (tóm tắt, abstract, danh mục bảng, ký hiệu), `docs/HANDOFF.md`, `docs/NHAT_KY.md`

- [ ] **Step 1: Mục 5.9.** Thay đoạn "Tập đoạn trích này khác của B1…" bằng: mô tả B1 k = 11, kết quả K1, K2 (chênh lệch, khoảng tin cậy, cụm, p Holm), số Điều và độ phủ, câu ở bảng "Cách đọc", hai giới hạn (a), (b). Thêm hai dòng K1, K2 vào Bảng 5.17, đổi tên bảng thành "Các phép so sánh bổ sung trên 89 tình huống trả lời được (77 cụm)" ở cả `chuong5.md` và danh mục, ghi chú: "K1, K2 chấm bằng phiên bản giám khảo mới, hiệu chỉnh Holm riêng trên hai giá trị p". Không thêm B1 k = 11 vào Bảng 5.18 vì bảng đó dùng giám khảo cũ. Không tạo bảng mới, để khỏi đánh số lại.
- [ ] **Step 2: Mục 5.4 "Độ nhạy".** Thêm một đoạn về J: số nhãn đổi giữa hai phiên bản, J1, J3, J5 còn giữ hay không, và câu "H4 không phụ thuộc giám khảo". Mục nào **đổi** thì nêu thêm ở 5.11.3 và ở đoạn RQ tương ứng của Chương 6.
- [ ] **Step 3: Bảng 5.20 (chỉ khi chọn phương án đủ).** Thay phía Gemini bằng số chấm lại, đổi đầu đề thành "(mô tả; cùng một phiên bản giám khảo)", ghi chú rằng số Gemini ở đây là bản chấm lại nên có thể lệch Bảng 5.6. Sửa đoạn "Giám khảo" và "Trích dẫn và suy luận" của 5.10 và gạch "Hai mô hình sinh" ở 6.2 cho khớp; số 2–9% tính lại bằng cách thêm vào `main()` của `docs/thesis/audit_stats.py` một lời gọi `section_citation(load_rows(RESULTS / "locked-v1-j2", SECOND, cases), "Gemini, giám khảo mới", SECOND, sets)`.
- [ ] **Step 4: Sửa đồng bộ câu quy công.** Tìm mọi chỗ bằng `grep -n "tập đoạn trích mà ba tác nhân\|excerpts its three agents\|chưa thử tăng k\|k lớn hơn" docs/thesis/*.md`, viết lại theo đúng dòng đã chọn ở bảng "Cách đọc"; dòng "không đạt / không đạt" thì để nguyên. Thêm K1, K2 vào bảng ký hiệu ở `phan_dau.md`. Mục 1.4.2 đang ghi "Mỗi cấu hình chạy một lần trên tập kiểm thử với mỗi mô hình": thêm "riêng RAG cơ bản chạy thêm một lần với k = 11 (mục 5.9)".
- [ ] **Step 5: Kiểm và dựng lại** — đối chiếu mọi số mới với `results/locked-v1-k11/k11.md`; chạy `docs/thesis/check_overlap.py` cho các chương đã sửa (cách gọi ở đầu file); `PYTHONPATH=. $PY docs/thesis/build_docx.py --out docs/thesis/khoa_luan.docx --pdf docs/thesis/khoa_luan.pdf`, mong đợi `0 cảnh báo`.
- [ ] **Step 6: Commit** mỗi chương một commit; cập nhật HANDOFF mục 0 (0.00 câu 1, 0.01 RQ2, số dư DeepSeek), thêm mục nhật ký mới, commit. Không push.

## Không làm

Không thử k khác, không nới `RERANK_TOP`, không ghép số đoạn theo từng tình huống, không chạy B1 k = 11 trên `gpt-oss-120b`, không chấm lại B1+, B3 và các biến thể, chưa làm B4 v2.

## Đã sửa so với bản 22/12

- Bỏ H4.a khỏi phần kiểm giám khảo: chỉ số này không dùng giám khảo nên chấm lại không thể đổi.
- K2 đạt không còn được viết thành "phân vai là đóng góp", vì phép so chưa tách góc nhìn khỏi việc mô hình viết truy vấn và bộ lọc luật.
- Thêm kiểm lệch phiên bản Gemini, chặn trộn phiên bản giám khảo, giới hạn `RERANK_TOP`, và cách đọc cho đủ bốn tổ hợp K1, K2.
