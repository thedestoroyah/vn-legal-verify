# Kết quả Kế hoạch 6 (chờ tác giả xem trước khi viết vào khoá luận)

Chạy 23/12/2026, 01:22–04:24. Thiết kế và cách đọc chốt trước ở `2026-12-22-plan6-k11-and-rejudge.md`. Bảng đầy đủ: `results/locked-v1-k11/k11.md` (gitignore), sao lưu `~/backups/plan6-2026-12-23/`.

## 1. Một truy vấn đọc nhiều đoạn, hay ba tác nhân tự tìm?

Tỉ lệ xử lý đúng trên 89 tình huống trả lời được, cùng một phiên bản giám khảo, Holm trên hai phép thử.

| Mã | So sánh (A với B) | A | B | A − B [CI 95%] | Cụm A/B | p | p Holm | Đạt |
|---|---|---|---|---|---|---|---|---|
| K1 | Một truy vấn k = 11 với k = 5 | 0,719 | 0,640 | +0,079 [0,000; 0,165] | 11/4 | 0,119 | 0,186 | không |
| K2 | B1 đọc rộng với một truy vấn k = 11 | 0,831 | 0,719 | +0,112 [0,000; 0,222] | 16/7 | 0,093 | 0,186 | không |

| Cấu hình | Đoạn | Điều | Điều căn cứ có trong prompt | Trả lời khi thiếu dữ kiện | Từ chối nhầm |
|---|---|---|---|---|---|
| Một truy vấn, k = 5 | 5,0 | 3,6 | 0,678 | 22/33 | 9/89 |
| Một truy vấn, k = 11 | 11,0 | 8,0 | 0,773 | 22/33 | 6/89 |
| B1 đọc rộng (ba truy vấn) | 10,7 | 7,9 | 0,912 | 25/33 | 1/89 |

**Đọc theo quy tắc đã chốt (K1 không đạt, K2 không đạt):** thực nghiệm chưa tách được hai yếu tố; khoá luận giữ cách viết trung tính. Dự đoán ghi trước là "K1 không đạt, K2 đạt": phần K2 sai.

**Phải sửa trong bài dù cách viết giữ trung tính.** Đoạn cuối mục 5.9 đang nói lợi ích "có vẻ đến từ truy vấn và bộ lọc luật theo góc nhìn hơn là từ số đoạn", dựa trên tập phát triển (độ phủ 0,714 ở cả k = 5 và 11). Trên tập kiểm thử, tăng k nâng độ phủ từ 0,678 lên 0,773, nên câu đó không còn đứng được. Độ phủ của ba truy vấn vẫn cao hơn với cùng số Điều (0,912), nhưng phần chênh lệch về câu trả lời đúng chưa có ý nghĩa thống kê.

## 2. Kết luận có đổi khi đổi phiên bản giám khảo không?

Cùng câu trả lời, chỉ đổi giám khảo; p chưa hiệu chỉnh. **Không mục nào bị coi là đổi** theo quy tắc chốt trước.

| Mã | So sánh | n | Giám khảo mới: A − B [CI 95%], cụm, p | Bản gốc: A − B, cụm, p |
|---|---|---|---|---|
| J1 | B2 với B1 | 89 | +0,247 [0,125; 0,368], 26/6, 0,0005 | +0,247, 25/5, 0,0003 |
| J2 | B2 với B1 đọc rộng | 89 | +0,056 [0,011; 0,108], 5/0, 0,063 | +0,045, 4/0, 0,125 |
| J3 | B1 đọc rộng với B1 | 89 | +0,191 [0,069; 0,310], 24/8, 0,007 | +0,202, 22/5, 0,0015 |
| J4 | B4 với B2 | 122 | +0,033 [−0,033; 0,094], 10/6, 0,455 | +0,033, 10/6, 0,455 |
| J5 | B4 với B1 | 122 | +0,246 [0,146; 0,344], 31/6, < 0,001 | +0,246, 30/5, < 0,001 |

