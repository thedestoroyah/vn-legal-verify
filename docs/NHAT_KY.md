# Nhật ký phiên — KLTN

Nhật ký từng phiên làm việc, tách khỏi `HANDOFF.md` ngày 22/12/2026. Dùng làm nguồn cho **báo cáo tuần** (việc đã làm, số liệu, khó khăn, so với kế hoạch) và để tra lại vì sao một quyết định được đưa ra. **Trạng thái hiện tại và việc phải làm tiếp nằm ở `HANDOFF.md`, không ở đây.**

- **Giữ nguyên số mục 10–17 như lúc còn nằm trong HANDOFF.** Mọi chỗ ghi "HANDOFF mục 10…17" hay "mục 15.6" ở các file khác (kế hoạch, HANDOFF, bộ nhớ) đều chỉ vào mục cùng số ở file này. Phiên mới thêm mục 18, 19… ở cuối file.
- Mỗi mục ghi: tuần đề tài và tuần lịch; việc đã làm kèm commit và số liệu; quyết định của tác giả; khó khăn; so với kế hoạch. Lịch tuần: tuần đề tài 1 bắt đầu 06/08/2026, mỗi tuần 7 ngày (tuần 20 = 17/12–23/12, tuần 21 = 24/12–30/12); thư mục báo cáo tuần đặt theo tuần lịch thứ Hai – Chủ nhật hoặc theo khoảng ngày tác giả chọn (HANDOFF mục 6).
- Báo cáo đã làm: đến `Week 12.12-18.12/` (làm 18/12, mục 16). Các phiên 21/12–22/12 (mục 17) **chưa có báo cáo tuần**.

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

## 17. Nhật ký phiên 21/12 – 22/12/2026 (tuần đề tài 20: 17/12–23/12; tuần lịch 21/12–27/12)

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
- **Commit phiên 21–22/12 (trên `main`, chưa push):** `5bab45a` (Task 6 Kế hoạch 4 vào khoá luận), `35460de` (diễn giải phân vai / vòng trao đổi), `52c3d7a` (Kế hoạch 5, `.env.example`), `101abc1` (Task 1–2 Kế hoạch 5: `preflight --model/--host/--configs`, `analysis/model2.py`, 6 test mới, tổng 364 test đạt), `fd68efb`, `39ca16e` (khung mục 5.10), `7441e08` (bỏ chuyện Groq khỏi khoá luận), `407a8da`, `c9e722c` (HANDOFF ghi kết quả chạy), cùng commit tách nhật ký này. `results/run_m2.sh` không vào git (`results/` bị gitignore), có bản trong sao lưu.

### 17.1 Khó khăn (cho báo cáo tuần)

- **Groq không cho bật gói trả phí** ("high demand"; theo Reddit có người chờ 1–2 tháng). Gói miễn phí của `gpt-oss-120b` (10 RPM, 100 RPD, 8K TPM, 200K TPD) không đủ chạy 122 case. Đổi sang **DeepInfra** cùng model trọng số mở trong ngày 21/12, nạp 5 USD. Khoá luận viết là chọn DeepInfra từ đầu (tác giả yêu cầu), không nhắc Groq.
- **Giám khảo DeepSeek đổi phiên bản** (`bc19ba97…` → `73542ed2…`, giữa 14/12 và 21/12; tác giả xác nhận DeepSeek cập nhật V4.1 Flash). Không chọn lại được bản cũ. Tác giả quyết: không chấm lại Gemini, chấm M2 bằng giám khảo mới, khai cả hai phiên bản trong khoá luận (mục 5.10, Bảng 5.3).
- **DeepInfra quá tải chiều 21/12** (khoảng 15:00–16:40: 429 "Model busy", 503 "not ready", 500): `dev-m2` B2 tốn 7 lần thử, mất thêm khoảng 1 giờ. `locked-m2` chạy đêm không gặp lại.
- **Tranh luận B4 lệch B2 ở 15/122 case** trên `locked-m2` (Gemini 4/122), do gpt-oss hỏng JSON ở lượt đầu nhiều hơn (cơ chế xoá cache lượt hỏng của `chat_json`). Không phải lỗi, phải khai ở 5.10.

### 17.2 So với kế hoạch (lịch đề xuất ở mục 16)

- Tuần 20 dự kiến: viết Kế hoạch 4 vào Chương 5–6 và lập kế hoạch việc làm thêm. **Đã xong, và làm trước một phần tuần 21:** Kế hoạch 5 đã duyệt, cài mã, chạy xong cả `dev-m2` lẫn `locked-m2` (22/12 14:21), khung mục 5.10 đã soạn.
- Còn của tuần 21: chấm `locked-m2` (DeepSeek, ngoài giờ cao điểm), phân tích M1–M4, điền `[TODO-M2]` ở Chương 5, sửa Chương 6 / tóm tắt / abstract, gửi Thầy Chương 5–6.
- Chi phí phiên: DeepInfra 0,07 USD cho `dev-m2` (số dư 4,93 USD trước `locked-m2`; tác giả chưa đọc lại số dư sau `locked-m2`, ước khoảng 0,3 USD). DeepSeek chưa tiêu thêm (số dư 6,48 USD ngày 21/12).

## 18. Nhật ký phiên 22/12/2026, chiều và tối (tuần đề tài 20)

- **Kế hoạch 5, Task 4 xong:** chấm `locked-m2` bằng DeepSeek (17:23, ngoài giờ cao điểm, một tiến trình; 600 lượt logic, 672 yêu cầu; 1,92 USD, số dư còn 4,56 USD), 122/122 × 4, không lỗi giám khảo. `analysis.model2`: M1, M2, M3 không đạt, M4 đạt (p Holm 0,008); bảng ở HANDOFF mục 0.00. Sao lưu `~/backups/locked-m2-scored-2026-12-22/`. Chưa viết vào khoá luận.
- **Kiểm toán khoá luận đợt 1** (chỉ đọc, báo cáo ở `results/audit-2026-12-22/`): tính lại số liệu, soát mã, đối chiếu trích dẫn với bài gốc, rà nhãn 150 case, phản biện. Các lỗi nặng ở HANDOFF mục 0.00.
- **Rà nhãn:** nhãn từ chối khớp 147/150 (không phải kiểm độc lập); một cặp ở tập phát triển sai căn cứ (LTM Điều 134 khoản 3).
- **Quy định:** QĐ 2284/2020 (bản scan) yêu cầu trùng lặp dưới 20%, dẫn sang Quy định liêm chính học thuật (chưa có văn bản này).
- **Khó khăn:** kết quả H1 không lặp lại rõ trên mô hình thứ hai, phải viết lại phần diễn giải; phát hiện nhiều chỗ diễn giải trong Chương 4–6 không khớp vết chạy.
- **So với kế hoạch:** chấm và phân tích Kế hoạch 5 (việc của tuần 21) xong sớm; việc sửa khoá luận theo kiểm toán là việc phát sinh.

## 19. Nhật ký phiên 22/12/2026, 22:59 – 23/12/2026, 00:15 (tuần đề tài 20: 17/12–23/12; tuần lịch 21/12–27/12)

