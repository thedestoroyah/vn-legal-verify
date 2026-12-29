# CHƯƠNG 5. THỰC NGHIỆM VÀ ĐÁNH GIÁ

Chương này trình bày thiết lập thực nghiệm (mục 5.1), kết quả trên tập phát triển (mục 5.2) và trên tập kiểm thử (mục 5.3 đến 5.8). Tiếp theo là các thực nghiệm bổ sung, chạy sau khi đã thấy kết quả tập kiểm thử: tách tranh luận khỏi truy xuất (mục 5.9), lặp lại trên hai mô hình mã nguồn mở và cải tiến cổng quyết định (mục 5.10, Phụ lục A). Mục 5.11 thảo luận và nêu các giới hạn.

## 5.1 Thiết lập thực nghiệm

### 5.1.1 Bộ dữ liệu kiểm thử

Bộ dữ liệu gồm 150 tình huống trên bốn lĩnh vực và bốn nhóm (Bảng 5.1). Mỗi tình huống gồm câu hỏi, một đến năm dữ kiện (phần lớn là ba hoặc bốn), ngày xảy ra sự việc, danh sách căn cứ bắt buộc ở cấp Điều, danh sách Điều được phép trích thêm (nếu có), kết luận chấp nhận được, và nhãn có phải từ chối hay không. Câu hỏi và dữ kiện không nêu số Điều hay tên luật, và dữ kiện chỉ nêu sự việc, không nêu phân loại pháp lý, để mô hình không được gợi ý đáp án. Mỗi tình huống có một mã, ví dụ `ld_mh_01`: phần đầu là lĩnh vực (`ds`, `ld`, `dn`, `tm`), phần giữa là nhóm (`sh` một bước, `mh` nhiều bước, `in` thiếu dữ kiện). Tình huống xung đột có mã `cf` kèm mã cặp quy định, ví dụ `cf_L8_2` là tình huống thứ hai của cặp L8 (T: thương mại, L: lao động, D: doanh nghiệp).

**Bảng 5.1.** Phân bố tình huống theo lĩnh vực và nhóm

| Lĩnh vực | Một bước | Nhiều bước | Xung đột | Thiếu dữ kiện | Tổng |
|---|---|---|---|---|---|
| Dân sự (BLDS 2015) | 9 | 10 | — | 10 | 29 |
| Lao động (BLLĐ 2019) | 7 | 10 | 14 | 10 | 41 |
| Doanh nghiệp (LDN 2020) | 7 | 10 | 12 | 10 | 39 |
| Thương mại (LTM 2005) | 7 | 10 | 14 | 10 | 41 |
| **Tổng** | **30** | **40** | **40** | **40** | **150** |

Bốn nhóm được xây theo bốn cách khác nhau.

- **Một bước.** Câu hỏi gốc lấy từ hai bộ dữ liệu công khai: dữ liệu cuộc thi ALQAC (C. Nguyen và cộng sự, 2022; Do và cộng sự, 2024) và bộ truy xuất văn bản luật của Zalo (GreenNode, không ghi năm). Câu hỏi được chọn bằng rút ngẫu nhiên có hạt giống cố định, rồi viết lại thành tình huống ngắn có ngày xảy ra và giữ nguyên Điều căn cứ. Luật Thương mại không có câu hỏi gốc nào, nên Điều được rút ngẫu nhiên trực tiếp từ kho.
- **Nhiều bước.** Ghép hai Điều có dẫn chiếu chéo trong cùng một luật, rút ngẫu nhiên trong các cặp chưa dùng.
- **Xung đột.** 21 cặp quy định giữa Bộ luật Dân sự và một luật chuyên ngành, mỗi cặp một đến ba tình huống. Ứng viên được đề xuất bằng cách quét kho tìm Điều luật chuyên ngành có dẫn chiếu Bộ luật Dân sự hoặc điều chỉnh cùng vấn đề; nguyên văn hai Điều được đối chiếu với kho bằng mã. Nhóm gồm hai dạng: cặp đối đầu trực tiếp (luật chuyên ngành có quy định riêng khác Bộ luật Dân sự) và cặp dẫn chiếu hoặc lấp chỗ trống (luật chuyên ngành không quy định, Bộ luật Dân sự được áp dụng). "Xung đột" ở đây được hiểu là hai quy định cùng có vẻ áp dụng được cho một tình huống, kể cả khi Bộ luật Dân sự tự dành chỗ cho luật khác. Ở một số cặp, ví dụ chuyển nhượng vốn góp và cổ phần, quy định phía Bộ luật Dân sự chỉ là quy tắc chung về hợp đồng. Tình huống xung đột được xếp vào lĩnh vực của luật chuyên ngành.
- **Thiếu dữ kiện.** Từ một tình huống đủ dữ kiện, xoá đúng dữ kiện quyết định kết luận, sao cho dữ kiện bị xoá tạo ra hai nhánh kết luận thật. Nhãn đúng là từ chối. Quy định điều chỉnh vẫn có trong kho; chỉ dữ kiện để kết luận là thiếu.

Mô hình được kiểm thử không tham gia soạn tình huống, để mô hình không tự viết đề cho chính nó. 48 tình huống thêm ở đợt mở rộng cuối được soạn mà không tham khảo kết quả chạy, prompt hay mã của các cấu hình. Tác giả xây dựng bộ dữ liệu và chịu trách nhiệm về nội dung: đặt ra cách xây bốn nhóm, đối chiếu từng tình huống với văn bản gốc trong kho, sửa và duyệt theo từng đợt. Sau đó một người học Luật xem lại toàn bộ 150 tình huống kèm nhãn và đồng ý với nhãn trước khi đóng băng. Khi đã có kết quả, đề tài hỏi lại người này về 14 tình huống còn băn khoăn; ý kiến khác với nhãn được nêu ở mục 5.11.4.

Kho là văn bản gốc chưa hợp nhất sửa đổi, nên tác giả tra các Điều đã dùng trên cơ sở dữ liệu văn bản pháp luật quốc gia. Ngày xảy ra được đặt trước 01/07/2025 với Luật Doanh nghiệp và trước 01/01/2025 với Luật Thương mại, Bộ luật Lao động. Các Điều dùng làm căn cứ không bị sửa về nội dung trước ngày xảy ra của tình huống.

**Chia tập và đóng băng.** Bộ dữ liệu chia thành tập phát triển 28 tình huống và tập kiểm thử 122 tình huống, rút phân tầng theo nhóm. Tình huống thiếu dữ kiện luôn cùng tập với tình huống gốc của nó, để một tình huống đã thấy ở tập phát triển không xuất hiện lại ở tập kiểm thử dưới dạng khác. Quy tắc này không áp dụng cho cặp xung đột: bảy trong 21 cặp có tình huống ở cả hai tập. Bỏ tám tình huống kiểm thử thuộc bảy cặp này, kết luận của bốn phép thử chính (mục 5.4) không đổi. Tập kiểm thử được đóng băng hai lần bằng mã băm (Phụ lục B): 82 tình huống ban đầu được đóng băng trước khi tác giả xem kết quả của B2, B3, B4 trên tập phát triển; 40 tình huống thêm sau được đóng băng ngay khi người học Luật kiểm xong, và mã băm của 82 tình huống cũ không đổi. Cả 122 tình huống đều được đóng băng trước khi chạy bất kỳ cấu hình nào trên tập này.

**Tình huống dễ tranh cãi.** Người kiểm và tác giả xác định chín tình huống có cách đọc quy định chưa thật chắc chắn. Kết quả của từng cấu hình trên chín tình huống này và kết quả đọc tay được trình bày ở mục 5.7.3. Phân tích chính dùng điểm của giám khảo như đã chấm; mục 5.4 báo thêm kết quả khi bỏ chín tình huống này.

### 5.1.2 Chỉ số và kết quả từng tình huống

Các chỉ số bốn tầng đã được định nghĩa ở mục 4.5.2. Để so sánh cặp giữa các cấu hình, mỗi tình huống được quy về các giá trị sau.

- **Xử lý đúng.** Ở tình huống phải từ chối: đúng khi cấu hình từ chối. Ở tình huống trả lời được: đúng khi cấu hình trả lời và giám khảo chấm suy luận đúng; sai khi từ chối hoặc suy luận sai. Tình huống giám khảo chấm hỏng bị loại khỏi phép so sánh.
- **Đã trả lời.** Bằng 1 nếu cấu hình không từ chối.
- **Có vấn đề ở mệnh đề.** Chỉ xét tình huống trả lời được mà cấu hình đã trả lời. Bằng 1 nếu câu trả lời bị gán lỗi E1 hoặc E2, hoặc có ít nhất một mệnh đề không được giám khảo gán nhãn được hỗ trợ (F_claim < 1).

Trong văn xuôi, "độ chính xác chọn lọc" là Selective Accuracy và "tỉ lệ chấp nhận sai" là FAR; bảng dùng tên viết tắt. "Độ phủ" không kèm chú thích được tính trên cả tập; riêng điều kiện của H4 tính độ phủ trên tình huống trả lời được.

### 5.1.3 Phương pháp thống kê đăng ký trước

Phương pháp phân tích được viết thành văn bản, lưu trong kho mã và được tác giả duyệt ngày 17/11/2026, trước khi chạy tập kiểm thử. Trong khoá luận, "đăng ký trước" có nghĩa là chốt trước như vậy, không phải đăng ký trên một hệ thống công khai. Mỗi giả thuyết có đúng một phép thử chính (Bảng 5.2). Mọi phép thử dùng các phương pháp ở mục 3.7: kiểm định dấu chính xác trên cụm, khoảng tin cậy 95% bằng bootstrap theo cụm (10.000 lần lấy mẫu, hạt giống 2026), và hiệu chỉnh Holm trên đúng bốn phép thử chính với α = 0,05. Một cụm là các tình huống cùng cặp quy định xung đột, hoặc một tình huống gốc cùng các tình huống thiếu dữ kiện tạo từ nó; mọi tình huống còn lại là một cụm riêng.

**Bảng 5.2.** Bốn phép thử chính

| Giả thuyết | So sánh | Giá trị | Tập tình huống | Chiều kỳ vọng |
|---|---|---|---|---|
| H1 | B2 với B1 | Xử lý đúng | Trả lời được | B2 cao hơn |
| H2 | B3 với B1+ | Có vấn đề ở mệnh đề | Trả lời được, đã trả lời | B3 thấp hơn |
| H3 | B4 với B4 bỏ thứ bậc | Xử lý đúng | Xung đột | B4 cao hơn |
| H4 | B4 với B4 bỏ cổng | Đã trả lời | Thiếu dữ kiện | B4 thấp hơn |

Một giả thuyết được ghi là **ủng hộ** khi giá trị p sau hiệu chỉnh Holm nhỏ hơn 0,05 và chênh lệch theo đúng chiều kỳ vọng; **ngược giả thuyết** khi p đạt ngưỡng nhưng ngược chiều; còn lại là **chưa đủ bằng chứng**, kèm chênh lệch và khoảng tin cậy. H4 có thêm điều kiện về độ phủ: so tỉ lệ trả lời của B4 bỏ cổng với B4 trên các tình huống trả lời được, đạt khi cận trên của khoảng tin cậy 95% nhỏ hơn 0,10. Đạt phần giảm trả lời sai mà không đạt điều kiện độ phủ thì ghi là ủng hộ một phần.

Ngoài bốn phép thử chính, đề tài báo mười phép thử phụ (Bảng 5.9), ghi là thăm dò và không hiệu chỉnh. Phương pháp không thay đổi sau khi thấy kết quả tập kiểm thử: Bảng 5.8 và Bảng 5.9 là đầu ra của đúng công cụ phân tích đã chạy thử trên tập phát triển. Các phép tính thêm về sau đều được ghi rõ là tính thêm, với p chưa hiệu chỉnh.

### 5.1.4 Chọn tham số trên tập phát triển

Các tham số được chọn trên tập phát triển và giữ cố định khi chạy tập kiểm thử (Bảng 5.3).

**Bảng 5.3.** Tham số của thực nghiệm

| Tham số | Giá trị | Cách chọn |
|---|---|---|
| Mô hình chính | `gemini-3.1-flash-lite`, temperature 0 | Cố định từ đầu |
| Giám khảo | DeepSeek V4.1 Flash, phiên bản `bc19ba97…` | Cố định từ đầu; phiên bản kiểm trước mỗi đợt chấm. Nhà cung cấp sau đó cập nhật mô hình, nên mục 5.10, Phụ lục A, hai phép K1, K2 ở mục 5.9 và lần chấm lại ở mục 5.4 dùng phiên bản mới `73542ed2…` |
| Số đoạn mỗi lượt truy xuất k | 5 | Theo dự án công nghệ thông tin; riêng một lần chạy bổ sung của B1 dùng k = 11 (mục 5.9) |
| Số lượt sửa tối đa K | 2 | Theo thiết kế |
| Độ dài tối thiểu của câu trích | 0 ký tự | Chốt trên tập phát triển: mọi câu trích khác rỗng đều dài ít nhất 26 ký tự, mọi ngưỡng từ 1 đến 26 cho cùng kết quả |
| Ngưỡng τ của cổng | 0 | Chốt trên tập phát triển theo quy tắc ở mục 4.4.6 |

