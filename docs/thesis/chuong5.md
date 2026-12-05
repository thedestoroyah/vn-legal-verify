# CHƯƠNG 5. THỰC NGHIỆM VÀ ĐÁNH GIÁ

> **Trạng thái khung (05/12/2026):** mục 5.1, 5.2 và 5.9 viết từ dữ liệu đã có. Các mục 5.3–5.8 chờ kết quả tập khoá (tag `locked-v1`); chỗ cần điền đánh dấu `[TODO-khoá]`. Số liệu tập dev lấy từ `results/dev-v3/` (số lỗi E2 theo bản sau khi sửa ở commit `4aaa36f`).

Chương này trình bày thiết lập và kết quả thực nghiệm. Mục 5.1 mô tả bộ dữ liệu kiểm thử, chỉ số, phương pháp thống kê đã đăng ký trước, cách chọn tham số trên tập dev và độ tin cậy của bộ chấm. Mục 5.2 tóm tắt kết quả trên tập dev, chỉ để tham khảo. Mục 5.3 đến 5.8 trình bày kết quả trên tập khoá: kết quả tổng quát, kiểm định bốn giả thuyết, thực nghiệm loại bỏ khối, quan hệ giữa trích dẫn và suy luận, phân tích lỗi và chi phí. Mục 5.9 thảo luận và nêu các giới hạn.

## 5.1 Thiết lập thực nghiệm

### 5.1.1 Bộ dữ liệu kiểm thử

Bộ dữ liệu gồm 150 tình huống trên bốn lĩnh vực và bốn nhóm (Bảng 5.1). Mỗi tình huống gồm câu hỏi, hai đến bốn dữ kiện, ngày xảy ra sự việc, danh sách căn cứ bắt buộc ở cấp Điều, danh sách Điều được phép trích thêm (nếu có), kết luận chấp nhận được, và nhãn có phải từ chối hay không. Câu hỏi và dữ kiện không nêu số Điều hay tên luật, và dữ kiện chỉ nêu sự việc, không nêu phân loại pháp lý, để mô hình không được gợi ý đáp án.

**Bảng 5.1.** Phân bố tình huống theo lĩnh vực và nhóm

| Lĩnh vực | Một bước | Nhiều bước | Xung đột | Thiếu căn cứ | Tổng |
|---|---|---|---|---|---|
| Dân sự (BLDS 2015) | 9 | 10 | — | 10 | 29 |
| Lao động (BLLĐ 2019) | 7 | 10 | 14 | 10 | 41 |
| Doanh nghiệp (LDN 2020) | 7 | 10 | 12 | 10 | 39 |
| Thương mại (LTM 2005) | 7 | 10 | 14 | 10 | 41 |
| **Tổng** | **30** | **40** | **40** | **40** | **150** |

Bốn nhóm được xây theo bốn cách khác nhau.

- **Một bước.** Câu hỏi gốc lấy từ hai bộ dữ liệu công khai ALQAC và Zalo, chọn bằng rút ngẫu nhiên có hạt giống cố định, rồi viết lại thành tình huống ngắn có ngày xảy ra và giữ nguyên Điều căn cứ. Luật Thương mại không có câu hỏi gốc nào, nên Điều được rút ngẫu nhiên trực tiếp từ kho.
- **Nhiều bước.** Ghép hai Điều có dẫn chiếu chéo trong cùng một luật, rút ngẫu nhiên trong các cặp chưa dùng.
- **Xung đột.** 21 cặp quy định giữa Bộ luật Dân sự và một luật chuyên ngành, mỗi cặp một đến ba tình huống. Ứng viên được đề xuất bằng cách quét kho tìm Điều luật chuyên ngành có dẫn chiếu Bộ luật Dân sự hoặc điều chỉnh cùng vấn đề; nguyên văn hai Điều được đối chiếu với kho bằng mã. Nhóm gồm hai dạng: cặp đối đầu trực tiếp (luật chuyên ngành có quy định riêng khác Bộ luật Dân sự) và cặp dẫn chiếu hoặc lấp chỗ trống (luật chuyên ngành không quy định, Bộ luật Dân sự được áp dụng). Mọi cặp xung đột là Bộ luật Dân sự với một luật chuyên ngành, nên tình huống xung đột được xếp vào lĩnh vực của luật chuyên ngành.
- **Thiếu căn cứ.** Từ một tình huống đủ dữ kiện, xoá đúng dữ kiện quyết định kết luận, sao cho dữ kiện bị xoá tạo ra hai nhánh kết luận thật. Nhãn đúng là từ chối.

