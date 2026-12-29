# PHẦN ĐẦU KHOÁ LUẬN

---

## LỜI CẢM ƠN

Tôi xin chân thành cảm ơn Thầy PGS.TS. Lê Anh Cường đã hướng dẫn tôi trong suốt quá trình thực hiện khoá luận này, tiếp nối từ dự án công nghệ thông tin cùng đề tài gốc.

Tôi cảm ơn bạn Hoàng Sinh Hùng, người cùng tôi thực hiện dự án công nghệ thông tin, đã đồng ý để khoá luận dùng lại phần hạ tầng hai chúng tôi đã xây dựng. Tôi cũng cảm ơn một người bạn đang học ngành Luật đã xem lại cả 150 tình huống của bộ dữ liệu kiểm thử, giúp tôi yên tâm hơn về căn cứ và kết luận pháp lý của từng tình huống.

Tôi cảm ơn quý thầy cô Khoa Công nghệ Thông tin, Trường Đại học Tôn Đức Thắng, và gia đình đã tạo điều kiện để tôi hoàn thành khoá luận.

TP. Hồ Chí Minh, ngày ... tháng ... năm 2027

Tác giả

(Ký tên và ghi rõ họ tên)

Phạm Huỳnh Quốc Đạt

---

## TRANG XÁC NHẬN CỦA HỘI ĐỒNG

Công trình được hoàn thành tại Trường Đại học Tôn Đức Thắng

Cán bộ hướng dẫn khoa học: PGS.TS. Lê Anh Cường

(Ghi rõ học hàm, học vị, họ tên và chữ ký)

Khóa luận tốt nghiệp được bảo vệ tại Hội đồng đánh giá Khóa luận tốt nghiệp của Trường Đại học Tôn Đức Thắng vào ngày … /…/……

Xác nhận của Chủ tịch Hội đồng đánh giá Khóa luận tốt nghiệp và Trưởng khoa quản lý chuyên ngành sau khi nhận Khóa luận tốt nghiệp đã được sửa chữa (nếu có).

CHỦ TỊCH HỘI ĐỒNG — TRƯỞNG KHOA

---

## LỜI CAM ĐOAN

Tôi xin cam đoan đây là công trình nghiên cứu của riêng tôi và được sự hướng dẫn khoa học của PGS.TS. Lê Anh Cường. Các nội dung nghiên cứu, kết quả trong đề tài này là trung thực và chưa công bố dưới bất kỳ hình thức nào trước đây. Những số liệu trong các bảng biểu phục vụ cho việc phân tích, nhận xét, đánh giá được chính tác giả thu thập từ các nguồn khác nhau có ghi rõ trong phần tài liệu tham khảo.

Ngoài ra, trong Khóa luận tốt nghiệp còn sử dụng một số nhận xét, đánh giá cũng như số liệu của các tác giả khác, cơ quan tổ chức khác đều có trích dẫn và chú thích nguồn gốc.

Nếu phát hiện có bất kỳ sự gian lận nào tôi xin hoàn toàn chịu trách nhiệm về nội dung Khóa luận tốt nghiệp của mình. Trường Đại học Tôn Đức Thắng không liên quan đến những vi phạm tác quyền, bản quyền do tôi gây ra trong quá trình thực hiện (nếu có).

TP. Hồ Chí Minh, ngày ... tháng ... năm 2027

Tác giả

(Ký tên và ghi rõ họ tên)

Phạm Huỳnh Quốc Đạt

---

## NGHIÊN CỨU VÀ ĐỀ XUẤT KHUNG TỰ KIỂM CHỨNG ĐA TÁC NHÂN NHẰM GIẢM THIỂU HALLUCINATION CỦA MÔ HÌNH NGÔN NGỮ LỚN TRONG SUY LUẬN VĂN BẢN QUY PHẠM PHÁP LUẬT VIỆT NAM

### TÓM TẮT

Khi giải quyết một tình huống pháp lý, mô hình ngôn ngữ lớn có thể trích đúng Điều luật mà vẫn kết luận sai. Mô hình có thể bỏ sót điều kiện áp dụng, dùng Bộ luật Dân sự trong khi luật chuyên ngành có quy định riêng, hoặc vẫn kết luận khi tình huống thiếu dữ kiện quyết định. Đề tài đề xuất một khung tự kiểm chứng đa tác nhân cho văn bản quy phạm pháp luật Việt Nam. Sau bước phân tích tình huống, ba tác nhân theo góc nhìn luật chung, luật chuyên ngành và phản biện tranh luận để đưa ra câu trả lời. Từng mệnh đề của câu trả lời được kiểm chứng với kho văn bản luật, quan hệ giữa luật chung và luật chuyên ngành được kiểm tra riêng, rồi câu trả lời được sửa theo danh sách lỗi. Cuối cùng, một cổng quyết định từ chối trả lời khi tình huống thiếu dữ kiện để kết luận.

