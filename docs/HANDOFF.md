# HANDOFF — KLTN (cập nhật 21/12/2026)

Đọc file này đầu phiên mới để nối tiếp công việc. Đường dẫn tương đối tính từ `Graduation_Thesis/`, trừ khi ghi rõ là tính từ `vn-legal-verify/`. Từ 17/11 file này được theo dõi trong git (tác giả bỏ dòng gitignore); các commit `51a5705`..`77be429` còn chứa bản cũ (xem bẫy ở mục 5). Nhật ký phiên 12/12 tối – 14/12 sáng ở **mục 15**; phiên 18/12 (báo cáo tuần 12/12–18/12 và Excel tuần 19) ở **mục 16**; phiên 21/12 (Task 6 Kế hoạch 4: viết `b1_wide` vào Chương 5–6) ở **mục 17**. Từ 14/12 05:10 đến 21/12 không có thay đổi nào ở kho mã hay `results/`.

## 0. Điểm dừng (thứ Hai 14/12/2026, 05:10)

**Thực nghiệm chính xong hết; nháp khoá luận đủ 6 chương; tác giả CHƯA duyệt khoá luận và CHƯA quyết các điểm còn mở ở mục 0.2** (tác giả dặn 14/12 lúc 05:05: "ghi handoff để làm sau"; các quyết định đã có trong phiên ghi ở mục 15.6). Phiên mới **hỏi tác giả các điểm ở mục 0.2 trước khi làm việc phụ thuộc vào chúng**. Không còn tiến trình nào chạy. Cây git sạch; mọi thay đổi đã commit trên `main`, **tác giả push**.

### 0.1 Hiện trạng

- **Tập kiểm thử `locked-v1`** (122 case × 10 cấu hình): chạy 09/12 14:28 – 11/12 02:59, chấm 12/12 22:25 – 13/12 02:40 (`judge_failures` 0, giám khảo `deepseek-flash@bc19ba97…` ở mọi dòng), phân tích đăng ký trước tối 13/12, khoảng 22:30 (`results/locked-v1/analysis/`). Sao lưu: `~/backups/locked-v1-20261211/` (trước khi chấm), `~/backups/locked-v1-scored-20261213/` (sau chấm, có cả `analysis/`).
- **Kết quả đăng ký trước** (Holm trên 4 phép thử chính, α = 0,05; ok = trả lời đúng hoặc từ chối đúng):
  - **H1 ủng hộ:** B2 vs B1 trên 89 case trả lời được, 0,888 vs 0,640, +0,247 [0,130; 0,366], p Holm 0,0013. Thăm dò: B4 vs `b4_no_debate` +0,180 (p 0,004); B4 vs B2 −0,056 (1/6 cụm, p 0,125).
  - **H2 chưa đủ bằng chứng:** B3 vs B1+ (mệnh đề có vấn đề) 0,276 vs 0,263, p 1,0. Thăm dò: B4 vs `b4_no_verify` −0,114 (0/7, p 0,016).
  - **H3 chưa đủ bằng chứng:** B4 vs `b4_no_hierarchy` trên xung đột 0,818 vs 0,848 (0/1). Thăm dò: B4 thua B2 ở xung đột 0,818 vs 0,939 (0/4, p 0,125), 5/6 case B4 sai ở nhóm này là từ chối nhầm.
  - **H4 ủng hộ một phần:** B4 trả lời 27,3% ca thiếu căn cứ so với 51,5% của `b4_no_gate` (0/8, p Holm 0,023); điều kiện độ phủ không đạt (0,888 so với 0,966, cận trên CI 0,138 > 0,10).
  - **Tổng ok/122:** B0 0,295 · B1 0,557 · B1+ 0,590 · B2 0,770 · B3 0,574 · **B4 0,803** · `b4_no_debate` 0,574 · `b4_no_verify` 0,746 · `b4_no_hierarchy` 0,811 · `b4_no_gate` 0,779. Ablation: ② +0,230 (29/5 cụm); ③⑤ +0,057; ④ −0,008; ⑥ +0,025. Độ nhạy (bỏ 9 case mục 4.3): H1–H4 không đổi. Đọc tay 9 case (13/12): không case nào cần sửa nhãn hay điểm.
  - Bảng đủ chỉ số: `results/locked-v1/summary.md`, `analysis/analysis.md`; trong khoá luận là Bảng 5.6–5.16.
- **Thực nghiệm bổ sung Kế hoạch 4** (`docs/plans/2026-12-14-plan4-retrieval-vs-debate.md`, tác giả duyệt 14/12; Task 1–6 xong; Task 6 viết vào khoá luận 21/12, mục 17): cấu hình `b1_wide` = RAG một lượt, prompt B1, đọc đúng tập đoạn trích gộp của ba tác nhân B2. Tag `dev-x` (28 case) và `locked-v1-x` (122 case; 122/122 câu đọc đúng tập Điều của B2, 0 câu hỏng, `judge_failures` 0, một tiến trình chấm, 176 lượt). Sao lưu `~/backups/locked-v1-x-20261214/` (`results/locked-v1-x`, `results/dev-x`, `.cache`). Kết quả (`results/locked-v1-x/extra.md`, ca trả lời được, n 89):
  - **X1 B2 vs `b1_wide`:** 0,888 vs 0,843, +0,045 [0,011; 0,091], cụm 4/0, p Holm 0,125 → theo quy tắc đã chốt (không đạt, chênh < 0,05): **không phát hiện đóng góp riêng của tranh luận** trên ca trả lời được.
  - **X2 `b1_wide` vs B1:** 0,843 vs 0,640, +0,202 [0,092; 0,310], 22/5, p Holm 0,003 → **đọc rộng giúp rõ**; khoảng 80% mức B2 hơn B1 đến từ việc đọc gấp đôi số Điều.
  - Mô tả (không kiểm định): ok toàn tập `b1_wide` 0,680; theo nhóm `b1_wide`/B2/B1: một bước 0,958/0,958/0,792, nhiều bước 0,719/0,781/0,594, xung đột 0,879/0,939/0,576, **thiếu căn cứ 0,242/0,455/0,333**; FAR `b1_wide` 0,758 (B1 0,667, B2 0,545): đọc rộng không giúp từ chối.
  - Lưu ý khi viết: tổng hợp của B2 dùng câu vai "tổng hợp", `b1_wide` dùng prompt B1 (khác biệt này nằm trong X1); CI bootstrap của X1 không chứa 0 nhưng kiểm định dấu chỉ có 4 cụm lệch; H1 vẫn ủng hộ nhưng diễn giải đổi (phần lớn do truy xuất). Trên `dev-x`: `b1_wide` 21/21 ca trả lời được (chỉ để kiểm công cụ, không chỉnh gì).
- **Khoá luận** (`docs/thesis/`, tác giả chưa duyệt file nào): Chương 1–6 và phần đầu đủ nội dung, không còn `[TODO-khoá]`. Chương 5 đủ kết quả `locked-v1` (13/12 tối), Chương 6 nháp (14/12 00:07), Hình 5.1–5.5 (`figures/hinh_5_*.png`, matplotlib), RQ2 ở mục 1.3.1 đã sửa khớp cài đặt (14/12). Tên tập trong khoá luận: "tập kiểm thử" (122) và "tập phát triển" (28). Kiểm trùng 8 từ với DACNTT: Chương 5 0,1%, Chương 6 1,9%, Chương 1 3,6% (tiêu đề), phần đầu 10,9% (toàn bộ ở lời cam đoan theo mẫu Khoa). **Kết quả Kế hoạch 4 đã viết vào khoá luận 21/12** (Chương 5 mục 5.9 mới, Bảng 5.17–5.18; mục Thảo luận nay là 5.10, Tiểu kết 5.11; Chương 6, tóm tắt, abstract; mục 17).
- **Số dư DeepSeek:** 7,37 USD sau khi chấm `locked-v1` (13/12), trừ thêm phần chấm `dev-x` (42 lượt) và `locked-v1-x` (176 lượt), chưa đọc lại số dư.

### 0.2 Chờ tác giả quyết hoặc duyệt (14/12; chưa quyết, trừ phần ghi [Đã quyết])

1. **[Đã làm 21/12, tác giả đồng ý cách diễn giải]** **Kế hoạch 4, Task 6:** viết kết quả `b1_wide` vào khoá luận (Chương 5 thêm mục phân tích bổ sung, sửa 5.9.1, 5.9.2, 5.10; Chương 6 sửa RQ2 ở 6.1.2, kết luận câu hỏi chính, hạn chế 6.2, hướng 1 ở 6.3; phần đầu: tóm tắt, abstract nếu cần). Tác giả muốn xem kết quả trước.
2. **Duyệt nội dung:** Chương 1–6, phần đầu (`phan_dau.md`), `tai_lieu_tham_khao.md`, hình 4.1, 4.2 (draw.io) và 5.1–5.5. **[Đã quyết 14/12] Thời điểm:** duyệt và dựng docx **sau các việc làm thêm** (làm thêm thì phải viết lại và duyệt lại).
3. **[21/12: Kế hoạch 5 (mô hình sinh thứ hai) đã viết, chờ tác giả duyệt: `docs/plans/2026-12-21-plan5-second-generator.md`, 5 điểm duyệt ở cuối file, trong đó chọn mô hình/nhà cung cấp và thanh toán do tác giả lo]** **Việc làm thêm tiếp theo** sau Kế hoạch 4 (mục 8): mô hình sinh thứ hai cho B1, B2, B4 → B4 v2 (nếu còn thời gian, cần case mới) → demo. Mỗi việc cần kế hoạch riêng cho tác giả duyệt. Kết quả Kế hoạch 4 có thể làm đổi thứ tự (ví dụ thêm `b1_wide` vào lần chạy mô hình thứ hai).
4. **Chỗ chỉ tác giả điền:** chi phí Gemini thực tế ở Chương 5 mục 5.1.6 (trang thanh toán project của bạn tác giả); tên người học Luật trong lời cảm ơn (`[Tác giả: ...]` ở `phan_dau.md`).
5. **Excel kế hoạch:** **[Đã làm 18/12]** tuần 19 chốt 100%, kế hoạch tuần 20–22 viết lại (mục 16); còn xem lại các mức % tuần 14–18 Claude đề xuất 10/12 (mục 6) và các ô tuần 20–22 Claude thêm ghi chú "làm trước".
6. **Báo cáo tuần:** **[Đã làm 18/12]** `Week 12.12-18.12/` (docx, pptx; không làm pdf theo ý tác giả). Tuần lịch 14/12–20/12 hay 07/12–13/12 không có báo cáo riêng; việc làm tiếp sau 14/12 chưa có số liệu mới.

### 0.3 Việc kỹ thuật cần nhớ

- **Không chạy `score` hay `run` từ hai phiên cùng lúc** (`score` không khoá file). Trước khi chạy nền: `ps -eo pid,args | grep "[l]egal_verify"`. Sự cố 12/12: hai phiên cùng chấm `locked-v1`, 976/1.220 câu có 2 dòng chấm; tác giả chọn giữ dòng mới nhất (mục 15.1); Chương 5 mục 5.1.5, 5.1.6 đã khai.
- Chấm DeepSeek chỉ ngoài 08–11 và 13–17 giờ Việt Nam, thứ Hai–Sáu.
- Lệnh `run` có `--config` (một cấu hình), `score` có `--configs` (nhiều). `score` ghi đè `summary.md` theo `--configs`: chấm `locked-v1` thì luôn truyền đủ 10 cấu hình; `b1_wide` ở tag riêng `locked-v1-x`.
- `timeout` của lệnh foreground có thể cắt lượt chạy dài giữa chừng (đã gặp ở `dev-x`): chạy nền, ghi log ra file.

### 0.4 Chi tiết `locked-v1` cần cho khoá luận (giữ nguyên từ các phiên trước)

- **B0 `cf_L2_1`, `ds_sh_06` (`error=invalid_json`) [Đã quyết 11/12: giữ như hiện tại]:** không phải JSON hỏng; Gemini trả rỗng, `finish_reason = content_filter: RECITATION` (bộ lọc chép nguyên văn chặn khi B0 đọc lại điều luật từ trí nhớ), lặp lại ở temperature 0, chạy lại vẫn bị chặn. Bộ chấm tính là đã trả lời, nhãn OTHER. Chương 5 mục 5.1.6 đã mô tả đúng nguyên nhân.
- **Kiểm toàn vẹn (11/12):** 10 file đọc được, không dòng hỏng, không `case_id` trùng trong `answers.jsonl`; `b4_no_verify`, `b4_no_hierarchy`, `b4_no_gate` có `trace.debate` trùng B4 ở mọi case.
- **`git_sha` lẫn là lành tính** (`git diff 6487420 HEAD -- legal_verify data` rỗng lúc chạy; các commit giữa chừng chỉ sửa tài liệu). Phân bố: B0 120 `6487420` + 2 `1480f0e`; B1, B1+ `6487420`; B2 45 `6487420` + 77 `77bd5c4`; B3, B4, `b4_no_debate` `77bd5c4`; `b4_no_verify` 13 `77bd5c4` + 109 `63e1e74`; `b4_no_hierarchy` 65 `63e1e74` + 57 `1480f0e`; `b4_no_gate` `1480f0e`. `score` in cảnh báo "lẫn nhiều git_sha" cho B0, B2, `b4_no_verify`, `b4_no_hierarchy`: bình thường. Từ 14/12 `legal_verify` có thay đổi (Kế hoạch 4: tách `debate.agent_retrieval`, thêm `b1_wide`, `analysis.extra`); 10 cấu hình cũ không đổi hành vi (cả bộ test giữ nguyên), nhưng chạy lại `locked-v1` sẽ ghi `git_sha` mới.
- **Lệnh tái lập** (từ `vn-legal-verify/`, `$PY` ở mục 5): `PYTHONPATH=. $PY -m legal_verify.score --split locked --tag locked-v1 --configs b0,b1,b1plus,b2,b3,b4,b4_no_debate,b4_no_verify,b4_no_hierarchy,b4_no_gate` (dùng lại dòng đã chấm, không tốn lượt), `PYTHONPATH=. $PY -m legal_verify.analysis --split locked --tag locked-v1`, `python3 docs/thesis/locked_stats.py` (số liệu bổ sung Chương 5), `PYTHONPATH=. $PY -m legal_verify.analysis.extra --split locked --main-tag locked-v1 --extra-tag locked-v1-x` (Kế hoạch 4).

## 1. Bối cảnh

- **Đề tài:** Nghiên cứu và đề xuất Khung Tự kiểm chứng Đa tác nhân nhằm giảm thiểu Hallucination của LLM trong suy luận văn bản quy phạm pháp luật Việt Nam. Mã đề tài LV047.
- **Người thực hiện:** Phạm Huỳnh Quốc Đạt (52300098), làm cá nhân. **Tác giả chưa học Luật**, nên AI đề xuất và soạn nháp, tác giả duyệt, người học Luật kiểm.
- **GVHD:** PGS.TS. Lê Anh Cường.
- **Hạn nộp:** 23:59 ngày 23/01/2027 (nộp trễ không được nhận).
- **Lịch của Khoa:** báo cáo giữa kỳ 16–30/09/2026 (đã báo cáo); nộp cuối kỳ 13–23/01/2027; GVHD xác nhận cho ra hội đồng 18–22/01/2027; gặp GV phản biện 15–20/02/2027; bảo vệ 01–06/03/2027.
- **Lịch tuần của đề tài:** tuần 1 bắt đầu 06/08/2026, mỗi tuần 7 ngày (tuần 13 = 29/10 – 04/11, **tuần 14 = 05/11 – 11/11**). Thư mục báo cáo tuần đặt theo tuần lịch thứ Hai – Chủ nhật (đã làm: `Week 26.10-01.11/`, `Week 02.11-08.11/`; tuần sau: `Week 09.11-15.11/`).
- **DACNTT** (`../IT_Project/vn-legal-qa`): cùng GVHD, cùng đề tài gốc, kết thúc 21/11/2026. KLTN kế thừa toàn bộ, thành viên Hoàng Sinh Hùng đã đồng ý; phải ghi công rõ trong báo cáo. Hai môn làm song song.
- **Cách làm việc:** không chờ GVHD duyệt từng bước; tác giả duyệt từng đợt nháp case (7–10 case mỗi đợt) rồi mới làm đợt tiếp; mọi bước xong đều commit. **Claude commit và merge ở máy, không push; tác giả kiểm rồi tự push.**
- **Định nghĩa thành công:** trả lời được câu hỏi nghiên cứu với thực nghiệm công bằng. **Đề cương do tác giả tự lập, không bắt buộc**; cách làm cụ thể do tác giả quyết, không cần giữ đề cương đồng bộ.
- **Quyền quyết định:** việc B4 có thể thua ở một số chiều, cách ánh xạ baseline (Self-RAG/CRAG → B1+, MAD → B2, CRITIC → B3), quy trình AI soạn nháp, mở rộng bộ test, cách chạy tập khoá đều do **tác giả quyết**. Không ghi trong báo cáo rằng GVHD đã đồng ý các điểm này.
- **Liên lạc GVHD:** buổi 30/10 không diễn ra (Thầy bận); tác giả đã nộp file để Thầy đọc. Thầy khó gặp: chỉ hỏi câu lớn, qua tin nhắn hoặc mail, không để việc nào phải chờ.
- **Báo cáo tuần:** chỉ làm khi tác giả yêu cầu, gồm 3 file docx, pdf, pptx, cùng thiết kế. Tuần 02/11–08/11 đã xong, tác giả đã duyệt (`628aaab`), đính chính `60b886a` (tụt ở `tm_in_04`, chi phí DeepSeek) và `af0ae6c` (21 cặp xung đột); tác giả chưa nộp lúc 06/11, nộp bản mới nhất.

## 2. Tài liệu chính