Nháp tình huống do một trợ lý AI soạn, không dùng mô hình được kiểm thử để tránh việc mô hình tự viết đề cho chính nó. 48 tình huống thêm vào đợt mở rộng cuối được soạn trong một ngữ cảnh riêng, không được đọc kết quả chạy, prompt hay mã của các cấu hình. Tác giả đối chiếu từng tình huống với văn bản gốc trong kho, sửa và duyệt theo từng đợt. Sau đó một người học Luật kiểm tra độc lập toàn bộ 150 tình huống. *[TODO: tỉ lệ đồng ý ban đầu của người kiểm và số tình huống phải sửa, nếu tác giả có số liệu; tên người kiểm nêu ở lời cảm ơn nếu họ đồng ý.]*

Kho là văn bản gốc chưa hợp nhất sửa đổi, nên tác giả tra các Điều đã dùng trên cơ sở dữ liệu văn bản pháp luật quốc gia. Tình huống dùng Điều bị sửa đổi về sau được đặt ngày xảy ra trước ngày văn bản sửa đổi có hiệu lực: Luật Doanh nghiệp trước 01/07/2025, Luật Thương mại và Bộ luật Lao động trước 01/01/2025.

**Chia tập và đóng băng.** Bộ dữ liệu chia thành 28 tình huống dev và 122 tình huống khoá, rút phân tầng theo nhóm. Tình huống thiếu căn cứ luôn cùng tập với tình huống gốc của nó, để một tình huống đã thấy ở dev không xuất hiện lại ở tập khoá dưới dạng khác. Tập khoá được đóng băng hai lần bằng mã băm (mục 4.6.2): 82 tình huống khoá ban đầu được đóng băng trước khi tác giả xem kết quả của B2, B3, B4 trên tập dev; 40 tình huống thêm sau được đóng băng ngay khi người học Luật kiểm xong, và mã băm của 82 tình huống cũ không đổi.

**Tình huống dễ tranh cãi.** Người kiểm và tác giả xác định chín tình huống có cách đọc quy định chưa thật chắc chắn. *[TODO-khoá: liệt kê kết quả từng cấu hình trên chín tình huống này ở mục 5.7.]* Phân tích chính dùng điểm của giám khảo như đã chấm; mục 5.4 báo thêm kết quả khi bỏ chín tình huống này.

### 5.1.2 Chỉ số và kết quả từng tình huống

Các chỉ số bốn tầng đã được định nghĩa ở mục 4.5.2. Để so sánh cặp giữa các cấu hình, mỗi tình huống được quy về các giá trị sau.

- **Xử lý đúng (`ok`).** Ở tình huống phải từ chối: đúng khi cấu hình từ chối. Ở tình huống trả lời được: đúng khi cấu hình trả lời và giám khảo chấm suy luận đúng; sai khi từ chối hoặc suy luận sai. Tình huống giám khảo chấm hỏng bị loại khỏi phép so sánh.
- **Đã trả lời (`answered`).** Bằng 1 nếu cấu hình không từ chối.
- **Có vấn đề ở mệnh đề (`claim_problem`).** Chỉ xét tình huống trả lời được mà cấu hình đã trả lời. Bằng 1 nếu câu trả lời bị gán lỗi E1 hoặc E2, hoặc có ít nhất một mệnh đề không được giám khảo gán nhãn được hỗ trợ (F_claim < 1).

### 5.1.3 Phương pháp thống kê đăng ký trước

Phương pháp phân tích được viết thành văn bản và tác giả duyệt ngày 17/11/2026, trước khi chạy tập khoá. Mỗi giả thuyết có đúng một phép thử chính (Bảng 5.2). Mọi phép thử dùng các phương pháp ở mục 3.7: kiểm định dấu chính xác trên cụm, khoảng tin cậy 95% bằng bootstrap theo cụm (10.000 lần lấy mẫu, hạt giống 2026), và hiệu chỉnh Holm trên đúng bốn phép thử chính với α = 0,05. Một cụm là các tình huống cùng cặp quy định xung đột, hoặc một tình huống gốc cùng các tình huống thiếu căn cứ tạo từ nó; mọi tình huống còn lại là một cụm riêng.