Khung được so với năm cấu hình đối chứng chạy trên cùng mô hình `gemini-3.1-flash-lite`: trả lời trực tiếp, RAG cơ bản, và ba cấu hình mô phỏng Self-RAG/CRAG, tranh luận đa tác nhân và CRITIC; kèm bốn biến thể bỏ từng khối của khung. Bốn cấu hình được chạy lại trên hai mô hình mã nguồn mở, `Qwen4-35B-A3B` và `gpt-oss-120b`. Bộ dữ liệu kiểm thử gồm 150 tình huống thuộc bốn lĩnh vực dân sự, thương mại, doanh nghiệp và lao động, chia thành bốn nhóm: một bước, nhiều bước, xung đột giữa luật chung và luật chuyên ngành, và thiếu dữ kiện quyết định. Mọi tình huống đã được một người học Luật xem lại; 122 tình huống được đóng băng làm tập kiểm thử. Bộ chấm bốn tầng (truy xuất, trích dẫn và căn cứ, suy luận, từ chối) dùng mô hình giám khảo DeepSeek, khác họ với cả ba mô hình sinh. So với tác giả chấm, giám khảo đạt κ = 0,64 về đúng sai của suy luận trên tập phát triển nhưng chỉ 0,37 trên tập kiểm thử (mỗi mẫu 30 câu); nhãn mệnh đề khớp hoàn toàn trên 50 cặp, nhưng mẫu này ít trường hợp khó và nhãn mệnh đề còn dao động khi chấm lại. Phép thử thống kê được chốt trước khi chạy tập kiểm thử.

Kết quả chính là khung ít trả lời hơn khi tình huống thiếu dữ kiện quyết định, đổi bằng một phần độ phủ. Trên mô hình chính, khung vẫn trả lời 27,3% số tình huống này, so với 54,5% của tranh luận đa tác nhân, và từ chối nhầm 11% số tình huống trả lời được. Các tỉ lệ này là 33,3%, 81,8% và 4% trên Qwen, 42,4%, 72,7% và 13% trên `gpt-oss-120b`. Khi tính cả câu trả lời đúng lẫn lần từ chối đúng, khung xử lý đúng 80,3% tình huống trên mô hình chính, cao hơn RAG cơ bản (55,7%) nhưng chưa hơn có ý nghĩa thống kê so với tranh luận (77,0%). Trên Qwen, chênh lệch so với RAG cơ bản lớn hơn (86,1% so với 54,1%); trên `gpt-oss-120b`, chênh lệch nhỏ hơn (56,6% so với 45,1%) và chưa đủ bằng chứng. Tranh luận làm tăng tỉ lệ trả lời đúng trên Gemini và Qwen, chủ yếu nhờ tập đoạn trích mà ba tác nhân tự truy xuất; kết quả này chưa lặp lại được trên `gpt-oss-120b`. Đề tài chưa đủ bằng chứng về tác dụng của kiểm chứng bằng công cụ và kiểm tra thứ bậc luật. Sau khi phân tích lỗi, đề tài cải tiến cổng quyết định; trong một phép thử thăm dò trên Gemini và Qwen, số lần từ chối nhầm giảm từ 14 xuống 1, còn số lần từ chối đúng gần như không đổi (46 và 44). Hạn chế chính là bộ dữ liệu nhỏ, giám khảo chỉ khớp với người ở mức thấp trên tập kiểm thử, phần lớn phân tích chỉ chạy trên một mô hình, kho không có văn bản dưới luật, và bước phán xét mệnh đề trong khung vẫn do chính mô hình nền thực hiện.

---

## A MULTI-AGENT SELF-VERIFICATION FRAMEWORK FOR MITIGATING LARGE LANGUAGE MODEL HALLUCINATION IN VIETNAMESE STATUTORY LEGAL REASONING

### ABSTRACT

When resolving a legal case, a large language model may cite the right article and still reach the wrong conclusion. It may overlook a condition of application, apply the Civil Code where a specialised law has its own rule, or reach a conclusion when a decisive fact is missing. This thesis proposes a multi-agent self-verification framework for Vietnamese statutory law with six components: case analysis; a debate among three agents representing the general law, the specialised law and a critic; claim-level verification against the statute corpus; a check of the order of application between general and specialised law; repair guided by the detected errors; and a gate that abstains when the case lacks the facts needed for a conclusion.