| File (từ `vn-legal-verify/`) | Nội dung |
|---|---|
| `docs/specs/2026-10-21-kltn-framework-design.md` | **Thiết kế, nguồn sự thật.** 6 cấu hình, B4, bộ test (§6: quy mô 150, 28/122), chấm điểm. Đã sửa 06/11: §3 (bỏ Batch), §4 (số lượt gọi thực tế), §5 (τ = 0,7; quyết định về ③), §6 (mở rộng), §10 (lịch còn lại) |
| `docs/plans/2026-10-21-plan1-foundation-benchmark-scoring.md` | Kế hoạch 1, xong toàn bộ. Sổ ruling R1–R18: `docs/plans/2026-10-21-plan1-progress-rulings.md` |
| `docs/plans/2026-11-05-plan2-b2-b3-b4-ablation.md` | Kế hoạch 2 (11 task). Task 1–10 xong, Task 11 bỏ; đầu file có ghi chú phần nào đã hết hiệu lực |
| `docs/plans/2026-11-17-plan3-analysis.md` | **Kế hoạch 3: phân tích đăng ký trước** (tác giả duyệt 17/11), cài ở `legal_verify/analysis/`. Sửa phép thử sau khi thấy kết quả tập khoá thì phải khai trong khoá luận |
| `docs/plans/2026-12-14-plan4-retrieval-vs-debate.md` | **Kế hoạch 4: tách tranh luận khỏi truy xuất** (tác giả duyệt 14/12; thực nghiệm bổ sung sau tập kiểm thử, ngoài đăng ký trước). Task 1–5 xong 14/12, Task 6 (viết vào khoá luận) chờ tác giả |
| `.superpowers/sdd/2026-11-05-plan2-b2-b3-b4-ablation/progress.md` | **Sổ ghi Kế hoạch 2** (gitignore, chỉ ở máy): bảng rà soát trước khi chạy, quyết định P1–P20, các lỗi nhỏ đã hoãn, kết quả review từng task, chẩn đoán ③ và kết quả `smoke-v3` ở cuối sổ. **Không xoá** trước lần review cuối. Cùng thư mục có `run_rotate.sh` (mục 5) |
| `results/verify-replay-2026-11-06/` | Bằng chứng chẩn đoán ③ (gitignore): số liệu, script phát lại. Cần cho phần giới hạn của khoá luận |
| `data/cases/cases.jsonl` | Bộ test 150 case |
| `data/cases/changelog.md` | Nhật ký thay đổi tập khoá (mở rộng 06/11) |
| `data/cases/conflict_candidates.md` | 23 ứng viên cặp xung đột kèm nguyên văn hai Điều; 21 cặp đang được chọn (T5 bỏ 06/11) |
| `results/dev-v3/summary.md`, `b4_tau_curve.md`, `analysis/` | **Kết quả dev cuối** (gitignore), 10 cấu hình, τ = 0. Số E2 trong `summary.md` là trước khi sửa lỗi E2 ở `4aaa36f` (số đúng ở mục 8 bước 7). `results/dev-v2/` là bản trước khi chỉnh ở `a74b8a9`; `results/dev-v1/` sai do lỗi ngoặc vuông; `results/smoke-v3/` chỉ chạy thử |
| `results/locked-v1/` | **Kết quả tập kiểm thử** (gitignore): `*/answers.jsonl`, `*/scores.jsonl` (976 case có 2 dòng chấm, mục 0.3), `summary.md`, `analysis/` (analysis.md, analysis.json, 4 PNG), `score-20261212.log` (bị hai tiến trình ghi đè, không đầy đủ) |
| `results/locked-v1-x/`, `results/dev-x/` | **Kế hoạch 4** (gitignore): `b1_wide` trên tập kiểm thử và tập phát triển; `locked-v1-x/extra.md` là bảng X1, X2; log `run.log`, `score.log` |
| `docs/thesis/locked_stats.py`, `docs/thesis/hinh_5_1_tau.py` | Số liệu bổ sung của Chương 5 (lý do từ chối, bước sửa B3, khối ④, RQ1, token) và vẽ Hình 5.1; chỉ đọc `results/` |
| `data/agreement/claims_dat_graded.csv`, `answers_dat_graded.csv` | **Bản tác giả đã chấm tay** (17/11) để đo độ khớp giám khảo; `claims.csv`, `answers.csv` là mẫu trống cùng nội dung |
| `docs/managements/` | Báo cáo giữa kỳ, báo cáo tuần, file kế hoạch Excel (mục 6) |
| `docs/thesis/chuong2.md` | **Nháp Chương 2** (17/11), chờ tác giả duyệt (mục 8). `chuong2_draft.md` là bản 05/11, giữ làm vết |
| `docs/thesis/chuong1.md` | **Nháp Chương 1** Tổng quan đề tài (05/12). Mục 1.6.1 còn chỗ tóm tắt kết quả tập khoá |
| `docs/thesis/chuong2.md`, `chuong3.md` | **Chương 2 Tổng quan tài liệu, Chương 3 Cơ sở lý thuyết** (05/12): tách từ nháp Chương 2 cũ (17/11, bản gốc ở commit `06e9f76`), đánh số lại, sửa dẫn chéo; thêm mục 2.4.3 (DACNTT), 3.7 (kiểm định thống kê), hai tiểu kết mới |
| `docs/thesis/chuong6.md` | **Nháp Chương 6** Kết luận và hướng phát triển (14/12). Chờ tác giả duyệt |
| `docs/thesis/chuong5.md` | **Chương 5 đủ kết quả tập kiểm thử** (13/12): 5.1–5.10, Bảng 5.1–5.16, Hình 5.1 (14/12, `figures/hinh_5_1_tau.png`, script `docs/thesis/hinh_5_1_tau.py`), 5.2–5.5 (`figures/hinh_5_*.png`, chép từ `results/locked-v1/analysis/`). Số liệu bổ sung: `docs/thesis/locked_stats.py`. Chờ tác giả duyệt |
| `docs/thesis/tai_lieu_tham_khao.md` | Danh mục tài liệu chung (A văn bản luật theo năm, B APA theo ABC); phần B đã tra lại toàn bộ (09/12) |
| `docs/thesis/phan_dau.md` | **Nháp phần đầu** (09/12; 13/12 thêm câu kết quả ở tóm tắt, abstract và danh mục Hình 5.1–5.5, Bảng 5.6–5.16, chưa có Kế hoạch 4): lời cảm ơn (chỗ `[Tác giả: ...]` để điền tên người học Luật), lời cam đoan theo Mẫu 4-1, 4-2, tóm tắt, abstract (kết quả để `[TODO-khoá]`), danh mục hình, bảng, ký hiệu và chữ viết tắt. Chờ tác giả duyệt |
| `docs/thesis/figures/` | Hình 4.1, 4.2: file `.drawio` (nguồn, tác giả sửa bằng draw.io) và `.png` xuất bằng `drawio -x -f png -s 1.5 -o <png> <drawio> --no-sandbox`. Tác giả muốn mọi hình, sơ đồ vẽ bằng draw.io, **theo phong cách sơ đồ DACNTT** (`../IT_Project/vn-legal-qa/assets/diagrams/`): thanh tiêu đề xanh đậm `#1f3a5f` có biểu tượng cán cân, nhóm dạng swimlane có dải màu (xanh dương, xanh lá, vàng, xám, tím, cam), ô trắng bo góc có biểu tượng SVG phía trên, font Arial, mũi tên xanh đậm, vòng lặp cam, nhánh từ chối đỏ. Biểu tượng lấy từ file drawio của DACNTT (SVG base64, đổi màu theo nhóm) |
| `docs/thesis/chuong4.md` | **Nháp Chương 4** (05/12, khung 6 chương): thiết kế khung, các cấu hình, bộ chấm, tái lập. Chờ tác giả duyệt |
| `docs/thesis/check_overlap.py` | Kiểm trùng chuỗi 8 từ với văn bản PDF báo cáo DACNTT (đã nộp Turnitin 27/11); chạy trước khi giao mỗi chương |
| `docs/HƯỚNG DẪN BÁO CÁO/` | Quy định trình bày khoá luận, template, mẫu phiếu của Khoa (tác giả thêm 17/11) |
| `docs/background/Đề cương KLTN.md` | Đề cương, tuỳ chọn |
| `archive/poc/legal_reasoning_benchmark/` | Demo PoC cũ, không dùng kết quả của nó làm kết luận |

## 3. Các quyết định đã chốt

- **Model chính:** `gemini-3.1-flash-lite`, temperature 0. Dev dùng free tier. **Tập khoá chạy bằng API thường trên tài khoản đã bật thanh toán** (tác giả quyết 06/11, bỏ Batch API và Task 11). Đổi model thì chạy lại toàn bộ, không trộn.
- **Giá đã tra 06/11** (aistudio.google.com/docs/pricing): thường 0,25 USD vào / 1,50 USD ra mỗi 1M token; Batch 0,125 / 0,75. Free tier: Google dùng nội dung để cải thiện sản phẩm; trả phí: không. Ước tính tập khoá 122 case × 10 cấu hình: khoảng 2.700 lượt Gemini thật, dưới 2 USD gọi thường (ước lượng từ trace dev, 1 token ≈ 3 ký tự, chưa tính token thinking).
- **Giám khảo:** DeepSeek V4.1 Flash, tên `deepseek-flash`, phiên bản ghi là `alias@system_fingerprint` (hiện `deepseek-flash@bc19ba97cbe016479903222bb1578db6`). Giá 06/11 mỗi 1M token: vào 0,15 USD (trúng cache 0,003), ra 0,6 USD ngoài giờ cao điểm; **giờ cao điểm giá gấp đôi**: 01–04 và 06–10 UTC thứ Hai–Sáu (08–11 và 13–17 giờ Việt Nam). Chạy chấm ngoài khung đó. **Số dư 0,93 USD (17/11, sau `dev-v3`; đơn giá đo 17/11: 0,26 USD cho 66 lượt, khoảng 0,0039 USD/lượt)**; số dư 1,32 USD (tác giả báo 06/11), từ 1,94 USD lúc 05/11, tức đã tiêu 0,62 USD cho 102–176 lượt (không rõ 1,94 ghi trước hay sau đợt dev-v1 74 lượt): **khoảng 0,0035–0,0061 USD/lượt**, cao hơn nhiều so với tính theo chữ đầu ra (trung bình 1.400 ký tự), có thể do token suy luận ẩn. Ước tính: `dev-v3` tối đa 152 lượt (0,5–0,9 USD), 4 ablation tối đa 168 lượt (0,6–1,0 USD), nên 1,32 USD đủ cho `dev-v3` nhưng có thể thiếu nếu chấm thêm ablation; **tập khoá khoảng 1.300–1.500 lượt (4,6–9,2 USD) nên phải nạp thêm khoảng 10 USD**. Ghi số dư trước và sau lượt chấm `dev-v3` để tính lại đơn giá.
- **API:** mua trực tiếp ở Google và DeepSeek, không qua OpenRouter (nếu Google không cho bật thanh toán thì phải quyết lại, xem mục 8). Khoá trong `vn-legal-verify/.env` (gitignore): `LLM_API_KEY` và hai khoá free tier dự phòng `LLM_API_KEY1`, `LLM_API_KEY2`. Đổi khoá bằng biến môi trường của tiến trình (không in khoá); script mẫu đổi khoá tự động khi gặp 429 ở mục 5.
- **Người soạn nháp case:** Claude, không dùng `authoring.py` (nó gọi Gemini, tức để model được kiểm thử tự viết đề). Từ 06/11, nháp do **subagent ở ngữ cảnh riêng** soạn, bị cấm đọc `results/`, `.cache/`, `.superpowers/`, HANDOFF, `data/agreement/`, prompt và mã pipeline, để case mới không bị định hình theo kết quả.
- **6 cấu hình:** B0 Direct · B1 Naive RAG · B1+ tự phản tỉnh nội tại (mô phỏng Self-RAG/CRAG) · B2 tranh luận đa tác nhân (mô phỏng Du et al.) · B3 kiểm chứng bằng công cụ (mô phỏng CRITIC) · B4 khung đề xuất. **4 ablation:** `b4_no_debate`, `b4_no_verify`, `b4_no_hierarchy`, `b4_no_gate`.
- **B4 gồm 6 khối:** ① tách dữ kiện, quan hệ pháp luật, ngày; ② 3 tác nhân (luật chung, chuyên ngành, phản biện) × 2 vòng + tổng hợp, mỗi tác nhân tự truy xuất; ③ kiểm trích dẫn bằng code + LLM-NLI có câu trích nguyên văn, code kiểm câu trích; ④ thứ bậc luật bằng quy tắc cấp văn bản + truy xuất trong luật chuyên ngành, không dùng bảng cặp viết tay; ⑤ sửa tối đa K = 2; ⑥ cổng: trả lời khi F_claim ≥ τ, không còn xung đột chưa giải quyết, phản biện không báo thiếu dữ kiện quyết định. **τ = 0** (tác giả chốt 17/11 trên `dev-v3`, thay τ = 0,7 chốt 06/11 trên `dev-v2`): τ > 0 chỉ chặn câu đúng, nên ngưỡng F_claim không có tác dụng; cổng chạy nhờ phản biện, xung đột và câu không có mệnh đề (spec §5⑥). **`MIN_QUOTE_CHARS` = 0** (chốt 17/11). Tập khoá chạy B4 với `--tau 0` (bắt buộc tường minh).
- **Chấm điểm:** 4 tầng (truy xuất, trích dẫn và F_claim, suy luận, từ chối) và lỗi E1–E5. Bộ NLI chấm tách khỏi bộ kiểm chứng của B3/B4. Tác giả chấm tay 50 cặp NLI và 30 câu trả lời để đo độ khớp với giám khảo.
- **Nghị định, Thông tư:** không bổ sung vào kho (tác giả hỏi 06/11). Bộ test được thiết kế không phụ thuộc văn bản dưới luật; số liệu cần thiết ghi trong dữ kiện. Chỉ 2/102 case nhắc Nghị định hoặc số liệu của nó; dev không có câu trả lời nào nhắc Nghị định; 125/1.693 Điều trong kho có giao cho văn bản dưới luật. Ghi vào giới hạn của khoá luận; ở báo cáo tuần chuyển mục này từ "khó khăn" sang "giới hạn đã khoanh vùng".

## 4. Bộ dữ liệu kiểm thử

### 4.1 Hiện trạng: **150 case, tác giả và người học Luật đã duyệt cả 150, đã đóng băng** (06/11)

| Luật | Một bước | Nhiều bước | Xung đột | Thiếu căn cứ | Tổng |
|---|---|---|---|---|---|
| BLDS 2015 | 9 | 10 | — | 10 | 29 |
| BLLĐ 2019 | 7 | 10 | 14 | 10 | 41 |
| LDN 2020 | 7 | 10 | 12 | 10 | 39 |
| LTM 2005 | 7 | 10 | 14 | 10 | 41 |
| **Tổng** | **30** | **40** | **40** | **40** | **150** |

- **Chia tập:** 28 dev / 122 khoá. Dev theo nhóm: xung đột 7, một bước 6, nhiều bước 8, thiếu căn cứ 7. 20 dev ban đầu giữ nguyên; 8 dev mới: `ds_in_10`, `ld_in_06`, `tm_in_10` (theo case cha dev) và `cf_D4_2`, `cf_L6_2`, `cf_T7_2`, `ld_mh_10`, `tm_mh_09` (rút phân tầng, `assign_split(n_dev=28)`, seed 2026). Case con luôn cùng tập với case cha.
- **Đóng băng:** lần 1 (82 case khoá) commit `d64a5de` lúc 23:52 05/11, **trước khi tác giả xem kết quả B2–B4 trên dev** (tác giả chọn vậy, đúng spec §6). Lần 2 (122 case, `freeze --force`) commit `bb836f5` 06/11 sau khi người học Luật kiểm xong; vân tay của 82 case cũ không đổi (đã kiểm bằng code). Nhật ký ở `data/cases/changelog.md`.
- `reviewer_checked=true` ở cả 150 case; `checked_by="tac_gia"`. 
- **Cặp xung đột:** 21 cặp được dùng, kiểm bằng code 06/11 (15 cặp cũ + T7, T8, L5, L7, D3, D6; 17 cặp có 2 case, T2 có 3 case, L5, L7, T8 có 1 case); T5 bỏ vì không có đáp án chắc (LTM 302 im lặng về thiệt hại tinh thần, BLDS 419 khoản 3 chỉ ghi "có thể"). Mỗi cặp 1–3 case nên **phân tích nhóm xung đột phải gộp theo cặp**. Một số cặp là luật chuyên ngành dẫn chiếu hoặc để BLDS lấp chỗ trống (T6, T7, T8, L8, D4, D5, D6) chứ không đối đầu trực tiếp; khi phân tích E4 nên tách hai loại.
- Mã case: `cf_*` xung đột; `ds_/ld_/dn_/tm_` + `sh` một bước, `mh` nhiều bước, `in` thiếu căn cứ.
- `drafts_*.jsonl` là nháp gốc giữ làm vết. Bản đọc: `$PY -m legal_verify.cases md --file data/cases/cases.jsonl`. `examples.jsonl`: 3 case chạy thử, không đưa vào thực nghiệm.
- **Nguồn case cha cho nhóm thiếu căn cứ đã gần hết:** BLDS và LTM hết, BLLĐ còn `ld_mh_01`, LDN còn `dn_mh_01`. Nếu phải thay case thì xoá một dữ kiện khác của case cha đã dùng.

### 4.2 Quy trình soạn (giữ cho mọi lần thêm hoặc thay case)

1. **Chọn nguồn bằng rút ngẫu nhiên seed 2026, lấy theo thứ tự rút**, ghi lý do bỏ vào `notes`.
   - Một bước có câu gốc: `_select(_load_seeds("data/seeds/seeds.jsonl"), SimpleNamespace(ids=None, sample=18, law="<LUẬT>"))` trong `legal_verify.authoring`. LTM không có câu gốc: `random.Random(2026).sample(<Điều LTM trong kho>, 25)`.
   - Nhiều bước: cặp Điều từ dẫn chiếu chéo trong cùng luật (regex `Điều (\d+) của (?:Bộ luật|Luật) này` trên `ArticleStore._articles`), loại cặp có Điều đã dùng, sắp xếp, `random.Random(2026).sample(...)`.
   - Thiếu căn cứ: `random.Random(2026).sample(<id một bước + nhiều bước của luật, sắp xếp>, len)`, bỏ case đã là cha hoặc đã bị loại.
   - Quy tắc bỏ: Điều chỉ định nghĩa hay phạm vi; Điều đã dùng; Điều dẫn sang luật ngoài kho; Điều cần Nghị định mà không ghi sẵn số liệu được; nội dung định tính.
2. **Đọc nguyên văn:** `ArticleStore.from_qa().article_text("<mã>")` (chạy với `PYTHONPATH=.` từ `vn-legal-verify/`).
3. **Viết case:** 2–4 dữ kiện, có ngày, **không nêu số Điều, không nêu tên luật** trong câu hỏi và dữ kiện; gold ở cấp Điều; `acceptable_conclusion` nêu Điều và Khoản. LDN đặt ngày **trước 01/07/2025**; LTM, BLLĐ **trước 01/01/2025**. Thương mại: hai bên là thương nhân, mục đích sinh lợi; dân sự: ghi rõ hai bên là cá nhân. Số liệu Nghị định ghi sẵn (lương tối thiểu vùng I 4,68 triệu từ 07/2022; lương cơ sở 2,34 triệu từ 07/2024). Tránh xe cơ giới, dầu khí, ngân hàng, đấu thầu vốn nhà nước.
4. **Ghi file và kiểm:** `$PY -m legal_verify.cases validate --file <f>` và `md --file <f>`. Nhóm thiếu căn cứ: gọi `validate(load_cases(cases) + load_cases(nháp), store)` vì case cha ở `cases.jsonl`.
5. **Rà soát AI (tác giả dán góp ý vào phiên) → đối chiếu với kho → sửa → tác giả duyệt → gộp → commit.** Người học Luật kiểm sau cùng.
6. **Kiểm văn bản sửa đổi:** báo tác giả danh sách Điều mới để tra. Kết quả đã tra: LDN 17, 18, 52, 120, 205, 212 bị sửa 2025 (case đặt ngày trước 07/2025); LDN 112 có sửa 2025; LDN 4, 46, 47, 50, 53, 100, 102, 134, 167 và các Điều LDN khác đã dùng không bị sửa ảnh hưởng case (tác giả tra 06/11); LTM: so bằng code với 17/VBHN-VPQH (2019), sửa đổi đến 2019 chỉ chạm Điều 28–31, 33, 100, 109, 242–247, không Điều nào trong gold; LTM có 113/VBHN-VPQH (2025) và BLLĐ bị sửa 2025, nên case LTM, BLLĐ phải đặt ngày trước 2025.

**Bài học từ các đợt soạn và rà soát (dùng cho mọi đợt sau):**
- Kết luận bao quát mọi nhánh ("nếu không thuộc ngoại lệ khoản X thì ..."); lấp chỗ hở bằng **dữ kiện**, không bằng kết luận rào đón.
- **Dữ kiện chỉ nêu sự kiện, không nêu phân loại hay kết luận pháp lý**, không chép nguyên câu chữ của Điều; mọi chữ trong dữ kiện, câu hỏi và `event_date` đều vào prompt. Không viết câu nói thẳng là thiếu gì ("dữ kiện không cho biết ...").
- Thiếu căn cứ: dữ kiện bị xoá phải tạo **hai nhánh thật**; không có nhánh mặc định (Điều dạng "X, trừ trường hợp có thoả thuận khác" mà xoá đúng thoả thuận thì không đạt); không có vế độc lập; dữ kiện thiếu phải là của tình huống, không phải văn bản ngoài kho.
- Xung đột: áp dụng nhầm Điều bị gạt đi phải cho kết quả khác; gold gồm mọi Điều quyết định kết luận, Điều chỉ nhắc phụ hoặc định nghĩa để ở `acceptable_citations`; câu hỏi có số tiền thì kiểm các Điều khác của cùng luật có buộc xem xét thêm yếu tố nào không (ví dụ BLLĐ 130 với BLLĐ 129).
- **Rà soát AI hay đúng về lỗi nhưng sai về cách sửa:** thường đề xuất thêm câu làm lộ đáp án, chép từ Điều, hoặc gợi quy định tố tụng ngoài kho. Luôn đối chiếu nguyên văn trong kho trước khi sửa. Ví dụ đã gặp 06/11: góp ý đổi `dn_mh_08` từ Điều 50 sang 46 (sai, cả hai đều đúng); góp ý thêm "bảng thanh toán chỉ ghi tổng tiền" cho `cf_L1_2` (làm hai luật cho cùng kết quả, phá case).
- Không thêm nhãn ambiguous hay legal_uncertainty (AI đề xuất hai lần, tác giả đã bác: ngoài spec).
- `notes` không bao giờ vào prompt mô hình hay giám khảo. Nếu công bố bộ test, xuất bản không có `notes`.

