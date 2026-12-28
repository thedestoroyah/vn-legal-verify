# Nghiên cứu hướng B4 v2 (28/12/2026)

> **Trạng thái (28/12, 18:15):** thăm dò xong. Tác giả đồng ý chạy trên tập kiểm thử cùng Qwen4-35B lúc 20:00 ngày 28/12, theo `2026-12-28-plan7-qwen-and-b4-v2.md`. **Mục 9 là phần bổ sung buổi tối: bản nên dùng là phản biện bằng một mô hình khác (`b4_v2x`).** Mục 1–8 viết trước đó, giữ nguyên. Các bản chốt trước ở `results/v2-thu-huong/` (có trong git); mã thử và dữ liệu thô ở `results/v2-thu-huong/ma_va_du_lieu/` (không theo dõi trong git).

## 1. Kết luận ngắn

**Đề xuất: rút B4 từ 13 lượt gọi xuống 5.** Giữ ba truy vấn theo góc nhìn. Thay hai vòng tranh luận, bước tổng hợp và vòng sửa bằng một lượt trả lời và một lượt phản biện độc lập. Từ chối khi bản trả lời tự từ chối hoặc phản biện nêu dữ kiện còn thiếu.

Trên 293 bản tự soạn không dùng để chỉnh, tính cả câu trả lời lẫn từ chối, hai mô hình gộp lại: v2 đúng 246 (0,840), B4 đúng 238 (0,812), chênh +0,027, khoảng tin cậy 95% [−0,017; +0,073], p = 0,345. Chỉ xét kết luận, bỏ qua trích dẫn: 260 (0,887) và 256 (0,874), chênh +0,014 [−0,032; +0,058].

**Đọc đúng mức:** chưa đủ bằng chứng v2 tốt hơn B4. Trên các bộ này, v2 khó có khả năng kém B4 quá 5 điểm, mà chỉ dùng khoảng một phần tư số token.

## 2. Dữ liệu đã dùng

| Bộ | Gồm | Vai trò |
|---|---|---|
| Cũ (53) | 28 tình huống phát triển và 25 biến thể viết từ chúng; 20 phải từ chối | Để chỉnh prompt |
| Mới (68) | 34 cặp từ các Điều chưa dùng trong 150 tình huống: một bản đủ, một bản khuyết đúng dữ kiện quyết định | Để kiểm |
| Khó (66) | 22 tình huống × 3 bản: đủ (E), khuyết (M), đủ nhưng có một điều chưa rõ không liên quan (N) | Để kiểm |
| Lập luận (26) | Trả lời được; khó ở chỗ chọn đúng luật hoặc phải nối nhiều quy định | Để kiểm câu trả lời |
| Nhiều Điều (27) | Trả lời được; mỗi tình huống cần hai Điều, 13 cặp có dẫn chiếu nhau và 14 cặp không | Để kiểm câu trả lời |

Bốn bộ để kiểm đều chốt cách so trước khi chạy. Cả năm bộ do trợ lý viết, **chưa ai có chuyên môn luật duyệt**, và dễ hơn tập kiểm thử. Chỉ dùng để chọn hướng, không đưa số vào khoá luận như kết quả chính.

G là `gemini-3.1-flash-lite`, O là `gpt-oss-120b`.

## 3. v2 so với B4

### 3.1 Cả hệ thống

Đúng khi trả lời đúng, hoặc từ chối đúng ở tình huống thiếu dữ kiện. Mỗi ô ghi hai cách chấm: prompt giám khảo của dự án / chỉ xét kết luận. Cả hai do gpt-oss chấm.