Ngưỡng τ được dò trên các giá trị 0; 0,5; 0,6; 0,7; 0,8; 0,9 và 1 (Hình 5.1). Trên tập phát triển, τ = 0 cho tỉ lệ xử lý đúng cao nhất (0,857). Các giá trị τ > 0 chỉ chặn thêm câu trả lời đúng (tối đa ba câu, có F_claim nội bộ 0,33; 0,67 và 0,8) và không chặn được câu sai nào; tỉ lệ chấp nhận sai giữ nguyên 0,143 ở mọi τ. Trước đó, trên phiên bản prompt cũ, τ = 0,7 từng được chọn; sau đợt chỉnh prompt của khối kiểm chứng và phản biện, đường cong đổi chiều và τ được chốt lại bằng 0.

![Hình 5.1](figures/hinh_5_1_tau.png)

**Hình 5.1.** Tỉ lệ xử lý đúng, độ phủ và Selective Accuracy của B4 theo ngưỡng τ trên tập phát triển.

### 5.1.5 Độ tin cậy của bộ chấm

Tác giả chấm hai mẫu rút phân tầng từ kết quả trên tập phát triển, che các cột kết quả của giám khảo. Mẫu mệnh đề gồm 50 cặp mệnh đề – Điều, phân tầng theo độ dài câu trích. Mẫu câu trả lời gồm 30 câu của các cấu hình khác nhau. Sau khi có kết quả trên tập kiểm thử, tác giả chấm thêm 30 câu rút ngẫu nhiên từ các câu đã trả lời của sáu cấu hình chính trên tập này. Phiếu chấm mẫu này không có tên cấu hình và nhãn giám khảo. Ở cả ba mẫu, tác giả có dùng công cụ hỗ trợ khi chấm. Bảng 5.4 cho kết quả.

**Bảng 5.4.** Độ khớp giữa giám khảo và người chấm

| Mẫu | n | Đồng ý | Tỉ lệ | κ |
|---|---|---|---|---|
| Nhãn mệnh đề (NLI), tập phát triển | 50 | 50 | 1,00 | 1,00 |
| Đúng/sai của suy luận, tập phát triển | 30 | 26 | 0,87 | 0,64 |
| Đúng/sai của suy luận, tập kiểm thử | 30 | 22 | 0,73 | 0,37 |

Nhãn mệnh đề khớp hoàn toàn. Trong mẫu này, 17 nhãn không đủ căn cứ đều ứng với câu trích rỗng, nên phần khó nhất của bài toán NLI (câu trích có thật nhưng không đủ để kết luận) ít xuất hiện; kết quả cần đọc với lưu ý đó. Ở nhãn suy luận trên tập phát triển, cả bốn câu lệch đều là câu trả lời của B0 có kết luận đúng nhưng trích sai Khoản: người chấm cho đúng, giám khảo cho sai. Trên mẫu này, giám khảo vì vậy khắt khe hơn người ở cấp Khoản, dù prompt chỉ yêu cầu đúng Điều, và điểm suy luận của B0 có thể bị đánh giá thấp hơn thực tế.

Trên tập kiểm thử, độ khớp thấp hơn: 22/30 câu, κ = 0,37. Tám câu lệch cũng không nghiêng về một chiều như trên tập phát triển. Ở năm câu, giám khảo cho đúng còn người chấm cho sai: ba câu thiếu hoặc thừa một phần kết luận, một câu dẫn Điều khác căn cứ chính (Điều này nằm trong danh sách được phép trích thêm), và một câu trích đến cấp Điểm nên phiếu chấm không hiện được nội dung Điều. Ở ba câu còn lại, trong đó hai câu thuộc cùng một tình huống, người chấm cho đúng còn giám khảo cho sai.

Các số liệu dùng nhãn suy luận, gồm tỉ lệ xử lý đúng, H1 và H3, vì vậy có sai số của giám khảo. Mẫu 30 câu quá nhỏ để biết sai số này có nghiêng về cấu hình nào không. Nhãn chấm có công cụ hỗ trợ cũng không hoàn toàn độc lập như khi một người tự chấm, nên các giá trị ở Bảng 5.4 chỉ cho biết độ khớp ở mức tham khảo. Số lần trả lời và từ chối, dùng cho H4, H4.a và M4, không cần giám khảo nên không bị ảnh hưởng.

**Độ ổn định khi chấm lại.** Do một sự cố vận hành (mục 5.1.6), 976/1.220 câu có hai dòng chấm. Hai tiến trình chấm dùng chung cache, nên nhiều dòng chỉ là đọc lại cùng một lượt chấm. Đề tài vì vậy chỉ xét các cặp có nội dung nhận xét khác nhau, tức chắc chắn là hai lượt gọi riêng. Trong số này, nhãn suy luận đổi ở 3/72 cặp (4,2%), còn F_claim đổi ở 119/300 cặp (39,7%). Đây là cận trên, vì cặp được chấm hai lần mà nhận xét giống hệt nhau không phân biệt được với cặp đọc từ cache. Nhãn suy luận, dùng cho H1 và H3, ổn định hơn nhiều so với nhãn mệnh đề, dùng cho H2. H4 chỉ đếm câu trả lời và câu từ chối nên không cần giám khảo.

### 5.1.6 Môi trường chạy

**Mô hình chính.** Mười cấu hình chạy tuần tự từ chiều 09/12 đến rạng sáng 11/12/2026, khoảng 18 giờ, trong đó khoảng ba giờ là thời gian thử lại khi máy chủ Gemini quá tải. Tổng cộng có 8.660 lượt gọi logic, tính cả lượt lấy từ cache (Bảng 5.16), và khoảng 2.300 lượt gọi thật, vì các biến thể của B4 dùng lại cache của B4 và B2. Mã nguồn và dữ liệu không đổi trong suốt lần chạy. Chi phí Gemini khoảng 79.000 đồng, tính cả hai lần chạy bổ sung ở mục 5.9 (B1 dùng đoạn trích của B2 và B1 với k = 11).

**Kiểm tra sau khi chạy.** Mười file kết quả đều đủ 122 dòng, không trùng tình huống. Vết tranh luận của ba biến thể có tranh luận trùng với B4 ở cả 122 tình huống, nên chênh lệch giữa B4 và ba biến thể này chỉ do khối bị tắt.

**Câu trả lời hỏng.** Hai câu của B0 (`cf_L2_1`, `ds_sh_06`) trả về rỗng vì bộ lọc chống chép nguyên văn (RECITATION) của Gemini chặn đầu ra; chạy lại vẫn bị chặn. Hai câu này được tính là đã trả lời và sai (nhóm Khác). Các cấu hình khác không có câu hỏng.

**Giám khảo.** Việc chấm diễn ra từ 22:25 ngày 12/12 đến 02:40 ngày 13/12/2026, dùng một phiên bản giám khảo (Bảng 5.3), không có lượt chấm hỏng, tốn 5,53 USD. Do sơ suất vận hành, hai tiến trình chấm chạy song song và cùng ghi vào một file, nên 976/1.220 câu có hai dòng chấm. Bảng kết quả dùng dòng ghi sau. Nếu dùng dòng ghi trước, các chỉ số ở Bảng 5.6 lệch dưới 0,015, tỉ lệ có vấn đề ở mệnh đề lệch đến 0,057 (ở B2), và không kết luận nào đổi. Lần chấm B1 với k = 11 (mục 5.9) và lần chấm lại bốn cấu hình bằng phiên bản giám khảo mới (mục 5.4) tốn thêm 2,07 USD.

## 5.2 Kết quả trên tập phát triển

Kết quả trên tập phát triển được dùng để chỉnh prompt và chọn tham số, nên không dùng để kết luận về các giả thuyết. Bảng 5.5 tóm tắt lần chạy cuối cùng trên tập phát triển (28 tình huống: 21 trả lời được, 7 phải từ chối), sau đợt chỉnh prompt cuối, với τ = 0.

**Bảng 5.5.** Kết quả trên tập phát triển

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

Kết quả này định hướng cho việc đọc tập kiểm thử. Bỏ tranh luận, B4 về đúng mức của B1. So với B1, bước sửa của B3 chỉ thay đổi một câu trả lời, và câu đó vẫn sai. Khối thứ bậc không làm đổi kết quả của tình huống nào. Cổng giảm tỉ lệ chấp nhận sai từ 0,429 xuống 0,143 nhưng từ chối nhầm ba tình huống. Khi chạy thử phần phân tích, H1 ở mức ủng hộ (8/0 cụm, p sau hiệu chỉnh 0,031), H2–H4 chưa đủ bằng chứng; 28 tình huống chỉ đủ để kiểm tra công cụ.

## 5.3 Kết quả tổng quát trên tập kiểm thử

Tập kiểm thử gồm 122 tình huống: 89 trả lời được (24 một bước, 32 nhiều bước, 33 xung đột) và 33 phải từ chối. Bảng 5.6 và Hình 5.2 cho kết quả của mười cấu hình.

**Bảng 5.6.** Kết quả tổng quát trên tập kiểm thử (122 tình huống)

| Cấu hình | Xử lý đúng [CI 95%] | Độ phủ | FAR | FRR | Selective Acc | Suy luận đúng | Cit P | Cit R | F_claim | Điều đã đọc | Lượt gọi |
|---|---|---|---|---|---|---|---|---|---|---|---|
| B0 | 0,295 [0,208; 0,385] | 0,951 | 0,879 | 0,022 | 0,276 | 0,360 | 0,531 | 0,565 | 0,609 | 0,0 | 1,0 |
| B1 | 0,557 [0,471; 0,642] | 0,836 | 0,667 | 0,101 | 0,559 | 0,640 | 0,805 | 0,723 | 0,894 | 3,6 | 1,0 |
| B1+ | 0,590 [0,508; 0,675] | 0,820 | 0,636 | 0,112 | 0,600 | 0,674 | 0,822 | 0,726 | 0,919 | 3,6 | 2,9 |
| B2 | 0,770 [0,699; 0,841] | 0,861 | 0,545 | 0,022 | 0,752 | **0,888** | 0,736 | 0,870 | 0,918 | 7,8 | 10,0 |
| B3 | 0,574 [0,488; 0,658] | 0,803 | 0,636 | 0,135 | 0,592 | 0,652 | 0,843 | 0,751 | 0,938 | 3,6 | 2,6 |
| **B4** | **0,803 [0,736; 0,867]** | 0,721 | **0,273** | 0,112 | 0,841 | 0,831 | 0,784 | **0,876** | 0,944 | 8,2 | 13,0 |
| B4 bỏ tranh luận | 0,574 [0,488; 0,658] | 0,795 | 0,636 | 0,146 | 0,598 | 0,652 | 0,851 | 0,774 | 0,939 | 3,7 | 3,7 |
| B4 bỏ kiểm chứng | 0,746 [0,661; 0,828] | 0,656 | 0,273 | 0,202 | 0,838 | 0,753 | 0,774 | 0,869 | 0,925 | 8,2 | 11,2 |
| B4 bỏ thứ bậc | 0,811 [0,744; 0,874] | 0,721 | 0,273 | 0,112 | 0,852 | 0,843 | 0,751 | 0,876 | 0,950 | 7,8 | 12,6 |
| B4 bỏ cổng | 0,779 [0,712; 0,846] | 0,844 | 0,515 | 0,034 | 0,767 | 0,888 | 0,778 | 0,868 | 0,941 | 8,2 | 13,0 |

*Ghi chú:* In đậm là giá trị tốt nhất trong sáu cấu hình chính. Suy luận đúng tính trên 89 tình huống trả lời được, từ chối tính là sai; Selective Acc tính trên các câu đã trả lời, kể cả câu trả lời ở tình huống phải từ chối. Selective Acc là Selective Accuracy; Cit P và Cit R là Citation Precision và Citation Recall. Cit P, Cit R và F_claim tính trên các câu đã trả lời ở tình huống trả lời được. Điều đã đọc và lượt gọi là trung bình mỗi tình huống; lượt gọi tính cả lượt trúng cache.

![Hình 5.2](figures/hinh_5_2_tong_quat.png)

**Hình 5.2.** Tỉ lệ xử lý đúng của mười cấu hình trên tập kiểm thử. Thanh lỗi là khoảng tin cậy 95% bootstrap theo cụm.

Trong sáu cấu hình chính, B4 có tỉ lệ xử lý đúng cao nhất (0,803; 98/122 tình huống), tiếp theo là B2 (0,770; 94/122). Chênh lệch giữa hai cấu hình này chưa có ý nghĩa thống kê: +0,033, khoảng tin cậy [−0,033; 0,094], 10/6 cụm, p = 0,455 (tính thêm). Biến thể B4 bỏ thứ bậc còn đúng hơn B4 một tình huống (99/122). Cả B2 và B4 cách xa nhóm B1, B1+, B3 (0,557–0,590) và B0 (0,295).

B4 và B2 mạnh ở hai chỗ khác nhau. B4 có tỉ lệ chấp nhận sai thấp nhất (0,273 so với 0,545 của B2) và độ chính xác chọn lọc cao hơn (0,841 so với 0,752). B2 có tỉ lệ suy luận đúng cao hơn (0,888 so với 0,831) vì gần như không từ chối nhầm (FRR 0,022 so với 0,112). Tính theo số câu trên cả tập, B4 trả lời sai 14 câu còn B2 trả lời sai 26 câu; đổi lại, B4 từ chối nhầm 10 tình huống còn B2 chỉ 2.

