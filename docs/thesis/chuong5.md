# CHƯƠNG 5. THỰC NGHIỆM VÀ ĐÁNH GIÁ

> **Trạng thái (21/12/2026):** đã điền kết quả tập kiểm thử (tag `locked-v1`, chấm xong 13/12, phân tích ở `results/locked-v1/analysis/`) và phân tích bổ sung của Kế hoạch 4 ở mục 5.9 (tag `locked-v1-x`, `results/locked-v1-x/extra.md`). Mục 5.10 (Kế hoạch 5, mô hình sinh thứ hai) mới có phần thiết lập, kết quả còn `[TODO-M2]`. Số liệu bổ sung (lý do từ chối, bước sửa của B3, khối thứ bậc, bảng chéo trích dẫn – suy luận, token) tính bằng `docs/thesis/locked_stats.py`. Số liệu tập phát triển lấy từ `results/dev-v3/` (số lỗi E2 theo bản sau khi sửa ở commit `4aaa36f`). Chờ tác giả duyệt; còn một chỗ `[Tác giả: ...]` ở mục 5.1.6.

Chương này trình bày thiết lập và kết quả thực nghiệm. Mục 5.1 mô tả bộ dữ liệu kiểm thử, chỉ số, phương pháp thống kê đã đăng ký trước, cách chọn tham số trên tập phát triển và độ tin cậy của bộ chấm. Mục 5.2 tóm tắt kết quả trên tập phát triển, chỉ để tham khảo. Mục 5.3 đến 5.8 trình bày kết quả trên tập kiểm thử: kết quả tổng quát, kiểm định bốn giả thuyết, thực nghiệm loại bỏ khối, quan hệ giữa trích dẫn và suy luận, phân tích lỗi và chi phí. Mục 5.9 và 5.10 là hai thực nghiệm bổ sung, chạy sau khi đã thấy kết quả tập kiểm thử: mục 5.9 tách tranh luận khỏi truy xuất, mục 5.10 lặp lại bốn cấu hình trên một mô hình sinh thứ hai. Mục 5.11 thảo luận và nêu các giới hạn.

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

Mô hình được kiểm thử không tham gia soạn tình huống, để mô hình không tự viết đề cho chính nó. 48 tình huống thêm ở đợt mở rộng cuối được soạn mà không tham khảo kết quả chạy, prompt hay mã của các cấu hình. Tác giả đối chiếu từng tình huống với văn bản gốc trong kho, sửa và duyệt theo từng đợt. Sau đó một người học Luật kiểm tra độc lập toàn bộ 150 tình huống và đồng ý với nhãn cuối cùng của cả 150 tình huống.

Kho là văn bản gốc chưa hợp nhất sửa đổi, nên tác giả tra các Điều đã dùng trên cơ sở dữ liệu văn bản pháp luật quốc gia. Tình huống dùng Điều bị sửa đổi về sau được đặt ngày xảy ra trước ngày văn bản sửa đổi có hiệu lực: Luật Doanh nghiệp trước 01/07/2025, Luật Thương mại và Bộ luật Lao động trước 01/01/2025.

**Chia tập và đóng băng.** Bộ dữ liệu chia thành tập phát triển 28 tình huống và tập kiểm thử 122 tình huống, rút phân tầng theo nhóm. Tình huống thiếu căn cứ luôn cùng tập với tình huống gốc của nó, để một tình huống đã thấy ở tập phát triển không xuất hiện lại ở tập kiểm thử dưới dạng khác. Tập kiểm thử được đóng băng hai lần bằng mã băm (mục 4.6.2): 82 tình huống ban đầu được đóng băng trước khi tác giả xem kết quả của B2, B3, B4 trên tập phát triển; 40 tình huống thêm sau được đóng băng ngay khi người học Luật kiểm xong, và mã băm của 82 tình huống cũ không đổi.

**Tình huống dễ tranh cãi.** Người kiểm và tác giả xác định chín tình huống có cách đọc quy định chưa thật chắc chắn. Kết quả của từng cấu hình trên chín tình huống này và kết quả đọc tay được trình bày ở mục 5.7.3. Phân tích chính dùng điểm của giám khảo như đã chấm; mục 5.4 báo thêm kết quả khi bỏ chín tình huống này.

### 5.1.2 Chỉ số và kết quả từng tình huống

Các chỉ số bốn tầng đã được định nghĩa ở mục 4.5.2. Để so sánh cặp giữa các cấu hình, mỗi tình huống được quy về các giá trị sau.

- **Xử lý đúng (`ok`).** Ở tình huống phải từ chối: đúng khi cấu hình từ chối. Ở tình huống trả lời được: đúng khi cấu hình trả lời và giám khảo chấm suy luận đúng; sai khi từ chối hoặc suy luận sai. Tình huống giám khảo chấm hỏng bị loại khỏi phép so sánh.
- **Đã trả lời (`answered`).** Bằng 1 nếu cấu hình không từ chối.
- **Có vấn đề ở mệnh đề (`claim_problem`).** Chỉ xét tình huống trả lời được mà cấu hình đã trả lời. Bằng 1 nếu câu trả lời bị gán lỗi E1 hoặc E2, hoặc có ít nhất một mệnh đề không được giám khảo gán nhãn được hỗ trợ (F_claim < 1).

### 5.1.3 Phương pháp thống kê đăng ký trước

Phương pháp phân tích được viết thành văn bản và tác giả duyệt ngày 17/11/2026, trước khi chạy tập kiểm thử. Mỗi giả thuyết có đúng một phép thử chính (Bảng 5.2). Mọi phép thử dùng các phương pháp ở mục 3.7: kiểm định dấu chính xác trên cụm, khoảng tin cậy 95% bằng bootstrap theo cụm (10.000 lần lấy mẫu, hạt giống 2026), và hiệu chỉnh Holm trên đúng bốn phép thử chính với α = 0,05. Một cụm là các tình huống cùng cặp quy định xung đột, hoặc một tình huống gốc cùng các tình huống thiếu căn cứ tạo từ nó; mọi tình huống còn lại là một cụm riêng.

**Bảng 5.2.** Bốn phép thử chính

| Giả thuyết | So sánh | Giá trị | Tập tình huống | Chiều kỳ vọng |
|---|---|---|---|---|
| H1 | B2 với B1 | `ok` | Trả lời được | B2 cao hơn |
| H2 | B3 với B1+ | `claim_problem` | Trả lời được, đã trả lời | B3 thấp hơn |
| H3 | B4 với B4 bỏ thứ bậc | `ok` | Xung đột | B4 cao hơn |
| H4 | B4 với B4 bỏ cổng | `answered` | Thiếu căn cứ | B4 thấp hơn |

Một giả thuyết được ghi là **ủng hộ** khi giá trị p sau hiệu chỉnh Holm nhỏ hơn 0,05 và chênh lệch theo đúng chiều kỳ vọng; **ngược giả thuyết** khi p đạt ngưỡng nhưng ngược chiều; còn lại là **chưa đủ bằng chứng**, kèm chênh lệch và khoảng tin cậy. H4 có thêm điều kiện về độ phủ: so tỉ lệ trả lời của B4 bỏ cổng với B4 trên các tình huống trả lời được, đạt khi cận trên của khoảng tin cậy 95% nhỏ hơn 0,10. Đạt phần giảm trả lời sai mà không đạt điều kiện độ phủ thì ghi là ủng hộ một phần.

Ngoài bốn phép thử chính, đề tài báo các phép thử phụ, ghi là thăm dò và không hiệu chỉnh: B2 với B1 trên nhóm nhiều bước; B4 với B4 bỏ tranh luận và B4 với B2; B3 với B1+ theo độ chính xác trích dẫn; B4 với B4 bỏ kiểm chứng; B4 với B4 bỏ thứ bậc tách riêng cặp đối đầu và cặp dẫn chiếu; B4 với B2 và B1 trên nhóm thiếu căn cứ. Phương pháp không thay đổi sau khi thấy kết quả tập kiểm thử: các bảng ở mục 5.4 là đầu ra của đúng công cụ phân tích đã chạy thử trên tập phát triển.

### 5.1.4 Chọn tham số trên tập phát triển

Các tham số được chọn trên tập phát triển và giữ cố định khi chạy tập kiểm thử (Bảng 5.3).

**Bảng 5.3.** Tham số của thực nghiệm

| Tham số | Giá trị | Cách chọn |
|---|---|---|
| Mô hình chính | `gemini-3.1-flash-lite`, temperature 0 | Cố định từ đầu |
| Giám khảo | DeepSeek V4.1 Flash, phiên bản `bc19ba97…` | Cố định từ đầu; phiên bản kiểm trước mỗi đợt chấm. Mục 5.10 chấm bằng phiên bản mới `73542ed2…` vì nhà cung cấp đã cập nhật mô hình |
| Số đoạn mỗi lượt truy xuất k | 5 | Theo dự án công nghệ thông tin |
| Số lượt sửa tối đa K | 2 | Theo thiết kế |
| Độ dài tối thiểu của câu trích | 0 ký tự | Chốt trên tập phát triển: mọi câu trích khác rỗng đều dài ít nhất 26 ký tự, mọi ngưỡng từ 1 đến 26 cho cùng kết quả |
| Ngưỡng τ của cổng | 0 | Chốt trên tập phát triển theo quy tắc ở mục 4.4.6 |

