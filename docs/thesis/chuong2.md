# CHƯƠNG 2. CƠ SỞ LÝ THUYẾT

Chương này trình bày các khái niệm và công trình mà khung đề xuất ở Chương 3 dựa vào. Mục 2.1 nêu hiện tượng ảo giác của mô hình ngôn ngữ lớn và mức độ của nó trong miền pháp lý. Mục 2.2 và 2.3 trình bày truy xuất tăng cường sinh văn bản và các cách kiểm chứng mệnh đề, trích dẫn. Mục 2.4 đến 2.6 trình bày lại năm công trình làm nền cho các cấu hình thực nghiệm: Self-RAG, CRAG, CRITIC, tranh luận đa tác nhân và nghiên cứu kiểm chứng trên pháp luật lao động Việt Nam. Mục 2.7 nêu quy định về quan hệ giữa luật chung và luật chuyên ngành trong bốn văn bản đề tài sử dụng. Mục 2.8 và 2.9 trình bày hai công cụ đánh giá là từ chối có chọn lọc và mô hình ngôn ngữ làm giám khảo. Mục 2.10 đối chiếu các công trình và giải thích cách đề tài mô phỏng chúng thành các cấu hình B1+, B2, B3.

## 2.1 Mô hình ngôn ngữ lớn và hiện tượng ảo giác

### 2.1.1 Khái niệm và phân loại

Mô hình ngôn ngữ lớn (LLM) sinh văn bản bằng cách dự đoán lần lượt từng token dựa trên các token đứng trước. Cách sinh này cho văn bản trôi chảy, nhưng không có cơ chế nào bảo đảm nội dung đúng với sự thật hay với tài liệu được cung cấp. Văn bản nghe hợp lý mà sai sự thật hoặc không có căn cứ được gọi là ảo giác (hallucination).

L. Huang và cộng sự (2025) chia ảo giác của LLM thành hai nhóm. Ảo giác về sự thật (factuality hallucination) là nội dung mâu thuẫn với sự thật có thể kiểm chứng, hoặc là sự việc bịa ra. Ảo giác về độ trung thành (faithfulness hallucination) là nội dung lệch khỏi chỉ dẫn của người dùng, khỏi ngữ cảnh được cung cấp, hoặc tự mâu thuẫn trong chính lập luận của mô hình. Cách chia này quan trọng với đề tài vì một câu trả lời pháp lý có thể sai theo cả hai kiểu: trích một Điều không tồn tại (sai sự thật), hoặc trích đúng Điều có trong đoạn truy xuất nhưng rút ra kết luận mà Điều đó không nói (không trung thành với nguồn).

### 2.1.2 Ảo giác trong miền pháp lý

Dahl và cộng sự (2024) là nghiên cứu hệ thống đầu tiên về ảo giác pháp lý. Khi hỏi các câu có thể kiểm chứng về những vụ án ngẫu nhiên của tòa án liên bang Hoa Kỳ, tỷ lệ ảo giác nằm trong khoảng 58% với ChatGPT 4 đến 88% với Llama 2. Nhóm tác giả còn ghi nhận hai hiện tượng liên quan trực tiếp tới đề tài. Mô hình thường không sửa giả định pháp lý sai có sẵn trong câu hỏi của người dùng, và mô hình không phải lúc nào cũng biết khi nào mình đang ảo giác.

Magesh và cộng sự (2025) đánh giá các công cụ tra cứu pháp lý thương mại có dùng truy xuất tăng cường, trên bộ hơn 200 câu hỏi được đăng ký trước. Truy xuất làm giảm ảo giác so với GPT-4 dùng trực tiếp, nhưng các công cụ của LexisNexis và Thomson Reuters vẫn ảo giác trong hơn 17% số câu. Nghiên cứu này định nghĩa ảo giác gồm cả trường hợp câu trả lời khẳng định sai rằng một nguồn ủng hộ mệnh đề, tức là trích dẫn có thật nhưng không chứng minh được điều được nói. Định nghĩa đó gần với cách đề tài tách lỗi trích dẫn và lỗi suy luận ở Chương 3.

Hai nghiên cứu trên đều làm trên hệ thống Thông luật (Common Law) của Hoa Kỳ, nơi án lệ là nguồn chính. Pháp luật Việt Nam theo truyền thống Dân luật, căn cứ chủ yếu là văn bản quy phạm pháp luật có cấu trúc Điều, Khoản và có quan hệ thứ bậc giữa các văn bản (mục 2.7). Vì vậy câu hỏi "trích dẫn đúng có bảo đảm suy luận đúng không" cần được đo lại trên dữ liệu và hệ thống văn bản Việt Nam.

## 2.2 Truy xuất tăng cường sinh văn bản

### 2.2.1 Nguyên lý

Truy xuất tăng cường sinh văn bản (Retrieval-Augmented Generation, RAG) bổ sung tri thức bên ngoài cho LLM (Lewis và cộng sự, 2020). Với đầu vào x, bộ truy xuất lấy k đoạn văn liên quan nhất từ một kho tài liệu, rồi bộ sinh tạo đầu ra y dựa trên x và các đoạn đó. Trong đề tài, kho là bốn văn bản luật đã tách đến cấp Khoản. Bộ truy xuất lai kế thừa từ đồ án trước, kết hợp BM25, BGE-M3 và bộ xếp hạng lại, có lọc theo ngày hiệu lực. Mọi cấu hình có truy xuất đều dùng k = 5 cho mỗi lượt truy xuất.

### 2.2.2 Hai điểm yếu của RAG cơ bản