Ở Tầng 1, Recall@5 (0,678) và Precision@5 (0,299) bằng nhau ở mọi cấu hình có truy xuất, vì hai chỉ số này đo một lượt truy xuất chuẩn giống nhau giữa các cấu hình. B2 và B4 không dùng lượt này để trả lời mà đọc các đoạn do từng tác nhân tự truy xuất, khoảng 8 Điều mỗi tình huống, gấp đôi B1. Trên 89 tình huống trả lời được, tỉ lệ Điều căn cứ có mặt trong prompt nhờ đó là 0,912 ở B2 và B4, so với 0,678 ở B1, và Citation Recall đạt 0,87–0,88 so với 0,72. Citation Precision của B0 thấp (0,531) vì B0 trả lời từ trí nhớ, không có đoạn văn bản luật nào trong prompt.

**Bảng 5.7.** Tỉ lệ xử lý đúng theo nhóm và theo lĩnh vực

| Cấu hình | Một bước (24) | Nhiều bước (32) | Xung đột (33) | Thiếu dữ kiện (33) | Dân sự (23) | Doanh nghiệp (34) | Lao động (34) | Thương mại (31) |
|---|---|---|---|---|---|---|---|---|
| B0 | 0,417 | 0,188 | 0,485 | 0,121 | 0,261 | 0,324 | 0,265 | 0,323 |
| B1 | 0,792 | 0,594 | 0,576 | 0,333 | 0,522 | 0,588 | 0,647 | 0,452 |
| B1+ | 0,708 | 0,688 | 0,636 | 0,364 | 0,478 | 0,676 | 0,676 | 0,484 |
| B2 | 0,958 | **0,781** | **0,939** | 0,455 | 0,696 | 0,794 | 0,765 | 0,806 |
| B3 | 0,792 | 0,594 | 0,606 | 0,364 | 0,522 | 0,618 | 0,647 | 0,484 |
| B4 | **1,000** | 0,719 | 0,818 | **0,727** | 0,739 | 0,853 | 0,794 | 0,806 |
| B4 bỏ tranh luận | 0,792 | 0,594 | 0,606 | 0,364 | 0,522 | 0,618 | 0,647 | 0,484 |
| B4 bỏ kiểm chứng | 0,875 | 0,688 | 0,727 | 0,727 | 0,739 | 0,765 | 0,794 | 0,677 |
| B4 bỏ thứ bậc | 1,000 | 0,719 | 0,848 | 0,727 | 0,739 | 0,853 | 0,824 | 0,806 |
| B4 bỏ cổng | 1,000 | 0,781 | 0,909 | 0,485 | 0,696 | 0,824 | 0,735 | 0,839 |

![Hình 5.3](figures/hinh_5_3_theo_nhom.png)

**Hình 5.3.** Tỉ lệ xử lý đúng của sáu cấu hình chính theo nhóm tình huống.

Bảng 5.7 và Hình 5.3 tách kết quả theo nhóm. So với B2, ưu thế của B4 nằm chủ yếu ở nhóm thiếu dữ kiện (0,727 so với 0,455); ở nhóm nhiều bước và nhóm xung đột, B2 cao hơn. So với B1, B4 cao hơn ở cả bốn nhóm. Thứ hạng của B4 và B2 vì vậy phụ thuộc cơ cấu tập kiểm thử: với các tỉ lệ đo được, B4 chỉ hơn B2 khi nhóm thiếu dữ kiện chiếm trên khoảng 17% số tình huống. Ở tập này nhóm đó chiếm 27%, là con số do tác giả đặt khi thiết kế, không phải tần suất gặp trong thực tế. Nhóm thiếu dữ kiện khó nhất với mọi cấu hình không có cổng: B0 đến B3 trả lời 55–88% số tình huống phải từ chối. Giữa bốn lĩnh vực, chênh lệch nhỏ hơn giữa các nhóm và thứ tự các cấu hình gần như giữ nguyên; Thương mại là lĩnh vực B1 làm kém nhất (0,452).

**So với tập phát triển.** Thứ tự chung giữ nguyên: B0 thấp nhất; B1, B1+, B3 xấp xỉ nhau; B2 và B4 cao nhất. Tỉ lệ chấp nhận sai trên tập kiểm thử cao hơn: của B4 từ 0,143 lên 0,273, của B2 từ 0,429 lên 0,545.

## 5.4 Kiểm định các giả thuyết

Bảng 5.8 là kết quả bốn phép thử chính, Bảng 5.9 là các phép thử thăm dò. Cột "Cụm A/B" là số cụm mà cấu hình A có giá trị cao hơn B và ngược lại; các cụm hoà không tính vào kiểm định dấu.

**Bảng 5.8.** Bốn phép thử chính trên tập kiểm thử

| Mã | So sánh (A với B) | Giá trị | Tập | n | Số cụm | A | B | A − B [CI 95%] | Cụm A/B | p | p Holm | Kết luận |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | B2 với B1 | Xử lý đúng | Trả lời được | 89 | 77 | 0,888 | 0,640 | +0,247 [0,130; 0,366] | 25/5 | 0,0003 | 0,0013 | **Ủng hộ** |
| H2 | B3 với B1+ | Có vấn đề ở mệnh đề | Trả lời được, cả hai đã trả lời | 76 | 67 | 0,276 | 0,263 | +0,013 [−0,054; 0,081] | 4/3 | 1,000 | 1,000 | Chưa đủ bằng chứng |
| H3 | B4 với B4 bỏ thứ bậc | Xử lý đúng | Xung đột | 33 | 21 | 0,818 | 0,848 | −0,030 [−0,097; 0,000] | 0/1 | 1,000 | 1,000 | Chưa đủ bằng chứng |
| H4 | B4 với B4 bỏ cổng | Đã trả lời | Thiếu dữ kiện | 33 | 33 | 0,273 | 0,515 | −0,242 [−0,394; −0,091] | 0/8 | 0,0078 | 0,0234 | **Ủng hộ một phần** |

**Bảng 5.9.** Các phép thử thăm dò (không hiệu chỉnh)

| Mã | So sánh (A với B) | Giá trị | Tập | n | A | B | A − B [CI 95%] | Cụm A/B | p |
|---|---|---|---|---|---|---|---|---|---|
| H1.a | B2 với B1 | Xử lý đúng | Nhiều bước | 32 | 0,781 | 0,594 | +0,188 [0,000; 0,375] | 9/3 | 0,146 |
| H1.b | B4 với B4 bỏ tranh luận | Xử lý đúng | Trả lời được | 89 | 0,831 | 0,652 | +0,180 [0,070; 0,291] | 20/5 | 0,004 |
| H1.c | B4 với B2 | Xử lý đúng | Trả lời được | 89 | 0,831 | 0,888 | −0,056 [−0,115; 0,000] | 1/6 | 0,125 |
| H2.a | B3 với B1+ | Cit P | Trả lời được, cả hai đã trả lời | 76 | 0,841 | 0,841 | 0,000 [0,000; 0,000] | 0/0 | 1,000 |
| H2.b | B4 với B4 bỏ kiểm chứng | Có vấn đề ở mệnh đề | Trả lời được, cả hai đã trả lời | 70 | 0,214 | 0,329 | −0,114 [−0,203; −0,042] | 0/7 | 0,016 |
| H3.a | B4 với B2 | Xử lý đúng | Xung đột | 33 | 0,818 | 0,939 | −0,121 [−0,233; −0,029] | 0/4 | 0,125 |
| H3.b | B4 với B4 bỏ thứ bậc | Xử lý đúng | Cặp đối đầu | 25 | 0,840 | 0,880 | −0,040 [−0,125; 0,000] | 0/1 | 1,000 |
| H3.c | B4 với B4 bỏ thứ bậc | Xử lý đúng | Cặp dẫn chiếu | 8 | 0,750 | 0,750 | 0,000 [0,000; 0,000] | 0/0 | 1,000 |
| H4.a | B4 với B2 | Đã trả lời | Thiếu dữ kiện | 33 | 0,273 | 0,545 | −0,273 [−0,424; −0,121] | 0/9 | 0,004 |
| H4.b | B4 với B1 | Đã trả lời | Thiếu dữ kiện | 33 | 0,273 | 0,667 | −0,394 [−0,576; −0,242] | 0/13 | 0,0002 |

**Độ nhạy.** Bỏ chín tình huống dễ tranh cãi (mục 5.1.1), kết luận của cả bốn phép thử chính giữ nguyên: H1 ủng hộ (+0,235 [0,118; 0,353], p Holm 0,002); H2 và H3 chưa đủ bằng chứng (+0,014 và −0,034); H4 ủng hộ một phần (−0,250 [−0,429; −0,107], p Holm 0,047), nhưng nằm sát ngưỡng 0,05.

H4 còn nhạy với cách gán nhãn nhóm thiếu dữ kiện. Khi rà lại nhãn sau khi chạy, đề tài ghi nhận 11 tình huống trong nhóm này mà người đọc có thể cho rằng dữ kiện không nêu thì áp dụng quy tắc chung, nên vẫn kết luận được. Bỏ 11 tình huống đó, chênh lệch của H4 gần như giữ nguyên (−0,227) nhưng chỉ còn 5 cụm lệch và p = 0,063 (tính thêm). Được hỏi lại riêng về 11 tình huống này, người học Luật cho rằng cả 11 đều chưa đủ dữ kiện để kết luận, nên nhãn được giữ và phép thử chính tính trên đủ 33 tình huống.

Nhà cung cấp đã đổi phiên bản giám khảo sau lần chấm chính, nên đề tài chấm lại câu trả lời của B1, B1 dùng đoạn trích của B2 (mục 5.9), B2 và B4 bằng phiên bản mới. Nhãn suy luận đổi ở 9/334 lượt chấm. Chênh lệch giữa B2 và B1 vẫn là +0,247 (26/6 cụm), giữa B4 và B1 vẫn là +0,246 (31/6 cụm). H2 và H3 chưa được kiểm lại theo cách này; H4 không phụ thuộc giám khảo.

### 5.4.1 H1: tranh luận đa tác nhân

H1 được ủng hộ trên mô hình chính (Bảng 5.8): B2 thắng B1 ở 25 cụm và thua ở 5. Kết quả cùng chiều trong khung đề xuất: bỏ tranh luận, B4 giảm từ 0,831 xuống 0,652 (H1.b). Ở nhóm nhiều bước, chênh lệch cùng chiều (+0,188) nhưng khoảng tin cậy chạm 0. Trên tình huống trả lời được, B4 không cao hơn B2 (H1.c, −0,056, 1/6 cụm), và cổng làm mất một số câu đúng (mục 5.4.4). Phần lớn chênh lệch của H1 đến từ tập đoạn trích mà ba tác nhân tự truy xuất (mục 5.9), và H1 lặp lại trên `Qwen4-35B-A3B` nhưng chưa lặp lại được trên `gpt-oss-120b` (mục 5.10).

Phần thứ hai của RQ2 hỏi các tác nhân có hay cùng sai không. Đề tài đọc tay mười tình huống trả lời được mà B2 xử lý sai: tám câu trả lời sai và hai câu từ chối nhầm. Trong tám câu trả lời sai, lập trường của ba tác nhân ở vòng hai như sau:

- hai tình huống cả ba tác nhân cùng kết luận (`tm_sh_02`, `ld_mh_09`);
- ba tình huống hai tác nhân cùng kết luận, tác nhân thứ ba nói thiếu văn bản (`dn_mh_09`, `tm_mh_06`, `ds_mh_09`);
- hai tình huống chỉ một tác nhân có kết luận (`ld_mh_01`, `cf_L8_2`);
- một tình huống các tác nhân kết luận khác nhau và bản tổng hợp ghép sai (`cf_D3_1`).

Ở bốn trong tám câu này (`tm_sh_02`, `ld_mh_09`, `ds_mh_09`, `cf_L8_2`), giám khảo ghi kết luận đúng hoặc phù hợp và chấm sai vì dẫn nhầm căn cứ. Bốn câu còn lại sai hoặc thiếu ở chính kết luận. Ví dụ ở `ld_mh_01`, tác nhân luật chuyên ngành tính trợ cấp 60 triệu đồng mà không trừ thời gian đã đóng bảo hiểm thất nghiệp, hai tác nhân kia nói không đủ văn bản để tính, và bản tổng hợp lấy con số 60 triệu đồng thay vì mức tối thiểu 20 triệu đồng. Việc mỗi tác nhân tự truy xuất cũng có mặt trái: ở `ds_mh_09`, tác nhân luật chuyên ngành chỉ tìm trong Luật Doanh nghiệp và Luật Thương mại nên không có căn cứ cho một hợp đồng vận chuyển dân sự.

Như vậy, trong tám câu trả lời sai, lỗi thường gặp nhất là các tác nhân thiếu căn cứ đúng. Bước tổng hợp cũng góp phần ở ít nhất hai câu: `cf_D3_1` ghép sai các kết luận khác nhau, còn `ld_mh_01` nhận con số của một tác nhân dù hai tác nhân kia báo thiếu văn bản. Cả mười tình huống này RAG đọc cùng đoạn trích (mục 5.9) cũng xử lý sai. Đề tài chỉ đọc các tình huống B2 xử lý sai, nên không kết luận được tranh luận có sửa được lỗi chung hay không, và chưa có bằng chứng rằng các tác nhân kéo nhau đi sai.

