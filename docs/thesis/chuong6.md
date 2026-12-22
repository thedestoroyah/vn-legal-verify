# CHƯƠNG 6. KẾT LUẬN VÀ HƯỚNG PHÁT TRIỂN

## 6.1 Kết luận

### 6.1.1 Kết quả đạt được

Đề tài hoàn thành năm mục tiêu cụ thể đặt ra ở mục 1.2.2.

1. **Bộ dữ liệu kiểm thử** gồm 150 tình huống pháp lý có ngày xảy ra trên bốn lĩnh vực, có nhóm xung đột giữa luật chung và luật chuyên ngành (21 cặp quy định) và nhóm thiếu căn cứ. Tác giả đối chiếu từng tình huống với văn bản gốc, một người học Luật xem lại toàn bộ, và 122 tình huống được đóng băng làm tập kiểm thử trước khi chạy bất kỳ cấu hình nào trên tập này.
2. **Khung đề xuất B4** gồm sáu khối: phân tích tình huống, tranh luận ba tác nhân, kiểm chứng mệnh đề bằng công cụ, kiểm tra thứ bậc luật, sửa và cổng quyết định. Mỗi khối tắt được độc lập.
3. **Năm cấu hình đối chứng** trên cùng mô hình, kho văn bản và bộ truy xuất: trả lời trực tiếp, RAG cơ bản, và ba bản mô phỏng tự phản tỉnh, tranh luận đa tác nhân, kiểm chứng bằng công cụ.
4. **Bộ chấm bốn tầng** cùng hệ thống phân loại lỗi E1–E5, dùng mô hình giám khảo khác họ với mô hình chính. So với người chấm, giám khảo đạt κ = 1,00 trên 50 cặp mệnh đề và κ = 0,64 trên 30 câu trả lời.
5. **Thực nghiệm** trên tập kiểm thử theo phương pháp thống kê đăng ký trước, kèm thực nghiệm loại bỏ khối, phân tích lỗi và hai thực nghiệm bổ sung: tách tranh luận khỏi truy xuất, và lặp lại trên một mô hình sinh thứ hai.

Kết quả chính là khung đề xuất giảm việc trả lời khi thiếu căn cứ, đổi bằng một phần độ phủ. Trên `gemini-3.1-flash-lite`, B4 trả lời 27,3% số tình huống thiếu căn cứ, so với 54,5% của tranh luận đa tác nhân; trên `gpt-oss-120b`, hai tỉ lệ này là 42,4% và 72,7%. Cái giá là B4 từ chối nhầm 11% và 13% số tình huống trả lời được. Xét chung cả tập kiểm thử trên mô hình chính, B4 xử lý đúng 80,3% tình huống, hơn RAG cơ bản (55,7%) rõ rệt; so với tranh luận đa tác nhân (77,0%), chênh lệch 3,3 điểm phần trăm chưa có ý nghĩa thống kê.

### 6.1.2 Trả lời các câu hỏi nghiên cứu

**RQ1. Trích dẫn đúng và suy luận đúng lệch nhau đến mức nào?** Trên mô hình chính, 37% số câu trả lời từ trí nhớ trích đủ mọi Điều căn cứ mà vẫn bị chấm sai suy luận, hơn một nửa vì dẫn sai hoặc thiếu căn cứ dù kết luận đúng; khi có truy xuất, tỉ lệ này còn 2–9%. Trên mô hình thứ hai, tỉ lệ này là 22–29% dù có truy xuất. Trích dẫn đủ vì vậy không bảo đảm suy luận đúng, và mức lệch thay đổi theo mô hình. Lỗi phổ biến nhất trên tập kiểm thử cũng không nằm ở trích dẫn mà ở việc vẫn trả lời khi thiếu dữ kiện quyết định: năm cấu hình đối chứng trả lời 55–88% số tình huống phải từ chối.