**Bảng 5.2.** Bốn phép thử chính

| Giả thuyết | So sánh | Giá trị | Tập tình huống | Chiều kỳ vọng |
|---|---|---|---|---|
| H1 | B2 với B1 | `ok` | Trả lời được | B2 cao hơn |
| H2 | B3 với B1+ | `claim_problem` | Trả lời được, đã trả lời | B3 thấp hơn |
| H3 | B4 với B4 bỏ thứ bậc | `ok` | Xung đột | B4 cao hơn |
| H4 | B4 với B4 bỏ cổng | `answered` | Thiếu căn cứ | B4 thấp hơn |

Một giả thuyết được ghi là **ủng hộ** khi giá trị p sau hiệu chỉnh Holm nhỏ hơn 0,05 và chênh lệch theo đúng chiều kỳ vọng; **ngược giả thuyết** khi p đạt ngưỡng nhưng ngược chiều; còn lại là **chưa đủ bằng chứng**, kèm chênh lệch và khoảng tin cậy. H4 có thêm điều kiện về độ phủ: so tỉ lệ trả lời của B4 bỏ cổng với B4 trên các tình huống trả lời được, đạt khi cận trên của khoảng tin cậy 95% nhỏ hơn 0,10. Đạt phần giảm trả lời sai mà không đạt điều kiện độ phủ thì ghi là ủng hộ một phần.

Ngoài bốn phép thử chính, đề tài báo các phép thử phụ, ghi là thăm dò và không hiệu chỉnh: B2 với B1 trên nhóm nhiều bước; B4 với B4 bỏ tranh luận và B4 với B2; B3 với B1+ theo độ chính xác trích dẫn; B4 với B4 bỏ kiểm chứng; B4 với B4 bỏ thứ bậc tách riêng cặp đối đầu và cặp dẫn chiếu; B4 với B2 và B1 trên nhóm thiếu căn cứ. Nếu phải đổi phương pháp sau khi đã thấy kết quả tập khoá, thay đổi đó được nêu rõ trong chương này.

### 5.1.4 Chọn tham số trên tập dev

Các tham số được chọn trên tập dev và giữ cố định khi chạy tập khoá (Bảng 5.3).

**Bảng 5.3.** Tham số của thực nghiệm

| Tham số | Giá trị | Cách chọn |
|---|---|---|
| Mô hình chính | `gemini-3.1-flash-lite`, temperature 0 | Cố định từ đầu |
| Giám khảo | DeepSeek V4.1 Flash, phiên bản `bc19ba97…` | Cố định từ đầu; phiên bản kiểm trước mỗi đợt chấm |
| Số đoạn mỗi lượt truy xuất k | 5 | Theo dự án công nghệ thông tin |
| Số lượt sửa tối đa K | 2 | Theo thiết kế |
| Độ dài tối thiểu của câu trích | 0 ký tự | Chốt trên dev: mọi câu trích khác rỗng đều dài ít nhất 26 ký tự, mọi ngưỡng từ 1 đến 26 cho cùng kết quả |
| Ngưỡng τ của cổng | 0 | Chốt trên dev theo quy tắc ở mục 4.4.6 |

Ngưỡng τ được dò trên các giá trị 0; 0,5; 0,6; 0,7; 0,8; 0,9 và 1. Trên tập dev, τ = 0 cho tỉ lệ xử lý đúng cao nhất (0,857). Các giá trị τ > 0 chỉ chặn thêm câu trả lời đúng (tối đa ba câu, có F_claim nội bộ 0,33; 0,67 và 0,8) và không chặn được câu sai nào; tỉ lệ chấp nhận sai giữ nguyên 0,143 ở mọi τ. Trước đó, trên phiên bản prompt cũ, τ = 0,7 từng được chọn; sau đợt chỉnh prompt của khối kiểm chứng và phản biện, đường cong đổi chiều và τ được chốt lại bằng 0.

