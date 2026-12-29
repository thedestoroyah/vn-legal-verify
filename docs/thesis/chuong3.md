# CHƯƠNG 3. CƠ SỞ LÝ THUYẾT

Chương này trình bày các khái niệm và phương pháp làm cơ sở cho khung đề xuất ở Chương 4 và cách đánh giá ở Chương 5.

## 3.1 Mô hình ngôn ngữ lớn và hiện tượng ảo giác

Mô hình ngôn ngữ lớn (LLM) sinh văn bản bằng cách dự đoán lần lượt từng token dựa trên các token đứng trước. Cách sinh này cho văn bản trôi chảy, nhưng không có cơ chế nào bảo đảm nội dung đúng với sự thật hay với tài liệu được cung cấp. Văn bản nghe hợp lý mà sai sự thật hoặc không có căn cứ được gọi là ảo giác (hallucination).

L. Huang và cộng sự (2025) chia ảo giác của LLM thành hai nhóm. Ảo giác về sự thật (factuality hallucination) là nội dung mâu thuẫn với sự thật có thể kiểm chứng, hoặc là sự việc bịa ra. Ảo giác về độ trung thành (faithfulness hallucination) là nội dung lệch khỏi chỉ dẫn của người dùng, khỏi ngữ cảnh được cung cấp, hoặc tự mâu thuẫn trong chính lập luận của mô hình. Cách chia này quan trọng với đề tài vì một câu trả lời pháp lý có thể sai theo cả hai kiểu: trích một Điều không tồn tại (sai sự thật), hoặc trích đúng Điều có trong đoạn truy xuất nhưng rút ra kết luận mà Điều đó không nói (không trung thành với nguồn).

## 3.2 Truy xuất tăng cường sinh văn bản

### 3.2.1 Nguyên lý

Truy xuất tăng cường sinh văn bản (Retrieval-Augmented Generation, RAG) bổ sung tri thức bên ngoài cho LLM (Lewis và cộng sự, 2020). Với đầu vào x, bộ truy xuất lấy k đoạn văn liên quan nhất từ một kho tài liệu, rồi bộ sinh tạo đầu ra y dựa trên x và các đoạn đó. Trong đề tài, kho gồm bốn văn bản luật đang được xét và Bộ luật Lao động 2012 đã hết hiệu lực, đều tách đến cấp Khoản. Bộ truy xuất lai kế thừa từ dự án công nghệ thông tin (mục 4.2.1), kết hợp BM25 (Robertson & Zaragoza, 2009), BGE-M3 (Chen và cộng sự, 2024) và bộ xếp hạng lại, có lọc theo ngày hiệu lực. Mọi cấu hình có truy xuất đều dùng k = 5 cho mỗi lượt truy xuất, trừ một lần chạy bổ sung của RAG cơ bản với k = 11 (mục 5.9).

### 3.2.2 Hai điểm yếu của RAG cơ bản

RAG giảm việc mô hình chỉ dựa vào tri thức đã học, nhưng còn hai điểm yếu. Thứ nhất, bộ sinh phụ thuộc chặt vào kết quả truy xuất: truy xuất sai thì một bộ sinh tốt vẫn có thể trả lời sai (Yan và cộng sự, 2024). Thứ hai, RAG cơ bản không kiểm tra câu trả lời có thật sự được tài liệu hỗ trợ hay không (Asai và cộng sự, 2024). Kết quả của Magesh và cộng sự (2025) ở mục 2.1 cho thấy hai điểm yếu này vẫn còn trong các sản phẩm thương mại.