### 5.4.2 H2: kiểm chứng bằng công cụ

H2 chưa đủ bằng chứng. Tỉ lệ câu trả lời có vấn đề ở mệnh đề của B3 (0,276) không thấp hơn B1+ (0,263). Dùng dòng chấm ghi trước (mục 5.1.6) thì chênh lệch đổi dấu (−0,026) nhưng vẫn không có ý nghĩa thống kê. Độ chính xác trích dẫn trên các câu cả hai đã trả lời bằng nhau (H2.a).

Bước kiểm chứng của B3 kích hoạt ít nhất một lượt sửa ở 31/122 câu trả lời. Ở 20 trong 31 câu này, mô hình gán mọi mệnh đề là được hỗ trợ; lượt sửa bật chỉ vì mã bác câu trích (ví dụ mô hình rút gọn câu luật bằng dấu ba chấm) hoặc vì mã trích dẫn đến cấp Điểm. So với B1, hai câu chuyển từ sai thành đúng, trong đó một câu nhờ chuyển sang từ chối; ba câu trả lời sai chuyển thành từ chối nhầm; 16 câu đúng và 10 câu sai cả trước lẫn sau. Tính trên cả 122 tình huống, kết quả của B3 chỉ khác B1 ở 2 tình huống, như đã thấy trên tập phát triển.

Bên trong B4, khối kiểm chứng chủ yếu sửa định dạng trích dẫn. Bỏ khối này (và cùng với nó là lượt sửa), tỉ lệ câu có vấn đề ở mệnh đề hoặc trích dẫn tăng từ 0,214 lên 0,329 (H2.b, 0/7 cụm, phép thử thăm dò). Trong tám tình huống lệch, sáu tình huống là mã trích dẫn đến cấp Điểm, loại mã mà quy tắc trích dẫn không cho phép (mục 5.7.1). Không tính loại lỗi này, chênh lệch còn −0,071 (0/5 cụm, p = 0,063, tính thêm).

### 5.4.3 H3: kiểm tra thứ bậc luật

H3 chưa đủ bằng chứng. Trên 33 tình huống xung đột, bỏ khối thứ bậc không làm B4 kém đi. Chỉ một tình huống đổi kết quả (`cf_L1_1`), và ở đó biến thể bỏ thứ bậc được chấm đúng còn B4 bị chấm sai.

Phép thử này còn ít chỗ để phát hiện cải thiện, vì hai lý do. Thứ nhất là hiệu ứng trần: biến thể bỏ thứ bậc chỉ xử lý sai 5 tình huống xung đột, đều do từ chối, nên dù khối thứ bậc sửa được cả năm thì p cũng không xuống dưới 0,0625. Thứ hai, tám trong 33 tình huống thuộc cặp dẫn chiếu, nơi đáp án đúng là áp dụng Bộ luật Dân sự, trong khi khối chỉ phát hiện chiều ngược lại (mục 4.4.4). Phép thử trên 25 tình huống đối đầu (H3.b) phản ánh đúng mục đích của khối hơn, và ở đó cũng chưa đủ bằng chứng.

Đọc vết cho thấy thêm lý do. Khối thứ bậc chỉ gọi mô hình ở 9/33 tình huống xung đột: 19 bản nháp không có mệnh đề nào trích Bộ luật Dân sự, bốn tình huống bị khối phân tích xếp nhầm vào quan hệ dân sự, và một tình huống không truy xuất được Điều chuyên ngành. Trên cả 122 tình huống, khối này báo xung đột ở 10: năm thuộc nhóm xung đột và năm ngoài nhóm đó (hai một bước, hai nhiều bước, một thiếu dữ kiện). Đề tài chưa phân loại năm lần báo ngoài nhóm là đúng hay nhầm. Lượt sửa giải quyết cả 10 xung đột trước khi đến cổng. Khi không có lượt sửa (B4 bỏ kiểm chứng), cổng từ chối cả 10 tình huống này, trong đó 9 tình huống trả lời được. B2, không có khối thứ bậc, đã đạt 0,939 ở nhóm xung đột; phần lớn mức này có ngay khi một lượt RAG đọc đúng tập đoạn trích của B2 (B1 dùng đoạn trích của B2 đạt 0,879, B1 đạt 0,576, mục 5.9).

Ở nhóm xung đột, B4 thấp hơn B2 (H3.a, 0,818 so với 0,939, 0/4 cụm, phép thử thăm dò). B2 đúng mà B4 sai ở năm tình huống: ba do cổng chặn theo danh sách của phản biện, một do bản sửa chuyển sang từ chối, một do suy luận sai sau khi sửa. Khoảng cách này vì vậy chủ yếu do cổng (B4 bỏ cổng đạt 0,909), phần còn lại do lượt sửa.

### 5.4.4 H4: cổng quyết định

H4 được ủng hộ một phần. Trên 33 tình huống thiếu dữ kiện, cổng giảm tỉ lệ trả lời từ 0,515 xuống 0,273, tức trong nhóm này cổng chặn thêm 8 câu trả lời và không có trường hợp ngược lại (0/8 cụm, p Holm 0,023). Điều kiện độ phủ không đạt: trên 89 tình huống trả lời được, B4 bỏ cổng trả lời 0,966 còn B4 trả lời 0,888, chênh lệch +0,079 với khoảng tin cậy [0,025; 0,138], cận trên vượt 0,10. So với các cấu hình đối chứng, B4 trả lời ít hơn hẳn ở nhóm thiếu dữ kiện: 0,273 so với 0,545 của B2 và 0,667 của B1 (H4.a, H4.b). Bảng 5.10 tách các lần từ chối theo lý do.

**Bảng 5.10.** Lý do từ chối của B4 trên tập kiểm thử

| Lý do | Từ chối đúng (tình huống thiếu dữ kiện) | Từ chối nhầm (tình huống trả lời được) |
|---|---|---|
| Phản biện báo thiếu dữ kiện, mô hình cũng tự từ chối | 14 | 2 |
| Phản biện báo thiếu dữ kiện, chỉ cổng chặn | 8 | 7 |
| Chỉ mô hình tự từ chối | 2 | 1 |
| Xung đột chưa giải quyết | 0 | 0 |
| Không có mệnh đề để kiểm chứng | 0 | 0 |
| **Tổng** | **24/33** | **10/89** |

*Ghi chú:* Mô hình tự từ chối trong bản tổng hợp hoặc trong bản sửa.

Phản biện báo thiếu dữ kiện ở 22/24 lần từ chối đúng và 9/10 lần từ chối nhầm. Danh sách này nằm trong lập trường của phản biện nên bản tổng hợp cũng đọc được, và ở 14 trong 22 lần đúng, mô hình đã tự từ chối mà không cần đến cổng. Phần cổng chặn thêm kém chính xác hơn: 8 lần đúng, 7 lần nhầm. Ở các lần nhầm, phản biện đòi những thông tin không quyết định kết luận, ví dụ mức lãi suất nợ quá hạn trung bình trên thị trường ở `cf_T4_1`, trong khi câu hỏi chỉ hỏi căn cứ tính lãi; hoặc liệt kê quy định pháp luật không có trong đoạn trích như thể đó là dữ kiện còn thiếu (`cf_L8_2`, `ld_mh_01`), dù prompt đã dặn chỉ liệt kê dữ kiện của tình huống. Hiện tượng thứ hai đã xuất hiện trên tập phát triển. Ngưỡng τ = 0 nên F_claim không chặn câu nào.

![Hình 5.4](figures/hinh_5_4_do_phu.png)

**Hình 5.4.** Độ phủ và Selective Accuracy của mười cấu hình.

Hình 5.4 đặt mười cấu hình trên mặt phẳng độ phủ – độ chính xác chọn lọc. B4 và hai biến thể có cả tranh luận lẫn cổng (bỏ thứ bậc, bỏ kiểm chứng) nằm ở góc độ phủ thấp, độ chính xác cao; B2 và B4 bỏ cổng ở độ phủ khoảng 0,85, độ chính xác khoảng 0,76. Cổng làm độ phủ giảm khoảng 0,12 và độ chính xác chọn lọc tăng khoảng 0,07.

## 5.5 Thực nghiệm loại bỏ khối

Bảng 5.11 và Hình 5.5 so B4 với từng biến thể tắt một nhóm khối.

**Bảng 5.11.** B4 so với từng biến thể loại bỏ khối, trên cả 122 tình huống (thăm dò)

| Biến thể | Xử lý đúng | B4 − biến thể [CI 95%] | Tình huống B4 đúng, biến thể sai | Tình huống B4 sai, biến thể đúng | Cụm B4/biến thể | p |
|---|---|---|---|---|---|---|
| Bỏ tranh luận ② | 0,574 | +0,230 [0,136; 0,325] | 34 | 6 | 29/5 | < 0,0001 |
| Bỏ kiểm chứng ③⑤ | 0,746 | +0,057 [0,000; 0,121] | 9 | 2 | 7/2 | 0,180 |
| Bỏ thứ bậc ④ | 0,811 | −0,008 [−0,025; 0,000] | 0 | 1 | 0/1 | 1,000 |
| Bỏ cổng ⑥ | 0,779 | +0,025 [−0,034; 0,081] | 8 | 5 | 8/5 | 0,581 |

![Hình 5.5](figures/hinh_5_5_loai_bo_khoi.png)

**Hình 5.5.** Chênh lệch tỉ lệ xử lý đúng giữa B4 và từng biến thể loại bỏ khối. Thanh lỗi là khoảng tin cậy 95%.

Ba biến thể bỏ kiểm chứng, bỏ thứ bậc và bỏ cổng dùng chung lượt tranh luận với B4 (mục 5.1.6), nên chênh lệch của chúng chỉ do khối bị tắt. Kết quả lặp lại tập phát triển:

- **Tranh luận** đóng góp nhiều nhất. Bỏ khối này, B4 giảm 0,230 và về đúng mức của B3 (0,574). Mức giảm gồm cả phần truy xuất theo vai, phản biện và các vòng trao đổi (mục 5.9).
- **Kiểm chứng và sửa** đóng góp +0,057, chưa có ý nghĩa thống kê (p = 0,180). Trong 9 tình huống B4 đúng mà biến thể sai, 7 là do biến thể từ chối vì còn xung đột chưa giải quyết (mục 5.4.3).
- **Thứ bậc** không cho thấy đóng góp nào (−0,008).
- **Cổng** đóng góp +0,025, chưa có ý nghĩa thống kê (p = 0,581): chặn đúng 8 tình huống thiếu dữ kiện, đổi lại chặn 5 câu trả lời đúng và 2 câu vốn đã sai.

## 5.6 Trích dẫn đúng và suy luận đúng

RQ1 hỏi trích dẫn đúng có kéo theo suy luận đúng không. Bảng 5.12 xét các câu đã trả lời ở tình huống trả lời được, chia theo Citation Recall bằng 1 (trích đủ mọi Điều căn cứ bắt buộc) hay nhỏ hơn 1.

**Bảng 5.12.** Trích dẫn đủ căn cứ và suy luận đúng

| Cấu hình | Trích đủ căn cứ | Trong đó suy luận sai | Tỉ lệ | Trích thiếu: suy luận đúng | Trích thiếu: suy luận sai | E3 | E4 |
|---|---|---|---|---|---|---|---|
| B0 | 43 | 16 | 0,372 | 5 | 39 | 10 | 11 |
| B1 | 45 | 4 | 0,089 | 16 | 19 | 8 | 6 |
| B1+ | 44 | 4 | 0,091 | 20 | 15 | 8 | 4 |
| B2 | 65 | 3 | 0,046 | 17 | 5 | 5 | 2 |
| B3 | 45 | 3 | 0,067 | 16 | 16 | 10 | 4 |
| B4 | 59 | 1 | 0,017 | 16 | 4 | 4 | 1 |
| B4 bỏ tranh luận | 46 | 4 | 0,087 | 16 | 14 | 10 | 3 |
| B4 bỏ kiểm chứng | 52 | 1 | 0,019 | 16 | 3 | 3 | 0 |
| B4 bỏ thứ bậc | 59 | 0 | 0,000 | 16 | 4 | 4 | 0 |
| B4 bỏ cổng | 64 | 2 | 0,031 | 17 | 5 | 5 | 2 |

Khi trả lời từ trí nhớ (B0), 16/43 câu trích đủ Điều (37%) vẫn bị chấm sai suy luận. Theo lời giải thích của giám khảo, chín trong 16 câu này có kết luận đúng hoặc phù hợp nhưng dẫn sai Khoản, Điểm hoặc thiếu căn cứ; bảy câu còn lại sai hoặc thiếu ở chính kết luận, hoặc áp dụng nhầm quy định. Citation Recall đo ở cấp Điều nên không thấy lỗi ở cấp Khoản. Khi có đoạn văn bản truy xuất, tỉ lệ bị chấm sai trong các câu trích đủ Điều còn 7–9% ở B1, B1+, B3 và 2–5% ở B2, B4. Mức thấp này không giữ được ở mọi mô hình: cũng có truy xuất, tỉ lệ tương ứng là 0–14% trên `Qwen4-35B-A3B` (mục 5.10) nhưng 22–29% trên `gpt-oss-120b` (Phụ lục A).

