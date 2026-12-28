# Chốt trước khi chạy Qwen4-35B-A3B trên các bộ tự soạn — 28/12/2026 17:48

Lúc ghi: Qwen mới trả lời 12 lượt thử công cụ trên 6 tình huống phát triển; chưa đọc bộ mới, bộ khó, bộ cũ nào.

- **v2 đã khoá từ 16:08** (`docs/plans/2026-12-28-b4-v2-nghien-cuu.md`, commit 8ed9314): ba truy vấn, một lượt trả lời bằng prompt B1, một lượt phản biện độc lập đọc cùng đoạn trích; từ chối khi bản trả lời tự từ chối hoặc phản biện nêu dữ kiện thiếu. Kết quả ở đây **không** được dùng để đổi định nghĩa đó trước lần chạy trên tập kiểm thử.
- **Dữ liệu:** bộ mới (68) và bộ khó (66) với đoạn trích do Gemini tìm; bộ cũ (53) chỉ để tham khảo.
- **Câu hỏi 1:** trên Qwen, v2 có hơn bản nháp một mình ở quyết định trả lời hay từ chối không (kiểm định dấu theo cụm, 56 cụm)?
- **Câu hỏi 2:** quy tắc 2/3 phiếu (phản biện Gemini, kiểm trước Gemini, phản biện của mô hình khác) chọn từ lần thử với gpt-oss; thay phiếu gpt-oss bằng Qwen thì có giữ được mức 131/134 không (gpt-oss: 66/68 và 65/66)? Dưới 127/134, tức mức của v2 gọn trên Gemini, thì coi là không lặp lại được.
- **Ngân sách:** khoảng 560 lượt, 0,36 USD. Tổng thử nghiệm bằng DeepInfra từ giờ tới 20:00 không quá 0,8 USD, để dành cho lần chạy tập kiểm thử.

## Bổ sung 18:05: lọc trích dẫn chéo mô hình trên bộ nhiều Điều và bộ lập luận
Trên bộ mới và bộ khó (đa số một Điều), giữ lại chỉ những Điều mà phản biện của mô hình KHÁC cũng trích làm độ chính xác trích dẫn của Qwen tăng 0,43–0,45 → 0,79–0,89, độ phủ không đổi. Hai bộ đó thuận cho việc lọc. Kiểm trên bộ nhiều Điều (27, mỗi tình huống cần hai Điều) và bộ lập luận (26), lúc ghi chưa chạy: nếu độ phủ giảm quá 0,05 thì coi là lọc nhầm căn cứ cần thiết và không đề xuất.
