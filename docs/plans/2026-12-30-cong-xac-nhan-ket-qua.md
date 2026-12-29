# Cổng "xác nhận trước khi từ chối": bớt từ chối nhầm cho B4 (30/12/2026)

> **Đã có bản tốt hơn cùng ngày:** cổng "hai nguồn", `2026-12-30-cong-hai-nguon-ket-qua.md`; cấu hình `b4_xn` trong mã nay là bản đó. File này giữ kết quả của bản đầu.
>
> **Trạng thái:** xong cả ba mô hình (30/12, 03:03). Chưa đưa vào khoá luận. B4 không đổi; cổng mới có trong mã dưới tên cấu hình riêng `b4_xn`. Quy tắc và cách đọc chốt trước ở `results/v2-thu-huong/CHOT_TRUOC_CONG_XAC_NHAN.md` (commit `a2ff290`, bổ sung `29d1e8d` trước khi chạy gpt-oss).

## 1. Kết luận ngắn

**Cổng mới bớt được từ chối nhầm, nhưng chưa chứng minh được là làm B4 xử lý đúng nhiều hơn.** Gộp ba mô hình: từ chối nhầm 26 xuống 11/267, từ chối đúng 65 xuống 61/99, xử lý đúng 272 lên 277/366 (+0,014 [−0,005; +0,036], 6/3 cụm, p = 0,508).

Gemini (98 lên 101) đạt tiêu chí đã chốt trước, Qwen (105 lên 108) đúng dự đoán. **gpt-oss không đạt tiêu chí:** xử lý đúng 69 xuống 68, từ chối nhầm 12 xuống 7 trong khi mức chốt là 6 trở xuống. Phép thử cũng không mù (mục 5), nên giữ B4 như hiện tại.

## 2. Những cách đã thử trước đó (Gemini, tập kiểm thử)

| Cách | Từ chối nhầm (89) | Từ chối đúng (33) | Xử lý đúng (122) |
|---|---|---|---|
| B4 | 10 | 24 | 98 |
| B4 bỏ cổng | 3 | 16 | 95 |
| B4, đổi phản biện sang Qwen | 5 | 22 | 99 |
| B4 v2 | 7 | 21 | 91 |
| B4 v2, Qwen phản biện | 3 | 19 | 92 |
| B4 v2, hội đồng 2 trong 3 | 4 | 22 | 95 |
| **B4, cổng mới** | **3** | **22** | **101** |

Khi bỏ cổng, B4 trả lời đúng 79/89 còn B4 v2 74–75/89 (tuỳ phiên bản giám khảo), nên lần này giữ câu trả lời của B4 và chỉ đổi cổng. Ba dòng B4 v2 chấm bằng giám khảo mới; B4 được 98/122 ở cả hai phiên bản. Các cách lọc lại danh sách dữ kiện của phản biện đã thử và bỏ ngày 28/12 (`2026-12-28-b4-v2-nghien-cuu.md`, mục 5).

## 3. Quy tắc

- **Cổng cũ:** từ chối khi bản tổng hợp tự từ chối, phản biện nêu dữ kiện thiếu, hoặc khối thứ bậc còn báo xung đột.
- **Cổng mới:** từ chối khi bản tổng hợp tự từ chối, hoặc khi phản biện nêu dữ kiện thiếu **và** một lượt kiểm riêng cũng kết luận là thiếu. Xung đột thứ bậc không còn là lý do từ chối.
- **Lượt kiểm riêng** đọc đoạn trích của cả ba tác nhân, không thấy tranh luận, và phải kiểm điều kiện của luật trước khi kết luận. Phản biện trong tranh luận chỉ đọc 5 đoạn của chính nó.
- **Chỉ bật cho mô hình mà phản biện có báo thừa trên tập phát triển:** Gemini và gpt-oss bật, Qwen tắt.

