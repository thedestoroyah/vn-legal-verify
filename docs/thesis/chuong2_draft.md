# CHƯƠNG 2. CƠ SỞ LÝ THUYẾT

Chương này trình bày lại phương pháp của năm công trình làm nền cho đề tài: Self-RAG, CRAG, CRITIC, Multi-Agent Debate và nghiên cứu kiểm chứng trên pháp luật lao động Việt Nam của Nguyen và cộng sự (2026). Mỗi mục nêu vấn đề công trình giải quyết, cơ chế hoạt động, kết quả do tác giả công bố và giới hạn khi áp dụng vào suy luận pháp lý. Mục 2.7 đối chiếu các công trình và giải thích cách đề tài mô phỏng chúng thành các cấu hình B1+, B2, B3.

## 2.1 Từ RAG cơ bản đến tự kiểm chứng

Truy xuất tăng cường sinh văn bản (RAG) bổ sung tri thức bên ngoài cho mô hình ngôn ngữ lớn (LLM): với đầu vào X, bộ truy xuất lấy K tài liệu liên quan từ kho, rồi bộ sinh tạo đầu ra Y dựa trên X và các tài liệu đó. Cách làm này giảm việc mô hình chỉ dựa vào tri thức đã học, nhưng tạo ra hai điểm yếu. Thứ nhất, bộ sinh phụ thuộc chặt vào kết quả truy xuất, nên truy xuất sai có thể dẫn đến câu trả lời sai dù mô hình tốt (Yan et al., 2024). Thứ hai, RAG cơ bản không kiểm tra câu trả lời có thật sự được tài liệu hỗ trợ hay không (Asai et al., 2023).

Các công trình dưới đây xử lý những điểm yếu đó ở ba vị trí khác nhau trong quy trình:

- **Tại bước truy xuất:** đánh giá và sửa ngữ cảnh trước khi sinh (CRAG), hoặc để mô hình tự quyết định khi nào cần truy xuất (Self-RAG).
- **Sau bước sinh:** kiểm chứng câu trả lời rồi sửa, bằng chính mô hình (Self-RAG), bằng công cụ ngoài (CRITIC) hoặc bằng bộ kiểm chứng riêng (Nguyen et al., 2026).
- **Giữa nhiều lập luận:** cho nhiều tác nhân phản biện lẫn nhau (Multi-Agent Debate).

## 2.2 Self-RAG: tự phản tỉnh bằng reflection token

### 2.2.1 Vấn đề

Asai và cộng sự (2023) cho rằng RAG thông thường truy xuất một số lượng đoạn cố định, bất kể có cần truy xuất hay đoạn đó có liên quan hay không, và không bảo đảm câu trả lời được nguồn hỗ trợ đầy đủ.

### 2.2.2 Phương pháp

Self-RAG huấn luyện một LLM sinh xen kẽ văn bản và các token đặc biệt gọi là reflection token. Có bốn loại token (Bảng 2.1).

**Bảng 2.1.** Các reflection token của Self-RAG (Asai et al., 2023).

| Token | Đầu vào | Giá trị | Ý nghĩa |
|---|---|---|---|
| Retrieve | x hoặc x, y | yes, no, continue | Có cần truy xuất không |
| IsRel | x, d | relevant, irrelevant | Đoạn d có giúp giải quyết x không |
| IsSup | x, d, y | fully, partially, no support | Phát biểu trong y có được d hỗ trợ không |
| IsUse | x, y | 5, 4, 3, 2, 1 | y có hữu ích cho x không |

Khi suy luận, với mỗi đoạn sinh (trong thực nghiệm của bài là một câu), mô hình làm các bước sau:

1. Dự đoán Retrieve. Nếu không cần truy xuất, mô hình sinh tiếp như LLM thông thường.
2. Nếu cần, truy xuất các đoạn D và xử lý song song từng đoạn: dự đoán IsRel, sinh đoạn kế tiếp, rồi dự đoán IsSup và IsUse.
3. Xếp hạng các ứng viên bằng beam search cấp đoạn, với điểm là xác suất sinh cộng tổng có trọng số của ba loại token phê bình. Trọng số mặc định của IsRel, IsSup, IsUse là 1,0; 1,0; 0,5 và có thể đổi lúc chạy để thay đổi hành vi mà không cần huấn luyện lại.

