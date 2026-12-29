# CHƯƠNG 1. TỔNG QUAN ĐỀ TÀI

## 1.1 Đặt vấn đề

### 1.1.1 Mô hình ngôn ngữ lớn trong tư vấn pháp luật

Người dân và doanh nghiệp thường gặp các câu hỏi pháp lý gắn với tình huống cụ thể: hợp đồng mua bán bị giao hàng trễ thì được phạt bao nhiêu, người lao động nghỉ việc không báo trước thì phải bồi thường gì, thành viên công ty muốn rút vốn thì làm theo thủ tục nào. Trả lời những câu hỏi này cần hai việc: tìm đúng Điều, Khoản điều chỉnh, rồi áp dụng quy định đó vào dữ kiện của tình huống. Mô hình ngôn ngữ lớn (LLM) làm được cả hai việc ở mức đủ trôi chảy để người không học Luật tin là đúng, và vì vậy đang được đưa vào các công cụ tra cứu, trợ lý pháp lý.

Điểm yếu của LLM là ảo giác: mô hình sinh ra nội dung nghe hợp lý nhưng sai hoặc không có căn cứ. Các nghiên cứu trên pháp luật Hoa Kỳ cho thấy tỉ lệ ảo giác của LLM khi trả lời câu hỏi về án lệ rất cao, và ngay cả các công cụ thương mại đã có truy xuất tài liệu vẫn trả lời sai một phần đáng kể số câu hỏi (Dahl và cộng sự, 2024; Magesh và cộng sự, 2025; mục 2.1). Trong miền pháp lý, một câu trả lời sai mà tự tin có thể khiến người dùng mất quyền lợi, và người cần công cụ này nhất lại là người khó tự phát hiện sai sót nhất.

### 1.1.2 Trích dẫn đúng chưa đủ để suy luận đúng

Hướng giảm ảo giác phổ biến là truy xuất tăng cường sinh văn bản (RAG): tìm các đoạn văn bản luật liên quan rồi yêu cầu mô hình trả lời dựa trên đó, kèm trích dẫn. RAG giúp câu trả lời có căn cứ hơn, nhưng không bảo đảm suy luận đúng. Một câu trả lời có thể trích đúng Điều luật mà vẫn kết luận sai, vì mô hình bỏ sót điều kiện áp dụng, hiểu sai phạm vi của quy định, hoặc dùng một quy định trong khi có quy định khác được ưu tiên áp dụng.

Với pháp luật Việt Nam, dạng lỗi cuối có ý nghĩa riêng. Bộ luật Dân sự là luật chung cho các quan hệ dân sự, còn Luật Thương mại, Luật Doanh nghiệp và Bộ luật Lao động là luật chuyên ngành cho các quan hệ tương ứng. Khi luật chuyên ngành có quy định riêng, quy định đó được áp dụng; khi luật chuyên ngành không quy định, Bộ luật Dân sự lấp chỗ trống (mục 3.4). Chẳng hạn, mức phạt vi phạm hợp đồng giữa hai thương nhân bị Luật Thương mại giới hạn, trong khi Bộ luật Dân sự để các bên tự thoả thuận. Một câu trả lời trích đúng Điều của Bộ luật Dân sự trong tình huống thương mại vẫn là câu trả lời sai. Bộ chấm chỉ kiểm trích dẫn có thật và có hỗ trợ mệnh đề hay không thì không phát hiện được lỗi này.

Một dạng lỗi khác là trả lời khi tình huống thiếu dữ kiện quyết định. Khoá luận gọi đây là trường hợp thiếu dữ kiện: quy định điều chỉnh vẫn có trong kho, chỉ dữ kiện của tình huống chưa đủ để kết luận. Nếu đề bài không cho biết hai bên có thoả thuận về một điểm then chốt hay không, câu trả lời đúng là chỉ ra dữ kiện còn thiếu và từ chối kết luận, thay vì đoán. LLM có xu hướng trả lời trong mọi trường hợp.

### 1.1.3 Hướng tiếp cận tự kiểm chứng đa tác nhân

Các nghiên cứu gần đây đề xuất nhiều cách để mô hình tự kiểm tra câu trả lời của mình: tự đánh giá ngữ cảnh và đầu ra (Self-RAG của Asai và cộng sự, 2024; CRAG của Yan và cộng sự, 2024), dùng công cụ ngoài để kiểm rồi sửa (CRITIC của Gou và cộng sự, 2024), hoặc cho nhiều thể hiện của mô hình tranh luận với nhau (Du và cộng sự, 2024). Mỗi hướng xử lý một phần của vấn đề, nhưng chưa hướng nào xét quan hệ thứ bậc giữa các văn bản pháp luật, và hầu hết không coi từ chối là một đầu ra được thiết kế (mục 2.5).

