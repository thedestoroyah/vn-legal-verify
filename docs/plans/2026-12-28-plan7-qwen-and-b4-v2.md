# Kế hoạch 7: Qwen4-35B và B4 v2 trên tập kiểm thử — Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

> **Trạng thái (28/12/2026, 21:30):** tác giả đã duyệt. Task 1, 2 xong, Task 3 đang chạy nền từ 20:40. **Bản này chỉ viết lại phần việc theo skill `writing-plans`.** Phép so, biên, cách đọc và dự đoán chốt lúc 18:44 (commit `081da60`), trước câu trả lời đầu tiên trên tập kiểm thử (20:40); file thiết kế chuyển chỗ nguyên văn, không sửa chữ nào.

**Goal:** Biết các kết quả chính trên Gemini có lặp lại trên một mô hình mã nguồn mở (Qwen4-35B) không, và bản rút gọn B4 v2 (5 lượt gọi) có kém B4 (13 lượt) quá 10 điểm phần trăm không.

**Architecture:** Chạy năm cấu hình bằng Qwen ở tag mới. B4 v2 lấy đúng câu trả lời `b1_wide` đã lưu của từng mô hình rồi thêm một lượt phản biện, nên không phải chấm lại câu trả lời. Mọi phép so đọc từ `scores.jsonl` do cùng một phiên bản giám khảo chấm.

**Tech Stack:** Python 3.14 (`.venv`), pytest, DeepInfra (`Qwen/Qwen4-35B-A3B`, `openai/gpt-oss-120b`), `gemini-3.1-flash-lite` (khoá miễn phí), DeepSeek `deepseek-flash`.

**Spec:** `docs/specs/2026-12-28-plan7-qwen-b4-v2-design.md`. Phương pháp thống kê: `docs/plans/2026-11-17-plan3-analysis.md`.

## Global Constraints

- Mọi lệnh chạy từ gốc repo, `PYTHONPATH=.`, `.venv/bin/python`. Không đọc, in hay chép khoá trong `.env`. Không dùng khoá trả phí `LLM_API_KEY`.
- **Không sửa `legal_verify/` ở cây chính khi chuỗi đang chạy**: mỗi bước của chuỗi nạp lại mã. Việc của Kế hoạch 8 làm ở worktree riêng.
- Không ghi đè câu trả lời hay điểm đã có ở `results/locked-*`. Tag của kế hoạch: `locked-q4` (mới), thêm `b4_v2` vào `locked-m2` và `locked-v1-j2`, `b4_v2x` vào `locked-v1-j2` và `locked-v1-jo`.
- Giữ nguyên prompt, kho, bộ truy xuất, `freeze.json`, temperature 0, k = 5, τ = 0.
- Chấm: một tiến trình, ngoài 08–11 và 13–17 giờ thứ Hai–Sáu, giám khảo đúng `deepseek-flash@73542ed2c8053d571c85d712aa4ac397`.
- Holm trên đúng bốn p ở mỗi nhóm (Q1–Q4, V1–V4); biên "không kém" 0,10; không kiểm định giữa các mô hình.
- Cấu hình nào hỏng JSON hơn 5% số câu (quá 6/122): dừng, báo tác giả, không sửa prompt.
- Báo đủ mọi kết quả, kể cả bất lợi. "Chưa đủ bằng chứng" không viết thành "không có tác dụng". Báo tác giả trước khi sửa khoá luận. Không push.

## Review Focus

1. Tiền DeepInfra hết giữa chừng: chuỗi phải dừng có mã lỗi, phần đã chạy còn nguyên, chạy lại thì nối tiếp. Kiểm ở Task 3, Step 4.
2. Giám khảo đổi phiên bản trước khi chấm: chuỗi phải dừng thay vì chấm lẫn hai phiên bản. Kiểm ở Task 3 (chuỗi so tên phiên bản) và Task 4.
3. Quota Gemini miễn phí hết nên thiếu V2: Holm tính trên ba phép là bản tạm, không được đưa vào kết luận. Task 5 làm đủ bốn phép.
4. B4 v2 dùng nhầm câu trả lời của mô hình khác: phép so vô nghĩa mà không báo lỗi. Mã ném `ValueError`; Task 4 so lại từng câu với bản gốc.
5. Qwen trả lời lẫn chữ Hán hoặc JSON hỏng: đếm và báo ở Task 4, không lặng lẽ tính là sai suy luận.

## File Structure

| File | Trách nhiệm |
|---|---|
| `legal_verify/pipelines/b4_v2.py` | `b4_v2`, `b4_v2x`: câu trả lời `b1_wide` cộng một lượt phản biện |
| `legal_verify/analysis/lean.py` | V1–V4: so bản rút gọn với B4, Holm, biên 0,10 |
| `legal_verify/analysis/votes.py` | Bảng mô tả: số phiếu phản biện, đổi người phản biện, hội đồng |
| `legal_verify/analysis/model2.py` | Q1–Q4 (có sẵn từ Kế hoạch 5) |
| `results/run_plan7_tonight.sh`, `results/run_q4.sh` | Chuỗi chạy, chấm, phân tích (không theo dõi trong git) |
| `results/check_plan7.py` | Kiểm tính toàn vẹn (Task 4, không theo dõi trong git) |
| `docs/plans/2026-12-29-plan7-ket-qua.md` | Kết quả và câu soạn sẵn cho khoá luận (Task 6) |

