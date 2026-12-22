# CHƯƠNG 2. TỔNG QUAN TÀI LIỆU

Chương này tổng quan các công trình về ảo giác pháp lý, tự kiểm chứng, tranh luận đa tác nhân và nghiên cứu trên pháp luật Việt Nam. Cuối chương là phần đối chiếu và cách đề tài mô phỏng các phương pháp nền thành cấu hình B1+, B2, B3; các khái niệm nền được trình bày ở Chương 3.

## 2.1 Ảo giác trong miền pháp lý

Dahl và cộng sự (2024) tự giới thiệu là công bố đầu tiên đưa ra bằng chứng có hệ thống về ảo giác pháp lý. Khi hỏi các câu có thể kiểm chứng về những vụ án ngẫu nhiên của tòa án liên bang Hoa Kỳ, tỉ lệ ảo giác nằm trong khoảng 58% với ChatGPT 4 đến 88% với Llama 2. Nhóm tác giả còn ghi nhận hai hiện tượng liên quan trực tiếp tới đề tài. Mô hình thường không sửa giả định pháp lý sai có sẵn trong câu hỏi của người dùng, và mô hình không phải lúc nào cũng biết khi nào mình đang ảo giác.

Magesh và cộng sự (2025) đánh giá các công cụ tra cứu pháp lý thương mại có dùng truy xuất tăng cường, trên bộ hơn 200 câu hỏi được đăng ký trước. Truy xuất làm giảm ảo giác so với GPT-4 dùng trực tiếp, nhưng các công cụ của LexisNexis và Thomson Reuters vẫn ảo giác trong 17% đến 33% số câu (GPT-4: 43%). Nghiên cứu này định nghĩa ảo giác gồm cả trường hợp câu trả lời khẳng định sai rằng một nguồn ủng hộ mệnh đề, tức là trích dẫn có thật nhưng không chứng minh được điều được nói. Định nghĩa đó gần với cách đề tài tách lỗi trích dẫn và lỗi suy luận ở Chương 4.

Hai nghiên cứu trên đều làm trên hệ thống Thông luật (Common Law) của Hoa Kỳ, nơi án lệ là nguồn chính. Pháp luật Việt Nam theo truyền thống Dân luật, căn cứ chủ yếu là văn bản quy phạm pháp luật có cấu trúc Điều, Khoản và có quan hệ thứ bậc giữa các văn bản (mục 3.4). Vì vậy câu hỏi "trích dẫn đúng có bảo đảm suy luận đúng không" cần được đo lại trên dữ liệu và hệ thống văn bản Việt Nam.

## 2.2 Các phương pháp tự kiểm chứng

### 2.2.1 Self-RAG

Asai và cộng sự (2024) cho rằng RAG thông thường truy xuất một số đoạn cố định bất kể có cần hay không, và không bảo đảm câu trả lời được nguồn hỗ trợ đầy đủ. Self-RAG huấn luyện LLM sinh xen kẽ văn bản và các token đặc biệt gọi là reflection token. Có bốn loại token (Bảng 2.1).

**Bảng 2.1.** Các reflection token của Self-RAG (Asai và cộng sự, 2024).

| Token | Đầu vào | Giá trị | Ý nghĩa |
|---|---|---|---|
| Retrieve | x hoặc x, y | yes, no, continue | Có cần truy xuất không |
| IsRel | x, d | relevant, irrelevant | Đoạn d có giúp giải quyết x không |
| IsSup | x, d, y | fully, partially, no support | Phát biểu trong y có được d hỗ trợ không |
| IsUse | x, y | 5, 4, 3, 2, 1 | y có hữu ích cho x không |

Khi suy luận, với mỗi đoạn sinh (trong thực nghiệm của bài là một câu), mô hình dự đoán Retrieve trước. Nếu không cần truy xuất thì mô hình sinh tiếp như LLM thông thường. Nếu cần, mô hình truy xuất các đoạn D và xử lý song song từng đoạn: dự đoán IsRel, sinh đoạn kế tiếp, rồi dự đoán IsSup và IsUse. Các ứng viên được xếp hạng bằng beam search cấp đoạn, với điểm là xác suất sinh cộng tổng có trọng số của ba loại token phê bình. Trọng số mặc định của IsRel, IsSup, IsUse là 1,0; 1,0 và 0,5, có thể đổi lúc chạy để thay đổi hành vi mà không cần huấn luyện lại.