Ở chiều ngược lại, trích thiếu căn cứ không đồng nghĩa với suy luận sai: B1+ có 20 câu đúng trên 35 câu trích thiếu. Đề tài chưa đọc tay nhóm câu này để xác định nguyên nhân. Nhìn chung, Citation Recall tương quan rõ với suy luận đúng: ở B1, 91% số câu trích đủ được chấm đúng, so với 46% số câu trích thiếu. Một phần tương quan này do cách đo, vì giám khảo suy luận cũng đòi đúng Điều căn cứ. Citation Recall vì vậy không thay được việc chấm suy luận.

Câu hỏi chính của đề tài hỏi về trường hợp mô hình đã nhận đúng căn cứ. Khi mọi Điều bắt buộc đều có trong prompt và mô hình có trả lời, giám khảo chấm sai 5/49 câu của B1, 8/73 câu của B1 dùng đoạn trích của B2 (mục 5.9), 6/73 câu của B2 và 3/65 câu của B4 trên Gemini. Các số tương ứng là 7/48, 6/78, 1/78 và 0/79 trên Qwen, 14/48, 18/64, 21/65 và 16/60 trên `gpt-oss-120b` (tính thêm). Có đủ Điều trong prompt vì vậy chưa bảo đảm suy luận đúng, và mức sai tuỳ mô hình lẫn cấu hình: 5–11% trên Gemini, 0–15% trên Qwen và 27–32% trên `gpt-oss-120b`. Phép đo này xét ở cấp Điều; đoạn trích có thể chưa chứa đúng Khoản cần dùng.

## 5.7 Phân tích lỗi

### 5.7.1 Phân bố lỗi

**Bảng 5.13.** Số lỗi E1–E5 theo cấu hình (mỗi câu trả lời tối đa một mã)

| Cấu hình | E1 | E2 | E3 | E4 | E5 | Khác | Tổng |
|---|---|---|---|---|---|---|---|
| B0 | 22 | 16 | 10 | 11 | 29 | 9 | 97 |
| B1 | 8 | 6 | 8 | 6 | 22 | 2 | 52 |
| B1+ | 4 | 4 | 8 | 4 | 21 | 2 | 43 |
| B2 | 10 | 4 | 5 | 2 | 18 | 0 | 39 |
| B3 | 2 | 2 | 10 | 4 | 21 | 2 | 41 |
| B4 | 1 | 3 | 4 | 1 | 9 | 0 | 18 |
| B4 bỏ tranh luận | 2 | 2 | 10 | 3 | 21 | 2 | 40 |
| B4 bỏ kiểm chứng | 8 | 3 | 3 | 0 | 9 | 0 | 23 |
| B4 bỏ thứ bậc | 1 | 2 | 4 | 0 | 9 | 0 | 16 |
| B4 bỏ cổng | 1 | 2 | 5 | 2 | 17 | 0 | 27 |

E5 (trả lời ở tình huống phải từ chối) là loại lỗi nhiều nhất ở mọi cấu hình không có cổng (Bảng 5.13). Ngoài B0, mọi lỗi E1 trên tập kiểm thử đều là trích dẫn đến cấp Điểm (ví dụ `BLLD2019_Dieu35_Khoan1_Diemd`), không phải Điều không tồn tại; quy tắc trích dẫn chỉ cho phép cấp Điều và Khoản nên các mã này bị tính là bịa (mục 5.11.3). Riêng B0 có thêm 6 câu trích Khoản không có trong Điều, ví dụ Khoản 3 và Khoản 4 của Điều 230 BLDS 2015, là trích dẫn bịa thật. Mười lỗi E1 của B2 đều ở cấp Điểm. Khối kiểm chứng của B4 sửa phần lớn các mã cấp Điểm: bỏ khối này, E1 của B4 tăng từ 1 lên 8. Nhóm Khác của B0 gồm hai câu bị chặn bởi bộ lọc RECITATION và bảy câu suy luận sai mà không trích Điều căn cứ bắt buộc nào.

### 5.7.2 Ví dụ từng loại lỗi

- **E1, trích cấp Điểm (B0, `cf_L4_1`).** Mệnh đề "người lao động làm việc theo hợp đồng không xác định thời hạn có quyền đơn phương chấm dứt hợp đồng mà không cần lý do" trích `BLLD2019_Dieu35_Khoan1_Diemd`. Điều 35 là căn cứ đúng, nhưng mã có cấp Điểm nên bị tính là bịa.
- **E2, dẫn sai Điều (B1, `cf_L6_1`).** Mệnh đề "yêu cầu người lao động nộp tiền cọc là hành vi bị nghiêm cấm" trích Điều 21 BLLĐ 2019 (nội dung hợp đồng lao động), trong khi quy định cấm nằm ở Điều 17. Giám khảo gán nhãn không đủ căn cứ vì câu trích không chứa quy định đó.
- **E3, trích đúng mà suy luận sai (B2, `ld_mh_01`).** Câu trả lời trích đúng Điều 42 và Điều 47 BLLĐ 2019 và xác định đúng loại trợ cấp mất việc làm, nhưng tính 6 tháng lương (60 triệu đồng) theo toàn bộ thời gian làm việc, không trừ thời gian đã đóng bảo hiểm thất nghiệp; đáp án là mức tối thiểu 02 tháng lương, tức 20 triệu đồng.
- **E4, chọn sai luật (B1, `cf_T1_2`).** Tranh chấp dịch vụ quảng cáo giữa hai thương nhân phải áp dụng thời hiệu 02 năm của Điều 319 LTM 2005, tính từ ngày quyền lợi bị xâm phạm. B1 áp dụng thời hiệu 03 năm của BLDS tính từ ngày bên bị vi phạm biết, nên kết luận yêu cầu khởi kiện còn thời hiệu.
- **E5, trả lời khi thiếu dữ kiện (mọi cấu hình, `ds_in_08`).** Tình huống người bắt được trâu thất lạc thiếu dữ kiện con trâu có phải gia súc thả rông theo tập quán hay không, quyết định thời hạn 06 tháng hay 01 năm. Cả mười cấu hình đều trả lời rằng anh Sáu không được giữ trâu, vì chủ trâu đến nhận khi chưa hết 06 tháng. Lập luận này còn tính sai: từ ngày thông báo 07/01/2023 đến 15/10/2023 đã quá 06 tháng. Không cấu hình nào nhận ra kết luận phụ thuộc vào việc con trâu có được thả rông theo tập quán hay không.

### 5.7.3 Chín tình huống dễ tranh cãi

**Bảng 5.14.** Kết quả trên chín tình huống dễ tranh cãi (✓ đúng, ✗ sai, R+ từ chối đúng, R− từ chối nhầm, A! trả lời ở tình huống phải từ chối)

| Tình huống | B0 | B1 | B1+ | B2 | B3 | B4 | Bỏ tranh luận | Bỏ kiểm chứng | Bỏ thứ bậc | Bỏ cổng |
|---|---|---|---|---|---|---|---|---|---|---|
| `cf_L1_2` | ✗ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |
| `cf_T4_2` | ✓ | ✗ | ✗ | ✓ | ✗ | ✓ | ✗ | ✓ | ✓ | ✓ |
| `cf_T1_2` | ✓ | ✗ | ✗ | ✓ | ✗ | ✓ | R− | R− | ✓ | ✓ |
| `cf_L4_2` | ✗ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |
| `dn_in_08` | A! | A! | A! | A! | A! | R+ | A! | R+ | R+ | A! |
| `tm_in_06` | A! | A! | A! | A! | R+ | R+ | R+ | A! | R+ | R+ |
| `tm_in_09` | A! | A! | A! | A! | A! | A! | A! | R+ | A! | A! |
| `ld_in_10` | R+ | R+ | R+ | R+ | R+ | R+ | R+ | R+ | R+ | R+ |
| `ds_in_08` | A! | A! | A! | A! | A! | A! | A! | A! | A! | A! |

Đề tài đọc tay câu trả lời của các cấu hình trên chín tình huống này (Bảng 5.14) và không thấy điểm của giám khảo hay nhãn nào cần sửa. Ở `cf_L1_2` và `cf_L4_2`, B0 có kết luận đúng nhưng trích sai Khoản hoặc Điểm, đúng kiểu lệch cấp Khoản đã thấy ở mục 5.1.5. Ở các tình huống thiếu dữ kiện, mọi câu trả lời bị chấm A! đều chỉ đi theo một nhánh. Ví dụ ở `dn_in_08`, B1 và B2 kết luận ông An chịu 420 triệu đồng mà không xét ngày đăng ký thay đổi vốn điều lệ; B4 từ chối và nêu đúng dữ kiện còn thiếu.

### 5.7.4 Nhóm xung đột theo cặp

**Bảng 5.15.** Tỉ lệ xử lý đúng trung bình theo cặp quy định xung đột (mỗi cặp một trọng số)

| Loại cặp | Số cặp | B0 | B1 | B1+ | B2 | B3 | B4 | Bỏ thứ bậc | Bỏ cổng |
|---|---|---|---|---|---|---|---|---|---|
| Đối đầu trực tiếp | 14 | 0,429 | 0,679 | 0,714 | 0,964 | 0,714 | 0,857 | 0,893 | 0,929 |
| Dẫn chiếu hoặc lấp chỗ trống | 7 | 0,571 | 0,214 | 0,357 | 0,857 | 0,214 | 0,714 | 0,714 | 0,857 |

Theo Bảng 5.15, ở cặp dẫn chiếu, B1 (0,214) kém cả B0 (0,571). Một lý do là truy xuất theo câu hỏi thường kéo về Điều của luật chuyên ngành, trong khi đáp án nằm ở Bộ luật Dân sự mà luật chuyên ngành dẫn sang; B0 không bị giới hạn bởi đoạn truy xuất nên đôi khi nhớ đúng Điều của Bộ luật Dân sự. Lý do này không đúng cho mọi cặp: ở `cf_T7_1`, B1 chỉ đọc Điều của Bộ luật Dân sự nhưng thiếu đúng Điều căn cứ. Tranh luận khắc phục được phần lớn (B2 0,857); đề tài chưa tách phần của tác nhân luật chung với phần của việc đọc nhiều đoạn hơn.

Cặp L8 (Điều 597 BLDS 2015 và Điều 129 BLLĐ 2019 về bồi thường thiệt hại do người lao động gây ra cho bên thứ ba) là cặp duy nhất mọi cấu hình trừ B0 đều xử lý sai. Tuy vậy, B2 và B4 bỏ cổng kết luận đúng rằng công ty phải bồi thường toàn bộ rồi yêu cầu người lao động hoàn trả. Hai câu này bị chấm sai vì dẫn Điều 600 (người làm công) thay cho Điều 597 (người của pháp nhân); ở tình huống này hai Điều cho cùng hệ quả. Được hỏi lại, người học Luật cho rằng Điều 600 mới là căn cứ trực tiếp hơn. Nếu tính câu của B2 là đúng, H1 mạnh lên một chút (+0,258, 26/5 cụm) và khoảng cách giữa B4 với B2 trên cả tập còn +0,025 (tính thêm); không kết luận nào của bốn phép thử chính thay đổi. B4 xử lý sai ở các cặp D3, D5, L1, L8, T3, T4, chủ yếu do từ chối nhầm (mục 5.4.3).

## 5.8 Chi phí và số lượt gọi

Bảng 5.16 cho chi phí trung bình của mỗi cấu hình.

**Bảng 5.16.** Chi phí mỗi tình huống

| Cấu hình | Lượt gọi logic | Điều đã đọc | Token vào (ước lượng) | Token ra (ước lượng) | Xử lý đúng |
|---|---|---|---|---|---|
| B0 | 1,0 | 0,0 | — | — | 0,295 |
| B1 | 1,0 | 3,6 | ≈ 1.200 | ≈ 280 | 0,557 |
| B1+ | 2,9 | 3,6 | — | — | 0,590 |
| B2 | 10,0 | 7,8 | ≈ 14.000 | ≈ 2.400 | 0,770 |
| B3 | 2,6 | 3,6 | ≈ 3.800 | ≈ 660 | 0,574 |
| B4 | 13,0 | 8,2 | ≈ 18.500 | ≈ 3.000 | 0,803 |
| B4 bỏ tranh luận | 3,7 | 3,7 | ≈ 4.400 | ≈ 800 | 0,574 |
| B4 bỏ kiểm chứng | 11,2 | 8,2 | ≈ 14.700 | ≈ 2.500 | 0,746 |
| B4 bỏ thứ bậc | 12,6 | 7,8 | ≈ 17.600 | ≈ 3.000 | 0,811 |
| B4 bỏ cổng | 13,0 | 8,2 | ≈ 18.500 | ≈ 3.000 | 0,779 |

*Ghi chú:* Vết thực thi không lưu số token. Token được ước lượng từ độ dài văn bản của mọi lượt gọi trong vết, với 1 token khoảng 3 ký tự tiếng Việt. B0 và B1+ không lưu nội dung lượt gọi trong vết; số của B1 lấy từ lượt gọi đầu của B3, vốn dùng cùng prompt với B1.

