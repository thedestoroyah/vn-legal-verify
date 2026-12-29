# PHỤ LỤC A. KẾT QUẢ TRÊN MÔ HÌNH GPT-OSS-120B

Phụ lục này ghi đủ kết quả khi chạy lại B1, B1 dùng đoạn trích của B2, B2 và B4 trên tập kiểm thử bằng `gpt-oss-120b`, mô hình mã nguồn mở đầu tiên được dùng để kiểm lại các kết luận trên Gemini (mục 5.10). Đây là thực nghiệm bổ sung, chạy sau khi đã thấy kết quả tập kiểm thử. Bốn phép so sánh M1–M4, phương pháp và quy tắc đọc giống mục 5.10 và được chốt trước khi chạy.

**Mô hình.** `gpt-oss-120b` của OpenAI (2025) được gọi qua dịch vụ DeepInfra. Mô hình này khác họ với cả mô hình chính lẫn giám khảo, và có trọng số công khai nên người khác chạy lại được. Khác với `gemini-3.1-flash-lite`, nó sinh một đoạn suy luận trước câu trả lời; pipeline chỉ đọc phần câu trả lời.

**Những gì giữ nguyên.** Prompt, bộ truy xuất, k = 5, τ = 0, temperature 0 và tập tình huống giống lần chạy chính; prompt không được chỉnh theo mô hình mới. Tập Điều của B1 dùng đoạn trích của B2 trùng B2 ở cả 122 tình huống. Vết tranh luận của B4 trùng B2 ở 107/122 tình huống (lần chạy chính: 118/122), vì một số lượt được sinh lại. Bỏ các tình huống lệch, kết quả của M4 dưới đây không đổi (−0,323, 0/10 cụm).

**Giám khảo.** Nhà cung cấp đã cập nhật mô hình giám khảo trước lần chấm này (Bảng 5.3), và độ khớp của phiên bản mới với người chưa được đo. Cả bốn cấu hình được chấm bằng phiên bản mới, nên các phép so sánh M1–M4 không bị ảnh hưởng bởi việc đổi phiên bản. Phía Gemini của Bảng A.2 lấy từ lần chấm lại bằng cùng phiên bản này (mục 5.4); cột Gemini của Bảng A.1 giữ số của lần chấm chính.

**Bảng A.1.** Bốn phép so sánh trên gpt-oss-120b (tập kiểm thử)

| Mã | So sánh (A với B) | Chỉ số, tập | A | B | A − B [CI 95%] | Cụm A/B | p Holm | Kết luận | Trên Gemini |
|---|---|---|---|---|---|---|---|---|---|
| M1 | B2 với B1 | xử lý đúng, trả lời được | 0,584 | 0,506 | +0,079 [−0,048; 0,202] | 19/13 | 0,754 | Chưa lặp lại được | +0,247 (H1, ủng hộ) |
| M2 | B2 với B1 dùng đoạn trích của B2 | xử lý đúng, trả lời được | 0,584 | 0,618 | −0,034 [−0,129; 0,054] | 7/10 | 0,754 | Không phát hiện đóng góp riêng của các vòng trao đổi | +0,045 (X1, không đạt) |
| M3 | B1 dùng đoạn trích của B2 với B1 | xử lý đúng, trả lời được | 0,618 | 0,506 | +0,112 [−0,011; 0,233] | 21/11 | 0,331 | Chưa lặp lại được | +0,202 (X2, đạt) |
| M4 | B4 với B2 | tỉ lệ trả lời, thiếu dữ kiện | 0,424 | 0,727 | −0,303 [−0,455; −0,152] | 0/10 | 0,008 | **Đạt: B4 từ chối nhiều hơn** | −0,273 (H4.a) |

**Bảng A.2.** Tỉ lệ xử lý đúng của bốn cấu hình trên gpt-oss-120b và Gemini (mô tả; cùng một phiên bản giám khảo)

