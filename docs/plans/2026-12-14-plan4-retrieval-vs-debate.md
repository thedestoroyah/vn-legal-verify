# Kế hoạch 4: Tách tranh luận khỏi truy xuất (thực nghiệm bổ sung sau tập kiểm thử)

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [x]`) syntax for tracking.

> **Tiến độ (14/12 05:10):** Task 1–5 xong (`c9bf1d7`, `eb21f93`; tag `dev-x`, `locked-v1-x`; sao lưu `~/backups/locked-v1-x-20261214/`). Kết quả: X1 B2 vs `b1_wide` 0,888 vs 0,843, +0,045 [0,011; 0,091], cụm 4/0, p Holm 0,125 (không đạt, chênh < 0,05 → không phát hiện đóng góp riêng của tranh luận ở ca trả lời được); X2 `b1_wide` vs B1 0,843 vs 0,640, +0,202 [0,092; 0,310], 22/5, p Holm 0,003 (đạt). Bảng ở `results/locked-v1-x/extra.md`, mô tả thêm ở HANDOFF mục 0.1. **Task 6 xong 21/12** (tác giả đồng ý cách diễn giải; HANDOFF mục 17). Ghi chú cài đặt: `run` dùng `--config` (một cấu hình), không phải `--configs` như viết ở Task 4–5.

**Goal:** Trả lời câu hỏi B2, B4 hơn B1 nhờ tranh luận hay nhờ đọc gấp đôi số Điều (7,8 so với 3,6 trên `locked-v1`). Thêm cấu hình `b1_wide`: RAG một tác nhân, một lượt trả lời, nhưng đọc đúng tập đoạn trích mà ba tác nhân của B2 đã truy xuất.

**Bối cảnh:** HANDOFF mục 8, việc làm thêm số 0 (tác giả đồng ý 14/12); Chương 5 mục 5.9.1, Chương 6 mục 6.2 và 6.3 hướng 1. Đây là **thực nghiệm bổ sung sau khi đã thấy kết quả tập kiểm thử**, ngoài Kế hoạch 3 (đăng ký trước). File này chốt cấu hình, phép so sánh và cách đọc kết quả **trước khi chạy** `b1_wide` trên tập kiểm thử; khoá luận phải ghi rõ là phân tích bổ sung.

## Thiết kế (tác giả duyệt trước khi cài)

**Cấu hình `b1_wide`.** Với mỗi tình huống:
1. Ba truy vấn của ba tác nhân (`general`, `special`, `critic`) sinh bằng đúng hàm và prompt của tranh luận (`debate._query`). Cùng messages nên trúng cache của B2 `locked-v1`, không tốn lượt gọi thật.
2. Truy xuất như B2: mỗi tác nhân `search_laws(..., k=5, event_date, bộ lọc luật của tác nhân, POOL=50)`, gộp theo thứ tự thấy đầu, bỏ trùng `chunk_id`. Đây đúng là tập đoạn trích mà bước tổng hợp của B2 nhận.
3. Một lượt trả lời bằng **prompt của B1** (`ROLES["answer"] + BASE_RULES + EXCERPTS_ONLY`) trên tập đoạn trích đó. Không có lập trường tác nhân, không phản biện, không kiểm chứng, không cổng.
4. `first_retrieval` như B1, B2 (một lượt tìm chuẩn) để Tầng 1 so được; `seen_articles` là các Điều của tập đoạn trích gộp; `trace` lưu `queries` và `retrieved`.

Như vậy `b1_wide` khác B2 ở **đúng một điểm**: không có hai vòng tranh luận và lập trường đưa vào bước tổng hợp (cùng với khác biệt câu vai trò "trả lời" thay vì "tổng hợp" ở đầu system prompt). Khác B1 ở **đúng một điểm**: tập đoạn trích (gộp của ba truy vấn theo vai, khoảng 15 đoạn) thay vì 5 đoạn của một truy vấn chuẩn.

**Cài đặt.** Tách phần "3 truy vấn + truy xuất + gộp" của `debate.debate` thành hàm công khai `debate.agent_retrieval(llm, retriever, case, k, analysis=None)` trả `(queries, own, chunks)`; `debate.debate` gọi lại hàm này (hành vi không đổi, test `test_debate.py` hiện có phải giữ nguyên kết quả). Thêm `pipelines/b1_wide.py` và đăng ký `b1_wide` trong `registry.CONFIGS`. Không sửa cấu hình nào khác.

**Tag.** Chạy dưới tag riêng `locked-v1-x` (không ghi vào `locked-v1`, để thư mục đăng ký trước giữ nguyên). Thử trên tập phát triển dưới tag `dev-x`.

**Phép so sánh (thăm dò, Holm trên đúng 2 phép thử của kế hoạch này, α = 0,05):**

| Mã | A với B | Chỉ số | Tập | Câu hỏi |
|---|---|---|---|---|
| X1 | b2 với b1_wide | `ok` | Trả lời được (89) | Tranh luận có thêm gì ngoài việc đọc rộng? |
| X2 | b1_wide với b1 | `ok` | Trả lời được (89) | Đọc rộng có giúp RAG một tác nhân? |

Cùng phương pháp Kế hoạch 3: chênh lệch trung bình theo case, CI 95% bootstrap theo cụm (10.000 lần, seed 2026), kiểm định dấu chính xác trên cụm (`analysis.stats.paired_compare`), cụm như `outcomes.cluster_of`. Báo thêm (không kiểm định): bảng tổng `b1_wide` đủ cột như Bảng 5.6, tỉ lệ `ok` theo bốn nhóm, `answered` trên nhóm thiếu căn cứ, số lượt gọi.

**Cách đọc kết quả (chốt trước):**
- X1 đạt (p Holm < 0,05, B2 cao hơn) → tranh luận có đóng góp riêng ngoài việc đọc rộng.
- X1 không đạt và chênh lệch b2 − b1_wide < 0,05 → phần lớn mức tăng của B2 so với B1 đến từ việc đọc rộng; ghi rõ "không phát hiện đóng góp riêng của tranh luận", không viết "tranh luận vô dụng".
- X1 không đạt và chênh lệch ≥ 0,05 → chưa đủ bằng chứng, báo chênh lệch và CI.
- X2 đọc tương tự cho việc đọc rộng.
- Kết quả nào cũng không sửa Kế hoạch 3, không đổi kết luận H1–H4 đã báo; chỉ thêm một mục vào Chương 5 (dự kiến 5.5.1 hoặc 5.9.1) và sửa đoạn tương ứng ở Chương 6.

**Không làm:** không chỉnh prompt `b1_wide` sau khi xem kết quả tập phát triển (tập phát triển chỉ để kiểm lỗi cài đặt: tập đoạn trích trùng B2, cache trúng, JSON đọc được); không chạy lại B1, B2.

**Chi phí ước tính:** tập phát triển 28 lượt Gemini thật + khoảng 40 lượt chấm; tập kiểm thử 122 lượt Gemini thật + khoảng 180 lượt chấm (khoảng 0,7–1,1 USD; số dư DeepSeek 7,37 USD). Chấm ngoài giờ cao điểm DeepSeek.

## Các bước

### Task 1: Tách `agent_retrieval` khỏi `debate` (không đổi hành vi)

- [x] Viết test mới trong `tests/test_debate.py`: `agent_retrieval` trả đúng 3 truy vấn, `own` theo bộ lọc luật của từng tác nhân, `chunks` gộp không trùng theo thứ tự thấy đầu.
- [x] Chạy test, phải đỏ (hàm chưa có).
- [x] Cài `agent_retrieval`, cho `debate` gọi nó.
- [x] Chạy toàn bộ `tests/test_debate.py`, `tests/test_b4.py` và cả bộ test: phải xanh như trước.

### Task 2: Cấu hình `b1_wide`

- [x] Test trong `tests/test_b1_wide.py` (theo mẫu `test_b1.py`, dùng `fakes`): system prompt là prompt B1; user prompt chứa mọi đoạn trích gộp; `seen_articles` là Điều của tập gộp; `first_retrieval` từ truy vấn chuẩn; `llm_requests` = 4 (3 truy vấn + 1 trả lời) khi không trúng cache; JSON hỏng → `error="invalid_json"`; `build_pipeline("b1_wide", ...)` dựng được.
- [x] Chạy test, phải đỏ.
- [x] Cài `pipelines/b1_wide.py`, thêm vào `registry.CONFIGS`.
- [x] Chạy cả bộ test, phải xanh. Commit.

### Task 3: So sánh bổ sung

- [x] Thêm `legal_verify/analysis/extra.py` (CLI `python -m legal_verify.analysis.extra --split <split> --main-tag <tag> --extra-tag <tag>`): đọc `b1`, `b2` từ tag chính và `b1_wide` từ tag phụ bằng `outcomes.load_rows`, chạy X1, X2 bằng `paired_compare`, Holm trên 2 p, in bảng Markdown và ghi `results/<extra-tag>/extra.md`.
- [x] Test nhỏ với dữ liệu giả (một trường hợp A hơn B rõ, một trường hợp bằng nhau). Commit.

### Task 4: Chạy thử trên tập phát triển (`dev-x`)

- [x] `run --split dev --tag dev-x --configs b1_wide`; kiểm: 28/28 câu, không `invalid_json`, `seen_articles` của `b1_wide` trùng `seen_articles` của B2 `dev-v3` ở mọi case, số lượt gọi thật khoảng 1 mỗi case (3 lượt truy vấn trúng cache).
- [x] Chấm `dev-x` ngoài giờ cao điểm, chạy `analysis.extra` trên `dev-v3`/`dev-x`. Chỉ để kiểm công cụ; không chỉnh prompt theo kết quả.

### Task 5: Chạy tập kiểm thử (`locked-v1-x`)

- [x] `preflight`; `run --split locked --allow-locked --tag locked-v1-x --configs b1_wide`; kiểm như Task 4 (so `seen_articles` với B2 `locked-v1`, 122/122).
- [x] Chấm ngoài giờ cao điểm (`score --split locked --tag locked-v1-x --configs b1_wide`), kiểm `judge_failures` = 0 và phiên bản giám khảo `bc19ba97…`. **Chỉ một tiến trình** (kiểm `pgrep -af legal_verify` trước khi chạy).
- [x] `analysis.extra --split locked --main-tag locked-v1 --extra-tag locked-v1-x`; sao lưu `results/locked-v1-x/` và `.cache/`.
- [x] Báo tác giả bảng kết quả trước khi viết vào khoá luận.

### Task 6: Viết vào khoá luận (sau khi tác giả xem kết quả)

- [x] Chương 5: thêm mục phân tích bổ sung (ghi rõ chạy sau khi thấy kết quả tập kiểm thử, theo Kế hoạch 4), cập nhật 5.9.1 và giới hạn ở 5.9.2.
- [x] Chương 6: sửa đoạn RQ2 ở 6.1.2, hạn chế ở 6.2 và hướng 1 ở 6.3 theo kết quả.
- [x] Kiểm trùng 8 từ, cập nhật HANDOFF, commit. (21/12: mục 5.9 mới, Bảng 5.17–5.18; mục cũ 5.9 → 5.10, 5.10 → 5.11; HANDOFF mục 17.)

## Điểm tác giả cần duyệt

1. Cấu hình `b1_wide` dùng prompt B1 trên tập đoạn trích gộp của B2 (không dùng prompt tổng hợp của B2).
2. Hai phép so sánh X1, X2, Holm trên 2 p, và cách đọc kết quả ở trên.
3. Chạy dưới tag riêng `locked-v1-x`, thử trước trên tập phát triển.
4. Sửa nhỏ `debate.py` (tách hàm, không đổi hành vi).
