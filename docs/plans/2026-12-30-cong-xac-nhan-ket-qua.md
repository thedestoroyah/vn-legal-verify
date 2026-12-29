# Cổng "xác nhận trước khi từ chối": bớt từ chối nhầm cho B4 (30/12/2026)

> **Trạng thái:** xong phần không tốn tiền. Còn thiếu gpt-oss và điểm của ba câu Qwen, chờ tác giả đồng ý chi khoảng 0,02 USD. Chưa đưa vào khoá luận, chưa sửa mã trong `legal_verify/`. Quy tắc và cách đọc chốt trước ở `results/v2-thu-huong/CHOT_TRUOC_CONG_XAC_NHAN.md` (commit `a2ff290`).

## 1. Kết luận ngắn

Trên Gemini, đòi thêm một lượt kiểm độc lập xác nhận trước khi từ chối thì từ chối nhầm giảm từ 10 xuống 3/89, từ chối đúng giảm từ 24 xuống 22/33, xử lý đúng tăng từ 98 lên 101/122. Lượt kiểm chỉ chạy ở 15/122 tình huống. Mức tăng 3 câu **chưa có ý nghĩa thống kê** (5/2 cụm, p = 0,453) và phép thử không mù (mục 5).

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
| Qwen | **Cổng mới (chỉ bỏ lý do xung đột)** | 22/33 | 1/89 | 105–108/122 | ba câu mở lại chưa chấm |
| Qwen | Xác nhận bằng phản biện độc lập | 13/33 | 0/89 | 96–100/122 | mất 9 lần từ chối đúng |
| gpt-oss | B4 | 19/33 | 12/89 | 69/122 | |
| gpt-oss | Chỉ bỏ lý do xung đột | 19/33 | 11/89 | 69–70/122 | |
| gpt-oss | **Cổng mới** | chưa chạy | chưa chạy | chưa chạy | cần 16 lượt gọi |

- **Trên Gemini, cổng cũ chặn thêm 8 lần đúng và 7 lần nhầm; cổng mới giữ 6 lần đúng và bỏ cả 7 lần nhầm.** Trong 7 câu được mở lại, 5 câu trả lời đúng (`cf_T4_1`, `cf_D5_1`, `cf_D3_2`, `ds_mh_04`, `dn_mh_06`), 2 câu sai (`cf_L8_2`, `ld_mh_01`).
- **Hai lần từ chối đúng bị mất:** `ld_in_07`, `dn_in_06`. Ở cả hai, lượt kiểm có viết ra hai nhánh nhưng vẫn không từ chối.
- **Ba lần từ chối nhầm còn lại** (`ds_mh_02`, `dn_mh_04`, `cf_T3_2`) do bản tổng hợp tự từ chối, cổng không can thiệp được.
- **Độ ổn định:** gọi lại hai lần, 7 câu mở lại không đổi; `ld_in_07` đổi một lần, nên xử lý đúng là 101, 101, 102. Biến thể ở dòng thứ tư mất lợi thế khi gọi lại (`ds_in_08` đổi cả hai lần), vì vậy không đề xuất.
- **Số câu trả lời sai** tăng từ 14 lên 18 (B2: 26): hai câu mở lại bị sai và hai tình huống thiếu dữ kiện nay được trả lời.

Tính thêm sau khi thấy kết quả, p chưa hiệu chỉnh, Gemini: với B2 trên cả tập +0,057 [+0,008; +0,109], 9/2, p = 0,065; tỉ lệ trả lời khi thiếu dữ kiện 0,333 so với 0,545 của B2 (0/7, p = 0,016), độ phủ 0,966 so với 0,978.

## 5. Giới hạn

- **Không phải phép thử mù.** Quy tắc chọn bằng dữ liệu khác, nhưng cả hướng này lẫn prompt của lượt kiểm (viết 28/12) ra đời khi đã biết các lỗi từ chối nhầm ở mục 5.7 của khoá luận. Trên Qwen, lợi ích của việc bỏ lý do xung đột đã thấy trước ở mục 5.10.
- Trên Gemini tối đa chỉ có thể thêm 5 câu đúng, nên không thể đạt p < 0,05 dù kết quả tốt đến đâu.
- Cổng mới chỉ có thể bớt từ chối, nên từ chối nhầm giảm là điều chắc chắn theo cách xây dựng; điều đáng xem là nó chỉ mất 2 trong 8 lần từ chối đúng.
- Điểm lấy từ giám khảo cũ cho cả hai bên. Các bộ tự soạn chưa có người học Luật duyệt.

## 6. Đề nghị

1. Chi khoảng 0,02 USD để đủ ba mô hình: 16 lượt gpt-oss (DeepInfra) và tối đa 12 lượt chấm (DeepSeek: 3 câu Qwen, tối đa 9 câu gpt-oss).
2. Phép thử mù duy nhất có sẵn là 32 tình huống nghị định, thông tư của Kế hoạch 8. Thêm cổng mới vào đó như một phân tích mô tả thì chỉ tốn vài lượt Gemini miễn phí, nhưng phải ghi vào thiết kế trước khi đóng băng.
3. Khoá luận giữ B4 như đã đăng ký. Nếu đưa vào thì một đoạn ngắn ở 5.10 hoặc 6.3, ghi rõ là thăm dò.

## 7. Chạy lại

`PYTHONPATH=. .venv/bin/python results/v2-thu-huong/ma_va_du_lieu/cong_moi.py` (vài giây, không gọi API). Lượt kiểm: `xac_nhan.py`; gọi lại: `xac_nhan_lap.py`. Chi phí: 0 đồng, 18 lượt Gemini miễn phí cho phép thử và 36 lượt gọi lại để kiểm độ ổn định (phần gọi lại nằm ngoài mức 20 lượt đã chốt).
