# Kế hoạch 6: RAG một truy vấn k = 11, và chấm lại bằng giám khảo mới

**Trạng thái: CHỜ TÁC GIẢ DUYỆT (soạn 22/12/2026).** Chưa chạy gì trên tập kiểm thử.

**Cần tác giả lưu ý khi duyệt:** ngày 21/12 tác giả đã quyết *không chấm lại Gemini* (Kế hoạch 5). Kế hoạch này xin thay đổi điểm đó. Bản chấm cũ (`locked-v1`, `locked-v1-x`) giữ nguyên và vẫn là số liệu chính; bản chấm mới nằm ở tag riêng `locked-v1-j2`.

**Phương án rút gọn** nếu muốn tiết kiệm: chỉ chạy B1 k = 11 và chấm lại `b1`, `b1_wide`. Đủ cho K1 và K2, tối đa khoảng 500 lượt, 1,6 USD, 3–4 giờ chấm; bỏ phần kiểm độ nhạy theo giám khảo của H1, H4.a, X1.

## Vì sao

Ba lượt phản biện độc lập (C1 câu 6, G2 mục 4, G4 mục A1) cùng chỉ ra một lỗ hổng: khoá luận nói phần lớn lợi ích của tranh luận đến từ việc đọc rộng, nhưng chưa biết đó là do **số đoạn nhiều hơn** hay do **ba góc nhìn khác nhau**. Một lượt chạy B1 với k lớn hơn trả lời được câu này.

B1 k = 11 phải chấm bằng giám khảo hiện tại (`73542ed2…`), còn B1, B1 đọc rộng, B2, B4 trên Gemini đã chấm bằng bản cũ (`bc19ba97…`), nên không so trực tiếp được. Vì vậy phải chấm lại bốn cấu hình này bằng bản mới. Việc chấm lại có thêm hai lợi ích: kiểm được H1 và X1, X2 có đứng vững khi đổi giám khảo không, và Bảng 5.20 hết phải ghi chú "hai phiên bản giám khảo".

## Đo trước trên tập phát triển (22/12, không gọi API)

`docs/thesis/coverage_by_k.py`, 21 tình huống trả lời được:

| Cách truy xuất | Số Điều trung bình | Tỉ lệ Điều căn cứ có trong prompt |
|---|---|---|
| Một truy vấn, k = 5 (B1) | 3,9 | 0,714 |
| Một truy vấn, k = 11 | 7,9 | 0,714 |
| Một truy vấn, k = 15 | 10,6 | 0,714 |
| Một truy vấn, k = 50 | 35,0 | 0,810 |
| Ba truy vấn theo góc nhìn (B2, B1 đọc rộng) | 7,6 | 0,881 |

Các Điều bị thiếu ở k = 5 nằm ở hạng 17–21 hoặc ngoài 50, nên tăng k ít giúp. Dự đoán: K1 không đạt, K2 đạt. Mẫu chỉ có 21 tình huống và chưa xét câu trả lời, nên chưa thay được việc chạy trên tập kiểm thử.

## Phép so sánh, chốt trước khi chạy

Chỉ số xử lý đúng, 89 tình huống trả lời được, `paired_compare`, Holm trên hai phép:

| Mã | So sánh | Câu hỏi |
|---|---|---|
| K1 | B1 (k = 11) với B1 (k = 5) | Đọc nhiều đoạn hơn bằng một truy vấn có giúp không? |
| K2 | B1 đọc rộng với B1 (k = 11) | Ba góc nhìn có thêm gì ngoài số đoạn không? |

k = 11 vì B1 đọc rộng nhận trung bình 10,7 đoạn. Không thử giá trị k khác trên tập kiểm thử.

**Cách đọc.**
- K1 đạt: số đoạn tự nó đã giúp. Không đạt: chưa đủ bằng chứng.
- K2 đạt: truy vấn theo góc nhìn có ích ngoài số đoạn, được phép viết "phân vai truy xuất" là đóng góp. Không đạt và chênh lệch dưới 0,05: không phát hiện lợi ích riêng của ba góc nhìn, giữ cách viết "đọc rộng" như hiện nay.
- Chấm lại (J): báo H1, H4.a, X1, X2 tính lại bằng giám khảo mới, ghi là kiểm độ nhạy. Kết luận chính giữ theo lần chấm gốc; nếu dấu hoặc ý nghĩa thống kê đổi thì viết rõ trong mục 5.4 "Độ nhạy" và 5.11.3.

## Các bước

1. Chạy thử trên tập phát triển: `run --config b1 --split dev --k 11 --tag dev-k11` (28 lượt gọi). Chỉ kiểm lỗi cài đặt, không chấm.
2. Chạy tập kiểm thử: `run --config b1 --split locked --k 11 --tag locked-v1-k11 --allow-locked` (122 lượt gọi).
3. Chép `answers.jsonl` của `b1`, `b2`, `b4` (từ `locked-v1`) và `b1_wide` (từ `locked-v1-x`) sang tag mới `locked-v1-j2`. Không động vào hai thư mục gốc.
4. Chấm: `score --split locked --tag locked-v1-k11 --configs b1`, rồi `score --split locked --tag locked-v1-j2 --configs b1,b1_wide,b2,b4`. Một tiến trình, ngoài 08–11 và 13–17 giờ. Kiểm `judge_failures` = 0 và một phiên bản giám khảo.
5. Sao lưu, tính K1, K2, J (thêm hàm vào `docs/thesis/audit_stats.py`), **báo bảng cho tác giả trước khi viết vào khoá luận**.
6. Viết: mục 5.9 (K1, K2), 5.4 "Độ nhạy" (J), Bảng 5.20, 5.11, 6.1.2, 6.3 hướng 2, tóm tắt.

## Chi phí và thời gian (ước lượng)

- Gemini: khoảng 150 lượt, prompt dài gấp đôi B1, dưới 0,1 USD theo giá đã tra 06/11.
- Giám khảo: khoảng 800 lượt cho năm cấu hình. Theo đơn giá đo ở `locked-m2` (1,92 USD cho 600 lượt gọi thật) là khoảng **2,6 USD**; số dư 4,56 USD, đủ.
- Thời gian máy: chạy khoảng 1–1,5 giờ, chấm khoảng 5–6 giờ (600 lượt của `locked-m2` mất khoảng 4 giờ), nên chạy qua đêm.

## Rủi ro

- Đây là lần thứ ba dùng tập kiểm thử sau khi đã thấy kết quả. Phải ghi là thực nghiệm bổ sung, như 5.9 và 5.10.
- Kết quả có thể làm yếu thêm phần "đa tác nhân" nếu k = 11 đạt ngang B1 đọc rộng, dù phép đo trên tập phát triển nghiêng về hướng ngược lại. Đóng góp chính (giảm trả lời khi thiếu dữ kiện) không phụ thuộc kết quả này.

**Không làm:** không chỉnh prompt, không thử nhiều k, không chạy trên mô hình thứ hai, chưa làm B4 v2.