### 19.1 Việc đã làm

- **Sửa khoá luận theo kiểm toán đợt 1**, mỗi chương một commit: Chương 5 `1771253`, 2 `825cc47`, 3 `862b08c`, 4 `759b4d6`, 6 `09121ed`, 1 `757a4ca`, phần đầu `9528022`. Trước khi viết, mọi con số được tính lại từ kết quả gốc bằng `docs/thesis/audit_stats.py`; các nhận định định tính được đọc lại từ vết chạy (8 câu B2 trả lời sai, 16 câu B0 trích đủ mà bị chấm sai, 7 câu B2 từ chối thêm so với `b1_wide`).
- **Lượt sửa hai** sau khi có người đọc phản biện mới (G2) và soát lần cuối (G4): `8d667cb` đến `43dece9`. **Lượt ba**, chỉ một ý, sau khi đo truy xuất: `8a5219c`, `1a9bafa`.
- **Nội dung đổi nhiều nhất:**
  - Chương 5: điền mục 5.10 (M1–M4, chi phí, thời gian); B4 chưa hơn B2 có ý nghĩa thống kê; nguyên nhân thật của H2 (31 câu có lượt sửa, 20 câu chỉ do mã bác câu trích), H3 (khối thứ bậc chỉ chạy 9/33 tình huống, hiệu ứng trần, gộp 8 tình huống cặp dẫn chiếu), H4 (phản biện có mặt ở 22/24 lần từ chối đúng); độ ổn định giám khảo 3/72 và 119/300; kết quả mới "đủ Điều trong prompt mà vẫn sai" (5–11% trên Gemini, 27–32% trên gpt-oss). Từ 13.238 chữ lên 14.718 rồi cắt còn khoảng 13.900.
  - Chương 6 viết lại quanh đóng góp chính; B4 v2 thành hướng phát triển số 1.
  - Chương 2: sửa mô tả dự án công nghệ thông tin (2.4.3), thêm LabourCrew, tranh luận so với lấy đa số. Chương 3: vì sao không dùng quy tắc văn bản ban hành sau. Chương 4: danh sách dữ kiện thiếu có vào khối tổng hợp; B2 khác Du và cộng sự ở ba điểm; sửa Hình 4.1, 4.2. Chương 1: khai việc viết lại RQ2 so với đề cương, định nghĩa "thiếu căn cứ".
- **Tài liệu tham khảo:** thêm ALQAC 2022, ALQAC 2024, Zalo (bản GreenNode), BGE-M3, BM25, RRF, LabourCrew; thêm Luật 80/2015, 27/2026, 32/2026; tách tiếng Việt và tiếng nước ngoài.
- **Hình 5.2–5.5** vẽ lại với tên cấu hình như trong bảng, số thập phân dấu phẩy (`ecd21f3`).
- **Dựng docx** theo mẫu Khoa: `docs/thesis/build_docx.py` (`b02369e`), 106 trang, 0 cảnh báo.
- **Phiếu hỏi người học Luật:** `docs/phieu_hoi_luat/` (`d9f12b3`), 14 tình huống, 11 trang, chưa gửi.
- **Kế hoạch 6** (`dce4129`, chờ duyệt): B1 k = 11 và chấm lại Gemini bằng giám khảo mới.
- **Đo truy xuất trên tập phát triển** (`docs/thesis/coverage_by_k.py`, 21 tình huống trả lời được, không gọi API): một truy vấn k = 5, 11, 15 cùng cho độ phủ Điều căn cứ 0,714 (số Điều 3,9; 7,9; 10,6), k = 50 cho 0,810; ba truy vấn của B2 cho 0,881 (7,6 Điều).
- Test 364 đạt. Kiểm trùng 8 từ với DACNTT: cao nhất ở thân bài là Chương 1 với 3,4% (tiêu đề).

### 19.2 Quyết định, khó khăn, so với kế hoạch

- **Tác giả quyết đầu phiên:** đồng ý cách phát biểu đóng góp chính; B4 v2 tạm bỏ, để ở hướng phát triển; tối đa 3 agent, chọn model và effort linh hoạt; không push. **Cuối phiên tác giả chưa quyết câu nào trong danh sách ở HANDOFF 0.00** và chưa đọc bản mới.
- **Khó khăn:** (a) bản sửa đầu tiên vẫn còn khẳng định rộng hơn phép đo, phải sửa thêm hai lượt; (b) câu "tranh luận hơn nhờ đọc nhiều văn bản hơn" hoá ra nghiêng sai hướng khi đo truy xuất theo k, nên bài chuyển sang cách viết trung tính; (c) nhóm "thiếu căn cứ" thực chất là thiếu dữ kiện, tên dễ gây hiểu nhầm.
- **So với kế hoạch:** việc viết của tuần 21 và dựng docx của tuần 22 xong sớm; việc sửa theo kiểm toán là phát sinh. Còn lại: tác giả duyệt, gửi Thầy, Kế hoạch 6 nếu duyệt.
- **Cách làm:** 6 lượt agent (5 Sonnet, 1 Opus effort vừa), nhiều nhất 3 cùng lúc. Lượt đọc phản biện bằng Opus effort vừa tìm ra nhiều lỗi lập luận nhất.

### 19.3 Bổ sung 23/12/2026, 00:50 – 01:10

- **Viết lại Kế hoạch 6** theo skill `writing-plans` (tác giả yêu cầu; bản 22/12 viết tay): 5 task, test viết sẵn, số kỳ vọng cho lượt chạy khô, điểm dừng chờ tác giả ở cuối Task 4. Chưa cài mã, chưa chạy gì.
- **Lỗi của bản cũ đã sửa:** định kiểm H4.a bằng cách chấm lại dù chỉ số này không dùng giám khảo; cho viết "phân vai là đóng góp" nếu K2 đạt, rộng hơn phép đo; chưa kiểm Gemini có đổi từ 09/12; chưa ghi giới hạn bộ xếp hạng lại chỉ sắp 10 ứng viên đầu (`RERANK_TOP = 10` ở `vn-legal-qa`).
- **Đã thử trước khi ghi vào kế hoạch:** bản nháp của module phân tích chạy trên số liệu cũ ra đúng H1, X1, X2, B4 với B2, B4 với B1; 5 trong 7 test của Task 1 đạt trên bản nháp; script kiểm k và vòng lặp chấm chạy đúng với dữ liệu giả; `results/locked-v1`, `locked-v1-x` khớp bản sao lưu.

## 20. Nhật ký phiên 23/12/2026, 01:20 – 04:30 và 13:55 – 14:10 (tuần đề tài 20: 17/12–23/12)

### 20.1 Việc đã làm

