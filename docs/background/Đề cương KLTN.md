**ĐỀ CƯƠNG CÔNG TRÌNH KHOÁ LUẬN TỐT NGHIỆP**  
**NĂM HỌC 2026 – 2027**  
 

**0\. Thành viên**:

* Phạm Huỳnh Quốc Đạt \- 52300098

**1\. Tên đề tài**: 

* Tiếng Việt: Nghiên cứu và đề xuất Khung Tự kiểm chứng Đa tác nhân nhằm giảm thiểu Hallucination của Mô hình Ngôn ngữ Lớn trong suy luận văn bản quy phạm pháp luật Việt Nam.  
* Tiếng Anh: A Multi-Agent Self-Verification Framework for Mitigating Large Language Model Hallucination in Vietnamese Statutory Legal Reasoning.

**2\.** **Lý do chọn đề tài**:

* Tiềm năng và rủi ro của Mô hình Ngôn ngữ Lớn (LLM) trong Pháp lý:  
  * Sự phát triển của các mô hình ngôn ngữ lớn mở ra tiềm năng tự động hóa việc tra cứu, giải thích và hỗ trợ phân tích các vấn đề pháp lý phức tạp.  
  * Tuy nhiên, trong lĩnh vực pháp luật vốn đòi hỏi độ chính xác và tính xác thực nghiêm ngặt, LLMs thường gặp phải hiện tượng bịa đặt thông tin (Hallucination), tự tạo ra các điều khoản không tồn tại hoặc diễn giải sai lệch các quy định. Do đó, việc nghiên cứu các cơ chế kiểm soát, phát hiện và giảm thiểu sai lệch (Hallucination Mitigation) là yêu cầu cấp thiết.  
