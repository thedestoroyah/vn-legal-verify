# CHƯƠNG 6. KẾT LUẬN VÀ HƯỚNG PHÁT TRIỂN

> **Trạng thái (21/12/2026):** nháp đầu, chờ tác giả duyệt. Số liệu lấy từ Chương 5 (tập kiểm thử `locked-v1`; phân tích bổ sung của Kế hoạch 4 ở mục 5.9, tag `locked-v1-x`).

## 6.1 Kết luận

### 6.1.1 Kết quả đạt được

Đề tài hoàn thành năm mục tiêu cụ thể đặt ra ở mục 1.2.2.

1. **Bộ dữ liệu kiểm thử.** Đề tài xây dựng 150 tình huống pháp lý có ngày xảy ra trên bốn lĩnh vực dân sự, lao động, doanh nghiệp và thương mại, chia thành bốn nhóm: một bước, nhiều bước, xung đột giữa luật chung và luật chuyên ngành (21 cặp quy định), và thiếu căn cứ. Mỗi tình huống có căn cứ bắt buộc ở cấp Điều, kết luận chấp nhận được và nhãn từ chối. Tác giả đối chiếu từng tình huống với văn bản gốc, và một người học Luật kiểm tra lại toàn bộ. 122 tình huống được đóng băng làm tập kiểm thử trước khi xem kết quả của các cấu hình chính.
2. **Khung đề xuất B4** gồm sáu khối: phân tích tình huống, tranh luận ba tác nhân, kiểm chứng mệnh đề bằng công cụ, kiểm tra thứ bậc luật, sửa theo lỗi phát hiện được và cổng quyết định. Mỗi khối tắt được độc lập để làm thực nghiệm loại bỏ khối.
3. **Năm cấu hình đối chứng** chạy trên cùng mô hình `gemini-3.1-flash-lite`, cùng kho văn bản và cùng bộ truy xuất: trả lời trực tiếp, RAG cơ bản, và ba bản mô phỏng tự phản tỉnh, tranh luận đa tác nhân, kiểm chứng bằng công cụ.
4. **Bộ chấm bốn tầng** (truy xuất, trích dẫn và căn cứ, suy luận, từ chối) cùng hệ thống phân loại lỗi E1–E5, dùng mô hình giám khảo khác họ với mô hình chính. So với người chấm, giám khảo đạt κ = 1,00 trên 50 cặp mệnh đề và κ = 0,64 trên 30 câu trả lời. Khi chấm lại cùng một câu trả lời, nhãn suy luận của giám khảo chỉ đổi ở 3 trên 639 cặp.
5. **Thực nghiệm chạy một lần trên tập kiểm thử**, với phương pháp thống kê chốt trước, thực nghiệm loại bỏ từng khối, phân tích lỗi và đọc tay các tình huống dễ tranh cãi. Sau đó, một phân tích bổ sung khai riêng, chốt cách đọc trước khi chạy, tách đóng góp của tranh luận khỏi đóng góp của việc đọc nhiều Điều hơn. Mọi lượt gọi mô hình được lưu cache và vết thực thi, nên các bảng ở Chương 5 tái lập được từ kết quả đã lưu.

Kết quả chính: B4 xử lý đúng 80,3% tình huống của tập kiểm thử, cao nhất trong mười cấu hình, so với 55,7% của RAG cơ bản và 77,0% của tranh luận đa tác nhân. Ưu thế của B4 so với tranh luận đa tác nhân nằm ở nhóm thiếu căn cứ (72,7% so với 45,5%). Ở các tình huống trả lời được, B4 không hơn tranh luận đa tác nhân vì cổng quyết định từ chối nhầm 10 trên 89 tình huống. Phân tích bổ sung cho thấy ở nhóm này, phần lớn ưu thế của tranh luận so với RAG cơ bản đến từ việc các tác nhân đọc nhiều Điều hơn.

### 6.1.2 Trả lời các câu hỏi nghiên cứu

**RQ1. Trích dẫn đúng và suy luận đúng lệch nhau đến mức nào?** Mức lệch phụ thuộc vào việc mô hình có văn bản luật trong ngữ cảnh hay không. Khi trả lời từ trí nhớ, 37% số câu trả lời trích đủ mọi Điều căn cứ bắt buộc vẫn đi đến kết luận sai. Khi có đoạn văn bản truy xuất, tỉ lệ này còn 7–9%; với tranh luận đa tác nhân còn 2–5%. Chiều ngược lại cũng không chặt: nhiều câu trả lời trích thiếu căn cứ vẫn kết luận đúng. Chỉ số trích dẫn vì vậy không thay được việc chấm suy luận. Lỗi phổ biến nhất trên tập kiểm thử cũng không nằm ở trích dẫn mà ở việc vẫn trả lời khi tình huống thiếu dữ kiện quyết định (E5): năm cấu hình đối chứng trả lời từ 55% đến 88% số tình huống phải từ chối.