RAG giảm việc mô hình chỉ dựa vào tri thức đã học, nhưng còn hai điểm yếu. Thứ nhất, bộ sinh phụ thuộc chặt vào kết quả truy xuất: truy xuất sai thì một bộ sinh tốt vẫn có thể trả lời sai (Yan và cộng sự, 2024). Thứ hai, RAG cơ bản không kiểm tra câu trả lời có thật sự được tài liệu hỗ trợ hay không (Asai và cộng sự, 2024). Kết quả của Magesh và cộng sự (2025) ở mục 2.1.2 cho thấy hai điểm yếu này vẫn còn trong các sản phẩm thương mại.

Các công trình ở mục 2.4 đến 2.6 xử lý những điểm yếu đó ở ba vị trí trong quy trình. Ở bước truy xuất, CRAG đánh giá và sửa ngữ cảnh trước khi sinh, còn Self-RAG để mô hình tự quyết định khi nào cần truy xuất. Sau bước sinh, câu trả lời được kiểm chứng rồi sửa, bằng chính mô hình (Self-RAG), bằng công cụ ngoài (CRITIC) hoặc bằng một bộ kiểm chứng riêng (Nguyen và cộng sự, 2026). Giữa nhiều lập luận, nhiều tác nhân phản biện lẫn nhau (tranh luận đa tác nhân).

## 2.3 Kiểm chứng mệnh đề và trích dẫn

### 2.3.1 Suy luận ngôn ngữ tự nhiên

Bài toán suy luận ngôn ngữ tự nhiên (Natural Language Inference, NLI) xét quan hệ giữa một câu tiền đề và một câu giả thuyết. Bowman và cộng sự (2015) dùng ba nhãn: tiền đề kéo theo giả thuyết (entailment), mâu thuẫn với giả thuyết (contradiction), hoặc không đủ để kết luận (neutral). Kiểm chứng câu trả lời pháp lý có thể đưa về bài toán này, với tiền đề là văn bản Điều luật hoặc dữ kiện của tình huống, và giả thuyết là một mệnh đề trong câu trả lời. Đề tài dùng ba nhãn tương ứng là được hỗ trợ (supported), mâu thuẫn (contradicted) và không đủ căn cứ (not_enough).

Đề tài dùng chính LLM làm bộ NLI thay vì một mô hình NLI cỡ nhỏ. Các mô hình NLI đa ngôn ngữ cỡ nhỏ yếu với văn bản luật tiếng Việt và thường giới hạn 512 token, trong khi nhiều Điều luật dài hơn. Đổi lại, nhãn của LLM có thể sai mà không có dấu hiệu gì, nên đề tài bắt LLM trích nguyên văn câu làm bằng chứng, và dùng code kiểm tra câu trích có thật trong Điều hoặc trong dữ kiện. Câu trích không tìm thấy thì nhãn bị hạ xuống "không đủ căn cứ".

### 2.3.2 Phân rã mệnh đề và độ trung thực

Một câu trả lời dài thường đúng một phần và sai một phần, nên chấm cả câu là một nhãn đúng hoặc sai sẽ mất thông tin. Min và cộng sự (2023) đề xuất FActScore: tách văn bản thành các sự kiện nguyên tử (atomic fact), kiểm từng sự kiện với một nguồn tri thức, rồi tính tỷ lệ sự kiện được nguồn hỗ trợ. Đề tài dùng cùng ý tưởng ở cấp mệnh đề pháp lý: F_claim là tỷ lệ mệnh đề được hỗ trợ trong câu trả lời. Chỉ số này được dùng ở hai nơi tách biệt nhau. Bộ kiểm chứng bên trong cấu hình B3, B4 tính F_claim nội bộ để quyết định sửa hay từ chối, còn bộ chấm tính F_claim của mọi cấu hình bằng một mô hình giám khảo khác (mục 2.9).

### 2.3.3 Đánh giá trích dẫn

Gao và cộng sự (2023) xây dựng bộ đánh giá ALCE cho câu trả lời có trích dẫn, đo hai chiều: độ phủ trích dẫn (citation recall) là mỗi phát biểu có được các nguồn đã trích hỗ trợ đầy đủ không, và độ chính xác trích dẫn (citation precision) là mỗi nguồn được trích có thật sự cần thiết không. ALCE đo hai chỉ số này bằng mô hình NLI. Đề tài đo theo cách khác, vì bộ test có sẵn danh sách Điều căn cứ chuẩn cho từng tình huống: Citation Precision là tỷ lệ Điều được trích nằm trong danh sách chuẩn (hoặc trong danh sách Điều được phép trích), Citation Recall là tỷ lệ Điều chuẩn có được trích. Cách đo bằng code này không phụ thuộc vào một mô hình, nhưng chỉ biết Điều được trích có đúng không, không biết nội dung có được Điều đó hỗ trợ không. Phần nội dung do F_claim đảm nhận.

## 2.4 Các phương pháp tự kiểm chứng

### 2.4.1 Self-RAG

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

Trên tập PopQA, Self-RAG 7B và 13B đạt 54,9% và 55,8%, so với 29,3% của ChatGPT không truy xuất và 51,8% của Llama2-chat 13B có truy xuất, là baseline có truy xuất cao nhất trên tập này. Về trích dẫn trên ALCE-ASQA, độ chính xác trích dẫn đạt 66,9 và 70,3, so với 65,1 của ChatGPT có truy xuất (Asai và cộng sự, 2024, Bảng 2).

Khi áp dụng vào đề tài, Self-RAG có ba giới hạn. Việc phản tỉnh do chính mô hình thực hiện, không có bước đối chiếu với một nguồn độc lập với đường sinh. Phương pháp cần huấn luyện lại mô hình với từ vựng mở rộng, điều không làm được khi mô hình nền được gọi qua API. Bài cũng không xét miền pháp lý, không xét quan hệ giữa các văn bản và không có đầu ra từ chối trả lời.