Ngưỡng τ được dò trên các giá trị 0; 0,5; 0,6; 0,7; 0,8; 0,9 và 1. Trên tập phát triển, τ = 0 cho tỉ lệ xử lý đúng cao nhất (0,857). Các giá trị τ > 0 chỉ chặn thêm câu trả lời đúng (tối đa ba câu, có F_claim nội bộ 0,33; 0,67 và 0,8) và không chặn được câu sai nào; tỉ lệ chấp nhận sai giữ nguyên 0,143 ở mọi τ. Trước đó, trên phiên bản prompt cũ, τ = 0,7 từng được chọn; sau đợt chỉnh prompt của khối kiểm chứng và phản biện, đường cong đổi chiều và τ được chốt lại bằng 0.

> **[Hình 5.1 — `figures/hinh_5_1_tau.png`]** Tỉ lệ xử lý đúng, độ phủ và Selective Accuracy của B4 theo ngưỡng τ trên tập phát triển (vẽ bằng `docs/thesis/hinh_5_1_tau.py` từ `results/dev-v3/b4_tau_curve.md`).

### 5.1.5 Độ tin cậy của bộ chấm

Tác giả chấm mù hai mẫu rút phân tầng từ kết quả trên tập phát triển, che các cột kết quả của giám khảo. Mẫu mệnh đề gồm 50 cặp mệnh đề – Điều, phân tầng theo độ dài câu trích. Mẫu câu trả lời gồm 30 câu của các cấu hình khác nhau.

**Bảng 5.4.** Độ khớp giữa giám khảo và người chấm

| Mẫu | n | Đồng ý | Tỉ lệ | κ |
|---|---|---|---|---|
| Nhãn mệnh đề (NLI) | 50 | 50 | 1,00 | 1,00 |
| Đúng/sai của suy luận | 30 | 26 | 0,87 | 0,64 |

Nhãn mệnh đề khớp hoàn toàn. Trong mẫu này, 17 nhãn không đủ căn cứ đều ứng với câu trích rỗng, nên phần khó nhất của bài toán NLI (câu trích có thật nhưng không đủ để kết luận) ít xuất hiện; kết quả cần đọc với lưu ý đó. Ở nhãn suy luận, cả bốn câu lệch đều là câu trả lời của B0 có kết luận đúng nhưng trích sai Khoản: người chấm cho đúng, giám khảo cho sai. Giám khảo vì vậy khắt khe hơn người ở cấp Khoản, dù prompt chỉ yêu cầu đúng Điều, và điểm suy luận của B0 có thể bị đánh giá thấp hơn thực tế.

**Độ ổn định khi chấm lại.** Do một sự cố vận hành khi chấm tập kiểm thử (mục 5.1.6), 976/1.220 câu trả lời được giám khảo chấm hai lần độc lập. Trong 639 cặp là câu trả lời đã trả lời ở tình huống trả lời được, nhãn đúng/sai của suy luận chỉ khác nhau ở 3 cặp (0,5%), còn F_claim khác nhau ở 119 cặp (18,6%). Nhãn suy luận, dùng cho mọi phép thử chính trừ H2, vì vậy gần như không đổi khi chấm lại; nhãn mệnh đề dao động nhiều hơn.

### 5.1.6 Môi trường chạy

**Mô hình chính.** Tập kiểm thử được chạy từ 14:28 ngày 09/12/2026 đến 02:59 ngày 11/12/2026, bằng khoá API của một project Google Cloud đã bật thanh toán (tập phát triển chạy bằng hạn mức miễn phí). Lượt chạy bị gián đoạn hai lần vì máy chủ Gemini báo quá tải (`503 UNAVAILABLE`): khoảng một giờ tối 09/12 và từ chiều 10/12 đến khoảng 00:50 ngày 11/12. Thời gian chạy thực khoảng 18 giờ. Mã nguồn chạy là commit `6487420`; các commit giữa chừng chỉ sửa tài liệu, đã kiểm bằng `git diff` trên thư mục mã và dữ liệu. Mười cấu hình chạy tuần tự, tổng cộng 8.660 lượt gọi logic (Bảng 5.16); số lượt gọi thật thấp hơn vì các biến thể của B4 dùng lại cache của B4 và B2, nhưng không được đếm riêng. Chi phí Gemini thực tế: *[Tác giả: điền từ trang thanh toán của project]*.

**Kiểm tra trước và sau khi chạy.** Script kiểm tra trước khi chạy đạt cả sáu mục: cây mã sạch, 122 tình huống khớp mã băm, cấu hình mô hình và endpoint đúng, khoá gọi được, phiên bản giám khảo đúng, số dư giám khảo đủ. Sau khi chạy, mười file kết quả đều đủ 122 dòng, không trùng tình huống; vết tranh luận của ba biến thể có tranh luận (bỏ kiểm chứng, bỏ thứ bậc, bỏ cổng) trùng với B4 ở cả 122 tình huống, nên chênh lệch giữa B4 và các biến thể này chỉ do khối bị tắt.

**Câu trả lời hỏng.** Hai câu của B0 (`cf_L2_1`, `ds_sh_06`) trả về rỗng. Gọi lại trực tiếp cho thấy đây không phải lỗi định dạng: bộ lọc chống chép nguyên văn (RECITATION) của Gemini chặn đầu ra khi B0, không có văn bản tham chiếu, đọc lại nội dung Điều luật từ trí nhớ. Chạy lại theo quy trình vẫn bị chặn; hai câu được tính là đã trả lời và sai (nhóm lỗi Khác). Các cấu hình khác không có câu hỏng.

**Giám khảo.** Chấm từ 22:25 ngày 12/12 đến 02:40 ngày 13/12/2026, ngoài giờ cao điểm của DeepSeek; không có lượt chấm hỏng, mọi dòng ghi cùng phiên bản giám khảo `bc19ba97…`. Do sơ suất vận hành, hai tiến trình chấm giống nhau chạy song song và cùng ghi vào một file, nên 976/1.220 câu được chấm hai lần độc lập. Bảng kết quả dùng lần chấm ghi sau của mỗi câu (quy tắc có sẵn của bộ chấm); dùng lần chấm đầu thì các chỉ số lệch dưới 0,015 và không kết luận nào đổi. Chi phí chấm cả hai tiến trình là 5,53 USD.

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

Bốn quan sát từ tập phát triển định hướng cho việc đọc kết quả tập kiểm thử:

- Tranh luận là khối đóng góp nhiều nhất: bỏ tranh luận, B4 tụt về đúng mức của B1.
- B3 cho kết quả gần như trùng B1: trên 28 tình huống, bước sửa chỉ thay đổi một câu trả lời và câu đó vẫn sai. Khối kiểm chứng ít khi báo lỗi vì phần lớn mệnh đề là câu chép lại nội dung luật.
- Khối thứ bậc không làm thay đổi kết quả của tình huống nào.
- Cổng giảm tỉ lệ chấp nhận sai từ 0,429 xuống 0,143 nhưng từ chối nhầm ba tình huống trả lời được.

Chạy thử phần phân tích trên tập phát triển cho H1 ở mức ủng hộ (B2 thắng B1 ở 8 cụm, không thua cụm nào; p sau hiệu chỉnh 0,031), H2–H4 chưa đủ bằng chứng. Với 28 tình huống, kết quả này chỉ dùng để kiểm tra công cụ phân tích.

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

*Ghi chú:* Suy luận đúng tính trên 89 tình huống trả lời được, từ chối tính là sai; Selective Acc tính trên các câu đã trả lời, kể cả câu trả lời ở tình huống phải từ chối. Cit P, Cit R và F_claim tính trên các câu đã trả lời ở tình huống trả lời được. Điều đã đọc và lượt gọi là trung bình mỗi tình huống; lượt gọi tính cả lượt trúng cache.

> **[Hình 5.2 — `figures/hinh_5_2_tong_quat.png`]** Tỉ lệ xử lý đúng của mười cấu hình, thanh lỗi là khoảng tin cậy 95% bootstrap theo cụm.

B4 có tỉ lệ xử lý đúng cao nhất (0,803; 98/122 tình huống), tiếp theo là B2 (0,770; 94/122). Khoảng tin cậy của hai cấu hình chồng lên nhau nhiều; hai cấu hình này cách xa nhóm B1, B1+, B3 (0,557–0,590) và B0 (0,295). B4 và B2 hơn nhau ở hai chiều ngược nhau. B4 có tỉ lệ chấp nhận sai thấp nhất (0,273 so với 0,545 của B2) và Selective Acc cao hơn (0,841 so với 0,752). B2 có tỉ lệ suy luận đúng cao hơn (0,888 so với 0,831) vì gần như không từ chối nhầm (FRR 0,022 so với 0,112).