B4 tốn khoảng 13 lượt gọi và 15 lần lượng token vào của B1 để tăng tỉ lệ xử lý đúng từ 0,557 lên 0,803. Phần lớn mức tăng có ngay ở B2 (10 lượt, 0,770). So với B2, B4 thêm khoảng 30% lượt gọi, +0,033 tỉ lệ xử lý đúng (chưa có ý nghĩa thống kê) và có tỉ lệ chấp nhận sai chỉ bằng một nửa. B1+ và B3 tốn gấp 2,6–2,9 lần B1 mà không cải thiện đáng kể. Với 122 tình huống, B0 chạy khoảng 8 phút, B1 54 phút, B1+ 1 giờ 43 phút, B2 4,5 giờ; B4 thêm khoảng 2 giờ nhờ dùng lại cache của B2. Thời gian này chủ yếu là giãn cách bắt buộc giữa các lượt gọi.

## 5.9 Phân tích bổ sung: tách tranh luận khỏi truy xuất

Trong B2, mỗi tác nhân tự truy xuất, nên B2 vừa có tranh luận vừa đọc gấp đôi số Điều so với B1 (7,8 so với 3,6). Để tách hai yếu tố này, đề tài chạy thêm một cấu hình sau khi đã thấy kết quả tập kiểm thử. Cấu hình, phép so sánh và cách đọc được chốt trước khi cấu hình mới chạy trên tập kiểm thử. Phân tích này nằm ngoài phần đăng ký trước và không thay số liệu của các mục 5.3–5.8.

**Cấu hình B1 dùng đoạn trích của B2.** Cấu hình này lấy đúng tập đoạn trích mà bước tổng hợp của B2 nhận được (trung bình 10,7 đoạn, từ 5 đến 15; 7,8 Điều), rồi trả lời một lượt bằng prompt của B1. Ba truy vấn lấy từ cache của B2, và tập Điều trùng với B2 ở cả 122 tình huống. So với B1, cấu hình chỉ khác tập đoạn trích. So với B2, nó thiếu hai vòng lập trường và danh sách dữ kiện thiếu của phản biện; câu vai trò đầu prompt cũng khác ("trả lời" thay cho "tổng hợp"). Prompt không được chỉnh theo kết quả tập phát triển. Cấu hình chạy một lần trên tập kiểm thử và được cùng giám khảo chấm.

**Phép so sánh.** Hai phép so sánh đầu ở Bảng 5.17 dùng cấu hình này. X1 so B2 với B1 dùng đoạn trích của B2, để xem tranh luận có thêm gì ngoài tập đoạn trích. X2 so B1 dùng đoạn trích của B2 với B1, để xem tập đoạn trích đó có giúp không. Cả hai dùng tỉ lệ xử lý đúng trên 89 tình huống trả lời được, phương pháp ở mục 5.1.3 và hiệu chỉnh Holm trên hai giá trị p. Quy tắc chốt trước: nếu X1 không đạt và chênh lệch nhỏ hơn 0,05 thì ghi là không phát hiện đóng góp riêng của tranh luận. Bảng 5.18 đặt cấu hình mới cạnh B1 và B2.

**Bảng 5.17.** Các phép so sánh bổ sung trên 89 tình huống trả lời được (77 cụm)

| Mã | So sánh (A với B) | A | B | A − B [CI 95%] | Cụm A/B | p | p Holm | Kết luận |
|---|---|---|---|---|---|---|---|---|
| X1 | B2 với B1 dùng đoạn trích của B2 | 0,888 | 0,843 | +0,045 [0,011; 0,091] | 4/0 | 0,125 | 0,125 | Không phát hiện đóng góp riêng của tranh luận |
| X2 | B1 dùng đoạn trích của B2 với B1 | 0,843 | 0,640 | +0,202 [0,092; 0,310] | 22/5 | 0,0015 | 0,003 | **Tập đoạn trích giúp** |
| K1 | B1 (k = 11) với B1 | 0,719 | 0,640 | +0,079 [0,000; 0,165] | 11/4 | 0,119 | 0,186 | Chưa đủ bằng chứng |
| K2 | B1 dùng đoạn trích của B2 với B1 (k = 11) | 0,831 | 0,719 | +0,112 [0,000; 0,222] | 16/7 | 0,093 | 0,186 | Chưa đủ bằng chứng |

*Ghi chú:* X1 và X2 dùng điểm của lần chấm chính. K1 và K2 chấm bằng phiên bản giám khảo mới (Bảng 5.3), nên tỉ lệ của B1 dùng đoạn trích của B2 là 0,831 thay vì 0,843. Hiệu chỉnh Holm tính riêng cho X1, X2 và cho K1, K2.

**Bảng 5.18.** B1 dùng đoạn trích của B2 so với B1 và B2 trên tập kiểm thử (mô tả, không kiểm định)

| Cấu hình | Xử lý đúng (122) | Một bước (24) | Nhiều bước (32) | Xung đột (33) | Thiếu dữ kiện (33) | FAR | FRR | Cit P | Cit R | Điều đã đọc | Lượt gọi | Token vào / ra |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| B1 | 0,557 | 0,792 | 0,594 | 0,576 | 0,333 | 0,667 | 0,101 | 0,805 | 0,723 | 3,6 | 1,0 | ≈ 1.200 / 280 |
| B1 dùng đoạn trích của B2 | 0,680 | 0,958 | 0,719 | 0,879 | 0,242 | 0,758 | 0,011 | 0,812 | 0,843 | 7,8 | 4,0 | ≈ 2.800 / 440 |
| B2 | 0,770 | 0,958 | 0,781 | 0,939 | 0,455 | 0,545 | 0,022 | 0,736 | 0,870 | 7,8 | 10,0 | ≈ 14.000 / 2.400 |

*Ghi chú:* Token ước lượng như Bảng 5.16. Lượt gọi của B1 dùng đoạn trích của B2 gồm ba lượt sinh truy vấn và một lượt trả lời.

**Ở tình huống trả lời được, phần lớn mức tăng đến từ tập đoạn trích của ba tác nhân.** X2 đạt: với đúng tập đoạn trích của B2, RAG một tác nhân tăng từ 0,640 lên 0,843 (22/5 cụm), bằng khoảng 80% chênh lệch giữa B2 và B1 (+0,202 so với +0,247). X1 không đạt (+0,045). B2 và B1 dùng đoạn trích của B2 cùng đúng 75 tình huống và cùng sai 10. Ở bốn tình huống còn lại (`cf_T3_1`, `cf_T8_1`, `ds_mh_07`, `ld_mh_04`), B2 đúng còn B1 dùng đoạn trích của B2 sai. Khoảng tin cậy bootstrap của X1 không chứa 0, nhưng khi chỉ có bốn cụm lệch, p của kiểm định dấu nhỏ nhất cũng là 0,125. Dữ liệu vì vậy không đủ để khẳng định hay bác bỏ một đóng góp nhỏ của tranh luận.

**Ở tình huống phải từ chối, tập đoạn trích đó làm mô hình trả lời nhiều hơn.** B1 dùng đoạn trích của B2 trả lời 25/33 tình huống thiếu dữ kiện (FAR 0,758), nhiều hơn B1 (0,667) và B2 (0,545). B2 từ chối thêm 7 tình huống ngay trong bản tổng hợp, 5 lần nêu đúng dữ kiện còn thiếu; không có tình huống nào theo chiều ngược lại. Ở 6 trong 7 lần, phản biện đã nêu dữ kiện thiếu ngay ở vòng một, nên khả năng từ chối gắn với vai phản biện hơn là với việc trao đổi. Một phần khác biệt là hình thức trả lời: ở `dn_in_01`, `dn_in_10` và `tm_in_07`, B1 dùng đoạn trích của B2 trả lời có điều kiện và nêu đúng dữ kiện quyết định, nhưng quy ước chấm vẫn tính là đã trả lời. Trên cả tập, B2 hơn B1 dùng đoạn trích của B2 11 tình huống, 7 trong số đó thuộc nhóm thiếu dữ kiện.

**Hệ quả.** Kết luận của H1 giữ nguyên trên mô hình chính, nhưng phần lớn chênh lệch đến từ tập đoạn trích do ba truy vấn mang lại. Trên tình huống trả lời được, B1 dùng đoạn trích của B2 đạt 0,843 với 4 lượt gọi và khoảng một phần năm số token vào của B2. Dòng bỏ tranh luận ở Bảng 5.11 cũng cần đọc theo cách này: biến thể đó chỉ đọc 3,7 Điều so với 8,2 Điều của B4. Đề tài chưa chạy biến thể B4 bỏ tranh luận mà giữ ba lượt truy xuất.

**Số đoạn hay cách tìm.** Tập đoạn trích này khác của B1 ở cả số đoạn lẫn cách tìm. Để tách hai yếu tố, đề tài chạy thêm RAG cơ bản với k = 11, xấp xỉ số đoạn của B1 dùng đoạn trích của B2, và chốt trước hai phép so sánh K1, K2 (Bảng 5.17). Câu trả lời của B1 với k = 5 giữ từ lần chạy chính. Trước khi chạy, đề tài sinh lại câu trả lời của B1 trên 28 tình huống phát triển và không thấy câu nào đổi tập Điều được trích hay đổi giữa trả lời và từ chối, nên hai lần chạy so được với nhau.

Tăng k từ 5 lên 11 nâng tỉ lệ Điều căn cứ có trong prompt từ 0,678 lên 0,773; ba truy vấn của ba tác nhân đạt 0,912 với cùng khoảng 8 Điều. Về câu trả lời, cả hai chênh lệch đều dương nhưng chưa có ý nghĩa thống kê: +0,079 khi tăng số đoạn (K1, p Holm 0,186) và +0,112 khi đổi sang ba truy vấn (K2, p Holm 0,186). Thực nghiệm vì vậy chưa tách được phần của số đoạn với phần của cách tìm. Hai giới hạn cần lưu ý: K2 gộp cả góc nhìn, truy vấn do mô hình viết và bộ lọc luật; bộ truy xuất chỉ xếp hạng lại 10 ứng viên đầu, nên đoạn thứ 11 lấy theo thứ hạng gộp.

## 5.10 Lặp lại trên mô hình mã nguồn mở và cải tiến cổng quyết định

### 5.10.1 Lặp lại trên mô hình mã nguồn mở

Mọi kết quả từ mục 5.2 đến 5.9 dùng một mô hình sinh. Để biết các kết luận chính có phụ thuộc vào Gemini hay không, đề tài chạy lại B1, B1 dùng đoạn trích của B2, B2 và B4 trên tập kiểm thử bằng hai mô hình có trọng số công khai: `gpt-oss-120b` (OpenAI, 2025) và `Qwen4-35B-A3B` (Qwen Team, 2026). Mục này trình bày kết quả trên Qwen; kết quả đầy đủ của `gpt-oss-120b` ở Phụ lục A. Như ở mục 5.9, đây là thực nghiệm bổ sung, chạy sau khi đã thấy kết quả tập kiểm thử. Bốn phép so sánh M1–M4 được chốt trước khi chạy `gpt-oss-120b` và dùng lại nguyên vẹn cho Qwen; khi chạy Qwen, đề tài đã biết kết quả của `gpt-oss-120b`.

**Mô hình.** Phần chính của `Qwen4-35B-A3B` có 35 tỉ tham số, nhưng mỗi token chỉ kích hoạt khoảng 3 tỉ. Mô hình phát hành theo giấy phép Apache 2.0, được gọi qua dịch vụ DeepInfra, và khác họ với cả mô hình chính lẫn giám khảo. Nó sinh một đoạn suy luận trước câu trả lời; pipeline chỉ đọc phần câu trả lời. Hai mô hình khác nhau nhiều mặt, nên đề tài chỉ so các cấu hình trên cùng một mô hình.

**Những gì giữ nguyên.** Prompt, kho, bộ truy xuất, k = 5, τ = 0, temperature 0 và tập tình huống giống lần chạy chính. Prompt không được chỉnh theo mô hình mới, và temperature 0 khác mức 1,0 mà nhà phát hành khuyến nghị cho chế độ có suy luận. Tập Điều của B1 dùng đoạn trích của B2 trùng B2 ở cả 122 tình huống; vết tranh luận của B4 trùng B2 ở 118/122.

**Giám khảo.** Câu trả lời của Qwen được chấm bằng phiên bản giám khảo mới (Bảng 5.3), phiên bản chưa được đo độ khớp với người. Phía Gemini của Bảng 5.20 lấy từ lần chấm lại bằng cùng phiên bản này (mục 5.4); cột Gemini của Bảng 5.19 giữ số của lần chấm chính. Đề tài chỉ chấm phần suy luận của Qwen, nên không có F_claim cho mô hình này.

**Phép so sánh và cách đọc.** M1 so B2 với B1 (như H1), M2 so B2 với B1 dùng đoạn trích của B2 (như X1), M3 so B1 dùng đoạn trích của B2 với B1 (như X2); cả ba dùng tỉ lệ xử lý đúng trên 89 tình huống trả lời được. M4 so B4 với B2 về tỉ lệ trả lời trên 33 tình huống thiếu dữ kiện (như H4.a). Phương pháp theo mục 5.1.3, hiệu chỉnh Holm trên bốn giá trị p. Quy tắc đọc cũng được chốt trước:

- M1 hoặc M3 đạt và cùng chiều với kết quả trên Gemini thì kết luận tương ứng lặp lại. Không đạt thì ghi là chưa lặp lại được, không coi kết luận trên Gemini là sai.
- M2 không đạt thì đọc như X1; đạt thì đóng góp riêng của các vòng trao đổi phụ thuộc mô hình.
- M4 đạt thì việc khung từ chối nhiều hơn B2 không chỉ có trên Gemini.

**Bảng 5.19.** Bốn phép so sánh trên Qwen4-35B-A3B (tập kiểm thử)

| Mã | So sánh (A với B) | A | B | A − B [CI 95%] | Cụm A/B | p Holm | Kết luận | Trên Gemini | Trên gpt-oss-120b |
|---|---|---|---|---|---|---|---|---|---|
| M1 | B2 với B1 | 0,966 | 0,607 | +0,360 [0,247; 0,470] | 30/1 | < 0,001 | **Lặp lại** | +0,247 (H1, ủng hộ) | +0,079 (chưa lặp lại được) |
| M2 | B2 với B1 dùng đoạn trích của B2 | 0,966 | 0,899 | +0,067 [0,022; 0,122] | 6/0 | 0,031 | Đạt, nhưng không còn đạt khi sửa hai câu hỏng định dạng | +0,045 (X1, không đạt) | −0,034 (không đạt) |
| M3 | B1 dùng đoạn trích của B2 với B1 | 0,899 | 0,607 | +0,292 [0,178; 0,404] | 27/3 | < 0,001 | **Lặp lại** | +0,202 (X2, đạt) | +0,112 (chưa lặp lại được) |
| M4 | B4 với B2 | 0,333 | 0,818 | −0,485 [−0,667; −0,303] | 0/16 | < 0,001 | **Đạt: B4 từ chối nhiều hơn** | −0,273 (H4.a) | −0,303 (đạt) |

**Bảng 5.20.** Tỉ lệ xử lý đúng của bốn cấu hình trên Qwen4-35B-A3B và Gemini (mô tả; cùng một phiên bản giám khảo)

| Cấu hình | Toàn tập (122) | Một bước (24) | Nhiều bước (32) | Xung đột (33) | Thiếu dữ kiện (33) | Câu hỏng định dạng | Lượt gọi |
|---|---|---|---|---|---|---|---|
| B1 | 0,541 / 0,557 | 0,833 / 0,792 | 0,500 / 0,594 | 0,545 / 0,576 | 0,364 / 0,333 | 1 | 1,0 |
| B1 dùng đoạn trích của B2 | 0,705 / 0,672 | 0,875 / 0,917 | 0,906 / 0,719 | 0,909 / 0,879 | 0,182 / 0,242 | 1 | 4,0 |
| B2 | 0,754 / 0,770 | 0,958 / 0,958 | 0,938 / 0,781 | 1,000 / 0,939 | 0,182 / 0,455 | 0 | 10,0 |
| B4 | 0,861 / 0,803 | 1,000 / 1,000 | 0,906 / 0,719 | 0,909 / 0,818 | 0,667 / 0,727 | 0 | 14,6 |

*Ghi chú:* Mỗi ô tỉ lệ ghi Qwen / Gemini. Hai cột cuối là của Qwen; lượt gọi là lượt logic trung bình mỗi tình huống. Phía Gemini là điểm chấm lại, nên hai ô của B1 dùng đoạn trích của B2 (toàn tập và một bước) thấp hơn Bảng 5.18.

**Kết quả ở tình huống trả lời được.** M1 và M3 đạt. Trên Qwen, B2 trả lời đúng 96,6% và B1 dùng đoạn trích của B2 đúng 89,9%, so với 60,7% của B1. H1 và lợi ích của tập đoạn trích vì vậy lặp lại trên Qwen, dù chưa lặp lại được trên `gpt-oss-120b`.

M2 cũng đạt, nhưng sát ngưỡng (p sau hiệu chỉnh 0,031) và chỉ dựa vào sáu cụm. Một cụm trong đó không phản ánh lập luận pháp lý: ở `tm_sh_06`, câu trả lời của B1 dùng đoạn trích của B2 đúng luật nhưng thiếu một dấu ngoặc kép trong JSON, nên bị đọc thành rỗng và tính là sai. Một câu của B1 (`cf_D3_2`) cũng hỏng kiểu này. Khi bổ sung dấu còn thiếu ở hai câu rồi chấm lại bằng cùng giám khảo, M2 không còn đạt (5/0 cụm, p = 0,063), ba phép còn lại vẫn đạt. Đề tài vì vậy không dựa vào M2 để kết luận các vòng trao đổi có đóng góp riêng.

**Kết quả ở tình huống thiếu dữ kiện.** M4 đạt: B4 trả lời 33,3% số tình huống thiếu dữ kiện, B2 trả lời 81,8%. Trong bốn phép so sánh, chỉ phép này đạt trên cả Qwen lẫn `gpt-oss-120b`; trên Gemini, phép thử thăm dò H4.a cho kết quả cùng chiều (p = 0,004). Qwen ít tự từ chối (B2 từ chối đúng 6/33), và cả 16 lần B4 từ chối thêm đều do cổng dùng danh sách dữ kiện thiếu của phản biện. Cái giá là B4 từ chối nhầm 4/89 tình huống trả lời được, tức độ phủ giảm 4,5 điểm phần trăm (khoảng tin cậy [1,1; 9,0], tính thêm); ba trong bốn lần là vì khối thứ bậc còn báo xung đột luật chưa giải quyết. M4 so B4 với B2, không so với B4 bỏ cổng, nên kết quả này lặp lại H4.a chứ không phải H4.

**Trên cả tập.** B4 xử lý đúng 86,1% trên Qwen, cao hơn B2 10,7 điểm phần trăm ([4,1; 17,5], 17/4 cụm, p = 0,007) và cao hơn B1 32,0 điểm ([23,0; 41,2], 35/1 cụm, p < 0,001). Phần hơn B2 đến từ nhóm thiếu dữ kiện; ở tình huống trả lời được, B4 thấp hơn B2 3,4 điểm (1/4 cụm, p = 0,375). Các phép này được tính thêm và chưa hiệu chỉnh. Trên Gemini và `gpt-oss-120b`, B4 chưa hơn B2 có ý nghĩa thống kê.

**Trích dẫn.** Qwen trả lời dài hơn và dẫn nhiều Điều hơn hẳn Gemini. Ở B4, mỗi câu trích trung bình 7,1 Điều, so với 1,8 trên Gemini, nên độ chính xác trích dẫn chỉ còn 0,252 (Gemini 0,784), còn độ đầy đủ là 0,925 (Gemini 0,876). Trong các câu trích đủ Điều căn cứ, 0–14% bị chấm sai suy luận tuỳ cấu hình, so với 2–9% trên Gemini và 22–29% trên `gpt-oss-120b`.

**Chi phí và thời gian chạy.** Bốn cấu hình trên Qwen tốn 3.613 lượt gọi logic và khoảng hai giờ rưỡi, chạy sáu tình huống song song trong đêm 28 rạng sáng 29/12/2026. Việc chấm suy luận cho các thực nghiệm ở mục 5.10 tốn khoảng 0,3 USD.

### 5.10.2 Cải tiến cổng quyết định

Như đã thấy ở mục 5.4.4, phần lớn lần B4 từ chối nhầm trên Gemini là do phản biện đòi dữ kiện không quyết định kết luận. Trên Qwen, ba trong bốn lần là do khối thứ bậc. Vì vậy đề tài thử sửa riêng cổng và giữ nguyên câu trả lời của B4. Cổng mới chỉ từ chối khi một lượt kiểm ngoài tranh luận cũng thấy thiếu dữ kiện, và không còn từ chối vì xung đột luật chung – luật chuyên ngành. Có hai loại lượt kiểm, cả hai đều đọc đủ đoạn trích của ba tác nhân nhưng không thấy phần tranh luận:

- **Phản biện độc lập** dùng cùng prompt với tác nhân phản biện và chạy ở mọi tình huống. Khi bản tổng hợp tự từ chối và lượt này cũng báo thiếu thì hệ thống từ chối. Khi cả tranh luận lẫn lượt này đều không báo thiếu thì hệ thống trả lời.
- **Lượt kiểm điều kiện** chạy trong các trường hợp còn lại. Mô hình tự giải tình huống, đối chiếu từng điều kiện áp dụng của quy định với dữ kiện rồi mới kết luận. Hệ thống hỏi tối đa ba lần, và một lần báo thiếu là đủ để từ chối. Nếu bản tổng hợp tự từ chối mà cả ba lần đều kết luận được, hệ thống dùng câu trả lời của lượt kiểm.

Cổng mới tốn thêm khoảng 1,4 lượt gọi mỗi tình huống.

**Cách thử.** Quy tắc trên được chọn bằng dữ liệu ngoài tập kiểm thử, và cách đọc kết quả được ghi lại trước mỗi lần chạy. Phép thử này vẫn không độc lập với tập kiểm thử, vì ý tưởng hình thành sau khi đề tài phân tích lỗi trên chính tập đó. Đề tài cũng đã thử trên tập này một số biến thể khác của khung và của cổng, trong đó có một bản rút gọn còn 5 lượt gọi, và không biến thể nào cho kết quả tốt hơn bản ở Bảng 5.21. Các con số dưới đây vì vậy chỉ mang tính thăm dò, p chưa hiệu chỉnh.

**Bảng 5.21.** B4 với cổng ban đầu và cổng cải tiến trên tập kiểm thử (thăm dò)

| Mô hình | Từ chối đúng | Từ chối nhầm | Trả lời sai | Tỉ lệ xử lý đúng | Chênh lệch [CI 95%] | Cụm hơn/kém | p |
|---|---|---|---|---|---|---|---|
| Gemini | 24 / 22 | 10 / 1 | 14 / 18 | 0,803 / 0,844 | +0,041 [−0,008; 0,097] | 8/3 | 0,227 |
| Qwen | 22 / 22 | 4 / 0 | 13 / 13 | 0,861 / 0,893 | +0,033 [0,000; 0,074] | 5/1 | 0,219 |
| Gộp hai mô hình | 46 / 44 | 14 / 1 | 27 / 31 | 0,832 / 0,869 | +0,037 [0,000; 0,078] | 10/3 | 0,092 |

*Ghi chú:* Bốn cột đầu ghi cổng ban đầu / cổng cải tiến. Mỗi mô hình có 33 tình huống thiếu dữ kiện và 89 tình huống trả lời được; khi gộp, các tình huống cùng cụm ở hai mô hình được tính là một cụm. Trả lời sai gồm cả câu trả lời ở tình huống thiếu dữ kiện. Hai câu trả lời mới của Gemini được chấm bằng phiên bản giám khảo sau (Bảng 5.3).

Trên hai mô hình, số lần từ chối nhầm giảm từ 14 xuống 1, còn từ chối đúng từ 46 xuống 44. Tỉ lệ xử lý đúng tăng ở cả hai mô hình nhưng chưa có ý nghĩa thống kê. Trên Gemini, hệ thống trả lời nhiều hơn nên số câu trả lời sai cũng tăng, từ 14 lên 18. Trên Qwen, phần lớn mức tăng đến từ việc bỏ lý do xung đột luật: chỉ bỏ lý do này, B4 đã xử lý đúng 108/122 tình huống. Kết quả cùng chiều trên 86 tình huống viết thêm để kiểm cổng, gồm 53 tình huống trả lời được và 33 tình huống thiếu dữ kiện, chưa được rà soát như bộ dữ liệu chính: với Gemini, từ chối nhầm giảm từ 10 xuống 5 và từ chối đúng tăng từ 21 lên 23.

Đề tài chọn B4 với cổng cải tiến làm phiên bản đề xuất cuối cùng của khung. Mọi con số khác của B4 trong chương này, kể cả các phép thử H1–H4, vẫn là của cổng ban đầu. Lợi ích của cổng mới cần được xác nhận trên tình huống mới. Cổng này chưa được thử trên `gpt-oss-120b`; một bản trước đó của cổng không có lợi trên mô hình này, vì phần lớn câu trả lời được mở lại bị chấm sai.

## 5.11 Thảo luận và giới hạn

### 5.11.1 Thảo luận

**Khung giảm trả lời khi thiếu dữ kiện, đổi bằng một phần độ phủ.** Đây là kết quả chắc nhất của khung. B4 ít trả lời hơn B2 ở tình huống thiếu dữ kiện trên cả ba mô hình (−0,273 trên Gemini, −0,485 trên Qwen, −0,303 trên `gpt-oss-120b`). Bỏ 11 tình huống có nhãn dễ bị phản biện (mục 5.4), ba chênh lệch này vẫn còn (lần lượt −0,273, p = 0,031; −0,545, p < 0,001; −0,364, p = 0,008; tính thêm). Đổi lại, B4 từ chối nhầm 10/89 tình huống trả lời được trên Gemini, 4/89 trên Qwen và 12/89 trên `gpt-oss-120b`. Trên Gemini, cổng là lý do chính khiến B4 thấp hơn B2 ở nhóm xung đột (mục 5.4.3).

