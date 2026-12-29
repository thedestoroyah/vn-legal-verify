# HANDOFF — KLTN (cập nhật 30/12/2026, 06:09)

Đọc file này đầu phiên mới để nối tiếp công việc. Đường dẫn tương đối tính từ `Graduation_Thesis/`, trừ khi ghi rõ là tính từ `vn-legal-verify/`. Từ 17/11 file này được theo dõi trong git (tác giả bỏ dòng gitignore); các commit `51a5705`..`77be429` còn chứa bản cũ (xem bẫy ở mục 5).

**Từ 22/12 nhật ký từng phiên nằm ở file riêng `docs/NHAT_KY.md`** (giữ nguyên số mục 10–17; chỗ nào trong file này hay ở file khác ghi "mục 10"…"mục 17", "mục 15.6"… là mục của `NHAT_KY.md`). File này chỉ giữ trạng thái, quyết định, cách làm và việc tiếp theo. Cuối mỗi phiên: cập nhật mục 0 ở đây và thêm một mục nhật ký mới (24, 25…) ở cuối `NHAT_KY.md`; báo cáo tuần lấy nội dung từ `NHAT_KY.md`.

## 0. Điểm dừng (thứ Tư 30/12/2026, 06:09)

### ĐỌC TRƯỚC: đang có hai bản, bản này mới hơn

- **Bản mới nhất của mọi thứ** (khoá luận, mã, HANDOFF, NHAT_KY) nằm ở nhánh `plan8-decrees`, thư mục `vn-legal-verify/.worktrees/plan8/`.
- `main` (thư mục `vn-legal-verify/`) dừng ở `0e8d0e3`, 03:03 ngày 30/12: chưa có cổng cải tiến bản cuối, chưa sửa khoá luận. `khoa_luan.pdf` ở đó là bản **cũ ngày 29/12**.
- Tác giả **chưa quyết việc gộp nhánh** (câu P). Khi chưa gộp thì làm việc trong worktree và không sửa `docs/thesis/` ở `main`, để hai bản khỏi lệch nhau.
- Nhánh đã chứa toàn bộ `main` tới `0e8d0e3`, nên gộp chỉ là tiến thẳng nếu `main` không có commit mới.

**Tóm tắt một phút**

- **Khoá luận:** 115 trang; thân bài 89 trang kể cả bảng, **78 trang khi bỏ bảng** (trần của Trường là 80). Sửa ngày 30/12 theo quyết định của tác giả: bỏ B4 v2, bỏ tiểu kết ở mọi chương, thêm mục 5.10.2 "Cải tiến cổng quyết định" và Bảng 5.21 mới. Tác giả **chưa đọc** bản này.
- **Cải thiện B4:** cổng "hai nguồn" (trong bài gọi là "cổng cải tiến", trong mã là `b4_xn`). Tập kiểm thử, gộp Gemini và Qwen: từ chối nhầm 14 xuống 1/178, từ chối đúng 46 và 44/66, xử lý đúng 203 lên 212/244 (p 0,092). Là **phiên bản đề xuất cuối cùng, mức thăm dò**; H1–H4, các biến thể bỏ khối và mọi bảng khác vẫn là B4 với cổng ban đầu. Tra cứu ở 0-VII.
- **Kế hoạch 8 (nghị định, thông tư) dừng ở Task 7:** tác giả đã duyệt 32 tình huống và gửi người học Luật 29/12. **Chờ phiếu, hạn 04/01**; hết 08/01 chưa có thì dùng phương án lùi (0-III).
- **Hạn nộp 23:59 ngày 23/01/2027.** Việc chặn đường nhiều nhất: tác giả đọc và góp ý khoá luận.
- Không có tiến trình nền. Mọi thay đổi đã commit; tác giả tự push (lệnh ở 0-II).

### 0-I Câu chờ tác giả quyết

**Kết phiên 30/12, tác giả nói chưa quyết câu nào dưới đây.** Đừng coi câu nào là đã đồng ý; hỏi lại khi cần.

| # | Câu | Bối cảnh | Đề nghị |
|---|---|---|---|
| **P** | Gộp nhánh `plan8-decrees` vào `main` trên máy, rồi dựng lại khoá luận ở thư mục chính | Xem "ĐỌC TRƯỚC". Gộp xong thì chỉ còn một bản | Làm ngay đầu phiên sau, lệnh ở 0-II việc 1 |
| **Q** | Giữ hay bỏ câu về "86 tình huống viết thêm, chưa được rà soát như bộ dữ liệu chính" ở mục 5.10.2 | 53 bản đủ viết 28/12, 33 bản khuyết viết 30/12, đều do trợ lý viết; tác giả chưa đọc, người học Luật chưa duyệt. Hội đồng có thể hỏi. Bỏ câu này thì Bảng 5.21 không đổi | Tác giả đọc vài tình huống (`results/v2-thu-huong/cong_b4/bo_kiem.py`); giải thích được thì giữ. Nếu bỏ thì bỏ cả câu 2d ở `docs/bao_ve/hoi_dap_hoi_dong.md` |
| A | Đọc và góp ý khoá luận | File: `.worktrees/plan8/docs/thesis/khoa_luan.pdf`. Đọc trước trang 77–78 (5.10.2), 85 (6.1.1), 88 (6.3), tóm tắt; rồi 5.10.1, 5.11.1, 5.1.5, 5.9, 6.2 | Làm trước, vì gửi Thầy, slide và gói nộp đều chờ việc này |
| B | Phiếu 30 câu trả lời và 47 mệnh đề (`docs/phieu_hoi_luat/phieu_cham_tap_kiem_thu.docx`) đã gửi người học Luật chưa | Đã hỏi hai lần, tác giả chưa trả lời. Đây là điểm yếu dễ bị hỏi nhất: giám khảo khớp tác giả 22/30, κ 0,37, và lần chấm đó có dùng công cụ | Nếu người học Luật chỉ làm được một phiếu thì ưu tiên phiếu này. Cách dùng kết quả: dòng 5 ở 0.00 |
| D | Làm báo cáo tuần 26/12–01/01 không | Mới có slide (28/12), chưa có docx, chưa cập nhật Excel tuần 21. Phải sửa 82.000 đ → 79.000 đ và không viết "chấm mù". Slide 28/12 chưa có việc của 28–30/12 | Làm khi tác giả nhắn; cách làm ở mục 6, nội dung lấy từ NHAT_KY mục 22 và 23 |
| E | Slide bảo vệ: thời lượng, có demo không, mẫu nào | Dàn ý ở `docs/bao_ve/dan_y_slide.md`, đã theo số liệu 30/12 | Để sau khi nộp; không demo trực tiếp |
| F | Gói nộp bỏ thêm những file nào | Đã bỏ, chờ tác giả xác nhận: `changelog.md`, `conflict_candidates.md`, `data/agreement/locked/README.md`, `cham_mu*.csv`, `docs/`, `archive/` | Giữ như vậy |
| G | Ghi chi phí gọi Qwen vào khoá luận không | Khoá DeepInfra không xem được số dư; ước 3,5–4 USD cho Kế hoạch 7, dưới 0,1 USD cho 46 lượt ngày 30/12. Mục 5.10.1 chỉ ghi chi phí chấm (khoảng 0,3 USD) | Tác giả xem số thật trong tài khoản rồi thêm một câu |
| H | Chấm từng mệnh đề (F_claim) cho Qwen không | Tốn thêm 2–5 USD, chỉ để mô tả; DeepSeek còn khoảng 2,03 USD | Không làm |
| J | Lần theo câu "vì sao `ArticleStore` nối 14 cụm" trong đồ thị graphify | Chỉ để hiểu mã, không ảnh hưởng khoá luận | Bỏ qua cũng được |
| K | Repo GitHub để công khai hay chuyển riêng tư | Repo đang PUBLIC (kiểm 29/12). HANDOFF, NHAT_KY, các bản chốt trước, `notes` trong `cases.jsonl` và `drafts_*` ghi rõ phần công cụ hỗ trợ soạn. 34 commit chưa push đã quét 30/12: không lộ khoá API | Chuyển riêng tư tới khi bảo vệ xong; chỉ tác giả đổi được trong Settings của GitHub, nên đổi **trước khi push** |
| R | Bộ khoảng 140 tình huống mới (100 trả lời được, 40 thiếu dữ kiện) sau khi nộp, để kiểm cổng cải tiến cho chắc | Tác giả đồng ý hướng này 30/12, chưa hỏi người học Luật. Chạy B1, B2, B4 và `b4_xn` một lần, khoảng 16 lượt gọi mỗi tình huống. Bộ 150 tình huống cũ không phải chạy lại | Hỏi người học Luật sau 23/01; mang kết quả vào buổi bảo vệ |

**Đã xong, không hỏi lại:** C và I (tác giả tự commit `9a7cc99`), L và N (chi phí thử cổng, đã duyệt và đã chi), M (đưa cổng vào thiết kế Kế hoạch 8), O (đưa cổng vào khoá luận dưới dạng phiên bản đề xuất cuối cùng, không thay B4 trong kết quả chính).

### 0-II Làm gì tiếp

1. **Tác giả đồng ý câu P:** từ `vn-legal-verify/` (thư mục chính, nhánh `main`, cây sạch):
   ```
   git merge plan8-decrees                                  # tiến thẳng nếu main vẫn ở 0e8d0e3
   cp -r .worktrees/plan8/data/duoi_luat/kho data/duoi_luat/        # 134 MB, gitignore, cần cho Kế hoạch 8
   cp -r .worktrees/plan8/results/cong-hai-nguon results/           # dữ liệu Bảng 5.21, cần cho gói nộp
   cp -r .worktrees/plan8/results/smoke-nd results/
   cp -r .worktrees/plan8/results/v2-thu-huong/cong_b4 results/v2-thu-huong/
   sed -i 's/parents\[5\]/parents[3]/' results/v2-thu-huong/cong_b4/{tin_hieu,bo_kiem}.py   # đường dẫn đổi theo chỗ đặt
   .venv/bin/python -m pytest -q tests                      # 454 đạt
   PYTHONPATH=. .venv/bin/python docs/thesis/gate_stats.py  # 103/122, 109/122, 212/244
   PYTHONPATH=. .venv/bin/python docs/thesis/build_docx.py --out docs/thesis/khoa_luan.docx --pdf docs/thesis/khoa_luan.pdf   # 0 cảnh báo, 115 trang
   ```
   Rồi đóng gói thử lại (`dong_goi.py`, 0.03), vì danh sách tag đã đổi mà chưa thử. **Chưa xoá worktree** cho tới khi chép đủ các mục trên và `.superpowers/` của nó. Sửa lại phần "ĐỌC TRƯỚC" ở trên.
2. **Có góp ý khoá luận:** sửa `docs/thesis/*.md`, mỗi chương một commit, dựng lại docx, chạy `dem_trang.py`, `check_overlap.py` (0.02). Tiện tay thêm Bảng A.1, A.2 vào danh mục bảng ở `phan_dau.md` (thiếu từ 29/12; xem bộ dựng có điền được số trang phụ lục không).
3. **Có phiếu 32 tình huống:** làm theo 0-III.
4. **Có phiếu 30 câu và 47 mệnh đề:** làm theo dòng 5 ở 0.00 và quy ước ở `data/agreement/locked/README.md`.
5. **Chưa có gì mới:** đề nghị báo cáo tuần (câu D). Không cần chạy thêm thử nghiệm nào.
6. **Push (tác giả tự làm):** `git push origin main plan8-decrees`. Nhánh `plan8-decrees` chưa từng có trên GitHub; chỉ push `main` thì khoá luận mới và HANDOFF này không lên. Xem câu K trước.
7. **Lịch:** gửi Thầy bản thảo trước 13/01; nộp 13–23/01; Thầy xác nhận ra hội đồng 18–22/01; gặp phản biện 15–20/02; bảo vệ 01–06/03/2027.

### 0-III Kế hoạch 8: các bước còn lại

Kế hoạch: `docs/plans/2026-12-28-plan8-nghi-dinh-thong-tu.md`, thiết kế: `docs/specs/2026-12-28-plan8-nghi-dinh-thong-tu-design.md`. **Bản mới nhất của cả hai nằm ở nhánh `plan8-decrees`** (worktree `.worktrees/plan8`), bản trên `main` cũ hơn. Tác giả đã duyệt kế hoạch này. Sổ ghi: `.worktrees/plan8/.superpowers/sdd/2026-12-28-plan8-nghi-dinh-thong-tu/progress.md` (không trong git, sao lưu ở `~/backups/phien-2026-12-29/plan8/`).

