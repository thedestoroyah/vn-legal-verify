# Kết quả Kế hoạch 7: Qwen4-35B và B4 v2 (29/12/2026)

> **Trạng thái:** xong cả tám phép so (V2 chạy nốt và chấm lúc 10:45–11:01 ngày 29/12). Tác giả đồng ý và kết quả đã vào khoá luận ngày 29/12 (mục 5.10, Phụ lục A); chỗ khác với câu soạn sẵn ở mục 9 ghi ở NHAT_KY 22.8.

Thiết kế và cách đọc chốt trước lúc 18:44 ngày 28/12: `docs/specs/2026-12-28-plan7-qwen-b4-v2-design.md`. Bảng gốc: `results/locked-q4/model2.md`, `results/locked-q4/lean.md`, `results/plan7-analysis.log`. Sao lưu: `~/backups/plan7-2026-12-29/sau-qwen/`.

## 1. Tóm tắt

1. **Các kết quả chính trên Gemini lặp lại trên Qwen:** tranh luận hơn RAG cơ bản, đoạn trích của ba tác nhân giúp RAG cơ bản, khung B4 từ chối nhiều hơn tranh luận khi thiếu dữ kiện. B4 là cấu hình tốt nhất trên Qwen: 105/122 (0,861).
2. **Phép Q2 đạt nhưng không dùng để kết luận được:** một câu của Qwen thiếu một dấu ngoặc kép nên bị tính sai; sửa dấu thì Q2 không còn đạt (mục 3).
3. **B4 v2 không thay được B4.** Trên Qwen, nó xử lý đúng ít hơn B4 9 điểm phần trăm (p = 0,053); trên Gemini nó cũng thấp hơn, 91/122 so với 98/122 (p = 0,092). Chỉ trên `gpt-oss-120b` mới nói được là không kém quá 10 điểm.

## 2. Qwen có lặp lại kết quả của Gemini không

| Mã | So sánh (A với B) | Chỉ số, tập | A | B | A − B [CI 95%] | Cụm A/B | p Holm | Đọc theo quy tắc đã chốt | Gemini | gpt-oss |
|---|---|---|---|---|---|---|---|---|---|---|
| Q1 | B2 với B1 | xử lý đúng, trả lời được (89) | 0,966 | 0,607 | +0,360 [0,247; 0,470] | 30/1 | < 0,001 | **Lặp lại trên Qwen** | +0,247 (đạt) | +0,079 (không) |
| Q2 | B2 với `b1_wide` | xử lý đúng, trả lời được (89) | 0,966 | 0,899 | +0,067 [0,022; 0,122] | 6/0 | 0,031 | Đạt, nhưng **không bền** (mục 3) | +0,045 (không) | −0,034 (không) |
| Q3 | `b1_wide` với B1 | xử lý đúng, trả lời được (89) | 0,899 | 0,607 | +0,292 [0,178; 0,404] | 27/3 | < 0,001 | **Lặp lại trên Qwen** | +0,202 (đạt) | +0,112 (không) |
| Q4 | B4 với B2 | tỉ lệ trả lời, thiếu dữ kiện (33) | 0,333 | 0,818 | −0,485 [−0,667; −0,303] | 0/16 | < 0,001 | **Đạt: có trên cả ba mô hình** | −0,273 (đạt) | −0,303 (đạt) |

Tính thêm, ngoài phép thử đã chốt, p chưa hiệu chỉnh (`docs/thesis/audit_stats.py`):

| So sánh trên cả 122 tình huống | Qwen | Gemini | gpt-oss |
|---|---|---|---|
| B4 với B2 | +0,107 [0,041; 0,175], 17/4, p = 0,007 | +0,033, p = 0,455 | +0,066 [0,000; 0,130], p = 0,096 |
| B4 với B1 | +0,320 [0,230; 0,412], 35/1, p < 0,001 | +0,246, p < 0,001 | +0,115 [0,008; 0,223], p = 0,090 |

- Qwen ít tự từ chối: B2 và `b1_wide` chỉ từ chối đúng 6/33. B4 từ chối đúng 22/33; cả 16 lần từ chối thêm đều do cổng dùng danh sách dữ kiện thiếu của phản biện.
- B4 từ chối nhầm 4/89, ba lần trong đó vì khối thứ bậc còn báo xung đột luật chưa giải quyết. Không lần từ chối đúng nào cần tới khối này: cả 22 lần phản biện đều đã báo thiếu dữ kiện.
- Bỏ 11 tình huống có nhãn dễ bị phản biện, Q4 vẫn giữ: −0,545, 0/12, p < 0,001.

