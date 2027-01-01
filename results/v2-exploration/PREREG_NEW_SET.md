# Chốt trước khi xem kết quả bộ mới (34 cặp) — 28/12/2026 13:03

Lúc ghi: B4 mới chạy xong 6/68 tình huống, chưa đọc nội dung; chưa chạy cách nào khác trên bộ mới.

- **So chính:** `mot_luot` (một lượt, kiểm điều kiện trước khi kết luận) với B4 hiện tại, Gemini. Chỉ số: xử lý đúng việc trả lời hay từ chối trên 68 tình huống. Kiểm định dấu chính xác theo cặp (34 cụm), alpha 0,05.
- **So phụ:** `trung_tinh` với B4 (phòng khi prompt `mot_luot` chép cách tạo bộ thử); `mot_luot` với `kiem_sau` (tác dụng của thứ tự); kiểm trước VÀ phản biện; vote5.
- **Đáp án:** ở 34 bản đủ dữ kiện, so tỉ lệ đáp án đúng, tính cả từ chối nhầm là sai.
- **Cách đọc:** `mot_luot` hơn B4 và p < 0,05 thì đề xuất làm lõi của v2. Chỉ `mot_luot` hơn còn `trung_tinh` không hơn thì coi là prompt khớp với cách tạo bộ thử, không đề xuất mạnh. Không prompt nào được sửa sau khi xem bộ này.
- **Hạn chế biết trước:** cùng một người (trợ lý) viết bộ thử và prompt; chưa ai có chuyên môn luật duyệt; bản khuyết đều tạo bằng cách làm mờ đúng một dữ kiện.

## Bổ sung 13:36, sau khi xem kết quả Gemini, trước khi chạy gpt-oss trên bộ mới
Chạy gpt-oss với `nhap`, `mot_luot`, `kiem_sau`, `phan_bien` để xem tác dụng của thứ tự có lặp lại không. Không có B4 gpt-oss trên bộ này. vote5 bỏ vì Gemini chạm hạn mức chi tiêu.