Việc huấn luyện gồm hai mô hình. Mô hình phê bình C được huấn luyện có giám sát để sinh reflection token; sau đó C chèn token vào dữ liệu huấn luyện theo cách ngoại tuyến. Mô hình sinh M học trên dữ liệu đã chèn, nên khi suy luận không cần C nữa. Bài dùng khoảng 150 nghìn cặp đầu vào – đầu ra, với Llama2 7B và 13B làm mô hình nền.

### 2.2.3 Kết quả

Trên tập PopQA, Self-RAG 7B và 13B đạt 54,9% và 55,8%, so với 29,3% của ChatGPT không truy xuất và 51,8% của Llama2-chat 13B có truy xuất, baseline có truy xuất cao nhất trên tập này. Về trích dẫn trên ALCE-ASQA, độ chính xác trích dẫn đạt 66,9 và 70,3, so với 65,1 của ChatGPT có truy xuất (Asai et al., 2023, Bảng 2).

### 2.2.4 Giới hạn khi áp dụng

- Việc phản tỉnh do chính mô hình thực hiện; bài không có bước đối chiếu với một nguồn độc lập với đường sinh.
- Phương pháp cần huấn luyện lại mô hình với từ vựng mở rộng. Đề tài dùng Gemini qua API nên không làm được điều này.
- Bài không xét miền pháp lý, không xét quan hệ giữa các văn bản và không có đầu ra từ chối trả lời.

## 2.3 CRAG: đánh giá và sửa kết quả truy xuất

### 2.3.1 Vấn đề

Yan và cộng sự (2024) tập trung vào trường hợp truy xuất thất bại, vì khi đó một bộ sinh tốt vẫn có thể cho kết quả sai.

### 2.3.2 Phương pháp

CRAG thêm một bộ đánh giá truy xuất nhẹ (T5-large đã fine-tune) vào giữa hai bước truy xuất và sinh. Bộ đánh giá chấm độ liên quan của từng tài liệu; so với ngưỡng trên và ngưỡng dưới sẽ cho một trong ba hành động:

- **Correct** (ít nhất một tài liệu vượt ngưỡng trên): tinh lọc tài liệu theo cách tách rồi ghép lại. Tài liệu được chia thành các dải tri thức (knowledge strip) gồm vài câu, chấm từng dải, bỏ dải không liên quan và nối các dải còn lại.
- **Incorrect** (mọi tài liệu dưới ngưỡng dưới): bỏ các tài liệu đã truy xuất và tìm kiếm trên web. Câu hỏi được viết lại thành từ khoá, ưu tiên trang có thẩm quyền, rồi tinh lọc theo cùng cách trên.
- **Ambiguous** (còn lại): kết hợp cả hai nguồn. Theo bài, hành động trung gian này giúp giảm phụ thuộc vào độ chính xác của bộ đánh giá.

Sau đó, một bộ sinh bất kỳ dùng tri thức đã được tinh lọc. Vì vậy CRAG có thể ghép vào các phương pháp khác, chẳng hạn Self-CRAG là CRAG ghép với Self-RAG.

### 2.3.3 Kết quả

Khi dùng mô hình nền SelfRAG-LLaMA2-7b, CRAG hơn RAG 7,0% độ chính xác trên PopQA, 14,9% FactScore trên Biography và 36,6% độ chính xác trên PubHealth. Self-CRAG hơn Self-RAG 6,9% trên PopQA, 5,0% trên Biography và 2,4% trên PubHealth (Yan et al., 2024, Bảng 1).

### 2.3.4 Giới hạn khi áp dụng

- CRAG tinh lọc ngữ cảnh ở cấp dải tri thức, nhưng không kiểm tra các mệnh đề trong câu trả lời đã sinh.
- Tìm kiếm web không phù hợp với bài toán này, vì đề tài yêu cầu chỉ trích dẫn trong một kho luật xác định. Bài cũng thừa nhận web có thể mang lại thông tin không đáng tin.
- Bài có nêu rằng hệ thống cần "biết điều mình không trả lời được", nhưng hướng xử lý là đi tìm thêm tri thức, không phải từ chối trả lời.

## 2.4 CRITIC: kiểm chứng bằng công cụ bên ngoài

### 2.4.1 Vấn đề

Gou và cộng sự (2023) xuất phát từ quan sát rằng con người thường dùng công cụ ngoài để kiểm tra và sửa nội dung, như công cụ tìm kiếm để kiểm tra sự thật hay trình thông dịch để gỡ lỗi. Bài coi LLM là hộp đen và không cần huấn luyện riêng cho từng tác vụ.

### 2.4.2 Phương pháp

