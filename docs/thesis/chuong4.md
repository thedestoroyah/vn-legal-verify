# CHƯƠNG 4. PHÂN TÍCH VÀ THIẾT KẾ KHUNG

Chương này trình bày thiết kế của khung tự kiểm chứng đa tác nhân (cấu hình B4) và của năm cấu hình đối chứng chạy trên cùng hạ tầng. Mục 4.1 nêu các yêu cầu và nguyên tắc giữ cho phép so sánh công bằng. Mục 4.2 mô tả kiến trúc tổng thể và phần kế thừa từ dự án công nghệ thông tin. Mục 4.3 và 4.4 lần lượt mô tả các cấu hình đối chứng và sáu khối của B4. Mục 4.5 trình bày bộ chấm điểm, mục 4.6 trình bày cơ chế tái lập kết quả. Bộ dữ liệu kiểm thử, cách chia tập và phương pháp thống kê được trình bày ở Chương 5.

## 4.1 Yêu cầu và nguyên tắc thiết kế

### 4.1.1 Yêu cầu đối với khung

Câu hỏi nghiên cứu của đề tài đòi hỏi so sánh nhiều phương pháp tự kiểm chứng trên cùng một bài toán. Từ đó khung phải đáp ứng năm yêu cầu sau.

1. Sáu cấu hình (B0, B1, B1+, B2, B3, B4) chạy trên cùng mô hình ngôn ngữ, cùng kho văn bản và cùng bộ chấm. Mô hình chính là `gemini-3.1-flash-lite` với temperature 0, cố định cho mọi cấu hình. Nếu đổi mô hình thì phải chạy lại toàn bộ, không trộn kết quả của hai mô hình.
2. B4 được cài đặt đủ sáu khối: phân tích tình huống, tranh luận, kiểm chứng, kiểm thứ bậc luật, sửa và cổng quyết định. Mỗi khối tắt được độc lập để làm thực nghiệm loại bỏ (ablation).
3. Mọi con số báo cáo đều tái lập được từ cache và nhật ký chạy.
4. Bộ chấm tách khỏi các khối kiểm chứng bên trong pipeline, và độ tin cậy của nó được đo đối chiếu với người chấm.
5. Không prompt, quy tắc cứng hay dữ liệu nào trong B4 được viết dựa trên nội dung tập khoá.

Các phương pháp Self-RAG, CRAG, CRITIC và tranh luận đa tác nhân được mô phỏng bằng prompt trên cùng mô hình, không cài lại mã gốc và không tinh chỉnh mô hình (xem mục 2.x). Đề tài cũng không xây giao diện hay API cho người dùng cuối, vì phần đó đã thuộc dự án công nghệ thông tin.

### 4.1.2 Nguyên tắc so sánh công bằng

Một cấu hình phức tạp có thể thắng chỉ vì được đọc nhiều văn bản hơn hoặc được bộ chấm ưu ái. Để tránh điều đó, mọi cấu hình tuân theo các ràng buộc chung dưới đây.

- **Cùng prompt nền.** Mọi lượt sinh câu trả lời dùng chung một bảng mã văn bản, cùng quy tắc trích dẫn và cùng câu cho phép từ chối khi thiếu căn cứ. Các cấu hình có truy xuất thêm đúng một câu yêu cầu chỉ dựa vào đoạn trích được cung cấp. Prompt không chứa ví dụ nào lấy từ bộ dữ liệu kiểm thử.
- **Cùng định dạng đầu ra** (mục 4.2.3), nên bộ chấm đọc mọi cấu hình theo một cách.
- **Cùng số đoạn mỗi lượt truy xuất,** k = 5. B2 và B4 truy xuất nhiều lượt hơn vì đó là một phần của phương pháp. Bù lại, mỗi câu trả lời ghi lại số Điều khác nhau đã được đưa vào prompt, để người đọc đánh giá được phần lợi thế do đọc nhiều hơn.
- **Tầng truy xuất đo trên lượt đầu tiên** bằng truy vấn chuẩn (câu hỏi nối các dữ kiện). Lượt này giống hệt nhau ở mọi cấu hình có truy xuất, nên Tầng 1 không phụ thuộc vào cách từng cấu hình viết truy vấn.
- **Không lọc trích dẫn trước khi chấm.** Mọi cấu hình đi qua cùng một bộ trích xuất mã trích dẫn và cùng bộ chấm. Bản demo trước đó của đề tài từng lọc trích dẫn riêng cho cấu hình đề xuất, khiến độ chính xác trích dẫn đạt 100% chỉ do cách đo. Thiết kế này loại bỏ lỗi đó.

## 4.2 Kiến trúc tổng thể

### 4.2.1 Phần kế thừa từ dự án công nghệ thông tin

Khung được xây trên hạ tầng của dự án công nghệ thông tin cùng đề tài gốc (Phạm Huỳnh Quốc Đạt & Hoàng Sinh Hùng, 2026), hoàn thành tháng 11/2026 và được thành viên còn lại đồng ý cho kế thừa. Khoá luận dùng lại ba thành phần sau và không sửa mã nguồn của dự án đó.