| Cấu hình | Toàn tập (122) | Một bước (24) | Nhiều bước (32) | Xung đột (33) | Thiếu dữ kiện (33) | Câu hỏng định dạng | Lượt gọi |
|---|---|---|---|---|---|---|---|
| B1 | 0,451 / 0,557 | 0,625 / 0,792 | 0,500 / 0,594 | 0,424 / 0,576 | 0,303 / 0,333 | 0 | 1,0 |
| B1 dùng đoạn trích của B2 | 0,533 / 0,672 | 0,708 / 0,917 | 0,562 / 0,719 | 0,606 / 0,879 | 0,303 / 0,242 | 0 | 4,0 |
| B2 | 0,500 / 0,770 | 0,500 / 0,958 | 0,531 / 0,781 | 0,697 / 0,939 | 0,273 / 0,455 | 0 | 10,0 |
| B4 | 0,566 / 0,803 | 0,542 / 1,000 | 0,438 / 0,719 | 0,697 / 0,818 | 0,576 / 0,727 | 0 | 14,0 |

*Ghi chú:* Mỗi ô tỉ lệ ghi `gpt-oss-120b` / `gemini-3.1-flash-lite`. Hai cột cuối là của `gpt-oss-120b`; lượt gọi là lượt logic trung bình mỗi tình huống. Phía Gemini là điểm chấm lại, nên hai ô của B1 dùng đoạn trích của B2 (toàn tập và một bước) thấp hơn Bảng 5.18.

**Kết quả ở tình huống trả lời được.** Trong bốn phép so sánh, chỉ M4 đạt (Bảng A.1). B2 hơn B1 0,079, nhỏ hơn nhiều so với 0,247 trên Gemini, và khoảng tin cậy chứa 0. B1 dùng đoạn trích của B2 hơn B1 0,112 nhưng cũng không đạt. Theo quy tắc đã chốt, H1 và lợi ích của tập đoạn trích chưa lặp lại được trên `gpt-oss-120b`. M2 cho cùng kết luận với X1: không phát hiện đóng góp riêng của các vòng trao đổi. Theo nhóm (Bảng A.2), B2 vẫn hơn B1 ở nhóm xung đột (0,697 so với 0,424) nhưng kém B1 ở nhóm một bước (0,500 so với 0,625); đây là số liệu mô tả.

**Kết quả ở tình huống thiếu dữ kiện.** M4 đạt: B4 trả lời 42,4% số tình huống thiếu dữ kiện, B2 trả lời 72,7%. Trong 10 tình huống B4 từ chối thêm, 8 tình huống do cổng chặn vì phản biện đã báo thiếu dữ kiện mà bản tổng hợp vẫn trả lời, 2 tình huống do bản sửa chuyển sang từ chối. Riêng tranh luận thì không giúp từ chối trên mô hình này: B2 trả lời 72,7%, không ít hơn B1 và B1 dùng đoạn trích của B2 (đều 69,7%).

Cái giá của việc từ chối là độ phủ. B4 từ chối nhầm 12/89 tình huống trả lời được, còn B2 không từ chối tình huống nào, tức độ phủ giảm 13,5 điểm phần trăm (khoảng tin cậy [6,7; 20,9], tính thêm). Tỉ lệ xử lý đúng trên cả tập là 0,566 ở B4 và 0,500 ở B2; chênh lệch +0,066 chưa có ý nghĩa thống kê ([0,000; 0,130], p = 0,096, tính thêm). Như vậy cũng như trên Gemini, B4 ít trả lời khi thiếu dữ kiện hơn B2 và trả giá bằng độ phủ. M4 so B4 với B2, không so với B4 bỏ cổng, nên kết quả này lặp lại H4.a chứ không phải H4.

**Trích dẫn và suy luận.** Trong các câu trích đủ Điều căn cứ, 22–29% bị chấm sai suy luận tuỳ cấu hình, so với 2–9% của bốn cấu hình này trên Gemini. Chấm lại phía Gemini bằng cùng phiên bản giám khảo, tỉ lệ vẫn là 2–9%.

**Chi phí và thời gian chạy.** Bốn cấu hình chạy khoảng 17 giờ, từ tối 21/12 đến chiều 22/12/2026, với 3.542 lượt gọi logic và 2.018 lượt gọi thật; không câu nào hỏng định dạng. Chi phí gọi mô hình khoảng 0,34 USD. Phần chấm gồm 600 lượt gọi thật, tốn 1,92 USD.