Quá trình huấn luyện gồm hai mô hình. Mô hình phê bình C được huấn luyện có giám sát để sinh reflection token, rồi chèn token vào dữ liệu huấn luyện theo cách ngoại tuyến. Mô hình sinh M học trên dữ liệu đã chèn, nên khi suy luận không cần C nữa. Bài dùng khoảng 150 nghìn cặp đầu vào – đầu ra, với Llama2 7B và 13B làm mô hình nền.

Trên tập PopQA, Self-RAG 7B và 13B đạt 54,9% và 55,8%, so với 29,3% của ChatGPT không truy xuất và 51,8% của Llama2-chat 13B có truy xuất, là baseline có truy xuất cao nhất trên tập này. Về trích dẫn trên ALCE-ASQA, độ chính xác trích dẫn đạt 66,9 và 70,3, so với 65,1 của ChatGPT có truy xuất, nhưng độ phủ trích dẫn thấp hơn (67,8 và 71,3 so với 76,6) (Asai và cộng sự, 2024, Bảng 2).

Khi áp dụng vào đề tài, Self-RAG có ba giới hạn. Việc phản tỉnh do chính mô hình thực hiện, không có bước đối chiếu với một nguồn độc lập với đường sinh. Phương pháp cần huấn luyện lại mô hình với từ vựng mở rộng, điều không làm được khi mô hình nền được gọi qua API. Bài cũng không xét miền pháp lý, không xét quan hệ giữa các văn bản và không có đầu ra từ chối trả lời.

### 2.2.2 CRAG

Yan và cộng sự (2024) tập trung vào trường hợp truy xuất thất bại, vì khi đó một bộ sinh tốt vẫn có thể cho kết quả sai. CRAG thêm một bộ đánh giá truy xuất nhẹ (T5-large đã fine-tune) vào giữa hai bước truy xuất và sinh. Bộ đánh giá chấm độ liên quan của từng tài liệu, rồi so với một ngưỡng trên và một ngưỡng dưới để chọn một trong ba hành động:

- Correct, khi ít nhất một tài liệu vượt ngưỡng trên: tài liệu được chia thành các dải tri thức (knowledge strip) gồm vài câu, dải nào không liên quan thì bỏ, các dải còn lại được nối lại.
- Incorrect, khi mọi tài liệu đều dưới ngưỡng dưới: bỏ các tài liệu đã truy xuất và tìm kiếm trên web. Câu hỏi được viết lại thành từ khoá, ưu tiên trang có thẩm quyền, rồi tinh lọc theo cùng cách trên.
- Ambiguous, các trường hợp còn lại: kết hợp cả hai nguồn. Theo bài, hành động trung gian này giúp giảm phụ thuộc vào độ chính xác của bộ đánh giá.

Sau đó một bộ sinh bất kỳ dùng tri thức đã tinh lọc, nên CRAG ghép được vào các phương pháp khác. Self-CRAG là CRAG ghép với Self-RAG. Khi dùng mô hình nền SelfRAG-LLaMA2-7b, CRAG hơn RAG 7,0 điểm phần trăm độ chính xác trên PopQA, 14,9 điểm FactScore trên Biography và 36,6 điểm phần trăm độ chính xác trên PubHealth. Self-CRAG hơn Self-RAG lần lượt 6,9; 5,0 và 2,4 điểm trên ba tập này. Trên tập thứ tư là Arc-Challenge, hai phương pháp gần ngang nhau (67,2 và 67,3) (Yan và cộng sự, 2024, Bảng 1).

CRAG tinh lọc ngữ cảnh ở cấp dải tri thức nhưng không kiểm tra các mệnh đề trong câu trả lời đã sinh. Tìm kiếm web cũng không phù hợp với đề tài, vì đề tài yêu cầu chỉ trích dẫn trong một kho luật xác định, và bài cũng thừa nhận web có thể đưa vào thông tin không đáng tin. Bài có nêu rằng hệ thống cần biết điều mình không trả lời được, nhưng hướng xử lý là đi tìm thêm tri thức chứ không phải từ chối trả lời.