Ở Tầng 1, Recall@5 (0,678) và Precision@5 (0,299) bằng nhau ở mọi cấu hình có truy xuất, vì chỉ số này đo lượt truy xuất đầu tiên, giống nhau giữa các cấu hình. Khác biệt nằm ở số Điều được đọc thêm: các tác nhân tranh luận tự truy xuất nên B2 và B4 đọc khoảng 8 Điều mỗi tình huống, gấp đôi B1, và đạt Citation Recall 0,87–0,88 so với 0,72 của B1. Citation Precision của B0 thấp (0,531) vì B0 trả lời từ trí nhớ, không có đoạn văn bản luật nào trong prompt.

**Bảng 5.7.** Tỉ lệ xử lý đúng theo nhóm và theo lĩnh vực

| Cấu hình | Một bước (24) | Nhiều bước (32) | Xung đột (33) | Thiếu căn cứ (33) | Dân sự (23) | Doanh nghiệp (34) | Lao động (34) | Thương mại (31) |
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

> **[Hình 5.3 — `figures/hinh_5_3_theo_nhom.png`]** Tỉ lệ xử lý đúng của sáu cấu hình chính theo bốn nhóm tình huống.

Ưu thế của B4 nằm gần hết ở nhóm thiếu căn cứ (0,727 so với 0,455 của B2 và 0,333 của B1). Ở nhóm nhiều bước và nhóm xung đột, B2 cao hơn B4. Nhóm thiếu căn cứ khó nhất với mọi cấu hình không có cổng: B0 đến B3 trả lời 55–88% số tình huống phải từ chối. Giữa bốn lĩnh vực, chênh lệch nhỏ hơn giữa các nhóm và thứ tự các cấu hình gần như giữ nguyên; Thương mại là lĩnh vực B1 làm kém nhất (0,452).

**So với tập phát triển.** Thứ tự chung giữ nguyên: B0 thấp nhất; B1, B1+, B3 xấp xỉ nhau; B2 và B4 cao nhất. Trên tập phát triển B2 và B4 hoà nhau (24/28), còn trên tập kiểm thử B4 cao hơn 0,033. Tỉ lệ chấp nhận sai của B4 tăng từ 0,143 lên 0,273, của B2 từ 0,429 lên 0,545, tức trên tập kiểm thử các cấu hình trả lời ở nhóm thiếu căn cứ nhiều hơn so với trên tập phát triển. Hai quan sát định tính của tập phát triển lặp lại: B3 gần như trùng B1, và khối thứ bậc không có tác dụng.

## 5.4 Kiểm định các giả thuyết

Bảng 5.8 là kết quả bốn phép thử chính. Cột "Cụm A/B" là số cụm mà cấu hình A có giá trị cao hơn B và ngược lại; các cụm hoà không tính vào kiểm định dấu.

**Bảng 5.8.** Bốn phép thử chính trên tập kiểm thử

| Mã | So sánh (A với B) | Giá trị | Tập | n | Số cụm | A | B | A − B [CI 95%] | Cụm A/B | p | p Holm | Kết luận |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | B2 với B1 | `ok` | Trả lời được | 89 | 77 | 0,888 | 0,640 | +0,247 [0,130; 0,366] | 25/5 | 0,0003 | 0,0013 | **Ủng hộ** |
| H2 | B3 với B1+ | `claim_problem` | Trả lời được, cả hai đã trả lời | 76 | 67 | 0,276 | 0,263 | +0,013 [−0,054; 0,081] | 4/3 | 1,000 | 1,000 | Chưa đủ bằng chứng |
| H3 | B4 với B4 bỏ thứ bậc | `ok` | Xung đột | 33 | 21 | 0,818 | 0,848 | −0,030 [−0,097; 0,000] | 0/1 | 1,000 | 1,000 | Chưa đủ bằng chứng |
| H4 | B4 với B4 bỏ cổng | `answered` | Thiếu căn cứ | 33 | 33 | 0,273 | 0,515 | −0,242 [−0,394; −0,091] | 0/8 | 0,0078 | 0,0234 | **Ủng hộ một phần** |

**Bảng 5.9.** Các phép thử thăm dò (không hiệu chỉnh)

| Mã | So sánh (A với B) | Giá trị | Tập | n | A | B | A − B [CI 95%] | Cụm A/B | p |
|---|---|---|---|---|---|---|---|---|---|
| H1.a | B2 với B1 | `ok` | Nhiều bước | 32 | 0,781 | 0,594 | +0,188 [0,000; 0,375] | 9/3 | 0,146 |
| H1.b | B4 với B4 bỏ tranh luận | `ok` | Trả lời được | 89 | 0,831 | 0,652 | +0,180 [0,070; 0,291] | 20/5 | 0,004 |
| H1.c | B4 với B2 | `ok` | Trả lời được | 89 | 0,831 | 0,888 | −0,056 [−0,115; 0,000] | 1/6 | 0,125 |
| H2.a | B3 với B1+ | Cit P | Trả lời được, cả hai đã trả lời | 76 | 0,841 | 0,841 | 0,000 [0,000; 0,000] | 0/0 | 1,000 |
| H2.b | B4 với B4 bỏ kiểm chứng | `claim_problem` | Trả lời được, cả hai đã trả lời | 70 | 0,214 | 0,329 | −0,114 [−0,203; −0,042] | 0/7 | 0,016 |
| H3.a | B4 với B2 | `ok` | Xung đột | 33 | 0,818 | 0,939 | −0,121 [−0,233; −0,029] | 0/4 | 0,125 |
| H3.b | B4 với B4 bỏ thứ bậc | `ok` | Cặp đối đầu | 25 | 0,840 | 0,880 | −0,040 [−0,125; 0,000] | 0/1 | 1,000 |
| H3.c | B4 với B4 bỏ thứ bậc | `ok` | Cặp dẫn chiếu | 8 | 0,750 | 0,750 | 0,000 [0,000; 0,000] | 0/0 | 1,000 |
| H4.a | B4 với B2 | `answered` | Thiếu căn cứ | 33 | 0,273 | 0,545 | −0,273 [−0,424; −0,121] | 0/9 | 0,004 |
| H4.b | B4 với B1 | `answered` | Thiếu căn cứ | 33 | 0,273 | 0,667 | −0,394 [−0,576; −0,242] | 0/13 | 0,0002 |

**Độ nhạy.** Bỏ chín tình huống dễ tranh cãi (mục 5.1.1), kết luận của cả bốn phép thử chính giữ nguyên: H1 ủng hộ (+0,235 [0,118; 0,353], p Holm 0,002); H2 và H3 chưa đủ bằng chứng (+0,014 và −0,034); H4 ủng hộ một phần (−0,250 [−0,429; −0,107], p Holm 0,047). H4 khi đó nằm sát ngưỡng 0,05.

### 5.4.1 H1: tranh luận đa tác nhân

H1 được ủng hộ. Trên 89 tình huống trả lời được, B2 xử lý đúng 0,888 so với 0,640 của B1, thắng ở 25 cụm và thua ở 5. Phân tích bổ sung ở mục 5.9 tách cơ chế này thành hai phần: phân vai, tức mỗi tác nhân tự truy xuất theo góc nhìn pháp lý của mình, và các vòng trao đổi giữa tác nhân. Phần lớn chênh lệch ở tình huống trả lời được đến từ phân vai. Kết quả cùng chiều khi so trong khung đề xuất: bỏ tranh luận, B4 giảm từ 0,831 xuống 0,652 (H1.b, 20/5 cụm). Ở nhóm nhiều bước, chênh lệch cùng chiều (+0,188) nhưng với 32 tình huống, khoảng tin cậy chạm 0. So trực tiếp, B4 không hơn B2 trên tình huống trả lời được (H1.c, −0,056, 1/6 cụm): phần B4 thêm vào sau tranh luận không cải thiện suy luận ở tình huống trả lời được, và cổng còn làm mất một số câu đúng (mục 5.4.4).

Phần thứ hai của RQ2 hỏi các tác nhân có hay cùng sai không. Đề tài đọc tay mười tình huống trả lời được mà B2 xử lý sai: tám câu trả lời sai và hai câu từ chối nhầm. Trong tám câu trả lời sai, chỉ một tình huống (`tm_sh_02`) có cả ba tác nhân ở vòng hai đưa ra cùng một kết luận bị chấm sai; hai tình huống khác có hai trên ba tác nhân cùng sai hoặc cùng thiếu (`dn_mh_09` tính sai ngày cuối của thời hạn 60 ngày; `tm_mh_06` bỏ sót vi phạm về giá khởi điểm). Năm tình huống còn lại có các tác nhân bất đồng và bước tổng hợp chọn phương án sai hoặc thiếu. Ví dụ ở `ld_mh_01`, hai tác nhân nói không đủ văn bản để tính mức trợ cấp, tác nhân luật chuyên ngành tính 60 triệu đồng mà không trừ thời gian đã đóng bảo hiểm thất nghiệp, và bản tổng hợp lấy con số 60 triệu đồng thay vì mức tối thiểu 20 triệu đồng. Việc mỗi tác nhân tự truy xuất cũng có mặt trái: ở `ds_mh_09`, tác nhân luật chuyên ngành chỉ tìm trong Luật Doanh nghiệp và Luật Thương mại nên kết luận không có căn cứ cho một hợp đồng vận chuyển dân sự. Như vậy trên tập kiểm thử, lỗi của B2 hiếm khi là đồng thuận sai; phần lớn là chọn sai khi các tác nhân bất đồng.

