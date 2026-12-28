# CHƯƠNG 6. KẾT LUẬN VÀ HƯỚNG PHÁT TRIỂN

## 6.1 Kết luận

### 6.1.1 Kết quả đạt được

Đề tài hoàn thành năm mục tiêu ở mục 1.2.2: bộ dữ liệu 150 tình huống có nhóm xung đột (21 cặp quy định) và nhóm thiếu dữ kiện, khung B4 sáu khối, năm cấu hình đối chứng trên cùng mô hình, bộ chấm bốn tầng có đo độ khớp với người, và thực nghiệm trên 122 tình huống đã đóng băng với phép thử thống kê chốt trước. Hai thực nghiệm bổ sung tách các vòng tranh luận khỏi phần truy xuất, và lặp lại bốn cấu hình trên một mô hình sinh thứ hai.

Kết quả chính là khung đề xuất giảm việc trả lời khi thiếu dữ kiện, đổi bằng một phần độ phủ. Trên `gemini-3.1-flash-lite`, B4 trả lời 27,3% số tình huống thiếu dữ kiện, so với 54,5% của tranh luận đa tác nhân; trên `gpt-oss-120b`, hai tỉ lệ này là 42,4% và 72,7%. Cái giá là B4 từ chối nhầm 11% và 13% số tình huống trả lời được.

Xét chung cả tập kiểm thử trên mô hình chính, B4 xử lý đúng 80,3% tình huống, cao hơn RAG cơ bản 24,6 điểm phần trăm (khoảng tin cậy [15,0; 34,4], p < 0,001). Trên mô hình thứ hai, B4 cao hơn RAG cơ bản 11,5 điểm ([0,8; 22,3], p = 0,090), nên ưu thế này chưa được xác nhận. Hai phép so sánh này được tính thêm, ngoài các phép thử đã chốt trước. So với tranh luận đa tác nhân, B4 chưa hơn có ý nghĩa thống kê trên mô hình nào.

### 6.1.2 Trả lời các câu hỏi nghiên cứu

**RQ1. Trích dẫn đúng và suy luận đúng lệch nhau đến mức nào?** Trên mô hình chính, trong 43 câu trả lời từ trí nhớ có trích đủ Điều căn cứ, 16 câu (37%) bị chấm sai suy luận. Theo lời giải thích của giám khảo, chín câu có kết luận đúng nhưng dẫn sai Khoản, Điểm hoặc thiếu căn cứ; bảy câu (16%) sai ở kết luận hoặc áp dụng nhầm quy định. Khi có truy xuất, tỉ lệ bị chấm sai còn 2–9%. Trên mô hình thứ hai, tỉ lệ này là 22–29%, nhưng đề tài chưa tách phần sai kết luận với phần dẫn sai Khoản. Lỗi phổ biến nhất trên tập kiểm thử cũng không nằm ở trích dẫn mà ở việc vẫn trả lời khi thiếu dữ kiện quyết định: năm cấu hình đối chứng trả lời 55–88% số tình huống phải từ chối.

**RQ2. Tranh luận đa tác nhân đóng góp gì, và các tác nhân có củng cố sai lầm của nhau không?** H1 được ủng hộ trên mô hình chính (88,8% so với 64,0% của RAG cơ bản, p sau hiệu chỉnh Holm 0,001) nhưng chưa lặp lại được trên mô hình thứ hai (58,4% so với 50,6%, p sau hiệu chỉnh 0,754). Riêng nhóm nhiều bước trên mô hình chính, chênh lệch cùng chiều nhưng chưa đủ ý nghĩa thống kê (+18,8 điểm, p = 0,146). Phần lớn mức tăng đến từ tập đoạn trích mà ba tác nhân tự truy xuất: một lượt RAG đọc đúng tập này đạt 84,3%. Khi thử tăng số đoạn của một truy vấn lên xấp xỉ tập này (k = 11), đề tài chưa tách được phần do số đoạn với phần do cách tìm: cả hai chênh lệch đều dương nhưng chưa có ý nghĩa thống kê (p sau hiệu chỉnh 0,186). Đề tài không phát hiện đóng góp riêng của các vòng trao đổi ở tình huống trả lời được trên cả hai mô hình. Về phần thứ hai của câu hỏi, trong tám câu trả lời sai của tranh luận, lỗi thường gặp nhất là các tác nhân cùng thiếu căn cứ đúng. Đề tài chưa có bằng chứng rằng các tác nhân kéo nhau đi sai, và cũng chưa kiểm được khả năng tranh luận sửa lỗi chung.