### 2.4.2 CRAG

Yan và cộng sự (2024) tập trung vào trường hợp truy xuất thất bại, vì khi đó một bộ sinh tốt vẫn có thể cho kết quả sai. CRAG thêm một bộ đánh giá truy xuất nhẹ (T5-large đã fine-tune) vào giữa hai bước truy xuất và sinh. Bộ đánh giá chấm độ liên quan của từng tài liệu, rồi so với một ngưỡng trên và một ngưỡng dưới để chọn một trong ba hành động:

- Correct, khi ít nhất một tài liệu vượt ngưỡng trên: tài liệu được chia thành các dải tri thức (knowledge strip) gồm vài câu, dải nào không liên quan thì bỏ, các dải còn lại được nối lại.
- Incorrect, khi mọi tài liệu đều dưới ngưỡng dưới: bỏ các tài liệu đã truy xuất và tìm kiếm trên web. Câu hỏi được viết lại thành từ khoá, ưu tiên trang có thẩm quyền, rồi tinh lọc theo cùng cách trên.
- Ambiguous, các trường hợp còn lại: kết hợp cả hai nguồn. Theo bài, hành động trung gian này giúp giảm phụ thuộc vào độ chính xác của bộ đánh giá.

Sau đó một bộ sinh bất kỳ dùng tri thức đã tinh lọc, nên CRAG ghép được vào các phương pháp khác. Self-CRAG là CRAG ghép với Self-RAG. Khi dùng mô hình nền SelfRAG-LLaMA2-7b, CRAG hơn RAG 7,0% độ chính xác trên PopQA, 14,9% FactScore trên Biography và 36,6% độ chính xác trên PubHealth. Self-CRAG hơn Self-RAG 6,9% trên PopQA, 5,0% trên Biography và 2,4% trên PubHealth (Yan và cộng sự, 2024, Bảng 1).

CRAG tinh lọc ngữ cảnh ở cấp dải tri thức nhưng không kiểm tra các mệnh đề trong câu trả lời đã sinh. Tìm kiếm web cũng không phù hợp với đề tài, vì đề tài yêu cầu chỉ trích dẫn trong một kho luật xác định, và bài cũng thừa nhận web có thể đưa vào thông tin không đáng tin. Bài có nêu rằng hệ thống cần biết điều mình không trả lời được, nhưng hướng xử lý là đi tìm thêm tri thức chứ không phải từ chối trả lời.

### 2.4.3 CRITIC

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

Phần lớn cải thiện đến từ phản hồi bên ngoài: bỏ công cụ thì điểm gần như về lại mức ban đầu. Bài cho rằng LLM khó phân biệt điều mình biết và không biết nếu không có phản hồi ngoài, và tự sửa có thể làm kết quả kém đi ở một số tác vụ.

Sau CRITIC vẫn còn ảo giác khi công cụ không tìm được bằng chứng hữu ích hoặc mô hình hiểu sai bằng chứng. Lỗi còn lại chủ yếu là lỗi suy luận, từ chối trả lời và sửa sai, nên có công cụ chưa tự bảo đảm suy luận đúng. Bài ghi nhận từ chối khi thiếu bằng chứng là hành vi mong muốn, nhưng từ chối chỉ xuất hiện như một nhóm trong phân tích lỗi, không có cơ chế quyết định hay chỉ số đánh giá riêng. Các tác vụ của bài là hỏi đáp tổng quát, tổng hợp chương trình toán và giảm nội dung độc hại, không có suy luận trên hệ thống văn bản pháp luật có thứ bậc.

### 2.4.4 Giới hạn của tự sửa lỗi

J. Huang và cộng sự (2024) kiểm tra riêng trường hợp LLM tự sửa câu trả lời mà không có phản hồi bên ngoài và không được biết đáp án đúng. Trên các bộ đánh giá suy luận, cách tự sửa này không cải thiện kết quả, và có lúc làm kết quả kém đi vì mô hình đổi một câu trả lời đúng thành sai. Nhóm tác giả cho rằng một phần cải thiện báo cáo trong các nghiên cứu trước đến từ việc dùng nhãn đúng để quyết định khi nào dừng sửa.

Kết quả này cùng chiều với Bảng 2.2 và đặt ra một giới hạn cho đề tài. Bộ kiểm chứng của B3 và B4 có công cụ ngoài là tra Điều theo định danh trong kho, nhưng phần phán xét mệnh đề có được Điều đó hỗ trợ hay không vẫn do chính mô hình nền thực hiện. Công cụ ngoài vì vậy kiểm tra chắc chắn được phần trích dẫn (Điều có tồn tại, có hiệu lực không), còn phần suy luận vẫn là mô hình tự kiểm đầu ra của chính nó.

## 2.5 Tranh luận đa tác nhân

### 2.5.1 Phương pháp và kết quả

Chuỗi suy nghĩ hay tự kiểm tra đều chạy trên một thể hiện mô hình. Du và cộng sự (2024) đề xuất một hướng bổ sung, lấy cảm hứng từ quan niệm *Society of Mind*: nhiều thể hiện của mô hình cùng đề xuất và tranh luận để đi đến một câu trả lời chung. Mỗi tác nhân (một bản sao của cùng LLM) trả lời câu hỏi độc lập. Ở mỗi vòng tranh luận, câu trả lời của các tác nhân khác được ghép vào prompt, và mỗi tác nhân cập nhật câu trả lời của mình dựa trên đó. Quá trình lặp qua nhiều vòng. Bài không chứng minh được sự hội tụ, nhưng thực nghiệm cho thấy các mô hình thường đi đến một câu trả lời chung.