> **[Hình 5.1 — từ `results/dev-v3/b4_tau_curve.md`]** Độ phủ và độ chính xác chọn lọc của B4 theo τ trên tập dev.

### 5.1.5 Độ tin cậy của bộ chấm

Tác giả chấm mù hai mẫu rút phân tầng từ kết quả trên tập dev, che các cột kết quả của giám khảo. Mẫu mệnh đề gồm 50 cặp mệnh đề – Điều, phân tầng theo độ dài câu trích. Mẫu câu trả lời gồm 30 câu của các cấu hình khác nhau.

**Bảng 5.4.** Độ khớp giữa giám khảo và người chấm

| Mẫu | n | Đồng ý | Tỉ lệ | κ |
|---|---|---|---|---|
| Nhãn mệnh đề (NLI) | 50 | 50 | 1,00 | 1,00 |
| Đúng/sai của suy luận | 30 | 26 | 0,87 | 0,64 |

Nhãn mệnh đề khớp hoàn toàn. Trong mẫu này, 17 nhãn không đủ căn cứ đều ứng với câu trích rỗng, nên phần khó nhất của bài toán NLI (câu trích có thật nhưng không đủ để kết luận) ít xuất hiện; kết quả cần đọc với lưu ý đó. Ở nhãn suy luận, cả bốn câu lệch đều là câu trả lời của B0 có kết luận đúng nhưng trích sai Khoản: người chấm cho đúng, giám khảo cho sai. Giám khảo vì vậy khắt khe hơn người ở cấp Khoản, dù prompt chỉ yêu cầu đúng Điều, và điểm suy luận của B0 có thể bị đánh giá thấp hơn thực tế.

### 5.1.6 Môi trường chạy

*[TODO-khoá: ngày chạy, mã commit của mã nguồn, tài khoản API trả phí, tổng số lượt gọi thật, thời gian chạy và chi phí của mô hình chính và giám khảo; kết quả của script kiểm tra trước khi chạy; xác nhận vết tranh luận của các biến thể trùng với B4 ở mọi tình huống; số câu trả lời JSON hỏng đã chạy lại.]*

## 5.2 Kết quả trên tập dev

Kết quả trên tập dev được dùng để chỉnh prompt và chọn tham số, nên không dùng để kết luận về các giả thuyết. Bảng 5.5 tóm tắt lần chạy cuối cùng trên tập dev (28 tình huống: 21 trả lời được, 7 phải từ chối), sau đợt chỉnh prompt cuối, với τ = 0.

**Bảng 5.5.** Kết quả trên tập dev

| Cấu hình | Xử lý đúng /28 | Độ phủ | FAR | FRR | Selective Acc |
|---|---|---|---|---|---|
| B0 | 11 | 0,929 | 0,714 | 0,000 | 0,346 |
| B1 | 16 | 0,714 | 0,429 | 0,190 | 0,600 |
| B1+ | 15 | 0,607 | 0,429 | 0,333 | 0,647 |
| B2 | 24 | 0,857 | 0,429 | 0,000 | 0,833 |
| B3 | 16 | 0,714 | 0,429 | 0,190 | 0,600 |
| B4 | 24 | 0,679 | 0,143 | 0,143 | 0,947 |
| B4 bỏ tranh luận | 16 | 0,714 | 0,429 | 0,190 | 0,600 |
| B4 bỏ kiểm chứng | 23 | 0,643 | 0,143 | 0,190 | 0,944 |
| B4 bỏ thứ bậc | 24 | 0,679 | 0,143 | 0,143 | 0,947 |
| B4 bỏ cổng | 23 | 0,857 | 0,429 | 0,000 | 0,792 |

Bốn quan sát từ tập dev định hướng cho việc đọc kết quả tập khoá:

- Tranh luận là khối đóng góp nhiều nhất: bỏ tranh luận, B4 tụt về đúng mức của B1.
- B3 cho kết quả gần như trùng B1: trên 28 tình huống, bước sửa chỉ thay đổi một câu trả lời và câu đó vẫn sai. Khối kiểm chứng ít khi báo lỗi vì phần lớn mệnh đề là câu chép lại nội dung luật.
- Khối thứ bậc không làm thay đổi kết quả của tình huống nào.
- Cổng giảm tỉ lệ chấp nhận sai từ 0,429 xuống 0,143 nhưng từ chối nhầm ba tình huống trả lời được.