| Cách | G, mới (68) | G, khó (66) | O, mới (68) | O, khó (66) | O, lập luận (25) |
|---|---|---|---|---|---|
| Chỉ bản nháp | 47 / 49 | 55 / 55 | 42 / 45 | 44 / 50 | 16 / 22 |
| **v2 gọn** | 63 / 64 | 61 / 61 | 58 / 59 | 48 / 54 | 16 / 22 |
| v2, hai lượt kiểm cùng báo thiếu | 64 / 66 | 62 / 62 | 56 / 58 | 48 / 54 | – |
| v2, 2/3 phiếu của hai mô hình | 64 / 66 | 63 / 63 | – | – | – |
| **B4 đầy đủ** | 60 / 62 | 57 / 58 | 54 / 57 | 51 / 56 | 16 / 23 |

| v2 gọn so với B4 | Prompt giám khảo của dự án | Chỉ xét kết luận |
|---|---|---|
| Gemini (134) | +0,052 [0,000; +0,111], p = 0,180 | +0,037 [−0,015; +0,090], p = 0,344 |
| gpt-oss (159) | +0,006 [−0,061; +0,076], p = 1,0 | −0,006 [−0,067; +0,055], p = 1,0 |

Bộ lập luận thiếu một tình huống vì B4 lỗi API. gpt-oss không tất định: chạy lại cùng prompt có thể lệch một, hai câu.

### 3.2 Riêng quyết định trả lời hay từ chối

Trong ngoặc: số từ chối đúng; số từ chối nhầm.

| Cách | G, mới | G, khó | O, mới | O, khó | G, cũ | O, cũ |
|---|---|---|---|---|---|---|
| Bản nháp (prompt B1) | 49/68 (16; 1) | 57/66 (13; 0) | 48/68 (14; 0) | 54/66 (10; 0) | 39/53 (6; 0) | 39/53 (6; 0) |
| Kiểm điều kiện sau khi kết luận | 55/68 (22; 1) | 60/66 (16; 0) | 59/68 (27; 2) | 60/66 (17; 1) | 42/53 (9; 0) | – |
| Kiểm điều kiện trước khi kết luận | 64/68 (32; 2) | 61/66 (22; 5) | 60/68 (30; 4) | 61/66 (19; 2) | 49/53 (19; 3) | 43/53 (15; 5) |
| **v2 gọn** (nháp hoặc phản biện) | 64/68 (33; 3) | 63/66 (21; 2) | 62/68 (30; 2) | 58/66 (16; 2) | 48/53 (18; 3) | 46/53 (13; 0) |
| v2, hai lượt kiểm cùng báo thiếu | 66/68 (33; 1) | 64/66 (21; 1) | 61/68 (28; 1) | 58/66 (14; 0) | 50/53 (18; 1) | 44/53 (11; 0) |
| v2, 2/3 phiếu của hai mô hình | 66/68 (33; 1) | 65/66 (22; 1) | – | – | 51/53 (19; 1) | – |
| B4, tổng hợp kiểu kiểm trước | – | 61/66 (20; 3) | 61/68 (32; 5) | 62/66 (20; 2) | – | – |
| **B4 đầy đủ** | 63/68 (31; 2) | 61/66 (20; 3) | 58/68 (28; 4) | 58/66 (17; 3) | 43/53 (18; 8) | – |

Hai phép so chính chốt trước trên bộ khó, v2 gọn với B4: gpt-oss 58 và 58 (4/4 cụm, p = 1,0); Gemini 63 và 61 (3/1 cụm, p = 0,625). Gộp bộ mới và bộ khó trên hai mô hình: 247 và 240/268, chênh +0,026 [−0,011; +0,063], p = 0,286.

## 4. Rút ra được gì