## 3. Vì sao không nên kết luận từ Q2

Khi JSON của mô hình hỏng ở vòng ngoài, hàm `parse_json` lấy đối tượng con hợp lệ đầu tiên mà không báo lỗi. Hai câu trả lời cuối của Qwen vì vậy bị đọc thành rỗng và tính là sai: `tm_sh_06` ở `b1_wide` (kéo theo `b4_v2`) và `cf_D3_2` ở B1. Văn bản gốc của `tm_sh_06` trả lời đúng luật (Điều 285 Luật Thương mại), chỉ thiếu một dấu ngoặc kép.

Phân tích độ nhạy, làm **sau** khi thấy kết quả: chỉ chèn dấu còn thiếu, giữ nguyên chữ, rồi chấm lại bằng cùng phiên bản giám khảo (tag riêng `locked-q4-sua`, `locked-q4` không đổi). Cả hai câu được chấm đúng.

| Mã | Theo phép đã chốt | Sau khi sửa dấu |
|---|---|---|
| Q1 | +0,360, 30/1, đạt | +0,348, 29/1, đạt |
| **Q2** | **+0,067, 6/0, p Holm 0,031, đạt** | **+0,056, 5/0, p Holm 0,063, không đạt** |
| Q3 | +0,292, 27/3, đạt | +0,292, 27/3, đạt |
| Q4 | −0,485, 0/16, đạt | không đổi |
| V1 | −0,090 [−0,167; −0,016], 6/16 | −0,082 [−0,156; −0,008], 6/15 |

Bài nên báo số đã chốt và kèm ngay kết quả sau khi sửa. Kết luận về các vòng trao đổi giữ như cũ: chưa đủ cơ sở để nói chúng có đóng góp riêng.

Phạm vi của lỗi: đã quét mọi lượt gọi có lưu vết và mọi phản hồi trong cache. Ngoài hai câu trên, Qwen còn 3 lượt tranh luận (`cf_L4_1`, `ds_sh_01`, `cf_T3_2`; B2 và B4 vẫn được chấm đúng ở cả ba) và 3 lượt phản biện (`dn_sh_05`, `ds_mh_04`, `dn_mh_03`; văn bản gốc không nêu dữ kiện thiếu nên kết quả không đổi). Gemini, `gpt-oss-120b` và giám khảo không có lượt nào, nên **số đã có trong khoá luận không bị ảnh hưởng**. Không sửa `parse_json`, để kết quả tái lập được.

## 4. B4 v2 so với B4

Xử lý đúng trên cả 122 tình huống; biên "không kém" chốt trước là 10 điểm phần trăm.

| Mã | Mô hình | B4 v2 | B4 | Chênh [CI 95%] | Cụm v2/B4 | p (p Holm) | Từ chối đúng (v2 / B4) | Từ chối nhầm (v2 / B4) | Đọc |
|---|---|---|---|---|---|---|---|---|---|
| V1 | Qwen | 94/122 | 105/122 | −0,090 [−0,167; −0,016] | 6/16 | 0,053 (0,210) | 16 / 22 trên 33 | 2 / 4 trên 89 | Chưa đủ để nói không kém |
| V2 | Gemini | 91/122 | 98/122 | −0,057 [−0,113; 0,000] | 3/10 | 0,092 (0,277) | 21 / 24 | 7 / 10 | Chưa đủ để nói không kém |
| V3 | gpt-oss | 72/122 | 69/122 | +0,025 [−0,062; 0,110] | 15/11 | 0,557 (0,557) | 18 / 19 | 8 / 12 | Không kém quá 10 điểm, 5 lượt gọi thay vì 14 |
| V4 | Gemini trả lời, Qwen phản biện | 92/122 | 98/122 | −0,049 [−0,119; 0,024] | 7/13 | 0,263 (0,526) | 19 / 24 | 3 / 10 | Chưa đủ để nói không kém |