### 2.2.3 CRITIC

Gou và cộng sự (2024) xuất phát từ quan sát rằng con người thường dùng công cụ ngoài để kiểm tra và sửa nội dung, như dùng công cụ tìm kiếm để kiểm tra sự thật hay trình thông dịch để gỡ lỗi. Bài coi LLM là hộp đen và không cần huấn luyện riêng cho từng tác vụ. CRITIC lặp vòng kiểm chứng rồi sửa trên đầu ra (Thuật toán 1 của bài):

1. Khởi tạo: sinh câu trả lời ban đầu ŷ₀ từ prompt và đầu vào x.
2. Kiểm chứng: với câu trả lời ŷᵢ, mô hình tương tác với các công cụ T (qua hàm văn bản sang văn bản) để sinh lời phê bình cᵢ. Với tác vụ hỏi đáp, công cụ là Google và số lần tương tác tối đa là 7.
3. Dừng: nếu cᵢ cho thấy ŷᵢ đúng thì trả về ŷᵢ.
4. Sửa: sinh ŷᵢ₊₁ dựa trên x, ŷᵢ và cᵢ, rồi lặp lại tối đa n vòng.

Mô hình học cách dùng công cụ qua vài ví dụ đặt trong prompt, không cần fine-tune. Bảng 2.2 trích kết quả hỏi đáp với ChatGPT. Biến thể CRITIC w/o Tool giữ nguyên prompt nhưng bỏ API tìm kiếm để LLM tự sinh bằng chứng, nên đây là phép đo trực tiếp vai trò của công cụ ngoài.

**Bảng 2.2.** Điểm EM trên tác vụ hỏi đáp với gpt-3.5-turbo (Gou và cộng sự, 2024, Bảng 1).

| Phương pháp | AmbigNQ | TriviaQA | HotpotQA |
|---|---|---|---|
| Chuỗi suy nghĩ (CoT, đầu ra ban đầu) | 51,8 | 72,9 | 32,7 |
| CRITIC w/o Tool (tự sửa, không công cụ) | 55,2 | 73,5 | 33,1 |
| CRITIC (có công cụ) | 62,0 | 75,1 | 40,3 |

Phần lớn cải thiện đến từ phản hồi bên ngoài: bỏ công cụ thì mức tăng chỉ còn 0,4–3,4 điểm, so với 2,2–10,2 điểm khi có công cụ. Bài cho rằng LLM khó phân biệt điều mình biết và không biết nếu không có phản hồi ngoài, và tự sửa có thể làm kết quả kém đi ở một số tác vụ.

Sau CRITIC vẫn còn ảo giác khi công cụ không tìm được bằng chứng hữu ích hoặc mô hình hiểu sai bằng chứng. Lỗi còn lại chủ yếu là lỗi suy luận, từ chối trả lời và sửa sai, nên có công cụ chưa tự bảo đảm suy luận đúng. Bài ghi nhận từ chối khi thiếu bằng chứng là hành vi mong muốn, nhưng từ chối chỉ xuất hiện như một nhóm trong phân tích lỗi, không có cơ chế quyết định hay chỉ số đánh giá riêng. Các tác vụ của bài là hỏi đáp tổng quát, tổng hợp chương trình toán và giảm nội dung độc hại, không có suy luận trên hệ thống văn bản pháp luật có thứ bậc.

### 2.2.4 Giới hạn của tự sửa lỗi

J. Huang và cộng sự (2024) kiểm tra riêng trường hợp LLM tự sửa câu trả lời mà không có phản hồi bên ngoài và không được biết đáp án đúng. Trên các bộ đánh giá suy luận, cách tự sửa này không cải thiện kết quả mà phần lớn làm kết quả kém đi, vì mô hình đổi một câu trả lời đúng thành sai. Nhóm tác giả cho rằng một phần cải thiện báo cáo trong các nghiên cứu trước đến từ việc dùng nhãn đúng để quyết định khi nào dừng sửa.