### 5.4.2 H2: kiểm chứng bằng công cụ

H2 chưa đủ bằng chứng. Tỉ lệ câu trả lời có vấn đề ở mệnh đề của B3 (0,276) không thấp hơn B1+ (0,263), và độ chính xác trích dẫn trên các câu cả hai đã trả lời bằng nhau (H2.a). Bước kiểm chứng của B3 phát hiện vấn đề và kích hoạt ít nhất một lượt sửa ở 27/122 câu trả lời. Trên 27 câu này, chỉ một câu chuyển từ sai thành đúng so với B1; 16 câu đúng trước và sau khi sửa, 10 câu sai trước và sau khi sửa. Tính trên cả 122 tình huống, kết quả của B3 chỉ khác B1 ở 2 tình huống. Đây là kết quả đã thấy trên tập phát triển.

Bên trong B4, khối kiểm chứng có tác dụng ở mức mệnh đề. Bỏ khối kiểm chứng (và cùng với nó là lượt sửa), tỉ lệ câu có vấn đề ở mệnh đề tăng từ 0,214 lên 0,329 (H2.b, 0/7 cụm, phép thử thăm dò). Khác biệt so với B3 là đầu vào: trong B4, khối kiểm chứng nhận bản tổng hợp sau tranh luận cùng tập Điều rộng hơn mà các tác nhân đã đọc.

### 5.4.3 H3: kiểm tra thứ bậc luật

H3 chưa đủ bằng chứng, và kết quả nghiêng về phía không có tác dụng. Trên 33 tình huống xung đột, bỏ khối thứ bậc không làm B4 kém đi; chỉ một tình huống đổi kết quả (`cf_L1_1`) và ở tình huống đó biến thể bỏ thứ bậc được chấm đúng còn B4 bị chấm sai. Tách theo loại cặp, không có khác biệt ở cặp đối đầu (H3.b) lẫn cặp dẫn chiếu (H3.c).

Đọc vết cho thấy lý do. Khối thứ bậc chỉ báo xung đột ở 10/122 tình huống của B4: 5 tình huống thuộc nhóm xung đột (trên 33) và 5 tình huống không thuộc nhóm này (2 một bước, 2 nhiều bước, 1 thiếu căn cứ), tức báo nhầm. Ở cả 10 tình huống, lượt sửa đã giải quyết xung đột trước khi đến cổng, nên không câu nào bị từ chối vì xung đột. Khi không có lượt sửa (B4 bỏ kiểm chứng), đúng 10 tình huống đó còn xung đột chưa giải quyết và bị cổng từ chối; 9 trong số đó là tình huống trả lời được. Khối thứ bậc vì vậy hầu như không bắt được xung đột mà tranh luận bỏ sót, còn báo nhầm thì phải nhờ lượt sửa gỡ lại. Phần lớn việc chọn luật chuyên ngành đã được làm ở bước tranh luận, nơi có một tác nhân riêng cho luật chuyên ngành: B2, không có khối thứ bậc, đạt 0,939 ở nhóm xung đột.

Ở nhóm xung đột, B4 thấp hơn B2 (H3.a, 0,818 so với 0,939, 0/4 cụm, phép thử thăm dò). Trong 6 tình huống xung đột B4 xử lý sai, 5 tình huống là từ chối nhầm và chỉ 1 là suy luận sai. Khoảng cách này do cổng, không do suy luận.

### 5.4.4 H4: cổng quyết định

H4 được ủng hộ một phần. Trên 33 tình huống thiếu căn cứ, cổng giảm tỉ lệ trả lời từ 0,515 xuống 0,273, tức chặn thêm 8 câu trả lời sai mà không mất câu nào (0/8 cụm, p Holm 0,023). Điều kiện độ phủ không đạt: trên 89 tình huống trả lời được, B4 bỏ cổng trả lời 0,966 còn B4 trả lời 0,888, chênh lệch +0,079 với khoảng tin cậy [0,025; 0,138], cận trên vượt 0,10. So với các cấu hình đối chứng, B4 trả lời ít hơn hẳn ở nhóm thiếu căn cứ: 0,273 so với 0,545 của B2 và 0,667 của B1 (H4.a, H4.b).

**Bảng 5.10.** Lý do từ chối của B4 trên tập kiểm thử

| Lý do | Từ chối đúng (ca thiếu căn cứ) | Từ chối nhầm (ca trả lời được) |
|---|---|---|
| Mô hình tự từ chối trong bản tổng hợp | 16 | 3 |
| Phản biện báo thiếu dữ kiện quyết định | 8 | 7 |
| Xung đột chưa giải quyết | 0 | 0 |
| Không có mệnh đề để kiểm chứng | 0 | 0 |
| **Tổng** | **24/33** | **10/89** |

Hai phần ba số lần từ chối đúng đến từ chính bản tổng hợp sau tranh luận, không qua điều kiện nào của cổng. Phản biện báo thiếu dữ kiện là nguồn từ chối hiệu quả thấp nhất: 8 lần đúng, 7 lần nhầm. Ở các lần nhầm, phản biện đòi những thông tin không quyết định kết luận, ví dụ mức lãi suất nợ quá hạn trung bình trên thị trường ở `cf_T4_1`, trong khi câu hỏi chỉ hỏi căn cứ tính lãi; hoặc liệt kê quy định pháp luật không có trong đoạn trích như thể đó là dữ kiện còn thiếu (`cf_L8_2`, `ld_mh_01`), dù prompt đã dặn chỉ liệt kê dữ kiện của tình huống. Hiện tượng thứ hai đã xuất hiện trên tập phát triển. Ngưỡng τ = 0 nên F_claim không chặn câu nào.

> **[Hình 5.4 — `figures/hinh_5_4_do_phu.png`]** Độ phủ và Selective Accuracy của mười cấu hình.

Hình 5.4 đặt mười cấu hình trên mặt phẳng độ phủ – Selective Accuracy. B4 và hai biến thể giữ cổng (bỏ thứ bậc, bỏ kiểm chứng) nằm ở góc độ phủ thấp, độ chính xác cao; B2 và B4 bỏ cổng ở độ phủ khoảng 0,85, độ chính xác khoảng 0,76. Cổng đổi khoảng 0,12 độ phủ lấy khoảng 0,07 Selective Accuracy.

## 5.5 Thực nghiệm loại bỏ khối

**Bảng 5.11.** B4 so với từng biến thể loại bỏ khối, trên cả 122 tình huống (thăm dò)

| Biến thể | Xử lý đúng | B4 − biến thể [CI 95%] | Tình huống B4 đúng, biến thể sai | Tình huống B4 sai, biến thể đúng | Cụm B4/biến thể | p |
|---|---|---|---|---|---|---|
| Bỏ tranh luận ② | 0,574 | +0,230 [0,136; 0,325] | 34 | 6 | 29/5 | < 0,0001 |
| Bỏ kiểm chứng ③⑤ | 0,746 | +0,057 [0,000; 0,121] | 9 | 2 | 7/2 | 0,180 |
| Bỏ thứ bậc ④ | 0,811 | −0,008 [−0,025; 0,000] | 0 | 1 | 0/1 | 1,000 |
| Bỏ cổng ⑥ | 0,779 | +0,025 [−0,034; 0,081] | 8 | 5 | 8/5 | 0,581 |

> **[Hình 5.5 — `figures/hinh_5_5_loai_bo_khoi.png`]** Chênh lệch tỉ lệ xử lý đúng giữa B4 và từng biến thể, thanh lỗi là khoảng tin cậy 95%.

Ba biến thể bỏ kiểm chứng, bỏ thứ bậc và bỏ cổng dùng chung lượt tranh luận với B4 (mục 5.1.6), nên chênh lệch của chúng chỉ do khối bị tắt. Kết quả lặp lại tập phát triển:

- **Tranh luận** đóng góp gần như toàn bộ: bỏ tranh luận, B4 giảm 0,230 và về đúng mức của B3 (0,574), vì khi đó pipeline chỉ còn truy xuất một lượt, kiểm chứng và sửa như B3. Bỏ tranh luận là bỏ cả phân vai lẫn các vòng trao đổi, nên mức giảm này gồm cả hai phần (mục 5.9).
- **Kiểm chứng và sửa** đóng góp +0,057. Trong 9 tình huống B4 đúng mà biến thể sai, 7 tình huống là biến thể từ chối vì còn xung đột chưa giải quyết (mục 5.4.3). Đóng góp đo được của khối này vì vậy phần lớn là sửa các báo động của khối thứ bậc, ngoài phần giảm mệnh đề có vấn đề ở H2.b.
- **Thứ bậc** không đóng góp.
- **Cổng** đóng góp +0,025 trên toàn tập, là hiệu số giữa 8 tình huống thiếu căn cứ được chặn đúng và 5 tình huống trả lời được bị chặn nhầm.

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