- **Tác giả trả lời sáu câu chờ quyết** (HANDOFF 0.00): duyệt Kế hoạch 6 phương án đủ; đổi tên nhóm "thiếu căn cứ" thành "thiếu dữ kiện"; cho số chi phí và cách ghi lời cảm ơn; gửi trả lời của người học Luật; để sau việc đọc khoá luận.
- **Kế hoạch 6, Task 1–4:** module `analysis/k11.py` (`6b2cdcc`), công cụ kiểm lệch phiên bản mô hình sinh `drift.py` (`305d0b7`), sửa thêm một lỗi sau khi review (bản chấm gốc chưa được kiểm đủ dòng). Chạy khô khớp mọi số đã công bố. Test 364 → 376 đạt.
- **Chạy:** kiểm Gemini 0/28 tình huống lệch so với 17/11; B1 k = 11 đủ 122 câu (xong 02:10); chấm 610 câu bằng giám khảo mới 01:22 – 04:24, 2,07 USD, không lỗi.
- **Kết quả:** K1 +0,079 và K2 +0,112, cả hai p Holm 0,186 (không đạt); J1–J5 giữ nguyên kết luận, nhãn đổi 9/334. Bảng ở `docs/plans/2026-12-23-plan6-ket-qua.md`.
- **Khoá luận** (`48a44ba` và lượt đọc Chương 2, 3): đổi tên nhóm ở mọi chương và Hình 5.3; điền chi phí Gemini (khoảng 82.000 đồng) và DeepInfra (khoảng 0,34 USD); lời cảm ơn; đưa ý kiến người học Luật vào 5.1.1, 5.4, 5.7.4, 5.11.4; sửa sáu chỗ nhỏ ở Chương 2, 3. Dựng lại docx, PDF 107 trang, 0 cảnh báo. Trùng 8 từ với DACNTT không đổi (thân bài cao nhất 3,4%).
- **Chuẩn bị bảo vệ:** 29 câu hỏi đáp và dàn ý 13 slide ở `docs/bao_ve/`.
- **Phiếu chấm mù 30 câu** của tập kiểm thử ở `data/agreement/locked/`, chưa chấm.

### 20.2 Quyết định, khó khăn, so với kế hoạch

- Chấm lại Gemini được chạy trước khi có câu trả lời k = 11, để kịp khung giờ giá thấp; thiết kế và cách đọc đã chốt từ trước nên không ảnh hưởng.
- **Dự đoán ghi trước sai một nửa:** đã đoán K2 đạt, thực tế không đạt. Gợi ý từ tập phát triển (tăng k không thêm căn cứ) không giữ trên tập kiểm thử, nên đoạn cuối mục 5.9 phải viết lại.
- Người học Luật không đồng ý nhãn ở cặp L8 (Điều 600 trực tiếp hơn 597) và cặp hội chợ (phải xét Điều 134 khoản 3 Luật Thương mại). Nhãn giữ nguyên vì đã đóng băng, khai ở 5.11.4.
- **So với kế hoạch:** Kế hoạch 6 là việc thêm, xong phần chạy; còn Task 5 chờ tác giả.
- **Khoá luận hiện chưa có số của Kế hoạch 6**; đoạn cuối mục 5.9 còn câu cũ, phải sửa ở phiên sau.
- **Cách làm:** chạy qua đêm bằng hai script nền nối tiếp, có hẹn giờ 03:25 để làm tiếp sau khi quota hồi; một lượt agent (Sonnet, review mã phân tích), các việc khác làm ở phiên chính.

### 20.3 Kết phiên, 13:55 – 14:10

- **Tác giả chưa quyết câu nào** trong sáu câu ở HANDOFF 0.00 (đưa Kế hoạch 6 vào bài, câu về người soạn, xác nhận phiếu người học Luật, dàn ý slide, chấm mù 30 câu, đọc khoá luận).
- Viết lại HANDOFF mục 0 (thêm 0.05: kết quả Kế hoạch 6 và danh sách chỗ sửa cho Task 5), sửa các dòng trạng thái cũ ở mục 0.02, 0.03, 0.2, 2, 5, 8, và các prompt mở phiên ở mục 9.
- Commit của phiên: `4ece78b` (phiếu người học Luật), `48a44ba` (đổi tên nhóm, chi phí, cảm ơn, độ nhạy L8), `9398e93` (Chương 2, 3), `24309c0` (hỏi đáp, dàn ý slide), `6b2cdcc`, `305d0b7`, `3e72bf9` (mã Kế hoạch 6), `b5b8716` (phiếu chấm mù), `279b845`, `6ccf997` và commit cuối phiên (tài liệu). Chưa push.

## 21. Nhật ký phiên 23/12/2026, chiều (tuần đề tài 20: 17/12–23/12)

- **Báo cáo tuần `Week-19.12-25.12/`** (tác giả yêu cầu): docx 13 trang, pptx 12 slide có lời nói, không pdf; `KẾ HOẠCH - KLTN.xlsx` sửa tại chỗ (tuần 20 = 100%, viết lại kế hoạch tuần 21–22). Chi tiết ở HANDOFF mục 6.
- **Kiểm trước khi viết:** số liệu đối chiếu với `results/locked-m2/model2.md`, `results/locked-v1-k11/k11.md`, Chương 5 và 6; chạy lại test: 376 đạt; đếm chữ `docs/thesis/*.md` khoảng 37.700 (cách đếm như báo cáo 18/12, không tính `chuong2_draft.md`).
- **Đính chính báo cáo 12.12–18.12:** năm chỗ đã sai hoặc nói quá so với khoá luận hiện hành được sửa công khai trong báo cáo mới (docx mục 1.4, slide 7).
- **Claude đề xuất, tác giả chưa xem:** mức 100% của tuần 20; kế hoạch tuần 21–23 (không mở thêm thí nghiệm, gửi Thầy Chương 5–6 trong 24–30/12, chấm tay 30 câu nếu kịp); hai lời xin ý kiến Thầy. Kế hoạch tuần 21 giả định câu 1 ở HANDOFF 0.00 được trả lời là đưa Kế hoạch 6 vào khoá luận.
- **Chưa làm:** chưa mở docx, pptx bằng Word, PowerPoint thật (mới xem bản render OnlyOffice). Sáu câu ở HANDOFF 0.00 vẫn chờ tác giả.

## 22. Nhật ký phiên 28/12/2026 (tuần đề tài 21: 24/12–30/12)