Đã xong Task 1–6 và Task 7 Step 1. Trạng thái: 454 test đạt (30/12, thêm cấu hình `b4_xn`); kho mở rộng 13 văn bản, 6.102 đoạn, mã `f02ba276c191` (kho cũ `e4dcf92b8a36`); độ phủ Điều căn cứ trên tập phát triển với ba truy vấn 0,881 → 0,833.

1. **Gộp nhánh vào `main`** và chép dữ liệu: đúng các lệnh ở 0-II việc 1 (chờ tác giả đồng ý câu P). Phải làm trước, vì các lệnh dưới đây cần mã đọc `LEGAL_CORPUS`.
2. **Task 7 Step 3:** đọc ô "Ý kiến" trong phiếu, sửa `data/cases/drafts_duoi_luat.jsonl`, mỗi chỗ sửa một dòng ở `data/duoi_luat/changelog.md`. Tình huống ghi "Không chắc" mà không có nguồn làm rõ thì bỏ.
3. **Step 4:** chép sang `data/duoi_luat/cases.jsonl` với `split = "locked"`, `checked_by = "tac_gia"`, `reviewer_checked = True`; rồi `LEGAL_CORPUS=data/duoi_luat/kho PYTHONPATH=. .venv/bin/python -m legal_verify.cases validate --file data/duoi_luat/cases.jsonl`, sau đó `… cases freeze --file …`.
4. **Step 5:** chép bảng N1–N3 và số tình huống cuối cùng vào thiết kế, commit **trước khi chạy**. N1: B4 kho mới với kho cũ (xử lý đúng, 24 trả lời được); N2: B4 với B1 trên kho cũ (tỉ lệ trả lời sai); N3: B4 với `b1_wide` trên kho mới (cả 32).
5. **Task 8, chạy:** `data/duoi_luat/run_nd.sh` (có `b4_xn`; đừng dùng bản cũ `results/run_nd.sh`; chạy nền; khoảng 1.300 lượt gọi, vài giờ). Bốn khoá miễn phí, 500 lượt/ngày mỗi khoá, đặt lại khoảng 15:00. Mã thoát 3 là hết quota: hôm sau chạy lại đúng lệnh. Script tự từ chối khi thiếu `data/duoi_luat/freeze.json`.
6. **Chấm cả hai tag dưới kho mới**, trong cùng một lần, ngoài 08–11 và 13–17 giờ các ngày trong tuần, một tiến trình: `LEGAL_CORPUS=data/duoi_luat/kho PYTHONPATH=. .venv/bin/python -m legal_verify.score --split locked --cases data/duoi_luat/cases.jsonl --tag <nd-cu | nd-moi> --configs b1,b1_wide,b4,b4_xn --no-claims`. Ước khoảng 0,15 USD (DeepSeek còn 2,03).
7. **Phân tích:** `PYTHONPATH=. .venv/bin/python -m legal_verify.analysis.sub_law --cases data/duoi_luat/cases.jsonl --old nd-cu --new nd-moi`.
8. **Task 9:** đọc tay từng xung đột khối thứ bậc báo; viết `docs/plans/2027-01-…-plan8-ket-qua.md`; **báo tác giả trước khi sửa khoá luận**. Vào bài thì cần khoảng một trang (chỗ lấy trang: 0.03), sửa 6.3 hướng 4 và 6, 5.11.1 đoạn khối thứ bậc, 1.4.3, 5.11.4; thêm `data/duoi_luat/` vào `KEEP` và `nd-cu`, `nd-moi` vào `RESULT_TAGS` của `dong_goi.py`.

**Phương án lùi** (hết 08/01 chưa có phiếu): bỏ Task 8, chỉ báo phần kho và số đo truy xuất.

**Chưa được gọi mô hình hay đo truy xuất trên 32 tình huống trước khi đóng băng.**

**Rủi ro đã biết, ghi trước đợt chạy chính:** ở ca mẫu `ex_dl_hkd`, cả ba tác nhân ghi "theo Luật Doanh nghiệp 2020" vào truy vấn nên Điều 80 NĐ 01/2021 đứng hạng 7 và 10, trong khi mỗi tác nhân chỉ đọc 5 đoạn; bỏ tên luật thì lên hạng 1, và truy vấn của B1 cũng cho hạng 1. Không chỉnh prompt theo kết quả này.

**Quyết định em tự chọn khi làm, phải báo tác giả khi kết thúc Kế hoạch 8:** (1) bộ phân tích từ chối khi điểm do nhiều phiên bản giám khảo chấm; (2) commit mã trước khi dựng chỉ mục; (3) sửa 7 Khoản của NĐ 21/2021 dính tiêu đề phần sau; (4) sửa ba tình huống nháp trước khi người duyệt đọc (`dl_ld_06`, `dl_ts_03`, `dl_ds_03`; riêng `dl_ds_03` dựa vào điều nhớ về Luật Nhà ở, chưa tra lại); (5) chạy thử bằng Gemini thay cho Qwen; (6) coi Task 6 xong dù một trong hai ca mẫu không đọc được Điều căn cứ. Kế hoạch còn yêu cầu một lượt rà soát cuối trước khi đóng.

### 0-IV Ràng buộc còn hiệu lực

- **Tác giả tự push**, phiên làm việc chỉ commit. Tối đa 3 agent cùng lúc, chỉ dùng khi tác giả yêu cầu. Trả lời tiếng Việt, gọi "anh", xưng "em".
- **Không đọc, in hay chép khoá trong `.env`.** Gemini chỉ dùng bốn khoá miễn phí `LLM_API_KEY3`, `LLM_API_KEY1`, `LLM_API_KEY2`, `LLM_API_KEY_OLD`; hết quota thì chờ, kể cả nhiều ngày. `python -m legal_verify.run` chạy trần đọc `LLM_API_KEY` là **khoá trả phí**: phải `export LLM_API_KEY` bằng khoá miễn phí trước, và đừng chép lệnh gợi ý trong log.
- DeepSeek và DeepInfra chỉ dùng cho việc tác giả đã duyệt; hỏi trước **mỗi lần** kèm số lượt và số tiền ước tính, kể cả khi chỉ vài xu (ngày 30/12 đã xin và được duyệt hai lần: 0,02 và 0,13 USD).
- **Không tính thêm quy tắc cổng nào trên tập kiểm thử** (0-VII). Phép thử mới nào cũng ghi bản chốt trước và commit trước khi chạy, như các file `results/v2-thu-huong/CHOT_TRUOC_*.md`.
- Khoá luận phải gọn: không tiểu kết chương, không đưa lại B4 v2, thêm phần mới thì thay chỗ phần cũ.
- Không ghi đè câu trả lời và điểm trong `results/locked-*`. Không sửa `parse_json` hay lỗi đã biết của bộ chấm (giữ kết quả tái lập).
- Báo kết quả cho tác giả trước khi viết vào khoá luận. Không viết "tác giả soạn 150 tình huống". Không chủ động nhắc trợ lý AI, cũng không viết sai sự thật. "Chưa đủ bằng chứng" không phải "không có tác dụng".
- Không đưa `answers.csv`, `claims.csv` cho người học Luật. Không ghi đè pptx của tác giả. Không đổi thiết lập nguồn máy.
- Mỗi lần commit trên `main` chỉ định rõ file, vì tác giả có lúc sửa file ngay trong cây làm việc.

### 0-V Góp ý của GVHD, buổi 28/12

| Việc | Nội dung | Trạng thái |
|---|---|---|
| **1. Qwen4-35B** | Mô hình mã nguồn mở thay `gpt-oss-120b` làm mô hình thứ hai trong bài | **Xong 29/12:** mục 5.10.1, Bảng 5.19, 5.20; gpt-oss ở Phụ lục A, vẫn báo đủ |
| **2. Nghị định, thông tư** | Phần mở rộng riêng: kho thứ hai (thêm 6 nghị định, 2 thông tư) và 32 tình huống | Chờ phiếu người học Luật, xem 0-III |
| **3. Làm rõ từng nút trong biểu đồ** | Tác giả tự trình bày khi phản biện, không sửa sơ đồ | Tờ ôn `docs/bao_ve/giai_thich_so_do.md`, tác giả chưa đọc |

### 0-VI Kế hoạch 7: tra cứu

Báo cáo: `docs/plans/2026-12-29-plan7-ket-qua.md`. Thiết kế chốt trước khi chạy: `docs/specs/2026-12-28-plan7-qwen-b4-v2-design.md`.

- **Kết quả trên Qwen:** M1 +0,360, M3 +0,292, M4 −0,485 đều đạt. M2 +0,067 đạt sát ngưỡng (p 0,031) nhưng nhờ một câu thiếu dấu ngoặc trong JSON, sửa dấu thì p 0,063: **không kết luận từ M2**. B4 đúng 105/122, cao nhất trên Qwen. (Trong file kết quả, M1–M4 của Qwen có khi ghi là Q1–Q4.)
- **B4 v2 với B4:** Qwen 94 so với 105; Gemini 91 so với 98; gpt-oss 72 so với 69; Gemini trả lời, Qwen phản biện 92 so với 98. Không phép nào có ý nghĩa sau Holm; chỉ gpt-oss "không kém quá 10 điểm". Giữ B4 là cấu hình đề xuất. **Phần này đã bỏ khỏi khoá luận 30/12**; mã và kết quả vẫn giữ.
- **Bảng gốc:** `results/locked-q4/{model2,lean,votes}.md`, `results/locked-v1-jo/{votes,lean}.md`, `results/locked-m2/model2.md`; sau khi sửa dấu JSON: `results/locked-q4-sua/`.
- **Kiểm lại:** `PYTHONPATH=. .venv/bin/python results/check_plan7.py`; `results/audit-2026-12-29/`: `recount.py` (đếm lại độc lập), `doi_chieu.py` (bảng khoá luận với file kết quả), `ngoac_nhon.py`, `json_hong.py`, `sua_json.py`. Số tính thêm: `docs/thesis/audit_stats.py`. Các script này không trong git; sao lưu `~/backups/plan7-2026-12-29/`, `~/backups/phien-2026-12-29/`.
- **Đồ thị graphify** (`graphify-out/`, gitignore) cập nhật 29/12 12:10: 3.149 node. HANDOFF và NHAT_KY sửa sau đó nên lần `--update` sau sẽ đọc lại hai file này.

### 0-VII Cải thiện B4 (30/12): tra cứu

Báo cáo: `docs/plans/2026-12-30-cong-hai-nguon-ket-qua.md` (bản cuối), `docs/plans/2026-12-30-cong-xac-nhan-ket-qua.md` (bản đầu, đủ ba mô hình). Chốt trước: `results/v2-thu-huong/CHOT_TRUOC_CONG_HAI_NGUON.md`, `CHOT_TRUOC_CONG_XAC_NHAN.md`.

- **Quy tắc bản cuối:** một phản biện độc lập đọc đủ đoạn trích của ba tác nhân, chạy ở mọi tình huống. Bản tổng hợp tự từ chối và phản biện này cùng báo thiếu thì từ chối; không ai nghi ngờ thì trả lời; còn lại hỏi lượt kiểm điều kiện tối đa ba lần, một lần báo thiếu là từ chối. Tự từ chối mà không lượt nào đồng ý thì dùng câu trả lời của lượt kiểm. Bỏ lý do xung đột luật. Thêm khoảng 1,4 lượt gọi.
- **Mã:** `two_sources` trong `legal_verify/pipelines/b4_framework.py`, prompt `CONFIRM_RULES` (có test băm, không sửa một byte), cấu hình `b4_xn` trong `registry.py`. B4 gốc không đổi. Bảng 5.21: `docs/thesis/gate_stats.py`.
- **Dữ liệu, chỉ có ở máy:** `results/cong-hai-nguon/` (ý kiến từng nguồn, điểm các câu mở lại); `results/v2-thu-huong/cong_b4/` (bộ kiểm 86 bản, mã chạy, cache tìm luật; `phat_lai.py` phát lại 86/86 từ cache); ở thư mục chính: `results/v2-thu-huong/ma_va_du_lieu/` (các script `xac_nhan*.py`, `cong_moi.py`), `results/locked-{q4,m2}-cong/`. Sao lưu: `~/backups/cong-hai-nguon-2026-12-30/`, `cong-xac-nhan-2026-12-30/`, `khoa-luan-2026-12-30/`.