CRITIC lặp vòng "kiểm chứng rồi sửa" trên đầu ra (Thuật toán 1 của bài):

1. **Khởi tạo:** sinh câu trả lời ban đầu ŷ₀ từ prompt và đầu vào x.
2. **Kiểm chứng:** với câu trả lời ŷᵢ, mô hình tương tác với các công cụ T (qua hàm văn bản sang văn bản) để sinh lời phê bình cᵢ. Với tác vụ hỏi đáp, công cụ là Google và số lần tương tác tối đa là 7.
3. **Dừng:** nếu cᵢ cho thấy ŷᵢ đúng thì trả về ŷᵢ.
4. **Sửa:** sinh ŷᵢ₊₁ dựa trên x, ŷᵢ và cᵢ. Lặp lại tới tối đa n vòng.

Mô hình học cách dùng công cụ qua vài ví dụ đặt trong prompt, không cần fine-tune.

### 2.4.3 Kết quả

Bảng 2.2 trích kết quả hỏi đáp với ChatGPT. Biến thể CRITIC w/o Tool giữ nguyên prompt nhưng bỏ API tìm kiếm, để LLM tự sinh bằng chứng, nên đây là phép đo trực tiếp vai trò của công cụ ngoài.

**Bảng 2.2.** Điểm EM trên tác vụ hỏi đáp với gpt-3.5-turbo (Gou et al., 2023, Bảng 1).

| Phương pháp | AmbigNQ | TriviaQA | HotpotQA |
|---|---|---|---|
| Chuỗi suy nghĩ (CoT, đầu ra ban đầu) | 51,8 | 72,9 | 32,7 |
| CRITIC w/o Tool (tự sửa, không công cụ) | 55,2 | 73,5 | 33,1 |
| CRITIC (có công cụ) | 62,0 | 75,1 | 40,3 |

Khoảng cách giữa hai dòng cuối cho thấy phần lớn cải thiện đến từ phản hồi bên ngoài. Bài cho rằng LLM khó phân biệt điều mình biết và không biết nếu không có phản hồi ngoài, và việc tự sửa có thể làm kết quả kém đi ở một số tác vụ.

### 2.4.4 Giới hạn khi áp dụng

- Sau CRITIC vẫn còn hallucination khi công cụ không tìm được bằng chứng hữu ích hoặc mô hình hiểu sai bằng chứng. Lỗi còn lại chủ yếu là lỗi suy luận, từ chối trả lời và sửa sai. Do đó, có công cụ không tự bảo đảm suy luận đúng.
- Bài ghi nhận việc từ chối khi thiếu bằng chứng là hành vi mong muốn, nhưng từ chối chỉ xuất hiện như một nhóm trong phân tích lỗi; bài không có cơ chế quyết định từ chối hay chỉ số đánh giá riêng cho nó.
- Các tác vụ của bài là hỏi đáp tổng quát, tổng hợp chương trình toán và giảm nội dung độc hại, không gồm suy luận trên hệ thống văn bản pháp luật có thứ bậc.

## 2.5 Multi-Agent Debate: phản biện giữa nhiều tác nhân

### 2.5.1 Vấn đề

Các kỹ thuật như chuỗi suy nghĩ hay tự kiểm tra đều chạy trên một thể hiện mô hình. Du và cộng sự (2023) đề xuất hướng bổ sung lấy cảm hứng từ *Society of Mind*: nhiều thể hiện cùng đề xuất và tranh luận để đi đến một câu trả lời chung.

### 2.5.2 Phương pháp

1. Mỗi tác nhân (bản sao của một LLM) độc lập trả lời câu hỏi.
2. Ở mỗi vòng tranh luận, câu trả lời của các tác nhân khác được ghép vào prompt đồng thuận, và mỗi tác nhân cập nhật câu trả lời của mình dựa trên đó.
3. Lặp lại qua nhiều vòng. Bài không chứng minh được sự hội tụ, nhưng thực nghiệm cho thấy các mô hình thường đi đến một câu trả lời chung.

Phương pháp chỉ cần truy cập hộp đen và dùng cùng quy trình, cùng prompt cho mọi tác vụ. Bài nhận thấy prompt khuyến khích tác nhân "cứng đầu" hơn với lời giải của mình tạo ra tranh luận dài hơn và kết quả tốt hơn. Kết quả trong Bảng 2.3 chạy với 3 tác nhân và 2 vòng.

### 2.5.3 Kết quả

**Bảng 2.3.** Kết quả trên ChatGPT (Du et al., 2023, Bảng 1 và 2).