The framework is compared with five baselines that run on the same model, `gemini-3.1-flash-lite`: direct answering, naive RAG, and prompt-based simulations of Self-RAG/CRAG, multi-agent debate and CRITIC, together with four ablations that each remove one component. Four configurations are repeated on two open-weight generators, `Qwen4-35B-A3B` and `gpt-oss-120b`. The benchmark contains 150 cases across civil, commercial, enterprise and labour law, in four groups: single-step, multi-step, general–specialised law conflict, and missing facts (a decisive fact is absent). Every case was reviewed by a law student, and 122 cases were frozen as a locked test set. A four-tier scorer (retrieval, citation and grounding, reasoning, abstention) relies on a DeepSeek judge from a different model family than any of the three generators. Against the author's grading, the judge reaches κ = 0.64 on reasoning correctness on the development set but only 0.37 on the locked test set (30 answers each); claim labels agree fully on 50 pairs, but this sample contains few hard cases, and claim-level scores still vary when answers are re-graded. The statistical tests were fixed before the locked run.

The main finding is that the framework answers less often when a decisive fact is missing, at the cost of some coverage. On the main model it still answers 27.3% of these cases, against 54.5% for multi-agent debate, and wrongly refuses 11% of answerable cases; these rates are 33.3%, 81.8% and 4% on Qwen, and 42.4%, 72.7% and 13% on `gpt-oss-120b`. Counting both correct answers and correct refusals, the framework handles 80.3% of cases correctly on the main model, more than naive RAG (55.7%) but not significantly more than debate (77.0%). Its margin over naive RAG is larger on Qwen (86.1% against 54.1%), but smaller on `gpt-oss-120b` (56.6% against 45.1%), where the evidence is insufficient. Debate raises the rate of correct answers on Gemini and Qwen, mostly because of the excerpts its three agents retrieve; this result is not replicated on `gpt-oss-120b`. The evidence for tool-based verification and for the check between general and specialised law is insufficient. After an error analysis the gate was revised; in an exploratory test on Gemini and Qwen, wrong refusals fell from 14 to 1 while correct refusals stayed almost the same (46 and 44). The main limitations are the small benchmark, low agreement between the judge and the author's grading on the test set, most analyses running on a single model, a corpus without sub-statutory documents, and claim judgement inside the framework still being made by the base model itself.

---

## DANH MỤC HÌNH VẼ

- Hình 4.1. Kiến trúc tổng thể của khung thực nghiệm
- Hình 4.2. Luồng xử lý sáu khối của B4
- Hình 5.1. Tỉ lệ xử lý đúng, độ phủ và Selective Accuracy của B4 theo ngưỡng τ trên tập phát triển
- Hình 5.2. Tỉ lệ xử lý đúng của mười cấu hình trên tập kiểm thử
- Hình 5.3. Tỉ lệ xử lý đúng của sáu cấu hình chính theo nhóm tình huống
- Hình 5.4. Độ phủ và Selective Accuracy của mười cấu hình
- Hình 5.5. Chênh lệch tỉ lệ xử lý đúng giữa B4 và từng biến thể loại bỏ khối

## DANH MỤC BẢNG BIỂU

- Bảng 2.1. Các reflection token của Self-RAG
- Bảng 2.2. Điểm EM trên tác vụ hỏi đáp với gpt-3.5-turbo
- Bảng 2.3. Kết quả trên ChatGPT
- Bảng 2.4. Đối chiếu các công trình theo những đặc điểm mà đề tài quan tâm
- Bảng 2.5. Ánh xạ từ công trình gốc sang cấu hình thực nghiệm
- Bảng 4.1. Các cấu hình thực nghiệm
- Bảng 4.2. Các biến thể ablation của B4
- Bảng 4.3. Các chỉ số đánh giá
- Bảng 4.4. Thứ tự gán mã lỗi
- Bảng 5.1. Phân bố tình huống theo lĩnh vực và nhóm
- Bảng 5.2. Bốn phép thử chính
- Bảng 5.3. Tham số của thực nghiệm
- Bảng 5.4. Độ khớp giữa giám khảo và người chấm
- Bảng 5.5. Kết quả trên tập phát triển
- Bảng 5.6. Kết quả tổng quát trên tập kiểm thử
- Bảng 5.7. Tỉ lệ xử lý đúng theo nhóm và theo lĩnh vực
- Bảng 5.8. Bốn phép thử chính trên tập kiểm thử
- Bảng 5.9. Các phép thử thăm dò
- Bảng 5.10. Lý do từ chối của B4 trên tập kiểm thử
- Bảng 5.11. B4 so với từng biến thể loại bỏ khối
- Bảng 5.12. Trích dẫn đủ căn cứ và suy luận đúng
- Bảng 5.13. Số lỗi E1–E5 theo cấu hình
- Bảng 5.14. Kết quả trên chín tình huống dễ tranh cãi
- Bảng 5.15. Tỉ lệ xử lý đúng trung bình theo cặp quy định xung đột
- Bảng 5.16. Chi phí mỗi tình huống
- Bảng 5.17. Các phép so sánh bổ sung trên tình huống trả lời được
- Bảng 5.18. B1 dùng đoạn trích của B2 so với B1 và B2 trên tập kiểm thử
- Bảng 5.19. Bốn phép so sánh trên Qwen4-35B-A3B
- Bảng 5.20. Tỉ lệ xử lý đúng của bốn cấu hình trên Qwen4-35B-A3B và Gemini
- Bảng 5.21. B4 với cổng ban đầu và cổng cải tiến trên tập kiểm thử