- **Trước đó cùng ngày:** tách kho khỏi thư mục DACNTT, có môi trường ảo riêng (`d65b339`); đưa bảng tổng hợp kết quả vào git (`fee7518`); vẽ lại Hình 4.1, 4.2 khổ dọc theo phong cách tác giả chốt (`7cc197b`).
- **Tác giả trả lời sáu câu ở HANDOFF 0.00:** đưa Kế hoạch 6 vào bài; `notes`, `drafts_*` bỏ khỏi gói nộp; người học Luật xác nhận phiếu; đã chấm mù 30 câu; slide và góp ý khoá luận để sau.
- **Kế hoạch 6, Task 5** (`3a52db1`, `c1a321c`, `5485a40`): Bảng 5.17 thêm K1, K2; viết lại đoạn cuối 5.9; thêm độ nhạy theo phiên bản giám khảo ở 5.4; Bảng 5.20 dùng một phiên bản giám khảo; sửa Chương 1, 3, 4, 6 và phần đầu. Tỉ lệ K1, K2 tính lại từ `scores.jsonl`: khớp.
- **Chấm mù trên tập kiểm thử** (`a804dc4`): khớp 22/30, κ = 0,37 (tập phát triển 26/30, κ = 0,64). Năm câu giám khảo cho đúng mà người cho sai, ba câu ngược lại. Đưa vào 5.1.5, 5.11.3, 6.2, 6.3, tóm tắt, abstract, bộ hỏi đáp; câu "giám khảo khắt khe hơn người" chỉ còn áp cho tập phát triển.
- **Khó khăn:** độ khớp giảm nên các kết luận dựa trên tỉ lệ xử lý đúng yếu đi; kết luận về từ chối không bị ảnh hưởng.
- **Tác giả trả lời thêm:** số dư Gemini đúng là 71.000 đồng, con số 68.114 trước đây là nhầm, nên tổng chi phí khoảng 79.000 đồng (đã gồm k = 11). Phiếu 30 câu do tác giả chấm và có dùng công cụ; bài ghi điều này ở 5.1.5 và 5.11.3, bỏ chỗ nhắc lặp ở tóm tắt và 6.2 theo ý tác giả. Mục 5.1.1 viết "tác giả xây dựng bộ dữ liệu". Mẫu tập phát triển ngày 17/11 cũng chấm có công cụ, nên bài không còn viết "chấm mù". **Báo cáo tuần sau cần đính chính** hai chỗ: chi phí 82.000 đồng (báo cáo 19.12–25.12) và câu "tác giả chấm mù" (báo cáo 16.11–22.11).
- **Tác giả tự chấm lại 30 câu, không dùng công cụ** (`cham_mu_graded.csv`): 20/30, κ = 0,21, và tác giả nói không chắc đúng sai. Chưa đưa vào bài. Tác giả đồng ý nhờ người học Luật chấm: đã làm phiếu Word 30 câu và 47 mệnh đề của tập kiểm thử (`docs/phieu_hoi_luat/`), thay cho việc chấm lại mẫu 17/11.
- **Slide gặp GVHD** (`Week-26.12-01.01/`, 12 slide): phần việc 12/12 – 23/12; tỉ lệ tính lại từ `scores.jsonl` trước khi đưa lên. Slide 11/12 cũ còn hai chỗ không đúng ("tự soạn cả 150 case"; độ khớp giám khảo 50/50 và 26/30 ghi là chấm tay), đã báo tác giả.
- **Chưa làm theo yêu cầu:** câu "tác giả soạn 150 tình huống" không được ghi vì sai sự thật; đã báo tác giả.
- **Kiểm:** 376 test đạt; docx dựng 0 cảnh báo, 111 trang; trùng 8 từ với DACNTT không tăng. Chưa mở bằng Word thật. Không dùng agent. Chưa push.
- **So với kế hoạch tuần 21:** xong phần đưa Kế hoạch 6 vào bài và chấm tay 30 câu; còn gửi Thầy Chương 5, 6.

### 22.1 Nghiên cứu B4 v2 (28/12, trưa và chiều)

- **Tác giả mở lại hướng B4 v2** (đã tạm bỏ 22/12), cho phép chạy thử nghiệm. Kết quả đầy đủ ở `docs/plans/2026-12-28-b4-v2-nghien-cuu.md`; bốn bản chốt trước ở `results/v2-thu-huong/`.
- **Đã làm:** soạn năm bộ thử (240 bản, chưa ai có chuyên môn luật duyệt), chạy hơn hai mươi cách trên hai mô hình. Bốn bộ dùng để kiểm đều ghi cách so và cách đọc trước khi chạy.
- **Kết quả:** v2 gọn (ba truy vấn, một lượt trả lời, một lượt phản biện độc lập; 5 lượt gọi) gần như ngang B4 (13 lượt): 246 so với 238/293, chênh +0,027 [−0,017; +0,073]. Các vòng tranh luận không làm quyết định trả lời hay từ chối tốt hơn trên cả hai mô hình.
- **Đã bỏ sau khi thử:** trả lời theo trình tự gập các khối B4 vào một lượt; làm giàu đoạn trích bằng truy vấn nguyên văn và dẫn chiếu; các cách tách điều kiện, mô phỏng hai nhánh, ba tác nhân kiểu SPEC, bỏ phiếu.
- **Khó khăn:** hai lần báo số quá lạc quan rồi phải đính chính với tác giả (đối chiếu tự động dữ kiện thiếu; dự báo 0,82 và 0,65 trên tập kiểm thử, tính lại còn 0,79 và 0,58). Giám khảo gpt-oss hay chấm sai câu đúng kết luận nhưng trích thêm điều luật, nên phải báo thêm cách chấm chỉ xét kết luận.
- **Chi phí:** khoảng 54.000 đồng Gemini trả phí trong buổi trưa, vượt mức dự định; sau đó chỉ dùng ba khoá miễn phí và `gpt-oss-120b`. Khoản này không nằm trong 79.000 đồng của khoá luận.
- **Chưa làm:** chưa sửa mã chính, chưa chạy trên tập kiểm thử (chờ tác giả, HANDOFF 0.00 câu 7).

### 22.2 Báo cáo tiến độ với GVHD (28/12, chiều; tác giả kể lại)

- Thầy đồng ý phần lớn nội dung. Ba góp ý: làm rõ từng nút trong biểu đồ khi trình bày (tác giả tự lo, không sửa sơ đồ); thêm nghị định, thông tư; thêm mô hình mã nguồn mở Qwen4-35B, vì Thầy không thích `gpt-oss-120b`.
- Đã kiểm tra khả thi, chưa chạy thực nghiệm: xem HANDOFF 0.00 câu 8, 9.

### 22.3 Qwen4-35B, phản biện chéo và chuẩn bị chạy đêm (28/12, 17:45 – 18:48)