Phương pháp chỉ cần truy cập hộp đen và dùng cùng quy trình, cùng prompt cho mọi tác vụ. Bài nhận thấy prompt khuyến khích tác nhân giữ lời giải của mình lâu hơn thì tranh luận dài hơn và kết quả tốt hơn. Bảng 2.3 là kết quả với 3 tác nhân và 2 vòng.

**Bảng 2.3.** Kết quả trên ChatGPT (Du và cộng sự, 2024, Bảng 1 và 2).

| Phương pháp | Số học (%) | Toán phổ thông (%) | Tiểu sử | MMLU |
|---|---|---|---|---|
| Một tác nhân | 67,0 ± 4,7 | 77,0 ± 4,2 | 66,0 ± 2,2 | 63,9 ± 4,8 |
| Một tác nhân, tự phản tỉnh | 72,1 ± 4,5 | 75,0 ± 4,3 | 68,3 ± 2,9 | 57,7 ± 5,0 |
| Tranh luận | 81,8 ± 2,3 | 85,0 ± 3,5 | 73,8 ± 2,3 | 71,1 ± 4,6 |

Tự phản tỉnh không phải lúc nào cũng có lợi: trên MMLU và Toán phổ thông, điểm trung bình của nó thấp hơn một tác nhân. Theo bài, thông tin không chắc chắn thường bị các tác nhân bất đồng rồi loại khỏi câu trả lời.

### 2.5.2 Giới hạn khi áp dụng

Du và cộng sự (2024) ghi rõ tranh luận có thể hội tụ về một đáp án sai, trong khi các mô hình vẫn tự tin khẳng định đáp án đó đúng. Đồng thuận giữa các tác nhân vì vậy không thay được kiểm chứng. Chi phí cũng cao hơn nhiều so với một lượt sinh, và khi tranh luận dài, mô hình có xu hướng chỉ chú ý đến phần sinh gần nhất.

Thực nghiệm của bài không có bước truy xuất. Đề tài nêu thêm một giả định mà bài chưa kiểm tra: nếu các tác nhân cùng nhận một ngữ cảnh truy xuất sai, đồng thuận có thể chỉ củng cố sai lầm đó. Bản demo trước đây của đề tài đã gặp một trường hợp như vậy (ca C5). Câu hỏi nghiên cứu RQ2 xuất phát từ quan sát này, và thiết kế ở Chương 3 cho mỗi tác nhân tự viết truy vấn và tự truy xuất để giảm rủi ro đó.

## 2.6 Kiểm chứng trên pháp luật lao động Việt Nam

### 2.6.1 Phương pháp và kết quả

Nguyen và cộng sự (2026) nghiên cứu hỏi đáp pháp lý xuyên ngôn ngữ: người dùng hỏi bằng tiếng Anh trên kho văn bản tiếng Việt. Đây là công trình gần đề tài nhất về miền dữ liệu và cách kiểm chứng. Bộ đánh giá gồm 231 cặp hỏi đáp song ngữ về luật lao động, lấy từ VLegal-Bench và ALQAC, trong đó 75 câu được gán nhãn là tình huống khó. Kho truy xuất có 953 Điều từ Bộ luật Lao động và các văn bản hướng dẫn. Quy trình gồm bốn giai đoạn:

1. Truy xuất top-k Điều (k = 5) bằng BGE-M3.
2. Sinh câu trả lời có trích dẫn bằng Qwen3-8B.
3. Kiểm chứng hai tầng trên các mệnh đề đã tách, bằng GPT-4o-mini. Tầng cổng trích dẫn dùng quy tắc: Điều được trích có nằm trong top-k đã truy xuất không, và mệnh đề có bỏ qua tín hiệu nghĩa vụ hoặc ngoại lệ trong đoạn đó không. Tầng suy luận bao hàm (NLI) phân loại mệnh đề là được hỗ trợ, mâu thuẫn hoặc đoạn không đề cập.
4. Sửa một lượt với lỗi trích dẫn và mệnh đề mâu thuẫn. Bài cố ý không sửa lỗi thiếu điều kiện, vì viết lại khi không có đoạn hỗ trợ trực tiếp có thể tạo ra sai lệch mới.

Truy xuất trực tiếp từ tiếng Anh đạt R@5 = 0,358 với truy xuất dày đặc, trong khi truy xuất thưa chỉ đạt 0,032. Bước sửa tăng độ bảo toàn trích dẫn thêm 0,022–0,034 ở cấp hệ thống nhưng không cải thiện đáng tin cậy ở các chiều còn lại, và độ hỗ trợ của mệnh đề còn hơi giảm trên các hệ thống xuất tiếng Anh. Đánh giá của hai người trên 27 câu không khớp hoàn toàn với điểm tự động: Factual Grounding do người chấm tương quan nghịch với Support Preservation tự động (ρ = −0,345).

### 2.6.2 Giới hạn và khác biệt với đề tài

Bài tự nêu ba giới hạn. Dữ liệu chỉ thuộc một lĩnh vực. Bộ chấm dùng cùng mô hình với các thành phần của pipeline nên không độc lập. Bám sát bằng chứng không đồng nghĩa với đúng pháp luật, vì một hệ thống có thể truy xuất sai Điều rồi trả lời rất trung thành với Điều đó. Nhận định cuối trùng với câu hỏi nghiên cứu RQ1 của đề tài: trích dẫn đúng có bảo đảm suy luận đúng không.