**RQ2. Tranh luận đa tác nhân đóng góp gì, và các tác nhân có củng cố sai lầm của nhau không?** H1 được ủng hộ trên mô hình chính (88,8% so với 64,0% của RAG cơ bản, p sau hiệu chỉnh Holm 0,001) nhưng chưa lặp lại được trên mô hình thứ hai (58,4% so với 50,6%, p sau hiệu chỉnh 0,754). Riêng nhóm nhiều bước trên mô hình chính, chênh lệch cùng chiều nhưng chưa đủ ý nghĩa thống kê (+18,8 điểm, p = 0,146). Phần lớn mức tăng đến từ việc mỗi tác nhân tự truy xuất: một lượt RAG đọc đúng tập đoạn trích của ba tác nhân đạt 84,3%. Đề tài không phát hiện đóng góp riêng của các vòng trao đổi ở tình huống trả lời được trên cả hai mô hình. Về phần thứ hai của câu hỏi, trong tám câu trả lời sai của tranh luận, chỉ một câu do bước tổng hợp ghép sai các kết luận khác nhau; phần lớn là các tác nhân cùng thiếu căn cứ đúng. Tranh luận không sửa được lỗi chung này, nhưng đề tài chưa có bằng chứng rằng các tác nhân kéo nhau đi sai.

**RQ3. Kiểm chứng mệnh đề bằng công cụ và kiểm tra thứ bậc luật phát hiện và sửa được lỗi đến đâu?** Ở mức thấp. H2 chưa đủ bằng chứng: khi đứng riêng sau RAG cơ bản, bước kiểm chứng kích hoạt sửa ở 31 trên 122 câu nhưng chỉ hai câu chuyển từ sai thành đúng. Trong khung đề xuất, bước này giảm tỉ lệ câu có vấn đề ở mệnh đề hoặc trích dẫn từ 32,9% xuống 21,4%, chủ yếu vì sửa các mã trích dẫn sai định dạng. H3 cũng chưa đủ bằng chứng: bỏ khối thứ bậc không làm khung kém đi, nhưng phép thử gặp trần nên chỉ cho biết khối này thừa khi đã có tranh luận. Lỗi chọn sai giữa luật chung và luật chuyên ngành chủ yếu được xử lý nhờ tác nhân riêng cho luật chuyên ngành.

**RQ4. Cổng quyết định có giảm trả lời ở tình huống thiếu căn cứ mà vẫn giữ độ phủ không?** Được một nửa. H4 được ủng hộ một phần: cổng giảm tỉ lệ trả lời ở nhóm thiếu căn cứ từ 51,5% xuống 27,3% (p sau hiệu chỉnh Holm 0,023), nhưng độ phủ trên tình huống trả lời được giảm 7,9 điểm phần trăm với cận trên khoảng tin cậy 13,8 điểm, vượt ngưỡng 10 điểm đã chốt. Kết quả này nhạy với cách gán nhãn nhóm thiếu căn cứ (mục 5.4). Trên mô hình thứ hai, khung cũng trả lời ít hơn tranh luận đa tác nhân ở nhóm này (p sau hiệu chỉnh 0,008), với độ phủ giảm 13,5 điểm. Phản biện là tín hiệu có mặt ở hầu hết các lần từ chối, cả đúng lẫn nhầm; phần cổng chặn thêm đúng 8 lần và nhầm 7 lần, vì phản biện đôi khi đòi những thông tin không quyết định kết luận.

Tóm lại, cung cấp đúng căn cứ không bảo đảm suy luận đúng. Trên mô hình chính, khung giảm được lỗi mà RAG cơ bản bỏ sót nhờ phân vai truy xuất và nhờ từ chối. Chỉ phần từ chối lặp lại trên mô hình thứ hai, nên đó là đóng góp chắc nhất của khung; mức tăng độ đúng ở tình huống trả lời được cần kiểm lại với từng mô hình. Kiểm chứng mệnh đề và kiểm tra thứ bậc luật gần như không đóng góp trong cấu hình đã thử.

## 6.2 Hạn chế