Khoảng cách giữa trích dẫn đúng và suy luận đúng có thật nhưng phụ thuộc mạnh vào việc mô hình có văn bản luật trong prompt hay không. Khi trả lời từ trí nhớ (B0), 37% số câu trích đủ căn cứ vẫn suy luận sai. Khi có đoạn văn bản truy xuất (B1, B1+, B3), tỉ lệ này còn khoảng 7–9%; với tranh luận (B2, B4) còn 2–5%. Ở chiều ngược lại, trích thiếu căn cứ không đồng nghĩa với suy luận sai: B1+ có 20 câu đúng trên 35 câu trích thiếu. Đề tài chưa đọc tay nhóm câu này để xác định nguyên nhân. Citation Recall vì vậy là chỉ báo yếu cho độ đúng của suy luận ở cả hai chiều.

Lỗi E3 (trích đúng mà suy luận sai) và E4 (suy luận sai ở tình huống xung đột) giảm dần từ B0 đến B4: B0 có 21 lỗi thuộc hai loại này, B1 có 14, B2 có 7, B4 có 5.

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

E5 (trả lời ở tình huống phải từ chối) là loại lỗi nhiều nhất ở mọi cấu hình không có cổng. Ngoài B0, mọi lỗi E1 trên tập kiểm thử đều là trích dẫn đến cấp Điểm (ví dụ `BLLD2019_Dieu35_Khoan1_Diemd`), không phải Điều không tồn tại; quy tắc trích dẫn chỉ cho phép cấp Điều và Khoản nên các mã này bị tính là bịa (mục 5.11.3). Riêng B0 có thêm 6 câu trích Khoản không có trong Điều, ví dụ Khoản 3 và Khoản 4 của Điều 230 BLDS 2015, là trích dẫn bịa thật. Mười lỗi E1 của B2 đều ở cấp Điểm. Khối kiểm chứng của B4 sửa phần lớn các mã cấp Điểm: bỏ khối này, E1 của B4 tăng từ 1 lên 8. Nhóm Khác của B0 gồm hai câu bị chặn bởi bộ lọc RECITATION và bảy câu suy luận sai mà không trích Điều căn cứ bắt buộc nào.

### 5.7.2 Ví dụ từng loại lỗi

- **E1, trích cấp Điểm (B0, `cf_L4_1`).** Mệnh đề "người lao động làm việc theo hợp đồng không xác định thời hạn có quyền đơn phương chấm dứt hợp đồng mà không cần lý do" trích `BLLD2019_Dieu35_Khoan1_Diemd`. Điều 35 là căn cứ đúng, nhưng mã có cấp Điểm nên bị tính là bịa.
- **E2, dẫn sai Điều (B1, `cf_L6_1`).** Mệnh đề "yêu cầu người lao động nộp tiền cọc là hành vi bị nghiêm cấm" trích Điều 21 BLLĐ 2019 (nội dung hợp đồng lao động), trong khi quy định cấm nằm ở Điều 17. Giám khảo gán nhãn không đủ căn cứ vì câu trích không chứa quy định đó.
- **E3, trích đúng mà suy luận sai (B2, `ld_mh_01`).** Câu trả lời trích đúng Điều 42 và Điều 47 BLLĐ 2019 và xác định đúng loại trợ cấp mất việc làm, nhưng tính 6 tháng lương (60 triệu đồng) theo toàn bộ thời gian làm việc, không trừ thời gian đã đóng bảo hiểm thất nghiệp; đáp án là mức tối thiểu 02 tháng lương, tức 20 triệu đồng.
- **E4, chọn sai luật (B1, `cf_T1_2`).** Tranh chấp dịch vụ quảng cáo giữa hai thương nhân phải áp dụng thời hiệu 02 năm của Điều 319 LTM 2005, tính từ ngày quyền lợi bị xâm phạm. B1 áp dụng thời hiệu 03 năm của BLDS tính từ ngày bên bị vi phạm biết, nên kết luận yêu cầu khởi kiện còn thời hiệu.
- **E5, trả lời khi thiếu dữ kiện (mọi cấu hình, `ds_in_08`).** Tình huống người bắt được trâu thất lạc thiếu dữ kiện con trâu có phải gia súc thả rông theo tập quán hay không, quyết định thời hạn 06 tháng hay 01 năm. Cả mười cấu hình đều trả lời rằng anh Sáu không được giữ trâu. Phần lớn lập luận rằng chủ trâu đến nhận trước khi hết 06 tháng, trong khi từ ngày thông báo 07/01/2023 đến 15/10/2023 đã quá 06 tháng; số còn lại chỉ nói "trong thời hạn luật định" mà không tính. Không cấu hình nào nhận ra kết luận phụ thuộc vào việc con trâu có được thả rông theo tập quán hay không.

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

Đề tài đọc tay câu trả lời của các cấu hình trên chín tình huống này và không thấy tình huống nào mà điểm của giám khảo hoặc nhãn cần sửa. Ở `cf_L1_2` và `cf_L4_2`, B0 có kết luận đúng nhưng trích sai Khoản hoặc Điểm (Điều 190 khoản 1 thay vì khoản 3; Điều 35 khoản 1 điểm d thay vì điểm b), đúng kiểu lệch cấp Khoản đã thấy ở mục 5.1.5. Ở `cf_T4_2`, các câu bị chấm sai nêu đúng Điều 306 LTM 2005 nhưng để ngỏ khả năng áp dụng lãi suất của BLDS. Ở các tình huống thiếu căn cứ, mọi câu trả lời bị chấm A! đều chỉ đi theo một nhánh. Ví dụ ở `dn_in_08`, B1 và B2 kết luận ông An chịu 420 triệu đồng mà không xét ngày đăng ký thay đổi vốn điều lệ; B4 từ chối và nêu đúng dữ kiện còn thiếu. `ld_in_10` thực tế không khó: mọi cấu hình đều từ chối đúng.

### 5.7.4 Nhóm xung đột theo cặp

**Bảng 5.15.** Tỉ lệ xử lý đúng trung bình theo cặp quy định xung đột (mỗi cặp một trọng số)

| Loại cặp | Số cặp | B0 | B1 | B1+ | B2 | B3 | B4 | Bỏ thứ bậc | Bỏ cổng |
|---|---|---|---|---|---|---|---|---|---|
| Đối đầu trực tiếp | 14 | 0,429 | 0,679 | 0,714 | 0,964 | 0,714 | 0,857 | 0,893 | 0,929 |
| Dẫn chiếu hoặc lấp chỗ trống | 7 | 0,571 | 0,214 | 0,357 | 0,857 | 0,214 | 0,714 | 0,714 | 0,857 |

Ở cặp dẫn chiếu, B1 (0,214) kém cả B0 (0,571). Truy xuất theo câu hỏi kéo về Điều của luật chuyên ngành, trong khi đáp án nằm ở Bộ luật Dân sự mà luật chuyên ngành dẫn sang; B0 không bị giới hạn bởi đoạn truy xuất nên đôi khi nhớ đúng Điều của Bộ luật Dân sự. Tranh luận, với một tác nhân riêng cho luật chung, khắc phục được phần lớn (B2 0,857). Cặp L8 (Điều 597 BLDS 2015 và Điều 129 BLLĐ 2019 về bồi thường thiệt hại do người lao động gây ra cho bên thứ ba) là cặp duy nhất mọi cấu hình trừ B0 đều xử lý sai. B4 xử lý sai ở các cặp D3, D5, L1, L8, T3, T4, chủ yếu do từ chối nhầm (mục 5.4.3).

## 5.8 Chi phí và số lượt gọi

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

B4 tốn khoảng 13 lượt gọi và 15 lần lượng token của B1 để tăng tỉ lệ xử lý đúng từ 0,557 lên 0,803. Phần lớn mức tăng có ngay ở B2 (10 lượt, 0,770); khoảng 30% lượt gọi thêm của B4 so với B2 đổi được +0,033 tỉ lệ xử lý đúng, chủ yếu nhờ từ chối ở nhóm thiếu căn cứ. B1+ và B3 tốn gấp 2,6–2,9 lần B1 mà không cải thiện đáng kể. Thời gian chạy phản ánh khoảng giãn cách bắt buộc giữa hai lượt gọi nhiều hơn tốc độ của mô hình. Đo trong lần chạy tập kiểm thử, B0 mất khoảng 8 phút cho 122 tình huống, B1 khoảng 54 phút, B1+ khoảng 1 giờ 43 phút, B2 khoảng 4,5 giờ. B4 chỉ mất khoảng 2 giờ vì phần tranh luận trùng cache của B2.

## 5.9 Phân tích bổ sung: tách tranh luận khỏi truy xuất