- **Không phép nào đạt sau hiệu chỉnh Holm**, nên không nói được bản nào hơn. V1, V2, V4 đều nghiêng về B4; V2 và V4 dùng chung câu trả lời và chung B4 của Gemini nên không phải hai bằng chứng độc lập.
- **V1 là phép đáng tin nhất**, vì chưa ai xem kết quả của Qwen khi nghĩ ra B4 v2. Khoảng tin cậy nằm hẳn dưới 0 dù kiểm định dấu chưa đạt, nên nhiều khả năng B4 v2 kém B4 trên Qwen. V1, V2 trái chiều V3; báo cả ba.
- **B4 v2 thua ở đâu trên Qwen:** 9 tình huống B4 từ chối đúng mà v2 trả lời (chiều ngược lại 3), 7 câu B4 đúng mà v2 sai (một câu do JSON hỏng), 2 lần v2 từ chối nhầm; bù lại 4 câu B4 từ chối nhầm mà v2 đúng.
- **Trên Gemini:** v2 kém ở 12 câu (6 câu trả lời sai, 2 lần từ chối nhầm, 4 lần trả lời khi thiếu dữ kiện), hơn ở 5 câu.
- **Mất do rút gọn hay do đổi người phản biện?** Dùng Qwen làm phản biện (mô tả, điểm của giám khảo cũ): đặt trên câu trả lời của `b1_wide` được 93/122, đặt trên câu trả lời của B4 bỏ cổng được 99/122, B4 gốc 98/122. Phần giảm đi cùng việc rút gọn, không đi cùng việc đổi người phản biện.
- **Hội đồng ba phản biện** (Gemini, Qwen, `gpt-oss-120b` cùng đọc đoạn trích của Gemini; từ chối khi ít nhất 2 trong 3 nêu thiếu; 7 lượt gọi). Đây là số mô tả theo thiết kế, p chưa hiệu chỉnh: 95/122 so với 98/122 của B4, −0,025 [−0,086; 0,039], 6/9 cụm, p = 0,607. Từ chối đúng 22 so với 24 trên 33, từ chối nhầm 4 so với 10 trên 89.

| Cần mấy phản biện nêu thiếu | Từ chối đúng (33) | Từ chối nhầm (89) | Xử lý đúng (122) |
|---|---|---|---|
| Không dùng phản biện | 8 | 1 | 82 |
| 3 trong 3 | 14 | 1 | 88 |
| 2 trong 3 | 22 | 4 | 95 |
| 1 trong 3 | 25 | 11 | 92 |

**Đề nghị:** giữ B4 làm cấu hình đề xuất. B4 v2 viết ngắn như một phương án ít lượt gọi hơn, kèm cái giá của nó.

## 5. Số mô tả

Tỉ lệ xử lý đúng theo nhóm, Qwen / Gemini, cùng phiên bản giám khảo:

| Cấu hình | Toàn tập (122) | Một bước (24) | Nhiều bước (32) | Xung đột (33) | Thiếu dữ kiện (33) | Lượt gọi (Qwen) |
|---|---|---|---|---|---|---|
| B1 | 0,541 / 0,557 | 0,833 / 0,792 | 0,500 / 0,594 | 0,545 / 0,576 | 0,364 / 0,333 | 1,0 |
| `b1_wide` | 0,705 / 0,672 | 0,875 / 0,917 | 0,906 / 0,719 | 0,909 / 0,879 | 0,182 / 0,242 | 4,0 |
| B2 | 0,754 / 0,770 | 0,958 / 0,958 | 0,938 / 0,781 | 1,000 / 0,939 | 0,182 / 0,455 | 10,0 |
| B4 | 0,861 / 0,803 | 1,000 / 1,000 | 0,906 / 0,719 | 0,909 / 0,818 | 0,667 / 0,727 | 14,6 |

- **Qwen dẫn thừa nhiều Điều.** Độ chính xác trích dẫn của B4 là 0,252 (Gemini 0,784), độ đầy đủ 0,925 (Gemini 0,876). Câu trả lời dài gấp khoảng sáu lần (trung vị 4.980 so với 772 ký tự). Tỉ lệ xử lý đúng không đo riêng nhược điểm này.
- **Chưa thấy giám khảo thiên vị câu dài:** ở `b1_wide`, B2 và B4 của cả ba mô hình, câu bị chấm sai có trung vị độ dài không ngắn hơn câu được chấm đúng. Đây là kiểm tra gián tiếp, chưa loại trừ được thiên lệch.
- **Trích đủ Điều mà vẫn sai suy luận:** Qwen 0–14% tuỳ cấu hình (Gemini 2–9%, `gpt-oss-120b` 22–29%). Đủ Điều trong prompt mà vẫn sai: 0–15% (Gemini 5–11%, `gpt-oss-120b` 27–32%).