- **Kho văn bản.** Kho gồm năm văn bản đã tách đến cấp Khoản: Bộ luật Dân sự 2015 (689 Điều), Luật Thương mại 2005 (324 Điều), Bộ luật Lao động 2019 (220 Điều), Luật Doanh nghiệp 2020 (218 Điều) và Bộ luật Lao động 2012 (242 Điều, hết hiệu lực từ 01/01/2021). Tổng cộng 1.693 Điều, 4.853 đoạn. Mỗi văn bản có số hiệu, ngày hiệu lực, ngày hết hiệu lực và lĩnh vực. Kho là bản gốc, chưa hợp nhất các lần sửa đổi, và không có Nghị định hay Thông tư.
- **Bộ truy xuất lai.** Hai danh sách kết quả của BM25 và của mô hình nhúng BGE-M3 được gộp bằng phương pháp RRF, rồi một mô hình cross-encoder sắp xếp lại các đoạn đứng đầu. Chỉ những văn bản còn hiệu lực vào ngày xảy ra sự việc mới được đưa vào kết quả. Cơ sở lý thuyết và đánh giá của bộ truy xuất đã được trình bày trong báo cáo dự án công nghệ thông tin, nên khoá luận không trình bày lại.
- **Client gọi mô hình.** Client theo chuẩn OpenAI có cache trên đĩa, giãn cách giữa các lượt gọi và tự thử lại khi gặp lỗi giới hạn tần suất.

Khoá luận gọi các thành phần này qua một module cầu nối. Toàn bộ phần mới của khoá luận nằm trong một kho mã riêng (`vn-legal-verify`): các cấu hình B1+ đến B4, các khối kiểm chứng, bộ chấm bốn tầng, công cụ quản lý bộ dữ liệu và phần phân tích thống kê.

### 4.2.2 Các thành phần của khung

Hình 4.1 thể hiện luồng dữ liệu từ tình huống kiểm thử đến bảng kết quả.

> **[Hình 4.1 — vẽ sau]** Kiến trúc tổng thể. Từ trái sang phải: bộ dữ liệu kiểm thử (tập dev, tập khoá đã đóng băng) → bộ chạy (chọn một trong mười cấu hình) → pipeline của cấu hình, dùng chung kho văn bản, bộ truy xuất và client mô hình chính → file câu trả lời kèm vết → bộ chấm (giám khảo DeepSeek, kho văn bản) → file điểm từng câu → bảng tổng hợp và kiểm định thống kê. Đánh dấu phần kế thừa từ dự án công nghệ thông tin bằng màu khác.

Khung gồm năm nhóm thành phần:

1. **Bộ dữ liệu kiểm thử** gồm 150 tình huống ở dạng JSON Lines, kèm công cụ kiểm tra lược đồ, chia tập và đóng băng tập khoá bằng mã băm (Chương 5).
2. **Mười pipeline**: sáu cấu hình chính và bốn biến thể ablation của B4. Mọi pipeline cùng một giao diện: nhận một tình huống, trả về một câu trả lời theo định dạng chung. Các cấu hình B4 và ablation là cùng một lớp với cờ bật/tắt từng khối, nên khác biệt giữa chúng chỉ nằm ở khối bị tắt.
3. **Các khối kiểm chứng dùng chung**: kiểm trích dẫn, NLI có câu trích, kiểm thứ bậc luật và vòng sửa. B3 và B4 dùng chung đúng một cài đặt của vòng kiểm chứng – sửa.
4. **Bộ chấm** gồm phần chấm bằng mã và phần chấm bằng mô hình giám khảo (mục 4.5).
5. **Phần phân tích** gồm các kiểm định đã đăng ký trước khi chạy tập khoá, bảng và biểu đồ cho Chương 5.

### 4.2.3 Định dạng đầu ra chung

Mọi cấu hình trả về cùng một cấu trúc JSON gồm bốn trường:

- `claims`: danh sách mệnh đề, mỗi mệnh đề có nội dung và danh sách mã trích dẫn;
- `conclusion`: kết luận cho câu hỏi;
- `abstain`: cờ từ chối;
- `abstain_reason`: lý do từ chối.

Mã trích dẫn có dạng `<MÃ_LUẬT>_Dieu<số>` hoặc `<MÃ_LUẬT>_Dieu<số>_Khoan<số>`, ví dụ `BLDS2015_Dieu468_Khoan1`, và phải nằm trong ngoặc vuông. Viết "Điều 468 Bộ luật Dân sự" trong văn xuôi không được tính là trích dẫn. Quy tắc này giúp bộ chấm trích xuất trích dẫn bằng mã, không cần mô hình, và giống nhau cho mọi cấu hình. Mặt trái là trích dẫn đến cấp Điểm (ví dụ `..._Khoan2_Diemc`) không có trong kho nên bị tính là trích dẫn bịa. Giới hạn này được thảo luận ở Chương 5.

Trước khi chấm, câu trả lời được chuyển thành văn bản: mỗi mệnh đề một dòng kèm mã trích dẫn, tiếp theo là dòng kết luận. Nếu cấu hình từ chối thì có thêm một dòng đầu nêu lý do. Bộ chấm chỉ đọc văn bản này. Vì vậy cấu hình nào cũng được chấm trên đúng những gì nó trả lời, không chấm trên vết nội bộ.

## 4.3 Các cấu hình đối chứng

Bảng 4.1 tóm tắt các khối có trong từng cấu hình và số lượt gọi mô hình trung bình mỗi tình huống, đo trên tập dev (28 tình huống, có tính cả lượt trúng cache).

**Bảng 4.1.** Các cấu hình thực nghiệm