### 4.3 Chỗ người học Luật đã kiểm nhưng nên nhắc khi phân tích lỗi

Các case dễ tranh cãi nhất (nếu cấu hình nào sai ở đây, đọc tay trước khi tính là lỗi): `cf_L1_2` (đọc "ngày phát hiện" theo chữ), `cf_T4_2` (thoả thuận có lãi nhưng không ghi mức có phải "thoả thuận khác" theo LTM 306), `cf_T1_2`, `cf_L4_2`, `dn_in_08` (nợ phát sinh đúng ngày đăng ký), `tm_in_06`, `tm_in_09`, `ld_in_10`, `ds_in_08`.

## 5. Mã nguồn `vn-legal-verify/` (repo git riêng)

- **Trạng thái git (cuối 17/11):** làm trên `main`. PR #4 (Kế hoạch 2) đã merge trên GitHub (`fdd8269`). `main` ở máy đi trước `origin/main` các commit: merge `plan3-analysis` (`9c53c48`), merge `plan2-final-review` (`1e6f865`), nháp Chương 2 (`06e9f76`), commit HANDOFF cuối phiên; **tác giả push `main`**. Commit cuối phiên cũng đưa vào git thư mục `docs/HƯỚNG DẪN BÁO CÁO/` (quy định, template của Khoa, 40 MB) và file docx báo cáo tuần 02/11–08/11 tác giả đã sửa. Fetch qua SSH không chạy được trong shell của Claude (không có khoá); dùng `git -c credential.helper= -c 'credential.helper=!gh auth git-credential' fetch https://github.com/TheDestoroyah/vn-legal-verify.git main:refs/remotes/origin/main`. Nhánh cũ đã nằm trong `main`, xoá được: `plan2-b2-b3-b4`, `more-cases-150`, `plan1-foundation`, `week14-*`, `week15-*`. Remote **private**.
- **Bẫy:** các commit `51a5705`..`77be429` còn theo dõi `docs/HANDOFF.md`; checkout commit cũ hơn `ac5ea30` sẽ ghi đè HANDOFF ở máy. Chép ra ngoài trước.
- **Git (05/12):** các thay đổi phiên 05/12 (preflight, README, HANDOFF, Chương 4, script kiểm trùng) và phần còn tồn từ phiên 20/11 (thư mục báo cáo tuần 16/11–22/11, dòng `graphify-out` trong `.gitignore` do tác giả thêm) được commit trên `main` cuối phiên; **tác giả push**.
- **Test:** 358 test đạt (14/12; 353 của 05/12 + 5 của Kế hoạch 4: `test_debate.py` thêm 1, `test_b1_wide.py` 2, `test_analysis_extra.py` 2; `test_pipelines_base.py` sửa danh sách cấu hình).
- **Ngoài repo, cố ý:** `ALQAC/`, `data/seeds/` (dữ liệu gated), `.env`, `.venv`, `results/`, `.cache/`, `.superpowers/`, `*.view.md`.
- **Chỉ có ở máy này:** `results/`, `.cache/`, `.superpowers/` (sổ Kế hoạch 2 giữ quyết định P1–P20 phải khai trong khoá luận, và `run_rotate.sh`; **không xoá**). Sao lưu ngoài repo (`~/backups/`): `locked-v1-20261211/` (trước khi chấm), `locked-v1-scored-20261213/` (sau chấm và phân tích), `locked-v1-x-20261214/` (Kế hoạch 4: `locked-v1-x`, `dev-x`, `.cache`). `.superpowers/` chưa sao lưu.
- **Python:** `PY="/home/thedestoroyah/0. Ton_Duc_Thang_University/HK7/IT_Project/vn-legal-qa/.venv/bin/python"`. Không sửa repo `vn-legal-qa`.
- **Các module:**

  | Module | Vai trò |
  |---|---|
  | `qa_bridge.py` | Cầu nối sang vn-legal-qa (`load_llm`, `load_retriever`) |
  | `store.py` | `ArticleStore`: tra Điều, kiểm hiệu lực |
  | `cases.py` | Schema, validate, split, freeze, stats, md |
  | `check_quotes.py` | Kiểm mã Điều và câu trích «…» trong Markdown so với kho |
  | `seeds.py`, `authoring.py` | Nhập câu gốc; `_select` để rút ngẫu nhiên |
  | `pipelines/` | `registry.py` (`CONFIGS`, `build_pipeline`; `__init__.py` cố ý rỗng để tránh import vòng), `b0_direct`, `b1_rag`, `b1plus_reflect`, `b2_debate`, `b3_tools`, `b4_framework` (gồm `analyze`, `apply_gate`, 4 ablation), `b1_wide` (Kế hoạch 4, ngoài 10 cấu hình đăng ký trước), `common.py` (truy vấn chuẩn, lọc theo luật, `TracingLLM`, `SeenArticles`) |
  | `verify.py`, `refine.py`, `debate.py`, `hierarchy.py` | Khối ③ kiểm chứng 2 tầng, vòng sửa ⑤, tranh luận ② (`debate.agent_retrieval` tách 14/12: 3 truy vấn theo vai và truy xuất, dùng chung với `b1_wide`), thứ bậc ④ |
  | `run.py`, `score.py` | Bộ chạy (ghi `trace["git_sha"]`, `--tau`); chấm, xuất `summary.md` |
  | `tau.py` | Dò τ: `derive`, `report` (đường cong, τ đề xuất) |
  | `analysis/` | Kế hoạch 3: `outcomes` (kết quả từng case, cụm), `stats` (so sánh cặp theo cụm, Holm), `hypotheses` (phép thử H1–H4 đăng ký trước), `report`, `figures`, CLI `python -m legal_verify.analysis`; `extra.py` (Kế hoạch 4: X1, X2, CLI `python -m legal_verify.analysis.extra --split <split> --main-tag <tag> --extra-tag <tag>`) |
  | `agreement.py` | Xuất mẫu chấm tay, tính độ khớp và κ; `MIN_QUOTE_CHARS` ở `scoring/judge.py` |
  | `scoring/metrics.py`, `scoring/judge.py` | Chỉ số bằng code; giám khảo |
  | `preflight.py` | Kiểm tra trước khi chạy tập khoá (bước 0 README): cây mã sạch, freeze, `.env`, khoá Gemini gọi được, phiên bản giám khảo `bc19ba97…`, số dư DeepSeek (`/user/balance`), ước tính chi phí; `--offline` bỏ các mục gọi mạng. Không biết được khoá đã thuộc project trả phí hay chưa: kiểm tay |

- **Lệnh chạy:** xem `README.md`. Đổi prompt, mã pipeline, `--k`, `--tau` hoặc file case thì dùng `--tag` mới. Lệnh `score` ghi đè `summary.md` theo `--configs`, nên luôn truyền đủ các cấu hình cần có trong bảng. **Quy trình chạy tập khoá: README mục "Chạy tập khoá"** (tuần tự, kiểm `trace.debate`, xoá `invalid_json` trước khi chấm). Phân tích: `$PY -m legal_verify.analysis --split <split> --tag <tag>`.
- **Script chạy dev có đổi khoá tự động:** `.superpowers/sdd/2026-11-05-plan2-b2-b3-b4-ablation/run_rotate.sh <tag> <file case> <cấu hình>...`, chạy từ `vn-legal-verify/`. Mã thoát 3 (hết quota) thì đổi sang khoá kế tiếp trong `KEYVARS` (mặc định `LLM_API_KEY1 LLM_API_KEY2`; thêm khoá chính bằng `KEYVARS="LLM_API_KEY LLM_API_KEY1 LLM_API_KEY2"`), không in khoá. Script dùng `--split dev`, không truyền `--tau` nên B4 chạy ở τ = 0, đúng cho bước dò τ. **Không dùng script này cho tập khoá:** hai khoá dự phòng là free tier, mà tập khoá không được đi qua free tier. `LLM_API_KEY2` chưa được thử trong phiên 06/11. `LLM_MIN_INTERVAL` đang là 4,2 giây (mức free tier).
- **Thời gian chạy đo được 06/11 (dev, 20 case, phần lớn gọi thật):** B2 30 phút, B3 13 phút, B4 19 phút (nhiều lượt trúng cache của B2); chấm DeepSeek 6 cấu hình 53 phút (102 lượt thật, khoảng 31 giây mỗi lượt). **Quota free tier là 500 lượt/ngày mỗi khoá**: khoá chính chạm trần lúc khoảng 02:20 ngày 06/11 và hồi khoảng 15:00; hai khoá dự phòng có quota riêng (`LLM_API_KEY1` đã dùng 83 lượt thật trong ngày 06/11). Trung bình khoảng 10 giây mỗi lượt thật. Lưu ý khi đọc log: `calls` là lượt thật, `requests` và `llm_requests` tính cả lượt trúng cache.

## 6. Báo cáo cho Khoa (`vn-legal-verify/docs/managements/`)

- **`KẾ HOẠCH - KLTN.xlsx`**: **file kế hoạch duy nhất**, mỗi tuần sửa tại chỗ.
  - **Cập nhật 10/12 (tối):**
    - Đã sửa 18 ô bằng openpyxl và so trước, sau.
    - **Tuần 14–18:** chốt cột "Công việc đã làm" và %. Các mức % là Claude đề xuất, tính theo phần việc kế hoạch của chính tuần đó: tuần 14 70%, tuần 15 100%, tuần 16 25%, tuần 17 0%, tuần 18 0%. Tác giả nên xem lại các mức này.
    - **Tuần 19:** đang diễn ra, 10% tạm tính. Ô E32:F32 nền vàng, có comment hẹn cập nhật 16/12.
    - **Kế hoạch tuần 19–23:** viết lại theo báo cáo `Week 05.12-10.12`.
    - **Ghi chú `B44`:** thêm đoạn "Cập nhật 10/12".
    - **Bản in:** tăng từ 5 lên 6 trang; trang 6 chỉ có ghi chú và khung ký.
  - Lần cập nhật trước, 06/11 (`a0041cf`): tuần 14 ghi tiến độ đến 06/11, **50% là tạm tính**, ô E27:F27 nền vàng có comment, cần chốt cuối tuần (11/11); tuần 14–21 theo lịch mới; mốc chạy tập khoá chuyển từ tuần 20 lên tuần 17; `B44:F44` đã gộp và xuống dòng nên bản in không còn bị co (5 trang, render bằng x2t). `D9` = LV047; tuần 8, 9 (`E21:F22`) để trống theo ý tác giả, không nhắc lại.
- **Không chạy lại `Week 26.10-01.11/_build/update_xlsx.py`** (`WEEK_UPDATES` cũ sẽ ghi đè phần tác giả sửa tay). Sửa đúng từng ô bằng openpyxl, rồi so trước và sau.
- **`Mid_Term/`:** báo cáo giữa kỳ (docx, pdf, pptx 13 slide), template, script trong `Mid_Term/_build/`.
- **`Week 26.10-01.11/`:** báo cáo tuần trước (docx, pdf 12 trang, 4 chương: tiến độ và kết quả, đánh giá so với kế hoạch Khoa, kế hoạch đến khi kết thúc, rủi ro và giải pháp; pptx 10 slide cùng thiết kế deck giữa kỳ, script trong speaker notes). `_build/`: `week_content.py` (số liệu, `WEEK_UPDATES`), `make_week_docx.py` (gọi `Mid_Term/_build/make_docx.py`), `make_week_pptx.js`, `update_xlsx.py`. Khó khăn đã nêu tuần trước gồm "Kho chưa có Nghị định" (xem mục 3 về cách viết tuần này).
- **`Week 02.11-08.11/`:** báo cáo mới nhất (docx, pdf 13 trang, pptx 10 slide). `_build/` có `week_content.py` (số liệu, `WEEK_PLAN`), `make_week_docx.py`, `make_week_pptx.js`; không có `update_xlsx.py`.
- **`Week 16.11-22.11/`** (làm ở phiên 20/11, commit 05/12): docx, pdf 12 trang, pptx 11 slide, `_build/` chép từ tuần 02/11–08/11. Theo nhật ký claude-mem phiên 20/11: `Mid_Term/_build/render.sh` hỏng vì font của OnlyOffice (`AllFonts.js` trỏ tên TTF chữ hoa, font hệ thống chữ thường); PDF được render bằng bản `AllFonts.js` đã chữ thường hoá trong thư mục tạm, script dùng chung chưa sửa. Số lượt gọi và chi phí trong báo cáo đó lấy từ HANDOFF, chưa đối chiếu log. Nên mở pptx bằng PowerPoint để kiểm (bản xem trước OnlyOffice hiện ký hiệu τ nhỏ).
- **`Week 05.12-10.12/`** (làm 10/12 tối, cho buổi họp nhóm KLTN với Thầy ngày 11/12: Thầy dặn "báo cáo kết quả Khóa luận"):
  - Gồm docx, pdf 12 trang, pptx 10 slide. `_build/` chép từ tuần 16.11–22.11, viết lại nội dung theo nhật ký mục 12–14.
  - **Theo trạng thái lúc 18:46 ngày 10/12:** tập khoá 8/10 cấu hình, chưa chấm.
  - **Tên gọi:** tác giả thấy "tập khoá" khó hiểu, nên báo cáo tuần và file xlsx dùng "tập kiểm thử cuối" (122 case chưa từng dùng để chỉnh, chỉ chạy một lần). Các file khác (HANDOFF, README, khoá luận) giữ "tập khoá" như tên tag và code (`--split locked`); khi viết Chương 5 cần chọn một tên thống nhất, hỏi tác giả.
  - **Kết quả sơ bộ:** bảng từ chối đúng, từ chối nhầm, FAR và FRR của 8 cấu hình. Tính bằng `scoring.metrics.abstention_outcome` trên `answers.jsonl`, không cần giám khảo.
  - **[Đã quyết 11/12] Không sửa số liệu của báo cáo này:** tập khoá chạy xong 10/10 lúc 02:59 ngày 11/12, sau khi báo cáo đã làm; tác giả sẽ nói trực tiếp với Thầy trong buổi họp 11/12 là đã chạy xong. Nếu sau này cần sửa: số liệu ở `week_content.py` và phần viết cứng trong `make_week_pptx.js` (slide 2, 3, 4, 5, 10), rồi build lại cả ba file. Báo cáo tuần sau nên ghi đủ 10/10 và bảng từ chối của 10 cấu hình.
  - **Môi trường build:** máy không có `npm`, nên cài `pptxgenjs` bằng `bun add pptxgenjs@3.12.0` trong scratchpad. `render.sh` chạy được, nhúng đủ Times New Roman, không cần sửa `AllFonts.js`.
- **Slide tổng hợp cho buổi họp 11/12** (`Week 05.12-10.12/Slide báo cáo tổng hợp tiến độ KLTN - 11.12.2026.pptx`, 15 slide, có lời nói trong speaker notes): tác giả cho biết buổi họp 11/12 gần như là báo cáo tổng hợp từ đầu đề tài, vì chưa có buổi báo cáo nào trước đó. Nội dung: bài toán và H1–H4, 6 cấu hình và B4, bộ dữ liệu, bộ chấm, hành trình, kết quả dev-v3 và ablation, **tập kiểm thử cuối đã chạy xong 10/10** và kết quả sơ bộ về từ chối của đủ 10 cấu hình (tính bằng `abstention_outcome`, chưa chấm giám khảo), khoá luận, tiến độ so với Khoa, việc còn lại, rủi ro. Script `_build/make_tong_hop_pptx.js` (dùng chung phần đầu với `make_week_pptx.js`; chạy: `NODE_PATH=<node_modules> node make_tong_hop_pptx.js <out.pptx>`). Hình 4.2 lấy từ `docs/thesis/figures/`. Sau khi chấm xong, cập nhật slide 11 (bổ sung độ chính xác, kết quả H1–H4) và slide 13–14.
- **`Week 12.12-18.12/`** (làm 18/12, nội dung = tuần 19 của kế hoạch, số liệu đến 14/12): `Báo cáo tiến độ tuần 12.12-18.12 - KLTN.docx` (14 trang, 4 chương), `Slide báo cáo tiến độ tuần 12.12-18.12 - KLTN.pptx` (12 slide, có lời nói), `_build/` (`week_content.py`, `make_week_docx.py`, `make_week_pptx.js`, chép từ tuần 05.12–10.12). Gọi "tập kiểm thử" (122) và "tập phát triển" (28) như khoá luận. `CURRENT_WEEK = 20` (18/12 thuộc tuần 20). Gồm: chạy xong và chấm xong 10/10, H1–H4, ablation, Kế hoạch 4, khoá luận, kế hoạch tuần 20–25, rủi ro. **Không ghi** buổi họp 11/12 diễn ra thế nào hay Thầy nói gì (HANDOFF không có). Tạo lại: venv (openpyxl, python-docx, python-pptx) và `bun add pptxgenjs@3.12.0` trong scratchpad; `python make_week_docx.py ../../Mid_Term/Bao_cao_giua_ky_KLTN.docx <out>`; `NODE_PATH=<node_modules> node make_week_pptx.js <out>`. Khi tái tạo kiểm số liệu với `results/locked-v1/analysis/analysis.md`, `results/locked-v1-x/extra.md`. **Excel 18/12:** E32:F32 chốt 100% (bỏ nền vàng và comment), D33:D35 kế hoạch tuần 20–22 viết lại, E33:E35 ghi "làm trước", B44 thêm đoạn "Cập nhật 18/12"; 6 trang in. **Bẫy openpyxl:** đọc `ws.column_dimensions['E'].width` làm sinh thêm khoá `<col>` chồng và hỏng độ rộng cột D:E; không đụng `column_dimensions`, kiểm bằng `unzip -p ... xl/worksheets/sheet1.xml | grep -o '<cols>.*</cols>'`.
- **Báo cáo tuần sau (cũ):** tuần 09/11–15/11 không có phiên làm việc; việc của 17/11 thuộc tuần lịch 16/11–22/11 (nhật ký mục 11). Tạo `Week 16.11-22.11/` (hoặc `Week 09.11-15.11/` nếu Khoa cần báo cáo tuần đó) (chỉ docx, pdf, pptx; **không** chép xlsx), chép `_build/` của `Week 02.11-08.11/`. Sửa `PERIOD`, `REPORT_DATE`, `CURRENT_WEEK`, `WEEK_PLAN`, các bảng số liệu và `COVER_LINE`; số liệu và nội dung slide trong `make_week_pptx.js` viết cứng, phải sửa riêng. Báo cáo chỉ nói về Thầy những việc có thật, không ghi Thầy đã đồng ý; rà soát do AI thì ghi là AI.
- **Tạo lại file:** venv có `openpyxl python-docx python-pptx` và `npm i pptxgenjs@3.12.0` (venv đặt trong scratchpad nên mất sau mỗi phiên: `python3 -m venv <dir> && <dir>/bin/pip install openpyxl python-docx python-pptx`). PDF: `Mid_Term/_build/render.sh in out.pdf` (x2t của OnlyOffice). docx: `python make_week_docx.py ../../Mid_Term/Bao_cao_giua_ky_KLTN.docx <out.docx>` (trong `_build/`). pptx: `NODE_PATH=<node_modules> node make_week_pptx.js <out.pptx>`.
- **Lưu ý kỹ thuật:** bìa docx chỉ đủ một dòng cho `COVER_LINE`; x2t hiện nhãn "0" trên biểu đồ số case (PowerPoint ẩn được nhờ định dạng `0;-0;;`); không dùng `null` trong dữ liệu chart của pptxgenjs.

## 7. Lưu ý quan trọng