---

### Task 1: Mã cho B4 v2 và phép so

**Files:** `legal_verify/pipelines/b4_v2.py`, `legal_verify/retrieval_cache.py`, `legal_verify/run.py`, `legal_verify/score.py`, `legal_verify/analysis/{lean,votes}.py`; test cùng tên trong `tests/`.

**Interfaces:**
- Produces: cấu hình `b4_v2`, `b4_v2x`; `run --workers N`, `run --drafts <answers.jsonl của b1_wide>`; `score --no-claims`; `analysis.lean --runs "tên=tag[:cấu hình],…" --out <tag>`; `analysis.votes --wide <tag> [--answers <cấu hình>] --critics "tag:cấu hình,…" --out <tag> [--panel N]`.

- [x] **Step 1:** Viết test trước, cài đặt, chạy hết test. Commit `3f4d407`, `c23677e`, `ae77daa`, `c8465bb`, `1a96f4e`, `9b341be`, `081da60`, `828a039`; 409 test đạt.

### Task 2: Kiểm công cụ trên tập phát triển

**Files:** `results/dev-q4/` (không chấm).

- [x] **Step 1:** `results/run_q4.sh dev dev-q4`. Kết quả 28/12 18:39: 28/28 câu ở năm cấu hình, 0 lỗi, 0 câu hỏng JSON; lượt tìm luật trùng 28/28 với lần chạy 21/12.
- [x] **Step 2:** `analysis.votes --split dev --wide dev-v3 --answers b4_no_gate --critics dev-v3:b4 --out smoke` ra đúng số B4 đã báo: từ chối đúng 6/7, nhầm 3/21.

### Task 3: Chạy và chấm trên tập kiểm thử

**Files:** `results/locked-q4/`, `results/locked-m2/b4_v2/`, `results/locked-v1-j2/{b4_v2,b4_v2x}/`, `results/locked-v1-jo/b4_v2x/`; log `results/plan7-*.log`.

**Interfaces:**
- Produces: `answers.jsonl`, `scores.jsonl` của các cấu hình trên; `results/locked-q4/{model2,lean,votes}.md`, `results/locked-v1-jo/{votes,lean}.md`.

- [x] **Step 1:** Kiểm trước khi chạy: `git status --porcelain legal_verify` rỗng, không có tiến trình cũ (`pgrep -af 'run_plan7|legal_verify\.'`), máy cắm sạc.
- [x] **Step 2:** Khởi động nền: `START=now results/run_plan7_tonight.sh >> results/plan7-chain.log 2>&1`.
- [ ] **Step 3:** Chờ dòng `##### XONG chuỗi đêm` trong `results/plan7-chain.log`. Thứ tự: 1 gpt-oss `b4_v2`; 2, 3 `b4_v2x`; 3b Gemini `b4_v2`; 4 Qwen năm cấu hình; 5, 6 chấm; 7, 8 phân tích.
- [ ] **Step 4:** Chuỗi dừng sớm thì đọc log của bước đó. Lỗi 402 (hết tiền): báo tác giả nạp thêm. Lỗi khác: sửa nguyên nhân. Chạy lại đúng lệnh ở Step 2; phần đã xong được bỏ qua.

### Task 4: Kiểm tính toàn vẹn trước khi đọc kết quả

**Files:**
- Create: `results/check_plan7.py`

**Interfaces:**
- Consumes: các file của Task 3.
- Produces: in một dòng cho mỗi cấu hình rồi `ĐẠT`, hoặc dừng ở `AssertionError` nêu cấu hình sai.

- [ ] **Step 1:** Viết script với đúng các điều kiện sau.

```python
QWEN, OSS, GEM = "Qwen/Qwen4-35B-A3B", "openai/gpt-oss-120b", "gemini-3.1-flash-lite"
JUDGE = "deepseek-flash@73542ed2c8053d571c85d712aa4ac397"
# (tag, cấu hình): (mô hình trả lời, mô hình phản biện hoặc None, tag có b1_wide gốc hoặc None, phải có điểm)
RUNS = {("locked-q4", c): (QWEN, None, None, True) for c in ("b1", "b1_wide", "b2", "b4")} | {
    ("locked-q4", "b4_v2"): (QWEN, QWEN, "locked-q4", True), ("locked-m2", "b4_v2"): (OSS, OSS, "locked-m2", True),
    ("locked-v1-j2", "b4_v2x"): (GEM, QWEN, "locked-v1-x", True), ("locked-v1-jo", "b4_v2x"): (GEM, OSS, "locked-v1-x", False),
    ("locked-v1-j2", "b4_v2"): (GEM, GEM, "locked-v1-x", True)}
# Với mỗi mục: đúng 122 mã của split locked, không trùng; trace.model, trace.critic_model đúng; trace.k == 5;
# số câu error == "invalid_json" <= 6 và không có error nào khác; claims, conclusion trùng b1_wide gốc từng câu;
# scores.jsonl: 122 mã, mọi dòng judge_model == JUDGE, không dòng nào judge_error == "invalid_json".
# In thêm: số câu có chữ Hán ([一-鿿]) trong claims hoặc conclusion.
```

