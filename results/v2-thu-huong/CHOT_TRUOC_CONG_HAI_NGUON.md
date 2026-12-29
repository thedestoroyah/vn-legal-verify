# Chốt trước: cổng "hai nguồn đồng ý" cho B4 — 30/12/2026 03:42

Mục tiêu (tác giả yêu cầu): bớt từ chối nhầm hơn nữa mà không mất từ chối đúng và chất lượng câu trả lời. Lúc ghi: B4 của Gemini chưa chạy tình huống nào của bộ kiểm V; quy tắc dưới đây chưa được tính trên tập kiểm thử.

## Ký hiệu
S bản tổng hợp của B4 tự từ chối; D phản biện trong tranh luận báo thiếu; I phản biện độc lập đọc đủ đoạn trích của B4; K lượt "kiểm trước" (`CONFIRM_RULES`). Mọi lượt dùng cùng mô hình.

## Quy tắc
- **G1 (cổng sáng 30/12):** từ chối khi S, hoặc D và K.
- **U (hai nguồn):** từ chối khi K đồng ý với ít nhất một trong S, D, I; hoặc khi S và I cùng từ chối. D và I trùng ý chưa đủ, vì là cùng một prompt phản biện. Không lần từ chối nào còn dựa vào một nguồn duy nhất.
- Khi S mà U cho trả lời thì lấy chính câu trả lời của K (lượt này đã tự giải tình huống). K hỏng JSON thì coi là đồng ý từ chối.
- **U3:** như U, nhưng K được hỏi tối đa ba lần (thêm dấu cách cuối prompt), một lần báo thiếu là đủ.
- Lượt gọi thêm: I ở mọi tình huống; K chỉ khi có nghi ngờ mà S và I chưa cùng từ chối.

## Vì sao chọn U (dữ liệu ngoài tập kiểm thử)
- Gemini, 187 bản: B4 từ chối đúng 69/76, nhầm 13/111; U 72/76 và 5/111 (10/0 cụm). gpt-oss, 134 bản: B4 45/56 và 7/78; U 48/56 và 2/78 (8/0 cụm).
- Trong 59 lần Gemini tự từ chối đúng, I cũng báo thiếu ở cả 59; trong 4 lần tự từ chối nhầm chỉ 1.
- Các bộ này đã dùng để chọn quy tắc nên không còn là bằng chứng kiểm.

## Bộ kiểm V (86 bản)
53 tình huống trả lời được (bộ lập luận, bộ nhiều Điều, viết 28/12) và 33 bản khuyết viết hôm nay từ chính chúng: xoá lặng lẽ đúng một dữ kiện quyết định, giống cách dựng nhóm thiếu dữ kiện của tập kiểm thử. Trợ lý viết, chưa ai có chuyên môn luật duyệt. Trên 53 bản đủ, ngày 28/12 đã chạy I với đoạn trích khác (nhầm 6), chưa chạy S, D, K.

## So sánh trên V, Gemini
- **Chính:** U với B4, tỉ lệ quyết định đúng (từ chối hay trả lời) trên 86 bản; kiểm định dấu chính xác theo 53 cụm tình huống gốc, α = 0,05.
- **Phụ, mô tả:** U với G1; U3 với U; đọc tay mọi câu trả lời được mở lại.
- **Đi tiếp sang tập kiểm thử khi:** trên V, U từ chối nhầm ít hơn B4 **và** từ chối đúng không ít hơn B4. Dùng U3 thay U nếu U3 có nhiều quyết định đúng hơn; bằng nhau thì dùng U.
- **Trên tập kiểm thử:** chạy đúng một quy tắc đã chọn, trên Gemini, một lần; báo kết quả dù theo chiều nào. Đây sẽ là lần thứ hai một cổng mới được tính trên tập kiểm thử trong ngày, nên vẫn là thăm dò.

## Dự đoán
V: B4 nhầm 6–8/53, đúng 22–27/33; U nhầm 2–4/53, đúng 22–27/33. Tập kiểm thử: U nhầm 1–3/89, đúng 22–24/33, xử lý đúng 101–104/122.