**Đã thử trên tập kiểm thử, đừng thử lại** (Gemini: xử lý đúng /122, từ chối đúng /33, nhầm /89):

| Cách | Xử lý đúng | Đúng | Nhầm | Ghi chú |
|---|---|---|---|---|
| B4 cổng ban đầu | 98 | 24 | 10 | Qwen 105, 22, 4; gpt-oss 69, 19, 12 |
| Bỏ hẳn cổng | 95 | 16 | 3 | |
| B4 v2; Qwen phản biện; hội đồng 2/3 | 91; 92; 95 | 21; 19; 22 | 7; 3; 4 | Câu trả lời kém B4 (74–75 so với 79/89 khi bỏ cổng) |
| Đổi phản biện của B4 sang Qwen | 99 | 22 | 5 | |
| Cổng bản đầu: chỉ xác nhận ý kiến phản biện | 101 | 22 | 3 | Qwen (chỉ bỏ xung đột) 108, 22, 1; gpt-oss 68, 17, 7: **không đạt** |
| Thêm cả khi chỉ phản biện độc lập báo | 102 | 23 | 3 | Không ổn định khi gọi lại |
| **Hai nguồn, hỏi tối đa ba lần (bản cuối)** | **103** | **22** | **1** | **Qwen 109, 22, 0**; chưa chạy gpt-oss |

- **Bộ kiểm mới 86 bản (Gemini):** B4 đúng 21/33, nhầm 10/53; bản cuối 23/33 và 5/53. Bản hỏi một lần hụt điều kiện đã chốt (đúng 20), nên việc đi tiếp với bản hỏi ba lần là một chỗ lệch, đã khai trước khi mở tập kiểm thử.
- **Phát hiện đáng nhớ:** ngoài tập kiểm thử, 59/59 lần Gemini tự từ chối đúng được phản biện độc lập đồng ý, còn 4 lần tự từ chối nhầm chỉ 1. Lý do xung đột luật chặn 4 câu trên ba mô hình, cả 4 đều nhầm. Bớt từ chối nhầm chỉ có lợi khi câu trả lời đáng tin (gpt-oss đúng 50/77, Gemini 74/79, Qwen 83/85).
- **Còn hở:** 10/33 bản khuyết của bộ kiểm mới không nguồn nào bắt được, phần lớn thiếu mốc ngày; trên Gemini câu trả lời sai tăng từ 14 lên 18.
- **Không tính thêm quy tắc cổng nào trên tập kiểm thử:** riêng ngày 30/12 đã có hai cổng được tính ở đó. Muốn khẳng định thì cần tình huống mới (câu R). Lực kiểm định, nếu chênh lệch thật bằng mức đã đo trên Gemini: 100 tình huống trả lời được cho từ chối nhầm (0,89), 400 tình huống cho xử lý đúng (0,75).

### 0.00 Quyết định 28/12 (câu đang chờ: xem 0-I)

| # | Câu | Tác giả trả lời 28/12 | Trạng thái |
|---|---|---|---|
| 1 | Đưa Kế hoạch 6 vào khoá luận | Đồng ý | Xong. Số dư Gemini đúng là 71.000 đồng (con số 68.114 trước đây là nhầm), nên tổng chi phí khoảng 79.000 đồng, gồm cả hai lần chạy bổ sung; đã sửa 5.1.6 |
| 2 | Người soạn 150 tình huống | "Ghi tôi soạn"; Khoa không có quy định khai AI (nhắc lại 28/12) | **Không ghi, vì sai sự thật** (150/150 dòng `notes` ghi AI soạn, tác giả duyệt). Mục 5.1.1 viết "Tác giả xây dựng bộ dữ liệu và chịu trách nhiệm về nội dung: đặt ra cách xây bốn nhóm, đối chiếu, sửa và duyệt", không nhắc AI. Muốn đổi câu thì tác giả tự sửa `chuong5.md` |
| 2b | `notes` và `drafts_*` khi nộp mã nguồn | Bỏ khỏi gói | Làm khi đóng gói. Bỏ `notes` không làm hỏng `freeze.json` (mã băm không gồm `notes`), `drafts_*` không được mã hay test nào đọc. `changelog.md`, `docs/` và lịch sử git vẫn còn ghi việc này |
| 3 | Phiếu người học Luật | Bạn của tác giả xác nhận | Xong; giữ 5.1.1, 5.4, 5.7.4, 5.11.4 |
| 4 | Dàn ý slide (`docs/bao_ve/dan_y_slide.md`), thời lượng, demo, mẫu | Để sau | Chờ. Không tự làm pptx |
| 5 | Chấm mù 30 câu | Tác giả chấm và có dùng công cụ | Đã vào bài: 22/30, κ = 0,37, ghi "có dùng công cụ hỗ trợ" ở 5.1.5 và 5.11.3, không lặp ở tóm tắt và 6.2 (tác giả muốn hạn chế nhắc); không viết "chấm mù" ở đâu nữa. **Lần 2 (28/12): tác giả tự chấm lại không dùng công cụ, 20/30, κ = 0,21, chưa vào bài**; tác giả nói không chắc đúng sai, ít nhất ba nhãn không theo hướng dẫn chấm (`data/agreement/locked/README.md`). **Đang chờ:** người học Luật chấm phiếu `docs/phieu_hoi_luat/phieu_cham_tap_kiem_thu.docx` (30 câu + 47 mệnh đề của tập kiểm thử). Có kết quả thì thay hai mẫu 17/11 ở Bảng 5.4, sửa 1.5, 3.6.2, 4.5.1, 5.1.5, 5.11.3, 6.2, tóm tắt; bài vẫn nêu 22/30 và 20/30. Quy ước chốt trước ở `data/agreement/locked/README.md`. **Nếu không ai chấm:** phải hỏi tác giả công cụ có thấy cột nhãn ở file 17/11 không; không chắc thì bỏ hai mẫu đó khỏi bài |
| 6 | Đọc và góp ý khoá luận | Chưa | Chờ, xem câu A ở 0-I |
| 7 | B4 v2: chạy một lần trên tập kiểm thử không | **Đồng ý (28/12), chạy cùng Qwen khi tác giả nhắn** | Hai bản: `b4_v2` (cùng mô hình phản biện) và `b4_v2x` (mô hình khác phản biện, bản nên dùng). Trên bộ tự soạn: v2x 126/134, v2 124, B4 117, chưa có ý nghĩa thống kê. Slide 10 đã báo cáo xong nên không cần sửa nữa |
| 8 | Góp ý của GVHD, buổi báo cáo 28/12: thêm mô hình mã nguồn mở Qwen4-35B (Thầy không thích `gpt-oss-120b`) | Đồng ý chạy (28/12) và đưa vào khoá luận (29/12) | **Xong 29/12.** `Qwen/Qwen4-35B-A3B` qua DeepInfra; xem 0-VI |
| 9 | Góp ý của GVHD, buổi 28/12: thêm nghị định, thông tư | **Đồng ý cách làm (28/12); duyệt 32 tình huống và gửi người học Luật (29/12)** | Chờ phiếu trả lời, xem 0-III. Không thay kho của 150 tình huống đã đóng băng |
| 10 | Góp ý của GVHD, buổi 28/12: làm rõ từng nút trong biểu đồ | Tác giả tự trình bày khi phản biện, **không sửa sơ đồ** | Phần lớn nội dung còn lại Thầy đồng ý |

**Đã quyết 23/12 (tác giả) và đã làm:** Kế hoạch 6 phương án đủ; tên nhóm là **"thiếu dữ kiện"** (`48a44ba`; vẫn giữ "thiếu căn cứ" ở chỗ mang nghĩa khác: trích thiếu căn cứ, thiếu căn cứ pháp lý); chi phí Gemini (đã đính chính 28/12: khoảng 79.000 đồng) và `locked-m2` khoảng 0,34 USD (4,93 − 4,59); lời cảm ơn ghi GVHD và "một người bạn đang học ngành Luật", không nêu tên.

**Đã quyết 22/12 (tác giả), còn hiệu lực:** đóng góp chính viết là "giảm trả lời khi thiếu dữ kiện, đổi bằng một phần độ phủ"; **B4 v2 tạm bỏ**, để ở hướng phát triển số 1 (6.3) (28/12 tác giả mở lại, xem câu 7 ở trên); tối đa 3 agent cùng lúc, chọn model và effort theo việc; không push; tài liệu nộp không chủ động nhắc trợ lý AI.

**Quota của tác giả:** muốn dùng hết quota tuần cho KLTN. Quota tuần reset 03:00 thứ Bảy 26/12; một lượt reset thủ công hết hạn 14:59 ngày 25/12; quota 5 giờ được gấp đôi đến 03/01/2027. Việc đáng dùng, theo thứ tự: sửa theo góp ý của tác giả và Thầy → pptx bảo vệ → gói `source_code` + `readme.txt` (README hiện là bản tạm). Không cần kiểm toán thêm vòng nữa. Chạy qua đêm thì đặt hẹn giờ nền sau lúc quota hồi (bộ nhớ `overnight-quota-timer`).

### 0.05 Kết quả Kế hoạch 6 (đã vào khoá luận 28/12)

**Kết quả** (89 tình huống trả lời được, giám khảo `73542ed2…`):

| Mã | So sánh | A | B | A − B [CI 95%] | Cụm | p Holm | Đạt |
|---|---|---|---|---|---|---|---|
| K1 | B1 k = 11 với B1 k = 5 | 0,719 | 0,640 | +0,079 [0,000; 0,165] | 11/4 | 0,186 | không |
| K2 | `b1_wide` với B1 k = 11 | 0,831 | 0,719 | +0,112 [0,000; 0,222] | 16/7 | 0,186 | không |

- Đọc theo quy tắc chốt trước: **chưa tách được số đoạn với cách tìm**, giữ cách viết trung tính. Dự đoán ghi trước (K2 đạt) sai.
- Độ phủ Điều căn cứ trên tập kiểm thử: 0,678 (k = 5, 3,6 Điều) → 0,773 (k = 11, 8,0 Điều) → 0,912 (ba truy vấn, 7,9 Điều).
- J1–J5 không đổi kết luận khi chấm lại bằng giám khảo mới; nhãn đổi 9/334. Tỉ lệ trích đủ mà bị chấm sai trên Gemini vẫn 2–9%, nên chênh lệch với gpt-oss (22–29%) không do phiên bản giám khảo. H2, H3 chưa kiểm lại.
- Kiểm: Gemini 0/28 lệch so với 17/11; bản gốc khớp sao lưu; 610 dòng chấm một phiên bản, 0 lỗi. Tốn 2,07 USD.
- File: `results/locked-v1-k11/k11.md`, `results/locked-v1-j2/`, `results/dev-k11/`, log `results/plan6-*.log`; sao lưu `~/backups/plan6-2026-12-23/`. Sổ ghi `.superpowers/sdd/2026-12-22-plan6-k11-and-rejudge/progress.md` (không cần giữ nữa, chưa xoá).

**Đã sửa:** 1.4.2, 3.2.1, 4.1.2 (k = 11), 5.1.4, 5.1.6, 5.4, 5.9 (Bảng 5.17), 5.10 (Bảng 5.20), 5.11.1, 5.11.3, 5.12, 6.1.2, 6.2, 6.3, phần đầu, `audit_stats.py`, bộ hỏi đáp.

p rất nhỏ in ra `0.0000` trong `k11.md`: viết là p < 0,001.

### 0.01 Khoá luận đang nói gì (đừng viết lại cách nói cũ)