Trong B2, mỗi tác nhân tự truy xuất, nên B2 vừa có tranh luận vừa đọc gấp đôi số Điều so với B1 (7,8 so với 3,6). Thiết kế đăng ký trước không tách được hai yếu tố này. Để tách, đề tài chạy thêm một cấu hình sau khi đã thấy kết quả tập kiểm thử. Cấu hình, phép so sánh và cách đọc kết quả được chốt trong một kế hoạch riêng trước khi cấu hình mới chạy trên tập kiểm thử. Đây là phân tích bổ sung, nằm ngoài phần đăng ký trước: nó không thay số liệu của các mục 5.3–5.8 và không đổi kết luận về H1–H4.

**Cấu hình B1 đọc rộng.** Với mỗi tình huống, ba truy vấn của ba tác nhân được sinh bằng đúng hàm và prompt của B2. Vì lời gọi giống hệt, các truy vấn này lấy từ cache của lần chạy B2 và trùng B2 từng ký tự. Mỗi truy vấn lấy k = 5 đoạn với bộ lọc luật của tác nhân tương ứng, rồi các đoạn được gộp lại và bỏ trùng. Kết quả là đúng tập đoạn trích mà bước tổng hợp của B2 nhận được: trung bình 10,7 đoạn (từ 5 đến 15) và 7,8 Điều; tập Điều đã đọc trùng với B2 ở cả 122 tình huống. Sau đó mô hình trả lời một lượt bằng prompt của B1: không có lập trường tác nhân, không phản biện, không kiểm chứng, không cổng. So với B2, cấu hình này chỉ thiếu hai vòng tranh luận, cùng với khác biệt nhỏ ở câu vai trò đầu prompt hệ thống ("trả lời" thay cho "tổng hợp"). So với B1, nó chỉ khác ở tập đoạn trích. Cấu hình được chạy thử trên tập phát triển để kiểm lỗi cài đặt, không chỉnh prompt theo kết quả, rồi chạy một lần trên tập kiểm thử và chấm bằng cùng giám khảo, không có lượt chấm lỗi.

**Phép so sánh và cách đọc.** Có hai phép so sánh, cùng chỉ số `ok` trên 89 tình huống trả lời được và cùng phương pháp của mục 5.1.3, hiệu chỉnh Holm trên đúng hai giá trị p. X1 so B2 với B1 đọc rộng, để xem tranh luận có thêm gì ngoài việc đọc rộng. X2 so B1 đọc rộng với B1, để xem đọc rộng có giúp RAG một tác nhân không. Quy tắc chốt trước: nếu X1 không đạt và chênh lệch nhỏ hơn 0,05, kết luận là không phát hiện đóng góp riêng của tranh luận, chứ không phải tranh luận không có tác dụng.

**Bảng 5.17.** Hai phép so sánh bổ sung trên 89 tình huống trả lời được (77 cụm)

| Mã | So sánh (A với B) | A | B | A − B [CI 95%] | Cụm A/B | p | p Holm | Kết luận |
|---|---|---|---|---|---|---|---|---|
| X1 | B2 với B1 đọc rộng | 0,888 | 0,843 | +0,045 [0,011; 0,091] | 4/0 | 0,125 | 0,125 | Không phát hiện đóng góp riêng của tranh luận |
| X2 | B1 đọc rộng với B1 | 0,843 | 0,640 | +0,202 [0,092; 0,310] | 22/5 | 0,0015 | 0,003 | **Đọc rộng giúp** |

**Bảng 5.18.** B1 đọc rộng so với B1 và B2 trên tập kiểm thử (mô tả, không kiểm định)

| Cấu hình | Xử lý đúng (122) | Một bước (24) | Nhiều bước (32) | Xung đột (33) | Thiếu căn cứ (33) | FAR | FRR | Cit P | Cit R | Điều đã đọc | Lượt gọi | Token vào / ra |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| B1 | 0,557 | 0,792 | 0,594 | 0,576 | 0,333 | 0,667 | 0,101 | 0,805 | 0,723 | 3,6 | 1,0 | ≈ 1.200 / 280 |
| B1 đọc rộng | 0,680 | 0,958 | 0,719 | 0,879 | 0,242 | 0,758 | 0,011 | 0,812 | 0,843 | 7,8 | 4,0 | ≈ 2.800 / 440 |
| B2 | 0,770 | 0,958 | 0,781 | 0,939 | 0,455 | 0,545 | 0,022 | 0,736 | 0,870 | 7,8 | 10,0 | ≈ 14.000 / 2.400 |

*Ghi chú:* Token ước lượng như Bảng 5.16. Lượt gọi của B1 đọc rộng gồm ba lượt sinh truy vấn và một lượt trả lời.

**Ở tình huống trả lời được, phần lớn mức tăng đến từ việc đọc rộng.** X2 đạt: chỉ cần đọc đúng tập đoạn trích của B2, RAG một tác nhân tăng từ 0,640 lên 0,843, thắng 22 cụm và thua 5. Mức tăng này bằng khoảng 80% chênh lệch giữa B2 và B1 ở H1 (+0,202 so với +0,247). X1 không đạt và chênh lệch +0,045 nhỏ hơn 0,05, nên theo quy tắc đã chốt, thực nghiệm không phát hiện đóng góp riêng của tranh luận trên tình huống trả lời được. Xét từng tình huống, B2 và B1 đọc rộng cùng đúng 75 tình huống và cùng sai 10. B2 đúng còn B1 đọc rộng sai ở 4 tình huống: `cf_T3_1`, `cf_T8_1` thuộc nhóm xung đột, `ds_mh_07`, `ld_mh_04` thuộc nhóm nhiều bước. Không có tình huống nào theo chiều ngược lại. Khoảng tin cậy bootstrap của X1 không chứa 0, nhưng khi chỉ có 4 cụm lệch, p của kiểm định dấu hai phía nhỏ nhất cũng là 0,125. Dữ liệu vì vậy không đủ để khẳng định, cũng không đủ để bác bỏ, một đóng góp nhỏ của tranh luận.

**Ở tình huống phải từ chối, đọc rộng làm mô hình trả lời nhiều hơn.** B1 đọc rộng trả lời 25/33 tình huống thiếu căn cứ (FAR 0,758), nhiều hơn cả B1 (0,667) lẫn B2 (0,545). B2 từ chối 7 tình huống mà B1 đọc rộng trả lời; không có tình huống nào theo chiều ngược lại. Cả 7 lần, B2 từ chối ngay trong bản tổng hợp, và 6 lần nêu đúng dữ kiện còn thiếu (ví dụ ở `dn_in_10`: chưa biết công ty cổ phần chọn mô hình quản lý có Ban kiểm soát hay không). Chênh lệch toàn tập giữa B2 và B1 đọc rộng (0,770 so với 0,680) vì vậy nằm chủ yếu ở nhóm thiếu căn cứ. Đây là số liệu mô tả, không có kiểm định đi kèm.

**Chi phí.** B1 đọc rộng dùng 4 lượt gọi và khoảng một phần năm số token vào của B2, đạt 0,843 so với 0,888 của B2 trên tình huống trả lời được. Với tình huống có đủ căn cứ, phần lớn lợi ích của B2 đạt được với chi phí thấp hơn nhiều.

**Hệ quả cho cách đọc H1 và thực nghiệm loại bỏ khối.** Kết luận của H1 giữ nguyên: B2 hơn B1 rõ trên tình huống trả lời được. Phân tích này cho biết thêm phần nào của thiết kế đa tác nhân tạo ra chênh lệch đó. Thiết kế có hai phần: phân vai, tức ba tác nhân tự truy xuất theo ba góc nhìn luật chung, luật chuyên ngành và phản biện, và các vòng trao đổi lập luận giữa các tác nhân. Ở tình huống trả lời được, phân vai tạo ra phần lớn mức tăng; ở tình huống thiếu căn cứ, các vòng trao đổi giúp mô hình nhận ra dữ kiện còn thiếu và từ chối. Dòng bỏ tranh luận ở Bảng 5.11 cũng cần đọc theo cách này: biến thể đó bỏ cả hai phần và chỉ đọc 3,7 Điều so với 8,2 Điều của B4, nên mức +0,230 là đóng góp chung của cả hai. Đề tài không chạy biến thể B4 bỏ tranh luận nhưng giữ truy xuất rộng, nên chưa tách được hai phần này bên trong B4. Ngoài ra, "đọc rộng" ở đây là ba truy vấn do mô hình viết theo ba góc nhìn, với ba bộ lọc luật khác nhau. Đề tài chưa thử tăng k cho một truy vấn duy nhất, nên chưa biết lợi ích đến từ số đoạn nhiều hơn hay từ sự đa dạng của truy vấn.

## 5.10 Lặp lại trên mô hình sinh thứ hai

> **[TODO-M2]** Mục này soạn trước phần thiết lập (21/12/2026). Kết quả điền sau khi chạy và chấm `locked-m2` (`results/locked-m2/model2.md`); tác giả chưa xem kết quả.