- Nhãn suy luận đổi 9/334 lượt chấm (B1 2/80, B1 đọc rộng 3/88, B2 2/87, B4 2/79).
- Tỉ lệ trích đủ Điều mà bị chấm sai trên Gemini theo giám khảo mới vẫn là 2–9%. Vậy chênh lệch với 22–29% của `gpt-oss-120b` không phải do phiên bản giám khảo.
- H2 và H3 chưa được kiểm lại (không chấm lại B1+, B3, B4 bỏ thứ bậc). H4 và M4 không dùng giám khảo.

## 3. Kiểm chứng và chi phí

- Gemini không đổi hành vi so với lần chạy 17/11: 0/28 tình huống lệch, dao động sẵn có 0/28.
- 122/122 câu, không câu hỏng; năm đoạn đầu trùng B1 ở mọi tình huống. Không lỗi giám khảo; mọi dòng một phiên bản, kiểm lại sau khi chấm vẫn đúng phiên bản đó.
- `results/locked-v1` và `locked-v1-x` khớp bản sao lưu.
- Chấm tốn 2,07 USD (số dư DeepSeek 4,56 → 2,49 USD).

## 4. Câu đề nghị cho khoá luận (Task 5)

**Mục 5.9, thay đoạn cuối "Tập đoạn trích này khác của B1…":**

> Tập đoạn trích này khác của B1 ở cả số đoạn lẫn cách tìm. Để tách hai yếu tố, đề tài chạy thêm RAG cơ bản với k = 11, xấp xỉ số đoạn của B1 đọc rộng, và chốt trước hai phép so sánh K1, K2 (Bảng 5.17). Tăng k từ 5 lên 11 nâng tỉ lệ Điều căn cứ có trong prompt từ 0,678 lên 0,773; ba truy vấn của ba tác nhân đạt 0,912 với cùng khoảng 8 Điều. Về câu trả lời, cả hai chênh lệch đều dương nhưng chưa có ý nghĩa thống kê: +0,079 khi tăng số đoạn (K1, p Holm 0,186) và +0,112 khi đổi sang ba truy vấn (K2, p Holm 0,186). Thực nghiệm vì vậy chưa tách được phần của số đoạn với phần của cách tìm. Hai giới hạn cần lưu ý: K2 gộp cả góc nhìn, truy vấn do mô hình viết và bộ lọc luật; bộ truy xuất chỉ xếp hạng lại 10 ứng viên đầu, nên đoạn thứ 11 lấy theo thứ hạng gộp.

**Mục 5.4, thêm vào cuối "Độ nhạy":**

> Nhà cung cấp đã đổi phiên bản giám khảo sau lần chấm chính, nên đề tài chấm lại câu trả lời của B1, B1 đọc rộng, B2 và B4 bằng phiên bản mới. Nhãn suy luận đổi ở 9/334 lượt chấm. Chênh lệch giữa B2 và B1 vẫn là +0,247 (26/6 cụm), giữa B4 và B1 vẫn là +0,246 (31/6 cụm). H2 và H3 chưa được kiểm lại theo cách này; H4 không phụ thuộc giám khảo.

**Bảng 5.20:** thay phía Gemini bằng bản chấm lại, để cả bảng dùng một phiên bản giám khảo. Chỉ hai ô của B1 đọc rộng đổi: toàn tập 0,680 → 0,672, một bước 0,958 → 0,917.

**Mục 5.10 "Trích dẫn và suy luận":** bỏ câu "Hai con số do hai phiên bản giám khảo chấm, nên không quy hết chênh lệch cho mô hình", thay bằng "Chấm lại phía Gemini bằng cùng phiên bản giám khảo, tỉ lệ vẫn là 2–9%."

Các chỗ khác (1.4.2, 6.2, 6.3 hướng 2, ký hiệu) sửa theo Task 5 của kế hoạch. Câu "phần lớn mức tăng đến từ tập đoạn trích mà ba tác nhân tự truy xuất" giữ nguyên, vì X2 không đổi.