| Phương pháp | Số học (%) | Toán phổ thông (%) | Tiểu sử | MMLU |
|---|---|---|---|---|
| Một tác nhân | 67,0 ± 4,7 | 77,0 ± 4,2 | 66,0 ± 2,2 | 63,9 ± 4,8 |
| Một tác nhân, tự phản tỉnh | 72,1 ± 4,5 | 75,0 ± 4,3 | 68,3 ± 2,9 | 57,7 ± 5,0 |
| Tranh luận | 81,8 ± 2,3 | 85,0 ± 3,5 | 73,8 ± 2,3 | 71,1 ± 4,6 |

Tự phản tỉnh không phải lúc nào cũng có lợi: trên MMLU và Toán phổ thông, điểm trung bình của nó thấp hơn một tác nhân. Theo bài, thông tin không chắc chắn thường bị các tác nhân bất đồng rồi loại khỏi câu trả lời.

### 2.5.4 Giới hạn khi áp dụng

- Tác giả ghi rõ rằng tranh luận có thể hội tụ về một đáp án sai, và các mô hình vẫn tự tin khẳng định đáp án đó đúng. Tranh luận vì vậy không thay thế được kiểm chứng.
- Chi phí cao hơn nhiều so với một lượt sinh, và khi tranh luận dài, mô hình có xu hướng chỉ chú ý đến phần sinh gần nhất.
- Thực nghiệm của bài không có bước truy xuất. Điều chưa được bài kiểm tra, và là nhận định của đề tài, là: nếu các tác nhân cùng nhận một ngữ cảnh truy xuất sai, sự đồng thuận có thể chỉ củng cố sai lầm đó. Demo trước đây của đề tài đã ghi nhận một ca như vậy (ca C5).

## 2.6 Kiểm chứng và sửa lỗi trên pháp luật lao động Việt Nam

### 2.6.1 Vấn đề

Nguyen và cộng sự (2026) nghiên cứu hỏi đáp pháp lý xuyên ngôn ngữ: người dùng hỏi bằng tiếng Anh trên kho văn bản tiếng Việt. Đây là công trình gần đề tài nhất về miền dữ liệu và cách kiểm chứng.

### 2.6.2 Phương pháp

Bộ đánh giá gồm 231 cặp hỏi đáp song ngữ về luật lao động (lấy từ VLegal-Bench và ALQAC), trong đó 75 câu được gán nhãn là tình huống khó. Kho truy xuất có 953 Điều từ Bộ luật Lao động và các văn bản hướng dẫn. Quy trình gồm bốn giai đoạn:

1. **Truy xuất** top-k Điều (k = 5) bằng BGE-M3.
2. **Sinh** câu trả lời có trích dẫn bằng Qwen3-8B.
3. **Kiểm chứng hai tầng** trên các mệnh đề đã tách bằng GPT-4o-mini:
   - *Cổng trích dẫn (quy tắc):* Điều được trích có nằm trong top-k đã truy xuất không, và mệnh đề có bỏ qua tín hiệu nghĩa vụ hoặc ngoại lệ trong đoạn đó không.
   - *Suy luận bao hàm (NLI):* mệnh đề được phân loại là được hỗ trợ, mâu thuẫn hoặc đoạn không đề cập.
4. **Sửa một lượt** đối với lỗi trích dẫn và mệnh đề mâu thuẫn. Bài cố ý không sửa các lỗi thiếu điều kiện, vì việc viết lại khi không có đoạn hỗ trợ trực tiếp có thể tạo ra sai lệch mới.

### 2.6.3 Kết quả

- Truy xuất trực tiếp từ tiếng Anh đạt R@5 = 0,358 với truy xuất dày đặc, trong khi truy xuất thưa chỉ đạt 0,032.
- Bước sửa tăng độ bảo toàn trích dẫn 0,022–0,034 ở cấp hệ thống, nhưng không tạo cải thiện đáng tin cậy ở các chiều còn lại; độ hỗ trợ của mệnh đề còn hơi giảm trên các hệ thống xuất tiếng Anh.
- Đánh giá của hai người trên 27 câu không khớp hoàn toàn với điểm tự động. Factual Grounding của người tương quan nghịch với Support Preservation tự động (ρ = −0,345).

### 2.6.4 Giới hạn và khác biệt với đề tài