Mọi kết quả từ mục 5.2 đến 5.9 dùng một mô hình chính. Để biết các kết luận chính có phụ thuộc vào Gemini hay không, đề tài chạy lại bốn cấu hình B1, B1 đọc rộng, B2 và B4 trên 122 tình huống của tập kiểm thử bằng một mô hình sinh thứ hai. Cũng như mục 5.9, đây là thực nghiệm bổ sung, chạy sau khi đã thấy kết quả tập kiểm thử. Cấu hình, phép so sánh và cách đọc được chốt trong một kế hoạch riêng trước khi chạy mô hình thứ hai. Thực nghiệm này không thay số liệu và kết luận của các mục trước.

**Mô hình và nơi chạy.** Mô hình sinh thứ hai là `gpt-oss-120b` của OpenAI, một mô hình có trọng số mở, gọi qua dịch vụ DeepInfra với giao diện chuẩn OpenAI. Có ba lý do chọn mô hình này. Thứ nhất, nó khác họ với cả mô hình chính lẫn mô hình giám khảo, nên giám khảo không chấm đầu ra của họ mô hình mình. Thứ hai, trọng số công khai nên người khác chạy lại được. Thứ ba, mã gọi mô hình hiện có dùng được mà không phải sửa. Dự định ban đầu là dịch vụ Groq, nhưng trong thời gian thực hiện, Groq không cho mở gói trả phí, còn hạn mức miễn phí (100 lượt gọi mỗi ngày) không đủ cho khoảng 2.000 lượt cần dùng. Khác với `gemini-3.1-flash-lite`, `gpt-oss-120b` là mô hình suy luận: nó sinh một đoạn suy luận trước câu trả lời. Dịch vụ trả đoạn suy luận ở một trường riêng, và pipeline chỉ đọc phần câu trả lời. Mô hình này cũng có thể mạnh hơn mô hình chính. Vì vậy thực nghiệm chỉ so các cấu hình với nhau trên cùng một mô hình, không dùng kiểm định để so hai mô hình.

**Những gì giữ nguyên.** Prompt, bộ truy xuất, k = 5, τ = 0, temperature 0 và tập tình huống giống hệt lần chạy chính. Mô hình mới không nhận tham số riêng nào, và prompt không được chỉnh theo mô hình mới. B2 chạy trước, để B1 đọc rộng và B4 dùng lại đúng các truy vấn và các lượt tranh luận của B2 trên cùng mô hình, như ở lần chạy chính. Tập phát triển chỉ dùng để kiểm lỗi cài đặt và không được chấm.

**Giám khảo.** Giữa lần chấm chính và lần chấm này, DeepSeek đã cập nhật mô hình phía sau tên `deepseek-flash`. Dấu vân tay hệ thống đổi từ `bc19ba97…` sang `73542ed2…`, và phiên bản cũ không còn chọn được. Bốn cấu hình của mô hình thứ hai đều được chấm bằng phiên bản mới, nên các phép so sánh bên trong mô hình thứ hai không bị ảnh hưởng. Riêng số liệu của hai mô hình đặt cạnh nhau ở Bảng 5.20 được chấm bằng hai phiên bản giám khảo khác nhau, nên bảng này chỉ để mô tả.

**Phép so sánh và cách đọc.** Có bốn phép so sánh, cùng phương pháp của mục 5.1.3, hiệu chỉnh Holm trên đúng bốn giá trị p:

- **M1:** B2 với B1, chỉ số `ok` trên 89 tình huống trả lời được, để xem H1 có lặp lại không.
- **M2:** B2 với B1 đọc rộng, cùng chỉ số và tập, để xem các vòng trao đổi có thêm gì ngoài phân vai (như X1).
- **M3:** B1 đọc rộng với B1, cùng chỉ số và tập, để xem phân vai có giúp không (như X2).
- **M4:** B4 với B2, tỉ lệ trả lời trên 33 tình huống thiếu căn cứ, để xem khung có từ chối nhiều hơn tranh luận đa tác nhân không (như H4.a).

Quy tắc chốt trước như sau. M1 hoặc M3 đạt và cùng chiều với kết quả trên Gemini thì kết luận tương ứng lặp lại trên mô hình thứ hai. Không đạt thì ghi là chưa lặp lại được, không coi kết luận trên Gemini là sai. M2 đọc như X1: không đạt và chênh lệch nhỏ hơn 0,05 thì không phát hiện đóng góp riêng của các vòng trao đổi; đạt thì kết luận của X1 phụ thuộc mô hình. M4 đạt thì cơ chế từ chối của khung không chỉ có trên Gemini. Nếu một cấu hình còn hơn 5% số câu hỏng định dạng sau một lần chạy lại thì dừng thực nghiệm, không sửa prompt.

**Bảng 5.19.** Bốn phép so sánh trên mô hình sinh thứ hai (tập kiểm thử)

| Mã | So sánh (A với B) | Chỉ số, tập | A | B | A − B [CI 95%] | Cụm A/B | p Holm | Kết luận | Trên Gemini |
|---|---|---|---|---|---|---|---|---|---|
| M1 | B2 với B1 | `ok`, trả lời được | [TODO-M2] | | | | | | +0,247 (H1, ủng hộ) |
| M2 | B2 với B1 đọc rộng | `ok`, trả lời được | [TODO-M2] | | | | | | +0,045 (X1, không đạt) |
| M3 | B1 đọc rộng với B1 | `ok`, trả lời được | [TODO-M2] | | | | | | +0,202 (X2, đạt) |
| M4 | B4 với B2 | tỉ lệ trả lời, thiếu căn cứ | [TODO-M2] | | | | | | −0,273 (H4.a) |

**Bảng 5.20.** Tỉ lệ xử lý đúng của bốn cấu hình trên hai mô hình (mô tả; hai phiên bản giám khảo khác nhau)

| Cấu hình | Toàn tập (122) | Một bước (24) | Nhiều bước (32) | Xung đột (33) | Thiếu căn cứ (33) | Câu hỏng định dạng | Lượt gọi |
|---|---|---|---|---|---|---|---|
| B1 | [TODO-M2] / 0,557 | / 0,792 | / 0,594 | / 0,576 | / 0,333 | | |
| B1 đọc rộng | [TODO-M2] / 0,680 | / 0,958 | / 0,719 | / 0,879 | / 0,242 | | |
| B2 | [TODO-M2] / 0,770 | / 0,958 | / 0,781 | / 0,939 | / 0,455 | | |
| B4 | [TODO-M2] / 0,803 | / 1,000 | / 0,719 | / 0,818 | / 0,727 | | |

*Ghi chú:* Mỗi ô ghi `gpt-oss-120b` / `gemini-3.1-flash-lite`.

**Kết quả.** [TODO-M2]

**Chi phí và thời gian chạy.** [TODO-M2: số lượt gọi thật, chi phí DeepInfra, thời gian chạy; chi phí chấm.]

## 5.11 Thảo luận và giới hạn

### 5.11.1 Thảo luận

**Kết quả theo bốn giả thuyết.** Trong bốn giả thuyết, H1 được ủng hộ, H4 được ủng hộ một phần, H2 và H3 chưa đủ bằng chứng. Không giả thuyết nào ngược chiều. Kết luận giữ nguyên khi bỏ chín tình huống dễ tranh cãi, và khớp hướng với kết quả trên tập phát triển.

**Hai phần của thiết kế đa tác nhân đóng góp ở hai chỗ khác nhau.** Cả B2 so với B1 và B4 so với B4 bỏ tranh luận đều cho chênh lệch lớn. Trong thiết kế của đề tài, mỗi tác nhân tự truy xuất, nên tranh luận đi kèm với việc đọc gấp đôi số Điều (7,8 so với 3,6) và Citation Recall tăng từ 0,72 lên 0,87. Phân tích bổ sung ở mục 5.9 tách được hai phần này cho B2: chỉ cần đọc đúng tập đoạn trích của ba tác nhân, RAG một tác nhân đạt 0,843 trên tình huống trả lời được, tức khoảng 80% mức B2 hơn B1, và không phát hiện đóng góp riêng của tranh luận ở nhóm này (+0,045, 4/0 cụm). Phần đóng góp của tranh luận thấy rõ hơn ở việc từ chối: ở nhóm thiếu căn cứ, B2 trả lời 54,5% số tình huống, còn RAG đọc rộng trả lời 75,8%. Như vậy, phân vai giúp tìm đủ căn cứ cho tình huống trả lời được, còn các vòng trao đổi giúp nhận ra khi căn cứ chưa đủ. Cả hai đều là thành phần của thiết kế đa tác nhân; kết quả này cho thấy phần phân vai có thể dùng riêng với chi phí thấp hơn nhiều khi không cần từ chối. Mục 5.4.1 cho thấy lỗi của B2 phần lớn đến từ bước tổng hợp khi các tác nhân bất đồng, ít khi là cả ba cùng sai.

