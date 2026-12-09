# PHẦN ĐẦU KHOÁ LUẬN

> **Trạng thái (09/12/2026):** nháp, chờ tác giả duyệt. Thứ tự theo Hướng dẫn trình bày của Khoa (mục "Quyển Khóa luận bao gồm"): bìa chính, bìa phụ, lời cảm ơn, lời cam đoan, tóm tắt/abstract, mục lục, danh mục hình, danh mục bảng, danh mục ký hiệu và chữ viết tắt. Bìa và mục lục làm khi dựng file docx theo template. Chỗ đánh dấu `[TODO-khoá]` điền sau khi có kết quả tập khoá; chỗ `[Tác giả: ...]` do tác giả điền.

---

## LỜI CẢM ƠN

Tôi xin chân thành cảm ơn Thầy PGS.TS. Lê Anh Cường đã hướng dẫn tôi trong suốt quá trình thực hiện khoá luận này, tiếp nối từ dự án công nghệ thông tin cùng đề tài gốc. [Tác giả: thêm điều cụ thể muốn cảm ơn Thầy, nếu có.]

Tôi cảm ơn bạn Hoàng Sinh Hùng, người cùng tôi thực hiện dự án công nghệ thông tin, đã đồng ý để khoá luận dùng lại phần hạ tầng hai chúng tôi đã xây dựng. Tôi cũng cảm ơn [Tác giả: tên người học Luật, hoặc ghi "một người bạn đang học ngành Luật" nếu người đó không muốn nêu tên] đã kiểm tra độc lập cả 150 tình huống của bộ dữ liệu kiểm thử. Phần kiểm tra này giúp bảo đảm căn cứ và kết luận của từng tình huống đúng về mặt pháp lý.

Tôi cảm ơn quý thầy cô Khoa Công nghệ Thông tin, Trường Đại học Tôn Đức Thắng, và gia đình đã tạo điều kiện để tôi hoàn thành khoá luận.

TP. Hồ Chí Minh, ngày ... tháng ... năm 2027

Tác giả

(Ký tên và ghi rõ họ tên)

Phạm Huỳnh Quốc Đạt

---

## LỜI CAM ĐOAN — TRANG XÁC NHẬN (Mẫu 4-1)

*(Nội dung theo mẫu bắt buộc của trường, chỉ điền thông tin.)*

Công trình được hoàn thành tại Trường Đại học Tôn Đức Thắng

Cán bộ hướng dẫn khoa học: PGS.TS. Lê Anh Cường

(Ghi rõ học hàm, học vị, họ tên và chữ ký)

Khóa luận tốt nghiệp được bảo vệ tại Hội đồng đánh giá Khóa luận tốt nghiệp của Trường Đại học Tôn Đức Thắng vào ngày … /…/……

Xác nhận của Chủ tịch Hội đồng đánh giá Khóa luận tốt nghiệp và Trưởng khoa quản lý chuyên ngành sau khi nhận Khóa luận tốt nghiệp đã được sửa chữa (nếu có).

CHỦ TỊCH HỘI ĐỒNG — TRƯỞNG KHOA

---

## CÔNG TRÌNH ĐƯỢC HOÀN THÀNH TẠI TRƯỜNG ĐẠI HỌC TÔN ĐỨC THẮNG (Mẫu 4-2)

*(Nội dung theo mẫu bắt buộc của trường, chỉ điền tên giảng viên hướng dẫn.)*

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

Khi giải quyết một tình huống pháp lý, mô hình ngôn ngữ lớn có thể trích đúng Điều luật mà vẫn kết luận sai. Mô hình có thể bỏ sót điều kiện áp dụng, dùng Bộ luật Dân sự trong khi luật chuyên ngành có quy định riêng, hoặc vẫn kết luận khi tình huống thiếu dữ kiện quyết định. Đề tài đề xuất một khung tự kiểm chứng đa tác nhân cho văn bản quy phạm pháp luật Việt Nam. Sau bước phân tích tình huống, ba tác nhân theo góc nhìn luật chung, luật chuyên ngành và phản biện tranh luận để đưa ra câu trả lời. Từng mệnh đề của câu trả lời được kiểm chứng với kho văn bản luật, quan hệ thứ bậc giữa luật chung và luật chuyên ngành được kiểm tra riêng, rồi câu trả lời được sửa theo danh sách lỗi. Cuối cùng, một cổng quyết định từ chối trả lời khi không đủ căn cứ.

Khung được so với năm cấu hình đối chứng chạy trên cùng mô hình `gemini-3.1-flash-lite`: trả lời trực tiếp, RAG cơ bản, và ba cấu hình mô phỏng Self-RAG/CRAG, tranh luận đa tác nhân và CRITIC; kèm bốn biến thể bỏ từng khối của khung. Bộ dữ liệu kiểm thử gồm 150 tình huống thuộc bốn lĩnh vực dân sự, thương mại, doanh nghiệp và lao động, chia thành bốn nhóm: một bước, nhiều bước, xung đột giữa luật chung và luật chuyên ngành, và thiếu căn cứ. Mọi tình huống đã được một người học Luật kiểm tra; 122 tình huống được đóng băng làm tập khoá và chỉ chạy một lần. Bộ chấm bốn tầng (truy xuất, trích dẫn và căn cứ, suy luận, từ chối) dùng mô hình giám khảo DeepSeek, khác họ với mô hình chính. So với người chấm, giám khảo đạt κ = 1,00 trên 50 cặp mệnh đề và κ = 0,64 trên 30 câu trả lời. Phép thử thống kê được chốt trước khi chạy tập khoá.