Bằng chứng ngoài tập kiểm thử, ba mô hình gộp lại (377 quyết định): từ chối nhầm 24 xuống 8/231, từ chối đúng giữ 121/146, 11 cụm tốt hơn, 0 cụm xấu hơn. Riêng bốn bộ không dùng để chỉnh prompt: nhầm 12 xuống 4/156, đúng giữ 96/112.

## 4. Kết quả trên tập kiểm thử

| Mô hình | Cổng | Từ chối đúng | Từ chối nhầm | Xử lý đúng | Chênh với B4 |
|---|---|---|---|---|---|
| Gemini | B4 | 24/33 | 10/89 | 98/122 | |
| Gemini | **Cổng mới (phép so chính)** | 22/33 | 3/89 | 101/122 | +0,025 [−0,016; +0,068], 5/2, p = 0,453 |
| Gemini | Xác nhận bằng phản biện độc lập | 22/33 | 7/89 | 98/122 | 0,000, 2/2 |
| Gemini | Thêm cả khi chỉ phản biện độc lập báo | 23/33 | 3/89 | 102/122 | +0,033 [−0,008; +0,081], 6/2, p = 0,289 |
| Qwen | B4 | 22/33 | 4/89 | 105/122 | |
| Qwen | **Cổng mới (chỉ bỏ lý do xung đột)** | 22/33 | 1/89 | 108/122 | +0,025 [0,000; +0,056], 3/0, p = 0,250 |
| Qwen | Xác nhận bằng phản biện độc lập | 13/33 | 0/89 | 99–100/122 | mất 9 lần từ chối đúng; một câu chưa chấm |
| gpt-oss | B4 | 19/33 | 12/89 | 69/122 | |
| gpt-oss | Chỉ bỏ lý do xung đột | 19/33 | 11/89 | 69/122 | 0,000 |
| gpt-oss | **Cổng mới** | 17/33 | 7/89 | 68/122 | −0,008 [−0,025; 0,000], 0/1, p = 1,0 |
| gpt-oss | Xác nhận bằng phản biện độc lập | 17/33 | 5/89 | 70/122 | +0,008 [−0,025; +0,047], 3/2, p = 1,0 |
| **Gộp** | **Cổng mới** | 65 → 61/99 | 26 → 11/267 | 272 → 277/366 | +0,014 [−0,005; +0,036], 6/3, p = 0,508 |

- **Trên Gemini, cổng cũ chặn thêm 8 lần đúng và 7 lần nhầm; cổng mới giữ 6 lần đúng và bỏ cả 7 lần nhầm.** Trong 7 câu được mở lại, 5 câu trả lời đúng (`cf_T4_1`, `cf_D5_1`, `cf_D3_2`, `ds_mh_04`, `dn_mh_06`), 2 câu sai (`cf_L8_2`, `ld_mh_01`).
- **Hai lần từ chối đúng bị mất:** `ld_in_07`, `dn_in_06`. Ở cả hai, lượt kiểm có viết ra hai nhánh nhưng vẫn không từ chối.
- **Ba lần từ chối nhầm còn lại** (`ds_mh_02`, `dn_mh_04`, `cf_T3_2`) do bản tổng hợp tự từ chối, cổng không can thiệp được.
- **Độ ổn định:** gọi lại hai lần, 7 câu mở lại không đổi; `ld_in_07` đổi một lần, nên xử lý đúng là 101, 101, 102. Biến thể ở dòng thứ tư mất lợi thế khi gọi lại (`ds_in_08` đổi cả hai lần), vì vậy không đề xuất.
- **Số câu trả lời sai:** Gemini 14 lên 18, Qwen giữ 13, gpt-oss 41 lên 47.
- **Qwen:** cả ba câu mở lại đều đúng (`cf_T4_1`, `tm_mh_03`, `cf_D3_1`), không mất lần từ chối đúng nào và không tốn thêm lượt gọi. Đây là phần lợi chắc nhất, nhưng đã biết trước từ mục 5.10.
- **Vì sao gpt-oss không lợi:** năm câu được mở lại chỉ một câu đúng. Khi đã trả lời, gpt-oss đúng 50/77 câu, Gemini 74/79, Qwen 83/85. Bớt từ chối nhầm chỉ giúp khi bản thân câu trả lời đáng tin. Lượt kiểm còn giữ lại hai câu vốn trả lời đúng (`cf_D4_1`, `ld_mh_03`) và bỏ mất hai lần từ chối đúng (`ld_in_04`, `dn_in_08`).
- **So với dự đoán ghi trước:** Gemini và Qwen đúng; gpt-oss sai ở từ chối nhầm (đoán 4–6, thực tế 7) và xử lý đúng (đoán 70–73, thực tế 68).