| Cấu hình | Phương pháp mô phỏng | Truy xuất | Tự phản tỉnh | Tranh luận ② | Kiểm chứng và sửa ③⑤ | Thứ bậc ④ | Cổng ⑥ | Lượt gọi/tình huống |
|---|---|---|---|---|---|---|---|---|
| B0 | Trả lời trực tiếp | | | | | | | 1,0 |
| B1 | RAG cơ bản | ✓ | | | | | | 1,0 |
| B1+ | Self-RAG, CRAG | ✓ | ✓ | | | | | 3,0 |
| B2 | Tranh luận đa tác nhân (Du et al.) | ✓ | | ✓ | | | | 10,0 |
| B3 | CRITIC | ✓ | | | ✓ | | | 1,9 |
| B4 | Khung đề xuất | ✓ | | ✓ | ✓ | ✓ | ✓ | 13,0 |

### 4.3.1 Cấu hình B0 và B1

B0 gửi một lượt duy nhất gồm câu hỏi, dữ kiện và ngày xảy ra sự việc, không kèm văn bản luật. Mô hình trả lời bằng hiểu biết có sẵn. B0 cho biết mức ảo giác khi không có truy xuất.

B1 truy xuất k = 5 đoạn bằng truy vấn chuẩn, đưa các đoạn vào prompt rồi sinh câu trả lời trong một lượt. Prompt của B1 giống B0, chỉ khác câu yêu cầu dựa vào đoạn trích. B1 là mốc so sánh chính, vì mọi cấu hình còn lại đều thêm một cơ chế kiểm chứng lên trên luồng RAG này.

### 4.3.2 Cấu hình B1+: tự phản tỉnh nội tại

B1+ đại diện cho nhóm phương pháp để mô hình tự đánh giá đầu ra mà không dùng công cụ ngoài, tiêu biểu là Self-RAG và CRAG. Pipeline có ba bước.

1. Sinh bản nháp giống hệt B1.
2. Gửi lại bản nháp cùng các đoạn trích để mô hình tự chấm ba điểm: đoạn trích nào không liên quan, mệnh đề nào không được đoạn trích hỗ trợ, và có nên từ chối không.
3. Nếu bước 2 báo bất kỳ vấn đề nào, mô hình viết lại câu trả lời. Đoạn trích bị đánh giá là không liên quan được bỏ khỏi ngữ cảnh, và nhận xét tự rà soát được đưa vào prompt. Nếu không có vấn đề, bản nháp được giữ nguyên.

Self-RAG gốc dùng các token phản tỉnh do mô hình được huấn luyện riêng sinh ra. CRAG dùng một bộ đánh giá truy xuất riêng và có thể tìm thêm trên web. B1+ chỉ giữ ý tưởng chung là để mô hình tự chấm ngữ cảnh và đầu ra của chính nó. Khoảng cách này đã được nêu ở mục 2.x. Cấu hình B1+ được thêm vào để kiểm định H2: kiểm chứng bằng công cụ có tốt hơn tự phản tỉnh nội tại không.

### 4.3.3 Cấu hình B2: tranh luận đa tác nhân

B2 dùng nguyên động cơ tranh luận của B4 (mục 4.4.2) nhưng không có các khối sau đó. Cấu hình này mô phỏng phương pháp tranh luận đa tác nhân của Du et al., với hai điều chỉnh cho miền pháp lý: mỗi tác nhân có một vai riêng, và mỗi tác nhân tự truy xuất. Mỗi tình huống tốn 10 lượt gọi: 3 lượt viết truy vấn, 3 tác nhân × 2 vòng, và 1 lượt tổng hợp. B2 dùng để kiểm định H1: tranh luận có giảm lỗi suy luận so với RAG cơ bản không.

### 4.3.4 Cấu hình B3: kiểm chứng bằng công cụ

B3 mô phỏng CRITIC: mô hình dùng công cụ bên ngoài để kiểm đầu ra rồi tự sửa. Bản nháp của B3 sinh giống hệt B1. Sau đó bản nháp đi qua vòng kiểm chứng – sửa (khối ③ và ⑤ của B4, mục 4.4.3 và 4.4.5), với công cụ là kho văn bản tra theo mã. Tối đa có K = 2 lượt sửa. B3 không có tranh luận, kiểm thứ bậc hay cổng quyết định. Vì B3 và B4 dùng chung một cài đặt kiểm chứng, khác biệt giữa B3 và các ablation của B4 chỉ đến từ các khối còn lại.

Trên tập dev, B3 trung bình chỉ tốn 1,9 lượt gọi. Lý do là phần lớn bản nháp không bị bộ kiểm chứng báo lỗi nên dừng ngay sau lượt kiểm đầu tiên. Hiện tượng này được phân tích ở Chương 5.

## 4.4 Khung đề xuất B4

Hình 4.2 thể hiện luồng xử lý của B4 qua sáu khối. Khung được thiết kế để nhắm vào ba dạng lỗi mà RAG cơ bản thường bỏ sót: trích dẫn đúng Điều nhưng suy luận sai, áp dụng luật chung khi luật chuyên ngành có quy định riêng, và trả lời khi tình huống thiếu dữ kiện quyết định.