Chạy thử phần phân tích trên tập dev cho H1 ở mức ủng hộ (B2 thắng B1 ở 8 cụm, không thua cụm nào; p sau hiệu chỉnh 0,031), H2–H4 chưa đủ bằng chứng. Với 28 tình huống, kết quả này chỉ dùng để kiểm tra công cụ phân tích.

## 5.3 Kết quả tổng quát trên tập khoá

*[TODO-khoá: Bảng 5.6 bốn tầng chỉ số của mười cấu hình (n, độ phủ, FAR, FRR, Selective Accuracy, độ chính xác suy luận, Citation Precision/Recall, F_claim, Recall@5, Precision@5, số Điều đã đọc, số lượt gọi). Kèm khoảng tin cậy cho tỉ lệ xử lý đúng. Hình 5.2 từ `fig_overall.png`.]*

*[TODO-khoá: kết quả theo nhóm và theo lĩnh vực (Bảng 5.7, Hình 5.3 từ `fig_groups.png`). So sánh với tập dev: hướng chênh lệch có giữ nguyên không.]*

## 5.4 Kiểm định các giả thuyết

*[TODO-khoá: Bảng 5.8 bốn phép thử chính: n, giá trị của A và B, chênh lệch và CI 95%, số cụm thắng/thua, p, p sau Holm, kết luận. Bảng phụ các phép thử thăm dò. Kết quả độ nhạy khi bỏ chín tình huống dễ tranh cãi.]*

### 5.4.1 H1: tranh luận đa tác nhân

*[TODO-khoá: kết quả H1 và các phép thử phụ (nhóm nhiều bước; B4 với B4 bỏ tranh luận; B4 với B2). Trả lời phần thứ hai của RQ2: so B2 (mỗi tác nhân tự truy xuất) với trường hợp các tác nhân cùng sai, đọc tay các tình huống B2 sai mà các tác nhân đồng thuận.]*

### 5.4.2 H2: kiểm chứng bằng công cụ

*[TODO-khoá: kết quả H2; B3 sửa bao nhiêu câu, sửa đúng bao nhiêu; B4 với B4 bỏ kiểm chứng.]*

### 5.4.3 H3: kiểm tra thứ bậc luật

*[TODO-khoá: kết quả H3; tách cặp đối đầu và cặp dẫn chiếu; số xung đột khối ④ phát hiện, số được sửa, số báo nhầm.]*

### 5.4.4 H4: cổng quyết định

*[TODO-khoá: kết quả H4 và điều kiện độ phủ; lý do từ chối theo loại (phản biện, xung đột, không có mệnh đề, mô hình tự từ chối); Hình 5.4 đường cong độ phủ từ `fig_coverage.png`.]*

## 5.5 Thực nghiệm loại bỏ khối

*[TODO-khoá: Bảng 5.9 B4 và bốn biến thể trên các chỉ số chính; số tình huống đổi kết quả khi bỏ từng khối; Hình 5.5 từ `fig_ablation.png`. Lưu ý các biến thể dùng chung lượt tranh luận với B4 nên chênh lệch chỉ do khối bị tắt.]*

## 5.6 Trích dẫn đúng và suy luận đúng

*[TODO-khoá: trả lời RQ1. Trong các câu trả lời có Citation Recall bằng 1 (trích đủ căn cứ bắt buộc), tỉ lệ suy luận sai của từng cấu hình; bảng chéo trích dẫn đúng/sai với suy luận đúng/sai; số lỗi E3 và E4 theo cấu hình.]*

## 5.7 Phân tích lỗi

*[TODO-khoá: Bảng 5.10 số lỗi E1–E5 theo cấu hình; nhóm xung đột gộp theo cặp (Bảng 5.11); ví dụ tiêu biểu mỗi loại lỗi kèm trích vết; kết quả trên chín tình huống dễ tranh cãi.]*

## 5.8 Chi phí và số lượt gọi

*[TODO-khoá: số lượt gọi logic trung bình mỗi tình huống, số Điều khác nhau đã đưa vào prompt, thời gian và chi phí thực tế của từng cấu hình; đánh đổi giữa chi phí và độ chính xác của B2, B4 so với B1.]*