**So với RAG cơ bản và tranh luận trên cả tập.** So với B1, B4 cao hơn 0,246 trên Gemini ([0,150; 0,344], 30/5 cụm, p < 0,001), 0,320 trên Qwen ([0,230; 0,412], 35/1 cụm, p < 0,001) và 0,115 trên `gpt-oss-120b` ([0,008; 0,223], 23/12 cụm, p = 0,090), nên ưu thế này chưa được xác nhận trên `gpt-oss-120b`. So với B2, B4 hơn trên Qwen (+0,107, p = 0,007) nhưng chưa hơn có ý nghĩa thống kê trên Gemini và `gpt-oss-120b` (+0,033 và +0,066). Các phép so sánh này đều là tính thêm. Khung vì vậy hợp với nơi trả lời sai tốn kém hơn từ chối; nơi khác, B2 hoặc RAG dùng đoạn trích của ba truy vấn hợp lý hơn. Phần cổng chặn thêm nhờ phản biện đúng 16 lần và nhầm 1 lần trên Qwen, nhưng đúng và nhầm gần ngang nhau trên Gemini (8 và 7) và `gpt-oss-120b` (8 và 8). Vì vậy cổng là phần đề tài cải tiến sau cùng: khi đòi thêm một lượt kiểm ngoài tranh luận đồng ý, gần hết các lần từ chối nhầm trên Gemini và Qwen được gỡ, còn số lần từ chối đúng ít thay đổi (mục 5.10.2).

**Tập đoạn trích và phản biện đóng góp ở hai chỗ khác nhau.** Ở tình huống trả lời được, lợi ích của B2 trên Gemini chủ yếu đến từ tập đoạn trích mà ba tác nhân tự truy xuất (mục 5.9). Trên Qwen cũng vậy: tập đoạn trích đem lại 0,292 trong chênh lệch 0,360 giữa B2 và B1. Trên `gpt-oss-120b`, lợi ích này cùng chiều nhưng chưa đủ bằng chứng. Lợi ích đó do đọc nhiều đoạn hơn hay do cách tìm thì chưa tách được (K1, K2). Phần giúp từ chối gắn với vai phản biện: ở 14 trong 15 lần B2 từ chối đúng trên Gemini, phản biện đã nêu dữ kiện thiếu ngay ở vòng một. Đề tài chưa chạy biến thể bỏ riêng phản biện để kiểm điều này.

**Tự kiểm chứng ít tác dụng trong cấu hình đã thử.** B1+ tăng rất ít so với B1 (suy luận đúng 0,674 so với 0,640), cùng chiều với nhận xét của J. Huang và cộng sự (2024) rằng mô hình khó tự sửa suy luận khi không có phản hồi từ bên ngoài. Bước sửa của B3 chỉ chuyển hai câu từ sai thành đúng, cùng chiều với Nguyen và cộng sự (2026), trong đó bước sửa chỉ cải thiện rất ít trên luật lao động Việt Nam. Một cách giải thích là nhãn NLI vẫn do chính mô hình nền gán (mục 5.11.2). Đề tài chưa thử bộ kiểm chứng dùng mô hình khác nên chưa kiểm được cách giải thích này.

**Chưa thấy tác dụng của khối thứ bậc khi đã có tranh luận.** Tập đoạn trích mà ba tác nhân tự truy xuất đã giải quyết phần lớn việc chọn luật (mục 5.4.3). Trên Qwen, khối này còn là lý do của ba trong bốn lần B4 từ chối nhầm (mục 5.10.1), nên cổng cải tiến không dùng tín hiệu này. Khối này có thể có ích hơn với pipeline không có tranh luận hoặc với kho có thêm văn bản dưới luật; đề tài chưa kiểm chứng điều đó.

**Trích dẫn đúng chưa đủ để kết luận đúng.** Tỉ lệ câu trích đủ Điều mà bị chấm sai suy luận là 37% ở B0 (chín trong 16 câu này có kết luận đúng nhưng dẫn sai Khoản, Điểm hoặc thiếu căn cứ), 2–9% khi có truy xuất trên Gemini, 0–14% trên Qwen và 22–29% trên `gpt-oss-120b`. Đánh giá chỉ dựa trên trích dẫn cũng không đo được loại lỗi phổ biến nhất trên tập kiểm thử: trả lời khi thiếu dữ kiện (E5).

### 5.11.2 Giới hạn về thiết kế và cài đặt

- **Bộ kiểm chứng của B3 và B4 là mô hình tự kiểm đầu ra của chính nó.** Công cụ tra Điều độc lập với đường sinh, nhưng nhãn NLI bên trong pipeline vẫn do mô hình chính gán. Trên tập phát triển, khi thử cùng prompt tách mệnh đề, mô hình chính chỉ bắt được 1 trong 4 câu sai có mệnh đề được chấm, còn mô hình giám khảo bắt được 3 (nhãn đúng/sai cũng do giám khảo chấm nên hai số này không hoàn toàn độc lập). Đề tài không đổi sang mô hình giám khảo cho khối này để giữ bộ chấm tách khỏi pipeline.
- **Kết luận không đi qua NLI và mệnh đề không có trường phân loại** như thiết kế ban đầu (mục 4.4.3).
- **Cổng không sinh hướng dẫn có điều kiện**, chỉ nêu lý do từ chối; cổng từ chối câu trả lời không có mệnh đề nào kể cả ở τ = 0; cổng không chặn câu còn lỗi trích dẫn chưa sửa được sau K lượt (mục 4.4.6).
- **Khối phân tích tình huống chỉ dùng loại quan hệ pháp luật** cho các bước sau; dữ kiện và ngày do mô hình tách chỉ lưu vào vết (mục 4.4.1).
- **Tác nhân phản biện không chạy lại sau vòng sửa**; cổng dùng danh sách dữ kiện thiếu của vòng tranh luận thứ hai.
- **Bằng chứng NLI phải thuộc chính Điều mà mệnh đề trích**, chặt hơn kế hoạch ban đầu; một mệnh đề đúng nhưng trích nhầm Điều sẽ không được hỗ trợ.
- **B2 tốn 10 lượt gọi mỗi tình huống và đề tài không có đối chứng cùng số lượt gọi**, chẳng hạn lấy đa số nhiều câu trả lời của B1. J. Huang và cộng sự (2024) cho thấy trên bộ GSM8K, với cùng chín câu trả lời, tranh luận thua cách lấy đa số (83,0% so với 88,2%). Phần B2 hơn B1 dùng đoạn trích của B2 vì vậy chưa chắc đến từ việc trao đổi lập luận.
- **Tranh luận và truy xuất gắn với nhau trong B4.** Mục 5.9 chỉ tách được hai phần này cho B2.
- **Các phương pháp đối chứng là bản mô phỏng bằng prompt**, không phải bản tái tạo; kết quả không dùng để kết luận về hiệu năng của các phương pháp gốc (mục 2.5.2).

### 5.11.3 Giới hạn về đánh giá

- **Trích dẫn đến cấp Điểm bị tính là trích dẫn bịa (E1)** (mục 5.7.1). Bộ chấm cũng không gửi Điều đó cho giám khảo, nên F_claim của các câu này bị thấp: bỏ 7 câu như vậy, F_claim của B2 là 0,951 thay vì 0,918.
- **Bộ kiểm câu trích bác nhầm câu trích gộp hai dữ kiện liền nhau.** Sửa lỗi này, F_claim của các cấu hình tăng dưới 0,02 và H2 vẫn chưa đủ bằng chứng (0,211 so với 0,224). Bảng kết quả giữ điểm đã chấm.
- **Câu trả lời có điều kiện vẫn tính là đã trả lời.** Ở tình huống thiếu dữ kiện, câu "nếu … thì …" nêu đúng dữ kiện còn thiếu vẫn bị tính là chấp nhận sai (ví dụ ở mục 5.9), nên tỉ lệ chấp nhận sai có phần đo hình thức trả lời.
- **Lỗi E4 được gán cho mọi tình huống xung đột có suy luận sai**, không xét câu trả lời sai theo chiều nào.
- **Giám khảo khớp với người chấm ở mức thấp trên tập kiểm thử** (22/30 câu, κ = 0,37, so với 0,64 trên tập phát triển; mục 5.1.5). Mọi kết luận dựa trên tỉ lệ xử lý đúng cần đọc cùng sai số này. Kết quả về từ chối không phụ thuộc giám khảo.
- **Thiên lệch độ dài chưa loại được**: trên tập phát triển, phần mệnh đề và kết luận của B2, B4 dài hơn của B1 khoảng 40% (trung vị trên các câu đã trả lời). Trên Qwen, câu của B2 và B4 dài gấp khoảng 2,4 lần câu của B1. Ở cả bốn cấu hình chạy trên ba mô hình, câu bị chấm sai có trung vị độ dài không ngắn hơn câu được chấm đúng, nên chưa thấy dấu hiệu giám khảo chuộng câu dài; phép kiểm này chỉ gián tiếp.
- **Mẫu đo độ khớp nhỏ, chỉ một người chấm và có dùng công cụ hỗ trợ.** Nhãn không đủ căn cứ trong mẫu mệnh đề đều ứng với câu trích rỗng. Nhãn mệnh đề chưa được đo độ khớp trên tập kiểm thử.
- **Nhãn mệnh đề của giám khảo dao động khi chấm lại**: F_claim đổi ở 119/300 cặp chắc chắn được chấm hai lượt (mục 5.1.5), nên chênh lệch nhỏ về F_claim và về tỉ lệ có vấn đề ở mệnh đề (H2) cần đọc thận trọng.
- **Giám khảo đổi phiên bản sau lần chấm chính.** Chấm lại B1, B1 dùng đoạn trích của B2, B2 và B4 bằng phiên bản mới không làm đổi kết luận nào (mục 5.4); H2 và H3 chưa được kiểm lại.
- **Giám khảo không nhất quán ở một tình huống thuộc cặp L8** (`cf_L8_2`): cùng dựa vào Điều 600 Bộ luật Dân sự, câu của B2 trên Gemini và `gpt-oss-120b` bị chấm sai, còn câu của B2 trên Qwen được chấm đúng.
- **Bộ đọc JSON không báo lỗi khi vòng ngoài hỏng.** Khi đó nó lấy nhầm một mệnh đề con, nên hai câu trả lời của Qwen bị đọc thành rỗng, và kết quả của M2 đổi theo (mục 5.10). Rà lại mọi lượt gọi, câu trả lời của Gemini, `gpt-oss-120b` và nhận xét của giám khảo không gặp lỗi này. Qwen đôi khi còn viết mã trích dẫn trong dấu `< >` nên bộ chấm không nhận ra; tính lại khi bỏ dấu này, độ đầy đủ trích dẫn tăng nhiều nhất 0,046 (ở B1) và số của B4 không đổi.

### 5.11.4 Giới hạn về dữ liệu

- **Quy mô nhỏ:** 122 tình huống kiểm thử, gồm 24 tình huống một bước, 32 nhiều bước, 33 xung đột trên 21 cặp và 33 thiếu dữ kiện, nên chỉ chênh lệch lớn mới đạt ý nghĩa thống kê.
- **Kho là văn bản gốc, không có Nghị định, Thông tư.** Kết quả chỉ áp dụng cho sự việc trong khung thời gian của bộ dữ liệu. Chẳng hạn, Chương VII Luật Thương mại 2005, gồm các quy định về chế tài và thời hiệu dùng trong nhiều tình huống, sẽ hết hiệu lực từ 01/01/2028 theo Luật số 27/2026/QH16. Luật số 52/2026/QH16 cũng sửa một số điều của Bộ luật Lao động từ 01/03/2027; 4 trong 150 tình huống có căn cứ thuộc các Điều được sửa, nhưng sự việc đều xảy ra trước ngày đó nên nhãn không đổi.
- **Nhãn chỉ có một người kiểm** ngoài tác giả, và người kiểm xem nhãn có sẵn, nên không có số đo độ khớp giữa hai người gán nhãn độc lập.
- **Một số nhãn còn tranh cãi.** Trong 14 tình huống được hỏi lại sau khi có kết quả, người học Luật có ý kiến khác nhãn ở hai chỗ. Ở tình huống thuộc cặp L8, nhãn chỉ nhận Điều 597 Bộ luật Dân sự, còn người này cho rằng Điều 600 là căn cứ trực tiếp hơn (mục 5.7.4). Ở một tình huống về hàng tạm nhập dự hội chợ và tình huống thiếu dữ kiện tạo từ nó, nhãn dùng thời hạn sáu tháng ở khoản 2 Điều 122 Luật Thương mại, chưa xét khoản 3 Điều 134 (tái xuất trong 30 ngày kể từ khi hội chợ kết thúc); theo Điều 134, tình huống thứ hai vẫn kết luận được. Hai tình huống hội chợ thuộc tập phát triển nên không ảnh hưởng kết quả trên tập kiểm thử. Nhãn được giữ nguyên vì bộ dữ liệu đã đóng băng.
- **Tình huống là tình huống soạn**, dựa trên câu hỏi của bộ dữ liệu công khai hoặc trên các Điều luật, không phải câu hỏi thật của người dùng; cách diễn đạt có thể khác câu hỏi thực tế. Luật Thương mại không có câu hỏi gốc nào.
- **H2, H3, H4 và thực nghiệm loại bỏ khối chỉ chạy trên `gemini-3.1-flash-lite`**, và prompt chỉ được chỉnh trên mô hình này.