Bài tự nêu ba giới hạn đáng chú ý: dữ liệu chỉ thuộc một lĩnh vực; bộ chấm dùng cùng mô hình với các thành phần của pipeline nên không độc lập; và bám sát bằng chứng không đồng nghĩa với đúng pháp luật, vì một hệ thống có thể truy xuất sai Điều rồi trả lời rất trung thành với Điều đó. Nhận định cuối cùng trùng với câu hỏi nghiên cứu của đề tài: trích dẫn đúng có bảo đảm suy luận đúng không.

Đề tài khác công trình này ở các điểm:

- Toàn bộ câu hỏi và văn bản là tiếng Việt, trong khi bài chỉ dùng tiếng Việt ở một cấu hình tham chiếu (B1 của bài).
- Đề tài bao gồm bốn văn bản có quan hệ luật chung – luật chuyên ngành, kèm nhóm tình huống xung đột; bài không đặt vấn đề này.
- Bộ kiểm chứng của đề tài tra Điều theo định danh trong kho, độc lập với đường sinh; cổng trích dẫn của bài chỉ kiểm Điều có nằm trong top-k đã truy xuất hay không.
- Đề tài có tranh luận đa tác nhân và cổng quyết định từ chối khi thiếu căn cứ; bài không có hai thành phần này.
- Bộ chấm của đề tài dùng mô hình giám khảo khác họ với mô hình chính, và tách khỏi bộ kiểm chứng bên trong pipeline.

## 2.7 Đối chiếu và ánh xạ sang các cấu hình thực nghiệm

### 2.7.1 Đối chiếu các công trình

**Bảng 2.4.** Đối chiếu các công trình theo những đặc điểm mà đề tài quan tâm.

| Công trình | Kiểm chứng độc lập với mô hình | Tranh luận đa tác nhân | Miền pháp lý | Luật Việt Nam | Kiểm cấp mệnh đề | Từ chối là đầu ra được thiết kế |
|---|---|---|---|---|---|---|
| Self-RAG | Không | Không | Không | Không | Một phần (cấp đoạn sinh) | Không |
| CRAG | Một phần (chỉ đánh giá truy xuất) | Không | Không | Không | Không | Không |
| CRITIC | Có (công cụ ngoài) | Không | Không | Không | Một phần | Không (chỉ gặp trong phân tích lỗi) |
| Multi-Agent Debate | Không | Có | Không | Không | Không | Không |
| Nguyen et al. (2026) | Một phần (cổng quy tắc, NLI) | Không | Có | Một phần (chủ yếu truy vấn tiếng Anh) | Có | Không |
| Đề tài (theo thiết kế) | Có | Có | Có | Có | Có | Có |

Dòng cuối mô tả thiết kế của đề tài, không phải kết quả. Việc các thành phần này có thực sự cải thiện suy luận hay không là nội dung thực nghiệm ở Chương 4, và kết quả có thể ủng hộ hoặc không ủng hộ giả thuyết.

### 2.7.2 Lý do mô phỏng bằng prompt

Đề tài không cài đặt lại mã nguồn gốc mà mô phỏng nguyên lý của từng công trình bằng prompt trên cùng một mô hình nền, vì ba lý do. Thứ nhất, so sánh công bằng đòi hỏi các cấu hình chỉ khác nhau ở cơ chế cần đánh giá; dùng mô hình khác nhau sẽ làm lẫn tác động của mô hình với tác động của cơ chế. Thứ hai, Self-RAG cần huấn luyện lại mô hình, không thực hiện được khi mô hình nền được gọi qua API. Thứ ba, CRAG và CRITIC dùng tìm kiếm web, không phù hợp với yêu cầu chỉ trích dẫn trong kho luật.

Hệ quả là các cấu hình B1+, B2, B3 đại diện cho **nguyên lý**, không phải bản tái tạo của các công trình gốc. Do đó, kết quả thực nghiệm của đề tài không thể dùng để kết luận về hiệu năng của chính các phương pháp gốc. Bảng 2.5 nêu rõ những gì được giữ lại và lược bỏ.

**Bảng 2.5.** Ánh xạ từ công trình gốc sang cấu hình thực nghiệm.