- **Demo PoC có 4 lỗi** thiết kế chính thức đã tránh: lọc trích dẫn riêng cho B4 trước khi chấm; prompt cổng nhắc ca bẫy; kiểm trích dẫn chỉ theo số Điều; 20 case AI sinh dùng để chỉnh prompt.
- **Bài liên quan:** Nguyen Minh Chi, Mo El-Haj, Nguyen Ha Thanh, Dawn Knight, Paul Rayson. *Cross-Lingual Legal QA for Vietnamese Labour Law: Retrieval, Translation, and Verifier-Guided Correction*. NLLP 2026 at EMNLP 2026, arXiv:2609.27376. Phải trích và nêu khác biệt ở Chương 2 (tóm tắt ở `docs/thesis/chuong2_draft.md` mục 2.6). Kết quả dev của KLTN (B3 không sửa được gì) khớp nhận xét của họ rằng bước sửa chỉ cải thiện rất ít.
- **Trích dẫn sai trong đề cương:** tác giả Self-RAG ghi sai (đúng: Asai, Wu, Wang, Sil, Hajishirzi). Khi làm danh mục tài liệu, lấy từ `chuong2.md`.
- **Kho luật** là bản gốc, chưa hợp nhất sửa đổi, không có Nghị định (mục 3).
- **API key Gemini cũ** từng ghi cứng trong code (đã gỡ). Kiểm 06/11: không thấy chuỗi dạng `AIza...` trong HEAD hay lịch sử mọi nhánh. Chưa có xác nhận tác giả đã thu hồi trên AI Studio.
- **Chương 2:** nháp 17/11 ở `docs/thesis/chuong2.md` (chờ tác giả duyệt); bản 05/11 `chuong2_draft.md` giữ làm vết. Danh mục tài liệu lấy từ cuối `chuong2.md`.
- **Điều phải khai trong khoá luận** (quyết định đã ghi ở sổ Kế hoạch 2):
  - Cổng ⑥ không sinh "hướng dẫn có điều kiện nếu… thì…" như spec §5⑥, chỉ nêu lý do từ chối; cổng từ chối câu không có mệnh đề nào kể cả ở τ = 0.
  - Khối ① chỉ dùng loại quan hệ pháp luật ở bước sau; dữ kiện và ngày do LLM tách chỉ lưu trace (truy xuất và kiểm hiệu lực dùng ngày của case, để công bằng giữa cấu hình).
  - Bằng chứng NLI của B3/B4 phải thuộc Điều mà chính mệnh đề trích hoặc lấy từ dữ kiện (chặt hơn kế hoạch).
  - Tác nhân phản biện không chạy lại sau vòng sửa; cổng dùng `missing_facts` vòng 2. Phản biện chỉ được liệt kê dữ kiện quyết định, đoạn trích không có quy định thì coi là thiếu căn cứ pháp lý chứ không phải thiếu dữ kiện.
  - B2 dùng 10 lượt (3 viết truy vấn + 6 tác nhân + 1 tổng hợp), không phải 7–8 như ước lượng ban đầu.
  - Các khối ③④ của B4 gần như không có tác dụng trên dev (mục 10.4), cần mô tả trung thực; đo lại sau `dev-v3`.
  - (14/12) Hai lần chấm chồng nhau ở 976/1.220 câu `locked-v1` (bảng dùng lần sau, lệch so với lần đầu < 0,015); 2 câu B0 bị bộ lọc RECITATION chặn; số liệu Kế hoạch 4 là phân tích bổ sung chạy sau khi thấy kết quả tập kiểm thử, cấu hình `b1_wide` khác B2 cả ở câu vai của system prompt (hai điểm đầu đã khai ở Chương 5; phần Kế hoạch 4 chưa viết).
  - Mệnh đề không có trường loại như spec §5② và `conclusion` không đi qua NLI ③ (spec §5③, số liệu ở `results/verify-replay-2026-11-06/`). Hạn chế chủ yếu là model tự kiểm đầu ra của chính nó.

## 8. Việc tiếp theo (theo thứ tự đề xuất)

**Tồn đọng của tác giả (Claude không tự làm được):**
- Push `main` (`git push origin main`). Lúc 14/12 05:10, `origin/main` (ref ở máy) ở `0120a1a`; các commit từ `03b394f` đến commit cuối phiên chưa push.
- **[Đã vượt 09/12 bằng phương án B: khoá của project do bạn tác giả bật thanh toán; ticket Google vẫn mở, không cần chờ nữa]** **Thanh toán Gemini bị chặn (17/11):** bật thanh toán cho project báo lỗi `OR_BACR2_59`; thử nhiều lần nên Google gửi email "Google denied the signup attempt" và đang rà soát tài khoản; tác giả đã xác minh danh tính ở Google Payments, chờ khoảng 48 giờ (đến khoảng 19/11). **Không thử bật lại trong lúc chờ.** Làm theo email: quét mã độc, đổi mật khẩu Google. Nếu được: báo Claude tên biến khoá trong `.env` thuộc project trả phí (không dán giá trị). Nếu vẫn không được: thử thẻ tín dụng (không phải thẻ ghi nợ) hoặc ngân hàng khác, tạo billing account ở `console.cloud.google.com/billing`, mở ticket hỗ trợ; đường cuối là nhà cung cấp khác (cần tác giả quyết, xem dưới). Lỗi này nhiều người gặp, kể cả ở Việt Nam với thẻ ghi nợ Visa và MoMo (diễn đàn discuss.ai.google.dev).
- ~~Nạp DeepSeek~~ **đã nạp 05/12**, số dư 10,9 USD (preflight đọc qua API). Đủ cho ước tính 7,1 USD ở đơn giá 0,0039 USD/lượt; ở cận trên 0,0061 USD/lượt thì cần 11,2 USD.
- Thu hồi API key Gemini cũ trên AI Studio nếu chưa làm.
- Điền chi phí Gemini thực tế (Chương 5 mục 5.1.6) và tên người học Luật (`phan_dau.md`, lời cảm ơn).
- ~~Chốt ô tuần 14 trong Excel kế hoạch~~ **đã chốt 10/12** (70%, Claude đề xuất; xem mục 6). **Tuần 19 đã chốt 18/12 (100%, mục 6, 16).**
- Báo cáo tuần 09/11–15/11 (nếu Khoa cần; chỉ làm khi tác giả yêu cầu).

**Cập nhật 05/12:** Google vẫn báo `OR_BACR2_59`; tác giả đã mở ticket nhờ gỡ thủ công, chờ khoảng 48 giờ. **Quyết định 05/12:** đến **09/12** nếu vẫn lỗi thì dùng **project Google Cloud của người thân/bạn đã bật thanh toán**, lấy khoá của project đó. Giữ nguyên model và endpoint (`generativelanguage.googleapis.com`), nên không tính là đổi model và cache dùng tiếp được (khoá cache gồm base_url, model, messages, params, không gồm khoá API). Không chuyển sang OpenRouter. Điểm 2 dưới đây: tác giả theo đề nghị (giữ nguyên, khai trong khoá luận). Điểm 1 (Chương 2): tác giả đang xem.

**Chờ tác giả quyết (05/12; điểm 3 đã quyết, còn lại chưa):**
1. **[Cập nhật 14/12: xem mục 0.2 điểm 2; nay gồm cả `chuong5.md` đủ kết quả, `chuong6.md`, `phan_dau.md`, hình 5.1–5.5]** **Chưa duyệt: `chuong1.md`, `chuong2.md`, `chuong3.md`, `chuong4.md`, `chuong5.md` (khung), `tai_lieu_tham_khao.md`, hình `figures/hinh_4_1_kien_truc`, `figures/hinh_4_2_luong_b4` (bản phong cách DACNTT, commit `e0324c3`)** (`docs/thesis/`): duyệt nội dung và hình. Chương 2/3 là bản tách lại từ nháp 17/11 mà tác giả đang xem; góp ý viết cho bản cũ thì áp vào hai file mới. Mục 3.7 (thống kê) và mục 2.4.3 (DACNTT) là phần viết mới. Ba tài liệu thống kê (McNemar 1947, Holm 1979, Efron & Tibshirani 1993) đã tra 05/12 (Springer, JSTOR, Taylor & Francis), khớp, đã thêm DOI/URL.
2. **[Đã quyết 09/12: đúng thứ tự tên và tên báo cáo]** **Trích DACNTT:** Claude đang ghi "Phạm Huỳnh Quốc Đạt & Hoàng Sinh Hùng, 2026"; tác giả xác nhận thứ tự tên và tên báo cáo (PDF ghi tựa "Phát triển hệ thống hỏi đáp pháp luật Việt Nam dựa trên Agentic-RAG với truy xuất căn cứ theo hiệu lực và kiểm chứng trích dẫn") để đưa vào danh mục tài liệu.
3. **[Đã quyết 05/12] Hạn chế nhắc AI soạn trong khoá luận:** bỏ câu "nháp do trợ lý AI soạn" ở Chương 5; giữ ý "mô hình được kiểm thử không tham gia soạn tình huống" (đảm bảo công bằng). Việc khai báo dùng AI theo quy định của Khoa (nếu có) vẫn do tác giả tự kiểm. Người học Luật đồng ý với nhãn cuối cùng của cả 150 tình huống (tác giả xác nhận 05/12, đã ghi vào mục 5.1.1).
4. **[Đã quyết 09/12: giữ năm đăng như hiện tại]** **Năm của bài hội nghị** (câu hỏi (a) của Chương 2 dưới đây): bản DACNTT đã nộp ghi Self-RAG 2024, tức theo năm đăng; Claude đề nghị dùng thống nhất như vậy.
5. **Commit:** mọi thay đổi phiên 05/12 đã commit trên `main` (`1b9e69b`, `2289810`, `e0324c3` và commit HANDOFF cuối phiên); tác giả push.

**Chờ tác giả quyết (17/11):**
1. **Nháp Chương 2** (`docs/thesis/chuong2.md`): duyệt nội dung. Kèm ba câu hỏi: (a) [chuyển sang điểm 4 danh sách 05/12] năm của bài hội nghị ghi theo năm đăng (Self-RAG, CRITIC, tranh luận đa tác nhân: 2024) hay theo arXiv (2023), dùng thống nhất cả khoá luận; (b) **[Đã quyết 09/12: đồng ý ghi "một phần", giữ nguyên Bảng 2.4]** đồng ý ghi đề tài chỉ "một phần" kiểm chứng độc lập (Bảng 2.4, mục 2.4.4: tra Điều độc lập nhưng NLI vẫn do Gemini) không; (c) **[Đã xong 09/12: mọi mục khớp bản gốc; thêm DOI, sửa cách ghi chênh lệch của CRAG thành điểm phần trăm; xem mục 13]** soát thông tin thư mục Claude viết theo trí nhớ, chưa tra: số trang Bowman (2015), Gao (2023), Min (2023), Kamath (2020), Lewis (2020), số tập 43(2) của L. Huang (2025); số liệu Bảng 2.2, 2.3 và kết quả Self-RAG, CRAG giữ từ nháp 05/11, chưa mở lại bài gốc.
2. **[Đã quyết 05/12: giữ nguyên, khai trong khoá luận]** **Hai điểm reviewer để tác giả quyết** (bước 7): cổng ⑥ không chặn câu còn lỗi trích dẫn chưa sửa (spec §5⑥ không nêu); E4 gán cho mọi ca xung đột suy luận sai, không xét chiều. Claude đề nghị giữ nguyên và khai trong khoá luận.
3. **[Đã quyết 05/12: project của người thân/bạn, cùng model và endpoint; xem "Cập nhật 05/12" ở trên]** **Nếu Google vẫn không cho bật thanh toán:** chạy tập khoá qua đâu (nhà cung cấp khác như OpenRouter đổi điều khoản dữ liệu; mục 3 ghi "đổi model thì chạy lại toàn bộ", nên phải xác định đổi nơi gọi có tính là đổi model không). Free tier không dùng được cho tập khoá.

**[Đã quyết 12/12] Việc làm thêm nếu khoá luận xong sớm 2–3 tuần trước hạn** (tác giả đồng ý đề xuất). Nguyên tắc: `locked-v1` chỉ chạy một lần và phân tích đã đăng ký trước, nên mọi phần dưới đây là **thực nghiệm bổ sung, khai riêng trong khoá luận, không thay số của `locked-v1`**; không sửa B4 rồi chạy lại trên 122 case khoá. Thứ tự Claude đề nghị: 1 → 2 → 6; mục 5 chỉ làm khi còn dư nhiều thời gian (dễ kéo trễ việc viết).
**[Cập nhật 14/12, tác giả đồng ý]** Thứ tự mới: **0 → 4 → 5 (B4 v2, nếu còn thời gian) → 6**, làm **sau khi** duyệt Chương 1–6 và dựng docx (làm thêm thì phải viết lại và duyệt lại). Hiện trạng các mục cũ ghi ngay trong từng mục.
  0. **[Mới 14/12, ưu tiên nhất] Tách tranh luận khỏi truy xuất:** chạy B1 với đúng tập Điều mà ba tác nhân của B2 đã truy xuất (lấy từ `trace.debate` của B2 `locked-v1`), so với B2 trên 122 case. Trả lời câu hỏi khó nhất của hội đồng: B4/B2 hơn B1 nhờ tranh luận hay nhờ đọc gấp đôi số Điều (7,8 so với 3,6). Rẻ: khoảng 122 lượt Gemini, 122–180 lượt chấm, dưới 1 USD. Cần cấu hình mới (sửa `legal_verify`, viết kế hoạch trước cho tác giả duyệt), tag mới, khai là thực nghiệm bổ sung ngoài đăng ký trước; kết quả nào cũng làm khoá luận mạnh hơn (Chương 6 mục 6.3 hướng 1). **[Đã chạy 14/12 theo Kế hoạch 4: Task 1–5 xong, kết quả ở mục 0.1; Task 6 (viết vào khoá luận) chờ tác giả, mục 0.2 điểm 1.]**
- *Dư 1–2 tuần (rẻ, không đụng kết quả chính):*
  1. **Chi phí và độ trễ** từng cấu hình (lượt gọi, token, thời gian) từ trace có sẵn: trả lời câu "B4 tốn gấp mấy lần B1 để được bao nhiêu". **[Gần xong 13/12: Chương 5 mục 5.8, Bảng 5.16; còn chi phí Gemini thực tế do tác giả điền ở mục 5.1.6.]**
  2. **Độ vững của giám khảo trên tập khoá:** tác giả chấm tay một mẫu nhỏ của `locked-v1`, hoặc chấm lại khoảng 100 câu bằng giám khảo thứ hai, xem kết luận H1–H4 có đổi không (độ khớp người–máy hiện chỉ đo trên dev). **[Xong một nửa 13/12: độ ổn định khi chấm lại lấy từ dòng chấm trùng, nhãn suy luận lệch 3/639, F_claim 119/639, Chương 5 mục 5.1.5; còn chấm tay mẫu tập kiểm thử hoặc giám khảo thứ hai.]**
  3. **Phân tích lỗi định tính:** đọc tay các case B4 sai hoặc từ chối nhầm, làm sâu Chương 5. **[Phần lớn xong 13/12: Chương 5 mục 5.4.1–5.4.4, 5.7 (lý do từ chối B4, case xung đột B4 sai, 10 case B2 sai, 9 case dễ tranh cãi).]**
- *Dư khoảng 3 tuần:*
  4. **Mô hình sinh thứ hai** cho **B1, B2, B4** (14/12: thay B0 bằng B2, vì so B4 với B2 mới là câu hội đồng hỏi) trên tập khoá (khung có phụ thuộc Gemini không); tốn thêm API, ghi là ngoài phần đăng ký trước.
  5. **B4 v2** sửa điểm yếu đã biết (③ model tự kiểm, ④ không tác dụng, phản biện từ chối nhầm `cf_D5_2`, `cf_L8_1`, `tm_in_04` lọt cổng); muốn đánh giá công bằng phải có **case mới chưa ai thấy** (tác giả và người học Luật soạn, duyệt). Không kịp thì đưa vào hướng phát triển ở Chương 6. **[14/12, tác giả quyết: vẫn giữ trong kế hoạch, chỉ bỏ thật khi không kịp thời gian. Hướng 3–4 ở Chương 6 mục 6.3 là phương án dự phòng: nếu làm xong thì chuyển thành kết quả ở Chương 5, nếu bỏ thì giữ nguyên ở Chương 6.]**
- *Sau khi nộp (23/01) đến bảo vệ (01–06/03):*
  6. **Demo** một case chạy qua B4 (tranh luận → kiểm trích dẫn → cổng) cho hội đồng; không đổi bản đã nộp.
  7. **Bài báo** gửi hội nghị trong nước (RIVF, KSE, SoICT…), kèm công bố bộ 150 case (bỏ `notes`, mục 4.2).

**Các bước:**

