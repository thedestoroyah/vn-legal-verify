# Chốt trước khi xem kết quả bộ khó (22 tình huống x 3 bản = 66) — 28/12/2026 13:51

Lúc ghi: chưa có câu trả lời nào trên bộ khó ở bất kỳ cách nào (0/66).

- **Định nghĩa v2 đem so (chính):** đoạn trích của ba truy vấn; một lượt trả lời bằng prompt B1; một lượt phản biện bằng prompt phản biện hiện có, đọc cùng đoạn trích, không tranh luận. Từ chối khi bản trả lời tự từ chối HOẶC phản biện nêu dữ kiện thiếu. Tổng 5 lượt gọi.
- **So chính:** v2 với B4 đầy đủ, riêng từng mô hình (gpt-oss trước, Gemini nếu đủ quota). Chỉ số: quyết định trả lời hay từ chối đúng, trên 66 bản. Kiểm định dấu chính xác theo tình huống gốc (22 cụm), alpha 0,05.
- **So phụ:** (a) kiểm trước VÀ phản biện; (b) v2 có kéo thêm Điều dẫn chiếu; (c) B4 giữ tranh luận nhưng tổng hợp kiểu kiểm trước; (d) phản biện vòng 1 với vòng 2, để xem tranh luận có làm phản biện tốt lên không; (e) riêng bản N, tỉ lệ từ chối nhầm vì câu gây nhiễu.
- **Đáp án:** ở bản E và N, đáp án đúng, tính từ chối là sai.
- **Cách đọc:** mục tiêu thực tế là "không kém B4 mà ít lượt gọi hơn", không phải "hơn B4". Chênh lệch điểm trong khoảng ±5% và p > 0,05 thì viết "chưa thấy khác biệt", không viết "tương đương". v2 kém B4 với p < 0,05 thì bỏ hướng này.
- **Không sửa prompt nào sau khi xem bộ này.** Nhãn do trợ lý viết, chưa ai có chuyên môn luật duyệt.

## Bổ sung 14:09, bộ khó vẫn chưa có kết quả (0/66)
- So phụ (f): v2 nhưng phản biện đọc **cả Điều** của mỗi Khoản trúng (`phan_bien+a`). Lý do: trên hai bộ cũ, gpt-oss tăng 104 → 108/121. Bản chính của v2 giữ nguyên như đã chốt.