- **Tác giả duyệt** chạy Qwen4-35B kèm B4 v2 lúc 20:00, và cho thử tiếp hướng B4 v2 tới lúc đó.
- **Kế hoạch 7** (`docs/plans/2026-12-28-plan7-qwen-and-b4-v2.md`) chốt và commit trước khi có câu trả lời nào trên tập kiểm thử: Q1–Q4 (lặp lại M1–M4 trên Qwen), V1–V4 (B4 v2 với B4), biên không kém 0,10.
- **Phát hiện chính:** nhờ một mô hình khác phản biện thì quyết định trả lời hay từ chối tốt hơn: 130/134 bản tự soạn, so với 127 khi cùng mô hình tự phản biện và 124 của B4. Phần hơn đến từ người phản biện chứ không từ việc rút gọn, vì B4 cũng đổi phản biện sang Qwen thì được đúng 130. Chưa có ý nghĩa thống kê.
- **Đã thử và bỏ thêm:** cho phản biện đọc câu trả lời (không khác), lấy đa số ba mô hình (44 so với 46/53), dùng kết luận trái nhau làm dấu hiệu sai (0/6). Lọc trích dẫn chéo mô hình tăng mạnh độ chính xác nhưng làm mất căn cứ ở tình huống cần hai Điều, nên chỉ đề xuất đánh dấu.
- **Mã mới:** `b4_v2`, `b4_v2x`, `run --workers`, `run --drafts`, `score --no-claims`, `retrieval_cache.py`, `analysis/lean.py`, `analysis/votes.py`. Test 376 → 406 đạt. Bộ nhớ tìm luật cho kết quả trùng 28/28 với lần chạy 21/12.
- **Kiểm công cụ trên tập phát triển** (`dev-q4`, không chấm): 28/28 câu ở cả năm cấu hình, 0 lỗi, 0 câu hỏng JSON, khoảng 42 phút. Qwen tự phản biện chỉ từ chối đúng 3/7 tình huống thiếu dữ kiện, thấp hơn nhiều so với bộ tự soạn, nên đã hạ dự đoán trước khi chạy tập kiểm thử.
- **Tránh được một sự cố:** câu trả lời của Qwen dài gấp 5–7 lần gpt-oss, chấm từng mệnh đề có thể tốn 2–5 USD trong khi DeepSeek còn 2,45 USD. Đêm nay chỉ chấm lập luận (`score --no-claims`), đủ cho cả tám phép so.
- **Chi phí:** khoảng 0,7 USD DeepInfra cho thử nghiệm, khoảng 0,3 USD cho `dev-q4`; không dùng Gemini trả phí, không dùng DeepSeek.
- **18:48: tác giả yêu cầu dừng mọi tiến trình nền**, chờ về nhà rồi mới cho chạy. Đã dừng khi chuỗi còn đang đợi giờ; tập kiểm thử chưa bị chạy lượt nào.

### 22.4 Chuẩn bị phần nghị định, thông tư (28/12, 18:50 – 19:30)

- **Đã làm:** tải 6 nghị định, 2 thông tư từ Cổng Pháp luật quốc gia, tách bằng bộ tách Điều sẵn có (353 Điều, 1.249 đoạn; chương trình kiểm không thiếu Điều, số Khoản liên tục, sửa hai lỗi gõ của trang nguồn). Soạn nháp 32 tình huống (24 trả lời được, 8 thiếu dữ kiện), dựng phiếu duyệt 25 trang kèm nguyên văn quy định. Kế hoạch 8 ở dạng đề xuất.
- **Phát hiện:** nhiều quy định chỉ đọc luật sẽ trả lời sai (giám đốc nghỉ việc báo trước 120 ngày chứ không phải 45; thời hiệu đòi bồi thường 06 tháng chứ không phải 12). Kho cũ vì vậy dùng được để đo hệ thống có biết mình thiếu căn cứ không.
- **Phát hiện ngoài kế hoạch:** Luật 52/2026/QH16 sửa Bộ luật Lao động, hiệu lực 01/03/2027, đúng tuần bảo vệ. Chỉ 4/150 tình huống có căn cứ thuộc Điều bị sửa, nhãn không đổi. Đã thêm một câu ở 5.11.4, một mục tài liệu tham khảo, câu 26b ở bộ hỏi đáp.
- **Chưa làm:** chưa sửa mã, chưa nạp chỉ mục, chưa gọi mô hình; chưa người nào kiểm nội dung pháp lý của 32 tình huống. Chưa dựng lại docx khoá luận.
- **Kế hoạch 7, việc còn thiếu:** `analysis.votes` có thêm `--answers` để đặt phản biện khác lên câu trả lời của cấu hình bất kỳ; kiểm trên tập phát triển ra đúng số của B4 (6/7 từ chối đúng, 3/21 nhầm). Script chạy đêm có thêm bước 8 in các bảng mô tả. 409 test đạt.
- **Tờ ôn giải thích sơ đồ** (góp ý 3 của Thầy): `docs/bao_ve/giai_thich_so_do.md`, ví dụ `ld_mh_10` và `ld_in_06`.

### 22.5 Viết lại hai kế hoạch, đợt chạy đêm và Kế hoạch 8 (28/12 19:30 – 29/12 00:40)

- **Kế hoạch 7 và 8** viết lại theo lối chia việc nhỏ, mỗi bước có cách kiểm; bản thiết kế chuyển sang `docs/specs/`, của Kế hoạch 7 giữ nguyên từng byte vì phép so đã chốt 18:44, trước câu trả lời đầu tiên trên tập kiểm thử (20:40). Tác giả duyệt cả hai lúc 21:14.
- **Đợt chạy đêm:** đủ 122 câu, 0 lỗi, 0 câu hỏng JSON ở `b4_v2` của gpt-oss, `b4_v2x` với phản biện Qwen và với phản biện gpt-oss, B2 và `b1_wide` của Qwen. B4 của Qwen 80/122; Gemini tự phản biện 61/122 (hết quota miễn phí).
- **Khó khăn chính: DeepInfra hết tiền khoảng 23:13.** Ước chi phí Qwen thấp hơn thực tế: đơn giá mỗi lượt đo trên lượt phản biện ngắn, còn lượt tranh luận dài hơn nhiều. Theo số dư 4,59 USD (23/12) trừ khoảng 1 USD thử nghiệm ngày 28/12, đợt này đã dùng khoảng 3,5 USD, so với ước 1,3–1,5 USD cho cả đợt; khoá không có quyền xem hoá đơn nên chưa đối chiếu được. Không mất câu nào. Đã sửa script để dừng ngay khi hết tiền, và thêm `results/plan7_wait.sh` tự chạy tiếp khi có tiền.
- **Chấm:** 178 lượt DeepSeek, 0,20 USD, còn 2,13 USD. Chỉ chấm lập luận.
- **Số tạm (chưa phải kết luận):** B4 v2 của gpt-oss 72/122 so với B4 69/122; Gemini với phản biện Qwen 92/122 so với 98/122. Mô tả thêm (giám khảo cũ): đặt phản biện Qwen lên câu trả lời B4 bỏ cổng được 99/122, lên câu trả lời rút gọn được 93/122, nên phần tụt đi cùng việc rút gọn chứ không phải việc đổi người phản biện.
- **Qwen trả lời khác hẳn hai mô hình kia:** B2 đúng 86/89, `b1_wide` 80/89, nhưng chỉ từ chối đúng 6/33. Bài dài gấp khoảng 6 lần Gemini. Chưa thấy dấu hiệu giám khảo dễ với câu dài (trong cùng cấu hình câu đúng không dài hơn câu sai; tỉ lệ được chấm đúng khi trích đủ căn cứ là 0,99 so với 0,95 của Gemini). Có một câu giám khảo không nhất quán: `cf_L8_2`, cùng dựa vào Điều 600 mà Gemini bị chấm sai, Qwen được chấm đúng. 7/244 câu lẫn vài chữ Hán.
- **Kế hoạch 8, Task 1–5 xong** ở nhánh `plan8-decrees`: chọn kho bằng `LEGAL_CORPUS`, ghi mã kho vào từng câu trả lời, bảng mã và bộ lọc tác nhân có nghị định, khối thứ bậc đối chiếu luật với văn bản hướng dẫn, bộ phân tích N1–N3. Test 409 → 439 đạt. Với kho cũ, prompt không đổi một byte.
- **Phát hiện khi viết kế hoạch:** hai trong ba tác nhân bị lọc cứng theo bốn luật, nên chỉ thêm văn bản vào kho thì chúng không bao giờ đọc được nghị định. Đã bổ sung vào thiết kế và sửa.
- **Đo truy xuất:** kho cũ ra đúng số đã báo (0,714 và 0,881); kho mở rộng 0,667 và 0,833. Hai tình huống mất một Điều căn cứ (`tm_mh_01`, `cf_D4_2`), danh sách đọc của cả hai có nghị định cùng chủ đề. Số mô tả trên 21 tình huống.
- **Soát lại 32 tình huống nháp** trước khi người duyệt đọc: sửa `dl_ld_06`, `dl_ts_03` (thiếu loại trừ người nuôi con dưới 12 tháng tuổi, điểm d khoản 4 Điều 122 BLLĐ) và `dl_ds_03` (đổi căn nhà thành xe tải, tránh vướng Luật Nhà ở). Bảy Khoản của Nghị định 21/2021 dính tiêu đề tiểu mục của phần sau; đã sửa bộ tách, thêm chốt chặn, nạp lại, đo lại, số không đổi. Phiếu duyệt dựng lại, 26 trang.
- **Chuẩn bị nộp bài:** script đóng gói `docs/nop_bai/dong_goi.py` (test đạt ngay trong gói), đếm trang `docs/thesis/dem_trang.py` (thân bài 90 trang tính cả bảng, đúng 80 trang không tính bảng), `build_docx.py` nhận thêm phụ lục, README bản chính thức. Luật 27, 32, 52/2026 đã đối chiếu bằng mắt với bản gốc có chữ ký, khớp.
- **Chờ tác giả:** nạp DeepInfra; duyệt 32 tình huống dưới luật rồi gửi người học Luật (hạn 04/01); chọn phần cắt để thân bài còn chỗ cho kết quả mới.