Kết quả này cùng chiều với Bảng 2.2 và đặt ra một giới hạn cho đề tài. Bộ kiểm chứng của B3 và B4 có công cụ ngoài là tra Điều theo định danh trong kho, nhưng phần phán xét mệnh đề có được Điều đó hỗ trợ hay không vẫn do chính mô hình nền thực hiện. Công cụ ngoài vì vậy kiểm tra chắc chắn được phần trích dẫn (Điều có tồn tại, có hiệu lực không), còn phần suy luận vẫn là mô hình tự kiểm đầu ra của chính nó.

## 2.3 Tranh luận đa tác nhân

### 2.3.1 Phương pháp và kết quả

Chuỗi suy nghĩ hay tự kiểm tra đều chạy trên một thể hiện mô hình. Du và cộng sự (2024) đề xuất một hướng bổ sung, lấy cảm hứng từ quan niệm *Society of Mind*: nhiều thể hiện của mô hình cùng đề xuất và tranh luận để đi đến một câu trả lời chung. Mỗi tác nhân (một bản sao của cùng LLM) trả lời câu hỏi độc lập. Ở mỗi vòng tranh luận, câu trả lời của các tác nhân khác được ghép vào prompt, và mỗi tác nhân cập nhật câu trả lời của mình dựa trên đó. Quá trình lặp qua nhiều vòng. Bài không chứng minh được sự hội tụ, nhưng thực nghiệm cho thấy các mô hình thường đi đến một câu trả lời chung.

Phương pháp chỉ cần truy cập hộp đen và dùng cùng quy trình, cùng prompt cho mọi tác vụ. Bài nhận thấy prompt khuyến khích tác nhân giữ lời giải của mình lâu hơn thì tranh luận dài hơn và kết quả tốt hơn. Bảng 2.3 là kết quả với 3 tác nhân và 2 vòng.

**Bảng 2.3.** Kết quả trên ChatGPT (Du và cộng sự, 2024, Bảng 1 và 2).

| Phương pháp | Số học (%) | Toán phổ thông (%) | Tiểu sử | MMLU |
|---|---|---|---|---|
| Một tác nhân | 67,0 ± 4,7 | 77,0 ± 4,2 | 66,0 ± 2,2 | 63,9 ± 4,8 |
| Một tác nhân, tự phản tỉnh | 72,1 ± 4,5 | 75,0 ± 4,3 | 68,3 ± 2,9 | 57,7 ± 5,0 |
| Bỏ phiếu đa số (6 tác nhân) | 75,0 ± 3,9 | 81,0 ± 3,9 | – | 67,0 ± 4,7 |
| Tranh luận | 81,8 ± 2,3 | 85,0 ± 3,5 | 73,8 ± 2,3 | 71,1 ± 4,6 |

Tự phản tỉnh không phải lúc nào cũng có lợi: trên MMLU và Toán phổ thông, điểm trung bình của nó thấp hơn một tác nhân. Theo bài, thông tin không chắc chắn thường bị các tác nhân bất đồng rồi loại khỏi câu trả lời.

### 2.3.2 Giới hạn khi áp dụng

Du và cộng sự (2024) cho thấy tranh luận kéo các tác nhân về một đáp án chung nhưng đáp án đó không nhất thiết đúng, trong khi độ tự tin của mô hình tăng theo số vòng. Đồng thuận vì vậy không thay được kiểm chứng. Chi phí cũng cao hơn nhiều so với một lượt sinh, và khi tranh luận dài, mô hình khó xử lý hết ngữ cảnh. Khi so cùng số câu trả lời trên GSM8K, J. Huang và cộng sự (2024) thấy tranh luận (83,0%) kém bỏ phiếu đa số (88,2%).

Thực nghiệm của bài không có bước truy xuất. Đề tài nêu thêm một rủi ro mà bài chưa kiểm tra: khi các tác nhân dùng chung một ngữ cảnh, đồng thuận có thể chỉ củng cố một sai lầm chung. Bản thử trước đó của đề tài đã gặp trường hợp như vậy (tình huống C5): ngữ cảnh chung có đủ hai Điều, nhưng cả ba tác nhân cùng chọn thời hiệu của Bộ luật Dân sự thay vì của Luật Thương mại. Câu hỏi nghiên cứu RQ2 xuất phát từ quan sát này, và thiết kế ở Chương 4 cho mỗi tác nhân tự viết truy vấn và tự truy xuất để giảm rủi ro đó.

## 2.4 Nghiên cứu trên pháp luật Việt Nam