## 6. Kiểm chứng

- Cả chín cấu hình đủ 122 câu, đúng mô hình, k = 5, một phiên bản giám khảo, không dòng chấm hỏng (`results/check_plan7.py`, nay đếm cả câu đọc ra rỗng). Mỗi cấu hình của Qwen có 0–1 câu hỏng định dạng, dưới ngưỡng dừng 5%.
- Dòng của một cấu hình có thể ghi nhiều mã commit, nhưng `legal_verify/`, `vendor/` và file tình huống giống hệt nhau giữa các commit đó.
- Đếm lại độc lập từ JSON thô, không dùng mã của dự án (`results/audit-2026-12-29/recount.py`): số câu, số cụm, p khớp hoàn toàn; cận khoảng tin cậy lệch không quá 0,006.
- 3–4 câu mỗi cấu hình của Qwen lẫn vài chữ Hán.
- **Giám khảo không nhất quán ở `cf_L8_2`:** cùng dựa vào Điều 600 Bộ luật Dân sự, câu của Gemini bị chấm sai còn câu của Qwen được chấm đúng.

## 7. So với dự đoán ghi trước

| Dự đoán | Kết quả |
|---|---|
| Q4 nhiều khả năng đạt | Đúng |
| Q1, Q3 dương, khả năng đạt khoảng một nửa | Cả hai đạt, chênh lệch còn lớn hơn trên Gemini |
| Q2 không đạt | **Sai** theo phép đã chốt; đúng sau khi sửa dấu |
| V1 chênh trong ±0,03; hạ lúc 18:45 thành "ngang hoặc thấp hơn B4" | **Sai** ở mức ±0,03; đúng chiều sau khi hạ |
| V2: v2 khoảng 0,79 so với 0,803 | **Sai** về mức (0,746); đúng chiều |
| V3: v2 khoảng 0,58 so với 0,566 | Đúng (0,590) |
| V4 khoảng 0,81; hạ thành "ngang hoặc thấp hơn B4" | **Sai** về mức (0,754); đúng chiều sau khi hạ |

## 8. Chi phí

DeepSeek 0,30 USD (300 lượt chấm, còn 2,03 USD; V2 không tốn thêm vì mọi điểm đã có trong cache). Gemini chỉ dùng khoá miễn phí cho V2. DeepInfra không đo được vì khoá không có quyền xem số dư; phần chạy tới 23:13 ngày 28/12 ước khoảng 3,5 USD. Chưa chấm từng mệnh đề của Qwen (2–5 USD, chỉ để mô tả), nên không có F_claim cho mô hình này.

## 9. Câu soạn sẵn cho khoá luận (tác giả đã duyệt 29/12)

Trong bài giữ mã M1–M4 cho cả hai mô hình, vì đó là cùng bốn phép so sánh. **Kết quả không lặp lại trên `gpt-oss-120b` phải còn một câu ở tóm tắt, 5.10, 5.12 và 6.1, dù bảng số chuyển sang phụ lục;** nếu chỉ nêu Qwen thì người đọc sẽ tưởng kết quả lặp lại ở mọi mô hình đã thử.

**Mục 5.10, viết lại:**