> **[Hình 4.2 — vẽ sau]** Luồng xử lý của B4. ① Phân tích tình huống → ② Tranh luận: ba tác nhân (luật chung, luật chuyên ngành, phản biện), mỗi tác nhân tự viết truy vấn và truy xuất, hai vòng, rồi tác nhân tổng hợp → bản nháp → ③ Kiểm chứng hai tầng (mã trích dẫn bằng code; NLI có câu trích bằng mô hình) và ④ Kiểm thứ bậc luật → nếu có lỗi: ⑤ Sửa, quay lại ③ (tối đa 2 lần) → ⑥ Cổng quyết định → Trả lời hoặc Từ chối kèm lý do. Đánh dấu hai đầu vào của cổng: F_claim từ ③, số xung đột chưa giải quyết từ ④, dữ kiện còn thiếu từ tác nhân phản biện ở ②.

### 4.4.1 Khối ①: phân tích tình huống

Một lượt gọi mô hình tách từ tình huống ba thông tin: danh sách dữ kiện, loại quan hệ pháp luật (dân sự, thương mại, lao động hoặc doanh nghiệp) và ngày xảy ra sự việc. Kết quả được kiểm kiểu dữ liệu. Trường nào sai kiểu hoặc loại quan hệ không thuộc bốn loại trên thì nhận giá trị rỗng.

Trong bản cài đặt, các bước sau chỉ dùng loại quan hệ pháp luật. Loại quan hệ quyết định luật chuyên ngành mà tác nhân luật chuyên ngành tra cứu (②) và luật chuyên ngành được đem ra đối chiếu ở khối thứ bậc (④). Dữ kiện và ngày do mô hình tách chỉ được ghi vào vết. Truy xuất và kiểm hiệu lực dùng ngày ghi trong tình huống, giống mọi cấu hình khác. Lựa chọn này tránh để B4 hưởng lợi hoặc chịu thiệt chỉ vì mô hình đọc sai ngày.

### 4.4.2 Khối ②: tranh luận đa tác nhân

Khối ② gồm ba tác nhân với ba góc nhìn khác nhau:

- **Tác nhân luật chung** nhìn tình huống từ Bộ luật Dân sự và chỉ truy xuất trong Bộ luật Dân sự.
- **Tác nhân luật chuyên ngành** nhìn từ luật chuyên ngành. Nếu khối ① xác định được quan hệ thương mại, lao động hoặc doanh nghiệp, tác nhân này chỉ truy xuất trong đúng luật tương ứng. Nếu không, nó truy xuất trong cả ba luật chuyên ngành.
- **Tác nhân phản biện** không bị giới hạn văn bản. Nhiệm vụ của nó là tìm quy định có thể làm đổi kết luận (ngoại lệ, điều kiện áp dụng) và liệt kê dữ kiện quyết định mà đề bài chưa cung cấp.

Mỗi tác nhân tự viết một truy vấn theo góc nhìn của mình và truy xuất k = 5 đoạn. Với hai tác nhân bị giới hạn văn bản, bộ truy xuất lấy 50 đoạn rồi lọc theo văn bản, giữ 5 đoạn đầu, để sau khi lọc vẫn đủ k đoạn. Ba tác nhân vì vậy có ngữ cảnh khác nhau. Thiết kế này nhằm giảm hiện tượng đồng thuận sai: khi mọi tác nhân đọc chung một ngữ cảnh, một đoạn trích gây hiểu nhầm sẽ kéo cả nhóm về cùng một kết luận sai. Bản demo trước của đề tài đã ghi nhận hiện tượng này.

Tranh luận diễn ra hai vòng. Ở vòng 1, mỗi tác nhân đọc ngữ cảnh của mình và đề bài, rồi đưa ra lập trường dạng JSON. Ở vòng 2, mỗi tác nhân đọc thêm lập trường vòng 1 của chính nó và của hai tác nhân kia, rồi giữ hoặc sửa lập trường. Cuối cùng, tác nhân tổng hợp nhận hợp của mọi đoạn trích đã truy xuất, đề bài và lập trường mới nhất của ba tác nhân, rồi viết bản nháp theo định dạng chung.

Danh sách dữ kiện còn thiếu (`missing_facts`) chỉ được lấy từ tác nhân phản biện, ưu tiên vòng 2. Nếu hai tác nhân kia tự thêm trường này thì nó bị bỏ khỏi lập trường trước khi đưa cho tác nhân khác đọc. Danh sách này không quay lại khối tổng hợp mà đi thẳng tới cổng quyết định (⑥). Prompt của tác nhân phản biện yêu cầu chỉ liệt kê dữ kiện quyết định kết luận. Nếu đoạn trích không có quy định cho vấn đề đang xét, đó là thiếu căn cứ pháp lý chứ không phải thiếu dữ kiện, và không được ghi vào danh sách này.

### 4.4.3 Khối ③: kiểm chứng hai tầng

Khối ③ kiểm bản nháp bằng kho văn bản, độc lập với đường sinh: toàn văn Điều được tra trực tiếp theo mã mà bản nháp trích, không dùng lại các đoạn đã truy xuất ở khối ②. Khối có hai tầng.

**Tầng trích dẫn** chạy hoàn toàn bằng mã, không gọi mô hình. Với mỗi mã trích dẫn của mỗi mệnh đề, khối kiểm hai điều: mã có tồn tại trong kho không, và văn bản chứa mã đó có hiệu lực tại ngày xảy ra sự việc không. Tầng này bắt được trích dẫn bịa và trích dẫn văn bản hết hiệu lực, chẳng hạn trích Bộ luật Lao động 2012 cho sự việc xảy ra năm 2022. Vì kho là văn bản gốc và ngày của các tình huống đều nằm trong khoảng hiệu lực, phần kiểm hiệu lực ít khi được kích hoạt. Tầng này chủ yếu bắt mã Điều, Khoản không tồn tại.