### 2.4.1 Kiểm chứng trên pháp luật lao động

Nguyen và cộng sự (2026) nghiên cứu hỏi đáp pháp lý xuyên ngôn ngữ: người dùng hỏi bằng tiếng Anh trên kho văn bản tiếng Việt. Đây là công trình gần đề tài nhất về miền dữ liệu và cách kiểm chứng. Bộ đánh giá gồm 231 cặp hỏi đáp song ngữ về luật lao động, lấy từ VLegal-Bench và ALQAC, trong đó 75 câu được gán nhãn là tình huống khó. Kho truy xuất có 953 Điều từ Bộ luật Lao động và các văn bản hướng dẫn. Quy trình gồm bốn giai đoạn:

1. Truy xuất top-k Điều (k = 5) bằng BGE-M3.
2. Sinh câu trả lời có trích dẫn bằng Qwen3-8B.
3. Kiểm chứng hai tầng trên các mệnh đề đã tách, bằng GPT-4o-mini. Tầng cổng trích dẫn dùng quy tắc: Điều được trích có nằm trong top-k đã truy xuất không, và mệnh đề có bỏ qua tín hiệu nghĩa vụ hoặc ngoại lệ trong đoạn đó không. Tầng suy luận bao hàm (NLI) phân loại mệnh đề là được hỗ trợ, mâu thuẫn hoặc đoạn không đề cập.
4. Sửa một lượt với lỗi trích dẫn và mệnh đề mâu thuẫn. Bài cố ý không sửa lỗi thiếu điều kiện, vì viết lại khi không có đoạn hỗ trợ trực tiếp có thể tạo ra sai lệch mới.

Truy xuất trực tiếp từ tiếng Anh đạt R@5 = 0,358 với truy xuất dày đặc, trong khi truy xuất thưa chỉ đạt 0,032. Bước sửa tăng độ bảo toàn trích dẫn thêm 0,022–0,034 ở cấp hệ thống nhưng không cải thiện đáng tin cậy ở các chiều còn lại, và độ hỗ trợ của mệnh đề còn hơi giảm trên các hệ thống xuất tiếng Anh. Đánh giá của hai người trên 27 câu không khớp hoàn toàn với điểm tự động: Factual Grounding do người chấm tương quan nghịch với Support Preservation tự động (ρ = −0,345).

### 2.4.2 Giới hạn và khác biệt với đề tài

Trong các giới hạn bài tự nêu, bốn điểm liên quan đến đề tài. Dữ liệu chỉ thuộc một lĩnh vực. Nhãn căn cứ chỉ ghi số Điều, không ghi văn bản và phiên bản. Bộ chấm dùng cùng mô hình với các thành phần của pipeline nên không độc lập. Bám sát bằng chứng không đồng nghĩa với đúng pháp luật, vì một hệ thống có thể truy xuất sai Điều rồi trả lời rất trung thành với Điều đó. Nhận định cuối trùng với câu hỏi nghiên cứu RQ1 của đề tài: trích dẫn đúng có bảo đảm suy luận đúng không.

Đề tài khác công trình này ở năm điểm. Toàn bộ câu hỏi và văn bản của đề tài là tiếng Việt, trong khi bài chỉ dùng tiếng Việt ở một cấu hình tham chiếu. Đề tài gồm bốn văn bản có quan hệ luật chung và luật chuyên ngành, kèm nhóm tình huống xung đột, còn bài không đặt vấn đề này. Bộ kiểm chứng của đề tài tra Điều theo định danh trong kho, độc lập với kết quả truy xuất, trong khi cổng trích dẫn của bài chỉ kiểm Điều có nằm trong top-k đã truy xuất hay không. Đề tài có tranh luận đa tác nhân và cổng quyết định từ chối khi thiếu căn cứ, bài không có hai thành phần này. Cuối cùng, bộ chấm của đề tài dùng mô hình giám khảo khác họ với mô hình chính và tách khỏi bộ kiểm chứng bên trong pipeline. Ở chiều ngược lại, bài mạnh hơn đề tài ở một điểm: NLI trong pipeline của bài dùng mô hình khác mô hình sinh, còn của đề tài thì dùng chính mô hình nền.