# PHỤ LỤC B. TÁI LẬP VÀ GHI VẾT

Phụ lục này mô tả cách lưu cache, ghi vết và bảo vệ tập kiểm thử, là các cơ chế giúp mọi con số ở Chương 5 tái lập được.

**Cache.** Mọi lượt gọi mô hình được lưu cache trên đĩa. Khoá cache là mã băm SHA-256 của địa chỉ API, tên mô hình, toàn bộ tin nhắn và tham số gọi. Khoá cache không chứa khoá API, nên đổi sang khoá của một tài khoản khác trên cùng địa chỉ API và cùng mô hình vẫn dùng lại được cache. Phản hồi rỗng không được lưu, để lần chạy sau còn gọi lại. Phản hồi có JSON hỏng bị xoá khỏi cache trước khi thử lại. File cache được ghi theo kiểu nguyên tử (ghi file tạm rồi đổi tên), nên một lần chạy bị dừng giữa chừng không để lại file hỏng.

Cache có hai tác dụng. Thứ nhất, kết quả tái lập được từ cache mà gần như không cần gọi lại API (trừ vài lượt trả JSON hỏng). Thứ hai, các cấu hình dùng chung được bước đầu: B3 dùng lại đúng bản nháp của B1, các ablation dùng lại lượt tranh luận của B4. Bộ chạy ghi từng câu trả lời ngay khi xong và bỏ qua tình huống đã có kết quả. Khi gặp lỗi API, chẳng hạn hết hạn mức, bộ chạy dừng với mã thoát riêng và in lệnh để chạy tiếp từ tình huống kế tiếp.

**Số lượt gọi.** Bên cạnh số lượt gọi thật, bộ chạy đếm số lượt gọi logic, tức số lượt mà pipeline yêu cầu kể cả khi trúng cache. Số lượt gọi mỗi tình huống ở Bảng 4.1 và 4.2 là số lượt gọi logic, nên phản ánh chi phí của phương pháp mà không phụ thuộc vào thứ tự chạy.

**Vết thực thi.** Mỗi câu trả lời được lưu kèm vết thực thi gồm:

- toàn bộ tin nhắn và phản hồi của mọi lượt gọi (từ B2 trở đi; B0, B1 và B1+ chỉ lưu đoạn trích, bản nháp và nhận xét tự rà soát);
- kết quả từng vòng kiểm chứng: nhãn, câu trích, lỗi trích dẫn, xung đột;
- bốn giá trị đầu vào của cổng quyết định;
- tên mô hình, giá trị k, ngưỡng τ và mã commit của mã nguồn lúc chạy;
- danh sách Điều đã đưa vào prompt và danh sách Điều của lượt truy xuất đầu.

Mỗi dòng điểm ghi phiên bản giám khảo và dấu vân tay của nhãn chuẩn của tình huống. Nhờ đó điểm cũ không bị dùng lẫn sau khi nhãn được sửa.

**Bảo vệ tập kiểm thử.** Tập kiểm thử được bảo vệ bằng bốn cơ chế:

1. Khi đóng băng, mỗi tình huống được lưu hai mã băm: một cho phần nội dung (câu hỏi, dữ kiện, ngày, lĩnh vực, nhóm), một cho phần nhãn. Bộ chạy và bộ chấm đều từ chối tập kiểm thử nếu có tình huống bị thêm, bị xoá hoặc đổi nội dung. Nhãn chỉ được sửa khi mã tình huống có trong nhật ký thay đổi.
2. Muốn chạy tập kiểm thử phải bật cờ tường minh.
3. Khi chạy tập kiểm thử với B4 và các biến thể, bắt buộc truyền τ tường minh, để tránh vô tình chạy B4 với ngưỡng mặc định.
4. Trước lần chạy duy nhất, một script kiểm tra cây mã nguồn sạch, bản đóng băng còn hợp lệ, cấu hình mô hình đúng, khoá API gọi được, phiên bản giám khảo trùng với phiên bản đã dùng trên tập phát triển, và số dư đủ cho phần chấm.