### 22.6 Qwen chạy xong, kết quả Kế hoạch 7 (29/12, 03:00 – 03:57)

- **DeepInfra có tiền lại lúc 03:00**, script chờ tự chạy tiếp: B4 (42 câu còn lại), `b4_v2`, B1 của Qwen xong 03:36, chấm xong 03:45 (120 lượt DeepSeek). Đủ 122 câu ở cả năm cấu hình.
- **Kết quả chính:** B2 hơn B1 (+0,360), `b1_wide` hơn B1 (+0,292), B4 trả lời ít hơn B2 khi thiếu dữ kiện (−0,485), đều đạt sau Holm. B4 là cấu hình tốt nhất trên Qwen, 105/122; tính thêm, B4 hơn B2 trên cả tập +0,107 (p 0,007), điều chưa đạt trên Gemini và gpt-oss. B4 v2 trên Qwen 94/122, không nói được là không kém B4.
- **Phát hiện khi kiểm:** Q2 (B2 với `b1_wide`) đạt sát ngưỡng nhờ 6 cụm, trong đó `tm_sh_06` bị tính sai vì Qwen thiếu một dấu ngoặc kép: `parse_json` lấy nhầm mệnh đề con đầu tiên nên câu trả lời thành rỗng mà không báo lỗi. Sửa dấu, chấm lại bằng cùng giám khảo ở tag riêng: Q2 còn 5/0, p 0,063, không đạt. Đã quét mọi lượt gọi: Gemini, gpt-oss và giám khảo không bị, nên số trong khoá luận không đổi. `check_plan7.py` nay đếm cả câu đọc ra rỗng.
- **Kiểm chứng:** đếm lại độc lập từ JSON thô khớp cả tám dòng đã có; mã chạy giống hệt nhau giữa các commit ghi trong vết.
- **Mã:** `docs/thesis/audit_stats.py` gộp phần riêng của gpt-oss thành một hàm dùng cho cả Qwen, số cũ giữ nguyên; `dong_goi.py` thêm tag mới.
- **Chi phí:** DeepSeek 0,10 USD (cả kế hoạch 0,30), còn 2,03 USD. DeepInfra chưa đo được.
- **Tác giả nhắc:** chạy Gemini thì ưu tiên khoá miễn phí, lâu cũng được. Đã kiểm mọi script còn phải chạy: chỉ dùng ba khoá miễn phí.
- **Còn lại:** V2 (60 câu Gemini, sau 15:05), chạy thử Kế hoạch 8 bằng Gemini miễn phí, tác giả đọc kết quả và chọn chỗ cắt.

### 22.7 V2 xong, chạy thử Kế hoạch 8 (29/12, 10:45 – 11:15)

- Tác giả thêm khoá Gemini miễn phí thứ tư (`LLM_API_KEY3`) nên không phải chờ 15:05. 60 câu Gemini tự phản biện chạy 10:46–10:51, chấm 11:00, mọi điểm đã có trong cache nên không tốn thêm DeepSeek.
- **V2:** B4 v2 91/122, B4 98/122, −0,057 [−0,113; 0,000], 3/10 cụm, p 0,092 (Holm 0,277): chưa đủ để nói không kém. p Holm của V1, V3, V4: 0,210; 0,557; 0,526. Cách đọc V1, V3, V4 không đổi.
- **Hội đồng ba phản biện, 2 trong 3 phiếu (mô tả):** 95/122, −0,025 [−0,086; 0,039]; từ chối nhầm 4 so với 10 của B4, từ chối đúng 22 so với 24.
- **Kiểm chứng:** `check_plan7.py` ĐẠT cả chín cấu hình; đếm lại độc lập khớp cả tám phép. Sao lưu ở `~/backups/plan7-2026-12-29/du-v2/`.
- **Kế hoạch 8, Task 6:** chạy thử B4 trên hai ca mẫu với kho mở rộng, 26 lượt gọi miễn phí. Một ca đúng. Ca kia không đọc được Điều 80 NĐ 01/2021: cả ba truy vấn do mô hình viết đều có tên luật nên Điều này đứng hạng 7 và 10, bỏ tên luật thì lên hạng 1. Không chỉnh prompt; ghi thành rủi ro đã biết trước đợt chạy chính.

### 22.8 Đưa kết quả Qwen vào khoá luận (29/12, 11:15 – 11:40)