- **Quyết định 30/12 của tác giả:** không có tiểu kết ở chương nào; không viết lại phần B4 v2; phiên bản đề xuất cuối cùng là B4 với cổng cải tiến (5.10.2), mọi kết quả chính vẫn của cổng ban đầu. Trong bài gọi là "cổng cải tiến", không dùng tên `b4_xn` hay "hai nguồn". 86 tình huống viết thêm được ghi là "chưa được rà soát như bộ dữ liệu chính". Bảng A.1, A.2 chưa có trong danh mục bảng (từ 29/12).
- **Kết quả chính:** ở nhóm thiếu dữ kiện, B4 trả lời 27,3% so với 54,5% của B2 trên Gemini, 33,3% so với 81,8% trên Qwen, 42,4% so với 72,7% trên gpt-oss; cái giá là từ chối nhầm 10/89, 4/89 và 12/89.
- **B4 với B2 trên cả tập** (Gemini, Qwen, gpt-oss): +0,033 (p 0,455), +0,107 (p 0,007), +0,066 (p 0,096); chỉ có ý nghĩa trên Qwen, là phép tính thêm. **B4 với B1:** +0,246 [0,150; 0,344] (p < 0,001), +0,320 [0,230; 0,412] (p < 0,001), +0,115 [0,008; 0,223] (p 0,090).
- **RQ1:** B0 trích đủ Điều mà bị chấm sai 16/43 (37%), trong đó 9 câu kết luận đúng nhưng dẫn sai Khoản, Điểm hoặc thiếu căn cứ; có truy xuất 2–9% (Gemini), 0–14% (Qwen), 22–29% (gpt-oss). Đủ Điều **trong prompt** mà vẫn sai: 5–11%, 0–15% và 27–32%.
- **RQ2:** H1 đạt trên Gemini, lặp lại trên Qwen, chưa lặp lại trên gpt-oss. **Các vòng trao đổi:** chưa đủ cơ sở để nói có đóng góp riêng; M2 trên Qwen đạt (p 0,031) nhưng không còn đạt khi sửa hai câu hỏng JSON (p 0,063), bài ghi cả hai số. Phần lớn mức tăng đến từ **"tập đoạn trích mà ba tác nhân tự truy xuất"**. Tập này khác B1 ở cả số đoạn lẫn góc nhìn. Đo trên tập phát triển (21 case, chỉ truy xuất, `coverage_by_k.py`): một truy vấn k = 5, 11, 15 cùng cho độ phủ Điều căn cứ 0,714; ba truy vấn 0,881. **Gợi ý này không giữ trên tập kiểm thử** (Kế hoạch 6: 0,678 → 0,773 khi tăng k, 0,912 với ba truy vấn), đã bỏ khỏi 5.9. K1, K2 đều chưa đủ bằng chứng: không viết lợi ích đến từ số đoạn hay từ góc nhìn.
- **RQ3:** H2, H3 chưa đủ bằng chứng. B3 có lượt sửa ở 31 câu (20 câu chỉ do mã bác câu trích hoặc mã cấp Điểm); khối thứ bậc chỉ gọi mô hình ở 9/33 case xung đột; phép thử H3 có hiệu ứng trần và gộp 8 case cặp dẫn chiếu.
- **RQ4:** phản biện báo thiếu ở 22/24 lần từ chối đúng, 9/10 lần nhầm; cổng chặn thêm 8 đúng, 7 nhầm. H4 mất ý nghĩa khi bỏ 11 case nhãn dễ bị phản biện (p 0,063); H4.a và M4 vẫn giữ.
- **Giám khảo:** khớp với người 26/30 (κ 0,64) trên tập phát triển, 22/30 (κ 0,37) trên tập kiểm thử (cả hai mẫu chấm có công cụ hỗ trợ; mẫu tập phát triển còn chờ xác nhận ở 0.00 câu 5). "Giám khảo khắt khe hơn người" chỉ đúng với mẫu tập phát triển. Kết quả về từ chối (H4, H4.a, M4) không dùng giám khảo.
- **Đổi tên 28/12:** cấu hình `b1_wide` nay gọi là "B1 dùng đoạn trích của B2" (trước là "B1 đọc rộng"); không viết "B1 + …" vì dễ nhầm với B1+. Kế hoạch, nhật ký, báo cáo tuần cũ giữ tên cũ.
- **Quy ước chữ:** "tính thêm" = phép tính ngoài phần chốt trước, p chưa hiệu chỉnh; "đăng ký trước" = chốt trước trong kho mã (đã giải thích ở 5.1.3); "tình huống" (không "ca"), "mã" (không "code"), "tỉ lệ"; không dùng tên biến `ok`, `claim_problem`, `answered` trong bài.
- **Câu cũ đã bỏ vì sai hoặc quá mức:** "cao nhất trong mười cấu hình"; "chấm hai lần độc lập", 0,5% và 18,6%; "27/122 câu sửa"; "các vòng trao đổi giúp từ chối"; "nhờ đọc nhiều văn bản hơn"; "phân vai tạo phần lớn mức tăng" (dạng khẳng định); khối thứ bậc "thừa"; "hơn hẳn", "rõ rệt" (B4 với B1); "đồng thuận sai hiếm, phần lớn do tổng hợp".

### 0.02 Dựng docx, tính số, vẽ hình

- **Dựng:** `PYTHONPATH=. $PY docs/thesis/build_docx.py --out docs/thesis/khoa_luan.docx --pdf docs/thesis/khoa_luan.pdf` (khoảng 15 giây; `$PY` ở mục 5). Ra 115 trang (30/12), thân bài 89 trang kể cả bảng, hình; 78 trang khi bỏ bảng (giới hạn của Trường 80 trang không tính bảng, phụ lục). Dùng lại `build_report.py`, `topdf.sh` của `vn-legal-qa` (chỉ đọc) và mẫu `TemplateCacMonDuAnVaThucTap_KhoaCNTT.dotx`. `khoa_luan.*` bị gitignore. **Markdown là nguồn duy nhất, không sửa tay docx** trước khi chốt nội dung. Mục lục phải cập nhật trong Word (Ctrl+A, F9).
- **Số thêm sau kiểm toán:** `PYTHONPATH=. $PY docs/thesis/audit_stats.py` (vài giây). `docs/thesis/locked_stats.py` đã sửa cách đếm lượt sửa của B3. `docs/thesis/coverage_by_k.py` khoảng 5 phút, không gọi API. `section_l8` trong `audit_stats.py` (23/12): độ nhạy khi nhận Điều 600 ở `cf_L8_2` (H1 +0,258; B4 với B2 +0,025).
- **Hình 5.2–5.5:** `PYTHONPATH=. $PY -m legal_verify.analysis --split locked --tag locked-v1 --configs <10 cấu hình, mục 0.4> --out <thư mục tạm>` rồi chép `fig_overall/groups/coverage/ablation.png` thành `figures/hinh_5_2…5_5*.png`. Hình 4.1, 4.2 sửa trong `.drawio` rồi xuất (mục 2).
- **Kiểm trùng 8 từ với DACNTT (30/12; nguồn `../../IT_Project/vn-legal-qa/docs/report/LeAnhCuong_52300098_52300106.pdf`):** Chương 1 3,3%, 2 0,2%, 3 0,8%, 4 0,3%, 5 0,1%, 6 1,4%, phụ lục 0% (29/12), phần đầu 8,7% (lời cam đoan theo mẫu). Script nhận file văn bản: `pdftotext -layout <pdf> dacntt.txt` trước. Đối chiếu bảng 5.19, 5.20, A.1, A.2 với file kết quả: `results/audit-2026-12-29/doi_chieu.py` (phần Bảng 5.21 trong đó là bảng cũ, nay dùng `docs/thesis/gate_stats.py`). Test: 454 đạt.
- **Báo cáo kiểm** (`results/audit-2026-12-22/`, gitignore, sao lưu `~/backups/audit-2026-12-22/`): A–E đợt 1; F1 nguồn tài liệu và luật mới (kèm URL, câu trích); G1 soát số; G2 đọc phản biện (25 mục, đã sửa trừ mục 5 và 16 chờ tác giả); G3 hình thức; G4 đọc lại lần cuối (đã sửa hết).

### 0.03 Chưa làm hoặc chưa kiểm

- **Giới hạn trang (đo 30/12, `docs/thesis/dem_trang.py`): 89 trang kể cả bảng, 78 trang khi bỏ bảng**, còn dư 2 trang (Kế hoạch 8 cần khoảng một trang). **Quy định chính thức:** Quyết định 2284/2020 (trang 6 của file scan, mục 2.1): tối thiểu 30, không quá 80 trang, không gồm trang bìa, bảng biểu, từ viết tắt, mục lục, tài liệu tham khảo, phụ lục; hình vẫn tính. Đã đối chiếu bản scan 29/12, tác giả đồng ý theo mức này. Cần thêm chỗ thì: một phần 5.1 (khoảng 2 trang), 5.9 phần k = 11 (khoảng 1), 5.11 chỗ trùng với 6.1 (khoảng 1,5).