### 2.4.3 Hệ thống hỏi đáp của dự án công nghệ thông tin

Đề tài kế thừa hạ tầng của dự án công nghệ thông tin (Phạm Huỳnh Quốc Đạt & Hoàng Sinh Hùng, 2026). Dự án là một hệ thống tác tử đơn, chú trọng lấy căn cứ đúng thời điểm hiệu lực và soát trích dẫn qua hai bước. Bước thứ nhất dùng mã để loại Điều không có trong ngữ cảnh. Bước thứ hai nhờ LLM xét đoạn được trích có đỡ được câu khẳng định không; câu nào mất hết căn cứ thì hệ thống sinh lại một lần. Hệ thống từ chối câu ngoài phạm vi hoặc câu không tìm được căn cứ. Dự án chưa đo riêng độ lệch giữa trích đúng và suy luận đúng, cũng chưa xử lý quan hệ luật chung và luật chuyên ngành. Khoá luận dùng lại kho văn bản, bộ truy xuất và client gọi mô hình (mục 4.2.1). Phần mới gồm tranh luận, tra Điều độc lập với truy xuất, kiểm thứ bậc luật, cổng từ chối nhiều tín hiệu và bộ kiểm thử có nhóm xung đột, nhóm thiếu căn cứ.

## 2.5 Đối chiếu các công trình và hướng tiếp cận của đề tài

### 2.5.1 Đối chiếu các công trình

Bảng 2.4 đối chiếu năm công trình theo những đặc điểm đề tài quan tâm.

**Bảng 2.4.** Đối chiếu các công trình theo những đặc điểm mà đề tài quan tâm.

| Công trình | Kiểm chứng độc lập với mô hình | Tranh luận đa tác nhân | Miền pháp lý | Luật Việt Nam | Kiểm cấp mệnh đề | Từ chối là đầu ra được thiết kế |
|---|---|---|---|---|---|---|
| Self-RAG | Không | Không | Không | Không | Một phần (cấp đoạn sinh) | Không |
| CRAG | Một phần (chỉ đánh giá truy xuất) | Không | Không | Không | Không | Không |
| CRITIC | Có (công cụ ngoài) | Không | Không | Không | Một phần | Không (chỉ gặp trong phân tích lỗi) |
| Tranh luận đa tác nhân | Không | Có | Không | Không | Không | Không |
| Nguyen và cộng sự (2026) | Một phần (cổng quy tắc trên top-k; NLI bằng mô hình khác mô hình sinh) | Không | Có | Một phần (chủ yếu truy vấn tiếng Anh) | Có | Không |
| Đề tài (theo thiết kế) | Một phần (tra Điều độc lập, NLI do mô hình nền) | Có | Có | Có | Có | Có |

Dòng cuối mô tả thiết kế của đề tài, không phải kết quả. Cột kiểm chứng độc lập ghi "một phần" vì lý do ở mục 2.2.4: công cụ tra Điều độc lập với đường sinh, nhưng phán xét NLI bên trong pipeline vẫn do mô hình nền làm. Ngoài luật Việt Nam, LabourCrew (Faria và cộng sự, 2026) cũng kết hợp tác nhân phân vai, kiểm trích dẫn và cổng từ chối trên Luật Lao động Bangladesh, nhưng chỉ dùng một đạo luật nên không xét quan hệ luật chung và luật chuyên ngành.

### 2.5.2 Mô phỏng bằng prompt

Đề tài không cài đặt lại mã nguồn gốc của các công trình mà mô phỏng nguyên lý của chúng bằng prompt trên cùng một mô hình nền, vì ba lý do. So sánh công bằng đòi hỏi các cấu hình chỉ khác nhau ở cơ chế cần đánh giá, còn dùng mô hình khác nhau sẽ lẫn tác động của mô hình với tác động của cơ chế. Self-RAG cần huấn luyện lại mô hình, không làm được khi mô hình nền được gọi qua API. CRAG và CRITIC dùng tìm kiếm web, không phù hợp với yêu cầu chỉ trích dẫn trong kho luật.

Do đó các cấu hình B1+, B2, B3 đại diện cho nguyên lý, không phải bản tái tạo của các công trình gốc, và kết quả thực nghiệm của đề tài không dùng được để kết luận về hiệu năng của chính các phương pháp gốc. Bảng 2.5 nêu những gì được giữ lại và lược bỏ.

