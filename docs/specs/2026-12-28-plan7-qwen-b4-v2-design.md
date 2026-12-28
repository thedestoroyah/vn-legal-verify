# Kế hoạch 7: Qwen4-35B là mô hình mã nguồn mở, và B4 v2 trên tập kiểm thử

> **Trạng thái (28/12/2026, tối):** chốt trước khi chạy. `dev-q4` xong 18:39: 28/28 câu ở năm cấu hình, 0 lỗi, 0 câu hỏng JSON; lượt tìm luật trùng 28/28 với lần chạy 21/12. Tác giả đồng ý chạy Qwen lúc 20:00 ngày 28/12, kèm B4 v2. Lúc commit file này chưa có câu trả lời nào của Qwen hay của `b4_v2` trên tập kiểm thử. **Bổ sung 18:05 và 18:25, vẫn trước khi chạy:** thêm phép so V4, cấu hình `b4_v2x` và một phép mô tả.

**Vì sao làm.** GVHD đề nghị (buổi 28/12) thêm một mô hình mã nguồn mở là Qwen4-35B, vì không thích `gpt-oss-120b`. B4 v2 đi kèm vì gần như không tốn thêm: câu trả lời của nó chính là của `b1_wide`.

Đây là **thực nghiệm bổ sung, thăm dò**, ngoài phần đăng ký trước (Kế hoạch 3). Không đổi kết luận H1–H4, X1–X2, M1–M4, K1–K2 đã báo.

## Thiết kế

| Mục | Chốt |
|---|---|
| Mô hình | `Qwen/Qwen4-35B-A3B` (35 tỉ tham số, 3 tỉ kích hoạt; Apache 2.0; 12/2026) qua DeepInfra, cùng nhà cung cấp với `gpt-oss-120b` |
| Tham số | temperature 0, không truyền gì thêm; mô hình mặc định bật suy luận. k = 5, τ = 0 |
| Giữ nguyên | Prompt, kho, bộ truy xuất, file tình huống (`freeze.json`), giám khảo `deepseek-flash@73542ed2c8053d571c85d712aa4ac397` |
| Cấu hình, thứ tự | `b2` → `b1_wide` → `b4` → `b4_v2` → `b1` (các cấu hình sau dùng lại cache của `b2`) |
| Tag | `dev-q4` (28, chỉ kiểm công cụ, không chấm), `locked-q4` (122) |

**`b4_v2`** (`legal_verify/pipelines/b4_v2.py`): ba truy vấn theo góc nhìn; một lượt trả lời bằng prompt B1; một lượt phản biện độc lập đọc cùng đoạn trích, không thấy câu trả lời. Từ chối khi bản trả lời tự từ chối hoặc phản biện nêu dữ kiện thiếu. Năm lượt gọi. Định nghĩa này đã khoá lúc 16:08 ngày 28/12 (commit `8ed9314`), trước khi thử Qwen trên bất kỳ bộ nào.

**`b4_v2x`** (phản biện chéo): như `b4_v2`, nhưng lượt phản biện do một mô hình khác làm. Vẫn năm lượt gọi. Lý do thêm: trên hai bộ tự soạn không dùng để chỉnh (134 bản), Gemini trả lời và Qwen phản biện quyết định đúng 130, so với 127 khi Gemini tự phản biện và 124 của B4; phần hơn chủ yếu là bớt từ chối nhầm (1/78 so với 5/78). Quy tắc này chọn sau khi xem hai bộ đó nên phải kiểm lại ở đây.

`b4_v2` cũng chạy trên Gemini (tag `locked-v1-j2`) và `gpt-oss-120b` (tag `locked-m2`), nơi `b4` đã được chấm bằng cùng phiên bản giám khảo.

## Phép so chốt trước

Phương pháp như Kế hoạch 3: kiểm định dấu chính xác theo cụm, khoảng tin cậy 95% bootstrap theo cụm 10.000 lần, seed 2026, α = 0,05.

**Nhóm Q: kết quả trên Gemini có lặp lại trên Qwen không** (Holm trên 4 p, giống hệt M1–M4; `analysis.model2`):

| Mã | A với B | Chỉ số | Tập | Đối chiếu Gemini / gpt-oss |
|---|---|---|---|---|
| Q1 | B2 với B1 | xử lý đúng | Trả lời được (89) | +0,247 / +0,079 |
| Q2 | B2 với `b1_wide` | xử lý đúng | Trả lời được (89) | +0,045 / −0,034 |
| Q3 | `b1_wide` với B1 | xử lý đúng | Trả lời được (89) | +0,202 / +0,112 |
| Q4 | B4 với B2 | tỉ lệ trả lời, thấp hơn là đạt | Thiếu dữ kiện (33) | −0,273 / −0,303 |

**Nhóm V: B4 v2 với B4** (xử lý đúng trên cả 122 tình huống, Holm trên 4 p; `analysis.lean`): V1 Qwen, V2 Gemini, V3 `gpt-oss-120b`, V4 `b4_v2x` với Gemini trả lời và Qwen phản biện, so với B4 trên Gemini. **V1 là phép đáng tin nhất**, vì chưa ai xem kết quả của Qwen trên tập kiểm thử; hai mô hình kia đã được xem nhiều lần khi nghĩ ra v2.

**Biên "không kém" là 0,10**, cùng biên đã dùng cho độ phủ ở H4. Với 122 tình huống, biên 0,05 gần như không thể kết luận được dù v2 thật sự ngang B4.