Đề tài kết hợp các hướng trên thành một khung tự kiểm chứng đa tác nhân cho pháp luật Việt Nam. Khung gồm sáu khối: phân tích tình huống; tranh luận giữa ba tác nhân với ba góc nhìn (luật chung, luật chuyên ngành, phản biện); kiểm chứng câu trả lời bằng kho văn bản luật độc lập với đường sinh; kiểm tra thứ bậc giữa luật chung và luật chuyên ngành; sửa theo danh sách lỗi; và cổng quyết định từ chối khi không đủ căn cứ. Đề tài đo ba điều: khung có tốt hơn RAG cơ bản không, từng khối đóng góp gì, và trích dẫn đúng có thật sự đi kèm suy luận đúng không.

## 1.2 Mục tiêu đề tài

### 1.2.1 Mục tiêu tổng quát

Đề xuất và đánh giá thực nghiệm một khung tự kiểm chứng đa tác nhân nhằm phát hiện và giảm ảo giác của mô hình ngôn ngữ lớn khi suy luận trên văn bản quy phạm pháp luật Việt Nam thuộc bốn lĩnh vực dân sự, thương mại, doanh nghiệp và lao động.

### 1.2.2 Mục tiêu cụ thể

1. Xây dựng một bộ dữ liệu kiểm thử gồm các tình huống pháp lý có ngày xảy ra, kèm căn cứ bắt buộc, kết luận chấp nhận được và nhãn có phải từ chối hay không. Bộ dữ liệu có bốn nhóm: một bước, nhiều bước, xung đột giữa luật chung và luật chuyên ngành, và thiếu dữ kiện.
2. Cài đặt khung đề xuất (cấu hình B4) đủ sáu khối, mỗi khối tắt được độc lập.
3. Cài đặt năm cấu hình đối chứng trên cùng mô hình nền: trả lời trực tiếp (B0), RAG cơ bản (B1), và ba cấu hình mô phỏng tự phản tỉnh (B1+), tranh luận đa tác nhân (B2), kiểm chứng bằng công cụ (B3).
4. Xây dựng bộ chấm bốn tầng (truy xuất, trích dẫn và căn cứ, suy luận, từ chối) cùng hệ thống phân loại lỗi, và đo độ tin cậy của bộ chấm so với người chấm.
5. Chạy thực nghiệm một lần trên tập kiểm thử, phân tích kết quả theo phương pháp thống kê đã đăng ký trước, làm thực nghiệm loại bỏ từng khối và phân tích lỗi.

## 1.3 Câu hỏi nghiên cứu và giả thuyết

### 1.3.1 Câu hỏi nghiên cứu

Câu hỏi nghiên cứu chính của đề tài là: trong suy luận trên văn bản quy phạm pháp luật Việt Nam, cung cấp đúng căn cứ qua RAG có bảo đảm suy luận đúng không, và một khung tự kiểm chứng đa tác nhân có kiểm tra thứ bậc luật có phát hiện và giảm được các lỗi mà RAG cơ bản bỏ sót không?

Câu hỏi chính được tách thành bốn câu hỏi thành phần:

- **RQ1.** Trích dẫn đúng và suy luận đúng lệch nhau đến mức nào trong câu trả lời của LLM cho các tình huống pháp lý Việt Nam?
- **RQ2.** Tranh luận đa tác nhân đóng góp gì vào việc giảm lỗi suy luận so với RAG một tác nhân, và khi mỗi tác nhân tự truy xuất căn cứ riêng, các tác nhân có vẫn cùng sai và củng cố sai lầm của nhau không?
- **RQ3.** Kiểm chứng ở cấp mệnh đề bằng công cụ, kết hợp kiểm tra thứ bậc luật, phát hiện và sửa được lỗi suy luận, nhất là lỗi áp dụng sai giữa luật chung và luật chuyên ngành, ở mức nào?
- **RQ4.** Cổng quyết định có giảm được tỉ lệ trả lời ở các tình huống thiếu dữ kiện mà vẫn giữ được độ phủ hợp lý không?