1. **Các vòng tranh luận không làm quyết định tốt hơn.** Phản biện sau khi đọc các tác nhân khác (vòng 2) đúng 178/200, trước đó (vòng 1) 180/200. Khi bước cuối dùng cùng một prompt kiểm điều kiện, có tranh luận đúng 184/200, không có đúng 182/200 (8/7 cụm, p = 1,0).
2. **Phần có ích là một lượt kiểm riêng xem dữ kiện đã đủ chưa.** Trên bộ mới và bộ khó, bản nháp một mình bỏ sót 41–59% số tình huống thiếu dữ kiện; thêm một lượt phản biện độc lập thì còn 3–27%.
3. **Câu trả lời một lượt không kém câu trả lời sau tranh luận.** Trong các câu đã trả lời, kết luận đúng 168/180 ở bản nháp và 160/169 ở B4 (B4 còn từ chối nhầm 12 câu, bản nháp 1 câu). Bản nháp trích ít điều luật thừa hơn ở cả năm bộ: độ chính xác trích dẫn 0,67–0,91 so với 0,62–0,81. Độ phủ Điều căn cứ bằng nhau trên Gemini, thấp hơn B4 0,02–0,07 trên gpt-oss. Số đã công bố trên tập kiểm thử cùng chiều về độ chính xác (0,812 so với 0,784 trên Gemini; 0,683 so với 0,645 trên gpt-oss), còn độ phủ thì B4 cao hơn khoảng 0,03 ở cả hai mô hình.
4. **Thứ tự suy luận có tác dụng với mô hình không tự suy luận trước.** Cùng một chỉ dẫn, Gemini kiểm điều kiện *trước* khi kết luận đúng 125/134, kiểm *sau* đúng 115/134 (14/3 cụm, p = 0,013). Phần lợi chủ yếu ở bộ mới; ở bộ khó chỉ 61 và 60/66, vì kiểm trước cũng từ chối nhầm nhiều hơn. Trên gpt-oss không thấy khác (121 và 119/134).
5. **Đã chạm trần ở bước quyết định.** Gộp sáu bộ, năm quy tắc tốt nhất đều đúng 333–337/376. Chỉnh thêm prompt là đuổi theo nhiễu.
6. **Đòi hai lượt kiểm khác nhau cùng báo thiếu là gợi ý đáng theo dõi trên Gemini.** Cả hệ thống 126/134 so với 117 của B4 (7/0 cụm, p = 0,016); thêm phiếu của gpt-oss được 127. Quy tắc này chọn sau khi xem bộ cũ và bộ mới, p chưa hiệu chỉnh, và trên gpt-oss không có lợi (104 so với 105). Riêng bộ khó, phép kiểm sạch duy nhất: 62 và 63 so với 57/66.
7. **Khi từ chối, các cách đều nêu đúng dữ kiện thiếu** (đọc tay trên Gemini: phản biện 50/50, kiểm trước 49/50, B4 48/48). Thêm một lượt viết hướng dẫn "nếu… thì…" cũng dùng được: đọc tay 33 câu, 32 câu đúng cả hai nhánh.

## 5. Đã thử và bỏ

**Hai hướng cải thiện câu trả lời, chốt trước rồi mới chạy:**

- **Trả lời theo trình tự** (quan hệ pháp luật, chọn luật theo thứ bậc, đối chiếu điều kiện, rồi kết luận; tức gập các khối của B4 vào một lượt). gpt-oss: 78 so với 78/103 câu đúng của prompt B1. Gemini: 69 so với 73/78. **Bỏ, giữ prompt B1.**
- **Làm giàu đoạn trích bằng mã** (thêm truy vấn nguyên văn, kéo theo điều luật được dẫn chiếu; không thêm lượt gọi). Số tình huống có đủ điều luật căn cứ trong đoạn trích tăng từ 16 lên 20/27 trên bộ nhiều Điều, chủ yếu ở các cặp có dẫn chiếu nhau (9 lên 12/13). Nhưng câu trả lời đúng chỉ 27 so với 25/53 (thắng 7, thua 5, p = 0,774; chỉ xét kết luận 46 so với 43), và thêm trích dẫn thừa. **Chưa đủ bằng chứng, không đưa vào v2.** Trên tập phát triển có lúc thấy 10 lên 15/21, nhưng đó là do giám khảo soi trích dẫn: chỉ xét kết luận thì 18 và 17/21. Vì phép so chính không đạt nên không chạy phần kiểm tác hại và phần Gemini của bản chốt trước.

**Các hướng cho bước quyết định,** chỉ thử trên bộ cũ với Gemini; mốc so là phản biện một lượt, 48/53:

| Hướng | Đúng | Vì sao bỏ |
|---|---|---|
| Lọc hai nhánh sau phản biện của B4 | 45 | Chỉ hơn B4 2 câu, kém phản biện một lượt |
| Tách điều kiện rồi đối chiếu, hai lượt | 40 | Bắt 19/20 nhưng từ chối nhầm 12/33 |
| Như trên, thêm lượt lọc | 43 | Lọc mất cả trường hợp thiếu thật |
| Buộc chỉ ra câu trong tình huống đã gợi lên nghi vấn | 39–41 | Bỏ sót nhiều |
| Mô phỏng: trả lời lại hai lần với hai giá trị giả định | 43 | Từ chối nhầm 7/33 |
| Ba tác nhân kiểu SPEC (trích yêu cầu, đối chiếu, giám sát) | 40 | Từ chối nhầm 12/33 |
| Bỏ phiếu 5 lượt, chỉ từ chối khi cả 5 đồng ý | 50 | Tốn thêm 4 lượt để hơn 1–2 câu |
| Phản biện có bảng điều kiện | 47 | Không hơn, prompt dài hơn |

Lọc trích dẫn theo đồng thuận giữa bản trả lời và phản biện (bằng mã, thử trên gpt-oss) tăng độ chính xác trích dẫn khoảng 0,02–0,10 nhưng không đổi số câu trả lời đúng; chưa đưa vào.

## 6. Đề xuất: B4 v2 (bản gọn)

| Khối | v1 | v2 |
|---|---|---|
| Tìm luật | Ba truy vấn theo góc nhìn | Giữ nguyên |
| Sinh câu trả lời | Hai vòng tranh luận, tổng hợp | Một lượt trả lời |
| Phản biện | Tham gia tranh luận | Một lượt độc lập, đọc cùng đoạn trích, không thấy câu trả lời |
| Kiểm chứng, thứ bậc luật, vòng sửa | Có | Bỏ; giữ phần kiểm mã trích dẫn bằng mã |
| Cổng | F_claim, xung đột, dữ kiện thiếu | Từ chối khi bản trả lời tự từ chối hoặc phản biện nêu dữ kiện thiếu |
| Khi từ chối | Nêu dữ kiện thiếu | Thêm hướng dẫn "nếu… thì…" (một lượt, chỉ khi từ chối) |
| Lượt gọi, token vào/ra | 13; khoảng 18.500 / 3.000 | 5; khoảng 4.200 / 660 |

**Bỏ kiểm chứng có làm câu trả lời kém đi không?** Câu trả lời của v2 chính là của cấu hình "B1 dùng đoạn trích của B2", đã chấm trên tập kiểm thử. F_claim của cấu hình đó là 0,954 trên Gemini (B4: 0,944) và 0,833 trên gpt-oss (B4: 0,852). Đây là so sánh mô tả, tính trên các câu mỗi cấu hình đã trả lời.

Đây cũng là hướng phát triển số 2 ở mục 6.3 của khoá luận ("truy xuất theo nhiều góc nhìn cộng một tác nhân phản biện"), nên đưa vào bài rất tự nhiên.

**Điều được phép nói nếu kết quả thuận:** đạt mức gần B4 với chưa tới một nửa số lượt gọi. **Không nói** tranh luận vô ích nói chung: đề tài chỉ thử một kiểu tranh luận, hai mô hình, một miền luật.

### Chạy trên tập kiểm thử (chờ duyệt)