Các công trình ở mục 2.2 đến 2.4 xử lý những điểm yếu đó ở bốn vị trí trong quy trình. Ở bước truy xuất, CRAG đánh giá và sửa ngữ cảnh trước khi sinh, còn Self-RAG để mô hình tự quyết định khi nào cần truy xuất. Trong lúc sinh, Self-RAG để mô hình tự chấm từng đoạn rồi chọn đoạn tốt nhất. Sau bước sinh, câu trả lời được kiểm chứng rồi sửa, bằng công cụ ngoài (CRITIC) hoặc bằng một bộ kiểm chứng riêng (Nguyen và cộng sự, 2026). Cuối cùng, nhiều tác nhân có thể phản biện lập luận của nhau trước khi chốt câu trả lời (tranh luận đa tác nhân).

## 3.3 Kiểm chứng mệnh đề và trích dẫn

### 3.3.1 Suy luận ngôn ngữ tự nhiên

Bài toán suy luận ngôn ngữ tự nhiên (Natural Language Inference, NLI) xét quan hệ giữa một câu tiền đề và một câu giả thuyết. Bowman và cộng sự (2015) dùng ba nhãn: tiền đề kéo theo giả thuyết (entailment), mâu thuẫn với giả thuyết (contradiction), hoặc không đủ để kết luận (neutral). Kiểm chứng câu trả lời pháp lý có thể đưa về bài toán này, với tiền đề là văn bản Điều luật hoặc dữ kiện của tình huống, và giả thuyết là một mệnh đề trong câu trả lời. Đề tài dùng ba nhãn tương ứng là được hỗ trợ (supported), mâu thuẫn (contradicted) và không đủ căn cứ (not_enough).

Đề tài dùng chính LLM làm bộ NLI thay vì một mô hình NLI cỡ nhỏ. Lý do là các mô hình cỡ nhỏ cần tinh chỉnh trên dữ liệu có nhãn và phần lớn giới hạn 512 token, trong khi một số Điều luật dài hơn. Đề tài không đo riêng các mô hình này. Đổi lại, nhãn của LLM có thể sai mà không có dấu hiệu gì, nên đề tài bắt LLM trích nguyên văn câu làm bằng chứng, và dùng mã kiểm tra câu trích có thật trong Điều hoặc trong dữ kiện. Câu trích không tìm thấy thì nhãn bị hạ xuống "không đủ căn cứ".

### 3.3.2 Phân rã mệnh đề và độ trung thực

Một câu trả lời dài thường đúng một phần và sai một phần, nên chấm cả câu là một nhãn đúng hoặc sai sẽ mất thông tin. Min và cộng sự (2023) đề xuất FActScore: tách văn bản thành các sự kiện nguyên tử (atomic fact), kiểm từng sự kiện với một nguồn tri thức, rồi tính tỉ lệ sự kiện được nguồn hỗ trợ. Đề tài dùng cùng ý tưởng ở cấp mệnh đề. Trong khoá luận, mệnh đề (claim) là một ý khẳng định nhỏ trong câu trả lời, có thể tách riêng để đối chiếu với điều luật hoặc dữ kiện của tình huống xem có căn cứ hay không. F_claim là tỉ lệ mệnh đề được hỗ trợ trong câu trả lời. Chỉ số này được dùng ở hai nơi tách biệt nhau. Bộ kiểm chứng bên trong cấu hình B3, B4 tính F_claim nội bộ để quyết định sửa hay từ chối, còn bộ chấm tính F_claim của mọi cấu hình bằng một mô hình giám khảo khác (mục 3.6).

### 3.3.3 Đánh giá trích dẫn

Gao và cộng sự (2023) xây dựng bộ đánh giá ALCE cho câu trả lời có trích dẫn, đo hai chiều: độ phủ trích dẫn (citation recall) là mỗi phát biểu có được các nguồn đã trích hỗ trợ đầy đủ không, và độ chính xác trích dẫn (citation precision) là mỗi nguồn được trích có liên quan đến phát biểu không (không đòi tập trích dẫn tối thiểu). ALCE đo hai chỉ số này bằng mô hình NLI. Đề tài đo theo cách khác, vì bộ dữ liệu kiểm thử có sẵn danh sách Điều căn cứ chuẩn cho từng tình huống: Citation Precision là tỉ lệ Điều được trích nằm trong danh sách chuẩn (hoặc trong danh sách Điều được phép trích), Citation Recall là tỉ lệ Điều chuẩn có được trích. Cách đo bằng mã này không phụ thuộc vào một mô hình, nhưng chỉ biết Điều được trích có đúng không, không biết nội dung có được Điều đó hỗ trợ không. Phần nội dung do F_claim đảm nhận.