**Bảng 2.5.** Ánh xạ từ công trình gốc sang cấu hình thực nghiệm.

| Cấu hình | Công trình | Giữ lại | Lược bỏ hoặc thay đổi |
|---|---|---|---|
| B1+ | Self-RAG, CRAG | Một lượt mô hình tự rà soát sau bản nháp: đánh dấu đoạn trích không liên quan (tương ứng IsRel và bước lọc của CRAG), đánh dấu mệnh đề thiếu căn cứ (tương ứng IsSup), rồi viết lại nếu có vấn đề | Reflection token và huấn luyện lại; truy xuất thích ứng; beam search cấp đoạn; bộ đánh giá T5; tìm kiếm web. Thêm cờ từ chối, vốn không có trong hai bài gốc, để mọi cấu hình có cùng định dạng đầu ra |
| B2 | Tranh luận đa tác nhân | 3 tác nhân, 2 vòng; ở vòng 2 mỗi tác nhân đọc lập luận của hai tác nhân kia rồi cập nhật | Tác nhân có vai trò khác nhau (luật chung, luật chuyên ngành, phản biện) thay vì các bản sao giống hệt (bài gốc có thử phân vai trên MMLU, tăng từ 71,1 lên 74,2); mỗi tác nhân tự viết truy vấn và tự truy xuất; một tác nhân tổng hợp viết câu trả lời cuối thay vì lấy đa số khi còn bất đồng. Tổng cộng 10 lượt gọi mô hình mỗi tình huống |
| B3 | CRITIC | Vòng kiểm chứng bằng công cụ ngoài rồi sửa, tối đa K = 2 vòng | Công cụ là tra Điều theo định danh trong kho và kiểm tra bằng mã (Điều có tồn tại, có hiệu lực tại ngày xảy ra không), thay cho Google hay trình thông dịch; kiểm ở cấp mệnh đề bằng NLI có câu trích nguyên văn |

B1+ có một điểm cần lưu ý. Về bản chất, một lượt tự rà soát không có công cụ gần với biến thể CRITIC w/o Tool hơn là với Self-RAG đầy đủ, vốn đã được huấn luyện cho việc phê bình. Nếu B1+ không cải thiện so với B1 thì chỉ kết luận được về tự phản tỉnh bằng prompt, không phải về Self-RAG.

### 2.5.3 Những điểm đề tài kế thừa

Từ các công trình trên, đề tài rút ra bốn điểm cho thiết kế ở Chương 4. Thứ nhất, kiểm chứng cần nguồn độc lập với đường sinh, vì tự sửa không có phản hồi ngoài cải thiện rất ít hoặc còn làm giảm kết quả (Gou và cộng sự, 2024; J. Huang và cộng sự, 2024). Thứ hai, đồng thuận không phải bằng chứng, nên tranh luận được đặt trước một tầng kiểm chứng. Thứ ba, sửa trích dẫn chưa đủ để sửa suy luận (Nguyen và cộng sự, 2026), nên đề tài chấm riêng trích dẫn, mệnh đề và suy luận. Thứ tư, bộ chấm phải độc lập với pipeline, vì nó có thể ưu ái đầu ra của chính mô hình đó (Zheng và cộng sự, 2023) và lệch so với người chấm (Nguyen và cộng sự, 2026); đề tài vì vậy dùng giám khảo khác họ và đo độ khớp với người.

## 2.6 Tiểu kết

Truy xuất tăng cường giảm được nhưng không loại bỏ được ảo giác pháp lý. Bốn phương pháp nền, mỗi phương pháp xử lý một phần vấn đề, nhưng không phương pháp nào xét thứ bậc giữa các văn bản hay coi từ chối là đầu ra được thiết kế. Công trình gần nhất trên pháp luật Việt Nam kiểm chứng ở cấp mệnh đề nhưng bộ chấm không độc lập với pipeline và không có cơ chế từ chối. Từ đó đề tài kết hợp tra Điều độc lập, tranh luận có ngữ cảnh riêng, kiểm thứ bậc luật và cổng từ chối trong một khung, rồi so với các cấu hình đối chứng trên cùng mô hình.