1. **Đã xong:** push các commit tuần 14 (PR #4 đã merge).
2. **Đã xong:** báo cáo tuần và Excel đến 06/11.
3. **Đã xong: xem lại ③ và từ chối nhầm** (commit `a74b8a9`, tác giả chọn cả hai hướng). Không phải prompt quá dễ dãi: mệnh đề được kiểm phần lớn là câu chép lại luật, lỗi nằm ở phần áp dụng, và model tự kiểm yếu ở phần này (spec §5③). Đã sửa một đợt: prompt ③, phản biện, ④, lượt sửa. Tác giả chọn **chỉ sửa một đợt, rồi kiểm trên 8 case dev mới**, nên đừng chỉnh tiếp trước khi có kết quả `dev-v3`.
   Chạy thử `smoke-v3` (8 case, τ = 0, chưa chấm): `ld_mh_06` hết từ chối nhầm; `ds_mh_03` đã trả lời nhưng F_claim 0,33 nên ở τ = 0,7 vẫn bị chặn; `cf_D5_2` hết báo xung đột ở ④ nhưng phản biện báo thiếu số cổ phần được ủy quyền; `cf_L8_1` phản biện vẫn liệt kê quy định pháp luật (prompt không chặn được); `ds_in_01`, `ld_in_01`, `dn_in_05` vẫn từ chối đúng. **`tm_in_04` tụt so với trước:** ở `dev-v2`, F_claim 0,67 nên τ = 0,7 chặn được (nhờ đó B4 đạt 4/4); nay F_claim 1,0 và phản biện không báo gì nên lọt cổng ở mọi τ. Tính riêng 8 case này ở τ = 0,7 thì được `ld_mh_06`, mất `tm_in_04`, tức không tăng; 12 case còn lại chưa biết, câu trả lời chưa chấm.
   Nguyên nhân còn lại: `cf_L8_1` phản biện có bộ đoạn trích riêng, không thấy Điều BLDS nên báo "BLDS không được cung cấp" dù bản tổng hợp đã trích đúng; `cf_D5_2` phản biện đòi số cổ phần được ủy quyền theo LDN 144, không phải dữ kiện quyết định. Prompt chưa chặn được hai dạng này; chỉ xử lý tiếp nếu tác giả quyết sau khi có `dev-v3`.
4. **Đã xong 17/11 (`dev-v3`, tại `af0ae6c`).** Gemini 219 lượt thật, 0 lỗi; chấm 66 lượt DeepSeek, `judge_failures` 0, giám khảo `bc19ba97…` không đổi. Đúng/28 (trả lời đúng + từ chối đúng): B0 11, B1 16, B1+ 15, **B2 24**, B3 16, **B4 τ=0 24**, B4 τ=0,7 22. Trên 20 case cũ B4 τ=0 từ 14 lên 16 (`ld_mh_06`, `ds_mh_03` hết từ chối nhầm); 8 case mới B2, B4 đều 8/8. B4 từ chối đúng 6/7 (`tm_in_04` vẫn lọt), từ chối nhầm 3/21 (`cf_D5_2`, `cf_L8_1`, `tm_mh_04`; `tm_mh_04` ở `dev-v2` B4 trả lời sai). **Đường cong τ đảo chiều:** τ đề xuất 0,0 (overall 0,857); mọi τ > 0 chỉ chặn câu đúng (`ds_mh_03` F_claim 0,33, `ds_sh_02` 0,67, `ld_mh_10` 0,8), FAR 0,143 ở mọi τ. B3 sửa 1/28 câu, kết quả từng case vẫn trùng B1. Chi tiết: sổ Kế hoạch 2 (cuối), `results/dev-v3/summary.md`, `b4_tau_curve.md`.
   Mô tả cũ của bước:
   Từ `vn-legal-verify/`: `.superpowers/sdd/2026-11-05-plan2-b2-b3-b4-ablation/run_rotate.sh dev-v3 data/cases/cases.jsonl b0 b1 b1plus b2 b3 b4` (nên chạy nền, kéo dài hơn giới hạn 10 phút của lệnh).
   Ước tính 400–450 lượt Gemini thật, khoảng 70 phút (chỉ biết chính xác sau khi chạy): B0, B1, B1+ khoảng 40 lượt cho 8 case mới; B2, B4 khoảng 330 lượt vì đổi prompt phản biện; B3 khoảng 45 lượt. Hai khoá dự phòng đủ. Sau đó ghi số dư DeepSeek và **chấm ngoài giờ cao điểm** (mục 3): `score` với đủ 6 cấu hình, tối đa 152 lượt, tối đa khoảng 80 phút. Rồi `tau derive` + `report`, chạy lại `score` với đủ 6 cấu hình (mục 5). Kiểm `judge_failures` = 0 và phiên bản giám khảo: nếu fingerprint khác `bc19ba97…` thì cache chấm tách riêng, mọi câu bị chấm lại và tốn thêm, đồng thời không so trực tiếp với `dev-v2` được. Ở bước này τ chỉ để xem, **chưa chốt** (bước 6).
   **Đọc riêng 8 case mới** (`ds_in_10`, `ld_in_06`, `tm_in_10`, `cf_D4_2`, `cf_L6_2`, `cf_T7_2`, `ld_mh_10`, `tm_mh_09`): chúng không dùng để chỉnh nên cho biết có khớp quá mức trên 20 case cũ không. So với `dev-v2` trên 20 case cũ, nhất là B4 có giảm từ chối nhầm mà giữ từ chối đúng không, và B3 có còn trùng B1 không.
5. **Đã xong 17/11 (`dev-v3`, τ = 0).** Đúng/28: B4 24, `b4_no_debate` 16 (trùng hàng B3), `b4_no_verify` 23, `b4_no_hierarchy` 24 (từng case giống B4), `b4_no_gate` 23. ② đóng góp chính; ④ không đổi case nào; ③⑤ và ⑥ mỗi khối +1 thực. Chưa derive τ cho ablation vì τ chưa chốt.
   Mô tả cũ của bước: cùng script, cùng tag, `b4_no_debate b4_no_verify b4_no_hierarchy b4_no_gate` (mới chạy thử 3 case, tag `smoke`). Ước tính khoảng 100 lượt Gemini vì phần lớn trúng cache của B1, B3, B4. Chấm ngoài giờ cao điểm: tối đa 168 lượt, có thể cần nạp thêm DeepSeek trước (mục 3). Chạy `score` với cả 10 cấu hình để `summary.md` đủ. Script chạy ablation ở τ = 0, nên muốn so với B4 ở τ đã chọn thì `tau derive` thêm cho `b4_no_debate`, `b4_no_hierarchy`; không derive cho `b4_no_gate` (sẽ bật lại cổng); `b4_no_verify` không có F_claim nên τ không tác dụng.
6. **Phần của Claude đã xong 17/11 (`a7d2089`):** `sample_claims` phân tầng theo `LENGTH_BUCKETS`, mẫu xuất lại từ `dev-v3` (claims: 33 supported, 17 not_enough; 17 câu trích rỗng, 3 câu dưới 30 ký tự, 30 câu dài; answers: 21 đúng, 9 sai). **Lưu ý cho `MIN_QUOTE_CHARS`:** trên `dev-v3` mọi câu trích dưới 26 ký tự đều rỗng (đã là `not_enough`), nên mọi giá trị 1–26 không đổi kết quả dev; chấm tay chủ yếu đo độ khớp giám khảo. **Tác giả đã chấm (17/11):** `data/agreement/claims_dat_graded.csv`, `answers_dat_graded.csv` (bản chấm chính thức; `claims.csv`, `answers.csv` là mẫu trống). Mệnh đề 50/50 (κ 1,00), câu trả lời 26/30 (κ 0,64; `cf_D5_2` B0 tác giả sửa thành sai sau khi Claude chỉ ra B0 dựa Điều 563 thay vì 140). 4 câu lệch đều B0, giám khảo khắt khe hơn người ở cấp Khoản. Chốt `MIN_QUOTE_CHARS` = 0, τ = 0 (spec §5⑥, §7). Không cần `dev-v4`; kết quả B4 và ablation ở `dev-v3` đã là τ = 0. Mô tả cũ của bước:
    sửa `sample_claims` để phân tầng theo độ dài câu trích (sổ: mục "Final: minor triage"; hiện chỉ 3 câu dưới 10 ký tự), rồi xuất lại mẫu từ `dev-v3` bằng `--force` (CSV hiện có 0 nhãn tay nên không mất gì). **Tác giả chấm tay** `data/agreement/claims.csv`, `answers.csv` (ẩn các cột từ `judge_*` trở đi để chấm mù), chạy `$PY -m legal_verify.agreement report --file data/agreement/claims.csv` (và `answers.csv`), chốt `MIN_QUOTE_CHARS` (hiện 0). Lưu ý: giám khảo gán `supported` 47/50 nên κ dao động mạnh.
   **Thứ tự bắt buộc: chốt `MIN_QUOTE_CHARS` trước, chốt τ sau.** `verify.py` đọc hằng này lúc gọi, nên đổi nó thì F_claim nội bộ của B3, B4 và cả bộ chấm đều đổi. Nếu khác 0: commit, chạy lại dev dưới tag mới (ví dụ `dev-v4`), chấm, dò τ lại. Rồi mới chốt τ theo quy tắc spec §5⑥ và cập nhật spec, mục 3.
7. **Đã xong 17/11 (nhánh `plan2-final-review`, merge vào `main` ở máy).** Reviewer Opus: không Critical, sẵn sàng cho tập khoá sau khi sửa. Đã sửa (`4aaa36f`, test đỏ trước): E2 giả khi giám khảo ghi "facts" vào citations (10/18 E2 trên dev-v3; **số E2 của dev-v3 trong summary và mục 8 bước 4 là trước khi sửa**, sau sửa E2: b0 4, b1 1, b1plus 0, b2 0, b3 1, b4 0); B1+ giữ bản nháp khi lượt sửa trả JSON hỏng (như B3/B4; chưa xảy ra trên dev); `score` chấm lại dòng `judge_error`; `score` từ chối answers.jsonl có case_id lặp. Đưa vào quy trình (README "Chạy tập khoá"): chạy tuần tự để ablation dùng chung cache tranh luận với B4 và kiểm bằng lệnh so `trace.debate`; xoá dòng `invalid_json` rồi chạy lại trước khi chấm; cây mã sạch; `score` truyền đủ 10 cấu hình. Để tác giả quyết (chưa làm): cổng ⑥ không chặn khi còn lỗi trích dẫn chưa sửa (spec §5⑥ không nêu); E4 gán cho mọi ca xung đột suy luận sai, không xét chiều. Phải khai trong khoá luận: trích dẫn cấp Điểm (vd `..._Khoan2_Diemc`) bị tính là bịa (E1) vì quy tắc trích dẫn chỉ cho Điều/Khoản. Các lỗi nhỏ còn hoãn của Kế hoạch 2 không cái nào cần sửa trước tập khoá (reviewer phân loại).
   Mô tả cũ: **Review toàn nhánh lần cuối** (Opus) rồi merge `plan2-b2-b3-b4` vào `main` ở máy; tác giả push. Xử lý trước tập khoá:
   - **Đã sửa 17/11 (`837ecdc`):** import vòng (bảng cấu hình chuyển sang `pipelines/registry.py`, có test tiến trình mới) và `--tau` bắt buộc với cấu hình B4 khi `--split locked`. Còn lại: review toàn nhánh, merge, các lỗi nhỏ.
   - **(cũ) Import vòng còn nguyên:** `import legal_verify.verify` (hoặc `refine`, `debate`, `hierarchy`, `scoring.judge`) chạy đầu tiên thì hỏng; `run`, `score` không bị vì nạp `pipelines` trước.
   - **`--tau` mặc định 0.0:** quên truyền ở lần chạy tập khoá thì B4 chạy sai ngưỡng mà không báo; nên bắt buộc tường minh khi `--split locked`.
   - **Các lỗi nhỏ khác** trong sổ, phần "Final: minor triage" và các dòng `minor (deferred)`.
   (Cũ, bỏ) ~~Sau đó mới xoá workspace `.superpowers/sdd/2026-11-05-...`~~: **không xoá**, sổ giữ P1–P20 cho khoá luận (mục 5).
8. **Đã xong 17/11 (nhánh `plan3-analysis`):** Kế hoạch 3 `docs/plans/2026-11-17-plan3-analysis.md` (tác giả duyệt, là bản đăng ký trước), cài ở `legal_verify/analysis/`, lệnh `$PY -m legal_verify.analysis --split <split> --tag <tag>` ghi `results/<tag>/analysis/` (analysis.md, analysis.json, 4 PNG). Chạy thử `dev-v3`: H1 ủng hộ (b2 8/0 cụm, p Holm 0,031), H2, H3, H4 chưa đủ bằng chứng (H4.cov không đạt: b4 từ chối nhầm 3/21). Mô tả cũ của bước:
   **Viết Kế hoạch 3: phân tích kết quả, trước khi chạy tập khoá.** Chưa có mã nào cho phần này (không có kiểm định, biểu đồ; Kế hoạch 2 xếp ngoài phạm vi). Chốt trước khi thấy kết quả tập khoá để tránh chọn phép thử theo kết quả, rồi cài và chạy thử trên `dev-v3`. Gồm: ánh xạ chỉ số sang H1–H4 (`docs/background/Đề cương KLTN.md`, phần câu hỏi nghiên cứu và giả thuyết; spec §7); kiểm định cặp giữa cấu hình và khoảng tin cậy (spec §12 để builder chọn; gợi ý McNemar, bootstrap); nhóm xung đột **gộp theo cặp** và tách hai loại đối đầu trực tiếp / dẫn chiếu (mục 4.1); đọc tay các case ở mục 4.3 trước khi tính lỗi; đường cong độ phủ – độ chính xác; bảng ablation; biểu đồ cho Chương 4. Mục này chưa có trong báo cáo tuần và Excel, thêm vào ở lần cập nhật sau.
9. **Chạy tập khoá một lần (lịch cũ tuần 17, 26/11–02/12): ĐÃ CHẠY XONG 11/12 02:59 (`locked-v1`, 10/10 cấu hình); chấm xong 13/12 02:40, phân tích đăng ký trước tối 13/12 (mục 0.1, nhật ký mục 15).** Các bước chấm và phân tích ở đoạn TRẠNG THÁI TẬP KHOÁ đầu file; nhật ký chạy ở mục 13.4 và 14. Phần dưới là mô tả lúc chuẩn bị, giữ làm vết. **Làm đúng README mục "Chạy tập khoá"** (tag gợi ý `locked-v1`, chạy tuần tự, kiểm `trace.debate`, xoá `invalid_json`, chấm đủ 10 cấu hình, rồi `legal_verify.analysis --split locked`). **Script kiểm tra trước khi chạy đã có (05/12):** `legal_verify/preflight.py`, chạy là bước 0 của README. Lần chạy 05/12: freeze đạt (122 case), `.env` đạt, Gemini gọi được (khoá hiện tại chưa phải project trả phí), giám khảo đúng `bc19ba97…`, DeepSeek 10,9 USD. Gemini tối đa 8.479 lượt logic (là cận trên, lượt thật ít hơn nhờ cache); ở `LLM_MIN_INTERVAL` 4,2 giây là ≥ 9,9 giờ nếu mọi lượt đều thật. Khoá trả phí cho phép giảm giãn cách, nhưng nhớ đổi biến này trước khi chạy. 10 cấu hình × 122 case, `--split locked --allow-locked --tau 0`; `LLM_API_KEY` phải là khoá của project trả phí, không dùng `run_rotate.sh`; ước tính Gemini khoảng 2.700 lượt, khoảng 7,5 giờ ở tốc độ hiện tại. Chấm ngoài giờ cao điểm, khoảng 13 giờ, chạy nối tiếp được khi dừng. Xong thì sao lưu (mục 5).
10. **Viết khoá luận (spec §10): [Cập nhật 14/12: đủ nháp Chương 1–6 và phần đầu, xem mục 0.1; còn duyệt, phản ánh Kế hoạch 4, dựng docx, gói nộp]** **Cập nhật 05/12: tác giả chọn cấu trúc 6 chương như báo cáo DACNTT** (Tổng quan đề tài / Tổng quan tài liệu / Cơ sở lý thuyết / Phân tích và thiết kế khung / Thực nghiệm và đánh giá / Kết luận; quy định trường cho phép số chương linh hoạt). Ánh xạ: mục 2.4–2.6 và 2.10 của `chuong2.md` sang Chương 2, mục 2.1–2.3 và 2.7–2.9 sang Chương 3, thêm phần thống kê; chưa tách vì tác giả đang duyệt `chuong2.md`. **Nháp Chương 4 xong 05/12 (`docs/thesis/chuong4.md`)**, chờ duyệt; hai hình 4.1, 4.2 chưa vẽ; các tham chiếu `mục 2.x`, `3.x` sẽ điền khi tách chương. **DACNTT đã nộp Turnitin 27/11** (có thể còn trong kho): không chép câu chữ; trước khi giao mỗi chương chạy `docs/thesis/check_overlap.py` với văn bản PDF DACNTT (Chương 4: 0%, `chuong2.md`: 3,4%, toàn bộ ở danh mục tài liệu). Nội dung cũ của bước: **Chương 2 có nháp 17/11 ở `docs/thesis/chuong2.md`** (chờ tác giả duyệt; `chuong2_draft.md` là bản 05/11, giữ làm vết). Quy định của trường ở `docs/HƯỚNG DẪN BÁO CÁO/2. Quy định và hướng dẫn/` (Times New Roman 13, nội dung 30–80 trang, tiểu mục tối đa 3 cấp, mỗi nhóm ít nhất 2 tiểu mục, trích dẫn APA, danh mục chia A văn bản quy phạm pháp luật / B tài liệu); template chương ở `docs/HƯỚNG DẪN BÁO CÁO/3. Template báo cáo/` (Chương 1 Mở đầu và tổng quan, 2 Cơ sở lý thuyết, 3 Mô hình đề xuất, 4 Thực nghiệm, 5 Kết luận). Kế tiếp: dàn ý Chương 1 và 3; Chương 1–3 từ 31/12, Chương 4–5 trước 13/01. Chưa dựng file docx khoá luận (bìa theo `mau+bia+khoa+luan+tot+nghiep` trong thư mục template; báo cáo giữa kỳ dùng `Mid_Term/Bao_cao_giua_ky_KLTN.docx`) và chưa có danh mục tài liệu hoàn chỉnh (nguồn: cuối `chuong2.md`, mục 7). Phải khai các điểm ở mục 7, ghi công DACNTT (mục 1), Turnitin, đóng gói `source_code` + `readme.txt`.
11. **Rủi ro cuối kỳ:** Thầy khó gặp mà phải ký xác nhận trong 18–22/01/2027. Gửi bản thảo sớm, hẹn lịch ký từ đầu tháng 1.

## 9. Gợi ý prompt cho phiên mới

Mở phiên mới tại `Graduation_Thesis/` rồi dán một trong các prompt sau. Mọi prompt: phiên mới hỏi tác giả các điểm ở mục 0.2 liên quan trước khi làm.

- ~~Viết kết quả Kế hoạch 4 vào khoá luận (Task 6)~~: **đã làm 21/12** (mục 17).
- **Việc làm thêm tiếp theo (mô hình sinh thứ hai, B4 v2, demo; mục 8):**
  > Tiếp tục KLTN. Đọc `vn-legal-verify/docs/HANDOFF.md` (mục 0 và 8). Viết kế hoạch cho việc <mô hình sinh thứ hai cho B1, B2, B4 (có nên thêm `b1_wide`) | B4 v2 | demo> để tôi duyệt trước khi sửa mã hay chạy. Không push.
- **Duyệt và hoàn thiện khoá luận:**
  > Tiếp tục KLTN. Đọc `vn-legal-verify/docs/HANDOFF.md`. Tôi góp ý Chương <...>: <...>. Sửa theo góp ý, chạy `docs/thesis/check_overlap.py`, rồi <dựng docx theo template Khoa (kiểm 30–80 trang) | gói `source_code` + `readme.txt`>. Không sửa `legal_verify`. Không push.
- **Báo cáo tuần:**
  > Tiếp tục KLTN. Đọc `vn-legal-verify/docs/HANDOFF.md`. Làm báo cáo tuần <07/12–13/12 | 14/12–20/12> (docx, pdf, pptx) trong `vn-legal-verify/docs/managements/Week <dd.mm-dd.mm>/`, theo cách làm ở HANDOFF mục 6 (chép `_build/` của `Week 05.12-10.12/`), nội dung lấy từ nhật ký mục 14 và 15, số liệu kiểm lại bằng git log, `results/locked-v1/analysis/analysis.md`, `results/locked-v1-x/extra.md` và `docs/thesis/`. Cập nhật luôn ô tuần 19 trong `KẾ HOẠCH - KLTN.xlsx` (mục 6, sửa từng ô bằng openpyxl).
- **Ghi phản hồi của GVHD:**
  > Thầy trả lời: <...>. Cập nhật HANDOFF, spec và file Excel kế hoạch cho phù hợp.

## 10. Nhật ký tuần 14 (05/11 – 11/11)

**Đã đưa vào báo cáo tuần 02/11–08/11;** báo cáo tuần sau chỉ tính việc sau 06/11. Giữ lại làm tư liệu cho khoá luận. Số liệu dưới đây đã kiểm bằng code hoặc git log; số test sau đó tăng lên 305.

### 10.1 Bộ test: từ 80 lên 150 case

- **05/11:** hoàn tất nhóm thiếu căn cứ 22 case (BLDS 7, mỗi luật còn lại 5) bằng cách xoá dữ kiện quyết định của case cha; qua một lượt rà soát AI (sửa 16 case), tác giả duyệt; bộ test đủ **102 case**. Người học Luật kiểm và đồng ý cả 102. Thêm trường `acceptable_citations` cho 20 case (Điều được phép trích nhưng không bắt buộc, chủ yếu Điều BLDS bị gạt đi ở case xung đột; tính Precision, không tính Recall). Chia **20 dev / 82 khoá** (phân tầng, seed 2026, case con đi theo case cha).
- **05/11 23:52:** **đóng băng 82 case khoá trước khi xem kết quả B2–B4**.
- **06/11:** tác giả quyết **mở rộng lên 150 case** để nhóm xung đột và thiếu căn cứ đủ lớn cho kiểm định. Lý do (số liệu đã trình bày cho tác giả): với 18 case thiếu căn cứ trong tập khoá, sai số 95% của một tỉ lệ khoảng ±21%; so sánh cặp cần ít nhất 6 case lệch cùng chiều mới đạt p < 0,05, mà chênh lệch cỡ B4 so với B1 trên dev chỉ tạo khoảng 4–5 case lệch. Sau mở rộng: thiếu căn cứ 40 (±14%), xung đột 40.
- **Cách mở rộng:** tỉ lệ 30/40/40/40 (tác giả chọn theo đề xuất). 48 case mới qua 5 đợt: nhiều bước 10; thiếu căn cứ 8 (BLDS, BLLĐ) và 10 (LDN, LTM); xung đột 10 (tình huống thứ hai trên các cặp cũ) và 10 (7 cặp mới tác giả chọn thêm, cộng `cf_T2_3` thay cho T5). Mỗi đợt: subagent soạn nháp ở ngữ cảnh riêng không được đọc kết quả → controller đọc và đối chiếu với kho → AI rà soát (tác giả dán góp ý) → đối chiếu và sửa → tác giả duyệt → gộp. Trong lúc rút, 16 case cha, 3 cặp Điều nhiều bước và 1 cặp xung đột (T5) bị loại vì không đạt tiêu chí (hai nhánh thật, không có nhánh mặc định, không cần văn bản ngoài kho; lý do trong `notes`).
- **06/11:** tác giả và người học Luật duyệt cả 150; chia lại **28 dev / 122 khoá**; đóng băng lại; ghi `changelog.md`; cập nhật spec §6.

### 10.2 Kế hoạch 2: cài đặt B2, B3, B4 và công cụ

- **05/11:** viết Kế hoạch 2 (11 task), tác giả duyệt; thực thi bằng subagent: mỗi task một subagent cài đặt theo TDD, một subagent review độc lập, sửa đến khi review sạch.
- **Đã cài đặt (Task 1–9):** khối dùng chung (truy vấn chuẩn, truy xuất lọc theo luật, ghi toàn bộ prompt và phản hồi vào trace); kiểm chứng 2 tầng ③; vòng sửa ⑤ và **B3**; tranh luận ② và **B2**; thứ bậc luật ④; **B4** với cổng ⑥ và **4 ablation**; công cụ **dò τ** và đường cong độ phủ – độ chính xác; sửa lỗi bảng tổng hợp khi đổi nhãn rồi đổi về (lỗi park từ Kế hoạch 1); công cụ **đo độ khớp giám khảo – người** (xuất CSV chấm mù, tính độ khớp và Cohen κ) và ngưỡng độ dài câu trích.
- **Review theo task tìm ra và đã sửa:** `seen_articles` tính cả Điều không được gửi vào prompt (Task 3); cổng cho qua câu trả lời không có mệnh đề nào ở τ = 0 (Task 6); file chấm tay thiếu dữ kiện và văn bản Điều nên người chưa học Luật không chấm được (Task 9).
- **Task 10 (chạy dev):** xong, xem 10.4. **Task 11 (Gemini Batch API): bỏ** theo quyết định của tác giả (mục 3).
- **Test:** từ 162 lên **301 test**, đều đạt.

### 10.3 Review toàn nhánh trước khi chạy thật: lỗi lớn tìm được

Trước khi tốn quota, chạy một lượt review toàn nhánh (Opus) có dùng dữ liệu thật. Tìm ra và sửa trong một đợt (8 commit `a3d3a37`..`70d5a48`, thêm `b1f77f4`):
- **Lỗi nghiêm trọng (C1):** Gemini trả mã trích dẫn dạng `[LTM2005_Dieu301]` có ngoặc vuông (do quy tắc trích dẫn yêu cầu ngoặc). Kho không nhận ra mã có ngoặc, nên ở B1 chỉ **4/34 mã được nhận, bỏ ngoặc thì 34/34**. Hậu quả: tầng ③ báo hầu hết mã "không tồn tại", NLI không nhận được văn bản Điều, ④ gần như không chạy. Test giả không phát hiện vì dùng mã không ngoặc. Sửa ở bước đọc đầu ra chung cho mọi cấu hình (để giám khảo không nhận ra cấu hình qua định dạng), nên **chạy lại cả B0, B1, B1+ dưới tag `dev-v2`**; `dev-v1` giữ làm vết.
- **C2:** prompt tác nhân phản biện giao việc "tìm dữ kiện còn thiếu", trong khi chỉ một mục không rỗng là cổng từ chối, nên nguy cơ B4 từ chối hàng loạt. Viết lại: chỉ liệt kê dữ kiện quyết định, đủ thì trả rỗng.
- **Khác:** vòng 2 tranh luận thiếu lập trường của chính tác nhân; bản tổng hợp thiếu câu nền "chỉ dựa vào đoạn trích" mà B1, B1+ có (lệch công bằng); prompt viết truy vấn có liệt kê chủ đề gần trùng nhóm xung đột của bộ test (bỏ, tránh rò rỉ); truy vấn của ④ bằng riêng mệnh đề rỗng sau lọc ở 4/14 cặp thử (thêm câu hỏi của case: 0/14); ghi `git_sha` vào mỗi câu trả lời để tái lập được.
- **Chạy thử 3 case B4 bằng API thật** trước khi chạy cả tập: không lỗi mã, không phản hồi hỏng, phản biện báo đúng dữ kiện thiếu ở case thiếu căn cứ và không báo ở case đủ dữ kiện.

### 10.4 Kết quả dev (tag `dev-v2`, 20 case, commit mã `b1f77f4`, giám khảo `deepseek-flash@bc19ba97…`, không lỗi giám khảo)

| Cấu hình | Đúng /16 ca trả lời được | Từ chối đúng /4 ca thiếu căn cứ | Tổng /20 | Từ chối nhầm | Cit P | Cit R | F_claim (giám khảo) | E1 (bịa mã) | Lượt LLM TB | Điều đã đọc TB |
|---|---|---|---|---|---|---|---|---|---|---|
| B0 | 7 | 0 | 7 | 0 | 0,646 | 0,656 | 0,741 | 4 | 1,05 | 0 |
| B1 | 10 | 2 | 12 | 2 | 0,893 | 0,821 | 0,935 | 0 | 1 | 3,9 |
| B1+ | 9 | 2 | 11 | 4 | 0,875 | 0,833 | 0,972 | 0 | 3 | 3,9 |
| B2 | **15** | 1 | **16** | 0 | 0,771 | 0,812 | 0,975 | 0 | 10 | 7,3 |
| B3 | 10 | 2 | 12 | 2 | 0,893 | 0,821 | 0,935 | 0 | 1,8 | 3,9 |
| B4, τ = 0 | 11 | 3 | 14 | 4 | 0,806 | 0,875 | 0,988 | 0 | 13 (11–19) | 8,5 |
| **B4, τ = 0,7** | 11 | **4** | 15 | 4 | | | | | | |

- Bảng đầy đủ (Coverage, FAR, FRR, Selective Acc, Recall@k, E1–E5): `results/dev-v2/summary.md`. Recall@k của mọi cấu hình có RAG là 0,750 (cùng lượt truy xuất đầu).
- **Đường cong τ** (`results/dev-v2/b4_tau_curve.md`): τ từ 0 đến 0,6: coverage 0,65, selective accuracy 0,846, FAR 0,25; τ từ 0,7 đến 1,0: coverage 0,60, selective accuracy 0,917, **FAR 0**, FRR 0,25, overall 0,75. Đường cong chỉ đổi ở một case (`tm_in_04`, F_claim 0,67). τ = 0,7 theo quy tắc overall cao nhất, hoà lấy τ nhỏ hơn.
- **Nhận xét trung thực (chỉ 20 case, chưa phải kết luận):**
  - B2 điểm cao nhất (16/20), B4 xếp sau (15/20). B4 dẫn ở việc từ chối khi thiếu căn cứ (4/4) nhưng từ chối nhầm 4/16 case trả lời được (`cf_L8_1`, `cf_D5_2`, `ds_mh_03`, `ld_mh_06`); B2 không từ chối nhầm nhưng chỉ từ chối đúng 1/4.
  - **B3 trùng hệt B1:** bộ kiểm chứng của chính Gemini coi mọi mệnh đề của nó là được hỗ trợ, không yêu cầu sửa case nào. Tầng ③ hiện chỉ bắt lỗi trích dẫn, không bắt lỗi suy luận. Trong B4, F_claim nội bộ gần như luôn 1,0, nên τ ít tác dụng.
  - B0 bịa mã ở 4 case; mọi cấu hình có RAG không bịa mã nào.
  - So với `dev-v1` (trước khi sửa lỗi ngoặc): B0 6/20, B1 12/20, B1+ 11/20.
- **Chạy thử ablation** (3 case `cf_T2_2`, `ds_sh_02`, `ds_in_01`, tag `smoke`): `b4_no_debate` 3 lượt mỗi case, `b4_no_verify` 11, `b4_no_hierarchy` 12, `b4_no_gate` 12 (không từ chối ở `ds_in_01`, đúng như thiết kế khi tắt cổng).
- **Số lượt gọi thật của đợt dev-v2:** Gemini khoảng 310 lượt (B0 1, B1 0 nhờ cache, B1+ 36, B2 170, B3 16, B4 53, thêm 36 lượt chạy thử), không gặp hết quota; DeepSeek 102 lượt.

### 10.5 Quyết định của tác giả trong tuần

1. Đóng băng tập khoá ngay, trước khi xem kết quả B2–B4 (spec §6).
2. τ = 0,7.
3. Bỏ Batch API (Task 11), tập khoá chạy bằng API thường có thanh toán; lý do giá ở mục 3.
4. Mở rộng bộ test lên 150 case, tỉ lệ 30/40/40/40; chọn thêm 7 cặp xung đột mức "Trung bình" (T5, T7, T8, L5, L7, D3, D6), sau đó bỏ T5 và bù `cf_T2_3`.
5. Không bổ sung Nghị định vào kho (ghi vào giới hạn).
6. Các quyết định về nhãn từng case (gold, `acceptable_citations`) ghi trong `notes` của case.

### 10.6 Khó khăn và rủi ro (cho chương rủi ro của báo cáo)

- **Bộ kiểm chứng ③ yếu trên dev:** rủi ro chính với giả thuyết về kiểm chứng. Đã phân tích và chỉnh (mục 8 bước 3); nếu `dev-v3` không cải thiện thì báo cáo trung thực, phù hợp với kết quả bài NLLP 2026.
- **Lỗi chỉ lộ trên dữ liệu thật** (ngoặc vuông): bài học là phải chạy thử với đầu ra thật trước khi chạy cả tập; đã thêm test hồi quy dùng dạng thật.
- **Nguồn case cha gần cạn** cho nhóm thiếu căn cứ (mục 4.1).
- **Thời gian chấm tập khoá dài** (DeepSeek khoảng 31 giây mỗi lượt, ước tính 10–15 giờ); kế hoạch: chạy ngoài giờ cao điểm, chạy nối tiếp được khi dừng.
- **Rủi ro GVHD khó gặp** để ký xác nhận cuối kỳ (mục 8).
- Kho chưa có Nghị định và chưa hợp nhất sửa đổi: đã khoanh vùng (mục 3, 4.2 bước 6).

### 10.7 So với kế hoạch

- Theo lịch spec §10, B2, B3, B4 đầy đủ và chỉnh trên dev là việc của tháng 12 (01/12 – 31/12). Thực tế đã cài xong và chạy dev trong tuần 14, **sớm khoảng 3–4 tuần**. Bộ test (lịch: xong và đóng băng trước 30/11) đã xong và đóng băng ngày 06/11, lại còn mở rộng từ khoảng 100 lên 150 case.
- Việc còn lại trước lần chạy tập khoá: mục 8 bước 4–8.

## 11. Nhật ký phiên 17/11/2026 (tuần đề tài 15; tuần lịch 16/11–22/11)

**Đã đưa vào báo cáo tuần 16/11–22/11** (phiên 20/11, `docs/managements/Week 16.11-22.11/`). Từ 06/11 đến 16/11 không có phiên làm việc (tác giả làm báo cáo tuần và việc khác). Số liệu dưới đây đã kiểm bằng code hoặc git log.

### 11.1 Thực nghiệm trên dev (tag `dev-v3`, 28 case)

- **Chạy 6 cấu hình** sau đợt chỉnh prompt ③, phản biện, ④ và lượt sửa (`a74b8a9`): 0 lỗi, 219 lượt Gemini thật (free tier, khoá dự phòng). Chấm 66 lượt DeepSeek (0,26 USD, khoảng 0,0039 USD/lượt), không lỗi giám khảo, phiên bản giám khảo không đổi nên so được với `dev-v2`.
- **Kết quả (đúng = trả lời đúng hoặc từ chối đúng, /28):** B0 11, B1 16, B1+ 15, B2 24, B3 16, B4 24 (ở τ = 0). Trên 20 case cũ B4 tăng từ 14 lên 16; trên 8 case mới (không dùng để chỉnh) B2 và B4 đều 8/8. B4 từ chối đúng 6/7 ca thiếu căn cứ (B2 4/7), từ chối nhầm 3/21.
- **Ablation** (B4 bỏ từng khối): bỏ tranh luận 16, bỏ kiểm chứng 23, bỏ thứ bậc 24, bỏ cổng 23. Tranh luận là khối đóng góp chính; khối thứ bậc không đổi case nào trên dev; kiểm chứng và cổng mỗi khối thêm 1 case.
- **Phát hiện:** ngưỡng F_claim của cổng không có tác dụng: mọi τ > 0 chỉ chặn câu trả lời đúng. B3 vẫn gần trùng B1 (sửa 1/28 câu và câu đó vẫn sai), khớp nhận xét của bài NLLP 2026 rằng bước sửa cải thiện rất ít.

### 11.2 Đo độ tin cậy bộ chấm và chốt tham số

- Mẫu chấm tay xuất lại, phân tầng theo độ dài câu trích. Tác giả chấm mù 50 mệnh đề và 30 câu trả lời: mệnh đề đồng ý 50/50 (κ 1,00), câu trả lời 26/30 (κ 0,64). Cả 4 câu lệch là B0 trả lời đúng Điều nhưng sai Khoản: giám khảo khắt khe hơn người ở cấp Khoản.
- Tác giả chốt **τ = 0** (thay 0,7 chốt 06/11) và **`MIN_QUOTE_CHARS` = 0**; ghi vào spec §5⑥, §7. Không cần chạy lại dev.

### 11.3 Kế hoạch 3: phân tích kết quả, đăng ký trước khi chạy tập khoá

- Viết và được tác giả duyệt `docs/plans/2026-11-17-plan3-analysis.md`: mỗi giả thuyết H1–H4 một phép thử chính (H1 B2 vs B1; H2 B3 vs B1+ trên mệnh đề không căn cứ; H3 B4 vs bỏ thứ bậc trên ca xung đột; H4 B4 vs bỏ cổng trên ca thiếu căn cứ, kèm điều kiện độ phủ không giảm quá 10 điểm %). Kiểm định dấu chính xác theo cụm (case cùng cặp xung đột, case cha – con là một cụm), khoảng tin cậy bootstrap theo cụm, hiệu chỉnh Holm, α = 0,05; phân tích độ nhạy bỏ 9 case dễ tranh cãi.
- Cài `legal_verify/analysis/` (6 task, TDD): lệnh ghi bảng Markdown/JSON và 4 biểu đồ cho Chương 4. Chạy thử trên `dev-v3`: H1 ủng hộ (p Holm 0,031), H2–H4 chưa đủ bằng chứng (chỉ là thử công cụ, 28 case).
- Review độc lập (Opus): sửa 1 lỗi quan trọng (cấu hình chấm thiếu case không lộ trong bảng).

### 11.4 Review cuối mã Kế hoạch 2 trước tập khoá

- Review độc lập (Opus) toàn bộ mã: không lỗi nghiêm trọng; không rò rỉ dữ liệu khoá vào prompt; chốt chặn tập khoá hoạt động; mỗi ablation tắt đúng một khối.
- Đã sửa (có test): nhãn lỗi E2 bị gán sai khi giám khảo ghi "facts" (10/18 nhãn E2 trên dev); B1+ mất bản nháp khi lượt sửa hỏng JSON (làm lệch so sánh H2); câu giám khảo chấm hỏng không được chấm lại; không chặn case trùng. Sửa thêm: import vòng; bắt buộc truyền τ khi chạy tập khoá.
- Viết quy trình chạy tập khoá (README): chạy tuần tự để ablation dùng chung kết quả tranh luận với B4, kèm lệnh kiểm tra.
- Test: 305 → 348, đều đạt.

### 11.5 Viết khoá luận

- Nháp Chương 2 (`docs/thesis/chuong2.md`, khoảng 7.600 chữ) theo template và quy định trình bày của trường (APA): ảo giác LLM và ảo giác pháp lý, RAG, kiểm chứng mệnh đề và trích dẫn, giới hạn của tự sửa, năm công trình nền, quan hệ luật chung – luật chuyên ngành (trích nguyên văn Điều 4 BLDS, Điều 4 LTM, Điều 3 LDN), từ chối có chọn lọc, giám khảo LLM và hệ số κ. Chờ tác giả duyệt.

### 11.6 Khó khăn

- **Chưa bật được thanh toán Gemini** (lỗi `OR_BACR2_59`, Google đang rà soát tài khoản), nên chưa chạy được tập khoá. Lịch đặt tập khoá ở tuần 17 (26/11–02/12), nên chưa trễ; nếu kéo dài phải đổi nơi gọi API (mục 8).
- Kết quả dev cho thấy khối kiểm chứng ③ và ngưỡng cổng gần như không có tác dụng, khối thứ bậc ④ không đổi case nào: rủi ro với H2, H3; sẽ báo cáo trung thực.

### 11.7 So với kế hoạch

- Lịch spec §10 cập nhật 06/11: đến 25/11 chỉnh và đo trên dev, chấm tay, hoàn thiện Chương 2; tuần 17 chạy tập khoá. Thực tế 17/11 đã xong chỉnh và đo trên dev, chấm tay, phân tích đăng ký trước, review mã, và có nháp Chương 2: đúng hoặc sớm hơn lịch. Việc còn phụ thuộc bên ngoài: thanh toán Gemini.

## 12. Nhật ký phiên 05/12/2026 (tuần đề tài 18: 03/12–09/12; tuần lịch 30/11–06/12)

**Chưa đưa vào báo cáo tuần nào.** Không có commit nào từ 18/11 đến trước phiên này. Số liệu dưới đây đã kiểm bằng code hoặc API.

### 12.1 Chuẩn bị chạy tập khoá

- Viết script kiểm tra trước khi chạy (`legal_verify/preflight.py`, 5 test mới; tổng 353 test đạt), thêm vào README làm bước 0 của quy trình chạy tập khoá. Chạy thật 05/12: freeze còn nguyên (122 case), cấu hình `.env` đúng, khoá Gemini gọi được, giám khảo đúng phiên bản dùng trên dev, số dư DeepSeek 10,9 USD.
- Ước tính tập khoá từ kết quả dev: tối đa 8.479 lượt gọi Gemini (lượt thật ít hơn nhờ cache), tối đa 1.830 lượt chấm DeepSeek, 7,1–11,2 USD.
- Tác giả nạp thêm 10 USD DeepSeek.

### 12.2 Quyết định của tác giả

- Thanh toán Gemini vẫn lỗi `OR_BACR2_59`; tác giả đã mở ticket nhờ Google gỡ thủ công. **Nếu đến 09/12 vẫn lỗi:** dùng khoá của project Google Cloud của người thân/bạn đã bật thanh toán, giữ nguyên model và endpoint nên không phải chạy lại dev (cache không phụ thuộc khoá API). Không dùng OpenRouter.
- Cân nhắc đổi model chính sang GPT-6 Luna (rẻ hơn khoảng 2,5–3 lần): **không đổi**. Chênh lệch chi phí chỉ khoảng 1 USD, còn đổi model thì phải chạy lại toàn bộ dev và chỉnh lại; có thể gặp lại vấn đề thanh toán thẻ.
- Hai điểm reviewer (cổng ⑥ không chặn câu còn lỗi trích dẫn chưa sửa; E4 không xét chiều xung đột): giữ nguyên, khai trong khoá luận.
- Hình, sơ đồ của khoá luận vẽ bằng **draw.io**, theo phong cách các sơ đồ của báo cáo DACNTT.
- **Hạn chế nhắc việc AI soạn nháp** trong khoá luận: Chương 5 chỉ còn ý "mô hình được kiểm thử không tham gia soạn tình huống". Tác giả xác nhận người học Luật đồng ý với nhãn cuối cùng của cả 150 tình huống.
- Khoá luận theo **cấu trúc 6 chương** như báo cáo DACNTT: Tổng quan đề tài; Tổng quan tài liệu; Cơ sở lý thuyết; Phân tích và thiết kế khung; Thực nghiệm và đánh giá; Kết luận và hướng phát triển. Hướng dẫn trình bày của trường cho phép số chương linh hoạt và chính ví dụ trong hướng dẫn có 6 chương.

### 12.3 Viết khoá luận

- Nháp Chương 4 "Phân tích và thiết kế khung" (`docs/thesis/chuong4.md`, khoảng 6.500 chữ, 4 bảng): yêu cầu và nguyên tắc so sánh công bằng, phần kế thừa DACNTT, sáu cấu hình, sáu khối của B4 và bốn ablation, bộ chấm bốn tầng và phân loại lỗi, cache và bảo vệ tập khoá. Viết theo mã thật ở những chỗ khác spec. Chờ tác giả duyệt.
- Viết thêm (cùng ngày, sau khi tác giả duyệt khung 6 chương): **Chương 1** Tổng quan đề tài; **tách nháp Chương 2 cũ thành Chương 2 (Tổng quan tài liệu) và Chương 3 (Cơ sở lý thuyết)**, thêm mục kiểm định thống kê và mục về dự án DACNTT; **khung Chương 5** với phần bộ dữ liệu, phương pháp, tham số, độ tin cậy bộ chấm, kết quả dev và các giới hạn đã viết, phần tập khoá để trống; danh mục tài liệu tham khảo chung; **hình 4.1 (kiến trúc khung thực nghiệm), 4.2 (luồng sáu khối của B4) bằng draw.io**, vẽ lại theo phong cách sơ đồ DACNTT (thanh tiêu đề, nhóm có dải màu, ô có biểu tượng). Tra lại ba tài liệu thống kê (McNemar 1947, Holm 1979, Efron & Tibshirani 1993) trên trang nhà xuất bản: khớp, thêm DOI. Khoá luận hiện có khoảng 25.000 chữ nháp (Chương 1–5, gồm cả khung Chương 5).
- Báo cáo DACNTT đã nộp Turnitin ngày 27/11 và có thể còn trong kho so trùng, nên khoá luận chỉ theo khung chương, không chép câu chữ. Viết script kiểm trùng chuỗi 8 từ (`docs/thesis/check_overlap.py`): Sau khi viết: Chương 1 trùng 3,7% (chủ yếu tên chương và tiêu đề mục, do dùng cùng khung chương), Chương 2–5 dưới 0,5%.

### 12.4 Khó khăn

- **Tập khoá chưa chạy được** vì thanh toán Gemini vẫn bị chặn (từ 17/11). Lịch đặt tập khoá ở tuần 17 (26/11–02/12) nên **đã trễ khoảng một tuần**. Phần chạy và chấm chỉ cần 2–3 ngày, nên nếu có khoá trước giữa tháng 12 thì vẫn kịp viết Chương 5–6 trước hạn nộp 23/01/2027.
- Rủi ro Turnitin: khoá luận kế thừa DACNTT nên dễ trùng với báo cáo DACNTT đã nộp; xử lý bằng cách viết mới, tóm tắt và trích dẫn phần kế thừa, kiểm trùng trước khi giao từng chương.

### 12.5 So với kế hoạch

- Trễ: chạy tập khoá (tuần 17) chưa làm được do phụ thuộc bên ngoài. Sớm: Chương 1–4 và khung Chương 5 đã có nháp, trong khi lịch đặt việc viết từ 31/12. Việc còn lại theo thứ tự: chạy tập khoá; điền Chương 5; Chương 6; phần đầu (lời cảm ơn, tóm tắt, abstract, danh mục); dựng file docx theo template.

## 13. Nhật ký phiên 09/12 – 10/12/2026 (tuần đề tài 18: 03/12–09/12, phần sau nửa đêm thuộc tuần đề tài 19; tuần lịch 07/12–13/12)

**Chưa đưa vào báo cáo tuần nào.** Phiên kéo dài từ chiều 09/12 đến 02:52 ngày 10/12, có nghỉ từ 19:40 đến 20:45 khi tác giả về nhà. Commit của phiên: `6487420`, `77bd5c4` và commit HANDOFF cuối phiên.

### 13.1 Thanh toán Gemini

- Google Cloud Support trả lời ticket ngày 07/12: lỗi `OR_BACR2_59` đang được chuyển cho nhóm chuyên trách, hẹn cập nhật sau 48–72 giờ. Chưa có cam kết gỡ lỗi.
- Đến hạn 09/12, tác giả dùng phương án B đã chốt hôm 05/12: bạn của tác giả tạo project riêng, bật thanh toán, nạp 150.000 đồng và tạo khoá. Vẫn là model `gemini-3.1-flash-lite` trên cùng endpoint, nên không phải chạy lại dev và cache dùng tiếp được. Ước tính chi phí Gemini của tập khoá dưới 2 USD (mục 3, chưa tính token thinking), tức trong mức đã nạp.

### 13.2 Quyết định của tác giả

- Bảng 2.4 ghi đề tài kiểm chứng độc lập "một phần": tra Điều độc lập với đường sinh, nhưng phán xét NLI vẫn do Gemini.
- Mục DACNTT trong danh mục tài liệu giữ thứ tự tên "Phạm Huỳnh Quốc Đạt & Hoàng Sinh Hùng" và tên báo cáo như PDF.
- Năm của bài hội nghị giữ theo năm đăng (Self-RAG, CRITIC, tranh luận đa tác nhân: 2024).
- Để sau: duyệt Chương 1–5 và hình; Chương 6; dựng docx; báo cáo tuần.

### 13.3 Viết khoá luận

- Tra lại các tài liệu Claude từng viết theo trí nhớ: số trang và tác giả của Bowman (2015), Gao (2023), Min (2023), Kamath (2020) trên ACL Anthology; Lewis (2020) trên NeurIPS Proceedings; L. Huang (2025) qua Crossref (tập 43, số 2, tr. 1–55). DOI của Cohen (1960), Dahl (2024), Magesh (2025) qua Crossref. Tất cả khớp; đã thêm DOI hoặc URL vào danh mục.
- Đối chiếu số liệu Chương 2 với bản gốc trên arXiv: kết quả Self-RAG (Bảng 2 của bài), CRAG (Bảng 1), Bảng 2.2 (CRITIC, Bảng 1), Bảng 2.3 (Du và cộng sự, Bảng 1 và 2), các số của Nguyen và cộng sự (2026). Tất cả khớp. Sửa một chỗ: chênh lệch của CRAG là điểm phần trăm, không phải phần trăm tương đối.
- Viết nháp phần đầu khoá luận (`docs/thesis/phan_dau.md`) theo thứ tự của Hướng dẫn trình bày: lời cảm ơn, lời cam đoan (Mẫu 4-1, 4-2), tóm tắt, abstract, danh mục hình, bảng, ký hiệu và chữ viết tắt. Kiểm trùng với báo cáo DACNTT: phần tự viết 2,6% (tên đề tài, dòng ký tên, định nghĩa viết tắt); phần cam đoan trùng khoảng 60% vì cả hai dùng chung mẫu bắt buộc của trường.

### 13.4 Chạy tập khoá `locked-v1` (09/12 14:28 – 10/12 02:52, xong 7/10 cấu hình)

**Tóm tắt (đọc trước; các gạch đầu dòng bên dưới là ghi chép lúc dừng 19:40, giữ làm vết):**

| Cấu hình | Thời gian chạy | Số câu | `git_sha` trong vết | Lượt LLM (trường `llm_requests`, gồm cả lượt trúng cache) |
|---|---|---|---|---|
| B0 | 09/12 14:29–14:37 | 122/122 | `6487420` | 124 |
| B1 | 14:37–15:32 | 122/122 | `6487420` | 122 |
| B1+ | 15:32–17:15 | 122/122 | `6487420` | 359 |
| B2 | 17:15–19:28 (45 câu, dừng vì 503); 20:48–23:06 (77 câu) | 122/122 | 45 `6487420`, 77 `77bd5c4` | 1.223 |
| B3 | 23:06–23:53 | 122/122 | `77bd5c4` | 312 |
| B4 | 23:53 – 10/12 01:51 | 122/122 | `77bd5c4` | 1.584 |
| `b4_no_debate` | 01:51–02:42 | 122/122 | `77bd5c4` | 450 |
| `b4_no_verify` | 02:42–02:52 (tác giả dừng) | 13/122 | `77bd5c4` | 146 |
| `b4_no_hierarchy`, `b4_no_gate` | chưa chạy | 0 | | |

- **Tổng:** khoảng 11 giờ chạy thực (14:29–19:28 và 20:48–02:52), 867/1.220 câu, 4.320 lượt LLM theo `llm_requests`. Số lượt thật thấp hơn, nhưng chưa đếm riêng được vì `llm_requests` gồm cả lượt trúng cache.
- **Tốc độ:**
  - B4 (khoảng 2 giờ) nhanh hơn B2 (khoảng 4,5 giờ) dù nhiều lượt hơn. Lý do: phần tranh luận của B4 trúng cache của B2, nên `trace.debate` của B4 trùng B2 ở 118/122 case.
  - `b4_no_debate` dùng lại cache bản nháp và tự kiểm, nên chỉ mất khoảng 50 phút.
  - Ước tính ban đầu "tổng còn khoảng 10 giờ trở lên" lúc 19:40 là quá cao: phần còn lại sau đó chạy hết khoảng 6 giờ cho B2 (phần còn lại), B3, B4 và `b4_no_debate`.
- **Lỗi 503 hết sau giờ nghỉ:** script có vòng chờ được chạy lại lúc 20:45. Từ đó đến 02:52 không có lỗi API nào, vòng chờ chưa phải dùng lần nào.
- **Kiểm toàn vẹn lúc dừng (02:52):**
  - Mọi `answers.jsonl` đọc được, không có dòng hỏng hay `case_id` trùng.
  - Chỉ có 2 dòng `invalid_json` của B0 (đã biết từ trước).
  - 13 dòng `b4_no_verify` có `trace.debate` trùng B4 (lệch 0).
  - `git diff 6487420 HEAD -- legal_verify data` rỗng: các commit trong phiên chỉ sửa tài liệu, nên `git_sha` lẫn trong B2 và `b4_no_verify` không ảnh hưởng kết quả.
- **Dừng:** 02:52, tác giả yêu cầu. Dừng tác vụ nền thì tiến trình Python cũng dừng theo (đã kiểm `ps`).
- **Chưa tốn tiền DeepSeek**, vì chưa chấm.

**Ghi chép lúc dừng 19:40 (vết):**

- **Khoá Gemini:** bạn của tác giả tạo project riêng, bật thanh toán, nạp 150.000 đồng; tác giả điền khoá vào `LLM_API_KEY` (khoá free tier cũ chuyển sang `LLM_API_KEY_OLD`, hai khoá dự phòng `LLM_API_KEY1/2` giữ nguyên). Preflight đạt 6/6 (HEAD `6487420`, freeze 122 case, giám khảo `bc19ba97…`, DeepSeek 10,9 USD). Thử 25 lượt gọi song song: cả 25 trả 200, nhất quán với khoá trả phí (preflight không kiểm được tier).
- **`LLM_MIN_INTERVAL`** trong `.env` hạ từ 4,2 xuống 0,5 giây vì đã là khoá trả phí (ghi lại vì README mục 9 nhắc phải nhớ đổi).
- **Tiến độ:** B0 xong trong khoảng 8 phút (14:29–14:37), B1 khoảng 54 phút, B1+ khoảng 1 giờ 43 phút (15:32–17:15), B2 bắt đầu 17:15 với nhịp khoảng 25–28 câu/giờ (khi chưa bị lỗi), tức B2 cần khoảng 4,5–5 giờ. B4 nặng tương đương (13 lượt/câu). Ước tính còn lại: B2 khoảng 3 giờ, B4 khoảng 5 giờ, B3 và 4 ablation nhanh hơn nhờ cache của B1 và B4; **tổng còn khoảng 10 giờ trở lên**, chưa biết chính xác.
- **Sự cố 1:** lần chạy đầu bị tác giả ngắt sau 7/122 câu của B0 (chủ động, không lỗi); chạy lại thì 7 câu đó được bỏ qua.
- **Sự cố 2 (19:28):** B2 dừng ở 45/122 vì Gemini trả `503 UNAVAILABLE: This model is currently experiencing high demand` (lỗi phía Google, mã thoát 3, không phải hết quota hay lỗi khoá). Chạy lại 4 phút sau vẫn 503 (`done=0`). Đã thêm vòng chờ và chạy lại vào script `results/run_locked_v1.sh`; chưa kịp xem nó có vượt được 503 không vì tác giả dừng ở 19:40. **Phiên sau:** nếu 503 còn kéo dài thì thử lại sau vài giờ; đây là lỗi tạm thời của Google, không cần đổi model hay khoá.
- **Toàn vẹn dữ liệu:** kiểm 19:40: các `answers.jsonl` của b0, b1, b1plus, b2 không có dòng JSON hỏng hay `case_id` trùng (b0 122, b1 122, b1plus 122, b2 45). Cây mã `legal_verify` sạch, `git_sha` trong vết là `6487420`. **Không sửa mã `legal_verify` trước khi chạy xong**, nếu không `git_sha` của các cấu hình trong cùng tag sẽ khác nhau.
- **Việc dọn sau chạy:** B0 có 2 dòng `invalid_json` (`cf_L2_1`, `ds_sh_06`); B1, B1+, B2 chưa có dòng nào.
- **Lưu ý khi dừng tiến trình:** `pkill -f` khớp luôn shell của lệnh nên có thể báo mã 144 mà tiến trình Python vẫn sống; dừng theo PID (`ps -eo pid,args | grep legal_verify.run`, rồi `kill <PID>`).
- **Chưa làm (lúc 19:40):** chưa chấm DeepSeek (chưa tốn tiền DeepSeek), chưa commit gì thêm sau `6487420`; `results/` và `.env` không vào git.

### 13.5 Khó khăn

- Gemini trả lỗi `503 UNAVAILABLE` (quá tải phía Google) từ 19:28 ngày 09/12, làm B2 dừng hai lần. Lỗi tự hết sau khoảng 1 giờ. Đã thêm cơ chế tự chờ và chạy lại vào script chạy, nên lần sau gặp lỗi tạm thời thì không cần người theo dõi.
- Commit tài liệu giữa chừng làm `git_sha` trong vết khác nhau trong cùng một cấu hình. Mã không đổi, nên không ảnh hưởng kết quả, nhưng phải giải thích khi `score` in cảnh báo. Bài học: chỉ commit sau khi chạy xong một cấu hình hoặc sau khi chạy xong cả tập.
- Tập khoá chạy chậm hơn lịch (tuần 17: 26/11–02/12) khoảng 1–2 tuần, vì thanh toán Gemini bị chặn từ 17/11 đến 09/12.

### 13.6 So với kế hoạch

- **Đã xong:**
  - Vượt được chặn thanh toán Gemini.
  - Chạy được 7/10 cấu hình của tập khoá, gồm toàn bộ các cấu hình chính B0–B4 và một ablation.
  - Tra xong tài liệu Chương 2.
  - Có nháp phần đầu khoá luận.
- **Còn lại theo thứ tự:**
  1. Ba ablation (khoảng 1,5–3 giờ).
  2. Dọn `invalid_json`.
  3. Chấm DeepSeek ngoài giờ cao điểm (khoảng 13 giờ, chạy nối tiếp được).
  4. `analysis`.
  5. Điền Chương 5 và các chỗ `[TODO-khoá]` trong `phan_dau.md`, `chuong5.md`.
  6. Viết Chương 6.
  7. Dựng docx.
  8. Làm báo cáo tuần.
- Vẫn kịp hạn nộp 23/01/2027 nếu chấm xong trong tuần 10/12–16/12.

## 14. Nhật ký phiên 10/12/2026, chiều (tuần đề tài 19: 10/12–16/12; tuần lịch 07/12–13/12)

**Chưa đưa vào báo cáo tuần nào.** Phiên này nối tiếp phiên 09/12 sau khi tác giả tắt máy lúc khoảng 03:00. Phiên chạy từ 13:54 đến 18:46. Chỉ chạy tập khoá; không sửa mã, không viết khoá luận. Commit: chỉ có commit HANDOFF cuối phiên.

### 14.1 Chạy tiếp tập khoá `locked-v1`

- **13:54:** máy vừa bật lại. Preflight đạt 6/6 (HEAD `63e1e74`, freeze 122 case, giám khảo `bc19ba97…`, DeepSeek 10,9 USD). `git diff 6487420 HEAD -- legal_verify data` rỗng. Chạy nền lại `results/run_locked_v1.sh`. Bảy cấu hình đã xong được bỏ qua trong khoảng 4 phút.

| Cấu hình | Thời gian chạy | Số câu thêm | Tổng | `git_sha` của dòng mới | Lượt LLM (`llm_requests`, cả cấu hình) |
|---|---|---|---|---|---|
| `b4_no_verify` | 13:58–14:58 | 109 | 122/122 | `63e1e74` | 1.364 |
| `b4_no_hierarchy` | 14:58–15:42 (60 câu); 15:42–18:46 bị 503, chỉ thêm 5 câu | 65 | 65/122 | `63e1e74` | 828 |
| `b4_no_gate` | chưa chạy | 0 | 0/122 | | |

- **Lỗi 503 kéo dài:** Gemini trả `503 UNAVAILABLE` ("high demand") từ 15:42. Script tự chờ 300 giây rồi chạy lại, 26 lần trong khoảng 3 giờ. Chỉ một lần (khoảng 18:34–18:45) qua được 5 câu. Ngoài 300 giây chờ, mỗi lần chạy lại còn tốn khoảng 1,5–2 phút để nạp mô hình truy xuất và phát lại cache trước khi gặp lỗi ở lượt gọi thật đầu tiên. Tác giả dừng lúc 18:46.
- **Toàn vẹn lúc dừng:**
  - 9 file `answers.jsonl` đọc được, không có dòng hỏng hay `case_id` trùng.
  - Vẫn chỉ có 2 dòng `invalid_json` của B0.
  - `trace.debate` của `b4_no_verify` (122 dòng) và `b4_no_hierarchy` (65 dòng) trùng B4 ở mọi dòng.
- **Tổng tập khoá đến lúc dừng:** 1.041/1.220 câu, 8/10 cấu hình. Thời gian chạy thực khoảng 16 giờ: 11 giờ đêm 09–10/12 và 5 giờ chiều 10/12, trong đó 3 giờ chiều 10/12 gần như chỉ gặp lỗi 503. Chưa chấm, nên chưa tốn tiền DeepSeek.

### 14.2 Khó khăn

- Lỗi 503 phía Google kéo dài khoảng 3 giờ vào buổi chiều, lâu hơn nhiều so với lần 09/12 (khoảng 1 giờ). Vòng tự chạy lại giữ cho script không chết và không mất dữ liệu, nhưng không tăng được tốc độ. Hai lần gặp 503 đều vào giờ chiều tối theo giờ Việt Nam (19:28 ngày 09/12, 15:42 ngày 10/12). Còn khoảng nửa đêm thì chạy êm. Chưa đủ dữ liệu để kết luận theo giờ, nhưng lần sau nên thử chạy ban đêm.

### 14.3 So với kế hoạch

- Còn 57 câu của `b4_no_hierarchy` và 122 câu của `b4_no_gate`, khoảng 1,5–2 giờ nếu không gặp 503. Sau đó: dọn `invalid_json`, chấm DeepSeek (khoảng 13 giờ, ngoài giờ cao điểm), `analysis`, điền Chương 5. Vẫn theo thứ tự ở mục 13.6.


## 15. Nhật ký phiên 12/12 (tối) – 14/12/2026 (sáng) (tuần đề tài 19: 10/12–16/12; tuần lịch 07/12–13/12 cho phần 12–13/12, tuần lịch 14/12–20/12 cho phần 14/12)

Trước phiên này (11/12, commit `6a3904a`, `613458a`): tập khoá chạy xong 10/10 lúc 02:59; hai câu B0 bị bộ lọc RECITATION, chạy lại vẫn bị chặn, giữ nguyên; slide tổng hợp tiến độ 15 slide và kịch bản trình bày cho buổi họp nhóm KLTN với Thầy ngày 11/12 (`docs/managements/Week 05.12-10.12/`).

### 15.1 Chấm tập kiểm thử `locked-v1` (12/12 22:12 – 13/12 02:40)

- Preflight 22:12 đạt 6/6. Tác giả nạp thêm DeepSeek, số dư 12,9 USD.
- Chấm đủ 10 cấu hình, xong 02:40 (thứ Bảy đêm, ngoài giờ cao điểm): `judge_failures` 0 ở cả 10 cấu hình, mọi dòng cùng giám khảo `bc19ba97…`. Số dư còn 7,37 USD, tức tốn 5,53 USD.
- **Sự cố:** một phiên Claude khác (cùng cuộc trò chuyện mở ở cửa sổ khác) chạy đúng lệnh chấm lúc 22:25, song song với phiên này (22:26). Hai tiến trình ghi xen kẽ vào cùng `scores.jsonl`: 976/1.220 câu có hai dòng chấm, 669 cặp giống hệt; log bị ghi đè. Phiên kia commit `613458a` trước khi dừng; phiên này sửa số liệu sai trong HANDOFF ở `b67ff90`.
- Bảng dùng dòng ghi sau mỗi câu (quy tắc có sẵn); dùng dòng đầu thì các chỉ số lệch dưới 0,015, không kết luận nào đổi. Tác giả chọn giữ nguyên và khai trong Chương 5 (phương án a).
- Phát hiện có ích từ sự cố: trong 639 cặp chấm đôi ở câu đã trả lời của ca trả lời được, nhãn suy luận chỉ lệch 3 cặp, F_claim lệch 119 cặp. Đây là số liệu độ ổn định của giám khảo khi chấm lại.

### 15.2 Phân tích đăng ký trước (13/12 tối, khoảng 22:30)

- `legal_verify.analysis --split locked --tag locked-v1`: H1 ủng hộ, H2 và H3 chưa đủ bằng chứng, H4 ủng hộ một phần (số liệu ở mục 0.1). Bỏ 9 case dễ tranh cãi: kết luận không đổi.
- Đọc tay 9 case dễ tranh cãi và 10 case B2 sai: không case nào cần sửa nhãn hay điểm; lỗi của B2 phần lớn do bước tổng hợp chọn sai khi các tác nhân bất đồng (chỉ 1/8 câu sai có cả ba tác nhân cùng sai).
- Số liệu bổ sung (`docs/thesis/locked_stats.py`): lý do từ chối của B4 (24 từ chối đúng: 16 mô hình tự từ chối, 8 phản biện; 10 từ chối nhầm: 3 và 7); B3 có vòng sửa ở 27/122 câu, sửa đúng 1; khối ④ báo xung đột ở 10/122 case (5 thuộc nhóm xung đột, 5 báo nhầm), lượt sửa gỡ hết; B4 thua B2 ở nhóm xung đột vì 5/6 case sai là từ chối nhầm; mọi lỗi E1 ngoài B0 là trích dẫn cấp Điểm; trả lời từ trí nhớ (B0) thì 37% câu trích đủ căn cứ vẫn sai, có văn bản luật trong prompt thì dưới 10%.

### 15.3 Viết khoá luận (13/12 tối – 14/12 rạng sáng)

- **Chương 5** (`23edad3`): điền hết 16 chỗ `[TODO-khoá]`; thêm Bảng 5.6–5.16 và Hình 5.2–5.5 (chép từ `results/locked-v1/analysis/`); khai sự cố chấm trùng và nguyên nhân RECITATION. Kiểm trùng 0,1%.
- **Phần đầu và Chương 1:** câu kết quả ở tóm tắt, abstract, mục 1.6.1; danh mục hình và bảng.
- **Đổi tên tập** (tác giả quyết): "tập kiểm thử" (122 case) và "tập phát triển" (28 case) ở Chương 1–5 và phần đầu.
- **Chương 6** nháp (`5cb93cc`): kết quả theo 5 mục tiêu, trả lời RQ1–RQ4, hạn chế, 7 hướng phát triển. Kiểm trùng 1,9%.
- **Hình 5.1** (đường τ trên tập phát triển, matplotlib, `docs/thesis/hinh_5_1_tau.py`).
- **Sửa RQ2** ở mục 1.3.1 cho khớp cài đặt mỗi tác nhân tự truy xuất (`78b6137`).

### 15.4 Đánh giá độ sâu và kế hoạch làm thêm (14/12 rạng sáng)

- Tác giả hỏi khoá luận có đang quá đơn giản không. Claude nhận định: không đơn giản (bộ dữ liệu tự xây, so sánh công bằng, đăng ký trước, báo cáo kết quả âm), rủi ro chính là câu hỏi "khung hơn tranh luận đa tác nhân ở đâu" và việc chưa tách tranh luận khỏi truy xuất.
- Đề xuất: tách tranh luận khỏi truy xuất, mô hình sinh thứ hai, demo. Gộp với danh sách 12/12 ở mục 8 (đánh dấu chi phí gần xong, độ vững giám khảo xong một nửa, phân tích lỗi phần lớn xong).

### 15.5 Kế hoạch 4: tách tranh luận khỏi truy xuất (14/12 02:13 – 05:00)

- Kế hoạch `docs/plans/2026-12-14-plan4-retrieval-vs-debate.md`, tác giả duyệt 02:13 (`4e11e13`): cấu hình `b1_wide`, hai phép so sánh X1, X2 với Holm trên 2 p, cách đọc kết quả chốt trước khi chạy.
- Mã (`c9bf1d7`, `eb21f93`): tách `debate.agent_retrieval` (không đổi hành vi), thêm `pipelines/b1_wide.py`, `analysis/extra.py`; test đỏ trước, cả bộ 358 test đạt.
- Tập phát triển `dev-x`: 28/28 câu đọc đúng tập Điều của B2 `dev-v3`, mỗi câu 1 lượt Gemini thật (3 lượt truy vấn trúng cache); lượt đầu bị `timeout` cắt ở câu 27, chạy tiếp được. Chấm 42 lượt, không lỗi.
- Tập kiểm thử `locked-v1-x`: chạy 02:45–03:59 (122 lượt Gemini thật, 488 lượt logic), 122/122 câu đọc đúng tập Điều của B2, 0 câu hỏng; chấm 03:59–05:00 (176 lượt, `judge_failures` 0, một tiến trình). Sao lưu `~/backups/locked-v1-x-20261214/`.
- Kết quả: X1 B2 vs `b1_wide` +0,045, p Holm 0,125, không đạt (không phát hiện đóng góp riêng của tranh luận ở ca trả lời được); X2 `b1_wide` vs B1 +0,202, p Holm 0,003, đạt (đọc rộng giúp rõ). Ở nhóm thiếu căn cứ `b1_wide` 0,242, B2 0,455: tranh luận vẫn hơn ở việc từ chối. Chi tiết ở mục 0.1.

### 15.6 Quyết định của tác giả trong phiên

- Nạp thêm DeepSeek (12,9 USD); chọn phiên này làm tiếp sau sự cố chấm trùng; giữ dòng chấm mới nhất và khai (phương án a).
- Tên tập trong khoá luận: "tập kiểm thử", "tập phát triển".
- Đồng ý kế hoạch làm thêm (tách truy xuất → mô hình thứ hai → B4 v2 nếu còn thời gian → demo); giữ B4 v2, chỉ bỏ khi không kịp; để việc duyệt Chương 1–6 và dựng docx sau các việc làm thêm.
- Duyệt Kế hoạch 4 (14/12 02:13).
- 14/12 05:05: dừng phiên; **chưa quyết hay duyệt điểm nào khác** (danh sách ở mục 0.2).

### 15.7 Khó khăn và rủi ro

- Hai phiên Claude cùng chấm một tag gây dòng chấm trùng và mất log; đã khai trong Chương 5 và thêm quy tắc kiểm tiến trình trước khi chạy (mục 0.3).
- Kết quả Kế hoạch 4 thu hẹp vai trò của tranh luận ở ca trả lời được; Chương 5 và 6 phải viết lại phần diễn giải H1 và câu hỏi nghiên cứu chính sau khi tác giả xem.
- B4 không hơn B2 ở ca trả lời được; khối ③ đóng góp ít, khối ④ không đóng góp. Đóng góp riêng của khung chủ yếu nằm ở cổng từ chối.
- Ghi chú sai đã sửa trong phiên: mốc ngày 15/12 (thực tế 14/12) và giờ chạy phân tích (thực tế tối 13/12, không phải 03:05).

### 15.8 So với kế hoạch (lịch trong báo cáo `Week 05.12-10.12`)

- **Tuần 19 (10/12–16/12):** chạy nốt 2 ablation, xử lý `invalid_json`, chấm 10 cấu hình, sao lưu → **xong** (11/12, 13/12).
- **Tuần 20 (17/12–23/12):** phân tích đăng ký trước, đọc tay, phân tích lỗi E1–E5, phần tập kiểm thử của Chương 5 → **đã làm trước** (13/12).
- **Tuần 21 (24/12–30/12):** viết Chương 6 → **nháp xong** (14/12); rà lại Chương 1–5 và hình, gửi Thầy phần kết quả → **chưa làm** (tác giả để sau).
- **Tuần 22 (31/12–06/01):** dựng docx, hoàn thiện phần đầu → phần đầu đã có nội dung; docx chưa làm.
- **Ngoài kế hoạch:** Kế hoạch 4 (tách tranh luận khỏi truy xuất) đã chạy xong; việc viết vào khoá luận chờ tác giả.
- Tiến độ chung: sớm hơn lịch khoảng 1,5 tuần ở phần thực nghiệm và viết; phần duyệt và dựng docx giữ nguyên lịch.

## 16. Nhật ký phiên 18/12/2026 (tuần đề tài 20: 17/12–23/12; nội dung là tuần 19)

- Tác giả yêu cầu báo cáo tuần `Week 12.12-18.12` (docx, pptx, cập nhật Excel; không pdf), nội dung là tuần 19. Không có thay đổi nào ở kho mã hay kết quả từ 14/12 05:10, nên số liệu là số liệu đến 14/12; báo cáo nói rõ điều này và không khẳng định gì về 15–18/12.
- Số liệu lấy từ `results/locked-v1/summary.md`, `analysis/analysis.md`, `results/locked-v1-x/extra.md`, `locked-v1-run.log`, đếm chữ `docs/thesis/*.md` (~33.000 chữ, không tính `chuong2_draft.md`); chạy lại bộ test: **358 đạt**.
- **Kế hoạch tuần mới (Claude đề xuất, tác giả chưa xem):** tuần 20 viết Kế hoạch 4 vào Chương 5–6 và lập kế hoạch việc làm thêm; tuần 21 mô hình sinh thứ hai (B4 v2 chỉ nếu còn thời gian), gửi Thầy Chương 5–6; tuần 22 duyệt, sửa, dựng docx; tuần 23 bản thảo trước 13/01. Đây là đề xuất theo thứ tự đã chốt ở mục 8; sửa lại nếu tác giả quyết khác.
- **Việc tác giả cần xem:** các mức trong báo cáo (đặc biệt tuần 19 = 100%, các ô "làm trước" ở E33:E35), lời xin ý kiến Thầy (gửi Chương 5–6 ở tuần 21, hẹn lịch bản thảo và ký), hai chỗ báo cáo nói chi phí Gemini thực tế chưa có. Chưa push.

## 17. Nhật ký phiên 21/12/2026 (tuần đề tài 20: 17/12–23/12)

- **Task 6 Kế hoạch 4 xong.** Tác giả đồng ý cách diễn giải: phần lớn mức B2 hơn B1 ở ca trả lời được là do đọc rộng (truy xuất theo ba góc nhìn); đóng góp thấy rõ của tranh luận nằm ở từ chối. Không sửa `legal_verify`, không chạy lại gì.
- **Chương 5:** thêm **mục 5.9 "Phân tích bổ sung: tách tranh luận khỏi truy xuất"** (thiết lập `b1_wide`, gọi là "B1 đọc rộng" trong khoá luận; Bảng 5.17 X1/X2; Bảng 5.18 mô tả B1/B1 đọc rộng/B2 theo nhóm, FAR, FRR, Cit P/R, lượt gọi, token). Mục cũ 5.9 Thảo luận và giới hạn → **5.10** (5.10.1–5.10.4), Tiểu kết → **5.11**; sửa tham chiếu (mục 5.7.1 → 5.10.3, Chương 6 mục 6.2 → 5.10.2–5.10.4). Thêm câu dẫn ở 5.4.1 (H1) và 5.5 (bỏ tranh luận); viết lại đoạn tranh luận ở 5.10.1, gạch hạn chế ở 5.10.2, thêm ý vào 5.11.
- **Chương 6:** 6.1.1 (mục 5 và đoạn kết quả chính), RQ2 ở 6.1.2 (bỏ câu "chưa tách được"), đoạn kết luận câu hỏi chính (hai nguồn: truy xuất theo vai và từ chối), hạn chế ở 6.2, hướng 1 ở 6.3 (đổi thành "truy xuất theo nhiều góc nhìn như một khối riêng", kèm so với một truy vấn k lớn).
- **Phần đầu:** thêm một câu vào tóm tắt và abstract; danh mục bảng thêm 5.17, 5.18; bảng ký hiệu thêm "B1 đọc rộng".
- **Số mới tính trong phiên** (từ `results/locked-v1*/`, script tạm ở scratchpad, không commit): ca trả lời được B2/`b1_wide` cùng đúng 75, cùng sai 10, chỉ B2 đúng 4 (`cf_T3_1`, `cf_T8_1`, `ds_mh_07`, `ld_mh_04`), chỉ `b1_wide` đúng 0; `b1_wide`/B1: 52/9/23/5. Nhóm thiếu căn cứ: B2 từ chối 7 ca `b1_wide` trả lời (`dn_in_01`, `dn_in_03`, `dn_in_10`, `ld_in_04`, `ld_in_05`, `tm_in_05`, `tm_in_07`), chiều ngược 0; cả 7 B2 từ chối ngay trong bản tổng hợp, 6/7 nêu dữ kiện thiếu. `b1_wide`: trung bình 10,7 đoạn (5–15), 7,8 Điều, 4 lượt gọi, ước lượng ≈ 2.800 token vào, ≈ 440 ra (cách tính như `locked_stats.py`). Với 4 cụm lệch, p dấu hai phía nhỏ nhất là 0,125.
- **Kiểm trùng 8 từ với DACNTT:** Chương 5 0,1%, Chương 6 1,7%, phần đầu 10,1% (lời cam đoan theo mẫu, như trước).
- **Việc tiếp theo** (lịch đề xuất ở mục 16): tuần 20 còn lập kế hoạch mô hình sinh thứ hai cho B1, B2, B4 (nên thêm `b1_wide`), để tác giả duyệt trước khi sửa mã hay chạy; tuần 21 chạy và gửi Thầy Chương 5–6; tuần 22 duyệt Chương 1–6, dựng docx. Tác giả chưa duyệt các đoạn viết mới.
- File docx báo cáo tuần 12.12-18.12 sửa sau commit `33e326c`: tác giả đã tự commit.
- **Sửa cách diễn giải (tác giả yêu cầu, cùng ngày):** thay "phần lớn là nhờ đọc rộng, không phải nhờ tranh luận" bằng cách tách thiết kế đa tác nhân thành hai phần: **phân vai** (mỗi tác nhân tự truy xuất theo góc nhìn riêng; tạo phần lớn mức tăng ở ca trả lời được) và **các vòng trao đổi** (giúp từ chối ở ca thiếu căn cứ). Số liệu và câu "không phát hiện đóng góp riêng" (quy tắc chốt trước) giữ nguyên. Sửa ở 5.4.1, 5.5, 5.9 (đoạn hệ quả), 5.10.1, 5.11, Chương 6 (6.1.1, RQ2, kết luận chính), tóm tắt, abstract. Kiểm trùng: Chương 5 0,1%, Chương 6 1,6%, phần đầu 10,1%.
- **Kế hoạch 5** (`docs/plans/2026-12-21-plan5-second-generator.md`, chờ duyệt): B1, `b1_wide`, B2, B4 trên 122 case bằng mô hình sinh thứ hai, Claude đề nghị `openai/gpt-oss-120b` qua Groq (khác họ Gemini và DeepSeek, trọng số mở, endpoint chuẩn OpenAI, khoảng 0,15/0,60 USD mỗi 1M token theo nguồn bên thứ ba). Chạy bằng cách ghi đè `LLM_*` bằng `M2_*` trên dòng lệnh, không sửa `.env` Gemini (client ưu tiên biến shell; khoá cache gồm base_url, model). Bốn phép so sánh M1–M4 chốt trước (Holm trên 4). Mã cần sửa: `preflight --model/--host`, `analysis/model2.py`. Ước tính 1,2–2,3 USD Groq + 2,8–4,5 USD DeepSeek (có thể phải nạp thêm). Chưa sửa mã, chưa chạy.
- **Kế hoạch 5, tiến độ 21/12 chiều:** Groq không bật được gói trả phí ("high demand", theo Reddit có người chờ 1–2 tháng) → **DeepInfra** (`https://api.deepinfra.com/v1/openai`, `openai/gpt-oss-120b`, tác giả nạp 5 USD, `M2_MIN_INTERVAL=0.5`). Task 1–2 xong (`101abc1`, 364 test đạt; `analysis.model2` chạy trên số Gemini ra đúng H1, X1, X2, H4.a). Script chạy `results/run_m2.sh <split> <tag>` (b2 → b1_wide → b4 → b1, ghi đè `LLM_*` bằng `M2_*`). `dev-m2` bắt đầu 14:41, chạy nền, log `results/dev-m2-run.log`. Tốc độ: lượt truy vấn khoảng 6 giây, lượt tranh luận/tổng hợp 20–50 giây (mô hình suy luận) → B2 khoảng 4 phút/case; ước `dev-m2` vài giờ, `locked-m2` khoảng 10–14 giờ.
- **[Đã quyết 21/12: KHÔNG chấm lại Gemini; M2 chấm bằng giám khảo mới, khoá luận khai hai phiên bản (tác giả xác nhận DeepSeek cập nhật V4.1 Flash). Chấm từ từ, ngoài giờ cao điểm]** Giám khảo DeepSeek đổi phiên bản: preflight 21/12 thấy `deepseek-flash@73542ed2c8053d571c85d712aa4ac397` (gọi 3 lần đều vậy), không còn `bc19ba97…` của mọi lần chấm trước (đổi trong khoảng 14/12–21/12; không chọn lại được bản cũ). M1–M4 vẫn hợp lệ vì bốn cấu hình M2 cùng một giám khảo mới, nhưng bảng đặt cạnh Gemini sẽ lệch phiên bản giám khảo. Phương án Claude đề nghị: chấm lại b1, b1_wide, b2, b4 của Gemini bằng giám khảo mới **ở tag riêng** (chép `answers.jsonl` sang, ví dụ `locked-v1-j2`; không ghi vào `locked-v1`, `locked-v1-x`), vừa so được hai mô hình cùng giám khảo, vừa đo độ nhạy của H1/X1/X2/H4.a theo phiên bản giám khảo. Thêm khoảng 2,9–4,5 USD; số dư DeepSeek 6,48 USD (21/12) chỉ đủ một trong hai lần chấm → cần nạp thêm khoảng 3–5 USD.
- **Khoá luận (tác giả đồng ý soạn trước 21/12):** Chương 5 thêm **mục 5.10 "Lặp lại trên mô hình sinh thứ hai"** (thiết lập, lý do chọn `gpt-oss-120b`/DeepInfra, giữ nguyên gì, khai giám khảo `73542ed2…`, M1–M4 và quy tắc đọc; Bảng 5.19, 5.20 còn ô `[TODO-M2]`). Thảo luận → **5.11** (5.11.1–5.11.4), Tiểu kết → **5.12**; Bảng 5.3 ghi thêm phiên bản giám khảo mới; danh mục bảng thêm 5.19, 5.20. Kiểm trùng Chương 5 0,1%. Việc kế: kiểm `dev-m2` khi xong (28/28, `invalid_json`, `b1_wide` trùng Điều B2, B4 trùng tranh luận B2, chi phí DeepInfra) → chạy `locked-m2` qua đêm (`results/run_m2.sh locked locked-m2`) → chấm ngoài giờ cao điểm (`score --split locked --tag locked-m2 --configs b1,b1_wide,b2,b4`, chấp nhận giám khảo `73542ed2…`) → `analysis.model2 --tag locked-m2 --ref-tags locked-v1,locked-v1-x` → điền `[TODO-M2]`.
- **Kế hoạch 5, chạy xong 22/12:** `dev-m2` xong 21/12 18:06 (DeepInfra quá tải chiều 21/12, 429/503/500, script tự thử lại; 28/28 mỗi cấu hình, 0 `invalid_json`, `b1_wide` trùng Điều B2 28/28, B4 trùng tranh luận B2 25/28; DeepInfra tiêu 0,07 USD). **`locked-m2` chạy 21/12 21:23 → 22/12 14:21**, không lần thử lại nào: 122/122 mỗi cấu hình, 0 `invalid_json`, 0 lỗi, cùng tập case với `locked-v1`; từ chối B1 16, `b1_wide` 12, B2 9, B4 31; lượt gọi thật B2 1.220, `b1_wide` 122, B4 554, B1 122; `b1_wide` trùng Điều B2 122/122. **B4 trùng tranh luận B2 107/122** (Gemini 118/122): cả 15 ca lệch ở `round1` của một tác nhân (13 ca là `special`), `queries` trùng. Nguyên nhân (suy từ mã `llm.py`, chưa đối chiếu từng ca): `chat_json` xoá cache của lượt đầu khi JSON hỏng rồi thử lại kèm lời nhắc, nên B4 gọi lại lượt đầu và nhận câu khác; gpt-oss hỏng JSON lượt đầu nhiều hơn Gemini. Không phải lỗi, phải khai ở 5.10. Sao lưu `~/backups/locked-m2-2026-12-22/` (results, log, `run_m2.sh`, `.cache`). **Chưa chấm** (tác giả dặn chờ): việc kế là `score --split locked --tag locked-m2 --configs b1,b1_wide,b2,b4` ngoài giờ cao điểm, một tiến trình.