## 3.4 Quan hệ giữa luật chung và luật chuyên ngành

### 3.4.1 Quy định về áp dụng trong bốn văn bản

Đề tài làm việc trên Bộ luật Dân sự 2015 (BLDS), Luật Thương mại 2005 (LTM), Luật Doanh nghiệp 2020 (LDN) và Bộ luật Lao động 2019 (BLLĐ). BLDS tự xác định là luật chung và LTM có điều khoản dẫn về BLDS. LDN chỉ nhường cho quy định đặc thù của luật khác, còn BLLĐ không có điều khoản tương ứng. Khoản 1 Điều 4 BLDS xác định "Bộ luật này là luật chung điều chỉnh các quan hệ dân sự", và khoản 3 cùng Điều quy định: "Trường hợp luật khác có liên quan không quy định hoặc có quy định nhưng vi phạm khoản 2 Điều này thì quy định của Bộ luật này được áp dụng."

Phía luật chuyên ngành, khoản 2 và khoản 3 Điều 4 LTM quy định: "Hoạt động thương mại đặc thù được quy định trong luật khác thì áp dụng quy định của luật đó" và "Hoạt động thương mại không được quy định trong Luật thương mại và trong các luật khác thì áp dụng quy định của Bộ luật dân sự". Điều 3 LDN quy định: "Trường hợp luật khác có quy định đặc thù về việc thành lập, tổ chức quản lý, tổ chức lại, giải thể và hoạt động có liên quan của doanh nghiệp thì áp dụng quy định của luật đó." Theo phạm vi điều chỉnh của từng luật và khoản 2, 3 Điều 4 BLDS, đề tài coi BLDS là luật chung, còn LTM, LDN và BLLĐ là luật chuyên ngành cho quan hệ thương mại, doanh nghiệp và lao động tương ứng.

"Thứ bậc" trong khoá luận là thứ tự ưu tiên áp dụng, không phải thứ bậc hiệu lực pháp lý, vì cả bốn văn bản đều do Quốc hội ban hành. Điểm khó là LTM được ban hành năm 2005, trước BLDS 2015. Nếu chỉ dùng quy tắc ưu tiên văn bản ban hành sau ở khoản 3 Điều 156 Luật Ban hành văn bản quy phạm pháp luật 2015, BLDS có thể được ưu tiên. Đề tài không chọn cách đọc này, vì chính BLDS dành chỗ cho luật khác: khoản 2, 3 Điều 4 chỉ áp dụng BLDS khi luật liên quan không quy định hoặc quy định trái nguyên tắc cơ bản. Từ 01/3/2027, khoản 4 Điều 68 Luật Văn bản quy phạm pháp luật số 32/2026/QH16 đặt quy định cụ thể hơn theo ngành, lĩnh vực lên trước văn bản ban hành sau, cùng hướng với cách đề tài đã chọn.

### 3.4.2 Hai dạng xung đột trong bộ dữ liệu kiểm thử

Từ các quy định trên có hai dạng tình huống mà mô hình phải xử lý đúng chiều. Ở dạng thứ nhất, luật chuyên ngành có quy định riêng khác BLDS và phải được áp dụng. Ví dụ, Điều 301 LTM giới hạn mức phạt vi phạm hợp đồng "không quá 8% giá trị phần nghĩa vụ hợp đồng bị vi phạm", trong khi khoản 2 Điều 418 BLDS để mức phạt do các bên thoả thuận, "trừ trường hợp luật liên quan có quy định khác". Tương tự, Điều 319 LTM quy định thời hiệu khởi kiện tranh chấp thương mại là hai năm, còn Điều 429 BLDS quy định thời hiệu khởi kiện về hợp đồng là 03 năm. Ở dạng thứ hai, luật chuyên ngành không quy định hoặc dẫn chiếu sang pháp luật dân sự, nên BLDS lấp chỗ trống theo khoản 3 Điều 4 BLDS và khoản 3 Điều 4 LTM.