**RQ2. Tranh luận đa tác nhân đóng góp gì, và các tác nhân có củng cố sai lầm của nhau không?** Giả thuyết H1 được ủng hộ: trên các tình huống trả lời được, tranh luận đa tác nhân xử lý đúng 88,8% so với 64,0% của RAG cơ bản (p sau hiệu chỉnh Holm 0,001). Trong khung đề xuất, bỏ tranh luận làm tỉ lệ xử lý đúng giảm 23 điểm phần trăm, tức gần như toàn bộ mức tăng của khung. Tuy vậy, phần lớn mức tăng này không đến từ việc các tác nhân phản biện lẫn nhau mà từ việc mỗi tác nhân tự truy xuất theo góc nhìn riêng, nhờ đó đọc gấp đôi số Điều. Phân tích bổ sung cho một lượt RAG đọc đúng tập đoạn trích của ba tác nhân: cấu hình này đạt 84,3% trên tình huống trả lời được, tức khoảng 80% mức tranh luận hơn RAG cơ bản. Chênh lệch còn lại giữa tranh luận và RAG đọc rộng chỉ 4,5 điểm phần trăm (4 cụm lệch, đều nghiêng về tranh luận), nên không phát hiện đóng góp riêng của tranh luận ở nhóm này. Đóng góp của tranh luận thấy rõ hơn ở việc từ chối: ở nhóm thiếu căn cứ, RAG đọc rộng trả lời 75,8% số tình huống, tranh luận trả lời 54,5%. Về phần thứ hai của câu hỏi, cài đặt cuối cùng cho mỗi tác nhân tự truy xuất thay vì dùng chung một ngữ cảnh, nên câu hỏi được trả lời qua các tình huống tranh luận sai. Trong tám câu trả lời sai của tranh luận đa tác nhân, chỉ một trường hợp có cả ba tác nhân cùng đi đến một kết luận sai. Phần lớn còn lại là các tác nhân bất đồng và bước tổng hợp chọn phương án sai hoặc thiếu. Trên dữ liệu này, đồng thuận sai ít gặp hơn tổng hợp sai.

**RQ3. Kiểm chứng mệnh đề bằng công cụ và kiểm tra thứ bậc luật phát hiện và sửa được lỗi đến đâu?** Ở mức thấp. Giả thuyết H2 chưa đủ bằng chứng: khi đứng riêng sau RAG cơ bản, bước kiểm chứng kích hoạt sửa ở 27 trên 122 câu nhưng chỉ sửa đúng một câu, và kết quả gần như trùng RAG cơ bản. Trong khung đề xuất, cùng bước đó giảm tỉ lệ câu có mệnh đề không được hỗ trợ từ 32,9% xuống 21,4%, nhưng chỉ tăng tỉ lệ xử lý đúng 5,7 điểm phần trăm, phần lớn nhờ gỡ các báo động xung đột của khối thứ bậc. Giả thuyết H3 chưa đủ bằng chứng và kết quả nghiêng về phía không có tác dụng: khối thứ bậc chỉ báo xung đột ở 5 trên 33 tình huống xung đột, báo nhầm thêm 5 tình huống khác, và bỏ khối này không làm khung kém đi. Lỗi chọn sai giữa luật chung và luật chuyên ngành chủ yếu được xử lý ở bước tranh luận, nơi có một tác nhân riêng cho luật chuyên ngành.

**RQ4. Cổng quyết định có giảm trả lời ở tình huống thiếu căn cứ mà vẫn giữ độ phủ không?** Được một nửa. Giả thuyết H4 được ủng hộ một phần: cổng giảm tỉ lệ trả lời ở nhóm thiếu căn cứ từ 51,5% xuống 27,3% (p sau hiệu chỉnh Holm 0,023), nhưng độ phủ trên các tình huống trả lời được giảm 7,9 điểm phần trăm với cận trên khoảng tin cậy 13,8 điểm, vượt ngưỡng 10 điểm đã chốt. Hai phần ba số lần từ chối đúng đến từ chính bản tổng hợp sau tranh luận. Tác nhân phản biện báo thiếu dữ kiện thì đúng 8 lần và nhầm 7 lần, vì đôi khi đòi những thông tin không quyết định kết luận hoặc liệt kê quy định pháp luật như thể đó là dữ kiện còn thiếu.

Tóm lại, câu hỏi nghiên cứu chính có hai phần trả lời. Cung cấp đúng căn cứ không bảo đảm suy luận đúng, nhất là khi mô hình không có văn bản luật trong ngữ cảnh. Khung tự kiểm chứng đa tác nhân giảm được lỗi mà RAG cơ bản bỏ sót, nhưng phần giảm đến từ hai nguồn: truy xuất theo ba góc nhìn của các tác nhân, giúp ở tình huống trả lời được, và việc từ chối nhờ tranh luận cùng cổng quyết định, giúp ở tình huống thiếu căn cứ. Kiểm chứng mệnh đề và kiểm tra thứ bậc luật, hai khối được kỳ vọng nhắm trực tiếp vào lỗi áp dụng luật, gần như không đóng góp trong cấu hình đã thử.