- **Rất rẻ:** bước tìm luật và bước trả lời đã chạy và đã chấm trên cả hai mô hình. Chỉ thêm 122 lượt phản biện mỗi mô hình (Gemini dùng khoá miễn phí); không phải chấm lại.
- **Chỉ là thăm dò**, vì kết quả tập kiểm thử đã được xem nhiều lần. Chạy đúng một lần, không sửa prompt.
- **Phép so chốt trước** (Holm trên hai phép, cùng phương pháp mục 5.1.3): V1, v2 với B4, tỉ lệ xử lý đúng trên 122 tình huống, Gemini; V2, như trên với gpt-oss. Báo kèm từ chối đúng và từ chối nhầm.
- **Báo mô tả, không kiểm định:** bản hai lượt kiểm cùng báo thiếu, và bản 2/3 phiếu của hai mô hình (thêm 122 lượt Gemini miễn phí và 122 lượt gpt-oss).
- **Biên "không kém": 0,10**, cùng biên đã dùng cho độ phủ ở H4. Với 122 tình huống, dù v2 thật sự ngang B4, khả năng kết luận được "không kém quá 0,05" chỉ khoảng 20–40%, còn với biên 0,10 là 60–90% (`power.py`).
- **Cách đọc:** khoảng tin cậy 95% của v2 − B4 nằm trên −0,10 thì viết "không kém quá 10 điểm, tốn 5 lượt thay vì 13"; chứa −0,10 thì viết "chưa đủ để nói không kém"; p Holm < 0,05 theo chiều nào thì báo chiều đó.
- **Dự báo ghi trước** (đã điều chỉnh theo độ khó của tập kiểm thử): Gemini khoảng 0,79 (B4: 0,803), gpt-oss khoảng 0,58 (B4: 0,566), tức gần như ngang nhau. Hai con số 0,82 và 0,65 báo trước đó là lạc quan quá, đã bỏ.

## 7. Hạn chế và chi phí

- Một người viết cả bộ thử lẫn prompt; bản khuyết đều tạo bằng cách làm mờ đúng một dữ kiện.
- Giám khảo ở mục 3 là gpt-oss, không phải giám khảo chính của khoá luận. Nó khớp Gemini 88/99 câu và luôn khắt hơn, hay chấm sai câu đúng kết luận nhưng trích thêm điều luật ngoài đáp án. Vì vậy mục 3.1 báo thêm cách chấm chỉ xét kết luận.
- Hai phép so chính chốt trước của v2 với B4 đều chưa có ý nghĩa thống kê.
- **Chi phí ngày 28/12:** khoảng 2.945 lượt Gemini trả phí, khoảng 54.000 đồng (số dư 71.000 còn 17.000 đồng). Khoản này **không** nằm trong 79.000 đồng ghi ở mục 5.1.6. Sau đó chỉ dùng ba khoá miễn phí (mỗi khoá 15 lượt/phút, 500 lượt/ngày, đặt lại khoảng 15:00) và `gpt-oss-120b`. Không dùng DeepSeek.

## 8. Tài liệu phải trích nếu viết vào khoá luận

- Afane và cộng sự (2026), SPEC, arXiv:2604.19895: kiểm từng yêu cầu của luật trước khi quyết định; tranh luận đa tác nhân chỉ đúng 49% ở nhóm thiếu dữ kiện.
- Vincent và cộng sự (2026), InsufficiencyBench, arXiv:2608.20220: mười mô hình, không mô hình nào vượt F2 = 0,46; hỏi thừa 22–72% ở câu đã đủ.
- Watanabe và cộng sự (2026), ClinDet-Bench, arXiv:2602.22771: dữ kiện thiếu chỉ quan trọng khi làm đổi kết luận.
- Tam và cộng sự (2024), arXiv:2408.02442: ràng buộc định dạng làm giảm khả năng suy luận.
- Tranh luận đa tác nhân so với một tác nhân (mới đọc tóm tắt, phải đọc bài trước khi trích số): Zhang và cộng sự (2025), arXiv:2502.08788, năm khung và chín bộ dữ liệu, thường không hơn chuỗi suy nghĩ hay tự nhất quán dù tốn hơn; Wang và cộng sự (2024), arXiv:2402.18272, chỉ hơn khi prompt không có ví dụ mẫu; Smit và cộng sự (2023), arXiv:2311.17371, không hơn một cách ổn định, nhưng khá lên khi chỉnh tham số.
- Truy xuất theo cấu trúc luật: arXiv:2610.13695 (luật liên bang Đức), so kéo theo dẫn chiếu với kéo theo cấp cha. Chưa đọc toàn văn.