| Cấu hình | Công trình | Giữ lại | Lược bỏ hoặc thay đổi |
|---|---|---|---|
| B1+ (đã cài đặt) | Self-RAG, CRAG | Một lượt mô hình tự rà soát sau bản nháp: đánh dấu đoạn trích không liên quan (tương ứng IsRel và việc lọc của CRAG), đánh dấu mệnh đề thiếu căn cứ (tương ứng IsSup), rồi sửa nếu có vấn đề | Reflection token và huấn luyện lại; truy xuất thích ứng; beam search cấp đoạn; bộ đánh giá T5; tìm kiếm web. Thêm cờ từ chối, vốn không có trong hai bài gốc, để mọi cấu hình có cùng định dạng đầu ra |
| B2 (theo thiết kế, chưa cài đặt) | Multi-Agent Debate | 3 tác nhân, 2 vòng, tác nhân đọc lập luận của nhau rồi cập nhật | Tác nhân có vai trò khác nhau (luật chung, luật chuyên ngành, phản biện) thay vì các bản sao giống hệt; mỗi tác nhân tự truy xuất; có tác nhân tổng hợp thay vì chờ hội tụ |
| B3 (theo thiết kế, chưa cài đặt) | CRITIC | Vòng kiểm chứng bằng công cụ ngoài rồi sửa, có giới hạn số vòng (K = 2) | Công cụ là tra cứu Điều theo định danh trong kho và kiểm tra bằng code, thay vì Google hay trình thông dịch; kiểm ở cấp mệnh đề |

Trong các cấu hình trên, B1+ có một điểm cần lưu ý: về bản chất, một lượt tự rà soát không có công cụ gần với biến thể CRITIC w/o Tool hơn là với Self-RAG đầy đủ, vốn đã được huấn luyện cho việc phê bình. Vì vậy, nếu B1+ không cải thiện so với B1 thì chỉ có thể kết luận về tự phản tỉnh bằng prompt, không phải về Self-RAG.

### 2.7.3 Những điểm đề tài kế thừa

Từ các công trình trên, đề tài rút ra bốn điểm cho thiết kế ở Chương 3:

1. **Kiểm chứng cần nguồn độc lập với đường sinh.** Kết quả của CRITIC cho thấy phản hồi ngoài mang lại phần lớn cải thiện so với tự sửa.
2. **Đồng thuận không phải bằng chứng.** Du và cộng sự ghi nhận tranh luận có thể hội tụ về đáp án sai, nên tranh luận được đặt trước một tầng kiểm chứng.
3. **Sửa trích dẫn chưa đủ để sửa suy luận.** Nguyen và cộng sự cho thấy bước sửa chủ yếu cải thiện đúng chiều trích dẫn mà nó nhắm tới, nên đề tài chấm riêng trích dẫn, mệnh đề và suy luận.
4. **Bộ chấm phải độc lập.** Nguyen và cộng sự chỉ ra rủi ro khi bộ chấm dùng chung mô hình với pipeline, và điểm tự động có thể không khớp đánh giá của người. Đề tài vì vậy dùng mô hình giám khảo khác họ và đo độ khớp với người chấm.

## 2.8 Tiểu kết

Chương này đã trình bày phương pháp của năm công trình và cho thấy chưa công trình nào trong số đó kết hợp đồng thời kiểm chứng độc lập, tranh luận đa tác nhân, thứ bậc văn bản pháp luật và cơ chế từ chối trên pháp luật Việt Nam. Chương 3 trình bày khung đề xuất B4 và bộ dữ liệu kiểm thử.

## Tài liệu tham khảo của chương

Asai, A., Wu, Z., Wang, Y., Sil, A., & Hajishirzi, H. (2023). Self-RAG: Learning to Retrieve, Generate, and Critique through Self-Reflection. *International Conference on Learning Representations (ICLR 2024)*. arXiv:2310.11511.

Du, Y., Li, S., Torralba, A., Tenenbaum, J. B., & Mordatch, I. (2023). Improving Factuality and Reasoning in Language Models through Multiagent Debate. *International Conference on Machine Learning (ICML 2024)*. arXiv:2305.14325.

Gou, Z., Shao, Z., Gong, Y., Shen, Y., Yang, Y., Duan, N., & Chen, W. (2023). CRITIC: Large Language Models Can Self-Correct with Tool-Interactive Critiquing. *International Conference on Learning Representations (ICLR 2024)*. arXiv:2305.11738.

Nguyen, M. C., El-Haj, M., Nguyen, H. T., Knight, D., & Rayson, P. (2026). Cross-Lingual Legal QA for Vietnamese Labour Law: Retrieval, Translation, and Verifier-Guided Correction. *Natural Legal Language Processing Workshop (NLLP 2026) at EMNLP 2026*. arXiv:2609.27376.

Yan, S.-Q., Gu, J.-C., Zhu, Y., & Ling, Z.-H. (2024). Corrective Retrieval Augmented Generation. arXiv:2401.15884.