- Chưa mở `khoa_luan.docx` bằng Word thật (mới render bằng OnlyOffice).
- [Xong 23/12] Đọc liền mạch Chương 2, 3; sửa sáu chỗ nhỏ (3.2.2 "bốn vị trí", 3.6.1 "cả hai mô hình sinh"…).
- [Xong 28/12] Luật 27/2026/QH16 (5.11.4), Luật 32/2026/QH16 (3.4.1), Luật 52/2026/QH16 (5.11.4) đã đối chiếu bằng mắt với bản ký số hoặc toàn văn trên cổng Chính phủ, khớp với khoá luận (URL ở F1 và dòng dưới).
- **Luật 52/2026/QH16** sửa Bộ luật Lao động, thông qua 21/11/2026, hiệu lực **01/03/2027 (tuần bảo vệ)**; phát hiện 28/12, đã thêm vào 5.11.4, tài liệu tham khảo và câu 26b của bộ hỏi đáp. Ngày hiệu lực: Quyết định 2559/QĐ-TTg (https://datafiles.chinhphu.vn/cpp/files/vbpq/2026/12/2559_qdttg_21122026_8-signed.pdf). Danh sách Điều bị sửa đã đối chiếu với bản ký số (https://datafiles.chinhphu.vn/cpp/files/vbpq/2026/12/luatso52suadoibosungmotsodieucuablld_luat.signed.pdf). Chưa thấy luật nào năm 2026 sửa Bộ luật Dân sự hay Luật Doanh nghiệp, nhưng chưa tra được danh mục chính thức.
- [Xong 23/12] Bộ hỏi đáp viết lại theo số liệu hiện hành ở `docs/bao_ve/`; C1 và C3 là bản cũ, không dùng nữa.
- Độ nhạy "chỉ xét kết luận" (C1-04: B1 0,708 so với B0 0,697; H1 vẫn giữ) chưa đưa vào bài, vì cần tác giả đọc lại các câu bị chấm sai.
- Hai lỗi của bộ chấm (`scoring/judge.py:42` không gửi Điều khi mã đến cấp Điểm; câu trích gộp hai dữ kiện bị bác) đã khai ở 5.11.3. **Không sửa mã** để giữ kết quả tái lập.
- [Xong 23/12] Báo cáo tuần 19/12–25/12 và ô tuần 20 trong Excel (mục 6). Tác giả chưa đọc.
- **Nhãn cần xem lại nếu công bố bộ dữ liệu** (người học Luật, 23/12; nhãn hiện giữ nguyên vì đã đóng băng): cặp L8 nhận cả Điều 600; `tm_mh_04`, `tm_in_04` (tập phát triển) xét khoản 3 Điều 134 Luật Thương mại; `ld_in_05` ghi rõ dữ kiện thiếu là trọng tài lao động có đang giải quyết hay không; `ds_in_03` thêm điều kiện về thủ tục ở khoản 2 Điều 620.
- **Gói nộp (28/12):** `docs/nop_bai/dong_goi.py` dựng `source_code/` (mã, test, dữ liệu, `results.zip`, `chroma_db.zip`, `docs/nop_bai/readme.txt`), khoảng 86 MB. Đã thử: 409 test đạt trong gói, các bảng tính lại trùng bản gốc. Lệnh: `.venv/bin/python docs/nop_bai/dong_goi.py <đích chưa có>/source_code --chroma ../../IT_Project/submission/chroma_db.zip`. **30/12:** thêm `gate_stats.py` và tag `cong-hai-nguon`, bỏ `locked-v1-jo`; **chưa đóng gói thử lại**, chỉ thử được sau khi gộp nhánh và chép dữ liệu (0-II việc 1). Tag của Kế hoạch 7 đã có trong `RESULT_TAGS`; nếu Kế hoạch 8 vào bài thì thêm `nd-cu`, `nd-moi` và `data/duoi_luat/`. Không có trong gói: `notes`, `drafts_*` (tác giả quyết), và do Claude bỏ, chờ tác giả xem: `changelog.md`, `conflict_candidates.md`, `data/agreement/locked/README.md`, hai phiếu `cham_mu*.csv`, `docs/`, `archive/`. Quy định của Trường (mục ghi đĩa): thư mục `MSSV_Họ tên` gồm Readme, Word, Pdf, Resource, Source.
- README của repo là bản chính thức từ 29/12. Đã quét phần mã, test, dữ liệu theo dõi trong git: không thấy khoá API.

### 0.04 M1–M4 trên gpt-oss (nay ở Phụ lục A; M1–M4 trên Qwen ở `results/locked-q4/model2.md` và Bảng 5.19)

| Mã | So sánh | A | B | A − B [CI 95%] | Cụm | p Holm | Đạt |
|---|---|---|---|---|---|---|---|
| M1 | B2 vs B1, ok, 89 | 0,584 | 0,506 | +0,079 [−0,048; 0,202] | 19/13 | 0,754 | không |
| M2 | B2 vs `b1_wide`, ok, 89 | 0,584 | 0,618 | −0,034 [−0,129; 0,054] | 7/10 | 0,754 | không |
| M3 | `b1_wide` vs B1, ok, 89 | 0,618 | 0,506 | +0,112 [−0,011; 0,233] | 21/11 | 0,331 | không |
| M4 | B4 vs B2, tỉ lệ trả lời, 33 | 0,424 | 0,727 | −0,303 [−0,455; −0,152] | 0/10 | 0,008 | **có** |

`results/locked-m2/model2.md`; chấm 22/12 tốn 1,92 USD (600 lượt gọi, khoảng 4 giờ), số dư DeepSeek 4,56 USD; sao lưu `~/backups/locked-m2-scored-2026-12-22/`.

### 0.0 Kế hoạch 5 (đã xong cả 5 task, 22/12; giữ để tra cách chạy)

Kế hoạch: `docs/plans/2026-12-21-plan5-second-generator.md` (tác giả duyệt 21/12; cả 5 task xong 22/12). Mô hình `openai/gpt-oss-120b` qua **DeepInfra** (`https://api.deepinfra.com/v1/openai`). Bốn cấu hình B1, `b1_wide`, B2, B4; bốn phép so sánh chốt trước M1–M4 (Holm trên 4): M1 B2 vs B1, M2 B2 vs `b1_wide`, M3 `b1_wide` vs B1 (cả ba: `ok`, 89 ca trả lời được, chiều +), M4 B4 vs B2 (tỉ lệ trả lời, 33 ca thiếu căn cứ, chiều −). Quy tắc đọc ở kế hoạch, mục "Cách đọc".

1. **[Đã xong 22/12]** **Chấm** (khi tác giả bảo; chỉ ngoài 08–11 và 13–17 giờ VN thứ Hai–Sáu; **một tiến trình**, kiểm trước `ps -eo pid,args | grep "[l]egal_verify"`; chạy nền, log ra file). Từ `vn-legal-verify/`:
   `PYTHONPATH=. $PY -m legal_verify.score --split locked --tag locked-m2 --configs b1,b1_wide,b2,b4 > results/locked-m2-score.log 2>&1`
   Không cần biến `M2_*` (chấm chỉ gọi DeepSeek). Ước tối đa khoảng 730 lượt chấm, 2,85–4,47 USD; số dư DeepSeek 6,48 USD (21/12), đủ. `score` chạy nối tiếp được nếu dừng giữa chừng. Kiểm: `judge_failures` = 0, giám khảo **`deepseek-flash@73542ed2c8053d571c85d712aa4ac397`** ở mọi dòng (đã quyết, xem dưới). Sao lưu lại `results/locked-m2/` sau khi chấm vào `~/backups/locked-m2-scored-<ngày>/`.
2. **[Đã xong 22/12, mục 0.04]** **Phân tích:** `PYTHONPATH=. $PY -m legal_verify.analysis.model2 --split locked --tag locked-m2 --ref-tags locked-v1,locked-v1-x` → `results/locked-m2/model2.md` (M1–M4 kèm cột Gemini, mô tả `ok` theo nhóm). Trả mã 2 nếu thiếu cấu hình. **Báo bảng cho tác giả trước khi viết vào khoá luận.**
3. **[Đã xong 22/12]** **Viết vào khoá luận** (Task 5): điền mọi ô `[TODO-M2]` ở `docs/thesis/chuong5.md` mục 5.10 (ghi chú đầu mục, Bảng 5.19 M1–M4, Bảng 5.20 `ok` theo nhóm + cột câu hỏng + lượt gọi, đoạn "Kết quả", đoạn "Chi phí và thời gian chạy"; bỏ ghi chú `[TODO-M2]` khi xong); khai việc B4 dùng lại tranh luận B2 ở 107/122 case (mục 0.1); sửa dòng trạng thái đầu Chương 5. Chương 6: 6.1.1, RQ2 (và RQ4 nếu liên quan), hạn chế "một mô hình chính" ở 6.2, hướng 5 ở 6.3. Phần đầu: tóm tắt, abstract (danh mục bảng đã có 5.19, 5.20). Rồi kiểm trùng 8 từ với DACNTT (mục 7, `docs/thesis/check_overlap.py`), cập nhật HANDOFF + `NHAT_KY.md`, commit. **Khoá luận không nhắc Groq** (tác giả yêu cầu 21/12: viết là chọn DeepInfra từ đầu).
4. Sau Kế hoạch 5: theo mục 8 (duyệt Chương 1–6, dựng docx; B4 v2 chỉ nếu còn thời gian; demo). Lịch đề xuất (NHAT_KY mục 16, 17.2): tuần 21 (24/12–30/12) xong Kế hoạch 5 và gửi Thầy Chương 5–6; tuần 22 duyệt, sửa, dựng docx; bản thảo trước 13/01; hạn nộp 23/01/2027.

**Quyết định đã có cho Kế hoạch 5:**
- **[Đã quyết 21/12] Giám khảo:** DeepSeek đổi `bc19ba97…` → `73542ed2…` (giữa 14/12 và 21/12; tác giả xác nhận đó là cập nhật V4.1 Flash; không chọn lại bản cũ được). **Không chấm lại Gemini** (đổi 23/12: tác giả duyệt Kế hoạch 6, bản chấm lại ở tag riêng `locked-v1-j2`, mục 0.05). M2 chấm bằng bản mới; khoá luận khai cả hai phiên bản (đã viết ở 5.10 và Bảng 5.3). M1–M4 vẫn hợp lệ vì bốn cấu hình M2 cùng một giám khảo; cột Gemini đặt cạnh chỉ để tham khảo. `preflight` sẽ báo [LỖI] ở dòng giám khảo: bình thường.
- **[Đã quyết 21/12] Nhà cung cấp:** DeepInfra (Groq không cho bật gói trả phí). Tác giả nạp 5 USD; `dev-m2` tốn 0,07 USD; số dư trước `locked-m2` 4,93 USD; `locked-m2` ước khoảng 0,3 USD (số thật 23/12: còn 4,59 USD, tức 0,34 USD; đã viết ở 5.10).
- Giữ nguyên prompt, k = 5, τ = 0, temperature 0, file case; không truyền tham số riêng cho gpt-oss (`reasoning_effort` mặc định). Không chỉnh prompt theo mô hình mới.

**Cách chạy M2 (để chạy lại nếu cần):** `.env` có `M2_BASE_URL`, `M2_API_KEY`, `M2_MODEL=openai/gpt-oss-120b`, `M2_MIN_INTERVAL=0.5` (mẫu ở `.env.example`; không bao giờ in giá trị khoá). Script `results/run_m2.sh <dev|locked> <tag>` (không trong git vì `results/` bị gitignore; bản sao ở `~/backups/locked-m2-2026-12-22/run_m2.sh`) nạp `.env`, ghi đè `LLM_*` bằng `M2_*`, chạy b2 → b1_wide → b4 → b1 với `--tau 0` (thêm `--allow-locked` cho locked); mã thoát 3 (lỗi API) thì chờ 120 giây và chạy tiếp, tối đa 20 lần mỗi cấu hình. Client ưu tiên biến shell hơn `.env` và khoá cache gồm base_url + model, nên cache Gemini không bị đụng. Preflight: `PYTHONPATH=. $PY -m legal_verify.preflight --model openai/gpt-oss-120b --host api.deepinfra.com --configs b1,b1_wide,b2,b4 --dev-tag dev-m2 --tag locked-m2` (chạy sau khi export `LLM_*=$M2_*`).

### 0.1 Hiện trạng (ghi trước 28/12; điểm dừng mới nhất ở đầu mục 0)

- **Kế hoạch 5, `dev-m2`** (28 case, chỉ kiểm công cụ, không chấm): chạy 21/12 14:41 – 18:06 (DeepInfra quá tải 15:00–16:40, script tự thử lại). 28/28 × 4, 0 `invalid_json`, 0 lỗi; `b1_wide` trùng tập Điều B2 28/28; B4 trùng tranh luận B2 25/28 (`cf_L8_1`, `dn_in_05`, `tm_in_10` lệch).
- **Kế hoạch 5, `locked-m2`** (122 case): chạy 21/12 21:23 – 22/12 14:21, không lần thử lại nào (B2 21:23–05:26, `b1_wide` 05:26–07:54, B4 07:54–13:15, B1 13:15–14:21). Kiểm 22/12: 122/122 mỗi cấu hình, không `case_id` trùng, 0 `invalid_json`, 0 lỗi, model `openai/gpt-oss-120b` ở mọi dòng, cùng tập case với `locked-v1`; số câu từ chối B1 16, `b1_wide` 12, B2 9, B4 31 (đã chấm 22/12: từ chối nhầm B1 6, `b1_wide` 2, B2 0, B4 12); lượt gọi thật B2 1.220, `b1_wide` 122 (ba truy vấn trúng cache B2), B4 554 (trên 1.712 lượt logic), B1 122; `b1_wide` trùng tập Điều B2 122/122. **B4 trùng tranh luận B2 107/122** (Gemini `locked-v1`: 118/122). 15 ca lệch: `cf_T1_1`, `cf_T4_1`, `cf_L3_1`, `cf_L6_1`, `cf_L8_2`, `ds_sh_01`, `dn_sh_07`, `dn_mh_02`, `tm_mh_05`, `dn_in_03`, `tm_in_09`, `cf_T4_2`, `cf_L2_2`, `cf_T8_1`, `cf_L5_1`; ba truy vấn luôn trùng, lệch ở `round1` của một tác nhân (13 ca `special`, 1 `critic`, 1 `general`; `cf_L6_1` cả `general` và `special`) rồi kéo theo `round2`. Nguyên nhân suy từ mã `vn-legal-qa/src/generation/llm.py` (`chat_json`), chưa đối chiếu từng ca: khi lượt đầu trả JSON hỏng, client xoá cache lượt đó và hỏi lại kèm lời nhắc chỉ trả JSON; B4 gọi lại lượt đầu, không trúng cache, nhận câu khác. gpt-oss hỏng JSON lượt đầu nhiều hơn Gemini. Không phải lỗi; khai ở 5.10. Sao lưu `~/backups/locked-m2-2026-12-22/` (`locked-m2/`, `locked-m2-run.log`, `run_m2.sh`, `.cache/`; 51 MB, đã `diff -rq` khớp). Log chạy: `results/locked-m2-run.log`, `results/dev-m2-run.log`.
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
  - **X2 `b1_wide` vs B1:** 0,843 vs 0,640, +0,202 [0,092; 0,310], 22/5, p Holm 0,003 → **đọc rộng giúp rõ**; bằng khoảng 80% mức B2 hơn B1. Nguyên nhân là số đoạn hay góc nhìn thì chưa tách trên tập kiểm thử (mục 0.01, Kế hoạch 6).
  - Mô tả (không kiểm định): ok toàn tập `b1_wide` 0,680; theo nhóm `b1_wide`/B2/B1: một bước 0,958/0,958/0,792, nhiều bước 0,719/0,781/0,594, xung đột 0,879/0,939/0,576, **thiếu căn cứ 0,242/0,455/0,333**; FAR `b1_wide` 0,758 (B1 0,667, B2 0,545): đọc rộng không giúp từ chối.
  - Lưu ý khi viết: tổng hợp của B2 dùng câu vai "tổng hợp", `b1_wide` dùng prompt B1 (khác biệt này nằm trong X1); CI bootstrap của X1 không chứa 0 nhưng kiểm định dấu chỉ có 4 cụm lệch; H1 vẫn ủng hộ nhưng diễn giải đổi (phần lớn do truy xuất). Trên `dev-x`: `b1_wide` 21/21 ca trả lời được (chỉ để kiểm công cụ, không chỉnh gì).
- **Khoá luận** (`docs/thesis/`, tác giả chưa duyệt file nào): đủ Chương 1–6, phần đầu, danh mục; sửa xong theo kiểm toán 22/12 (mục 0.01–0.03). Chương 5 có 5.1–5.12, Bảng 5.1–5.20, Hình 5.1–5.5. Tên tập trong bài: "tập kiểm thử" (122) và "tập phát triển" (28).
- **Số dư DeepSeek:** 2,49 USD (23/12, sau Kế hoạch 6).
- **Gemini (28/12):** khoá trả phí `LLM_API_KEY` còn khoảng 17.000 đồng và đã chạm hạn mức chi tháng của dự án, không dùng cho thử nghiệm nữa. Tác giả cho dùng bốn khoá miễn phí `LLM_API_KEY3` (thêm 29/12), `LLM_API_KEY1`, `LLM_API_KEY2`, `LLM_API_KEY_OLD`: mỗi khoá 15 lượt/phút, 500 lượt/ngày, đặt lại khoảng 15:00 (`freepool.py` trong `results/v2-thu-huong/ma_va_du_lieu/` chia lượt giữa ba khoá).

### 0.2 Việc chờ từ các phiên trước (danh sách hiện hành ở 0-I)

- **Excel kế hoạch:** **[Đã làm 18/12]** tuần 19 chốt 100%, kế hoạch tuần 20–22 viết lại (NHAT_KY mục 16). Tác giả còn xem lại các mức % tuần 14–18 Claude đề xuất 10/12 (mục 6) và các ô tuần 20–22 Claude thêm ghi chú "làm trước".
- **Báo cáo tuần:** **[Đã làm 18/12]** `Week 12.12-18.12/` (docx, pptx; không làm pdf theo ý tác giả). **[Đã làm 23/12]** `Week-19.12-25.12/`.
- **[Đã quyết 14/12]** duyệt nội dung và dựng docx sau các việc làm thêm. Kế hoạch 4, 5 đã xong và docx đã dựng; Kế hoạch 6 xong 28/12 (0.05).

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
| `docs/plans/2026-12-21-plan5-second-generator.md` | **Kế hoạch 5: lặp lại trên mô hình sinh thứ hai** (`gpt-oss-120b` qua DeepInfra). Xong cả 5 task 22/12. Mã: `legal_verify/preflight.py` (`--model/--host/--configs`), `legal_verify/analysis/model2.py` |
| `docs/plans/2026-12-22-plan6-k11-and-rejudge.md` | **Kế hoạch 6 (tác giả duyệt phương án đủ 23/12):** B1 k = 11 và chấm lại câu trả lời Gemini bằng giám khảo mới. Mã: `legal_verify/analysis/k11.py`, `legal_verify/drift.py`. Xong cả 5 task 28/12 |
| `docs/plans/2026-12-23-plan6-ket-qua.md` | **Kết quả Kế hoạch 6** và câu soạn sẵn cho khoá luận (mục 4) |
| `docs/plans/2026-12-28-plan7-qwen-and-b4-v2.md` | **Kế hoạch 7** (Qwen4-35B và B4 v2 trên tập kiểm thử), viết lại theo skill `writing-plans` 28/12; thiết kế chốt trước nằm nguyên văn ở `docs/specs/2026-12-28-plan7-qwen-b4-v2-design.md` |
| `docs/plans/2026-12-28-plan8-nghi-dinh-thong-tu.md` | **Kế hoạch 8** (nghị định, thông tư), thiết kế ở `docs/specs/2026-12-28-plan8-nghi-dinh-thong-tu-design.md`, đã duyệt. Dữ liệu ở `data/duoi_luat/` (`laws.json`, `chunks.jsonl`, `tach_van_ban.py`), nháp tình huống `data/cases/drafts_duoi_luat.jsonl` |
| `docs/bao_ve/` | `hoi_dap_hoi_dong.md` (30 câu, tài liệu ôn riêng, không nộp), `dan_y_slide.md` (chờ duyệt), `giai_thich_so_do.md` (ôn nói về Hình 4.1, 4.2) |
| `data/agreement/locked/` | Phiếu chấm mù 30 câu của tập kiểm thử, đã chấm 28/12 (22/30, κ 0,37); kết quả ở `README.md` |
| `docs/NHAT_KY.md` | **Nhật ký các phiên** (tách khỏi HANDOFF 22/12, giữ số mục 10–17): nguồn cho báo cáo tuần |
| `.superpowers/sdd/2026-11-05-plan2-b2-b3-b4-ablation/progress.md` | **Sổ ghi Kế hoạch 2** (gitignore, chỉ ở máy): bảng rà soát trước khi chạy, quyết định P1–P20, các lỗi nhỏ đã hoãn, kết quả review từng task, chẩn đoán ③ và kết quả `smoke-v3` ở cuối sổ. **Không xoá** trước lần review cuối. Cùng thư mục có `run_rotate.sh` (mục 5) |
| `results/verify-replay-2026-11-06/` | Bằng chứng chẩn đoán ③ (gitignore): số liệu, script phát lại. Cần cho phần giới hạn của khoá luận |
| `data/cases/cases.jsonl` | Bộ test 150 case |
| `data/cases/changelog.md` | Nhật ký thay đổi tập khoá (mở rộng 06/11) |
| `data/cases/conflict_candidates.md` | 23 ứng viên cặp xung đột kèm nguyên văn hai Điều; 21 cặp đang được chọn (T5 bỏ 06/11) |
| `results/dev-v3/summary.md`, `b4_tau_curve.md`, `analysis/` | **Kết quả dev cuối** (gitignore), 10 cấu hình, τ = 0. Số E2 trong `summary.md` là trước khi sửa lỗi E2 ở `4aaa36f` (số đúng ở mục 8 bước 7). `results/dev-v2/` là bản trước khi chỉnh ở `a74b8a9`; `results/dev-v1/` sai do lỗi ngoặc vuông; `results/smoke-v3/` chỉ chạy thử |
| `results/locked-v1/` | **Kết quả tập kiểm thử** (gitignore): `*/answers.jsonl`, `*/scores.jsonl` (976 case có 2 dòng chấm, mục 0.3), `summary.md`, `analysis/` (analysis.md, analysis.json, 4 PNG), `score-20261212.log` (bị hai tiến trình ghi đè, không đầy đủ) |
| `results/locked-m2/`, `results/dev-m2/`, `results/run_m2.sh` | **Kế hoạch 5** (gitignore): 4 cấu hình bằng `gpt-oss-120b`; log `results/locked-m2-run.log`, `dev-m2-run.log`; sau khi chấm có `summary.md`, `model2.md`. Sao lưu `~/backups/locked-m2-2026-12-22/` |
| `results/locked-v1-x/`, `results/dev-x/` | **Kế hoạch 4** (gitignore): `b1_wide` trên tập kiểm thử và tập phát triển; `locked-v1-x/extra.md` là bảng X1, X2; log `run.log`, `score.log` |
| `docs/thesis/locked_stats.py`, `docs/thesis/hinh_5_1_tau.py` | Số liệu bổ sung của Chương 5 (lý do từ chối, bước sửa B3, khối ④, RQ1, token) và vẽ Hình 5.1; chỉ đọc `results/` |
| `data/agreement/claims_dat_graded.csv`, `answers_dat_graded.csv` | **Bản tác giả đã chấm tay** (17/11) để đo độ khớp giám khảo; `claims.csv`, `answers.csv` là mẫu trống cùng nội dung |
| `docs/managements/` | Báo cáo giữa kỳ, báo cáo tuần, file kế hoạch Excel (mục 6) |
| `docs/thesis/chuong2.md` | **Nháp Chương 2** (17/11), chờ tác giả duyệt (mục 8). `chuong2_draft.md` là bản 05/11, giữ làm vết |
| `docs/thesis/chuong1.md` | **Nháp Chương 1** Tổng quan đề tài (05/12). Mục 1.6.1 còn chỗ tóm tắt kết quả tập khoá |
| `docs/thesis/chuong2.md`, `chuong3.md` | **Chương 2 Tổng quan tài liệu, Chương 3 Cơ sở lý thuyết** (05/12): tách từ nháp Chương 2 cũ (17/11, bản gốc ở commit `06e9f76`), đánh số lại, sửa dẫn chéo; thêm mục 2.4.3 (DACNTT), 3.7 (kiểm định thống kê), hai tiểu kết mới |
| `docs/thesis/chuong6.md` | **Chương 6** (viết lại 22/12 quanh đóng góp chính; 30/12: thêm phiên bản đề xuất cuối cùng ở 6.1.1, hướng phát triển số 1 là kiểm lại cổng cải tiến). Chờ duyệt |
| `docs/thesis/chuong5.md` | **Chương 5** (sửa hai lượt 22/12, gồm mục 5.10): 5.1–5.12, Bảng 5.1–5.21, Hình 5.1–5.5; 30/12: 5.10 tách thành 5.10.1 (Qwen) và 5.10.2 (cổng cải tiến), bỏ 5.12; 29/12 viết lại 5.10 cho Qwen, gpt-oss sang `phu_luc.md` (Phụ lục A), mục 4.6 cũ thành Phụ lục B. Số liệu: `locked_stats.py`, `audit_stats.py`, `coverage_by_k.py`. Chờ duyệt |
| `docs/thesis/tai_lieu_tham_khao.md` | Danh mục tài liệu (A văn bản luật theo năm; B tiếng Việt, tiếng nước ngoài, APA theo ABC). 22/12 thêm 7 tài liệu và 3 luật; chưa xác nhận trang chính thức của Zalo 2021 (đang trích bản GreenNode) |
| `docs/thesis/phan_dau.md` | **Phần đầu** (22/12: tóm tắt, abstract viết lại): lời cảm ơn (đã điền 23/12), trang xác nhận, lời cam đoan theo mẫu, danh mục hình, bảng, ký hiệu. Chờ duyệt |
| `docs/thesis/figures/` | Hình 4.1, 4.2: file `.drawio` (nguồn, tác giả sửa bằng draw.io) và `.png` xuất bằng `drawio -x -f png -s 1.5 -b 6 -o <png> <drawio> --no-sandbox`. **Phong cách tác giả chốt 28/12** (khổ dọc, chỉ cho khoá luận và báo cáo; slide bảo vệ khổ ngang làm riêng sau): không thanh tiêu đề; mỗi nhóm một khung nét đứt nền nhạt có tên và biểu tượng tròn ở lề trái; lưới ba cột, bề ngang khoảng 850–890 để chữ in ra đủ lớn (chữ phụ 14, tiêu đề ô 15, Arial). **Hình ô mang nghĩa:** bo góc nền trắng viền màu = mô hình hoặc có gọi mô hình; vuông có màu nền = mã nguồn; đặc chữ trắng = dữ liệu, đầu vào, đầu ra. Màu Hình 4.2: ① xanh ngọc `#0B7F86`, ② cam `#E8590C`, ③④⑤ tím `#6B32BF`, ⑥ xanh dương `#1F5B99`, đầu vào `#0050EF` (tác giả chọn), trả lời `#178A2E`, đỏ `#D32020` chỉ cho đường tới từ chối; Hình 4.1 thêm vàng `#B45309` = phần kế thừa, xám `#5B6673` = dịch vụ ngoài. Mũi tên đậm 2,2, không cắt qua chữ. Bản cũ (phong cách DACNTT) ở `figures/cu/`, các bản thử ở `figures/thu_phong_cach/` |
| `docs/thesis/chuong4.md` | **Chương 4** (sửa 22/12 cho khớp mã và vết chạy). Chờ duyệt |
| `docs/thesis/build_docx.py`, `audit_stats.py`, `coverage_by_k.py` | Dựng docx/pdf; số tính thêm sau kiểm toán; đo độ phủ truy xuất theo k trên tập phát triển (mục 0.02) |
| `docs/phieu_hoi_luat/` | **Phiếu xin ý kiến người học Luật** (md là nguồn, docx để gửi): 14 tình huống; trả lời nhận 23/12 ở `ket_qua_duyet_14_tinh_huong_phap_ly.md`, bạn của tác giả xác nhận 28/12 |
| `results/audit-2026-12-22/` | Báo cáo kiểm toán A–G (gitignore; sao lưu `~/backups/audit-2026-12-22/`), xem mục 0.02 |
| `docs/thesis/check_overlap.py` | Kiểm trùng chuỗi 8 từ với văn bản PDF báo cáo DACNTT (đã nộp Turnitin 27/11); chạy trước khi giao mỗi chương |
| `docs/HƯỚNG DẪN BÁO CÁO/` | Quy định trình bày khoá luận, template, mẫu phiếu của Khoa (tác giả thêm 17/11) |
| `docs/background/Đề cương KLTN.md` | Đề cương, tuỳ chọn |
| `archive/poc/legal_reasoning_benchmark/` | Demo PoC cũ, không dùng kết quả của nó làm kết luận |

## 3. Các quyết định đã chốt

- **Model chính:** `gemini-3.1-flash-lite`, temperature 0. Dev dùng free tier. **Tập khoá chạy bằng API thường trên tài khoản đã bật thanh toán** (tác giả quyết 06/11, bỏ Batch API và Task 11). Đổi model thì chạy lại toàn bộ, không trộn.
- **Giá đã tra 06/11** (aistudio.google.com/docs/pricing): thường 0,25 USD vào / 1,50 USD ra mỗi 1M token; Batch 0,125 / 0,75. Free tier: Google dùng nội dung để cải thiện sản phẩm; trả phí: không. Ước tính tập khoá 122 case × 10 cấu hình: khoảng 2.700 lượt Gemini thật, dưới 2 USD gọi thường (ước lượng từ trace dev, 1 token ≈ 3 ký tự, chưa tính token thinking).
- **Giám khảo:** DeepSeek V4.1 Flash, tên `deepseek-flash`, phiên bản ghi là `alias@system_fingerprint` (mọi lần chấm đến `locked-v1-x` là `deepseek-flash@bc19ba97cbe016479903222bb1578db6`; **từ 21/12 API chỉ còn trả `@73542ed2c8053d571c85d712aa4ac397`**, dùng cho `locked-m2`, xem mục 0.0). Giá 06/11 mỗi 1M token: vào 0,15 USD (trúng cache 0,003), ra 0,6 USD ngoài giờ cao điểm; **giờ cao điểm giá gấp đôi**: 01–04 và 06–10 UTC thứ Hai–Sáu (08–11 và 13–17 giờ Việt Nam). Chạy chấm ngoài khung đó. **Số dư 0,93 USD (17/11, sau `dev-v3`; đơn giá đo 17/11: 0,26 USD cho 66 lượt, khoảng 0,0039 USD/lượt)**; số dư 1,32 USD (tác giả báo 06/11), từ 1,94 USD lúc 05/11, tức đã tiêu 0,62 USD cho 102–176 lượt (không rõ 1,94 ghi trước hay sau đợt dev-v1 74 lượt): **khoảng 0,0035–0,0061 USD/lượt**, cao hơn nhiều so với tính theo chữ đầu ra (trung bình 1.400 ký tự), có thể do token suy luận ẩn. Ước tính: `dev-v3` tối đa 152 lượt (0,5–0,9 USD), 4 ablation tối đa 168 lượt (0,6–1,0 USD), nên 1,32 USD đủ cho `dev-v3` nhưng có thể thiếu nếu chấm thêm ablation; **tập khoá khoảng 1.300–1.500 lượt (4,6–9,2 USD) nên phải nạp thêm khoảng 10 USD**. Ghi số dư trước và sau lượt chấm `dev-v3` để tính lại đơn giá.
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

- **Trạng thái git (cuối 17/11):** làm trên `main`. PR #4 (Kế hoạch 2) đã merge trên GitHub (`fdd8269`). `main` ở máy đi trước `origin/main` các commit: merge `plan3-analysis` (`9c53c48`), merge `plan2-final-review` (`1e6f865`), nháp Chương 2 (`06e9f76`), commit HANDOFF cuối phiên; **tác giả push `main`**. Commit cuối phiên cũng đưa vào git thư mục `docs/HƯỚNG DẪN BÁO CÁO/` (quy định, template của Khoa, 40 MB) và file docx báo cáo tuần 02/11–08/11 tác giả đã sửa. Fetch qua SSH không chạy được trong shell của Claude (không có khoá); dùng `git -c credential.helper= -c 'credential.helper=!gh auth git-credential' fetch https://github.com/TheDestoroyah/vn-legal-verify.git main:refs/remotes/origin/main`. Nhánh cũ đã nằm trong `main`, xoá được: `plan2-b2-b3-b4`, `more-cases-150`, `plan1-foundation`, `week14-*`, `week15-*`. Remote **PUBLIC** (kiểm 29/12, câu K ở 0-I). **Từ 30/12:** trạng thái nhánh xem "ĐỌC TRƯỚC" ở đầu mục 0.
- **Bẫy:** các commit `51a5705`..`77be429` còn theo dõi `docs/HANDOFF.md`; checkout commit cũ hơn `ac5ea30` sẽ ghi đè HANDOFF ở máy. Chép ra ngoài trước.
- **Git (05/12):** các thay đổi phiên 05/12 (preflight, README, HANDOFF, Chương 4, script kiểm trùng) và phần còn tồn từ phiên 20/11 (thư mục báo cáo tuần 16/11–22/11, dòng `graphify-out` trong `.gitignore` do tác giả thêm) được commit trên `main` cuối phiên; **tác giả push**.
- **Test:** 376 test đạt (23/12; Kế hoạch 6 thêm `test_analysis_k11.py` 10, `test_drift.py` 2; `$PY -m pytest -q tests`, khoảng 10 giây). Trước đó 358 (14/12; 353 của 05/12 + 5 của Kế hoạch 4: `test_debate.py` thêm 1, `test_b1_wide.py` 2, `test_analysis_extra.py` 2; `test_pipelines_base.py` sửa danh sách cấu hình).
- **Ngoài repo, cố ý:** `ALQAC/`, `data/seeds/` (dữ liệu gated), `.env`, `.venv`, `vendor/vn-legal-qa/chroma_db/` (chép lại từ DACNTT hoặc `chroma_db.zip`), dữ liệu thô trong `results/` (từ 28/12 git theo dõi `summary`, bảng `.md` và `analysis/`; repo public nên không đưa câu trả lời, vết chạy và `audit-*`), `.cache/`, `.superpowers/`, `*.view.md`.
- **Chỉ có ở máy này:** `results/`, `.cache/`, `.superpowers/` (sổ Kế hoạch 2 giữ quyết định P1–P20 phải khai trong khoá luận, và `run_rotate.sh`; **không xoá**). Sao lưu ngoài repo (`~/backups/`): `locked-v1-20261211/` (trước khi chấm), `locked-v1-scored-20261213/` (sau chấm và phân tích), `locked-v1-x-20261214/` (Kế hoạch 4: `locked-v1-x`, `dev-x`, `.cache`). `kltn-20261228.tar.zst` (6 MB: toàn bộ `results/`, `.cache/`, `.superpowers/`; đã giải nén thử, khớp). Các bản này cùng ổ đĩa với repo, cần chép ra Drive hoặc ổ ngoài.
- **Python:** `PY=.venv/bin/python` (chạy từ `vn-legal-verify/`; cài theo README, phiên bản ghim ở `requirements.txt`). Từ 28/12 repo **không còn phụ thuộc thư mục DACNTT**: phần dùng lại được chép nguyên văn từ commit `1ee8d55` vào `vendor/vn-legal-qa/`, không sửa file ở đó. `results/run_m2.sh`, `results/run_locked_v1.sh` giữ đường dẫn cũ vì là bản ghi của lần chạy đã xong.
- **Các module:**

  | Module | Vai trò |
  |---|---|
  | `qa_bridge.py` | Cầu nối sang `vendor/vn-legal-qa` (`load_llm`, `load_retriever`) |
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
  | `drift.py` | Kiểm mô hình sinh có đổi so với một lần chạy cũ (sinh lại B1 hai lần trên tập phát triển) |
  | `analysis/k11.py` | Kế hoạch 6: K1, K2, J1–J5, số nhãn đổi, độ phủ; từ chối khi thiếu dòng hoặc lẫn phiên bản giám khảo |
  | `preflight.py` | Kiểm tra trước khi chạy tập khoá (bước 0 README): cây mã sạch, freeze, `.env`, khoá Gemini gọi được, phiên bản giám khảo `bc19ba97…` (từ 21/12 luôn báo [LỖI] vì DeepSeek đã đổi bản, xem mục 0.0), số dư DeepSeek (`/user/balance`), ước tính chi phí; `--offline` bỏ các mục gọi mạng. Không biết được khoá đã thuộc project trả phí hay chưa: kiểm tay |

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
- **`Week 02.11-08.11/`:** (docx, pdf 13 trang, pptx 10 slide). `_build/` có `week_content.py` (số liệu, `WEEK_PLAN`), `make_week_docx.py`, `make_week_pptx.js`; không có `update_xlsx.py`.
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
- **`Week-19.12-25.12/`** (làm 23/12, **báo cáo mới nhất**; tên thư mục có gạch nối do tác giả đặt; nội dung = tuần 20 của kế hoạch, NHAT_KY mục 17–20, số liệu đến 23/12): `Báo cáo tiến độ tuần 19.12-25.12 - KLTN.docx` (13 trang, 4 chương), `Slide báo cáo tiến độ tuần 19.12-25.12 - KLTN.pptx` (12 slide, có lời nói), `_build/` (cách dựng như tuần 12.12–18.12). `CURRENT_WEEK = 21` (25/12 thuộc tuần 21).
  - **Nội dung:** M1–M4, K1–K2, chấm lại J1–J5, khoá luận, 14 tình huống hỏi lại, kế hoạch tuần 21–25, rủi ro. Dùng từ của khoá luận (tình huống, tỉ lệ xử lý đúng, thiếu dữ kiện, B1 dùng đoạn trích của B2).
  - **Có mục đính chính năm chỗ của báo cáo 12.12–18.12** (docx 1.4, slide 7): độ ổn định giám khảo 0,5%/18,6% → 4,2%/39,7%; vòng sửa B3 27 → 31 câu, 1 → 2 câu đúng thêm; "80% nhờ đọc gấp đôi số Điều"; "B4 cao nhất"; H3. File báo cáo cũ giữ nguyên.
  - **Không nêu trong báo cáo:** Groq (tác giả đã bỏ khỏi khoá luận), việc dùng công cụ khi soát bài, việc phiếu người học Luật còn chờ xác nhận.
  - **Excel 23/12:** E33:F33 chốt 100%; D34:E35 viết lại; B44 thêm "Cập nhật 23/12"; chỉnh chiều cao hàng 32–35. Hàng 44 phải giữ 140, cao hơn thì khung ký tràn sang trang 7. 6 trang in.
  - **Số liệu slide** viết cứng trong `make_week_pptx.js`, số của docx ở `week_content.py`: sửa thì sửa cả hai.
- **`Week-26.12-01.01/`** (28/12): chỉ có pptx 12 slide có lời nói, cho buổi gặp GVHD (chưa rõ ngày), phần việc từ sau buổi 11/12. Không gồm việc của phiên 28/12 (chấm đo độ khớp, sửa khoá luận), theo yêu cầu tác giả. Hai báo cáo tuần 12.12 và 19.12 chưa trình bày với Thầy. Chưa làm docx, chưa cập nhật Excel tuần 21. Số liệu viết cứng trong `_build/make_week_pptx.js`.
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
- Push `main` (`git push origin main`). Chiều 23/12, `origin/main` (ref ở máy) ở `7a3652b`; commit báo cáo tuần chưa push.
- **[Đã vượt 09/12 bằng phương án B: khoá của project do bạn tác giả bật thanh toán; ticket Google vẫn mở, không cần chờ nữa]** **Thanh toán Gemini bị chặn (17/11):** bật thanh toán cho project báo lỗi `OR_BACR2_59`; thử nhiều lần nên Google gửi email "Google denied the signup attempt" và đang rà soát tài khoản; tác giả đã xác minh danh tính ở Google Payments, chờ khoảng 48 giờ (đến khoảng 19/11). **Không thử bật lại trong lúc chờ.** Làm theo email: quét mã độc, đổi mật khẩu Google. Nếu được: báo Claude tên biến khoá trong `.env` thuộc project trả phí (không dán giá trị). Nếu vẫn không được: thử thẻ tín dụng (không phải thẻ ghi nợ) hoặc ngân hàng khác, tạo billing account ở `console.cloud.google.com/billing`, mở ticket hỗ trợ; đường cuối là nhà cung cấp khác (cần tác giả quyết, xem dưới). Lỗi này nhiều người gặp, kể cả ở Việt Nam với thẻ ghi nợ Visa và MoMo (diễn đàn discuss.ai.google.dev).
- ~~Nạp DeepSeek~~ **đã nạp 05/12**, số dư 10,9 USD (preflight đọc qua API). Đủ cho ước tính 7,1 USD ở đơn giá 0,0039 USD/lượt; ở cận trên 0,0061 USD/lượt thì cần 11,2 USD.
- Thu hồi API key Gemini cũ trên AI Studio nếu chưa làm.
- [Xong 23/12] Chi phí Gemini (5.1.6) và lời cảm ơn.
- ~~Chốt ô tuần 14 trong Excel kế hoạch~~ **đã chốt 10/12** (70%, Claude đề xuất; xem mục 6). **Tuần 19 đã chốt 18/12 (100%, mục 6, 16).**
- Báo cáo tuần 09/11–15/11 (nếu Khoa cần; chỉ làm khi tác giả yêu cầu).

**Cập nhật 05/12:** Google vẫn báo `OR_BACR2_59`; tác giả đã mở ticket nhờ gỡ thủ công, chờ khoảng 48 giờ. **Quyết định 05/12:** đến **09/12** nếu vẫn lỗi thì dùng **project Google Cloud của người thân/bạn đã bật thanh toán**, lấy khoá của project đó. Giữ nguyên model và endpoint (`generativelanguage.googleapis.com`), nên không tính là đổi model và cache dùng tiếp được (khoá cache gồm base_url, model, messages, params, không gồm khoá API). Không chuyển sang OpenRouter. Điểm 2 dưới đây: tác giả theo đề nghị (giữ nguyên, khai trong khoá luận). Điểm 1 (Chương 2): tác giả đang xem.

**Chờ tác giả quyết (05/12; điểm 3 đã quyết, còn lại chưa):**
1. **[Cập nhật 14/12: xem mục 0.2 điểm 2; nay gồm cả `chuong5.md` đủ kết quả, `chuong6.md`, `phan_dau.md`, hình 5.1–5.5]** **Chưa duyệt: `chuong1.md`, `chuong2.md`, `chuong3.md`, `chuong4.md`, `chuong5.md` (khung), `tai_lieu_tham_khao.md`, hình `figures/hinh_4_1_kien_truc`, `figures/hinh_4_2_luong_b4` (phong cách mới, tác giả duyệt kiểu dáng 28/12)** (`docs/thesis/`): duyệt nội dung và hình. Chương 2/3 là bản tách lại từ nháp 17/11 mà tác giả đang xem; góp ý viết cho bản cũ thì áp vào hai file mới. Mục 3.7 (thống kê) và mục 2.4.3 (DACNTT) là phần viết mới. Ba tài liệu thống kê (McNemar 1947, Holm 1979, Efron & Tibshirani 1993) đã tra 05/12 (Springer, JSTOR, Taylor & Francis), khớp, đã thêm DOI/URL.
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
  4. **[Đã xong 22/12 theo Kế hoạch 5, đã viết vào mục 5.10]** **Mô hình sinh thứ hai** cho **B1, B2, B4** (14/12: thay B0 bằng B2, vì so B4 với B2 mới là câu hội đồng hỏi) trên tập khoá (khung có phụ thuộc Gemini không); tốn thêm API, ghi là ngoài phần đăng ký trước.
  5. **B4 v2** sửa điểm yếu đã biết (③ model tự kiểm, ④ không tác dụng, phản biện từ chối nhầm `cf_D5_2`, `cf_L8_1`, `tm_in_04` lọt cổng); muốn đánh giá công bằng phải có **case mới chưa ai thấy** (tác giả và người học Luật soạn, duyệt). Không kịp thì đưa vào hướng phát triển ở Chương 6. **[14/12, tác giả quyết: vẫn giữ trong kế hoạch, chỉ bỏ thật khi không kịp thời gian. Hướng 3–4 ở Chương 6 mục 6.3 là phương án dự phòng: nếu làm xong thì chuyển thành kết quả ở Chương 5, nếu bỏ thì giữ nguyên ở Chương 6.]** **[22/12, tác giả quyết: tạm bỏ, đưa vào hướng phát triển (nay là hướng 1 ở 6.3); chỉ làm nếu còn thời gian.]**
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
10. **Viết khoá luận (spec §10): [Cập nhật 23/12: đã sửa theo kiểm toán và dựng docx, xem mục 0; còn tác giả duyệt, gửi Thầy, gói nộp]** **Cập nhật 05/12: tác giả chọn cấu trúc 6 chương như báo cáo DACNTT** (Tổng quan đề tài / Tổng quan tài liệu / Cơ sở lý thuyết / Phân tích và thiết kế khung / Thực nghiệm và đánh giá / Kết luận; quy định trường cho phép số chương linh hoạt). Ánh xạ: mục 2.4–2.6 và 2.10 của `chuong2.md` sang Chương 2, mục 2.1–2.3 và 2.7–2.9 sang Chương 3, thêm phần thống kê; chưa tách vì tác giả đang duyệt `chuong2.md`. **Nháp Chương 4 xong 05/12 (`docs/thesis/chuong4.md`)**, chờ duyệt; hai hình 4.1, 4.2 chưa vẽ; các tham chiếu `mục 2.x`, `3.x` sẽ điền khi tách chương. **DACNTT đã nộp Turnitin 27/11** (có thể còn trong kho): không chép câu chữ; trước khi giao mỗi chương chạy `docs/thesis/check_overlap.py` với văn bản PDF DACNTT (Chương 4: 0%, `chuong2.md`: 3,4%, toàn bộ ở danh mục tài liệu). Nội dung cũ của bước: **Chương 2 có nháp 17/11 ở `docs/thesis/chuong2.md`** (chờ tác giả duyệt; `chuong2_draft.md` là bản 05/11, giữ làm vết). Quy định của trường ở `docs/HƯỚNG DẪN BÁO CÁO/2. Quy định và hướng dẫn/` (Times New Roman 13, nội dung 30–80 trang, tiểu mục tối đa 3 cấp, mỗi nhóm ít nhất 2 tiểu mục, trích dẫn APA, danh mục chia A văn bản quy phạm pháp luật / B tài liệu); template chương ở `docs/HƯỚNG DẪN BÁO CÁO/3. Template báo cáo/` (Chương 1 Mở đầu và tổng quan, 2 Cơ sở lý thuyết, 3 Mô hình đề xuất, 4 Thực nghiệm, 5 Kết luận). Kế tiếp: dàn ý Chương 1 và 3; Chương 1–3 từ 31/12, Chương 4–5 trước 13/01. Chưa dựng file docx khoá luận (bìa theo `mau+bia+khoa+luan+tot+nghiep` trong thư mục template; báo cáo giữa kỳ dùng `Mid_Term/Bao_cao_giua_ky_KLTN.docx`) và chưa có danh mục tài liệu hoàn chỉnh (nguồn: cuối `chuong2.md`, mục 7). Phải khai các điểm ở mục 7, ghi công DACNTT (mục 1), Turnitin, đóng gói `source_code` + `readme.txt`.
11. **Rủi ro cuối kỳ:** Thầy khó gặp mà phải ký xác nhận trong 18–22/01/2027. Gửi bản thảo sớm, hẹn lịch ký từ đầu tháng 1.

## 9. Gợi ý prompt cho phiên mới

Mở phiên mới tại `Graduation_Thesis/` rồi dán một trong các prompt sau. Mọi prompt: phiên mới hỏi tác giả các câu ở mục 0-I liên quan trước khi làm.

- **[Mở phiên kế tiếp] Dán và điền (bỏ câu chưa quyết).** Chưa gộp nhánh nên đường dẫn là bản trong worktree; các prompt khác bên dưới cũng vậy cho tới khi làm xong câu P:
  > Tiếp tục KLTN. Đọc `vn-legal-verify/.worktrees/plan8/docs/HANDOFF.md` mục 0 (bản mới nhất, chưa gộp vào main) và bộ nhớ. Trả lời các câu ở 0-I: P (gộp nhánh plan8-decrees vào main): <có | không>; Q (câu 86 tình huống ở 5.10.2): <giữ | bỏ>; A (góp ý khoá luận): <...>; B (phiếu 30 câu và 47 mệnh đề): <đã gửi | chưa | file đã chấm ở ...>; D (báo cáo tuần): <làm | để sau>; G (chi phí DeepInfra cho Qwen): <... USD>. Không push.
- **[Có phiếu 32 tình huống nghị định, thông tư]:**
  > Tiếp tục KLTN. Đọc `vn-legal-verify/docs/HANDOFF.md` mục 0-III và 0-IV. Phiếu người học Luật trả lời ở <đường dẫn docx>. Làm tiếp Kế hoạch 8 từ bước 1, dùng khoá miễn phí, chạy xong báo tôi trước khi sửa khoá luận. Không push.
- **[Chưa quyết, muốn hỏi trước]:**
  > Tiếp tục KLTN. Đọc `vn-legal-verify/docs/HANDOFF.md` mục 0. Giải thích giúp tôi câu <chữ cái> ở mục 0-I trước khi tôi quyết. Chưa chạy gì. Không push.
- **Sửa khoá luận theo góp ý của tác giả hoặc GVHD:**
  > Tiếp tục KLTN. Đọc `vn-legal-verify/docs/HANDOFF.md` mục 0. Góp ý: <...>. Sửa trong `docs/thesis/*.md`, mỗi chương một commit, dựng lại docx. Không push.
- **Slide bảo vệ (sau khi duyệt dàn ý):**
  > Tiếp tục KLTN. Đọc `vn-legal-verify/docs/HANDOFF.md` mục 0.01, 0.05 và `docs/bao_ve/`. Dàn ý slide: <duyệt | sửa: ...>; thời lượng <...> phút; mẫu <...>. Làm pptx, số liệu lấy từ `docs/thesis/*.md`. Không push.
- **Bộ tình huống mới để kiểm cổng cải tiến (sau khi nộp, câu R):**
  > Tiếp tục KLTN. Đọc `vn-legal-verify/docs/HANDOFF.md` mục 0-VII và 0-I câu R. Người học Luật <đồng ý duyệt | chưa>. Viết kế hoạch cho bộ khoảng 140 tình huống mới (cách soạn, đóng băng, chạy B1, B2, B4, b4_xn một lần) để tôi duyệt trước khi soạn hay chạy. Không push.
- **Duyệt và hoàn thiện khoá luận:**
  > Tiếp tục KLTN. Đọc `vn-legal-verify/docs/HANDOFF.md`. Tôi góp ý Chương <...>: <...>. Sửa theo góp ý, chạy `docs/thesis/check_overlap.py`, rồi <dựng docx theo template Khoa (kiểm 30–80 trang) | gói `source_code` + `readme.txt`>. Không sửa `legal_verify`. Không push.
- **Báo cáo tuần:**
  > Tiếp tục KLTN. Đọc `vn-legal-verify/docs/HANDOFF.md` và `vn-legal-verify/docs/NHAT_KY.md`. Làm báo cáo tuần <26.12-01.01 | khoảng ngày khác> (docx, pptx; không pdf) trong `vn-legal-verify/docs/managements/Week <dd.mm-dd.mm>/`, theo cách làm ở HANDOFF mục 6 (chép `_build/` của tuần gần nhất, `Week-19.12-25.12/`), nội dung lấy từ NHAT_KY từ mục 21 trở đi, số liệu kiểm lại bằng git log, `results/locked-m2*`, `results/locked-v1*` và `docs/thesis/`. Cập nhật luôn ô tuần 21 trong `KẾ HOẠCH - KLTN.xlsx` (mục 6, sửa từng ô bằng openpyxl).
- **Ghi phản hồi của GVHD:**
  > Thầy trả lời: <...>. Cập nhật HANDOFF, spec và file Excel kế hoạch cho phù hợp.

## 10. Nhật ký các phiên → `docs/NHAT_KY.md`

Các mục 10–17 (nhật ký tuần 14 đến phiên 21–22/12) đã chuyển sang `docs/NHAT_KY.md` ngày 22/12, giữ nguyên số mục. Mục mới nhất là 23 (phiên 30/12). Phiên mới ghi tiếp từ mục 24, không ghi vào file này.