Áp dụng sai chiều là dạng lỗi mà nhóm xung đột nhắm tới. Mã lỗi E4 của đề tài rộng hơn: mọi câu suy luận sai ở nhóm này đều nhận E4 nếu không có lỗi ưu tiên cao hơn (mục 4.5.3). Khối ④ của khung đề xuất kiểm tra thứ bậc ở cấp văn bản: nếu bản nháp dựa vào Điều BLDS trong khi quan hệ thuộc luật chuyên ngành, khối này tìm trong luật chuyên ngành tương ứng xem có Điều điều chỉnh cùng vấn đề không. Khối ④ không dùng bảng cặp xung đột viết tay, vì nhóm tình huống xung đột của bộ dữ liệu kiểm thử được soạn từ chính bảng đó. Chi tiết ở mục 4.4.4.

## 3.5 Từ chối có chọn lọc

### 3.5.1 Khái niệm và chỉ số

Trong bài toán dự đoán có chọn lọc (selective prediction), hệ thống được phép không trả lời. Geifman và El-Yaniv (2017) mô tả một bộ phân loại có chọn lọc gồm hai phần: bộ dự đoán và một hàm chọn quyết định có đưa ra dự đoán hay không. Hai đại lượng cơ bản là độ phủ (coverage), tức tỉ lệ đầu vào được trả lời, và rủi ro chọn lọc (selective risk), tức tỉ lệ sai trên các đầu vào được trả lời. Hạ ngưỡng của hàm chọn thì độ phủ tăng và rủi ro thường tăng theo. Đường cong rủi ro theo độ phủ cho thấy toàn bộ sự đánh đổi này thay vì một điểm duy nhất. Kamath và cộng sự (2020) áp dụng khung này vào hỏi đáp và cho thấy độ tự tin của chính mô hình hỏi đáp là tín hiệu kém để quyết định từ chối khi dữ liệu kiểm thử khác phân phối huấn luyện.

Đề tài khác bài toán chuẩn ở một điểm: một số tình huống trong bộ dữ liệu kiểm thử được thiết kế để phải từ chối, vì dữ kiện quyết định đã bị xoá. Vì vậy, ngoài độ phủ và độ chính xác chọn lọc (Selective Accuracy, tỉ lệ đúng trên các câu đã trả lời), đề tài đo thêm hai tỉ lệ lỗi. Tỉ lệ chấp nhận sai (FAR) là tỉ lệ câu đã trả lời trong số các tình huống phải từ chối. Tỉ lệ từ chối sai (FRR) là tỉ lệ câu bị từ chối trong số các tình huống trả lời được. Câu hỏi nghiên cứu RQ4 và giả thuyết H4 hỏi cổng quyết định có giảm được FAR mà không làm FRR tăng quá nhiều hay không.

### 3.5.2 Từ chối trong các công trình nền

Các phương pháp nền không thiết kế và đánh giá riêng đầu ra từ chối (mục 2.2, 2.3), công trình của Nguyen và cộng sự (2026) cũng vậy. Dự án công nghệ thông tin có từ chối, nhưng chủ yếu với câu ngoài phạm vi hoặc không tìm được căn cứ, chưa xét tình huống thiếu dữ kiện quyết định. Trong miền pháp lý, trả lời khi chưa đủ dữ kiện hoặc căn cứ có thể gây hại hơn từ chối. Dahl và cộng sự (2024) nhận định rủi ro của ảo giác pháp lý lớn nhất với người tự tham gia tố tụng hoặc không tiếp cận được dịch vụ pháp lý, vì họ khó tự nhận ra câu trả lời sai. Đề tài vì vậy đưa từ chối thành một khối riêng (khối ⑥) và đo nó bằng các chỉ số ở mục 3.5.1.