> **5.10 Lặp lại trên mô hình mã nguồn mở**
>
> Mọi kết quả từ mục 5.2 đến 5.9 dùng một mô hình sinh. Để biết các kết luận chính có phụ thuộc vào Gemini hay không, đề tài chạy lại B1, B1 dùng đoạn trích của B2, B2 và B4 trên tập kiểm thử bằng hai mô hình có trọng số công khai: `gpt-oss-120b` (Phụ lục A) và `Qwen4-35B-A3B` (mục này). Như ở mục 5.9, đây là thực nghiệm bổ sung, chạy sau khi đã thấy kết quả tập kiểm thử. Bốn phép so sánh M1–M4 được chốt trước khi chạy `gpt-oss-120b` và dùng lại nguyên vẹn cho Qwen; khi chạy Qwen, đề tài đã biết kết quả của `gpt-oss-120b`.
>
> **Mô hình.** `Qwen4-35B-A3B` có 35 tỉ tham số, mỗi lượt chỉ kích hoạt khoảng 3 tỉ, phát hành theo giấy phép Apache 2.0 và được gọi qua dịch vụ DeepInfra. Mô hình này khác họ với cả mô hình chính lẫn giám khảo. Nó sinh một đoạn suy luận trước câu trả lời; pipeline chỉ đọc phần câu trả lời. Prompt, kho, bộ truy xuất, k = 5, τ = 0, temperature 0 và tập tình huống giữ nguyên, prompt không được chỉnh theo mô hình mới. Đề tài chỉ so các cấu hình trên cùng một mô hình.
>
> Quy tắc đọc cũng giữ nguyên. M1 hoặc M3 đạt và cùng chiều với Gemini thì kết luận tương ứng lặp lại; không đạt thì ghi là chưa lặp lại được, không coi kết luận trên Gemini là sai. M2 đọc như X1. M4 đạt thì việc khung từ chối nhiều hơn B2 không chỉ có trên Gemini.
>
> *(Bảng 5.19: bốn dòng Q1–Q4 của mục 2, đổi mã thành M1–M4, giữ hai cột Gemini và gpt-oss. Bảng 5.20: bảng của mục 5.)*
>
> **Kết quả ở tình huống trả lời được.** M1 và M3 đạt. Trên Qwen, B2 trả lời đúng 96,6% và B1 dùng đoạn trích của B2 đúng 89,9%, so với 60,7% của B1. H1 và lợi ích của tập đoạn trích vì vậy lặp lại trên Qwen, dù chưa lặp lại được trên `gpt-oss-120b`. M2 cũng đạt, nhưng sát ngưỡng (p sau hiệu chỉnh 0,031) và chỉ dựa vào sáu cụm. Một cụm trong đó không phản ánh lập luận pháp lý: câu trả lời đúng của Qwen thiếu một dấu ngoặc kép trong JSON nên bị đọc thành rỗng và tính là sai. Khi bổ sung dấu còn thiếu rồi chấm lại bằng cùng giám khảo, M2 không còn đạt (5/0 cụm, p = 0,063), ba phép còn lại vẫn đạt. Đề tài vì vậy chưa kết luận các vòng trao đổi có đóng góp riêng.
>
> **Kết quả ở tình huống thiếu dữ kiện.** M4 đạt: B4 trả lời 33,3% số tình huống thiếu dữ kiện, B2 trả lời 81,8%. Đây là phép so sánh duy nhất đạt trên cả ba mô hình. Qwen ít tự từ chối (B2 từ chối đúng 6/33), và cả 16 lần B4 từ chối thêm đều do cổng dùng danh sách dữ kiện thiếu của phản biện. Cái giá là 4/89 tình huống trả lời được bị từ chối nhầm, ba trong số đó vì khối thứ bậc còn báo xung đột luật chưa giải quyết.
>
> **Trên cả tập.** B4 xử lý đúng 86,1% trên Qwen, cao hơn B2 10,7 điểm phần trăm ([4,1; 17,5], 17/4 cụm, p = 0,007) và cao hơn B1 32,0 điểm ([23,0; 41,2], p < 0,001). Hai phép này được tính thêm và chưa hiệu chỉnh. Trên Gemini và `gpt-oss-120b`, B4 chưa hơn B2 có ý nghĩa thống kê.
>
> **Trích dẫn.** Câu trả lời của Qwen dài gấp khoảng sáu lần của Gemini và dẫn nhiều Điều ngoài đáp án: độ chính xác trích dẫn của B4 là 0,252, so với 0,784 trên Gemini, còn độ đầy đủ là 0,925 so với 0,876. Trong các câu trích đủ Điều căn cứ, 0–14% bị chấm sai suy luận tuỳ cấu hình, so với 2–9% trên Gemini và 22–29% trên `gpt-oss-120b`.

**Đoạn B4 rút gọn, cuối mục 5.10:**

