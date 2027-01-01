# Chốt trước khi xem kết quả về LÀM GIÀU ĐOẠN TRÍCH — 28/12/2026 15:47

Lúc ghi: mới thử trên 21 tình huống trả lời được của tập phát triển (gpt-oss 10 → 15 đúng, Gemini 17 → 19, gpt-oss chấm). Bộ nhiều Điều (27 tình huống, `multi.py`) vừa viết xong, chưa mô hình nào đọc; bộ lập luận (26) chưa có câu trả lời nào được chấm.

- **Cách làm giàu (`+c`, chỉ bằng mã, không thêm lượt gọi mô hình):** ba truy vấn góc nhìn như B2, thêm truy vấn nguyên văn (câu hỏi và dữ kiện, k = 5, như B1), rồi kéo theo các Điều có dẫn chiếu hai chiều, tối đa 10 đoạn. Chỉ dùng cho lượt trả lời (prompt B1 giữ nguyên); phản biện vẫn đọc đoạn trích của ba truy vấn.
- **So chính:** `nhap+c` với `nhap`, mô hình sinh gpt-oss với đoạn trích do chính nó tìm, tỉ lệ trả lời đúng trên bộ nhiều Điều và bộ lập luận (53 tình huống, mỗi tình huống là một cụm), gpt-oss chấm bằng prompt giám khảo của dự án. Kiểm định dấu chính xác hai phía, alpha 0,05.
- **So phụ:** (a) mô hình sinh Gemini, nếu còn quota; (b) tách nhóm d (hai Điều có dẫn chiếu nhau, cách này có lợi thế sẵn) và nhóm k (không dẫn chiếu); (c) độ phủ Điều căn cứ; (d) kiểm tác hại trên bộ mới và bộ khó, nơi độ phủ vốn đã đủ: số câu đúng không được giảm quá 3/78; (e) ảnh hưởng tới việc bản nháp tự từ chối ở các bản khuyết.
- **Cách đọc:** p < 0,05 và dương, đồng thời không vi phạm (d), thì đưa vào v2. Dương nhưng p ≥ 0,05 thì ghi là gợi ý, chỉ chạy như phần thăm dò. Bằng hoặc âm thì bỏ.
- **Không sửa cách làm giàu sau khi xem hai bộ này.** Nhãn chưa ai có chuyên môn luật duyệt.