So với đề cương, RQ2 được viết lại theo cài đặt cuối cùng, trong đó mỗi tác nhân tự truy xuất thay vì dùng chung một ngữ cảnh. Phép thử của các giả thuyết dưới đây không đổi theo câu chữ này.

### 1.3.2 Giả thuyết

Bốn giả thuyết tương ứng với các câu hỏi RQ2–RQ4. RQ1 được trả lời bằng phân tích mô tả và phân loại lỗi, không có giả thuyết kiểm định riêng.

- **H1.** Tranh luận đa tác nhân (B2) có tỉ lệ xử lý đúng cao hơn RAG một tác nhân (B1) trên các tình huống trả lời được.
- **H2.** Kiểm chứng bằng công cụ (B3) giảm tỉ lệ câu trả lời có mệnh đề không được căn cứ hỗ trợ so với tự phản tỉnh nội tại (B1+).
- **H3.** Khối kiểm tra thứ bậc luật làm tăng tỉ lệ xử lý đúng trên các tình huống xung đột (B4 so với B4 bỏ khối thứ bậc).
- **H4.** Cổng quyết định làm giảm tỉ lệ trả lời trên các tình huống thiếu dữ kiện (B4 so với B4 bỏ cổng), mà độ phủ trên các tình huống trả lời được không giảm quá 10 điểm phần trăm. Điều kiện thứ hai chỉ được coi là đạt khi cận trên khoảng tin cậy 95% của mức giảm nhỏ hơn 10 điểm (mục 5.1.3).

Đề tài không đặt mục tiêu chứng minh các giả thuyết này đúng. Kết quả được báo cáo theo dạng dữ liệu ủng hộ, chưa đủ bằng chứng, hoặc ngược với từng giả thuyết. Phép thử, ngưỡng và cách xử lý các tình huống dễ tranh cãi được chốt trước khi chạy tập kiểm thử (mục 5.1.3).

## 1.4 Đối tượng và phạm vi nghiên cứu

### 1.4.1 Đối tượng nghiên cứu

Đối tượng nghiên cứu là các cơ chế tự kiểm chứng đầu ra của mô hình ngôn ngữ lớn trong bài toán suy luận pháp lý: kiểm chứng mệnh đề bằng suy luận ngôn ngữ tự nhiên có câu trích nguyên văn, kiểm tra trích dẫn bằng kho văn bản, tranh luận giữa nhiều tác nhân, kiểm tra thứ bậc giữa luật chung và luật chuyên ngành, và từ chối có chọn lọc khi thiếu dữ kiện.

### 1.4.2 Phạm vi dữ liệu và thực nghiệm

- **Văn bản pháp luật.** Bộ luật Dân sự 2015, Luật Thương mại 2005, Luật Doanh nghiệp 2020 và Bộ luật Lao động 2019, ở dạng văn bản gốc tách đến cấp Khoản. Bộ luật Lao động 2012, hết hiệu lực từ ngày 01/01/2021, cũng nằm trong kho để kiểm tra trích dẫn theo thời điểm.
- **Bộ dữ liệu kiểm thử.** 150 tình huống chia thành tập phát triển 28 tình huống, dùng để chỉnh prompt và tham số, và tập kiểm thử 122 tình huống, đóng băng trước khi chạy bất kỳ cấu hình nào trên tập này. Mỗi cấu hình chạy một lần trên tập kiểm thử với mỗi mô hình; riêng RAG cơ bản chạy thêm một lần với k = 11 đoạn (mục 5.9), và cổng quyết định của khung có thêm một bản cải tiến, thử sau cùng (mục 5.10.2).
- **Mô hình.** Mô hình chính là `gemini-3.1-flash-lite`, dùng chung cho mọi cấu hình. Bốn cấu hình được chạy lại trên hai mô hình mã nguồn mở, `Qwen4-35B-A3B` và `gpt-oss-120b`, để xem kết luận nào lặp lại (mục 5.10, Phụ lục A). Mô hình giám khảo là DeepSeek V4.1 Flash, khác họ với cả ba mô hình sinh. Không tinh chỉnh hay huấn luyện mô hình nào.
- **Phương pháp đối chứng.** Self-RAG, CRAG, CRITIC và tranh luận đa tác nhân được mô phỏng bằng prompt trên cùng mô hình nền, không cài lại mã gốc.

### 1.4.3 Giới hạn

