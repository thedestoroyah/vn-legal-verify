# Chốt trước khi xem kết quả về bước SINH CÂU TRẢ LỜI — 28/12/2026 15:20

Lúc ghi: cách "chuỗi" mới chạy trên bộ cũ (33 câu trả lời được, dùng để chỉnh); chưa chạy trên bộ mới, bộ khó, bộ lập luận. Bộ lập luận (26 tình huống, `reason.py`) vừa viết xong, chưa mô hình nào đọc.

- **Cách "chuỗi" (chính, bản đóng băng: `CHUOI` trong `ans.py`):** một lượt, gập các khối của B4 thành thứ tự trường: quan hệ pháp luật (①) → chọn quy định theo phạm vi và thứ bậc (④) → đối chiếu điều kiện (③) → mệnh đề → kết luận → từ chối.
- **So chính:** "chuỗi" với "nháp" (prompt B1), cùng đoạn trích, mô hình sinh gpt-oss. Chỉ số: tỉ lệ trả lời đúng trên mọi bản trả lời được của bộ mới (34), bộ khó E và N (44) và bộ lập luận (26), tổng 104 bản, 82 cụm; từ chối tính là sai. Giám khảo: prompt giám khảo lập luận của dự án, chạy trên gpt-oss (khớp Gemini 88/99 trên bộ cũ, khắt hơn). Kiểm định dấu chính xác theo cụm, alpha 0,05.
- **So phụ:** (a) như trên nhưng Gemini chấm; (b) mô hình sinh Gemini, gpt-oss chấm; (c) cả hệ thống, tính đúng khi trả lời đúng hoặc từ chối đúng: v2 (nháp + phản biện), v2 dùng "chuỗi", và B4 đầy đủ; (d) "soát căn cứ" (thêm một lượt sau nháp).
- **Cách đọc:** p < 0,05 và dương thì thay prompt trả lời của v2 bằng "chuỗi"; không thì giữ prompt B1 (đã chạy và đã chấm sẵn trên tập kiểm thử) và viết "chưa đủ bằng chứng".
- **Không sửa prompt nào sau khi xem các bộ này.** Nhãn chưa ai có chuyên môn luật duyệt.

## Bổ sung 15:24: ghép hai mô hình
Trên bộ cũ và bộ mới, trong 13 quy tắc ghép thử sau khi có kết quả, quy tắc cao nhất là **đa số 2/3 của {phản biện Gemini, phản biện gpt-oss, kiểm trước Gemini}**: 182/189, so với 178/189 của riêng phản biện Gemini. Vì chọn sau khi xem nên chưa đáng tin. Kiểm lại trên bộ khó, nơi Gemini chưa chạy "phản biện" và "kiểm trước" lúc ghi dòng này: so với phản biện Gemini một mình và với B4 Gemini; kiểm định dấu theo 22 cụm.