## 9. Bổ sung tối 28/12: Qwen4-35B và phản biện chéo mô hình

Ký hiệu thêm: Q là `Qwen/Qwen4-35B-A3B`. Mọi số ở đây trên cùng đoạn trích do Gemini tìm, bộ mới và bộ khó gộp lại (134 bản: 56 phải từ chối, 78 trả lời được), trừ khi ghi khác. v2 đã khoá từ trước khi thử Qwen.

### 9.1 Ai phản biện thì tốt

| Cách | Từ chối đúng (56) | Từ chối nhầm (78) | Quyết định đúng (134) | Cả hệ thống: giám khảo dự án / chỉ kết luận |
|---|---|---|---|---|
| B4, Gemini | 51 | 5 | 124 | 117 / 120 |
| v2, Gemini tự phản biện | 54 | 5 | 127 | 124 / 125 |
| **v2x, Gemini trả lời, Qwen phản biện** | 53 | **1** | **130** | **126 / 128** |
| v2x, Gemini trả lời, gpt-oss phản biện | 50 | 3 | 125 | 121 / 123 |
| v2, Qwen tự phản biện | 50 | 1 | 127 | 122 / 127 |
| v2x, Qwen trả lời, Gemini phản biện | 54 | 5 | 127 | 122 / 127 |

- v2x (Qwen phản biện) so với B4, cả hệ thống: +0,067 [0,000; +0,134], 8/3 cụm, p = 0,227; chỉ xét kết luận +0,060 [−0,008; +0,128], p = 0,146. **Chưa có ý nghĩa thống kê**, và quy tắc này chọn sau khi xem hai bộ đó.
- Kiểm trên dữ liệu chưa dùng để chọn: 28 tình huống phát triển chính thức, v2x đúng 27, v2 26, B4 24. Trên 53 tình huống trả lời được của bộ lập luận và bộ nhiều Điều, từ chối nhầm 5 (v2x) so với 6 (v2): **lợi thế ở đây nhỏ hơn nhiều**.
- **Phần hơn đến từ người phản biện, không phải từ việc rút gọn.** Nếu B4 cũng thay phản biện trong tranh luận bằng phản biện độc lập của Qwen thì quyết định đúng 130/134, bằng v2x (3/2 cụm, p = 1,0). Rút gọn giúp đạt mức đó với 5 lượt gọi thay vì khoảng 14.
- Quy tắc 2/3 phiếu ở mục 4 lặp lại được khi thay phiếu gpt-oss bằng Qwen: 131/134, đúng bằng lần trước.

**Cảnh báo từ tập phát triển chính thức** (chạy bằng mã thật, Qwen tự tìm luật; 7 tình huống thiếu dữ kiện, 21 trả lời được): Qwen tự phản biện từ chối đúng 3/7, nhầm 1/21; Gemini trả lời, Qwen phản biện 5/7 và 1/21; B4 của Gemini 6/7 và 3/21. Bộ tự soạn dễ hơn thật, và lợi thế của v2x có thể không giữ được trên tập kiểm thử.

### 9.2 Cổng chỉnh được mức thận trọng

Ngưỡng τ của B4 không có tác dụng (τ = 0). Đếm số phản biện cùng nêu dữ kiện thiếu thì chỉnh được. Bốn lượt kiểm (phản biện và kiểm trước, của Gemini và Qwen):

| Cần từ | Từ chối đúng | Từ chối nhầm | Quyết định đúng |
|---|---|---|---|
| 1 phiếu | 56/56 | 10/78 | 124 |
| 2 phiếu | 54/56 | 1/78 | 131 |
| 3 phiếu | 53/56 | 0/78 | 131 |
| 4 phiếu | 45/56 | 0/78 | 123 |