> **Một bản rút gọn của B4.** Đề tài thử thay hai vòng tranh luận, bước tổng hợp và vòng sửa bằng một lượt phản biện độc lập. Câu trả lời lấy từ B1 dùng đoạn trích của B2; tác nhân phản biện đọc cùng đoạn trích nhưng không thấy câu trả lời; hệ thống từ chối khi bản trả lời tự từ chối hoặc phản biện nêu dữ kiện còn thiếu. Bản này tốn 5 lượt gọi thay vì 13–15. Ý tưởng hình thành sau khi xem lỗi của B4 trên Gemini và `gpt-oss-120b`, nên phép thử đáng tin nhất là trên Qwen. Biên "không kém" được chốt trước ở 10 điểm phần trăm. Trên Qwen, bản rút gọn xử lý đúng 94/122 tình huống, B4 105/122 (−9,0 điểm, [−16,7; −1,6]), nên chưa đủ cơ sở để nói nó không kém B4. Trong 11 tình huống chênh lệch, sáu là lần từ chối đúng (16/33 so với 22/33), năm thuộc nhóm trả lời được (78/89 so với 83/89). Trên Gemini, bản rút gọn xử lý đúng 91/122 so với 98/122 (−5,7 điểm, [−11,3; 0,0]), cũng chưa đủ cơ sở. Trên `gpt-oss-120b`, bản rút gọn không kém B4 quá 10 điểm (+2,5 điểm, [−6,2; 11,0]). B4 đầy đủ vì vậy vẫn là cấu hình được đề xuất; bản rút gọn chỉ đáng cân nhắc khi cần giảm số lượt gọi.

**Phụ lục A:** chuyển nguyên phần `gpt-oss-120b` của mục 5.10 hiện tại, đổi Bảng 5.19, 5.20 thành A.1, A.2, không bớt số nào.

**Các chỗ khác phải sửa theo:**

| Chỗ | Nội dung mới |
|---|---|
| Tóm tắt, Abstract | "Bốn cấu hình được chạy lại trên hai mô hình mã nguồn mở, `Qwen4-35B-A3B` và `gpt-oss-120b`." Tỉ lệ trả lời khi thiếu dữ kiện: 33,3% so với 81,8% trên Qwen, 42,4% so với 72,7% trên `gpt-oss-120b`. "Tranh luận làm tăng tỉ lệ trả lời đúng trên Gemini và Qwen, chưa lặp lại được trên `gpt-oss-120b`." |
| 1.4.2, 1.6.1, 4.1 | Hai mô hình lặp lại; "giảm việc trả lời khi thiếu dữ kiện trên cả ba mô hình sinh"; lợi ích về độ đúng lặp lại trên một trong hai mô hình mã nguồn mở |
| 3.6.1 | Giám khảo khác họ với cả ba mô hình sinh; thêm độ dài câu của Qwen vào ý thiên lệch độ dài |
| 5.4.1, 5.12, 6.1.2 (RQ2) | H1 được ủng hộ trên Gemini, lặp lại trên Qwen (96,6% so với 60,7%, p sau hiệu chỉnh < 0,001), chưa lặp lại được trên `gpt-oss-120b` (58,4% so với 50,6%, 0,754) |
| 5.6, 5.11.1, 6.1.2 (RQ1) | Thêm Qwen: 0–14% (trích đủ Điều) và 0–15% (đủ Điều trong prompt) |
| 5.11.1, 6.1.1 | B4 với B2 trên cả tập: hơn trên Qwen (+10,7 điểm, p = 0,007, tính thêm), chưa hơn có ý nghĩa thống kê trên hai mô hình kia |
| 5.11.3 | Thêm hai giới hạn: hai câu của Qwen hỏng JSON bị đọc thành rỗng và ảnh hưởng tới M2; giám khảo không nhất quán ở một tình huống cặp L8 |
| 6.1.2 (RQ4) | Khung trả lời ít hơn tranh luận ở nhóm thiếu dữ kiện trên cả ba mô hình; độ phủ giảm 4,5 điểm trên Qwen, 13,5 điểm trên `gpt-oss-120b` |
| 6.2 | "Ba mô hình sinh, một mô hình cho phần lớn phân tích" |
| 6.3, hướng 2 | Đã thử trên tập kiểm thử (mục 5.10), không còn là hướng chưa làm; viết lại thành: giữ câu trả lời của B4, đổi phản biện hoặc quy tắc cổng |

## 10. Việc cần tác giả quyết

1. Đọc bảng ở mục 2–4 và câu soạn sẵn ở mục 9.
2. Chọn chỗ cắt trang: thân bài không tính bảng đang đúng 80 trang. Mục 5.10 mới ngắn hơn bản cũ gần nửa trang (888 so với 1.067 chữ, không kể bảng) vì phần `gpt-oss-120b` sang phụ lục; Kế hoạch 8 cần thêm khoảng một trang. Đề nghị: chỉ chuyển mục 4.6 (tái lập và ghi vết, 1,5 trang) sang phụ lục là đủ.