- **Tác giả đồng ý** viết kết quả Qwen và bản rút gọn của B4 vào khoá luận, chuyển phần gpt-oss và mục 4.6 sang phụ lục. Tác giả cũng đã duyệt 32 tình huống nghị định, thông tư (không sửa) và gửi người học Luật.
- **Khoá luận:** mục 5.10 viết lại cho `Qwen4-35B-A3B` (Bảng 5.19, 5.20), thêm bản rút gọn của B4 (Bảng 5.21, đủ bốn phép V1–V4); Phụ lục A giữ đủ số của gpt-oss; Phụ lục B là nguyên văn mục 4.6 cũ. Sửa theo ở tóm tắt, Abstract, 1.4.2, 1.6.1, 1.8, 3.6.1, 4.1, 5.4.1, 5.6, 5.11, 5.12, 6.1–6.3, danh mục bảng, ký hiệu, tài liệu tham khảo.
- **Khác câu soạn sẵn trong báo cáo Kế hoạch 7:** (1) số tham số của Qwen ghi theo model card, "phần chính 35 tỉ, mỗi token kích hoạt khoảng 3 tỉ" (kho Hugging Face hiện 56,8 tỉ vì có thêm bảng nhúng n-gram 20 tỉ và phần MTP 2 tỉ); (2) "dài gấp sáu lần" chỉ đúng với B2 và B4, đổi thành số Điều trích mỗi câu (7,1 so với 1,8); (3) thêm phép V4 và hội đồng phản biện, vì thiết kế yêu cầu báo đủ; (4) ghi temperature 0 khác mức 1,0 nhà phát hành khuyến nghị.
- **Phát hiện khi viết:** Qwen có lúc viết mã trích dẫn trong dấu `< >` nên bộ chấm không nhận ra (10–15 câu mỗi cấu hình); tính lại thì độ đầy đủ trích dẫn tăng nhiều nhất 0,046, số của B4 và tỉ lệ xử lý đúng không đổi (`results/audit-2026-12-29/ngoac_nhon.py`). Câu của B2, B4 trên Qwen dài gấp 2,4 lần câu của B1; ở cả 12 tổ hợp cấu hình và mô hình, câu bị chấm sai không ngắn hơn câu được chấm đúng. Cả hai đã ghi ở 5.11.3.
- **Kiểm:** dựng docx, pdf 116 trang, 0 cảnh báo; thân bài 80 trang khi bỏ bảng; mọi ô của năm bảng mới khớp file kết quả; 409 test đạt. Bản dựng cũ sao lưu ở `~/backups/khoa-luan-2026-12-28/`.
- **Kèm theo:** bộ hỏi đáp thêm 5 câu (vì sao hai mô hình mở, bản rút gọn, M2, lỗi JSON, độ dài câu), dàn ý slide, readme của gói nộp. `results/locked-m2/model2.md` tính lại với lần chấm mới để trùng Bảng A.2, M1–M4 không đổi.

### 22.9 Đồ thị graphify, quy định số trang, kết phiên (29/12, 11:45 – 12:30)

- **Commit của buổi sáng 29/12:** `main` có `8ce9090` (V2 và hội đồng phản biện), `bb7c400` (Qwen vào khoá luận); nhánh `plan8-decrees` có `0ed3f5c` (chạy thử B4 trên kho mở rộng), `cffa6c7` (tác giả duyệt 32 tình huống).
- **Quy định 80 trang:** tác giả hỏi nguồn. Câu này nằm ở file hướng dẫn trình bày của Trường và ở Quyết định 2284/2020, trang 6 bản scan, mục 2.1; bảng biểu và phụ lục được trừ, hình thì không. Tác giả đồng ý theo mức này.
- **Việc còn lại của khoá luận** đã liệt kê cho tác giả theo lịch đến ngày nộp (HANDOFF 0-I, 0-II). Tác giả hẹn quyết ở phiên sau, **chưa quyết câu nào**.
- **`/graphify . --update`:** 192 file mới hoặc đổi, trích 114 file mã bằng AST và 70 tài liệu, hình bằng ba agent Sonnet (khoảng 686.000 token). Đồ thị 2.488 → 3.149 node, 7.685 cạnh, 161 cụm, không cạnh treo. Bỏ qua hai bản chuyển đổi trùng với phiếu gốc và hai hình trong `figures/old/`. Năm node cũ mất có chủ ý: ba ý không còn trong HANDOFF, hai node chuyển sang Phụ lục B.
- **Thư mục `docs/thesis/figures/thu_phong_cach/`** không còn từ khoảng trưa 29/12; phiên này không xoá, có lẽ tác giả tự dọn.
- **Sao lưu:** `~/backups/phien-2026-12-29/` (137 MB): script chạy và kiểm, sổ ghi và chỉ mục của Kế hoạch 8, docx, pdf, phần tác giả tự sửa ở `chuong3.md`.
- **Gộp thử** `plan8-decrees` vào `main` bằng `git merge-tree`: không xung đột. Chưa gộp.
- **Kết phiên:** không có tiến trình nền. HANDOFF mục 0 viết lại theo dạng: câu chờ quyết, làm gì tiếp, các bước còn lại của Kế hoạch 8, ràng buộc, tra cứu.

## 23. Nhật ký phiên 30/12/2026, 02:35 – 06:09 (tuần đề tài 21: 24/12–30/12)

**Tác giả yêu cầu:** B4 v2 không cải thiện toàn diện thì thử việc nhỏ hơn, làm B4 bớt từ chối nhầm; tiết kiệm đặt lên đầu, đã thử rồi thì báo. Giữa phiên yêu cầu thử thêm cách khác mà vẫn giữ chất lượng các phần còn lại, rồi quyết cách đưa vào khoá luận.

### 23.1 Cổng xác nhận, bản đầu (02:35 – 03:03)

- **Đã thử từ trước (28–29/12), đã báo tác giả:** đổi phản biện của B4 sang Qwen (nhầm 5/89, xử lý đúng 99/122), hội đồng ba phản biện trên B4 v2 (4/89, 95/122), các cách lọc lại danh sách dữ kiện.
- **Ý tưởng:** giữ câu trả lời của B4, chỉ từ chối vì phản biện khi một lượt kiểm riêng cùng báo thiếu, và bỏ lý do xung đột luật khỏi cổng. Chọn trên 377 quyết định ngoài tập kiểm thử (nhầm 24 xuống 8/231, đúng giữ 121/146). Chốt trước ở `a2ff290`, bổ sung `29d1e8d`.
- **Kết quả, tập kiểm thử:** Gemini nhầm 10 xuống 3/89, đúng 24 xuống 22/33, xử lý đúng 98 lên 101/122 (p 0,453). Qwen, chỉ bỏ lý do xung đột: nhầm 4 xuống 1/89, 105 lên 108/122. gpt-oss: nhầm 12 xuống 7/89, đúng 19 xuống 17/33, 69 xuống 68/122, **không đạt** tiêu chí chốt trước vì năm câu mở lại chỉ một câu đúng. Gộp ba mô hình 272 lên 277/366 (p 0,508).
- Báo cáo: `docs/plans/2026-12-30-cong-xac-nhan-ket-qua.md` (`f7e2f36`, `0e8d0e3`). Đây là các commit cuối trên `main`.
- **Tác giả hỏi** xung đột luật có phải lý do B4 cũ kém đi không. Trả lời: không, trên Gemini lý do này không chặn câu nào; nguyên nhân chính là phản biện đòi dữ kiện không cần thiết. Chỉ trên Qwen nó mới đáng kể (3 trong 4 lần).

### 23.2 Đưa cổng vào thiết kế Kế hoạch 8 (03:03 – 03:16)