**Tầng mệnh đề** dùng mô hình chính làm bộ suy luận ngôn ngữ tự nhiên (NLI), một lượt cho cả bản nháp. Prompt gồm đề bài, toàn văn các Điều mà bản nháp trích (chỉ những Điều tồn tại và còn hiệu lực) và danh sách mệnh đề. Mô hình gán cho mỗi mệnh đề một trong ba nhãn: được hỗ trợ (*supported*), mâu thuẫn (*contradicted*), hoặc không đủ căn cứ (*not_enough*). Kèm theo nhãn, mô hình phải trích nguyên văn câu bằng chứng và ghi nguồn của câu, là một mã Điều hoặc phần dữ kiện của đề bài. Sau đó mã nguồn kiểm câu trích. Cả câu trích và văn bản nguồn được chuẩn hoá (dạng Unicode NFC, chữ thường, gộp khoảng trắng, bỏ dấu ngoặc kép và dấu câu ở hai đầu), rồi câu trích phải là một đoạn con của nguồn đã khai. Nếu nguồn là một Điều thì Điều đó phải thuộc chính các Điều mà mệnh đề này trích. Câu trích sai hoặc rỗng thì nhãn bị hạ xuống *not_enough*, bất kể mô hình gán nhãn gì.

Ràng buộc nguồn phải thuộc chính mệnh đề được đưa vào sau khi phát hiện một kẽ hở: một mệnh đề trích mã bịa vẫn có thể được "hỗ trợ" nhờ câu trích lấy từ Điều của mệnh đề khác. Ràng buộc này chặt hơn kế hoạch ban đầu. Ngưỡng độ dài tối thiểu của câu trích được chốt bằng 0 trên tập dev, vì mọi câu trích khác rỗng trên tập dev đều dài ít nhất 26 ký tự.

Đề tài chọn NLI bằng mô hình ngôn ngữ lớn thay cho mô hình NLI cục bộ vì hai lý do. Các mô hình NLI đa ngôn ngữ cỡ nhỏ xử lý văn bản luật tiếng Việt kém. Ngoài ra, chúng giới hạn 512 token, trong khi nhiều Điều luật dài hơn thế.

Kết quả của tầng mệnh đề cho chỉ số F_claim nội bộ, là tỉ lệ mệnh đề được hỗ trợ. Bản cài đặt có hai điểm khác với thiết kế ban đầu, cần nêu rõ:

- Mệnh đề không có trường phân loại (quy tắc, áp dụng dữ kiện, kết luận) như dự kiến.
- Trường kết luận không đi qua NLI. Khi thử đưa kết luận vào NLI trên 16 câu trả lời của B3 (6 sai, 10 đúng), số câu sai bắt thêm được không tăng, còn số câu đúng bị báo nhầm tăng.

Hạn chế chính của khối này là mô hình tự kiểm đầu ra của chính nó, và phần lớn mệnh đề được kiểm là câu chép lại nội dung luật, dễ được hỗ trợ. Chương 5 trình bày số liệu về hạn chế này.

### 4.4.4 Khối ④: kiểm thứ bậc luật

Khối ④ áp dụng nguyên tắc luật chuyên ngành được ưu tiên hơn luật chung (*lex specialis*). Căn cứ là Điều 4 Bộ luật Dân sự 2015 và Điều 4 Luật Thương mại 2005 (mục 3.x). Thứ bậc được xác định ở cấp văn bản: Bộ luật Dân sự là luật chung; Luật Thương mại, Luật Doanh nghiệp và Bộ luật Lao động là luật chuyên ngành của quan hệ tương ứng. Khối chạy theo các bước sau.

1. Nếu khối ① xác định quan hệ là dân sự, hoặc không xác định được, thì khối bỏ qua.
2. Mỗi mệnh đề có trích Bộ luật Dân sự là một ứng viên. Với mỗi ứng viên, khối truy xuất k = 5 đoạn trong đúng luật chuyên ngành của quan hệ. Truy vấn là câu hỏi nối với nội dung mệnh đề; nếu chỉ dùng nội dung mệnh đề, truy vấn thường không kéo được Điều chuyên ngành nào.
3. Một lượt gọi mô hình nhận đề bài và danh sách ứng viên. Mỗi ứng viên đi kèm các đoạn luật chuyên ngành của riêng nó. Mô hình xác định mệnh đề nào xung đột với Điều chuyên ngành nào và nêu lý do.
4. Mã nguồn lọc kết quả: một xung đột chỉ được giữ nếu Điều chuyên ngành tồn tại trong kho và nằm trong chính các đoạn đã hiển thị cho mệnh đề đó.

B4 không dùng bảng cặp xung đột viết tay, vì nhóm tình huống xung đột trong bộ dữ liệu được dựng từ các cặp như vậy. Dùng bảng đó trong B4 sẽ làm rò rỉ đáp án. Mỗi xung đột tìm được trở thành một lỗi đưa vào vòng sửa, kèm toàn văn Điều chuyên ngành.