- [ ] **Step 2:** Run: `PYTHONPATH=. .venv/bin/python results/check_plan7.py`
Expected: chín dòng cấu hình rồi `ĐẠT`. Trước Task 5, chỉ `locked-v1-j2/b4_v2` được phép báo thiếu câu.

### Task 5: Bổ sung V2 (sau 15:00 ngày 29/12, khi quota Gemini miễn phí hồi)

**Files:** `results/locked-v1-j2/b4_v2/`, `results/locked-q4/lean.md`.

- [ ] **Step 1:** Chạy lại lệnh ở Task 3, Step 2. Expected: `3b đủ` trong `plan7-chain.log`, `lean.md` có bốn dòng mô hình và dòng "Holm trên 4 phép thử".
- [ ] **Step 2:** Chạy lại Task 4, Step 2. Expected: `ĐẠT`, không còn mục nào thiếu.
- [ ] **Step 3:** Sao lưu: `cp -r results/locked-q4 results/locked-v1-jo results/plan7-*.log ~/backups/plan7-2026-12-29/`, kèm `results/locked-m2/b4_v2`, `results/locked-v1-j2/{b4_v2,b4_v2x}`.

### Task 6: Viết kết quả

**Files:**
- Create: `docs/plans/2026-12-29-plan7-ket-qua.md`
- Modify: `docs/HANDOFF.md`, `docs/NHAT_KY.md`

- [ ] **Step 1:** Viết các mục, theo thứ tự: tóm tắt ba câu; kiểm tính toàn vẹn (Task 4); bảng Q1–Q4 và câu đọc theo đúng "Cách đọc" của thiết kế; bảng V1–V4 và câu đọc; ba bảng mô tả; so với "Dự đoán ghi trước" (ghi rõ chỗ sai); chi phí; câu soạn sẵn cho khoá luận (mục 5.10 mới, Phụ lục A cho gpt-oss, đoạn B4 v2, sửa 6.1–6.3 và tóm tắt).
- [ ] **Step 2:** Mọi số trong bảng chép từ `model2.md`, `lean.md`, `votes.md`; tính lại độc lập từ `scores.jsonl` tỉ lệ xử lý đúng của B4 và `b4_v2` ở `locked-q4`. Expected: khớp đến ba chữ số.
- [ ] **Step 3:** Báo tác giả bảng kết quả bằng tin nhắn, kèm việc cần chọn ở Task 7. Commit: `docs: plan 7 results`.

### Task 7: Đưa vào khoá luận (chờ tác giả đọc kết quả và chọn chỗ cắt)

**Files:**
- Modify: `docs/thesis/chuong5.md` (5.10, 5.11.3), `chuong1.md`, `chuong6.md`, `phan_dau.md`, `tai_lieu_tham_khao.md`, `docs/bao_ve/hoi_dap_hoi_dong.md`, `docs/nop_bai/dong_goi.py` (`RESULT_TAGS`)
- Create: `docs/thesis/phu_luc.md` (Phụ lục A: gpt-oss, giữ đủ số liệu M1–M4)

- [ ] **Step 1:** Chuyển nội dung gpt-oss của 5.10 sang `phu_luc.md`, đổi Bảng 5.19, 5.20 thành A.1, A.2; viết 5.10 cho Qwen từ câu soạn sẵn.
- [ ] **Step 2:** Cắt theo lựa chọn của tác giả ở HANDOFF mục 0.03. Run: `PYTHONPATH=. .venv/bin/python docs/thesis/dem_trang.py`. Expected: "không kể bảng" không quá 80.
- [ ] **Step 3:** Run: `PYTHONPATH=. .venv/bin/python docs/thesis/build_docx.py --pdf docs/thesis/khoa_luan.pdf`. Expected: 0 cảnh báo. Rồi với từng chương đã sửa và `phu_luc.md`: `python3 docs/thesis/check_overlap.py <DACNTT.txt> <file>` (cách tạo `DACNTT.txt` ở đầu script, PDF nguồn ở HANDOFF mục 0.02). Expected: tỉ lệ không cao hơn số ghi ở HANDOFF.
- [ ] **Step 4:** Commit: `docs: Qwen4-35B as the second generator, gpt-oss to appendix A`.