Ngân sách: khoảng 1.300 lượt Gemini miễn phí, 0 đồng.

## Bổ sung 30/12/2026 04:21: kết quả trên V, trước khi tính trên tập kiểm thử

| Cổng | Từ chối đúng (33) | Từ chối nhầm (53) | Quyết định đúng (86) |
|---|---|---|---|
| B4 | 21 | 10 | 64 |
| G1 | 19 | 5 | 67 |
| U | 20 | 5 | 68 |
| **U3** | **23** | **5** | **71** |

- Phép so chính, U với B4: +0,047 [−0,034; +0,136], 7/4 cụm, p = 0,549, **không đạt**. U3 với B4: +0,081 [0,000; +0,172], 7/2 cụm, p = 0,180.
- **U hụt điều kiện đi tiếp** (từ chối đúng 20, ít hơn 21 của B4). **U3 đạt cả hai điều kiện.** Bản chốt viết điều kiện cho U, nên đi tiếp với U3 là một chỗ lệch, quyết định sau khi thấy V và trước khi thấy tập kiểm thử. Lý do: U3 là biến thể đã chốt sẵn, và điều kiện nhằm bảo đảm quy tắc mang sang phải tốt hơn B4 ở cả hai chiều.
- Đọc tay cả 5 câu được mở lại (`x22`, `x313`, `x281`, `k131`, `k316`): đều khớp đáp án. Hai trong năm bị chặn chỉ vì lý do xung đột luật.
- Dò thêm ngoài bản chốt: để K tự báo thiếu khi không ai nghi ngờ thì bắt thêm 1–2 trong 6 bản khuyết, nhầm 0–1 trong 45; không đưa vào vì phải gọi K ở mọi tình huống.

**Tập kiểm thử, chỉ tính U3, một lần.** Đã biết trước: 18 tình huống có D hoặc I báo mà S không, vì sáng 30/12 đã gọi K ba lần ở đó. Hai tình huống K đổi ý giữa các lần (`ld_in_07`, `ds_in_08`) sẽ thành từ chối đúng dưới U3, nên phép thử **không mù** ở phần này. Phần chưa biết là những lần S mà I không đồng ý.
Dự đoán: từ chối đúng 23–24/33, nhầm 1–3/89, xử lý đúng 102–105/122.

## Bổ sung 30/12/2026 04:34: thử trên Qwen4-35B, trước khi gọi lượt nào
Tác giả đồng ý chi khoảng 0,13 USD (tối đa 69 lượt Qwen, dưới 10 lượt chấm). Trên Gemini, tập kiểm thử: U3 từ chối đúng 22/33, nhầm 1/89, xử lý đúng 101–103.
- **Đã biết về Qwen trên tập kiểm thử:** B4 từ chối đúng 22/33, nhầm 4/89 (3 do xung đột luật, 1 do phản biện), xử lý đúng 105. Chỉ bỏ lý do xung đột: 22/33, 1/89, 108. Phản biện độc lập chỉ đồng ý 7/17 lần phản biện tranh luận báo thiếu, nên trên Qwen đòi nguồn thứ hai có thể làm mất từ chối đúng. Chưa có lượt K nào.
- **Chạy:** đúng U3 như trên Gemini, không sửa prompt, K dừng ngay khi báo thiếu. Phản biện độc lập lấy từ `b4_v2`, gọi lại ở tình huống có đoạn trích khác.
- **Cách đọc:** *lặp lại được* khi từ chối nhầm ít hơn B4 (dưới 4) **và** từ chối đúng không ít hơn B4 (từ 22). Không đạt thì Qwen chỉ nên bỏ lý do xung đột, và cổng hai nguồn được ghi là phụ thuộc mô hình.
- **Dự đoán:** từ chối đúng 19–24/33, nhầm 0–1/89, xử lý đúng 105–110.
- **Chấm:** chỉ các câu mở lại chưa có điểm, gồm `ds_mh_02`, `cf_T3_2` của Gemini. Giám khảo hiện hành (`73542ed2…`); khác thì dừng.
