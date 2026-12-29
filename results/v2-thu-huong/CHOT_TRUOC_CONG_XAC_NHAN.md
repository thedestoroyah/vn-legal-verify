# Chốt trước khi thử cổng "xác nhận trước khi từ chối" trên tập kiểm thử — 30/12/2026 02:41

Mục tiêu: B4 bớt từ chối nhầm mà không mất từ chối đúng. Giữ nguyên câu trả lời của B4, chỉ đổi quy tắc cổng.

## Ký hiệu
- **S:** bản tổng hợp của B4 tự từ chối. **D:** phản biện trong tranh luận (vòng 2) nêu dữ kiện thiếu. **C:** khối thứ bậc còn báo xung đột.
- **I:** phản biện độc lập cùng mô hình, đọc đủ đoạn trích của ba tác nhân (đã có, là phản biện của `b4_v2`).
- **K:** một lượt "kiểm trước", prompt `ONE` trong `ma_va_du_lieu/dirs.py`, không sửa. Đọc đúng phần đoạn trích và tình huống của lượt tổng hợp B4, không thấy lập trường hay câu trả lời nào.

## Quy tắc
- Cổng hiện tại: từ chối khi S, D hoặc C.
- **Cổng mới: từ chối khi S, hoặc khi D và K cùng báo thiếu.** C không còn là lý do từ chối. K chỉ gọi khi có D mà không có S. K hỏng JSON hoặc thiếu trường `abstain` thì giữ quyết định từ chối của B4.
- **Bật bước xác nhận theo mô hình, chọn trên tập phát triển:** chỉ bật khi D gây ít nhất một lần từ chối nhầm trên 28 tình huống phát triển. Gemini (3) và gpt-oss (2) bật; Qwen (0) tắt, nên với Qwen cổng mới là "S hoặc D".

## Vì sao chọn quy tắc này (chỉ dùng dữ liệu ngoài tập kiểm thử, 377 quyết định)
- Từ chối nhầm 24 xuống 8/231, từ chối đúng giữ 121/146, 11 cụm tốt hơn và 0 cụm xấu hơn B4.
- C gây 2 lần từ chối nhầm trên tập phát triển của gpt-oss và không giúp lần từ chối đúng nào ở cả ba mô hình.

## Đã biết trước khi chốt
- Khoá luận mục 5.7 và 5.10: trên tập kiểm thử, cổng của B4 chặn thêm 8 lần đúng và 7 lần nhầm trên Gemini; bỏ cổng thì xử lý đúng 95/122, tức 5 trong 7 câu bị chặn nhầm vốn trả lời đúng. Trên Qwen, 3 trong 4 lần từ chối nhầm là do C. Vì vậy phần bỏ C trên Qwen **không phải phép thử mù**.
- Đổi phản biện của B4 sang Qwen đã thử: 99/122, từ chối đúng 22/33, nhầm 5/89.
- Chưa có lượt K nào trên tập kiểm thử, ở mô hình nào.

## So sánh
- **Chính:** cổng mới với B4 trên Gemini, tỉ lệ xử lý đúng trên 122 tình huống, kiểm định dấu theo cụm, CI bootstrap theo cụm, báo kèm từ chối đúng và từ chối nhầm. Điểm lấy từ `b4_no_gate` (giám khảo cũ) cho cả hai bên.
- **Phụ, chỉ mô tả:** "S hoặc D"; "S hoặc (D và I)" trên cả ba mô hình; "S hoặc (K và (D hoặc I))" trên Gemini.
- **Qwen:** "S hoặc D", không cần lượt gọi. **gpt-oss:** cần 16 lượt K qua DeepInfra, chờ tác giả đồng ý chi. Câu được mở lại mà chưa có điểm thì báo cận dưới và cận trên, chờ tác giả đồng ý chấm bằng DeepSeek.

## Cách đọc
- Trên Gemini chỉ 15 tình huống có thể đổi và tối đa thêm 5 câu đúng, nên **không thể đạt p < 0,05** (5/0 cụm cho p = 0,063). Kết quả là mô tả, dù theo chiều nào.
- Coi là đáng đề xuất khi xử lý đúng không giảm và từ chối nhầm giảm ít nhất một nửa trên Gemini.
- **Dự đoán:** Gemini từ chối nhầm 10 còn 5–6, từ chối đúng 24 còn 21–23, xử lý đúng 98 lên 99–101. Qwen từ chối nhầm 4 còn 1, từ chối đúng giữ 22, xử lý đúng 105 lên 107–108.
- Không sửa prompt hay quy tắc sau khi xem. Kết quả nào cũng báo.
- Ngân sách: tối đa 20 lượt Gemini miễn phí, 0 đồng.

## Bổ sung 30/12/2026 02:58: gpt-oss và ba câu của Qwen, trước khi gọi lượt nào
Tác giả đồng ý chi khoảng 0,02 USD. Kết quả Gemini đã có; gpt-oss chưa có lượt K nào, ba câu mở lại của Qwen chưa chấm.
- **Đã biết:** từ chối nhầm của gpt-oss gồm 8 lần do phản biện, 3 lần tự từ chối, 1 lần do xung đột. Dùng I thay cho K thì còn 5/89 và mất 2 lần từ chối đúng.
- **Chạy:** 16 lượt K bằng `openai/gpt-oss-120b`, cùng prompt, temperature 0. Chấm bằng `score --no-claims` ở tag riêng (`locked-q4-cong`, `locked-m2-cong`), chỉ những câu được mở lại mà chưa có điểm: 3 câu Qwen, tối đa 9 câu gpt-oss. Phiên bản giám khảo phải là `73542ed2…` như điểm đang có; khác thì dừng và báo tác giả.
- **Cách đọc:** như với Gemini, đáng đề xuất khi xử lý đúng không giảm và từ chối nhầm giảm ít nhất một nửa (gpt-oss: còn 6 trở xuống).
- **Dự đoán:** gpt-oss từ chối nhầm 12 còn 4–6, từ chối đúng 19 còn 16–18, xử lý đúng 69 lên 70–73. Qwen 105 lên 107–108.
- **Tính thêm, mô tả:** gộp ba mô hình (366 quyết định), các tình huống cùng cụm ở cả ba mô hình là một cụm.