Các hạn chế được nêu chi tiết ở mục 5.11.2–5.11.4. Bốn hạn chế ảnh hưởng nhiều nhất đến cách đọc kết quả là:

- **Quy mô dữ liệu nhỏ** và nhãn chỉ có một người kiểm ngoài tác giả. "Chưa đủ bằng chứng" ở H2 và H3 không đồng nghĩa với không có tác dụng.
- **Hai mô hình sinh, một mô hình cho phần lớn phân tích.** H2, H3, H4 và thực nghiệm loại bỏ khối chỉ chạy trên `gemini-3.1-flash-lite`. Hai mô hình được chấm bằng hai phiên bản giám khảo, và prompt chỉ được chỉnh trên Gemini.
- **Bộ chấm dựa vào một mô hình giám khảo**, khắt khe hơn người ở cấp Khoản, và nhãn mệnh đề dao động khi chấm lại. Độ khớp với người mới được đo trên tập phát triển.
- **Kho là văn bản gốc**, không có văn bản dưới luật; tình huống là tình huống soạn, không phải câu hỏi thật của người dùng.

## 6.3 Hướng phát triển

Các hướng dưới đây xuất phát trực tiếp từ kết quả và hạn chế của đề tài, xếp theo mức gần với kết quả hiện có.

1. **Phiên bản tiếp theo của khung, tập trung vào phản biện và cổng.** Đây là phần có tác dụng rõ nhất nhưng còn từ chối nhầm nhiều. Phản biện cần phân biệt dữ kiện quyết định kết luận với thông tin chỉ cần để tính con số cụ thể, và không liệt kê quy định pháp luật như dữ kiện thiếu. Cổng có thể sinh câu trả lời có điều kiện ("nếu… thì…") thay vì chỉ từ chối, đúng như thiết kế ban đầu. Vì prompt sẽ được chỉnh theo lỗi đã thấy, phiên bản này phải được đánh giá trên tình huống mới, với số tình huống thiếu căn cứ đủ lớn để phát hiện chênh lệch cỡ 10 điểm phần trăm.
2. **Truy xuất theo nhiều góc nhìn như một khối riêng.** Trên mô hình chính, RAG một tác nhân đọc đúng tập đoạn trích của ba tác nhân đạt gần mức tranh luận ở tình huống trả lời được, với 4 lượt gọi thay vì 10. Hướng tiếp theo là thay hai vòng tranh luận bằng truy xuất này cộng một tác nhân phản biện, rồi so với một truy vấn duy nhất có k lớn hơn và với cách lấy đa số nhiều câu trả lời có cùng số lượt gọi.
3. **Bộ kiểm chứng độc lập với mô hình sinh.** Dùng một mô hình khác, hoặc một mô hình NLI được huấn luyện cho văn bản pháp luật tiếng Việt, để gán nhãn mệnh đề trong khối kiểm chứng. Hướng này kiểm tra trực tiếp giả định rằng kiểm chứng ít tác dụng vì mô hình tự kiểm chính nó.
4. **Xem lại khối thứ bậc luật.** Thử khối này trên pipeline không có tranh luận, hoặc trên kho có thêm văn bản dưới luật, nơi quan hệ thứ bậc nhiều tầng hơn. Nếu vẫn không có tác dụng thì bỏ khối này để giảm chi phí.
5. **Mở rộng đánh giá.** Chạy đủ các biến thể loại bỏ khối trên mô hình thứ hai; tăng số tình huống, có hai người gán nhãn độc lập; dùng câu hỏi thật của người dùng; đo lại độ khớp giữa giám khảo và người trên tập kiểm thử; cho phép trích dẫn đến cấp Điểm.
6. **Mở rộng kho văn bản** với văn bản hợp nhất và văn bản dưới luật (Nghị định, Thông tư), kèm hiệu lực theo thời gian, để các tình huống dùng được số liệu và thủ tục thực tế.
7. **Công bố bộ dữ liệu kiểm thử** để các nghiên cứu khác so sánh trên cùng bốn lĩnh vực và bốn nhóm tình huống.