* Hạn chế của các phương pháp RAG và Tự phản biện truyền thống:  
  * Các hệ thống RAG cơ bản (Naive RAG) chỉ truy xuất dựa trên độ tương đồng ngữ nghĩa mà không đánh giá mối quan hệ bao hàm logic giữa ngữ cảnh trích xuất và câu trả lời, dẫn đến nguy cơ đưa thông tin nhiễu hoặc trích dẫn sai căn cứ.  
  * Cơ chế tự sửa sai nội tại (Intrinsic Self-Correction) của LLM đơn lẻ đã được chứng minh là kém hiệu quả do mô hình không thể tự nhận biết điểm mù tri thức của chính nó (LLMs don't know what they know), dễ dẫn đến việc sửa đúng thành sai nếu không có công cụ kiểm chứng khách quan từ bên ngoài.  
* Đặc thù phức tạp của Hệ thống Văn bản Quy phạm Pháp luật Việt Nam:  
  * Khác với hệ thống Thông luật (Common Law), pháp luật Việt Nam thuộc hệ thống Dân luật (Civil Law) với cấu trúc phân cấp chặt chẽ từ Luật chung (Bộ luật Dân sự) đến các Luật chuyên ngành (Luật Doanh nghiệp, Luật Thương mại, Bộ luật Lao động) và hệ thống văn bản hướng dẫn thi hành (Nghị định, Thông tư).  
  * Các quy định thường có sự ràng buộc chéo, viện dẫn phụ thuộc và thay đổi hiệu lực theo thời gian, khiến quá trình suy luận bắt buộc phải đối chiếu nhiều bước (Multi-hop Legal Reasoning) và kiểm tra xung đột quy tắc ưu tiên áp dụng.  
* Nhu cầu cấp thiết về một Khung Tự kiểm chứng Đa tác nhân:  
  * Để giải quyết các rào cản trên, việc xây dựng một hệ thống đa tác nhân (Multi-Agent System) kết hợp cơ chế tranh luận đa chiều (Multi-Agent Debate), kiểm chứng độc lập ở cấp mệnh đề/trích dẫn qua công cụ ngoài (Tool-Interactive Verification) và cơ chế từ chối an toàn (Safe Rejection) là hướng đi khoa học cần thiết nhằm kiểm soát và giảm thiểu tối đa sai lệch của LLM trong dữ liệu luật Việt Nam.

**3\.** **Mục tiêu nghiên cứu**:

* Mục tiêu tổng quát:  
  * Xây dựng và đề xuất Khung Tự kiểm chứng Đa tác nhân (Multi-Agent Self-Verification Framework) nhằm phát hiện, định lượng và giảm thiểu sai lệch (Hallucination Mitigation), nâng cao độ tin cậy, tính đúng đắn của chuỗi suy luận và tính xác thực của trích dẫn từ Mô hình Ngôn ngữ Lớn trong bài toán xử lý văn bản quy phạm pháp luật Dân sự, Doanh nghiệp, Thương mại và Lao động Việt Nam.  
* Mục tiêu cụ thể:  
  * Xây dựng Pipeline Dữ liệu và Bộ dữ liệu Kiểm thử Thực nghiệm (Legal Benchmark):  
    * Thu thập, làm sạch và cấu trúc hóa cơ sở tri thức gồm Bộ luật Dân sự (2015), Luật Doanh nghiệp (2020), Luật Thương mại (2005), Bộ luật Lao động (2019) cùng các Nghị định, Thông tư hướng dẫn thi hành có liên quan trực tiếp.  
    * Xây dựng tập dữ liệu kiểm thử thực nghiệm (Legal Benchmark) với quy mô 100 tình huống mục tiêu (Target, mở rộng tối đa 150 tình huống), tập trung vào suy luận đa bước (Multi-hop Legal Reasoning). Tập dữ liệu được thiết kế theo hướng lấy căn cứ làm trọng tâm (Evidence-centric), gồm: nhãn căn cứ pháp lý bắt buộc (Ground-truth Evidence Spans/Citations), điều kiện kết luận chấp nhận được, và các ca kiểm thử thiếu căn cứ để thử thách cơ chế từ chối an toàn.  
  * Thiết kế và Cài đặt Khung Tự kiểm chứng Đa tác nhân (Multi-Agent Verification Core):  
    * Thiết kế động cơ suy luận tranh luận đa tác nhân (Multi-Agent Debate Engine) nhằm khai thác khả năng phản biện chéo và tự sửa lỗi tập thể giữa các quan điểm pháp lý độc lập.  
    * Xây dựng Tác nhân Kiểm chứng tương tác công cụ (Tool-Interactive Critique Agent) có khả năng phân rã câu trả lời thành các mệnh đề đơn lẻ (Sub-claims) và đối soát trực tiếp với cơ sở dữ liệu luật gốc để xác thực tính hợp lệ của số hiệu Điều/Khoản và quan hệ suy luận logic (NLI).  
    * Cài đặt Cổng quyết định (Decision Gate), Vòng lặp Tự sửa sai (Critique-and-Revise Loop) và Cơ chế Từ chối an toàn (Safe Rejection) khi không đủ cơ sở dữ liệu.  
  * Đánh giá Thực nghiệm, Đo lường Định lượng và Phân tích Triệt tiêu (Ablation Study):  
    * Ứng dụng khung đánh giá chuẩn hóa đa tầng (kế thừa từ RAGAS và ALCE) để đo lường độc lập: Độ trung thực cấp mệnh đề (Claim-level Faithfulness), Độ chính xác/Độ phủ trích dẫn (Citation Precision & Recall), và Tỷ lệ từ chối an toàn (Safe Rejection Rate).  
    * Thực hiện kiểm nghiệm đối chứng trên cùng một mô hình nền tảng (Foundation Model) với các baseline (B0 Direct LLM, B1 Naive RAG, B1+ tự phản tỉnh nội tại, B2 Multi-Agent RAG không có Verification, B3 RAG + Tool Verification đơn tác nhân) và thực hiện Ablation Study nhằm đánh giá định lượng vai trò đóng góp của từng thành phần trong hệ thống.

**4\. Đối tượng nghiên cứu:**

* Đối tượng nghiên cứu (Core Subject of Study \- Tầng Thuật toán & Kỹ thuật AI):  
  * Các phương pháp, kỹ thuật và cơ chế tự kiểm chứng tương tác công cụ (Tool-Interactive Verification), phản biện và sửa sai (Critique-and-Revise Loop) của Mô hình Ngôn ngữ Lớn (LLM).  
  * Kỹ thuật phân rã phản hồi thành các mệnh đề đơn lẻ (Sub-claim Decomposition) kết hợp mô hình suy luận ngôn ngữ tự nhiên (Natural Language Inference \- NLI) để kiểm chứng độc lập ở cấp mệnh đề (Claim-level) và cấp trích dẫn (Citation-level).  
  * Cơ chế tương tác, tranh luận và đồng thuận đa tác nhân (Multi-Agent Debate and Consensus) trong việc kiểm soát tính đúng đắn của chuỗi suy luận logic.  
  * Cơ chế ra quyết định tại cổng (Decision Gate) và từ chối an toàn (Safe Abstention / Selective Prediction) khi thiếu hoặc không đủ căn cứ pháp lý.  
  * Các phương pháp định lượng và giảm thiểu sai lệch (Hallucination Mitigation), kiểm soát độ trung thực (Faithfulness) và đánh giá chất lượng trích dẫn căn cứ (Citation Precision & Recall) trong các hệ thống RAG.  
* Khách thể nghiên cứu / Đối tượng thực nghiệm (Domain & Data Subject):  
  * Cấu trúc ngữ nghĩa, mối quan hệ phân cấp (Hierarchy) giữa Luật chung (Bộ luật Dân sự) và Luật chuyên ngành (Luật Doanh nghiệp, Luật Thương mại, Bộ luật Lao động) cùng các văn bản hướng dẫn thi hành (Nghị định, Thông tư) có liên quan trực tiếp.  
  * Quy trình suy luận pháp lý đa bước (Multi-hop Legal Reasoning) dựa trên các dạng thức tư duy: phát hiện vấn đề (Issue-spotting), áp dụng quy tắc (Rule-application), dự đoán kết luận (Rule-conclusion) và đối chiếu quy định xung đột.  
  * Bộ dữ liệu kiểm thử thực nghiệm (Legal Benchmark) với cấu trúc lấy căn cứ làm trọng tâm (Evidence-centric), bao gồm các tình huống suy luận pháp lý kèm nhãn căn cứ trích dẫn bắt buộc (Ground-truth Evidence Spans) và các trường hợp thiếu dữ liệu để kiểm tra tính an toàn của hệ thống.

**5\.** **Ý nghĩa đề tài**:

* Ý nghĩa Khoa học (Học thuật & Kỹ thuật AI):  
  * Phân định rõ ranh giới giữa Trích dẫn đúng và Suy luận đúng (Citation vs. Reasoning Correctness): Đóng góp cơ sở lý luận và thực nghiệm kiểm chứng xem việc truy xuất đúng văn bản quy phạm pháp luật (Grounded Retrieval) chỉ giải quyết bài toán độ tin cậy trích dẫn, không đồng nghĩa với việc mô hình sẽ đưa ra suy luận pháp lý chính xác.  
  * Đề xuất Khung Tự kiểm chứng Thứ bậc và Xung đột Quy tắc (Legal Conflict & Hierarchy Verification): Đề xuất cơ chế kiểm chứng độc lập ở hai tầng (Claim-level Groundedness và Citation-level Verification) kết hợp bộ lọc xử lý xung đột giữa Luật chung (Lex generalis) và Luật chuyên ngành (Lex specialis), giúp khắc phục hiện tượng củng cố sai lầm tập thể (Correlated Reasoning Failure) trong các hệ thống tranh luận đa tác nhân.  
  * Đóng góp về Cơ chế Ra quyết định Chọn lọc (Selective Abstention in Legal AI): Phát triển phương pháp luận cho phép hệ thống nhận biết giới hạn của tri thức truy xuất và chủ động từ chối kết luận (Safe Abstention) khi không đủ căn cứ, thay vì sinh câu trả lời phỏng đoán.  
* Ý nghĩa Thực tiễn (Ứng dụng & Pháp lý):  
  * Tạo màng lọc an toàn cho LegalTech tại Việt Nam: Giảm thiểu rủi ro áp dụng sai nguyên tắc ưu tiên văn bản luật và trích dẫn điều khoản không còn giá trị pháp lý trong các giao dịch dân sự, hợp đồng kinh doanh và quan hệ lao động.  
  * Cải thiện độ tin cậy qua phản hồi có điều kiện: Hỗ trợ chuyên viên pháp lý và người dùng nhận diện nhanh các tình huống thiếu dữ kiện hoặc có sự chồng chéo quy định pháp luật.  
  * Cung cấp Bộ dữ liệu Thực nghiệm Phân tầng: Đóng góp tập dữ liệu kiểm thử thực nghiệm tiếng Việt được phân loại theo độ phức tạp (Single-hop, Multi-hop, Rule Conflict, Insufficient Evidence) phục vụ nghiên cứu và thẩm định mô hình.

**6\.** **Câu hỏi nghiên cứu và Giả thuyết khoa học** :

* Câu hỏi nghiên cứu chính (Main Research Question \- MRQ):  
  * Trong bài toán suy luận văn bản quy phạm pháp luật Việt Nam, việc cung cấp đúng căn cứ pháp lý qua RAG có đảm bảo tính đúng đắn của chuỗi suy luận hay không, và liệu khung tự kiểm chứng đa tác nhân kết hợp kiểm tra thứ bậc quy tắc có giúp phát hiện và giảm thiểu các lỗi suy luận mà phương pháp RAG truyền thống bỏ sót hay không?   
* Các câu hỏi nghiên cứu thành phần (Sub-RQs):  
  * RQ1 (Về Ranh giới Trích dẫn và Suy luận): Mức độ sai lệch giữa trích dẫn chính xác (Citation Correctness) và suy luận đúng (Reasoning Correctness) của LLM trong các tình huống pháp lý Việt Nam diễn ra như thế nào?  
  * RQ2 (Về Hiệu quả của Tranh luận Đa tác nhân): Cơ chế tranh luận đa tác nhân (Multi-Agent Debate) đóng góp như thế nào vào việc phát hiện lỗi suy luận so với Single-agent RAG, và có gặp phải hiện tượng củng cố sai lầm tập thể (Correlated Reasoning Failure) khi các tác nhân cùng chia sẻ ngữ cảnh truy xuất hay không?  
  * RQ3 (Về Tác nhân Kiểm chứng Độc lập & Xử lý Xung đột): Tác nhân kiểm chứng tương tác công cụ độc lập (Tool-Interactive Verification) ở cấp mệnh đề kết hợp bộ kiểm tra thứ bậc quy tắc giúp phát hiện và sửa đổi các lỗi suy luận xung đột luật ở mức độ nào?  
  * RQ4 (Về Năng lực Từ chối An toàn): Cơ chế từ chối an toàn (Safe Abstention) có giúp giảm tỷ lệ chấp nhận sai (False Acceptance Rate) trên các trường hợp thiếu căn cứ pháp lý trong khi vẫn duy trì độ phủ (Coverage) hợp lý hay không?  
* Các giả thuyết khoa học (Research Hypotheses):  
  * H1: Cơ chế tranh luận đa tác nhân (Multi-Agent Debate) tạo ra mức độ cải thiện có thể đo lường được về chất lượng suy luận pháp lý so với Single-agent RAG, đặc biệt trên các tình huống suy luận đa bước (Multi-hop Reasoning); tuy nhiên, mức độ cải thiện phụ thuộc vào việc các tác nhân có được cung cấp cơ chế kiểm chứng căn cứ độc lập hay không.   
  * H2: Tác nhân kiểm chứng độc lập trên CSDL nguồn luật có cấu trúc (Structured Legal Store) làm giảm đáng kể các khẳng định không có căn cứ (Unsupported Claims) và lỗi trích dẫn điều khoản sai so với cơ chế tự phản chiếu nội tại.  
  * H3: Việc bổ sung bước phát hiện và kiểm chứng thứ bậc quy tắc (Legal Hierarchy Verification) giúp cải thiện độ chính xác suy luận trên các tình huống đan xen giữa Luật chung và Luật chuyên ngành.  
  * H4: Cơ chế cổng quyết định (Decision Gate) kích hoạt từ chối an toàn giúp làm giảm tỷ lệ trả lời sai trên các ca thử nghiệm thiếu dữ kiện mà không làm suy giảm nghiêm trọng độ phủ của hệ thống. 

**7\.** **Tổng quan tài liệu và Phân tích khoảng trống nghiên cứu** :

1\. Tổng quan các nhóm nghiên cứu liên quan

* Nhóm 1: Kiến trúc RAG Thích ứng và Tự phản xạ (Adaptive & Reflective RAG):  
  * Self-RAG (Asai et al., ICLR 2024\) đề xuất cơ chế tự phản xạ (Self-Reflection) qua các reflection token chuyên biệt để LLM tự quyết định khi nào cần truy xuất và tự chấm điểm độ bảo chứng của văn bản trích xuất. Tuy nhiên, Self-RAG chỉ phản xạ nội tại mà thiếu cơ chế đối soát với công cụ khách quan ngoài và chưa được tối ưu cho cấu trúc phân đoạn đặc thù của văn bản luật.  
  * CRAG (Yan et al., 2024\) đưa ra mô hình đánh giá độc lập (Retrieval Evaluator) để phân nhánh hành vi: tinh lọc tri thức, tìm kiếm bổ sung hoặc kết hợp cả hai. Hạn chế là CRAG chỉ xử lý ở mức độ tài liệu (Document-level) mà chưa thực hiện phân rã và kiểm chứng ở cấp mệnh đề (Sub-claim level).  
* Nhóm 2: Cơ chế Tự kiểm chứng Tương tác Công cụ và Tranh luận Đa tác nhân (Tool-Interactive Verification & Multi-Agent Debate):  
  * CRITIC (Gou et al., ICLR 2024\) chứng minh cơ chế tự sửa lỗi nội tại (Intrinsic Self-Correction) dễ làm mô hình rơi vào ảo giác lặp lại nếu không có công cụ khách quan bên ngoài (External Tools). Dù vậy, CRITIC được thiết kế chủ yếu cho các tác vụ hỏi đáp thông thường hoặc sinh mã nguồn, chưa giải quyết được bài toán đối chiếu chéo nhiều quy định pháp lý phân cấp (Multi-hop Legal Reasoning).  
  * Multi-Agent Debate (Du et al., ICML 2024\) ứng dụng nguyên lý Society of Mind, cho phép nhiều tác nhân LLM tranh luận qua các vòng đồng thuận (Consensus Rounds) để tự sửa lỗi tập thể. Điểm nghẽn cốt lõi là nếu tất cả các tác nhân cùng nhận một ngữ cảnh truy xuất sai ban đầu, quá trình tranh luận vẫn có thể dẫn đến sự đồng thuận sai lệch nếu thiếu một tầng kiểm chứng căn cứ độc lập (Independent Evidence Verification).  
  * Cross-Lingual Legal QA for Vietnamese Labour Law (NLLP 2026) áp dụng phân rã câu trả lời thành các mệnh đề, kiểm tra quan hệ bao hàm (entailment) và sửa câu trả lời theo phản hồi của bộ kiểm chứng (Verifier-Guided Correction) trên pháp luật lao động Việt Nam, với truy vấn bằng tiếng Anh. Công trình ghi nhận bước sửa chỉ cải thiện trích dẫn khoảng 0,02–0,03, phù hợp với luận điểm trích dẫn đúng chưa đồng nghĩa suy luận đúng. Công trình này chỉ xét một lĩnh vực (luật lao động), không dùng tranh luận đa tác nhân và không có cơ chế từ chối an toàn; quan hệ giữa Luật chung và Luật chuyên ngành chưa được đặt ra. <!-- TODO: kiểm lại với bài gốc -->  
* Nhóm 3: Chuẩn hóa Đánh giá Suy luận và Truy xuất Pháp lý (Legal Reasoning & Legal Retrieval):  
  * LegalBench (Guha et al., NeurIPS 2023\) chuẩn hóa 162 tác vụ thuộc 6 dạng thức tư duy pháp lý, cung cấp khung phân loại nền tảng (Issue-spotting, Rule-application, Rule-conclusion).  
  * LegalBench-RAG (Pipitone & Houir Alami, 2024\) chỉ ra tầm quan trọng của việc đánh giá truy xuất pháp lý ở cấp độ dải ký tự căn cứ chính xác (Span-level) và hiệu quả của kỹ thuật phân đoạn đệ quy theo cấu trúc (RCTS). Cả hai nghiên cứu này đều tập trung trên hệ thống Thông luật (Common Law) tiếng Anh, chưa bao quát hệ thống Dân luật (Civil Law) và văn bản quy phạm pháp luật tiếng Việt.  
* Nhóm 4: Khung Đo lường và Đánh giá Chất lượng Trích dẫn (Citation Quality & RAG Triad):  
  * ALCE (Gao et al., EMNLP 2023\) thiết lập hệ thống đo lường tự động cho các phản hồi có kèm trích dẫn (Citation Precision & Citation Recall).  
  * Ragas (Es et al., EACL 2024\) đề xuất bộ chỉ số đánh giá không cần nhãn (Reference-free), đặc biệt là Faithfulness Score dựa trên phân rã mệnh đề và NLI.

2\. Bảng Ma trận Phân tích Khoảng trống Nghiên cứu (Research Gap Matrix)

| Công trình tiêu biểu | Tự kiểm chứng qua công cụ (External Tool) | Tranh luận Đa tác nhân (Multi-Agent) | Miền Pháp lý (Legal Domain) | Tiếng Việt (Vietnamese Statutory) | Kiểm chứng cấp Mệnh đề (Claim-level) | Đo lường Trích dẫn (Citation-level) | Từ chối An toàn (Safe Abstention) |
| ----- | ----- | ----- | ----- | ----- | ----- | ----- | ----- |
| Self-RAG (Asai et al., 2023\) | X | X | X | X | Một phần | X | X |
| CRITIC (Gou et al., 2023\) | ✓  | X | X | X | Một phần | X | X |
| Multi-Agent Debate (Du et al., 2023\) | X | ✓  | X | X | X | X | X |
| LegalBench (Guha et al., 2023\)  | X | X | ✓  | X | X | X | X |
| LegalBench-RAG (Pipitone et al., 2024\) | X | X | ✓  | X | X | ✓ (Retrieval) | X |
| ALCE (Gao et al., 2023\) | X | X | X | X | X | ✓  | X |
| Ragas (Es et al., 2023\) | X | X | X | X | ✓  | X | X |
| Cross-Lingual Legal QA (NLLP, 2026\) | ✓  | X | ✓  | Một phần (truy vấn tiếng Anh) | ✓  | ✓  | X <!-- TODO: kiểm lại với bài gốc --> |
| Khung đề xuất (This Study) | ✓  | ✓  | ✓  | ✓  | ✓  | ✓  | ✓  |

* Tuyên bố Khoảng trống Nghiên cứu (Research Gap Statement):  
  * Đã có nghiên cứu kiểm chứng ở cấp mệnh đề và sửa lỗi có kiểm chứng trên pháp luật lao động Việt Nam (Cross-Lingual Legal QA, NLLP 2026), nhưng với truy vấn tiếng Anh, chỉ trên một lĩnh vực và không có tranh luận đa tác nhân hay cơ chế từ chối an toàn. <!-- TODO: kiểm lại với bài gốc --> Các nghiên cứu còn lại hoặc chỉ tập trung vào việc tranh luận đa tác nhân mà thiếu tầng kiểm chứng căn cứ độc lập từ nguồn luật gốc, hoặc chỉ kiểm tra độ trung thực tổng quát trên văn bản tiếng Anh mà chưa giải quyết bài toán ràng buộc pháp lý đa bước, phân cấp hiệu lực giữa Luật chung và Luật chuyên ngành trong hệ thống văn bản quy phạm pháp luật Việt Nam.  
  * Đề tài này giải quyết khoảng trống trên thông qua việc đề xuất một quy trình kiểm chứng độc lập 2 tầng (cấp mệnh đề và cấp trích dẫn) kết hợp động cơ tranh luận đa tác nhân và cơ chế từ chối an toàn (Safe Abstention) trên bộ dữ liệu kiểm thử thực nghiệm hướng căn cứ tiếng Việt. So với Cross-Lingual Legal QA (NLLP 2026), đề tài khác ở bốn điểm: (i) toàn bộ câu hỏi và văn bản luật đều bằng tiếng Việt; (ii) bao quát 4 bộ luật có quan hệ Luật chung – Luật chuyên ngành, kèm bước kiểm tra thứ bậc áp dụng; (iii) có động cơ tranh luận đa tác nhân; (iv) có cổng quyết định và cơ chế từ chối an toàn.

**8\. Phạm vi/ giới hạn nghiên cứu:**

* Phạm vi nghiên cứu (Scope of Study):Phạm vi Dữ liệu (Data Scope):  
  * Tập trung vào cụm văn bản quy phạm pháp luật Việt Nam còn hiệu lực bao gồm: Bộ luật Dân sự (2015) đóng vai trò Luật chung, kết hợp cùng các Luật chuyên ngành gồm Luật Doanh nghiệp (2020), Luật Thương mại (2005), Bộ luật Lao động (2019).  
  * Các Nghị định và Thông tư hướng dẫn thi hành được lựa chọn có giới hạn dựa trên tiêu chí liên quan trực tiếp đến các tình huống pháp lý và điều khoản thuộc phạm vi nghiên cứu.  
  * Xây dựng bộ dữ liệu kiểm thử thực nghiệm hướng căn cứ (Evidence-centric Legal Benchmark) với quy mô 100 tình huống mục tiêu (Target) (phân bổ đều 25 tình huống cho mỗi phân ngành: Dân sự, Doanh nghiệp, Thương mại, Lao động) và mở rộng tối đa 150 tình huống (Stretch goal). Mỗi tình huống bao gồm câu hỏi, ngữ cảnh dữ kiện, nhãn trích dẫn căn cứ bắt buộc (Ground-truth Evidence Spans/Citations), điều kiện kết luận chấp nhận được và các mẫu thử thiếu căn cứ để kiểm tra cơ chế từ chối an toàn.  
* Phạm vi Nhiệm vụ (Task Scope):  
  * Tập trung vào các bài toán suy luận pháp lý cốt lõi (dựa trên khung phân loại IRAC của LegalBench): Phát hiện vấn đề pháp lý (Issue-spotting), áp dụng quy tắc (Rule-application), dự đoán kết luận (Rule-conclusion), và đối chiếu quy tắc ưu tiên áp dụng giữa Luật chuyên ngành và Luật chung.  
* Phạm vi Kỹ thuật & Phương pháp (Methodological Scope):  
  * Áp dụng kiến trúc tác nhân thông minh (Agentic AI) và cơ chế tương tác tranh luận đa tác nhân (Multi-Agent Debate).  
  * Tích hợp quy trình kiểm chứng tương tác công cụ ngoài (Tool-Interactive Verification), phân rã mệnh đề (Sub-claim Decomposition), suy luận ngôn ngữ tự nhiên (NLI), cơ chế cổng quyết định (Decision Gate) và kỹ thuật phân đoạn đệ quy theo cấu trúc văn bản luật (RCTS).  
  * Ứng dụng các bộ chỉ số toán học chuẩn: Claim-level Faithfulness, Citation Precision & Recall, và Safe Rejection Rate.  
* Phạm vi Ứng dụng (Application Scope):  
  * Ứng dụng trực tiếp làm màng lọc an toàn và lõi suy luận hỗ trợ chuyên viên pháp lý, cán bộ pháp chế doanh nghiệp hoặc người dùng tra cứu, phân tích các tình huống pháp lý đan xen trong hoạt động kinh doanh và quan hệ lao động.  
* Giới hạn nghiên cứu (Research Limitations):  
  * Giới hạn về Thẩm định Pháp lý Độc lập (Legal Validation Limitation): Do điều kiện thực hiện độc lập, bộ dữ liệu kiểm thử được xây dựng theo quy trình nghiên cứu có kiểm tra chéo thủ công với văn bản luật gốc (AI-assisted with Manual Verification Protocol), không đại diện cho một bộ chuẩn đối chiếu tuyệt đối của toàn ngành luật.  
  * Giới hạn về Mô hình Nền tảng (Foundational Models): Nghiên cứu khai thác các mô hình ngôn ngữ lớn nguồn mở (như LLaMA-3, Qwen-2.5) hoặc API thương mại (như GPT, Gemini) làm động cơ suy luận; không thực hiện tiền huấn luyện (Pre-training) hay fine-tune mô hình từ đầu.  
  * Giới hạn về Cập nhật Hiệu lực Tự động: Cơ sở tri thức pháp luật được cố định tính đến thời điểm xây dựng dữ liệu thực nghiệm; nghiên cứu không bao gồm cơ chế tự động cào và đồng bộ văn bản luật mới ban hành theo thời gian thực.  
  * Giới hạn về Nguồn Dữ liệu Thực tế: Tập trung chủ yếu vào văn bản quy phạm pháp luật thành văn (Statutory Law); chưa mở rộng sang việc phân tích các bản án thực tế phức tạp (Case Law) hay án lệ chưa chuẩn hóa.  
  * Giới hạn về Tối ưu Độ trễ (Inference Latency): Do áp dụng vòng lặp kiểm chứng và tranh luận qua nhiều tác nhân (Multi-round Debate & Critique), hệ thống ưu tiên tối đa tính chính xác và giảm thiểu sai lệch, chấp nhận sự đánh đổi về chi phí tính toán và thời gian phản hồi so với các hệ thống RAG một lượt truyền thống.

**9\. Nội dung/ phương pháp nghiên cứu:**

1\. Nội dung nghiên cứu chính

* Nội dung 1: Xây dựng Hạ tầng Dữ liệu Kép (Dual Data Infrastructure):  
  * Thu thập văn bản quy phạm pháp luật thuộc phạm vi nghiên cứu (Bộ luật Dân sự 2015, Luật Doanh nghiệp 2020, Luật Thương mại 2005, Bộ luật Lao động 2019 và các văn bản hướng dẫn thi hành liên quan trực tiếp).  
  * Xây dựng đồng thời 2 hạ tầng độc lập: Vector DB (phục vụ đường dẫn truy xuất lai Hybrid RAG) và CSDL Nguồn Luật Có cấu trúc (phục vụ tra cứu định danh chính xác theo Số hiệu luật, Điều, Khoản, Điểm và Trạng thái hiệu lực).  
* Nội dung 2: Thiết kế Bộ dữ liệu Kiểm thử Thực nghiệm Phân tầng (Evidence-centric Legal Benchmark):  
  * Xây dựng 100 tình huống mục tiêu (Target, mở rộng tối đa 150\) phân loại theo các mức độ: Single-hop, Multi-hop, Rule Conflict (xung đột thứ bậc giữa Luật chung và Luật chuyên ngành), và Insufficient Evidence (nhóm ca thiếu dữ kiện phục vụ kiểm thử từ chối an toàn).  
  * Thực hiện quy trình kiểm định dữ liệu (Validation Protocol): AI hỗ trợ tạo bản nháp \$\\rightarrow\$ Đối soát thủ công từng câu chữ với nguồn luật gốc \$\\rightarrow\$ Gán nhãn dải ký tự căn cứ bắt buộc (Evidence Spans) \$\\rightarrow\$ Thiết lập điều kiện kết luận chấp nhận được.  
* Nội dung 3: Cài đặt Khung Tự kiểm chứng Đa tác nhân (Proposed Verification Core):  
  * Cài đặt Động cơ Tranh luận Đa tác nhân (Multi-Agent Debate Engine) sinh bản nháp ban đầu \$\\hat{y}\_0\$.  
  * Phát triển Tác nhân Kiểm chứng Tương tác Công cụ (Tool-Interactive Critique Agent) tích hợp module phát hiện xung đột quy tắc (Legal Hierarchy & Conflict Detector) và kiểm chứng độc lập 2 tầng (Claim-level & Citation-level).  
* Nội dung 4: Thiết lập Cổng Quyết định và Cơ chế Từ chối An toàn (Decision Gate & Safe Abstention):  
  * Xây dựng thuật toán phân rã mệnh đề đơn vị từ (Sub-claims) và tính điểm trung thực \$F\_{\\text{claim}}\$ qua mô hình NLI.  
  * Thiết lập cơ chế kiểm soát: nếu không đạt ngưỡng tin cậy hoặc phát hiện thiếu căn cứ sau \$K\$ vòng lặp, kích hoạt cơ chế từ chối an toàn (Safe Abstention).  
* Nội dung 5: Đánh giá Thực nghiệm Đối chứng, Ablation Study và Phân tích Lỗi:   
  * Thực nghiệm đối chứng có kiểm soát trên cùng một mô hình nền tảng (Foundation Model) và cùng ngân sách truy xuất đối với 6 cấu hình (\$B\_0, B\_1, B\_1+, B\_2, B\_3, B\_4\$).  
  * Thu thập các chỉ số đo lường 4 tầng (Retrieval, Citation, Reasoning, Abstention) và thực hiện phân tích bóc tách (Ablation Study) nhằm đánh giá mức độ dữ liệu thực nghiệm ủng hộ hoặc bác bỏ các giả thuyết khoa học \$H\_1 \\rightarrow H\_4\$ 

2\. Phương pháp nghiên cứu

* Phương pháp Kiểm chứng Hai đường dẫn Độc lập (Independent Dual-Path Verification):  
  * Đường dẫn sinh câu trả lời (Generation Path): Sử dụng Hybrid Search (Dense Embedding \+ BM25) trên Vector DB kết hợp phân đoạn đệ quy RCTS để cung cấp ngữ cảnh cho các tác nhân tranh luận.  
  * Đường dẫn kiểm chứng (Verification Path): Tác nhân Critique truy vấn trực tiếp CSDL Nguồn Luật Có cấu trúc theo định danh chính xác, đảm bảo bước kiểm chứng không bị phụ thuộc vào lỗi truy xuất tương đồng ngữ nghĩa ban đầu.  
* Phương pháp Phát hiện và Xử lý Xung đột Thứ bậc Quy tắc (Legal Hierarchy Resolution):  
  * Khi phát hiện câu trả lời viện dẫn các điều khoản có nội dung xung đột nhau (như trường hợp Điều 319 Luật Thương mại 2005 quy định thời hiệu 2 năm đối chiếu với Điều 429 Bộ luật Dân sự 2015 quy định thời hiệu 3 năm), hệ thống kích hoạt module đối chiếu thứ bậc áp dụng luật chuyên ngành (Lex specialis derogat legi generali) để định hướng vòng sửa sai (Critique Prompting).  
* Ma trận Mô hình Đối chứng (Baseline Matrix \- Cùng Foundation Model):  
  * \$B\_0\$: Direct LLM (Zero-shot / CoT)  
  * \$B\_1\$: Naive RAG (Single-agent, không có Verification)  
  * \$B\_1+\$: RAG + Tự phản tỉnh nội tại (Intrinsic Self-Reflection; mô phỏng nguyên lý Self-RAG/CRAG bằng prompt, không dùng công cụ ngoài)  
  * \$B\_2\$: Multi-Agent RAG (Có Debate, không có Verification Layer)  
  * \$B\_3\$: RAG \+ Single-agent Tool Verification  
  * \$B\_4\$ (Proposed): Full Framework (Multi-Agent Debate \+ Legal Hierarchy & Tool Verification \+ Safe Abstention)  
  * Lưu ý: các baseline \$B\_1+\$, \$B\_2\$ và \$B\_3\$ mô phỏng nguyên lý của các công trình tương ứng (Self-RAG/CRAG, Multi-Agent Debate, CRITIC) bằng prompt trên cùng một mô hình nền tảng, không cài đặt lại mã nguồn gốc và không fine-tune; kết quả vì vậy phản ánh nguyên lý phương pháp chứ không phải bản cài đặt gốc.  
* Hệ thống Chỉ số Đánh giá Đa tầng:  
  * Tầng 1 \- Truy xuất (Retrieval Quality): Recall@k, Precision@k cấp dải ký tự (Span-level) và Context Relevance.  
  * Tầng 2 \- Căn cứ & Trích dẫn (Citation/Grounding Correctness): Citation Precision (\$P\_{\\text{citation}}\$), Citation Recall (\$R\_{\\text{citation}}\$), và Claim Faithfulness (\$F\_{\\text{claim}}\$).  
  * Tầng 3 \- Suy luận Pháp lý (Legal Reasoning Correctness): Tỷ lệ suy luận đúng quy tắc và giải quyết xung đột thứ bậc luật (Lex specialis) trên các ca có căn cứ đúng.  
  * Tầng 4 \- Ra quyết định Chọn lọc (Selective Abstention): Coverage, Selective Accuracy, False Acceptance Rate (FAR), và False Rejection Rate (FRR).  
  * Khung Phân loại Lỗi Định tính (Error Taxonomy): Bịa đặt trích dẫn (E1), Dẫn sai điều khoản (E2), Trích dẫn đúng nhưng suy luận sai (E3), Thất bại trong xử lý xung đột quy tắc (E4), và Không từ chối khi thiếu dữ kiện (E5).

**10\.** **Dự kiến kết quả/ Đề suất giải pháp**:

1\. Đề xuất Giải pháp và Kiến trúc Hệ thống (Proposed Framework Architecture)

Khung Tự kiểm chứng Đa tác nhân (Proposed Framework) được thiết kế gồm 5 khối liên hoàn nhằm kiểm soát độ tin cậy và khảo sát khả năng giảm thiểu sai lệch trong suy luận pháp lý:

* 1\. Khối Hạ tầng Dữ liệu Kép: Tách biệt giữa Vector DB (dành cho bộ tìm kiếm RAG) và CSDL Nguồn Luật Có cấu trúc (dành cho tác nhân kiểm chứng đối soát độc lập).  
* 2\. Khối Định tuyến Truy vấn (Intent Routing): Phân tích câu hỏi theo các dạng thức lập luận pháp lý (Issue-spotting, Rule-application, Rule-conclusion).  
* 3\. Động cơ Tranh luận Đa tác nhân (Multi-Agent Debate Engine): Đóng vai trò sinh và tổng hợp các góc nhìn lập luận ban đầu qua các vòng đồng thuận để tạo bản nháp câu trả lời \$\\hat{y}\_0\$.  
* 4\. Tác nhân Kiểm chứng Độc lập & Xử lý Xung đột (Tool-Interactive Critique & Hierarchy Agent): Phân rã bản nháp thành các mệnh đề đơn lẻ, đối soát NLI với nguồn luật gốc và kiểm tra thứ bậc ưu tiên áp dụng giữa Luật chuyên ngành và Luật chung.  
* 5\. Cổng Quyết định & Từ chối An toàn (Decision Gate & Safe Abstention): Đánh giá điểm tin cậy tổng thể; kích hoạt vòng lặp sửa lỗi định hướng nếu phát hiện mệnh đề sai/xung đột quy tắc, hoặc kích hoạt từ chối an toàn khi phát hiện thiếu căn cứ pháp lý.

2\. Dự kiến Kết quả Đạt được (Expected Deliverables & Academic Contributions)

* Bộ Dữ liệu Kiểm thử Thực nghiệm Phân tầng (Evidence-centric Legal Benchmark Dataset): Đóng gói bộ 100 tình huống mục tiêu (Target, mở rộng tối đa 150\) có phân tầng rõ rệt về độ phức tạp và gán nhãn dải căn cứ chuẩn (Evidence Spans).  
* Bộ Mã nguồn Pipeline Hoàn chỉnh: Hệ thống mã nguồn Python hoàn chỉnh cài đặt kiến trúc dữ liệu kép, động cơ tranh luận, tác nhân kiểm chứng thứ bậc luật và cơ chế từ chối an toàn.  
* Báo cáo Đánh giá Thực nghiệm và Kiểm định Giả thuyết:  
  * Bảng số liệu thực nghiệm định lượng đo lường trên 6 cấu hình (\$B\_0, B\_1, B\_1+, B\_2, B\_3, B\_4\$) nhằm đánh giá hiệu năng của Khung đề xuất so với các baseline trên 4 tầng đánh giá (Truy xuất, Trích dẫn, Suy luận, Từ chối an toàn); khảo sát thực nghiệm khoảng cách giữa việc trích dẫn đúng căn cứ và việc suy luận đúng quy tắc pháp luật.   
  * Kết quả Ablation Study phân tích độc lập vai trò của Động cơ Tranh luận (Debate) và Tác nhân Kiểm chứng (Verification), xác định mức độ dữ liệu thực nghiệm ủng hộ hoặc bác bỏ các giả thuyết \$H\_1 \\rightarrow H\_4\$.  
  * Báo cáo phân tích lỗi định tính (Error Analysis) bóc tách nguyên nhân và khảo sát tần suất xuất hiện của các dạng lỗi theo Error Taxonomy, đặc biệt tập trung vào các trường hợp trích dẫn đúng nhưng suy luận sai quy tắc áp dụng (E3) và các lỗi xung đột giữa Luật chung và Luật chuyên ngành (E4).  
* Báo cáo Toàn văn Khóa luận Tốt nghiệp: Công trình học thuật toàn văn trình bày cơ sở lý thuyết, thiết kế thực nghiệm chặt chẽ, các phát hiện thực nghiệm và thảo luận về các giới hạn nghiên cứu.

**11\. Kế hoạch thực hiện tiến độ dự kiến:**

| Mốc thời gian  | Cột mốc nghiên cứu (Milestone) & Công việc thực hiện  | Kết quả dự kiến đạt được  | Tình trạng  |
| ----- | ----- | ----- | ----- |
| Tháng 08 – 09/2026 (15/08 – 30/09/2026) | Milestone 1 (Research Design) & Milestone 2 (Corpus & Benchmark v0): • Hoàn thiện đề cương chi tiết, hệ thống hóa câu hỏi nghiên cứu (MRQ, RQ1–RQ3) và 4 giả thuyết khoa học (\$H\_1 \\rightarrow H\_4\$). • Thu thập, làm sạch và chuẩn hóa văn bản luật thuộc phạm vi nghiên cứu (Dân sự, Doanh nghiệp, Thương mại, Lao động và các văn bản hướng dẫn liên quan). • Thiết lập quy trình kiểm định dữ liệu (Validation Protocol) và xây dựng Benchmark phiên bản thử nghiệm (v0) với 20–30 tình huống mẫu có gán nhãn căn cứ (Evidence Spans). • Kiểm thử luồng chạy mẫu đầu cuối (Proof-of-Concept End-to-End). | • Đề cương KLTN được phê duyệt chính thức. • Cơ sở dữ liệu văn bản pháp luật thô đã tiền xử lý. • Quy trình gán nhãn hoàn thiện và tập Benchmark v0 sẵn sàng. • Luồng xử lý mẫu tối giản hoạt động ổn định. | Đã kiểm chứng tính khả thi của quy trình (PoC  |
| Tháng 10/2026 (01/10 – 31/10/2026) | Milestone 3 (Knowledge Base & Pipeline Foundation): • Cài đặt kỹ thuật phân đoạn đệ quy theo cấu trúc (RCTS) và xây dựng cơ sở tri thức trên Vector DB kết hợp siêu dữ liệu (Metadata Filtering). • Bắt đầu xây dựng bộ kiểm thử: lọc câu gốc từ ALQAC/Zalo, lập danh sách cặp quy định xung đột Luật chung – Luật chuyên ngành, soạn và đối soát các tình huống. • Dựng khung pipeline một lõi có bật/tắt từng khối để mọi cấu hình dùng chung mã và chung bộ chấm. | • Vector DB pháp luật phân cấp hoạt động chính xác. • Bản nháp bộ kiểm thử và danh sách cặp xung đột. • Khung pipeline sẵn sàng cài đặt các cấu hình đối chứng. | Hoàn thành hạ tầng RAG & khung pipeline  |
| Tháng 11/2026 (01/11 – 30/11/2026) | Milestone 4 (Benchmark Freeze & Early Baselines): • Hoàn tất bộ kiểm thử (khoảng 100 tình huống), kiểm tra độc lập một mẫu và đóng băng tập khoá (Benchmark Freeze). • Cài đặt và chuẩn hóa 3 cấu hình đối chứng \$B\_0\$ (Direct LLM), \$B\_1\$ (Naive RAG) và \$B\_1+\$ (tự phản tỉnh nội tại) trên cùng một Foundation Model. • Cài đặt bộ chấm điểm đa tầng (bộ trích xuất trích dẫn, LLM-NLI, LLM giám khảo) và chạy thử các cấu hình trên tập dev. | • Bộ kiểm thử đã đóng băng, chia tập dev/khoá. • Ba cấu hình \$B\_0\$, \$B\_1\$, \$B\_1+\$ và bộ chấm chạy ổn định trên tập dev. | Hoàn thành benchmark, baseline ban đầu & bộ chấm  |
| Tháng 12/2026 (01/12 – 31/12/2026) | Milestone 5 (Verification Core & Main Experiments) & Milestone 6 (Ablation & Error Analysis): • Cài đặt các cấu hình còn lại: \$B\_2\$ (Multi-Agent Debate Engine), \$B\_3\$ (Tool-Interactive Verification) và \$B\_4\$ (Proposed Framework gồm kiểm chứng 2 tầng, kiểm tra thứ bậc, Critique-and-Revise Loop, Decision Gate và Safe Abstention); chỉnh tham số trên tập dev. • Đo độ tin cậy của bộ chấm so với gán nhãn thủ công. • Chạy thực nghiệm 6 cấu hình (\$B\_0, B\_1, B\_1+, B\_2, B\_3, B\_4\$) trên tập khoá trên cùng một Foundation Model. • Thu thập số liệu định lượng: Retrieval Recall/Precision, Citation Precision/Recall, Claim Faithfulness, Safe Rejection Rate. • Thực hiện Ablation Study (bỏ Debate, bỏ Tool Verification, bỏ Hierarchy Verification, bỏ Safe Rejection) và phân loại lỗi định tính theo Error Taxonomy. | • Bảng số liệu thực nghiệm đầy đủ của 6 cấu hình trên 4 tầng đánh giá. • Báo cáo Ablation Study làm rõ đóng góp độc lập của từng thành phần. • Báo cáo phân tích nguyên nhân lỗi định tính và đánh giá mức độ dữ liệu thực nghiệm ủng hộ hoặc bác bỏ các giả thuyết \$H\_1 \\rightarrow H\_4\$. | Hoàn tất toàn bộ thực nghiệm khoa học  |
| Tháng 01/2027 (Đến hết 23/01/2027) | Milestone 7 (Thesis Finalization & Defense Preparation): • Tổng hợp, trực quan hóa biểu đồ thực nghiệm và hoàn thiện toàn văn báo cáo Khóa luận Tốt nghiệp. • Kiểm tra trùng lặp học thuật qua Turnitin và tiếp thu chỉnh sửa theo ý kiến GVHD. • Đóng gói mã nguồn sạch (Clean Code, Docker/Git Documentation) và nộp quyển trước hạn chót 23/01/2027. • Chuẩn bị slide thuyết trình và kịch bản trả lời phản biện trước Hội đồng.  | • Báo cáo KLTN hoàn chỉnh đạt chuẩn học thuật. • Kho mã nguồn pipeline đầy đủ tài liệu hướng dẫn tái lập thực nghiệm. • Bộ Slide thuyết trình bảo vệ KLTN. • Hoàn thành ký duyệt và nộp bài chính thức trước 23/01/2027. | Hoàn thành nộp đề tài đúng hạn 100% |

**12\. Tài liệu tham khảo:**

Asai, A., Sewon, M., Jiang, Z., Chen, X., Zettlemoyer, L., Yih, W.-t., & Hajishirzi, H. (2023). Self-RAG: Learning to Retrieve, Generate, and Critique through Self-Reflection. *International Conference on Learning Representations (ICLR 2024\)*. arXiv:2310.11511.

Cross-Lingual Legal QA for Vietnamese Labour Law: Retrieval, Translation, and Verifier-Guided Correction. (2026). *Proceedings of the Natural Legal Language Processing Workshop (NLLP 2026)*. arXiv:2609.27376. <!-- TODO: bổ sung tên tác giả -->

Du, Y., Li, S., Torralba, A., Tenenbaum, J. B., & Mordatch, I. (2023). Improving Factuality and Reasoning in Language Models through Multiagent Debate. *International Conference on Machine Learning (ICML 2024\)*. arXiv:2305.14325.

Es, S., James, J., Espinosa-Anke, L., & Schockaert, S. (2023). RAGAS: Automated Evaluation of Retrieval Augmented Generation. *Proceedings of the 18th Conference of the European Chapter of the Association for Computational Linguistics (EACL 2024\)*. arXiv:2309.15217.

Gao, T., Yen, H., Yu, J., & Chen, D. (2023). Enabling Large Language Models to Generate Text with Citations. *Proceedings of the 2023 Conference on Empirical Methods in Natural Language Processing (EMNLP 2023\)*. arXiv:2305.14627.

Gou, Z., Shao, Z., Gong, Y., Shen, Y., Yang, Y., Duan, N., & Chen, W. (2023). CRITIC: Large Language Models Can Self-Correct with Tool-Interactive Critiquing. *The Twelfth International Conference on Learning Representations (ICLR 2024\)*. arXiv:2305.11738.

Guha, N., Nyarko, J., Ho, D. E., Ré, C., Chilton, A., Narayana, A., ... & Surani, Z. (2023). LegalBench: A Collaboratively Built Benchmark for Measuring Legal Reasoning in Large Language Models. *Thirty-seventh Conference on Neural Information Processing Systems Datasets and Benchmarks Track (NeurIPS 2023\)*. arXiv:2308.11462.

Pipitone, N., & Houir Alami, G. (2024). LegalBench-RAG: A Benchmark for Retrieval-Augmented Generation in the Legal Domain. arXiv preprint arXiv:2408.10343. 

Yan, S.-Q., Gu, J.-C., Zhu, Y., & Ling, Z.-H. (2024). Corrective Retrieval Augmented Generation. *arXiv preprint*. arXiv:2401.15884.