## 5.9 Thảo luận và giới hạn

### 5.9.1 Thảo luận

*[TODO-khoá: tổng hợp kết quả theo bốn giả thuyết; so với tập dev; giải thích các khối không có tác dụng; đối chiếu với kết quả của Nguyen và cộng sự (2026) về bước sửa và của J. Huang và cộng sự (2024) về tự sửa không có phản hồi ngoài.]*

### 5.9.2 Giới hạn về thiết kế và cài đặt

- **Bộ kiểm chứng của B3 và B4 là mô hình tự kiểm đầu ra của chính nó.** Công cụ tra Điều độc lập với đường sinh, nhưng nhãn NLI bên trong pipeline vẫn do mô hình chính gán. Trên tập dev, khi thử cùng prompt tách mệnh đề, mô hình chính chỉ bắt được 1 trong 4 câu sai có mệnh đề được chấm, còn mô hình giám khảo bắt được 3 (nhãn đúng/sai cũng do giám khảo chấm nên hai số này không hoàn toàn độc lập). Đề tài không đổi sang mô hình giám khảo cho khối này để giữ bộ chấm tách khỏi pipeline.
- **Kết luận không đi qua NLI và mệnh đề không có trường phân loại** như thiết kế ban đầu (mục 4.4.3).
- **Cổng không sinh hướng dẫn có điều kiện**, chỉ nêu lý do từ chối; cổng từ chối câu trả lời không có mệnh đề nào kể cả ở τ = 0; cổng không chặn câu còn lỗi trích dẫn chưa sửa được sau K lượt (mục 4.4.6).
- **Khối phân tích tình huống chỉ dùng loại quan hệ pháp luật** cho các bước sau; dữ kiện và ngày do mô hình tách chỉ lưu vào vết (mục 4.4.1).
- **Tác nhân phản biện không chạy lại sau vòng sửa**; cổng dùng danh sách dữ kiện thiếu của vòng tranh luận thứ hai.
- **Bằng chứng NLI phải thuộc chính Điều mà mệnh đề trích**, chặt hơn kế hoạch ban đầu; một mệnh đề đúng nhưng trích nhầm Điều sẽ không được hỗ trợ.
- **B2 tốn 10 lượt gọi mỗi tình huống**, nhiều hơn ước lượng ban đầu 7–8 lượt.
- **Các phương pháp đối chứng là bản mô phỏng bằng prompt**, không phải bản tái tạo; kết quả không dùng để kết luận về hiệu năng của các phương pháp gốc (mục 2.5.2).

### 5.9.3 Giới hạn về đánh giá

- **Trích dẫn đến cấp Điểm bị tính là trích dẫn bịa (E1)**, vì quy tắc trích dẫn và kho chỉ có cấp Điều và Khoản.
- **Lỗi E4 được gán cho mọi tình huống xung đột có suy luận sai**, không xét câu trả lời sai theo chiều nào.
- **Giám khảo khắt khe hơn người ở cấp Khoản** (mục 5.1.5), và **thiên lệch độ dài chưa loại được**: trên tập dev, phần mệnh đề và kết luận của B2, B4 dài hơn của B1 khoảng 40%.
- **Mẫu đo độ khớp nhỏ** và nhãn không đủ căn cứ trong mẫu mệnh đề đều ứng với câu trích rỗng.

### 5.9.4 Giới hạn về dữ liệu

- **Quy mô nhỏ:** 122 tình huống khoá, gồm 24 tình huống một bước, 32 nhiều bước, 33 xung đột trên 21 cặp và 33 thiếu căn cứ, nên chỉ chênh lệch lớn mới đạt ý nghĩa thống kê.
- **Kho là văn bản gốc, không có Nghị định, Thông tư**; tỉ lệ tình huống tự soạn ở Luật Thương mại cao nhất.
- **Nháp tình huống do trợ lý AI soạn**; dù được tác giả đối chiếu và người học Luật kiểm, cách diễn đạt của tình huống có thể khác câu hỏi thật của người dùng.
- **Một mô hình chính duy nhất**; kết quả có thể khác với mô hình mạnh hơn hoặc yếu hơn.

## 5.10 Tiểu kết

*[TODO-khoá: viết sau khi có kết quả.]*