- Kho văn bản không có Nghị định, Thông tư. Bộ dữ liệu được thiết kế không phụ thuộc văn bản dưới luật; số liệu cần thiết (ví dụ mức lương tối thiểu vùng) được ghi sẵn trong dữ kiện.
- Kho là văn bản gốc, chưa hợp nhất các lần sửa đổi. Ngày xảy ra của các tình huống được đặt trước ngày có hiệu lực của các văn bản sửa đổi liên quan.
- Luật Thương mại không có nguồn câu hỏi công khai nào, nên mọi tình huống ở lĩnh vực này được soạn mới từ Điều luật.
- Quy mô bộ dữ liệu nhỏ, nên sai khác giữa các cấu hình phải đủ lớn mới đạt ý nghĩa thống kê.
- Đề tài không xây giao diện hay dịch vụ cho người dùng cuối.

## 1.5 Phương pháp thực hiện

Đề tài được thực hiện theo năm bước.

1. **Nghiên cứu tài liệu** về ảo giác của LLM trong miền pháp lý, các phương pháp tự kiểm chứng và tranh luận đa tác nhân, cách đánh giá trích dẫn và từ chối có chọn lọc (Chương 2 và 3).
2. **Xây dựng bộ dữ liệu kiểm thử.** Tình huống một bước được viết lại từ câu hỏi của các bộ dữ liệu công khai (ALQAC, Zalo); tình huống nhiều bước ghép các Điều có dẫn chiếu chéo; tình huống xung đột được soạn từ các cặp quy định giữa Bộ luật Dân sự và luật chuyên ngành; tình huống thiếu dữ kiện được tạo bằng cách xoá dữ kiện quyết định của một tình huống có sẵn. Trừ nhóm xung đột, nguồn được chọn bằng rút ngẫu nhiên có hạt giống cố định. Mọi tình huống được tác giả đối chiếu với văn bản gốc và được một người học Luật xem lại cùng nhãn (mục 5.1.1).
3. **Thiết kế và cài đặt** khung đề xuất cùng năm cấu hình đối chứng và bốn biến thể loại bỏ khối, trên cùng hạ tầng và cùng mô hình (Chương 4).
4. **Xây dựng bộ chấm và kiểm tra độ tin cậy.** Bộ chấm bốn tầng dùng mã cho các chỉ số trích dẫn, truy xuất, từ chối và dùng mô hình giám khảo cho nhãn mệnh đề và suy luận. Tác giả chấm các mẫu rút từ tập phát triển và tập kiểm thử, không xem nhãn của giám khảo, để đo độ khớp giữa giám khảo và người.
5. **Thực nghiệm và phân tích.** Chỉnh prompt và chốt tham số trên tập phát triển; chốt phương pháp thống kê trước khi chạy tập kiểm thử; chạy tập kiểm thử một lần; kiểm định giả thuyết, phân tích loại bỏ khối, phân tích lỗi, và chạy các thực nghiệm bổ sung có cách đọc chốt trước (Chương 5).

## 1.6 Đóng góp của đề tài

### 1.6.1 Đóng góp chính

- **Bộ dữ liệu kiểm thử** 150 tình huống pháp lý tiếng Việt trên bốn lĩnh vực, có nhóm xung đột giữa luật chung và luật chuyên ngành (21 cặp quy định, xét cả hai chiều áp dụng) và nhóm thiếu dữ kiện được tạo có kiểm soát. Mỗi tình huống có căn cứ bắt buộc ở cấp Điều, kết luận chấp nhận được và nhãn từ chối, đã được người học Luật kiểm tra.
- **Khung tự kiểm chứng đa tác nhân** sáu khối cho pháp luật Việt Nam, trong đó khối kiểm tra thứ bậc luật không dựa vào bảng cặp xung đột viết tay và cổng quyết định từ chối dựa trên nhiều tín hiệu (mức hỗ trợ của mệnh đề, xung đột chưa giải quyết, dữ kiện còn thiếu).
- **Quy trình đánh giá công bằng và tái lập được:** sáu cấu hình và bốn biến thể loại bỏ khối chạy trên cùng mô hình, cùng prompt nền và cùng bộ chấm; bộ chấm tách khỏi pipeline và có đo độ khớp với người; phương pháp thống kê đăng ký trước; mọi lượt gọi mô hình được lưu cache và vết thực thi.
- **Kết quả thực nghiệm** về đóng góp của từng cơ chế, kể cả những cơ chế chưa thấy cải thiện kết quả (Chương 5). Kết quả chắc nhất là khung giảm việc trả lời khi thiếu dữ kiện trên cả ba mô hình sinh, đổi bằng một phần độ phủ. Một bản cải tiến của cổng, mới ở mức thăm dò, gỡ được gần hết các lần từ chối nhầm trên hai mô hình (mục 5.10.2). Trên mô hình chính, phần lớn lợi ích của tranh luận đến từ tập đoạn trích mà ba tác nhân tự truy xuất; lợi ích về độ đúng này lặp lại trên `Qwen4-35B-A3B` nhưng chưa lặp lại được trên `gpt-oss-120b`. Chưa đủ bằng chứng về tác dụng của kiểm chứng bằng công cụ và kiểm tra thứ bậc luật.