Đề tài khác công trình này ở năm điểm. Toàn bộ câu hỏi và văn bản của đề tài là tiếng Việt, trong khi bài chỉ dùng tiếng Việt ở một cấu hình tham chiếu. Đề tài gồm bốn văn bản có quan hệ luật chung và luật chuyên ngành, kèm nhóm tình huống xung đột, còn bài không đặt vấn đề này. Bộ kiểm chứng của đề tài tra Điều theo định danh trong kho, độc lập với kết quả truy xuất, trong khi cổng trích dẫn của bài chỉ kiểm Điều có nằm trong top-k đã truy xuất hay không. Đề tài có tranh luận đa tác nhân và cổng quyết định từ chối khi thiếu căn cứ, bài không có hai thành phần này. Cuối cùng, bộ chấm của đề tài dùng mô hình giám khảo khác họ với mô hình chính và tách khỏi bộ kiểm chứng bên trong pipeline.

## 2.7 Quan hệ giữa luật chung và luật chuyên ngành

### 2.7.1 Quy định về áp dụng trong bốn văn bản

Đề tài làm việc trên Bộ luật Dân sự 2015 (BLDS), Luật Thương mại 2005 (LTM), Luật Doanh nghiệp 2020 (LDN) và Bộ luật Lao động 2019 (BLLĐ). Các văn bản này tự quy định thứ tự áp dụng giữa chúng. Khoản 1 Điều 4 BLDS xác định "Bộ luật này là luật chung điều chỉnh các quan hệ dân sự", và khoản 3 cùng Điều quy định: "Trường hợp luật khác có liên quan không quy định hoặc có quy định nhưng vi phạm khoản 2 Điều này thì quy định của Bộ luật này được áp dụng."

Phía luật chuyên ngành, khoản 2 và khoản 3 Điều 4 LTM quy định: "Hoạt động thương mại đặc thù được quy định trong luật khác thì áp dụng quy định của luật đó" và "Hoạt động thương mại không được quy định trong Luật thương mại và trong các luật khác thì áp dụng quy định của Bộ luật dân sự". Điều 3 LDN quy định: "Trường hợp luật khác có quy định đặc thù về việc thành lập, tổ chức quản lý, tổ chức lại, giải thể và hoạt động có liên quan của doanh nghiệp thì áp dụng quy định của luật đó." Từ các quy định này, đề tài coi BLDS là luật chung, còn LTM, LDN và BLLĐ là luật chuyên ngành cho quan hệ thương mại, doanh nghiệp và lao động tương ứng.

### 2.7.2 Hai dạng xung đột trong bộ dữ liệu kiểm thử

Từ các quy định trên có hai dạng tình huống mà mô hình phải xử lý đúng chiều. Ở dạng thứ nhất, luật chuyên ngành có quy định riêng khác BLDS và phải được áp dụng. Ví dụ, Điều 301 LTM giới hạn mức phạt vi phạm hợp đồng "không quá 8% giá trị phần nghĩa vụ hợp đồng bị vi phạm", trong khi khoản 2 Điều 418 BLDS để mức phạt do các bên thoả thuận, "trừ trường hợp luật liên quan có quy định khác". Tương tự, Điều 319 LTM quy định thời hiệu khởi kiện tranh chấp thương mại là hai năm, còn Điều 429 BLDS quy định thời hiệu khởi kiện về hợp đồng là 03 năm. Ở dạng thứ hai, luật chuyên ngành không quy định hoặc dẫn chiếu sang pháp luật dân sự, nên BLDS lấp chỗ trống theo khoản 3 Điều 4 BLDS và khoản 3 Điều 4 LTM.

Áp dụng sai chiều ở một trong hai dạng là lỗi E4 trong hệ thống phân loại lỗi của đề tài. Khối ④ của khung đề xuất kiểm tra thứ bậc ở cấp văn bản: nếu bản nháp dựa vào Điều BLDS trong khi quan hệ thuộc luật chuyên ngành, khối này tìm trong luật chuyên ngành tương ứng xem có Điều điều chỉnh cùng vấn đề không. Khối ④ không dùng bảng cặp xung đột viết tay, vì nhóm tình huống xung đột của bộ test được soạn từ chính bảng đó. Chi tiết ở Chương 3.

## 2.8 Từ chối có chọn lọc

### 2.8.1 Khái niệm và chỉ số

Trong bài toán dự đoán có chọn lọc (selective prediction), hệ thống được phép không trả lời. Geifman và El-Yaniv (2017) mô tả một bộ phân loại có chọn lọc gồm hai phần: bộ dự đoán và một hàm chọn quyết định có đưa ra dự đoán hay không. Hai đại lượng cơ bản là độ phủ (coverage), tức tỷ lệ đầu vào được trả lời, và rủi ro chọn lọc (selective risk), tức tỷ lệ sai trên các đầu vào được trả lời. Hạ ngưỡng của hàm chọn thì độ phủ tăng và rủi ro thường tăng theo. Đường cong rủi ro theo độ phủ cho thấy toàn bộ sự đánh đổi này thay vì một điểm duy nhất. Kamath và cộng sự (2020) áp dụng khung này vào hỏi đáp và cho thấy độ tự tin của chính mô hình hỏi đáp là tín hiệu kém để quyết định từ chối khi dữ liệu kiểm thử khác phân phối huấn luyện.

Đề tài khác bài toán chuẩn ở một điểm: một số tình huống trong bộ test được thiết kế để phải từ chối, vì dữ kiện quyết định đã bị xoá. Vì vậy, ngoài độ phủ và độ chính xác chọn lọc (Selective Accuracy, tỷ lệ đúng trên các câu đã trả lời), đề tài đo thêm hai tỷ lệ lỗi. Tỷ lệ chấp nhận sai (FAR) là tỷ lệ câu đã trả lời trong số các tình huống phải từ chối. Tỷ lệ từ chối sai (FRR) là tỷ lệ câu bị từ chối trong số các tình huống trả lời được. Câu hỏi nghiên cứu RQ4 và giả thuyết H4 hỏi cổng quyết định có giảm được FAR mà không làm FRR tăng quá nhiều hay không.