- Từ đây làm trong worktree `.worktrees/plan8`, nhánh `plan8-decrees`, đã gộp `main` vào (`4a8e816`).
- Cấu hình `b4_xn`, viết test trước (439 → 446 đạt, `b8be156`); prompt trùng từng byte với bản đã thử, phát lại 15/15 quyết định từ cache; hai ca mẫu chạy trọn trên kho mở rộng. Cách đọc chốt trong thiết kế khi 32 tình huống chưa đóng băng (`5535522`). **Chưa chạy mô hình trên tình huống nào trong 32.** Script chạy chuyển sang `data/duoi_luat/run_nd.sh` để có trong git.
- **Điều cần để ý khi đọc kết quả Kế hoạch 8:** cổng chỉ hỏi dữ kiện đã đủ chưa, không hỏi văn bản đã đủ chưa, nên trên kho cũ nó có thể làm tăng câu trả lời sai.

### 23.3 Cổng "hai nguồn", bản cuối (03:16 – 04:37)

- **Phát hiện chính:** ngoài tập kiểm thử, 59/59 lần B4 tự từ chối đúng được phản biện độc lập đồng ý, còn 4 lần tự từ chối nhầm chỉ 1. Vì vậy bắt mọi lần từ chối, kể cả tự từ chối, phải có nguồn thứ hai.
- **Bộ kiểm mới 86 bản:** 53 tình huống trả lời được (viết 28/12, B4 của Gemini chưa chạy) và 33 bản xoá lặng lẽ đúng một dữ kiện. Chốt trước ở `62f7673`, chạy khoảng 40 phút bằng khoá miễn phí. B4 đúng 21/33, nhầm 10/53. Bản hỏi một lần hụt điều kiện (đúng 20); bản hỏi tối đa ba lần đạt (đúng 23, nhầm 5). Khai chỗ lệch ở `8ea1010` rồi mới mở tập kiểm thử.
- **Tập kiểm thử:** Gemini nhầm 10 xuống 1/89, đúng 24 xuống 22/33, xử lý đúng 98 lên 103/122 (chấm bù 2 câu, đều đúng). Qwen (chốt trước ở `ed1c1b5`) đạt điều kiện lặp lại: nhầm 4 xuống 0/89, đúng giữ 22/33, 105 lên 109/122, phần lớn nhờ bỏ lý do xung đột. Gộp hai mô hình 203 lên 212/244 (p 0,092).
- **Mã:** `b4_xn` đổi sang cổng này (`a133bc0`), test 454 đạt, phát lại 86/86 từ cache. Đếm lại độc lập từ JSON thô khớp. Báo cáo: `docs/plans/2026-12-30-cong-hai-nguon-ket-qua.md` (`0bd290c`, `5c8c0af`).

### 23.4 Có thay B4 chính bằng bản này không (sau 04:37)

- **Trả lời tác giả:** không thay trong kết quả chính, vì cổng ra đời sau khi xem tập kiểm thử, còn bài nói phép thử chốt trước và chạy một lần; ghi là phiên bản đề xuất cuối cùng thì được. Muốn có số chính thức thì cần bộ mới, chạy B1, B2, B4 và bản mới; bộ 150 tình huống cũ không phải chạy lại. Lực kiểm định: khoảng 100 tình huống trả lời được cho từ chối nhầm (0,89), khoảng 400 cho tỉ lệ xử lý đúng (0,75).
- **Tác giả quyết:** làm theo hướng đó, bỏ B4 v2 khỏi bài, bỏ tiểu kết mọi chương; bộ tình huống mới để sau khi nộp.

### 23.5 Sửa khoá luận (xong lúc 05:27)

- **Bỏ:** đoạn B4 v2 ở 5.10, Bảng 5.21 cũ, phần nhắc ở 6.3; tiểu kết 2.6, 3.8, 4.6, 5.12 (bản hướng dẫn trình bày của Trường không yêu cầu). Câu khai lợi thế ở Tầng 2 của mục 4.6 chuyển sang 4.5.1.
- **Thêm và sửa:** mục 5.10.2 và Bảng 5.21 mới (`docs/thesis/gate_stats.py`), 5.10.1, 5.11.1, 4.4.6, 1.4.2, 1.6.1, 6.1, 6.3, tóm tắt, Abstract, danh mục bảng; bộ hỏi đáp (câu 2b, 2c, 2d), dàn ý slide, tờ giải thích sơ đồ, readme và script đóng gói. Bảy commit `9930859`..`debf944`.
- **Kiểm:** dựng docx 0 cảnh báo, 115 trang, thân bài 78 trang khi bỏ bảng (trước là 80); mọi tham chiếu mục, bảng, hình đều đúng; trùng 8 từ với DACNTT không tăng; đã xem bằng mắt các trang đổi. Lỗi tự bắt được khi soát: câu "giữ 6 trong 8 lần đúng" ở 6.1.2 là số của cổng bản đầu, đã sửa thành 7.
- **Chưa kiểm:** chưa mở bằng Word thật; chưa đóng gói thử lại vì dữ liệu thô nằm ở thư mục chính.

### 23.6 Chi phí, khó khăn, so với kế hoạch

- **Chi phí:** khoảng 1.500 lượt Gemini miễn phí (0 đồng); 16 lượt gpt-oss và 46 lượt Qwen qua DeepInfra (ước dưới 0,11 USD, khoá không xem được số dư); chấm 14 câu bằng DeepSeek, số dư còn khoảng 2,03 USD. Tác giả duyệt trước cả hai lần chi (0,02 và 0,13 USD). Không dùng agent.
- **Khó khăn:** cách này phụ thuộc vào chất lượng câu trả lời của mô hình nên không có lợi trên gpt-oss; 10/33 bản khuyết của bộ kiểm mới không nguồn nào bắt được; bước tìm luật chạy bằng CPU, mỗi tiến trình cần gần 4 GB nên chỉ chạy được một.
- **Bẫy kỹ thuật:** đừng đặt file tạm tên `select.py`, nó che thư viện chuẩn; lượt gọi từng trả JSON hỏng không có trong cache nên phát lại phải cho máy khách giả trả rỗng.
- **So với kế hoạch tuần 21:** việc làm thêm, không đổi lịch. Vẫn chờ: tác giả đọc khoá luận, hai phiếu của người học Luật.

### 23.7 Kết phiên (06:09)

- Tác giả dừng phiên vì sắp hết ngữ cảnh, **chưa quyết câu nào** đang chờ (HANDOFF 0-I: P, Q, A, B, D, E, F, G, H, J, K, R), trong đó có việc gộp nhánh. Bản mới nhất của khoá luận và HANDOFF vì vậy nằm ở nhánh `plan8-decrees`, không ở `main`.
- Quét 34 commit chưa push: không lộ khoá API hay giá trị bí mật nào trong `.env`. Tác giả tự push `main` và `plan8-decrees`.
- Sao lưu: `~/backups/cong-xac-nhan-2026-12-30/`, `cong-hai-nguon-2026-12-30/`, `khoa-luan-2026-12-30/`.