**RQ3. Kiểm chứng mệnh đề bằng công cụ và kiểm tra thứ bậc luật phát hiện và sửa được lỗi đến đâu?** Ở mức thấp. H2 chưa đủ bằng chứng: khi đứng riêng sau RAG cơ bản, bước kiểm chứng kích hoạt sửa ở 31 trên 122 câu nhưng chỉ hai câu chuyển từ sai thành đúng. Trong khung đề xuất, bước này giảm tỉ lệ câu có vấn đề ở mệnh đề hoặc trích dẫn từ 32,9% xuống 21,4%, chủ yếu vì sửa các mã trích dẫn sai định dạng. H3 cũng chưa đủ bằng chứng: bỏ khối thứ bậc không làm khung kém đi, nhưng phép thử còn rất ít chỗ để phát hiện cải thiện, nên chỉ cho biết đề tài không thấy khối này đóng góp thêm khi đã có tranh luận. Lỗi chọn sai giữa luật chung và luật chuyên ngành phần lớn được xử lý nhờ tập đoạn trích mà ba tác nhân tự truy xuất.

**RQ4. Cổng quyết định có giảm trả lời ở tình huống thiếu dữ kiện mà vẫn giữ độ phủ không?** Chỉ đạt một phần. Cổng giảm tỉ lệ trả lời ở nhóm thiếu dữ kiện từ 51,5% xuống 27,3% (p sau hiệu chỉnh Holm 0,023), nhưng độ phủ trên tình huống trả lời được giảm 7,9 điểm phần trăm với cận trên khoảng tin cậy 13,8 điểm, vượt ngưỡng 10 điểm đã chốt; H4 vì vậy được ủng hộ một phần. Kết quả này nhạy với cách gán nhãn nhóm thiếu dữ kiện (mục 5.4). Trên mô hình thứ hai, khung cũng trả lời ít hơn tranh luận đa tác nhân ở nhóm này (p sau hiệu chỉnh 0,008), với độ phủ giảm 13,5 điểm. Phản biện báo thiếu dữ kiện ở hầu hết các lần từ chối, cả đúng lẫn nhầm; phần cổng chặn thêm đúng 8 lần và nhầm 7 lần, vì phản biện đôi khi đòi những thông tin không quyết định kết luận.

Tóm lại, có đủ Điều căn cứ trong prompt vẫn chưa bảo đảm suy luận đúng: tỉ lệ sai là 5–11% trên Gemini và 27–32% trên mô hình thứ hai (mục 5.6). Trên mô hình chính, khung giảm được lỗi mà RAG cơ bản bỏ sót nhờ tập đoạn trích mà ba tác nhân tự truy xuất và nhờ từ chối. Chỉ phần từ chối lặp lại trên mô hình thứ hai, nên đó là đóng góp chắc nhất của khung; mức tăng độ đúng ở tình huống trả lời được cần kiểm lại với từng mô hình. Trong cấu hình đã thử, đề tài chưa đủ bằng chứng rằng kiểm chứng mệnh đề và kiểm tra thứ bậc luật làm tăng tỉ lệ xử lý đúng.

## 6.2 Hạn chế

Các hạn chế được nêu chi tiết ở mục 5.11.2–5.11.4. Năm hạn chế ảnh hưởng nhiều nhất đến cách đọc kết quả là:

- **Quy mô dữ liệu nhỏ** và nhãn chỉ có một người kiểm ngoài tác giả. "Chưa đủ bằng chứng" ở H2 và H3 không đồng nghĩa với không có tác dụng.
- **Cơ cấu tập kiểm thử do tác giả đặt.** Nhóm thiếu dữ kiện chiếm 27%; với các tỉ lệ đo được trên mô hình chính, khung chỉ hơn tranh luận khi nhóm này chiếm trên khoảng 17%.
- **Hai mô hình sinh, một mô hình cho phần lớn phân tích.** H2, H3, H4 và thực nghiệm loại bỏ khối chỉ chạy trên `gemini-3.1-flash-lite`. Prompt chỉ được chỉnh trên Gemini.
- **Bộ chấm dựa vào một mô hình giám khảo**, và nhãn mệnh đề dao động khi chấm lại. Về đúng sai của suy luận, giám khảo khớp với người chấm 26/30 câu trên tập phát triển (κ = 0,64) nhưng chỉ 22/30 câu trên tập kiểm thử (κ = 0,37; mẫu này chấm có công cụ hỗ trợ). Kết quả về từ chối không phụ thuộc giám khảo.
- **Kho là văn bản gốc**, không có văn bản dưới luật; tình huống là tình huống soạn, không phải câu hỏi thật của người dùng.

## 6.3 Hướng phát triển

Các hướng dưới đây xuất phát trực tiếp từ kết quả và hạn chế của đề tài, xếp theo mức gần với kết quả hiện có.

1. **Phiên bản tiếp theo của khung, tập trung vào phản biện và cổng.** Đây là phần có tác dụng rõ nhất nhưng còn từ chối nhầm nhiều. Phản biện cần phân biệt dữ kiện quyết định kết luận với thông tin chỉ cần để tính con số cụ thể, và không liệt kê quy định pháp luật như dữ kiện thiếu. Cổng có thể sinh câu trả lời có điều kiện ("nếu… thì…") thay vì chỉ từ chối, đúng như thiết kế ban đầu. Vì prompt sẽ được chỉnh theo lỗi đã thấy, phiên bản này phải được đánh giá trên tình huống mới, với số tình huống thiếu dữ kiện đủ lớn để phát hiện chênh lệch cỡ 10 điểm phần trăm.
2. **Truy xuất theo nhiều góc nhìn như một khối riêng.** Trên mô hình chính, RAG một tác nhân đọc đúng tập đoạn trích của ba tác nhân đạt gần mức tranh luận ở tình huống trả lời được, với 4 lượt gọi thay vì 10. Hướng tiếp theo là thay hai vòng tranh luận bằng truy xuất này cộng một tác nhân phản biện, rồi so với cách lấy đa số nhiều câu trả lời có cùng số lượt gọi. Cần thêm tình huống để biết lợi ích đến từ số đoạn hay từ cách tìm, vì phép thử với k = 11 ở mục 5.9 chưa phân định được.
3. **Bộ kiểm chứng độc lập với mô hình sinh.** Dùng một mô hình khác, hoặc một mô hình NLI được huấn luyện cho văn bản pháp luật tiếng Việt, để gán nhãn mệnh đề trong khối kiểm chứng. Hướng này kiểm tra trực tiếp giả định rằng kiểm chứng ít tác dụng vì mô hình tự kiểm chính nó.
4. **Xem lại khối thứ bậc luật.** Thử khối này trên pipeline không có tranh luận, hoặc trên kho có thêm văn bản dưới luật, nơi quan hệ thứ bậc nhiều tầng hơn. Nếu vẫn không thấy tác dụng thì bỏ khối này để giảm chi phí.
5. **Mở rộng đánh giá.** Chạy đủ các biến thể loại bỏ khối trên mô hình thứ hai; tăng số tình huống, có hai người gán nhãn độc lập; dùng câu hỏi thật của người dùng; đo độ khớp giữa giám khảo và người trên mẫu lớn hơn, với người chấm học Luật; cho phép trích dẫn đến cấp Điểm.
6. **Mở rộng kho văn bản** với văn bản hợp nhất và văn bản dưới luật (Nghị định, Thông tư), kèm hiệu lực theo thời gian, để các tình huống dùng được số liệu và thủ tục thực tế.
7. **Công bố bộ dữ liệu kiểm thử**, sau khi xem lại các nhãn còn tranh cãi (mục 5.11.4), để các nghiên cứu khác so sánh trên cùng bốn lĩnh vực và bốn nhóm tình huống.