### 2.8.2 Từ chối trong các công trình nền

Không công trình nào ở mục 2.4 đến 2.6 coi từ chối là một đầu ra được thiết kế và đánh giá riêng. Self-RAG và tranh luận đa tác nhân không có đầu ra từ chối. CRAG xử lý trường hợp thiếu tri thức bằng cách tìm thêm trên web. CRITIC ghi nhận từ chối là hành vi mong muốn nhưng chỉ xếp nó vào một nhóm trong phân tích lỗi. Nguyen và cộng sự (2026) chọn không sửa khi thiếu đoạn hỗ trợ, nhưng không cho hệ thống từ chối trả lời. Trong miền pháp lý, một câu trả lời sai khi thiếu căn cứ gây hại nhiều hơn một lời từ chối. Dahl và cộng sự (2024) nhận định rủi ro của ảo giác pháp lý lớn nhất với chính những người cần LLM nhất, là người tự tham gia tố tụng hoặc không có điều kiện tiếp cận dịch vụ pháp lý, vì họ khó tự nhận ra câu trả lời sai. Đề tài vì vậy đưa từ chối thành một khối riêng của khung đề xuất (khối ⑥) và đo nó bằng các chỉ số ở mục 2.8.1.

## 2.9 Mô hình ngôn ngữ làm giám khảo

### 2.9.1 Giám khảo LLM và các thiên lệch

Chấm tay mọi câu trả lời của nhiều cấu hình là không khả thi với một người làm đề tài, nên đề tài dùng LLM làm giám khảo. Zheng và cộng sự (2023) cho thấy GPT-4 làm giám khảo đạt mức đồng ý với chuyên gia trên 80%, ngang mức đồng ý giữa hai người chấm với nhau. Bài cũng chỉ ra ba thiên lệch của giám khảo LLM: thiên lệch vị trí (ưu tiên câu trả lời đặt trước), thiên lệch độ dài (ưu tiên câu trả lời dài hơn) và thiên lệch tự đề cao (ưu tiên câu trả lời do chính mô hình đó sinh ra).

Thiết kế chấm điểm của đề tài tránh ba thiên lệch này như sau. Mỗi câu trả lời được chấm riêng so với đáp án chuẩn, không so hai câu trả lời với nhau, nên không có thiên lệch vị trí. Giám khảo (DeepSeek) khác họ với mô hình chính (Gemini), để giảm thiên lệch tự đề cao. Mọi cấu hình đi qua cùng một bước chuẩn hoá đầu ra trước khi chấm, để giám khảo không nhận ra cấu hình qua định dạng. Thiên lệch độ dài thì chưa loại được: trên tập dev, phần mệnh đề và kết luận của B2 và B4 dài hơn của B1 khoảng 40% (trung vị 739 và 725 ký tự so với 523). Đề tài kiểm tra ảnh hưởng này gián tiếp qua bước đo độ khớp với người ở mục 2.9.2.

### 2.9.2 Đo độ khớp giữa giám khảo và người chấm

Tỷ lệ đồng ý thô giữa hai người chấm có thể cao chỉ vì một nhãn chiếm đa số. Cohen (1960) đề xuất hệ số kappa để trừ phần đồng ý do ngẫu nhiên:

κ = (p_o − p_e) / (1 − p_e)

trong đó p_o là tỷ lệ đồng ý quan sát được và p_e là tỷ lệ đồng ý kỳ vọng nếu hai người chấm gán nhãn độc lập theo phân bố nhãn riêng của mỗi người. κ = 1 khi đồng ý hoàn toàn, κ = 0 khi đồng ý không hơn ngẫu nhiên. Khi một nhãn chiếm gần hết mẫu, p_e tiến gần 1 và κ dao động mạnh dù tỷ lệ đồng ý thô cao, nên đề tài báo cáo cả hai số. Đề tài đo độ khớp trên hai mẫu chấm mù: 50 cặp mệnh đề và Điều để kiểm tra nhãn NLI, và 30 câu trả lời để kiểm tra nhãn đúng sai của suy luận.

## 2.10 Đối chiếu các công trình và ánh xạ sang cấu hình thực nghiệm

### 2.10.1 Đối chiếu các công trình

Bảng 2.4 đối chiếu năm công trình theo những đặc điểm đề tài quan tâm.

**Bảng 2.4.** Đối chiếu các công trình theo những đặc điểm mà đề tài quan tâm.

| Công trình | Kiểm chứng độc lập với mô hình | Tranh luận đa tác nhân | Miền pháp lý | Luật Việt Nam | Kiểm cấp mệnh đề | Từ chối là đầu ra được thiết kế |
|---|---|---|---|---|---|---|
| Self-RAG | Không | Không | Không | Không | Một phần (cấp đoạn sinh) | Không |
| CRAG | Một phần (chỉ đánh giá truy xuất) | Không | Không | Không | Không | Không |
| CRITIC | Có (công cụ ngoài) | Không | Không | Không | Một phần | Không (chỉ gặp trong phân tích lỗi) |
| Tranh luận đa tác nhân | Không | Có | Không | Không | Không | Không |
| Nguyen và cộng sự (2026) | Một phần (cổng quy tắc, NLI) | Không | Có | Một phần (chủ yếu truy vấn tiếng Anh) | Có | Không |
| Đề tài (theo thiết kế) | Một phần (tra Điều độc lập, NLI do mô hình nền) | Có | Có | Có | Có | Có |