## DANH MỤC CÁC KÝ HIỆU VÀ CHỮ VIẾT TẮT

**Chữ viết tắt** (xếp theo ABC)

| Viết tắt | Tiếng Anh | Nghĩa |
|---|---|---|
| API | Application Programming Interface | Giao diện lập trình ứng dụng |
| BLDS | | Bộ luật Dân sự 2015 |
| BLLĐ | | Bộ luật Lao động 2019 |
| BM25 | Best Matching 25 | Hàm xếp hạng văn bản theo từ khoá |
| CI | Confidence Interval | Khoảng tin cậy |
| CRAG | Corrective Retrieval Augmented Generation | Truy xuất tăng cường có hiệu chỉnh |
| EM | Exact Match | Tỉ lệ câu trả lời khớp chính xác đáp án (Bảng 2.2) |
| FAR | False Acceptance Rate | Tỉ lệ chấp nhận sai: tỉ lệ tình huống phải từ chối mà vẫn trả lời |
| FRR | False Rejection Rate | Tỉ lệ từ chối sai: tỉ lệ tình huống trả lời được mà lại từ chối |
| JSON | JavaScript Object Notation | Định dạng dữ liệu có cấu trúc dùng cho đầu ra của mô hình |
| LDN | | Luật Doanh nghiệp 2020 |
| LLM | Large Language Model | Mô hình ngôn ngữ lớn |
| LTM | | Luật Thương mại 2005 |
| NFC | Normalization Form C | Dạng chuẩn hoá Unicode dùng khi so khớp câu trích |
| NLI | Natural Language Inference | Suy luận ngôn ngữ tự nhiên |
| RAG | Retrieval-Augmented Generation | Truy xuất tăng cường sinh văn bản |
| RQ | Research Question | Câu hỏi nghiên cứu (RQ1–RQ4) |
| RRF | Reciprocal Rank Fusion | Gộp nhiều danh sách kết quả theo nghịch đảo thứ hạng |
| SHA | Secure Hash Algorithm | Họ hàm băm dùng cho khoá cache và đóng băng tập kiểm thử |

**Ký hiệu**

| Ký hiệu | Nghĩa |
|---|---|
| B0, B1, B1+, B2, B3, B4 | Sáu cấu hình thực nghiệm: trả lời trực tiếp, RAG cơ bản, tự phản tỉnh, tranh luận đa tác nhân, kiểm chứng bằng công cụ, khung đề xuất |
| B1 dùng đoạn trích của B2 | Cấu hình của phân tích bổ sung (mục 5.9): RAG một lượt trên đúng tập đoạn trích mà ba tác nhân của B2 truy xuất |
| E1–E5 | Mã lỗi: trích dẫn bịa, dẫn sai, trích đúng ít nhất một phần nhưng suy luận sai, sai ở tình huống xung đột, không từ chối khi phải từ chối |
| F_claim | Tỉ lệ mệnh đề được căn cứ hỗ trợ trong một câu trả lời |
| H1–H4 | Bốn giả thuyết nghiên cứu |
| M1–M4 | Bốn phép so sánh trên hai mô hình mã nguồn mở (mục 5.10, Phụ lục A) |
| k | Số đoạn văn bản truy xuất mỗi lượt (k = 5; lần chạy bổ sung ở mục 5.9 dùng k = 11) |
| K | Số vòng sửa tối đa (K = 2) |
| K1, K2 | Hai phép so sánh tách số đoạn với cách tìm (mục 5.9) |
| X1, X2 | Hai phép so sánh tách tranh luận với truy xuất (mục 5.9) |
| κ | Hệ số kappa của Cohen, đo độ khớp giữa giám khảo và người chấm |
| τ | Ngưỡng F_claim của cổng quyết định (chốt τ = 0) |