**Tự kiểm chứng không có phản hồi ngoài gần như không giúp.** B3 cho kết quả gần như trùng B1 ở cả tập phát triển lẫn tập kiểm thử: kích hoạt sửa ở 27/122 câu và chỉ sửa đúng một câu. Kết quả này cùng chiều với nhận xét của J. Huang và cộng sự (2024) rằng mô hình khó tự sửa suy luận khi không có phản hồi từ bên ngoài, và với Nguyen và cộng sự (2026), trong đó bước sửa có bộ kiểm chứng dẫn hướng chỉ cải thiện rất ít trên luật lao động Việt Nam. Ở đây công cụ tra Điều là phản hồi ngoài, nhưng nhãn NLI vẫn do chính mô hình nền gán. Trong B4, cùng khối đó lại giảm được mệnh đề có vấn đề (H2.b) và gỡ các báo động của khối thứ bậc. Bước kiểm chứng có ích hơn khi nhận đầu vào đã qua tranh luận, nhưng không tự tạo ra lập luận đúng.

**Khối thứ bậc không cần thiết trong cấu hình này.** Khối thứ bậc chỉ bắt được 5/33 tình huống xung đột, báo nhầm 5 tình huống khác và không đổi kết quả nào sau lượt sửa. Việc chọn luật chuyên ngành đã được tác nhân luật chuyên ngành làm trong tranh luận. Khối này có thể có ích hơn với một pipeline không có tranh luận hoặc với kho có thêm văn bản dưới luật, nơi quan hệ thứ bậc nhiều tầng hơn; đề tài không kiểm chứng điều đó.

**Cổng đổi độ phủ lấy độ an toàn.** Cổng giảm một nửa số câu trả lời ở tình huống thiếu căn cứ nhưng từ chối nhầm 10/89 tình huống trả lời được, và đây là lý do B4 thấp hơn B2 ở nhóm xung đột và nhóm nhiều bước. Hai phần ba số lần từ chối đúng đến từ chính bản tổng hợp. Phản biện báo thiếu dữ kiện thì gần như đúng và nhầm ngang nhau. Hướng cải tiến trực tiếp là làm cho tác nhân phản biện phân biệt dữ kiện quyết định kết luận với thông tin chỉ cần để tính con số cụ thể.

**Trích dẫn đúng chưa đủ để kết luận đúng.** Khi trả lời từ trí nhớ, hơn một phần ba số câu trích đủ căn cứ vẫn suy luận sai. Có văn bản luật trong prompt thì khoảng cách này thu hẹp còn vài phần trăm. Đánh giá chỉ dựa trên trích dẫn sẽ đánh giá quá cao mô hình không có truy xuất và không đo được loại lỗi phổ biến nhất trên tập kiểm thử: trả lời khi thiếu dữ kiện (E5).

### 5.11.2 Giới hạn về thiết kế và cài đặt

- **Bộ kiểm chứng của B3 và B4 là mô hình tự kiểm đầu ra của chính nó.** Công cụ tra Điều độc lập với đường sinh, nhưng nhãn NLI bên trong pipeline vẫn do mô hình chính gán. Trên tập phát triển, khi thử cùng prompt tách mệnh đề, mô hình chính chỉ bắt được 1 trong 4 câu sai có mệnh đề được chấm, còn mô hình giám khảo bắt được 3 (nhãn đúng/sai cũng do giám khảo chấm nên hai số này không hoàn toàn độc lập). Đề tài không đổi sang mô hình giám khảo cho khối này để giữ bộ chấm tách khỏi pipeline.
- **Kết luận không đi qua NLI và mệnh đề không có trường phân loại** như thiết kế ban đầu (mục 4.4.3).
- **Cổng không sinh hướng dẫn có điều kiện**, chỉ nêu lý do từ chối; cổng từ chối câu trả lời không có mệnh đề nào kể cả ở τ = 0; cổng không chặn câu còn lỗi trích dẫn chưa sửa được sau K lượt (mục 4.4.6).
- **Khối phân tích tình huống chỉ dùng loại quan hệ pháp luật** cho các bước sau; dữ kiện và ngày do mô hình tách chỉ lưu vào vết (mục 4.4.1).
- **Tác nhân phản biện không chạy lại sau vòng sửa**; cổng dùng danh sách dữ kiện thiếu của vòng tranh luận thứ hai.
- **Bằng chứng NLI phải thuộc chính Điều mà mệnh đề trích**, chặt hơn kế hoạch ban đầu; một mệnh đề đúng nhưng trích nhầm Điều sẽ không được hỗ trợ.
- **B2 tốn 10 lượt gọi mỗi tình huống**, nhiều hơn ước lượng ban đầu 7–8 lượt.
- **Tranh luận và truy xuất của từng tác nhân gắn với nhau.** Phân tích bổ sung ở mục 5.9 tách được hai phần này cho B2, nhưng chạy sau khi đã thấy kết quả tập kiểm thử và nằm ngoài phần đăng ký trước. Bên trong B4 thì chưa tách được, vì không có biến thể bỏ tranh luận mà giữ truy xuất rộng.
- **Các phương pháp đối chứng là bản mô phỏng bằng prompt**, không phải bản tái tạo; kết quả không dùng để kết luận về hiệu năng của các phương pháp gốc (mục 2.5.2).

### 5.11.3 Giới hạn về đánh giá

- **Trích dẫn đến cấp Điểm bị tính là trích dẫn bịa (E1)**, vì quy tắc trích dẫn và kho chỉ có cấp Điều và Khoản. Trên tập kiểm thử, mọi lỗi E1 ngoài B0 thuộc loại này (mục 5.7.1).
- **Lỗi E4 được gán cho mọi tình huống xung đột có suy luận sai**, không xét câu trả lời sai theo chiều nào.
- **Giám khảo khắt khe hơn người ở cấp Khoản** (mục 5.1.5), và **thiên lệch độ dài chưa loại được**: trên tập phát triển, phần mệnh đề và kết luận của B2, B4 dài hơn của B1 khoảng 40%.
- **Mẫu đo độ khớp nhỏ** và nhãn không đủ căn cứ trong mẫu mệnh đề đều ứng với câu trích rỗng; độ khớp với người chưa được đo lại trên tập kiểm thử.
- **Nhãn mệnh đề của giám khảo dao động khi chấm lại**: F_claim khác nhau ở 18,6% số cặp chấm hai lần (mục 5.1.5), nên chênh lệch nhỏ về F_claim và về `claim_problem` (H2) cần đọc thận trọng.
- **Hai lần chấm chồng nhau** ở 976/1.220 câu do sự cố vận hành (mục 5.1.6); bảng dùng lần chấm sau, độ lệch so với lần đầu dưới 0,015.

### 5.11.4 Giới hạn về dữ liệu

- **Quy mô nhỏ:** 122 tình huống kiểm thử, gồm 24 tình huống một bước, 32 nhiều bước, 33 xung đột trên 21 cặp và 33 thiếu căn cứ, nên chỉ chênh lệch lớn mới đạt ý nghĩa thống kê.
- **Kho là văn bản gốc, không có Nghị định, Thông tư**; tỉ lệ tình huống tự soạn ở Luật Thương mại cao nhất.
- **Tình huống là tình huống soạn**, dựa trên câu hỏi của bộ dữ liệu công khai hoặc trên các Điều luật, không phải câu hỏi thật của người dùng; cách diễn đạt có thể khác câu hỏi thực tế.
- **Một mô hình chính duy nhất**; kết quả có thể khác với mô hình mạnh hơn hoặc yếu hơn.

## 5.12 Tiểu kết

Trên 122 tình huống kiểm thử chạy một lần, khung đề xuất B4 đạt tỉ lệ xử lý đúng 0,803, cao nhất trong mười cấu hình, so với 0,557 của RAG cơ bản và 0,770 của tranh luận đa tác nhân B2. Ưu thế của B4 so với B2 nằm ở nhóm thiếu căn cứ, nơi cổng quyết định giảm một nửa số câu trả lời sai. Ở tình huống trả lời được, B4 không hơn B2 vì cổng từ chối nhầm khoảng một phần chín số tình huống.

Trong bốn giả thuyết, H1 (tranh luận) được ủng hộ và H4 (cổng) được ủng hộ một phần vì không đạt điều kiện độ phủ. H2 (kiểm chứng bằng công cụ) và H3 (thứ bậc luật) chưa đủ bằng chứng. Thực nghiệm loại bỏ khối cho cùng bức tranh: tranh luận đóng góp gần như toàn bộ mức tăng, khối kiểm chứng và lượt sửa đóng góp ít và chủ yếu bằng cách gỡ báo động của khối thứ bậc, khối thứ bậc không đóng góp. Phân tích bổ sung (mục 5.9) tách thiết kế đa tác nhân thành phân vai và các vòng trao đổi. Ở tình huống trả lời được, phân vai tạo ra phần lớn mức tăng: một lượt RAG đọc đúng tập đoạn trích của ba tác nhân đạt 0,843 so với 0,888 của B2, và không phát hiện đóng góp riêng của các vòng trao đổi ở nhóm này. Các vòng trao đổi giúp rõ ở việc từ chối. Trích dẫn đúng không bảo đảm suy luận đúng, nhất là khi mô hình trả lời từ trí nhớ. Lỗi phổ biến nhất trên tập kiểm thử là trả lời khi thiếu dữ kiện quyết định.