Dòng cuối mô tả thiết kế của đề tài, không phải kết quả. Cột kiểm chứng độc lập ghi "một phần" vì lý do ở mục 2.4.4: công cụ tra Điều độc lập với đường sinh, nhưng phán xét NLI bên trong pipeline vẫn do Gemini làm. Các thành phần này có thực sự cải thiện suy luận hay không là nội dung thực nghiệm ở Chương 4, và kết quả có thể ủng hộ hoặc không ủng hộ giả thuyết.

### 2.10.2 Mô phỏng bằng prompt

Đề tài không cài đặt lại mã nguồn gốc của các công trình mà mô phỏng nguyên lý của chúng bằng prompt trên cùng một mô hình nền, vì ba lý do. So sánh công bằng đòi hỏi các cấu hình chỉ khác nhau ở cơ chế cần đánh giá, còn dùng mô hình khác nhau sẽ lẫn tác động của mô hình với tác động của cơ chế. Self-RAG cần huấn luyện lại mô hình, không làm được khi mô hình nền được gọi qua API. CRAG và CRITIC dùng tìm kiếm web, không phù hợp với yêu cầu chỉ trích dẫn trong kho luật.

Do đó các cấu hình B1+, B2, B3 đại diện cho nguyên lý, không phải bản tái tạo của các công trình gốc, và kết quả thực nghiệm của đề tài không dùng được để kết luận về hiệu năng của chính các phương pháp gốc. Bảng 2.5 nêu những gì được giữ lại và lược bỏ.

**Bảng 2.5.** Ánh xạ từ công trình gốc sang cấu hình thực nghiệm.

| Cấu hình | Công trình | Giữ lại | Lược bỏ hoặc thay đổi |
|---|---|---|---|
| B1+ | Self-RAG, CRAG | Một lượt mô hình tự rà soát sau bản nháp: đánh dấu đoạn trích không liên quan (tương ứng IsRel và bước lọc của CRAG), đánh dấu mệnh đề thiếu căn cứ (tương ứng IsSup), rồi viết lại nếu có vấn đề | Reflection token và huấn luyện lại; truy xuất thích ứng; beam search cấp đoạn; bộ đánh giá T5; tìm kiếm web. Thêm cờ từ chối, vốn không có trong hai bài gốc, để mọi cấu hình có cùng định dạng đầu ra |
| B2 | Tranh luận đa tác nhân | 3 tác nhân, 2 vòng; ở vòng 2 mỗi tác nhân đọc lập luận của hai tác nhân kia rồi cập nhật | Tác nhân có vai trò khác nhau (luật chung, luật chuyên ngành, phản biện) thay vì các bản sao giống hệt; mỗi tác nhân tự viết truy vấn và tự truy xuất; một tác nhân tổng hợp viết câu trả lời cuối thay vì chờ hội tụ. Tổng cộng 10 lượt gọi mô hình mỗi tình huống |
| B3 | CRITIC | Vòng kiểm chứng bằng công cụ ngoài rồi sửa, tối đa K = 2 vòng | Công cụ là tra Điều theo định danh trong kho và kiểm tra bằng code (Điều có tồn tại, có hiệu lực tại ngày xảy ra không), thay cho Google hay trình thông dịch; kiểm ở cấp mệnh đề bằng NLI có câu trích nguyên văn |

B1+ có một điểm cần lưu ý. Về bản chất, một lượt tự rà soát không có công cụ gần với biến thể CRITIC w/o Tool hơn là với Self-RAG đầy đủ, vốn đã được huấn luyện cho việc phê bình. Nếu B1+ không cải thiện so với B1 thì chỉ kết luận được về tự phản tỉnh bằng prompt, không phải về Self-RAG.

### 2.10.3 Những điểm đề tài kế thừa

Từ các công trình trên, đề tài rút ra bốn điểm cho thiết kế ở Chương 3. Kiểm chứng cần nguồn độc lập với đường sinh, vì kết quả của CRITIC (Bảng 2.2) và của J. Huang và cộng sự (2024) cho thấy tự sửa mà không có phản hồi ngoài cải thiện rất ít. Đồng thuận không phải là bằng chứng, vì tranh luận có thể hội tụ về đáp án sai, nên trong khung đề xuất, tranh luận được đặt trước một tầng kiểm chứng. Sửa trích dẫn chưa đủ để sửa suy luận: Nguyen và cộng sự (2026) cho thấy bước sửa chủ yếu cải thiện đúng chiều trích dẫn mà nó nhắm tới, nên đề tài chấm riêng trích dẫn, mệnh đề và suy luận. Bộ chấm phải độc lập với pipeline, vì bộ chấm dùng chung mô hình có thể ưu ái chính đầu ra của nó (Zheng và cộng sự, 2023) và điểm tự động có thể không khớp đánh giá của người (Nguyen và cộng sự, 2026). Đề tài vì vậy dùng giám khảo khác họ và đo độ khớp với người chấm.

## 2.11 Tiểu kết

Chương này đã trình bày hiện tượng ảo giác của LLM, mức độ của nó trong miền pháp lý, và các kỹ thuật truy xuất, kiểm chứng mệnh đề, trích dẫn. Năm công trình nền cho thấy mỗi hướng (tự phản tỉnh, sửa truy xuất, kiểm chứng bằng công cụ, tranh luận, kiểm chứng trên luật Việt Nam) đều có giới hạn khi đưa vào suy luận pháp lý. Chưa công trình nào trong số đó kết hợp đồng thời kiểm chứng tra Điều độc lập, tranh luận đa tác nhân, kiểm tra thứ bậc văn bản pháp luật và cơ chế từ chối trên pháp luật Việt Nam. Chương 3 trình bày khung đề xuất B4, bộ dữ liệu kiểm thử và cách chấm điểm.

## Tài liệu tham khảo của chương