**Hội đồng ba phản biện** (Gemini, Qwen, gpt-oss, cùng một prompt, cùng đoạn trích của Gemini; bảy lượt gọi). Từ chối khi ít nhất 2 trong 3 nêu thiếu:

| Dữ liệu | Hội đồng 2/3 | v2x (Qwen phản biện) | B4 |
|---|---|---|---|
| 28 tình huống phát triển | 28 (7/7; 0 nhầm) | 27 (6/7; 0) | 24 (6/7; 3) |
| 25 biến thể | 23 | 22 | 19 |
| Bộ mới và bộ khó (134) | 129 | 130 | 124 |

Hội đồng hơn B4 (180 so với 167/187, +0,070 [+0,016; +0,126], 14/3 cụm, p = 0,013, chưa hiệu chỉnh và gồm cả dữ liệu dùng để chỉnh; riêng 134 bản: p = 0,23). Nhưng **ngang v2x** (180 so với 179), nên chỉ đáng dùng thêm hai lượt gọi khi muốn chỉnh được mức thận trọng: đòi 1 phiếu thì bắt đủ 56/56 nhưng nhầm 7/78, đòi 2 phiếu 52/56 và 1/78, đòi cả 3 phiếu 49/56 và 1/78.

**Phản biện bỏ sót vì đâu?** Thử trên 28 tình huống phát triển với Qwen:
- *Do đoạn trích.* Cùng 7 tình huống thiếu dữ kiện, Qwen đọc đoạn trích do Gemini tìm thì bắt được 5–6, đọc đoạn trích tự tìm chỉ 3. Ở `ds_in_10`, điều luật then chốt (Điều 236 BLDS) chỉ truy vấn của Gemini tìm ra. Không thấy luật thì không thể biết còn thiếu dữ kiện gì.
- *Do mỗi lần gọi một khác.* Gọi ba lần, chỉ cần một lần báo thiếu: từ 3/7 lên 5/7, từ chối nhầm vẫn 1/21.
- *Do mô hình có thiên hướng khác nhau.* Gemini hay báo thừa nên hợp với quy tắc "cùng báo mới từ chối"; Qwen hay bỏ sót nên hợp với quy tắc "một lần báo là từ chối". **Số phiếu cần nên chọn theo mô hình trên tập phát triển,** giống cách chọn τ.

### 9.3 Các câu hỏi khác

- **Phản biện có nên đọc câu trả lời không?** Qwen: có đọc đúng 126, không đọc 127/134. Không khác, nên giữ cách không đọc vì đơn giản và độc lập hơn.
- **Qwen trả lời có tốt không?** Kết luận đúng 120/131 trên bốn bộ, ngang Gemini (121) và hơn gpt-oss (114). Nhưng Qwen **trích thừa nhiều điều luật**: độ chính xác trích dẫn 0,36–0,43 (Gemini 0,80–0,91).
- **Lọc trích dẫn thừa bằng mã, chéo mô hình** (chỉ giữ Điều mà phản biện của mô hình khác cũng trích, không tốn lượt gọi). Qwen trả lời, Gemini phản biện: độ chính xác 0,43–0,45 lên 0,79–0,89 ở bộ mới và bộ khó, độ phủ không đổi; bộ lập luận 0,41 lên 0,88, độ phủ không đổi; bộ nhiều Điều 0,38 lên 0,68 nhưng **độ phủ giảm 0,06**, quá ngưỡng 0,05 đã chốt trước. Vì vậy không đề xuất xoá trích dẫn; chỉ nên **đánh dấu** căn cứ được cả hai mô hình trích. Cùng một mô hình tự phản biện thì hầu như không lọc được gì.
- **Làm giàu đoạn trích** với Qwen: kết luận đúng 43 lên 47/53, cùng chiều với gpt-oss (43 lên 46). Gộp hai mô hình +0,066 [−0,019; +0,160], p = 0,58. Vẫn chỉ là gợi ý.
- **Lấy đa số ba mô hình cho câu trả lời: không giúp.** Trên bộ lập luận và bộ nhiều Điều, đa số đúng 44/53, riêng Gemini đúng 46/53.
- **Kết luận của hai mô hình trái nhau có báo được câu sai không: không.** Gemini trả lời, Qwen phản biện: báo 0/6 câu sai. gpt-oss trả lời: 3/9. Hai mô hình đọc cùng đoạn trích nên thường sai giống nhau.
- Qwen hỏng định dạng 1/240 lượt phản biện.