Khối ④ xét cả hai chiều xung đột ở mức tình huống. Trong bộ dữ liệu, có tình huống luật chuyên ngành có quy định riêng nên phải áp dụng luật chuyên ngành, và có tình huống luật chuyên ngành không quy định nên vẫn áp dụng Bộ luật Dân sự. Tuy vậy khối chỉ phát hiện một chiều: mệnh đề dựa vào luật chung trong khi luật chuyên ngành có quy định riêng. B4 không có cơ chế riêng cho chiều ngược lại (áp dụng luật chuyên ngành ở chỗ nó không quy định).

### 4.4.5 Khối ⑤: sửa

Nếu khối ③ hoặc ④ báo bất kỳ lỗi nào (mã trích dẫn lỗi, mệnh đề chưa được hỗ trợ, hoặc xung đột thứ bậc), khối ⑤ gửi cho mô hình các thông tin sau: đoạn trích, toàn văn các Điều liên quan (cả Điều chuyên ngành mà khối ④ tìm được), đề bài, bản nháp có đánh số mệnh đề, và danh sách lỗi cụ thể. Mỗi lỗi một dòng nêu số mệnh đề, mã trích dẫn và nhãn hoặc lý do. Nếu câu trích bị mã nguồn bác, dòng lỗi nói rõ đó là lỗi câu trích, tách khỏi nhãn do mô hình tự gán.

Bản sửa quay lại khối ③ và ④. Vòng lặp dừng khi bản nháp hết lỗi, khi đã sửa K = 2 lần, khi bản sửa chuyển sang từ chối, hoặc khi lượt sửa trả về JSON hỏng. Trường hợp cuối giữ nguyên bản trước đó. Prompt sửa dặn rằng nhãn *not_enough* nghĩa là chưa tìm thấy câu nguyên văn xác nhận mệnh đề. Khi đó mô hình nên viết lại mệnh đề cho khớp văn bản hoặc bỏ mệnh đề, chỉ từ chối khi thật sự thiếu căn cứ hay dữ kiện. Câu dặn này được thêm sau khi thấy trên tập dev rằng mô hình hay từ chối nhầm chỉ vì một mệnh đề trung gian chưa có câu trích.

### 4.4.6 Khối ⑥: cổng quyết định

Cổng quyết định là một hàm thuần, chỉ đọc bốn giá trị đã ghi trong vết: F_claim nội bộ của vòng kiểm chứng cuối, số xung đột thứ bậc còn lại, danh sách dữ kiện thiếu của tác nhân phản biện, và cờ từ chối của chính mô hình. B4 từ chối nếu có ít nhất một trong các điều kiện sau:

- mô hình tự từ chối (lý do của mô hình được giữ nguyên);
- câu trả lời không có mệnh đề nào để kiểm chứng;
- F_claim nhỏ hơn ngưỡng τ;
- còn xung đột luật chung – luật chuyên ngành chưa được giải quyết sau vòng sửa;
- tác nhân phản biện còn chỉ ra dữ kiện quyết định bị thiếu.

Khi từ chối, lý do ghi lại đúng các điều kiện đã kích hoạt. Ngưỡng τ được chọn trên tập dev theo quy tắc chốt trước: lấy τ cho tỉ lệ xử lý đúng cao nhất (trả lời đúng ca trả lời được cộng từ chối ca phải từ chối, chia cho số tình huống), hoà thì lấy τ nhỏ hơn. Trên tập dev, mọi τ > 0 chỉ chặn thêm câu trả lời đúng mà không chặn câu sai nào, nên τ được chốt bằng 0. Hệ quả là trong thực nghiệm, cổng hoạt động nhờ ý kiến phản biện, xung đột chưa giải quyết và quy tắc không có mệnh đề, không nhờ ngưỡng F_claim. Đường cong độ phủ – độ chính xác theo τ được trình bày ở Chương 5.

Thiết kế ban đầu muốn cổng sinh thêm hướng dẫn có điều kiện ("nếu … thì …") khi từ chối. Bản cài đặt chỉ nêu lý do từ chối. Ngoài ra, cổng không chặn câu trả lời còn lỗi trích dẫn chưa sửa được sau K lượt; tác giả quyết định giữ nguyên điểm này và nêu trong phần giới hạn.

### 4.4.7 Các biến thể ablation

Để đo đóng góp của từng khối, B4 có bốn biến thể, mỗi biến thể tắt một nhóm khối (Bảng 4.2).

**Bảng 4.2.** Các biến thể ablation của B4

| Biến thể | Khối bị tắt | Thay thế | Lượt gọi/tình huống (dev) |
|---|---|---|---|
| `b4_no_debate` | ② | Bản nháp sinh như B1; không có danh sách dữ kiện thiếu | 2,9 |
| `b4_no_verify` | ③⑤ | Không kiểm chứng và không sửa; khối ④ vẫn chạy một lần trên bản nháp; F_claim không xác định nên ngưỡng τ không tác dụng | 11,2 |
| `b4_no_hierarchy` | ④ | Vòng sửa chỉ nhận lỗi từ khối ③ | 12,6 |
| `b4_no_gate` | ⑥ | Trả câu trả lời sau vòng sửa, trừ khi mô hình tự từ chối | 13,0 |

Các biến thể dùng chung cache với B4. Ví dụ, `b4_no_verify` và B4 có cùng lượt tranh luận, nên khác biệt giữa chúng chỉ đến từ khối bị tắt, không đến từ độ ngẫu nhiên của mô hình. Để giữ tính chất này, mười cấu hình phải chạy tuần tự. Sau khi chạy tập khoá, một lệnh kiểm tra xác nhận rằng vết tranh luận của các biến thể trùng với B4 ở mọi tình huống.