## 6.2 Hạn chế

Các hạn chế đã được nêu chi tiết ở mục 5.10.2–5.10.4. Những hạn chế ảnh hưởng nhiều nhất đến cách đọc kết quả gồm:

- **Quy mô dữ liệu nhỏ.** 122 tình huống kiểm thử, trong đó mỗi nhóm khoảng 24–33 tình huống, nên chỉ các chênh lệch lớn đạt ý nghĩa thống kê. Kết luận "chưa đủ bằng chứng" của H2 và H3 không đồng nghĩa với không có tác dụng.
- **Một mô hình chính duy nhất** (`gemini-3.1-flash-lite`). Chưa biết các kết luận có giữ nguyên với mô hình mạnh hơn hoặc yếu hơn hay không.
- **Khối kiểm chứng là mô hình tự kiểm đầu ra của chính nó.** Công cụ tra Điều độc lập với đường sinh, nhưng nhãn mệnh đề bên trong khung vẫn do mô hình chính gán. Đây có thể là lý do chính khiến kiểm chứng ít tác dụng.
- **Tranh luận gắn với truy xuất rộng hơn.** Phân tích tách hai nguồn đóng góp chạy sau khi đã thấy kết quả tập kiểm thử, chỉ làm cho tranh luận đa tác nhân (chưa làm bên trong khung đề xuất), và với 4 cụm lệch thì không đủ để kết luận về một đóng góp nhỏ của tranh luận ở tình huống trả lời được.
- **Kho văn bản** là bản gốc chưa hợp nhất sửa đổi và không có Nghị định, Thông tư; tình huống là tình huống soạn, không phải câu hỏi thật của người dùng.
- **Bộ chấm** khắt khe hơn người ở cấp Khoản, tính trích dẫn cấp Điểm là trích dẫn bịa, và nhãn mệnh đề dao động khi chấm lại (F_claim khác nhau ở 18,6% số cặp chấm hai lần). Độ khớp với người mới được đo trên tập phát triển.
- **Các cấu hình đối chứng là bản mô phỏng bằng prompt**, không phải bản tái tạo các phương pháp gốc.

## 6.3 Hướng phát triển

Các hướng dưới đây xuất phát trực tiếp từ kết quả và hạn chế của đề tài, xếp theo mức gần với kết quả hiện có.

1. **Truy xuất theo nhiều góc nhìn như một khối riêng.** Phân tích bổ sung cho thấy RAG một tác nhân đọc đúng tập đoạn trích của ba tác nhân đạt gần mức tranh luận trên tình huống trả lời được, với 4 lượt gọi thay vì 10. Hướng tiếp theo là thay khối tranh luận trong khung bằng truy xuất theo nhiều góc nhìn, giữ cổng và kiểm chứng, rồi so trên tình huống mới; đồng thời so với một truy vấn duy nhất có k lớn hơn, để biết lợi ích đến từ số đoạn nhiều hơn hay từ sự đa dạng của truy vấn. Cần kiểm tra thêm việc bỏ tranh luận có làm mất phần từ chối đúng ở nhóm thiếu căn cứ hay không.
2. **Bộ kiểm chứng độc lập với mô hình sinh.** Dùng một mô hình khác, hoặc một mô hình NLI được huấn luyện cho văn bản pháp luật tiếng Việt, để gán nhãn mệnh đề trong khối kiểm chứng. Hướng này kiểm tra trực tiếp giả định rằng kiểm chứng ít tác dụng vì mô hình tự kiểm chính nó.
3. **Cải thiện tác nhân phản biện và cổng.** Yêu cầu phản biện phân biệt dữ kiện quyết định kết luận với thông tin chỉ cần để tính con số cụ thể, và không liệt kê quy định pháp luật như dữ kiện thiếu. Cổng có thể sinh câu trả lời có điều kiện ("nếu… thì…") cho tình huống thiếu căn cứ thay vì chỉ từ chối, đúng như thiết kế ban đầu.
4. **Xem lại khối thứ bậc luật.** Thử khối này trên pipeline không có tranh luận, hoặc trên kho có thêm văn bản dưới luật, nơi quan hệ thứ bậc nhiều tầng hơn. Nếu vẫn không có tác dụng thì bỏ khối này để giảm chi phí.
5. **Mở rộng đánh giá.** Thêm mô hình chính thứ hai; tăng số tình huống, nhất là nhóm thiếu căn cứ và nhóm xung đột; dùng câu hỏi thật của người dùng; đo lại độ khớp giữa giám khảo và người trên tập kiểm thử; cho phép trích dẫn đến cấp Điểm.
6. **Mở rộng kho văn bản** với văn bản hợp nhất và văn bản dưới luật (Nghị định, Thông tư), kèm hiệu lực theo thời gian, để các tình huống có thể dùng số liệu và thủ tục thực tế.
7. **Công bố bộ dữ liệu kiểm thử** (bỏ phần ghi chú nội bộ) để các nghiên cứu khác so sánh trên cùng bốn lĩnh vực và bốn nhóm tình huống.