[TODO-khoá: hai đến bốn câu kết quả chính: tỉ lệ xử lý đúng của B4 so với B1 và B2; kết luận H1–H4 (ủng hộ, chưa đủ bằng chứng hay ngược); mức lệch giữa trích dẫn đúng và suy luận đúng (RQ1); khối nào đóng góp, khối nào không; đánh đổi giữa tỉ lệ chấp nhận sai và độ phủ của cổng từ chối.] Hạn chế chính là bộ dữ liệu nhỏ, kho văn bản không có văn bản dưới luật, và bước phán xét mệnh đề bên trong khung vẫn do chính mô hình nền thực hiện.

---

## A MULTI-AGENT SELF-VERIFICATION FRAMEWORK FOR MITIGATING LARGE LANGUAGE MODEL HALLUCINATION IN VIETNAMESE STATUTORY LEGAL REASONING

### ABSTRACT

When resolving a legal case, a large language model may cite the right article and still reach the wrong conclusion. It may overlook a condition of application, apply the Civil Code where a specialised law has its own rule, or reach a conclusion when a decisive fact is missing. This thesis proposes a multi-agent self-verification framework for Vietnamese statutory law with six components: case analysis; a debate among three agents representing the general law, the specialised law and a critic; claim-level verification against the statute corpus; a check of the hierarchy between general and specialised law; repair guided by the detected errors; and a gate that abstains when the legal basis is insufficient.

The framework is compared with five baselines that run on the same model, `gemini-3.1-flash-lite`: direct answering, naive RAG, and prompt-based simulations of Self-RAG/CRAG, multi-agent debate and CRITIC, together with four ablations that each remove one component. The benchmark contains 150 cases across civil, commercial, enterprise and labour law, in four groups: single-step, multi-step, general–specialised law conflict, and insufficient basis. Every case was checked by a law student, and 122 cases were frozen as a locked test set that is run only once. A four-tier scorer (retrieval, citation and grounding, reasoning, abstention) relies on a DeepSeek judge from a different model family than the main model. Against human grading, the judge reaches κ = 1.00 on 50 claim pairs and κ = 0.64 on 30 answers. All statistical tests were pre-registered before the locked run.

[TODO-locked: two to four sentences of main results.] The main limitations are the small benchmark, a corpus without sub-statutory documents, and the fact that claim judgement inside the framework is still made by the base model itself.

---

## DANH MỤC HÌNH VẼ

*(Cập nhật khi Chương 5 có hình; số trang điền khi dựng docx.)*

- Hình 4.1. Kiến trúc tổng thể của khung thực nghiệm
- Hình 4.2. Luồng xử lý sáu khối của B4
- [TODO-khoá: các hình của Chương 5 (độ phủ, kết quả theo nhóm, kết quả tổng quát).]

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
- Bảng 5.5. Kết quả trên tập dev
- [TODO-khoá: Bảng 5.6 trở đi.]

## DANH MỤC CÁC KÝ HIỆU VÀ CHỮ VIẾT TẮT

**Chữ viết tắt** (xếp theo ABC)

| Viết tắt | Tiếng Anh | Nghĩa |
|---|---|---|
| API | Application Programming Interface | Giao diện lập trình ứng dụng |
| BLDS | | Bộ luật Dân sự 2015 |
| BLLĐ | | Bộ luật Lao động 2019 |
| CRAG | Corrective Retrieval Augmented Generation | Truy xuất tăng cường có hiệu chỉnh |
| FAR | False Acceptance Rate | Tỉ lệ chấp nhận sai: tỉ lệ tình huống phải từ chối mà vẫn trả lời |
| FRR | False Rejection Rate | Tỉ lệ từ chối sai: tỉ lệ tình huống trả lời được mà lại từ chối |
| JSON | JavaScript Object Notation | Định dạng dữ liệu có cấu trúc dùng cho đầu ra của mô hình |
| LDN | | Luật Doanh nghiệp 2020 |
| LLM | Large Language Model | Mô hình ngôn ngữ lớn |
| LTM | | Luật Thương mại 2005 |
| NLI | Natural Language Inference | Suy luận ngôn ngữ tự nhiên |
| RAG | Retrieval-Augmented Generation | Truy xuất tăng cường sinh văn bản |
| RQ | Research Question | Câu hỏi nghiên cứu (RQ1–RQ4) |

**Ký hiệu**

| Ký hiệu | Nghĩa |
|---|---|
| B0, B1, B1+, B2, B3, B4 | Sáu cấu hình thực nghiệm: trả lời trực tiếp, RAG cơ bản, tự phản tỉnh, tranh luận đa tác nhân, kiểm chứng bằng công cụ, khung đề xuất |
| E1–E5 | Mã lỗi: trích dẫn bịa, dẫn sai, trích đúng nhưng suy luận sai, sai ở tình huống xung đột, không từ chối khi phải từ chối |
| F_claim | Tỉ lệ mệnh đề được căn cứ hỗ trợ trong một câu trả lời |
| H1–H4 | Bốn giả thuyết nghiên cứu |
| k | Số đoạn văn bản truy xuất mỗi lượt (k = 5) |
| K | Số vòng sửa tối đa (K = 2) |
| κ | Hệ số kappa của Cohen, đo độ khớp giữa giám khảo và người chấm |
| τ | Ngưỡng F_claim của cổng quyết định (chốt τ = 0) |