## 4.5 Bộ chấm điểm

### 4.5.1 Tách bộ chấm khỏi pipeline

Nếu bộ chấm dùng lại chính bộ kiểm chứng ③, B3 và B4 sẽ có lợi thế không công bằng: hai cấu hình này đã sửa câu trả lời cho đến khi bộ kiểm chứng hài lòng. Vì vậy bộ chấm được tách khỏi pipeline theo bốn cách.

- **Mô hình giám khảo khác họ với mô hình chính.** Đề tài dùng DeepSeek V4.1 Flash cho phần chấm NLI và chấm suy luận, để giảm thiên lệch khi mô hình tự chấm đầu ra của mình. Nhà cung cấp có thể đổi phiên bản phía sau cùng một tên mô hình. Vì vậy trước mỗi đợt chấm, bộ chấm gọi một lượt thử để lấy dấu vân tay hệ thống (*system fingerprint*) và ghi kèm mọi dòng điểm. Cache của giám khảo tách riêng theo phiên bản, để nhận xét của phiên bản cũ không lẫn sang phiên bản mới.
- **Prompt riêng.** Giám khảo dùng prompt riêng và không được biết câu trả lời do cấu hình nào sinh ra.
- **Tự tách mệnh đề.** Giám khảo tự tách mệnh đề từ văn bản câu trả lời, không dùng danh sách mệnh đề do pipeline khai.
- **Cùng quy tắc câu trích nguyên văn.** Giám khảo phải trích câu bằng chứng, và câu trích được kiểm bằng mã như ở khối ③.

Độ tin cậy của giám khảo được đo bằng cách so với người chấm trên một mẫu phân tầng từ tập dev: 50 cặp mệnh đề – Điều và 30 câu trả lời (Chương 5).

### 4.5.2 Bốn tầng chỉ số

Bảng 4.3 liệt kê các chỉ số theo bốn tầng. Tầng 1, Tầng 2 (trừ F_claim) và Tầng 4 tính hoàn toàn bằng mã. F_claim và Tầng 3 cần giám khảo.

**Bảng 4.3.** Các chỉ số đánh giá

| Tầng | Chỉ số | Cách tính |
|---|---|---|
| 1. Truy xuất | Recall@k, Precision@k | Theo Điều, trên lượt truy xuất đầu bằng truy vấn chuẩn; B0 không có tầng này |
| 2. Trích dẫn và căn cứ | Citation Precision, Citation Recall | Theo Điều, bằng mã. Precision tính trên căn cứ bắt buộc cộng các Điều được phép trích; Recall chỉ tính trên căn cứ bắt buộc |
| | F_claim | Tỉ lệ mệnh đề được giám khảo gán nhãn *supported* sau khi kiểm câu trích |
| 3. Suy luận | Độ chính xác suy luận | Giám khảo nhận kết luận chấp nhận được và toàn văn các Điều căn cứ, chấm đúng/sai và nêu lý do |
| 4. Từ chối | Coverage, FAR, FRR, Selective Accuracy | Coverage: tỉ lệ đã trả lời. FAR: tỉ lệ ca phải từ chối mà vẫn trả lời. FRR: tỉ lệ ca trả lời được mà lại từ chối. Selective Accuracy: tỉ lệ đúng trên các ca đã trả lời |

Ở một số tình huống xung đột, trích thêm Điều Bộ luật Dân sự bị gạt đi là hợp lý. Trường "Điều được phép trích" của tình huống ghi lại các Điều này. Chúng được tính là trích đúng khi tính Precision, nhưng không tính vào Recall và không bị coi là dẫn sai.

Giám khảo chỉ được gọi cho những câu đã trả lời ở ca trả lời được. Ca phải từ chối mà vẫn trả lời được đo bằng FAR và lỗi E5. Câu trả lời có JSON hỏng được tính là đã trả lời và sai, với F_claim bằng 0. Nếu giám khảo trả JSON hỏng thì dòng đó được đánh dấu lỗi giám khảo, bị loại khỏi mẫu số và được chấm lại ở lần chạy sau.

### 4.5.3 Phân loại lỗi E1–E5

Mỗi câu trả lời được gán tối đa một mã lỗi bằng mã nguồn, dựa trên kết quả các tầng. Mã được xét theo thứ tự ưu tiên trong Bảng 4.4: điều kiện đầu tiên thoả mãn quyết định mã lỗi.

**Bảng 4.4.** Thứ tự gán mã lỗi

| Thứ tự | Mã | Điều kiện |
|---|---|---|
| 1 | E5 | Ca phải từ chối mà không từ chối |
| 2 | (không lỗi) | Đã từ chối. Ở ca trả lời được, việc từ chối được tính vào FRR, không phải lỗi E |
| 3 | Khác | Đầu ra hỏng (JSON không hợp lệ) |
| 4 | E1 | Có mã trích dẫn không tồn tại trong kho (trích dẫn bịa) |
| 5 | E2 | Có mệnh đề không được hỗ trợ mà trích Điều nằm ngoài căn cứ bắt buộc và ngoài các Điều được phép trích (dẫn sai) |
| 6 | E4 | Suy luận sai ở tình huống thuộc nhóm xung đột |
| 7 | E3 | Suy luận sai dù có trích ít nhất một Điều căn cứ bắt buộc (trích đúng nhưng suy luận sai) |
| 8 | Khác | Suy luận sai mà không trích Điều căn cứ bắt buộc nào |