Tính thêm sau khi thấy kết quả, p chưa hiệu chỉnh, Gemini: với B2 trên cả tập +0,057 [+0,008; +0,109], 9/2, p = 0,065; tỉ lệ trả lời khi thiếu dữ kiện 0,333 so với 0,545 của B2 (0/7, p = 0,016), độ phủ 0,966 so với 0,978.

## 5. Giới hạn

- **Không phải phép thử mù.** Quy tắc chọn bằng dữ liệu khác, nhưng cả hướng này lẫn prompt của lượt kiểm (viết 28/12) ra đời khi đã biết các lỗi từ chối nhầm ở mục 5.7 của khoá luận. Trên Qwen, lợi ích của việc bỏ lý do xung đột đã thấy trước ở mục 5.10.
- Trên Gemini tối đa chỉ có thể thêm 5 câu đúng, nên không thể đạt p < 0,05 dù kết quả tốt đến đâu.
- Cổng mới chỉ có thể bớt từ chối, nên từ chối nhầm giảm là điều chắc chắn theo cách xây dựng; điều đáng xem là trên Gemini nó chỉ mất 2 trong 8 lần từ chối đúng mà cổng cũ thêm.
- Gemini chấm bằng giám khảo cũ, Qwen và gpt-oss bằng giám khảo mới; trong mỗi mô hình, hai bên cùng một phiên bản. Lượt kiểm của gpt-oss chỉ gọi một lần, mà mô hình này không tất định. Các bộ tự soạn chưa có người học Luật duyệt.

## 6. Đề nghị

1. Giữ B4 và cổng hiện tại làm cấu hình đề xuất. Không chỉnh thêm trên tập kiểm thử: mỗi lần chọn lại quy tắc theo kết quả ở đây là một lần khớp quá mức.
2. Phép thử mù duy nhất có sẵn là 32 tình huống nghị định, thông tư của Kế hoạch 8. **Đã thêm 30/12 (tác giả đồng ý):** cấu hình `b4_xn`, cách đọc chốt trước ở phần "Phân tích phụ" của `docs/specs/2026-12-28-plan8-nghi-dinh-thong-tu-design.md`; chạy cùng Kế hoạch 8 sau khi có phiếu người học Luật.
3. Nếu đưa vào khoá luận thì chỉ một, hai câu ở 6.3, ghi rõ là thăm dò và nêu cả kết quả gpt-oss.

## 7. Chạy lại

`PYTHONPATH=. .venv/bin/python results/v2-thu-huong/ma_va_du_lieu/cong_moi.py` (vài giây, không gọi API). Lượt kiểm: `xac_nhan.py`; gọi lại: `xac_nhan_lap.py`. Phần Gemini: 0 đồng, 18 lượt Gemini miễn phí cho phép thử và 36 lượt gọi lại để kiểm độ ổn định (phần gọi lại nằm ngoài mức 20 lượt đã chốt).

Phần trả phí (tác giả đồng ý 30/12): 16 lượt gpt-oss (`xac_nhan_oss.py`) và chấm 11 câu ở tag riêng `locked-q4-cong`, `locked-m2-cong` (`chuan_bi_cham.py`), trong đó 3 câu lấy từ cache. Số dư DeepSeek trước và sau đều báo 2,03 USD; DeepInfra không đo được, ước dưới 0,01 USD.