**Báo mô tả, không kiểm định:** xử lý đúng theo bốn nhóm; từ chối đúng, từ chối nhầm; lượt gọi; số câu hỏng định dạng; đường đánh đổi giữa từ chối đúng và từ chối nhầm khi đòi 1, 2 hay 3 phản biện cùng nêu thiếu (phản biện của Gemini, Qwen, `gpt-oss-120b` trên cùng đoạn trích của Gemini), trong đó mức 2 trong 3 ("hội đồng", `b4_v2p`) báo kèm chênh lệch với B4 và khoảng tin cậy, p chưa hiệu chỉnh; và (bổ sung 18:25, trước khi chạy) B4 thay phản biện trong tranh luận bằng phản biện của Qwen, tính từ câu trả lời `b4_no_gate` đã chấm ở `locked-v1`, đặt cạnh `b4_v2x` tính từ `b1_wide` ở `locked-v1-x` (cùng phiên bản giám khảo cũ). Mục đích: tách phần do đổi người phản biện với phần do rút gọn. Trên bộ tự soạn hai bản bằng nhau (130/134).

## Cách đọc

- **Q1, Q3:** đạt và cùng chiều Gemini thì viết "lặp lại trên Qwen". Không đạt thì viết "chưa lặp lại được", báo chênh lệch và khoảng tin cậy.
- **Q2:** không đạt và chênh lệch < 0,05 thì viết "không phát hiện đóng góp riêng của các vòng trao đổi". Đạt thì viết đóng góp này phụ thuộc mô hình.
- **Q4:** đạt thì cơ chế từ chối của khung có trên cả ba mô hình.
- **V1–V4:** p Holm < 0,05 thì báo chiều đó (hơn hoặc kém). Không thì xem cận dưới khoảng tin cậy: trên −0,10 viết "không kém B4 quá 10 điểm, tốn 5 lượt gọi thay vì 13–14"; không trên −0,10 viết "chưa đủ để nói không kém".
- Nếu V1 trái chiều V2, V3 thì báo cả ba, không chọn mô hình thuận.
- Hơn 5% số câu của một cấu hình hỏng JSON: dừng, báo tác giả, không sửa prompt.
- **Báo đủ mọi kết quả**, kể cả khi Qwen kém. `gpt-oss-120b` chuyển xuống phụ lục nhưng giữ nguyên số liệu M1–M4.

**Không làm:** không chỉnh prompt theo Qwen; không chạy lại cấu hình nào của Gemini hay gpt-oss ngoài `b4_v2`; không so các mô hình với nhau bằng kiểm định.

## Dự đoán ghi trước

- Q4 nhiều khả năng đạt. Q1 và Q3 dương, khả năng đạt khoảng một nửa. Q2 không đạt.
- V1–V3: v2 gần ngang B4 (Gemini khoảng 0,79 so với 0,803; `gpt-oss` khoảng 0,58 so với 0,566; Qwen chưa có cơ sở để đoán mức, đoán chênh trong khoảng ±0,03). V4: khoảng 0,81.
- **Hạ dự đoán lúc 18:45, sau khi chạy `dev-q4` và vẫn trước tập kiểm thử:** trên 7 tình huống thiếu dữ kiện của tập phát triển, Qwen tự phản biện chỉ từ chối đúng 3/7 (nhầm 1/21), bằng B4 của Qwen (3/7, 0/21); Gemini trả lời, Qwen phản biện được 5/7 (1/21), B4 của Gemini 6/7 (3/21). Thấp hơn nhiều so với bộ tự soạn (50/56 và 53/56), nên V1 và V4 có thể chỉ ngang hoặc thấp hơn B4. Không đổi phép so hay cách đọc nào.

## Cách chạy

`results/run_q4.sh` (không trong git): nạp `.env`, ghi đè `LLM_*` bằng `M2_*`, đổi `LLM_MODEL` sang Qwen. Bốn thay đổi trong mã chỉ để chạy nhanh, không đổi kết quả:
- `legal_verify/retrieval_cache.py` nhớ kết quả tìm luật xuống đĩa.
- `run --workers N` chạy nhiều tình huống song song, vẫn ghi file theo đúng thứ tự.
- Mỗi yêu cầu chờ tối đa 300 giây thay vì 600, vì DeepInfra thỉnh thoảng treo yêu cầu.
- `b4_v2` và `b4_v2x` đọc đúng câu trả lời `b1_wide` đã lưu của cùng mô hình (`run --drafts`), nên văn bản giống hệt bản đã chấm và không phải tìm luật lại.

**Ước tính:** khoảng 2.000 lượt Qwen cho tập kiểm thử (1,3–1,5 USD), 460 lượt cho tập phát triển (0,3 USD), 244 lượt gpt-oss, 122 lượt Qwen cho `b4_v2x`, 122 lượt Gemini bằng khoá miễn phí (hết quota hôm nay thì chạy sau 15:00 ngày 29/12). **Chấm (đính chính 18:35, đo trên tập phát triển):** câu trả lời của Qwen dài gấp 5–7 lần gpt-oss, nên chấm từng mệnh đề có thể tốn 2–5 USD, vượt số dư 2,45 USD. Đêm nay chỉ chấm lập luận (`score --no-claims`, khoảng 350 lượt, 0,3 USD), đủ cho cả tám phép so Q1–Q4, V1–V4. Mệnh đề (F_claim, lỗi E2; chỉ để mô tả) chấm bù khi tác giả nạp thêm. Chấm `b4_v2` và `b4_v2x` không tốn thêm vì văn bản trùng `b1_wide`. Chỉ chấm ngoài 08–11 và 13–17 giờ.