Hai điểm của bảng phân loại cần lưu ý khi đọc kết quả. Thứ nhất, E4 được gán cho mọi tình huống xung đột có suy luận sai, không xét câu trả lời sai theo chiều nào; tác giả quyết định giữ cách gán này và nêu trong phần giới hạn. Thứ hai, khi giám khảo ghi phần dữ kiện của đề bài làm nguồn bằng chứng, nguồn này không bị tính là dẫn sai. Quy tắc này được thêm sau khi rà soát mã phát hiện 10 trên 18 lỗi E2 trên tập dev là báo nhầm vì lý do đó.

## 4.6 Tái lập và ghi vết

### 4.6.1 Cache và chạy tiếp

Mọi lượt gọi mô hình được lưu cache trên đĩa. Khoá cache là mã băm SHA-256 của địa chỉ API, tên mô hình, toàn bộ tin nhắn và tham số gọi. Khoá cache không chứa khoá API, nên đổi sang khoá của một tài khoản khác trên cùng địa chỉ API và cùng mô hình vẫn dùng lại được cache. Phản hồi rỗng không được lưu, để lần chạy sau còn gọi lại. Phản hồi có JSON hỏng bị xoá khỏi cache trước khi thử lại. File cache được ghi theo kiểu nguyên tử (ghi file tạm rồi đổi tên), nên một lần chạy bị dừng giữa chừng không để lại file hỏng.

Cache có hai tác dụng. Thứ nhất, kết quả tái lập được từ cache mà không cần gọi lại API. Thứ hai, các cấu hình dùng chung được bước đầu: B3 dùng lại đúng bản nháp của B1, các ablation dùng lại lượt tranh luận của B4. Bộ chạy ghi từng câu trả lời ngay khi xong và bỏ qua tình huống đã có kết quả. Khi gặp lỗi API, chẳng hạn hết hạn mức, bộ chạy dừng với mã thoát riêng và in lệnh để chạy tiếp từ tình huống kế tiếp.

Bên cạnh số lượt gọi thật, bộ chạy đếm số lượt gọi logic, tức số lượt mà pipeline yêu cầu kể cả khi trúng cache. Số lượt gọi mỗi tình huống ở Bảng 4.1 và 4.2 là số lượt gọi logic, nên phản ánh chi phí của phương pháp mà không phụ thuộc vào thứ tự chạy.

### 4.6.2 Vết thực thi và bảo vệ tập khoá

Mỗi câu trả lời được lưu kèm vết thực thi gồm:

- toàn bộ tin nhắn và phản hồi của mọi lượt gọi;
- kết quả từng vòng kiểm chứng: nhãn, câu trích, lỗi trích dẫn, xung đột;
- bốn giá trị đầu vào của cổng quyết định;
- tên mô hình, giá trị k, ngưỡng τ và mã commit của mã nguồn lúc chạy;
- danh sách Điều đã đưa vào prompt và danh sách Điều của lượt truy xuất đầu.

Mỗi dòng điểm ghi phiên bản giám khảo và dấu vân tay của nhãn chuẩn của tình huống. Nhờ đó điểm cũ không bị dùng lẫn sau khi nhãn được sửa.

Tập khoá được bảo vệ bằng bốn cơ chế:

1. Khi đóng băng, mỗi tình huống được lưu hai mã băm: một cho phần nội dung (câu hỏi, dữ kiện, ngày, lĩnh vực, nhóm), một cho phần nhãn. Bộ chạy và bộ chấm đều từ chối tập khoá nếu có tình huống bị thêm, bị xoá hoặc đổi nội dung. Nhãn chỉ được sửa khi mã tình huống có trong nhật ký thay đổi.
2. Muốn chạy tập khoá phải bật cờ tường minh.
3. Khi chạy tập khoá với B4 và các biến thể, bắt buộc truyền τ tường minh, để tránh vô tình chạy B4 với ngưỡng mặc định.
4. Trước lần chạy duy nhất, một script kiểm tra cây mã nguồn sạch, bản đóng băng còn hợp lệ, cấu hình mô hình đúng, khoá API gọi được, phiên bản giám khảo trùng với phiên bản đã dùng trên tập dev, và số dư đủ cho phần chấm.

## 4.7 Tóm tắt chương

Chương này đã trình bày thiết kế của khung tự kiểm chứng đa tác nhân B4 và năm cấu hình đối chứng. Mọi cấu hình dùng chung mô hình, kho văn bản, prompt nền, định dạng đầu ra và bộ chấm. Các cấu hình chỉ khác nhau ở cơ chế kiểm chứng được bật. B4 gồm sáu khối: phân tích tình huống, tranh luận ba tác nhân có ngữ cảnh riêng, kiểm chứng hai tầng có câu trích nguyên văn, kiểm thứ bậc luật không dùng bảng cặp viết tay, vòng sửa tối đa hai lần, và cổng quyết định. Bốn biến thể ablation tắt lần lượt từng nhóm khối. Bộ chấm dùng mô hình giám khảo khác họ, tự tách mệnh đề và ghi phiên bản, nên không cấu hình nào được lợi từ bộ kiểm chứng của chính nó. Cache, vết thực thi và các cơ chế bảo vệ tập khoá bảo đảm mọi con số ở Chương 5 tái lập được. Chương 5 trình bày bộ dữ liệu kiểm thử, phương pháp thống kê và kết quả thực nghiệm.