## 3.6 Mô hình ngôn ngữ làm giám khảo

### 3.6.1 Giám khảo LLM và các thiên lệch

Chấm tay mọi câu trả lời của nhiều cấu hình là không khả thi với một người làm đề tài, nên đề tài dùng LLM làm giám khảo. Zheng và cộng sự (2023) cho thấy GPT-4 làm giám khảo đạt mức đồng ý với người chấm trên 80% khi bỏ các trường hợp hoà, ngang mức đồng ý giữa hai người chấm với nhau. Bài cũng xét ba thiên lệch của giám khảo LLM: thiên lệch vị trí (ưu tiên câu trả lời đặt trước), thiên lệch độ dài (ưu tiên câu trả lời dài hơn) và thiên lệch tự đề cao (ưu tiên câu trả lời do chính mô hình đó sinh ra). Riêng thiên lệch cuối, dữ liệu của bài chưa đủ để kết luận.

Thiết kế chấm điểm của đề tài đối phó ba thiên lệch này như sau. Mỗi câu trả lời được chấm riêng so với đáp án chuẩn, không so hai câu trả lời với nhau, nên không có thiên lệch vị trí. Giám khảo (DeepSeek) khác họ với cả ba mô hình sinh (Gemini, Qwen và gpt-oss), để giảm thiên lệch tự đề cao. Mọi cấu hình đi qua cùng một bước chuẩn hoá đầu ra trước khi chấm, để giám khảo không nhận ra cấu hình qua định dạng. Thiên lệch độ dài thì chưa loại được: trên tập phát triển, phần mệnh đề và kết luận của B2 và B4 dài hơn của B1 khoảng 40% (trung vị 739 và 725 ký tự so với 523), và trên Qwen khoảng cách này còn lớn hơn (mục 5.11.3). Đề tài kiểm tra ảnh hưởng này gián tiếp qua bước đo độ khớp với người ở mục 3.6.2.

### 3.6.2 Đo độ khớp giữa giám khảo và người chấm

Tỉ lệ đồng ý thô giữa hai người chấm có thể cao chỉ vì một nhãn chiếm đa số. Cohen (1960) đề xuất hệ số kappa để trừ phần đồng ý do ngẫu nhiên:

κ = (p_o − p_e) / (1 − p_e)

trong đó p_o là tỉ lệ đồng ý quan sát được và p_e là tỉ lệ đồng ý kỳ vọng nếu hai người chấm gán nhãn độc lập theo phân bố nhãn riêng của mỗi người. κ = 1 khi đồng ý hoàn toàn, κ = 0 khi đồng ý không hơn ngẫu nhiên. Khi một nhãn chiếm gần hết mẫu, p_e tiến gần 1 và κ dao động mạnh dù tỉ lệ đồng ý thô cao, nên đề tài báo cáo cả hai số. Đề tài đo độ khớp trên ba mẫu, phiếu chấm không cho thấy nhãn của giám khảo: 50 cặp mệnh đề và Điều của tập phát triển để kiểm tra nhãn NLI, và hai mẫu 30 câu trả lời, một của tập phát triển và một của tập kiểm thử, để kiểm tra nhãn đúng sai của suy luận.

## 3.7 Kiểm định thống kê khi so sánh các cấu hình

### 3.7.1 So sánh ghép cặp trên dữ liệu có cụm