*Khi ghép vào khoá luận, các mục dưới đây đưa vào phần B (Tài liệu tham khảo, tiếng nước ngoài) của danh mục chung, xếp theo ABC. Bốn văn bản luật được trích ở mục 2.7 đưa vào phần A (Văn bản quy phạm pháp luật).*

**A. Văn bản quy phạm pháp luật**

1. Bộ luật Dân sự (Luật số 91/2015/QH13) ngày 24/11/2015.
2. Bộ luật Lao động (Luật số 45/2019/QH14) ngày 20/11/2019.
3. Luật Doanh nghiệp (Luật số 59/2020/QH14) ngày 17/6/2020.
4. Luật Thương mại (Luật số 36/2005/QH11) ngày 14/6/2005.

**B. Tài liệu tham khảo (tiếng nước ngoài)**

Asai, A., Wu, Z., Wang, Y., Sil, A., & Hajishirzi, H. (2024). Self-RAG: Learning to retrieve, generate, and critique through self-reflection. In *The Twelfth International Conference on Learning Representations (ICLR 2024)*. arXiv:2310.11511.

Bowman, S. R., Angeli, G., Potts, C., & Manning, C. D. (2015). A large annotated corpus for learning natural language inference. In *Proceedings of the 2015 Conference on Empirical Methods in Natural Language Processing* (pp. 632–642). Association for Computational Linguistics.

Cohen, J. (1960). A coefficient of agreement for nominal scales. *Educational and Psychological Measurement, 20*(1), 37–46.

Dahl, M., Magesh, V., Suzgun, M., & Ho, D. E. (2024). Large legal fictions: Profiling legal hallucinations in large language models. *Journal of Legal Analysis, 16*(1), 64–93. https://doi.org/10.1093/jla/laae003

Du, Y., Li, S., Torralba, A., Tenenbaum, J. B., & Mordatch, I. (2024). Improving factuality and reasoning in language models through multiagent debate. In *Proceedings of the 41st International Conference on Machine Learning (ICML 2024)*. arXiv:2305.14325.

Gao, T., Yen, H., Yu, J., & Chen, D. (2023). Enabling large language models to generate text with citations. In *Proceedings of the 2023 Conference on Empirical Methods in Natural Language Processing* (pp. 6465–6488). Association for Computational Linguistics.

Geifman, Y., & El-Yaniv, R. (2017). Selective classification for deep neural networks. In *Advances in Neural Information Processing Systems 30 (NeurIPS 2017)*. arXiv:1705.08500.

Gou, Z., Shao, Z., Gong, Y., Shen, Y., Yang, Y., Duan, N., & Chen, W. (2024). CRITIC: Large language models can self-correct with tool-interactive critiquing. In *The Twelfth International Conference on Learning Representations (ICLR 2024)*. arXiv:2305.11738.

Huang, J., Chen, X., Mishra, S., Zheng, H. S., Yu, A. W., Song, X., & Zhou, D. (2024). Large language models cannot self-correct reasoning yet. In *The Twelfth International Conference on Learning Representations (ICLR 2024)*. arXiv:2310.01798.

Huang, L., Yu, W., Ma, W., Zhong, W., Feng, Z., Wang, H., Chen, Q., Peng, W., Feng, X., Qin, B., & Liu, T. (2025). A survey on hallucination in large language models: Principles, taxonomy, challenges, and open questions. *ACM Transactions on Information Systems, 43*(2). https://doi.org/10.1145/3703155

Kamath, A., Jia, R., & Liang, P. (2020). Selective question answering under domain shift. In *Proceedings of the 58th Annual Meeting of the Association for Computational Linguistics* (pp. 5684–5696). Association for Computational Linguistics.

Lewis, P., Perez, E., Piktus, A., Petroni, F., Karpukhin, V., Goyal, N., Küttler, H., Lewis, M., Yih, W., Rocktäschel, T., Riedel, S., & Kiela, D. (2020). Retrieval-augmented generation for knowledge-intensive NLP tasks. In *Advances in Neural Information Processing Systems 33 (NeurIPS 2020)* (pp. 9459–9474).

Magesh, V., Surani, F., Dahl, M., Suzgun, M., Manning, C. D., & Ho, D. E. (2025). Hallucination-free? Assessing the reliability of leading AI legal research tools. *Journal of Empirical Legal Studies, 22*(2), 216–242. https://doi.org/10.1111/jels.12413

Min, S., Krishna, K., Lyu, X., Lewis, M., Yih, W., Koh, P. W., Iyyer, M., Zettlemoyer, L., & Hajishirzi, H. (2023). FActScore: Fine-grained atomic evaluation of factual precision in long form text generation. In *Proceedings of the 2023 Conference on Empirical Methods in Natural Language Processing* (pp. 12076–12100). Association for Computational Linguistics.

Nguyen, M. C., El-Haj, M., Nguyen, H. T., Knight, D., & Rayson, P. (2026). Cross-lingual legal QA for Vietnamese labour law: Retrieval, translation, and verifier-guided correction. In *Proceedings of the Natural Legal Language Processing Workshop (NLLP 2026) at EMNLP 2026*. arXiv:2609.27376.

Yan, S.-Q., Gu, J.-C., Zhu, Y., & Ling, Z.-H. (2024). Corrective retrieval augmented generation. arXiv:2401.15884.

Zheng, L., Chiang, W.-L., Sheng, Y., Zhuang, S., Wu, Z., Zhuang, Y., Lin, Z., Li, Z., Li, D., Xing, E. P., Zhang, H., Gonzalez, J. E., & Stoica, I. (2023). Judging LLM-as-a-judge with MT-Bench and Chatbot Arena. In *Advances in Neural Information Processing Systems 36 (NeurIPS 2023), Datasets and Benchmarks Track*.