### 1.6.2 Phần kế thừa từ dự án công nghệ thông tin

Đề tài phát triển tiếp từ dự án công nghệ thông tin cùng đề tài gốc, do tác giả thực hiện cùng Hoàng Sinh Hùng dưới sự hướng dẫn của cùng giảng viên (Phạm Huỳnh Quốc Đạt & Hoàng Sinh Hùng, 2026). Khoá luận dùng lại kho văn bản luật, bộ truy xuất lai và client gọi mô hình của dự án đó, với sự đồng ý của thành viên còn lại. Các phần được nêu ở mục 1.6.1 là đóng góp mới của khoá luận. Ranh giới giữa hai phần được trình bày ở mục 2.4.3 và 4.2.1.

## 1.7 Ý nghĩa khoa học và thực tiễn

Về khoa học, đề tài đo trực tiếp khoảng cách giữa trích dẫn đúng và suy luận đúng trên pháp luật Việt Nam, một hệ thống pháp luật thành văn có thứ bậc rõ giữa các văn bản, khác với hệ thống án lệ mà các nghiên cứu về ảo giác pháp lý ở mục 2.1 đang dùng. Thiết kế thực nghiệm so các cơ chế tự kiểm chứng trên cùng mô hình và cho biết khung thay đổi thế nào khi tắt từng khối, nên kết quả, kể cả kết quả không ủng hộ giả thuyết, có giá trị tham khảo cho các nghiên cứu sau. Một số cơ chế vẫn gắn với nhau, như tranh luận với truy xuất (mục 5.11.2) hay kiểm chứng với bước sửa (mục 5.5).

Về thực tiễn, kết quả gợi ý những cơ chế nào đáng ưu tiên khi xây trợ lý pháp lý tiếng Việt, và những cơ chế nào cần thêm bằng chứng trước khi chấp nhận chi phí của chúng. Cổng từ chối và nhóm tình huống thiếu dữ kiện hướng tới một yêu cầu thực tế: công cụ nên chỉ ra dữ kiện còn thiếu thay vì đoán. Bộ dữ liệu kiểm thử dùng lại được để đánh giá các hệ thống khác trên cùng bốn lĩnh vực.

## 1.8 Bố cục báo cáo

Phần nội dung chính chia thành sáu chương, đặt giữa phần mở đầu và danh mục tài liệu tham khảo.

- **Chương 1. Tổng quan đề tài:** bối cảnh, mục tiêu, câu hỏi nghiên cứu, giả thuyết, phạm vi, phương pháp và đóng góp.
- **Chương 2. Tổng quan tài liệu:** nghiên cứu về ảo giác pháp lý, các phương pháp tự kiểm chứng, tranh luận đa tác nhân, các nghiên cứu trên pháp luật Việt Nam, đối chiếu và hướng tiếp cận của đề tài.
- **Chương 3. Cơ sở lý thuyết:** ảo giác của LLM, truy xuất tăng cường sinh văn bản, kiểm chứng mệnh đề và trích dẫn, quan hệ giữa luật chung và luật chuyên ngành, từ chối có chọn lọc, giám khảo LLM và kiểm định thống kê.
- **Chương 4. Phân tích và thiết kế khung:** yêu cầu, kiến trúc, các cấu hình đối chứng, sáu khối của khung đề xuất và bộ chấm.
- **Chương 5. Thực nghiệm và đánh giá:** bộ dữ liệu, thiết lập thực nghiệm, kết quả theo từng giả thuyết, phân tích loại bỏ khối, phân tích lỗi, thảo luận và giới hạn.
- **Chương 6. Kết luận và hướng phát triển:** tóm tắt kết quả, trả lời các câu hỏi nghiên cứu, hạn chế và hướng phát triển.

Sau danh mục tài liệu tham khảo có hai phụ lục: Phụ lục A ghi đủ kết quả trên `gpt-oss-120b`, Phụ lục B mô tả cách tái lập và ghi vết.