Mọi cấu hình chạy trên cùng một tập tình huống, nên kết quả của hai cấu hình là dữ liệu ghép cặp: mỗi tình huống cho một cặp giá trị (đúng hoặc sai ở cấu hình A, đúng hoặc sai ở cấu hình B). Với kết quả nhị phân ghép cặp, kiểm định McNemar (McNemar, 1947) chỉ dùng các tình huống mà hai cấu hình cho kết quả khác nhau. Nếu hai cấu hình tốt ngang nhau thì trong các tình huống bất đồng, số lần A đúng và B sai phải xấp xỉ số lần ngược lại. Phiên bản chính xác của kiểm định này là kiểm định dấu: dưới giả thuyết không, số lần A thắng trong n tình huống bất đồng tuân theo phân phối nhị thức với xác suất 0,5. Với cỡ mẫu nhỏ như của đề tài, phiên bản chính xác phù hợp hơn xấp xỉ chi bình phương.

Kiểm định trên giả định các tình huống độc lập với nhau. Bộ dữ liệu của đề tài vi phạm giả định này ở hai chỗ. Các tình huống xung đột được soạn theo cặp quy định, mỗi cặp một đến ba tình huống, nên hai tình huống cùng cặp dễ cùng đúng hoặc cùng sai. Mỗi tình huống thiếu dữ kiện được tạo từ một tình huống gốc bằng cách xoá một dữ kiện, nên tình huống con và tình huống cha cũng không độc lập. Đề tài vì vậy gộp các tình huống phụ thuộc nhau thành một cụm (cùng cặp quy định, hoặc cùng tình huống gốc) và làm kiểm định dấu trên cụm: với mỗi cụm, so trung bình kết quả của hai cấu hình trên các tình huống của cụm, và chỉ đếm các cụm mà hai trung bình khác nhau. Khi mỗi cụm chỉ có một tình huống, phép thử này trùng với McNemar chính xác.

### 3.7.2 Khoảng tin cậy bootstrap và hiệu chỉnh nhiều phép thử

Ngoài giá trị p, đề tài báo cáo độ lớn của chênh lệch kèm khoảng tin cậy. Bootstrap (Efron & Tibshirani, 1993) ước lượng phân phối của một thống kê bằng cách lấy mẫu lặp có hoàn lại từ chính dữ liệu quan sát. Với dữ liệu có cụm, đơn vị lấy mẫu là cụm chứ không phải tình huống, để giữ nguyên sự phụ thuộc bên trong cụm. Khoảng tin cậy 95% theo phương pháp phân vị lấy phân vị 2,5% và 97,5% của chênh lệch tính trên các mẫu lặp.

Khi kiểm định nhiều giả thuyết, xác suất có ít nhất một kết luận dương tính giả tăng theo số phép thử. Phương pháp Holm (1979) kiểm soát xác suất này ở mức α cho cả họ phép thử. Sắp các giá trị p tăng dần p₍₁₎ ≤ … ≤ p₍ₘ₎, rồi so p₍ᵢ₎ với α/(m − i + 1) theo thứ tự, dừng ở phép thử đầu tiên không đạt; mọi phép thử trước đó bị bác giả thuyết không. Holm luôn bác được ít nhất bằng hiệu chỉnh Bonferroni, nên mạnh hơn mà vẫn không cần giả định về sự phụ thuộc giữa các phép thử. Cách đề tài áp dụng các phương pháp này cho bốn giả thuyết H1–H4 được trình bày ở mục 5.1.3.

## 3.8 Tiểu kết

Chương này đã trình bày các khái niệm nền của đề tài: ảo giác của mô hình ngôn ngữ lớn, truy xuất tăng cường sinh văn bản và hai điểm yếu của nó, suy luận ngôn ngữ tự nhiên và phân rã mệnh đề để kiểm chứng câu trả lời, cách đo trích dẫn, quy định về quan hệ giữa luật chung và luật chuyên ngành, từ chối có chọn lọc, mô hình ngôn ngữ làm giám khảo, và các phương pháp thống kê cho dữ liệu ghép cặp có cụm. Chương 4 dùng các khái niệm này để thiết kế khung đề xuất và bộ chấm điểm.