### 9.4 Đề xuất cập nhật

1. **Bản nên dùng: `b4_v2x`**, năm lượt gọi như v2, chỉ đổi người phản biện sang một mô hình khác họ. Là phép so V4 tối nay. Lượt trả lời và lượt phản biện không phụ thuộc nhau nên chạy song song được: người dùng chỉ chờ hai bước nối tiếp (sinh truy vấn, rồi trả lời cùng lúc với phản biện), trong khi B4 có ít nhất bảy bước nối tiếp (phân tích, truy vấn, vòng 1, vòng 2, tổng hợp, kiểm chứng, thứ bậc).
2. **Bản mở rộng: hội đồng phản biện** gồm ba mô hình khác họ bỏ phiếu độc lập. Không chính xác hơn bản một phản biện, nhưng chỉnh được mức thận trọng, và giữ đúng tinh thần "đa tác nhân" của đề tài: các tác nhân độc lập và khác nhau thật sự, thay vì một mô hình đóng ba vai rồi trao đổi.
3. **Khi từ chối:** nêu dữ kiện thiếu và hướng dẫn "nếu… thì…". Khi trả lời: đánh dấu căn cứ được hai mô hình cùng trích.

Chi phí thử nghiệm buổi tối: khoảng 0,7 USD trên DeepInfra (Qwen khoảng 0,00064 USD mỗi lượt) và khoảng 110 lượt Gemini miễn phí.

### 9.5 Tài liệu nên thêm (hai bài đầu đã đọc phần phương pháp; bài thứ ba mới đọc tóm tắt)

- Joren và cộng sự (2025), *Sufficient Context: A New Lens on Retrieval Augmented Generation Systems*, ICLR 2025, arXiv:2411.06037. Một mô hình riêng gán nhãn ngữ cảnh đã đủ để trả lời chưa (đúng 93% so với nhãn người), chạy tách khỏi bước sinh, rồi ghép với độ tự tin của mô hình để chỉnh mức từ chối. **Giống v2:** kiểm riêng, và chỉnh được mức thận trọng. **Khác:** họ xét đoạn văn truy xuất có đủ không, v2 xét dữ kiện của vụ việc có đủ không. Họ cũng cảnh báo rằng chỉ dựa vào tín hiệu "chưa đủ" thì có thể làm giảm kết quả chung, vì mô hình vẫn trả lời đúng một phần câu thiếu ngữ cảnh.
- Feng và cộng sự (2024), *Don't Hallucinate, Abstain: Identifying LLM Knowledge Gaps via Multi-LLM Collaboration*, ACL 2024, arXiv:2402.00367. Cách "cooperate": mô hình khác (hoặc chính nó đóng vai chuyên gia) đọc câu trả lời rồi góp ý, một mô hình phán quyết có từ chối không. Cách "compete": đưa thông tin trái ngược, mô hình đổi ý thì từ chối. Hơn cách tốt nhất trước đó tới 19,3% về độ chính xác từ chối. **Khác v2x:** ở v2x người phản biện không thấy câu trả lời, và quyết định bằng mã nên không cần lượt phán quyết.
- Kirichenko và cộng sự (2025), *AbstentionBench: Reasoning LLMs Fail on Unanswerable Questions*, arXiv:2506.09038: tinh chỉnh suy luận làm khả năng từ chối giảm trung bình khoảng 24%. Liên quan trực tiếp tới Qwen và gpt-oss: một mình, Qwen chỉ từ chối 29/56 tình huống thiếu dữ kiện; thêm một lượt phản biện thì được 50/56.
