# Hỏi đáp trước hội đồng

Tài liệu ôn riêng, không nộp. Số liệu theo khoá luận bản 29/12/2026; số trong ngoặc là mục cần mở nếu bị hỏi sâu. Câu có dấu ★ là câu dễ bị hỏi nhất hoặc khó nhất.

**Ba câu phải thuộc**

1. Khung làm mô hình ít trả lời bừa hơn khi tình huống thiếu dữ kiện, trên cả ba mô hình: 27,3% so với 54,5% của tranh luận trên Gemini, 33,3% so với 81,8% trên Qwen, 42,4% so với 72,7% trên gpt-oss.
2. Cái giá là từ chối nhầm 10/89 tình huống trả lời được trên Gemini, 4/89 trên Qwen và 12/89 trên gpt-oss.
3. Trên cả tập, khung hơn RAG cơ bản trên Gemini và Qwen. So với tranh luận, khung chỉ hơn có ý nghĩa thống kê trên Qwen (phép tính thêm), chưa hơn trên Gemini và gpt-oss.

## A. Đóng góp và kết quả chính

**1. ★ Kết quả của tranh luận không lặp lại trên gpt-oss. Vậy đề tài chứng minh được gì?**
H1 đạt trên Gemini (+0,247, p Holm 0,001), lặp lại trên Qwen (+0,360, p Holm < 0,001) và chưa đạt trên gpt-oss (+0,079, p Holm 0,754). Em báo đủ cả ba vì phép so và cách đọc đã chốt trước. Phần có trên cả ba mô hình là từ chối: khung trả lời ít hơn tranh luận từ 27 đến 49 điểm phần trăm ở nhóm thiếu dữ kiện. Đó là đóng góp em khẳng định; mức tăng độ đúng thì phải kiểm lại với từng mô hình. (5.10, 6.1, Phụ lục A)

**1b. ★ Vì sao có tới hai mô hình mã nguồn mở, và vì sao chọn Qwen4-35B?**
gpt-oss-120b chạy trước, từ 21/12. Giảng viên hướng dẫn góp ý thêm Qwen4-35B, nên em chạy lại đúng bốn phép so sánh đó và không đổi prompt. Em giữ cả hai vì kết quả khác nhau: lợi ích của tranh luận lặp lại trên Qwen nhưng chưa lặp lại trên gpt-oss. Nếu chỉ nêu Qwen, người đọc sẽ tưởng kết quả lặp lại ở mọi mô hình đã thử. (5.10, Phụ lục A)

**2. ★ Khung tốn 13 lượt gọi, chỉ hơn tranh luận 3,3 điểm. Có đáng không?**
Trên cả tập thì chênh lệch đó không có ý nghĩa thống kê: khoảng tin cậy từ −3,3 đến 9,4 điểm, p = 0,455. Hai cấu hình khác nhau ở kiểu lỗi. Khung trả lời sai 14 lần, tranh luận 26 lần; đổi lại khung từ chối nhầm 10 lần, tranh luận 2 lần. Khung hợp với nơi trả lời sai tốn kém hơn từ chối; nơi khác thì dùng tranh luận hoặc RAG dùng đoạn trích của ba truy vấn. Các số này là trên Gemini; trên Qwen, khung hơn tranh luận 10,7 điểm (p = 0,007, tính thêm). (5.3, 5.10, 5.11.1)

**2b. ★ Bản đề xuất cuối dùng cổng cải tiến. Sao không lấy nó làm kết quả chính?**
Vì em sửa cổng sau khi đã phân tích lỗi trên chính tập kiểm thử, lấy số đó làm kết quả chính thì giống chấm bài sau khi xem đáp án. Các phép thử H1–H4 vẫn là của cổng ban đầu. Bản cải tiến em báo ở mức thăm dò: trên Gemini và Qwen, từ chối nhầm từ 14 xuống 1, từ chối đúng 46 và 44, tỉ lệ xử lý đúng tăng 3,7 điểm nhưng p = 0,092. Muốn khẳng định thì phải có tình huống mới: khoảng 100 tình huống trả lời được cho việc từ chối nhầm, khoảng 400 tình huống cho tỉ lệ xử lý đúng. (5.10.2, Bảng 5.21, 6.3)

**2c. Trước khi ra cổng này em đã thử những gì?**
Bài có nói là đã thử một số biến thể khác trên cùng tập. Cụ thể: bản rút gọn 5 lượt gọi (77,0% trên Qwen, 74,6% trên Gemini, thấp hơn khung); đổi phản biện sang mô hình khác; ba mô hình bỏ phiếu; và một bản cổng trước chỉ xác nhận ý kiến của phản biện. Không cách nào hơn bản cuối. Bản cổng trước không có lợi trên gpt-oss, vì năm câu được mở lại chỉ một câu đúng; bản cuối em chưa chạy trên gpt-oss. (5.10.2)

**2d. 86 tình huống viết thêm ở mục 5.10.2 là gì?**
Là tình huống viết từ nguyên văn các Điều trong kho, dùng để kiểm cổng trước khi mở tập kiểm thử. 33 bản thiếu dữ kiện được tạo bằng cách xoá đúng một dữ kiện quyết định của bản đủ. Bộ này chưa có người học Luật duyệt nên em không gộp vào kết quả chính. (5.10.2)

**3. Nhóm thiếu dữ kiện chiếm 27% là do em đặt. Đổi tỉ lệ thì sao?**
Khung hơn tranh luận khi nhóm này chiếm trên khoảng 17%; thấp hơn thì tranh luận đứng đầu. Vì vậy nên đọc kết quả theo từng nhóm ở Bảng 5.7 chứ không chỉ đọc số tổng. Tần suất ngoài thực tế em chưa đo. (5.3, 6.2)

**4. ★ H4 ghi "ủng hộ một phần", có phải là không đạt?**
H4 có hai điều kiện chốt trước. Điều kiện giảm trả lời đạt: từ 51,5% xuống 27,3%, p Holm 0,023. Điều kiện giữ độ phủ không đạt: cận trên là 13,8 điểm, ngưỡng là 10. Nói gọn là cổng có tác dụng, nhưng cái giá cao hơn mức em chấp nhận. (5.4.4)

**5. ★ Hai trong sáu khối không thấy tác dụng. Sao vẫn để trong khung?**
Khung và phép thử được chốt trước, nên em báo khung như đã thiết kế, không bỏ khối sau khi thấy kết quả. "Chưa đủ bằng chứng" cũng không phải "không có tác dụng": phép thử khối thứ bậc gần chạm trần, còn ít tình huống để cải thiện. Bản tiếp theo nên bỏ khối này nếu vẫn không thấy tác dụng trên kho có văn bản dưới luật. (5.5, 6.3)

**6. Tên đề tài là tự kiểm chứng, mà bước tự kiểm chứng lại không giúp?**
Tự kiểm chứng trong khung gồm phản biện, kiểm mệnh đề và cổng quyết định. Phần phản biện cùng với cổng là phần có tác dụng. Riêng bước kiểm mệnh đề bằng công cụ thì H2 chưa đủ bằng chứng (0,276 so với 0,263). Một cách giải thích là nhãn vẫn do chính mô hình nền gán; em chưa thử bộ kiểm chứng dùng mô hình khác. (5.4.2, 5.11.1)

## B. Thiết kế thực nghiệm

**7. ★ Tranh luận có ích thật, hay chỉ vì đọc nhiều hơn?**
Ở tình huống trả lời được trên Gemini: RAG cơ bản 0,640, RAG đọc đúng tập đoạn trích của ba tác nhân 0,843, tranh luận 0,888. Vậy phần lớn mức tăng đến từ tập đoạn trích đó. Phần còn lại +0,045 chưa có ý nghĩa thống kê. Em tự chạy phép kiểm này và báo cáo dù nó làm yếu giả thuyết của mình. Trên Qwen, ba số tương ứng là 0,607, 0,899 và 0,966. (5.9, 5.10)

**7b. ★ Trên Qwen, phép so M2 đạt (p = 0,031). Sao em không kết luận các vòng trao đổi có đóng góp riêng?**
Vì kết quả chỉ dựa vào sáu cụm, và một cụm là do Qwen thiếu một dấu ngoặc kép trong JSON nên câu trả lời đúng bị đọc thành rỗng. Em bổ sung dấu rồi chấm lại thì còn 5/0 cụm, p = 0,063. Số chính em vẫn báo theo đúng quy tắc đã chốt, kèm phép kiểm này để người đọc tự đánh giá. (5.10)

**8. ★ Sao không so với RAG k = 10 hay 15?**
Em đã chạy k = 11 trên tập kiểm thử, xấp xỉ số đoạn của ba tác nhân. Kết quả đi từ 0,640 (k = 5) lên 0,719 (k = 11) rồi 0,831 (ba truy vấn), nhưng cả hai bước đều chưa có ý nghĩa thống kê (p Holm 0,186). Vì vậy em không khẳng định lợi ích đến từ số đoạn hay từ cách tìm. Phần thấy được là truy xuất: cùng khoảng 8 Điều, ba truy vấn đưa được 91% Điều căn cứ vào prompt, một truy vấn được 77%. (5.9)

**9. Đã thấy kết quả rồi mới chạy thêm. Có phải chọn kết quả không?**
Các thực nghiệm thêm được ghi rõ là bổ sung. Phép so và cách đọc được chốt bằng văn bản trước khi chạy. Kết quả của chúng phần lớn làm yếu kết luận của em, và em vẫn báo. (5.9, 5.10)

**10. "Đăng ký trước" là đăng ký ở đâu?**
Không phải trên hệ thống công khai. Phương pháp được viết thành văn bản trong kho mã ngày 17/11/2026, trước khi chạy tập kiểm thử từ 09/12, và lịch sử kho mã kiểm tra được. (5.1.3)

**11. Các tác nhân dùng cùng một mô hình thì có thật là đa tác nhân?**
Chúng khác nhau ở vai, ở bộ lọc luật và ở đoạn trích đọc được, không khác ở trọng số. Hệ quả là lỗi chung khó được sửa: trong tám câu trả lời sai của tranh luận, lỗi thường gặp nhất là cả ba cùng thiếu căn cứ đúng. Dùng ba mô hình khác nhau là hướng hợp lý, nhưng em mới thử ở riêng bước phản biện: cho ba mô hình cùng phản biện câu trả lời của Gemini và từ chối khi ít nhất hai mô hình nêu thiếu thì từ chối nhầm còn 4 lần thay vì 10, xử lý đúng 77,9% (số mô tả). Em chưa thử cho cả ba vai tranh luận. (5.4.1, 5.10)

**12. Prompt chỉnh trên Gemini rồi đem sang Qwen và gpt-oss có công bằng không?**
Mọi phép so nằm trong cùng một mô hình, nên các cấu hình cùng chịu bất lợi đó. Có thể prompt nhiều bước chịu thiệt hơn prompt một lượt; em không loại được khả năng này. Em cố ý không chỉnh lại, vì chỉnh sau khi đã mở tập kiểm thử sẽ làm hỏng phép kiểm. (5.10)

**13. 122 tình huống có đủ không?**
Đủ cho chênh lệch lớn như H1 (25 cụm thắng, 5 cụm thua), không đủ cho chênh lệch vài điểm. Vì vậy em dùng kiểm định chính xác theo cụm, báo khoảng tin cậy, và ghi "chưa đủ bằng chứng" khi không đạt. (3.7, 5.11.4)

**14. Mô phỏng Self-RAG, CRITIC bằng prompt thì kết luận gì về các phương pháp đó?**
Không kết luận gì về bản gốc. Mục đích là so cơ chế trên cùng mô hình, cùng kho, cùng bộ truy xuất. Self-RAG gốc cần huấn luyện lại mô hình, không làm được với mô hình gọi qua API. (2.5.2)

## C. Chấm điểm

**15. ★ Giám khảo là mô hình ngôn ngữ, κ trên tập kiểm thử chỉ 0,37. Sao tin được?**
Em đo hai lần, mỗi lần 30 câu: tập phát triển khớp 26/30 (κ = 0,64), tập kiểm thử khớp 22/30 (κ = 0,37). Em báo cả hai. Em có dùng công cụ hỗ trợ khi chấm nên nhãn không hoàn toàn độc lập, và bài ghi rõ điều đó. (Chuẩn bị sẵn câu trả lời cho "công cụ gì, em kiểm lại thế nào".) Trên tập kiểm thử, tám câu lệch gồm năm câu em chấm sai mà giám khảo cho đúng, và ba câu ngược lại. Vì vậy các tỉ lệ xử lý đúng có sai số của giám khảo, và mẫu quá nhỏ để biết sai số có nghiêng về cấu hình nào không. Kết quả chính về từ chối không dùng giám khảo, vì chỉ đếm có trả lời hay không. (5.1.5, 5.11.3)

**16. Giám khảo đổi phiên bản giữa chừng thì sao?**
Nhà cung cấp cập nhật mô hình trong khoảng 14/12 đến 21/12. Mười cấu hình chính cùng được chấm bằng phiên bản cũ, bốn cấu hình trên Qwen và bốn cấu hình trên gpt-oss cùng được chấm bằng phiên bản mới, nên không phép so nào trộn hai phiên bản. Em còn chấm lại bốn cấu hình Gemini bằng phiên bản mới: nhãn đổi 9/334 lượt, tranh luận vẫn hơn RAG cơ bản +0,247, khung vẫn hơn RAG cơ bản +0,246. H2 và H3 thì chưa kiểm lại. (5.4, 5.10)

**17. ★ 37% câu trích đúng mà suy luận sai: sai kết luận hay chỉ sai số Khoản?**
Trong 16/43 câu đó, chín câu có kết luận đúng nhưng dẫn sai Khoản, Điểm hoặc thiếu căn cứ; bảy câu sai ở kết luận hoặc áp dụng nhầm. Vậy sai thật ở kết luận là khoảng 16%. Cả hai loại đều là lỗi mà chấm theo trích dẫn không thấy được. (5.6, 6.1.2)

**18. ★ Trả lời "nếu… thì…" là cách luật sư hay làm, sao lại tính là sai?**
Quy ước này chốt trước và áp cho mọi cấu hình: thiếu dữ kiện quyết định thì phải nêu dữ kiện thiếu và chưa kết luận. Em thừa nhận tỉ lệ chấp nhận sai vì vậy có phần đo hình thức trả lời, và đã khai ở 5.11.3. Hướng tiếp theo là cho cổng sinh câu trả lời có điều kiện. (5.11.3, 6.3)

**19. Có lỗi nào trong bộ chấm không?**
Có hai lỗi nhỏ em tự tìm ra và đã khai: mã trích đến cấp Điểm bị tính là trích dẫn bịa, và câu trích gộp hai dữ kiện bị bác nhầm. Em tính lại khi sửa thì H2 vẫn chưa đủ bằng chứng. Em giữ điểm gốc để kết quả tái lập được. Khi chạy Qwen, em tìm thêm một lỗi của bộ đọc JSON: hai câu hỏng định dạng bị đọc thành rỗng mà không báo. Em đã khai và báo cả kết quả sau khi sửa. (5.10, 5.11.3)

**19b. Câu trả lời của Qwen rất dài. Giám khảo có chuộng câu dài không?**
Trên Qwen, câu của tranh luận và của khung dài khoảng 2,4 lần câu của RAG cơ bản. Trong từng cấu hình, câu bị chấm sai không ngắn hơn câu được chấm đúng, nên em chưa thấy dấu hiệu đó, nhưng đây chỉ là kiểm tra gián tiếp. Kết quả về từ chối không dùng giám khảo nên không bị ảnh hưởng. (5.11.3)

## D. Dữ liệu và pháp lý

**20. ★ Ai soạn 150 tình huống? Sinh viên Công nghệ Thông tin có đủ chuyên môn không?**
Phải trả lời đúng sự thật. Gợi ý: "Bản nháp có dùng công cụ hỗ trợ soạn; mô hình được kiểm thử không tham gia. Em đặt cách xây bốn nhóm, đối chiếu từng tình huống với văn bản gốc, sửa và duyệt. Một người học Luật xem lại cả 150." Điểm yếu cần nhận: chỉ có một người kiểm và người đó xem nhãn có sẵn. (5.1.1, 5.11.4)

**21. ★ Nhãn sai hoặc còn tranh cãi thì sao?**
Bỏ chín tình huống dễ tranh cãi, cả bốn kết luận giữ nguyên. Với 11 tình huống thiếu dữ kiện mà em lo bị phản biện, người học Luật được hỏi lại và cho rằng cả 11 đúng là chưa đủ dữ kiện. Nếu vẫn bỏ 11 tình huống đó, phép thử H4 còn −0,227 nhưng p = 0,063. (5.4, 5.11.4)

**22. Tình huống nhân viên làm hỏng máy chủ (cặp L8): sao là Điều 597 mà không phải Điều 600?**
Người học Luật cho rằng Điều 600 là căn cứ trực tiếp hơn, và em đã ghi điều đó. Hai Điều cho cùng hệ quả: công ty bồi thường rồi yêu cầu nhân viên hoàn trả. Nếu nhận Điều 600, câu của tranh luận thành đúng, H1 tăng từ 0,247 lên 0,258, không kết luận chính nào đổi. (5.7.4)

**23. Luật Thương mại 2005 ban hành trước Bộ luật Dân sự 2015, sao không áp dụng văn bản sau?**
Vì khoản 2, 3 Điều 4 Bộ luật Dân sự tự dành chỗ cho luật khác: Bộ luật chỉ áp dụng khi luật liên quan không quy định hoặc quy định trái nguyên tắc cơ bản. Từ 01/03/2027, Luật số 32/2026/QH16 còn đặt quy định cụ thể theo ngành lên trước văn bản ban hành sau. (3.4.1)

**24. Bộ luật Lao động không có điều khoản dẫn chiếu, căn cứ nào coi là luật chuyên ngành?**
Căn cứ vào khoản 1, 2 Điều 4 Bộ luật Dân sự và phạm vi điều chỉnh ở Điều 1 Bộ luật Lao động. "Thứ bậc" trong bài là thứ tự ưu tiên áp dụng, không phải hiệu lực pháp lý. (3.4.1)

**25. Hợp đồng thương mại phạt 15% thì đòi được bao nhiêu, và có đòi thêm bồi thường được không?**
Tối đa 8% phần nghĩa vụ bị vi phạm (Điều 301 Luật Thương mại), và được đòi cả bồi thường (khoản 2 Điều 307). Bộ luật Dân sự thì khác: chỉ thoả thuận phạt mà không thoả thuận bồi thường thì chỉ được phạt (khoản 3 Điều 418). Đây là ví dụ điển hình của nhóm xung đột. (3.4.2)

**26. Kho chưa có Nghị định, chưa cập nhật sửa đổi. Dùng được trong thực tế không?**
Chưa. Tình huống được đặt ngày để các Điều dùng làm căn cứ còn nguyên nội dung, nên so sánh các cấu hình vẫn hợp lệ. Nhưng đây là thực nghiệm so cơ chế, không phải công cụ tư vấn; ngay khung tốt nhất vẫn trả lời 27% số tình huống thiếu dữ kiện. (1.4.3, 6.2)

**26b. Bộ luật Lao động vừa được sửa, có hiệu lực từ 01/03/2027, đúng tuần bảo vệ. Bộ dữ liệu còn đúng không?**
Còn. Luật số 52/2026/QH16 chủ yếu sửa quy định về cho thuê lại lao động, thêm hai ngày nghỉ lễ (27/7 và 24/11), thương lượng tập thể, đình công và tên cơ quan quản lý. Chỉ 4 trong 150 tình huống có căn cứ thuộc các Điều được sửa, và mọi tình huống lao động đều xảy ra trước 2025 nên áp dụng quy định cũ, nhãn không đổi. Nếu được hỏi về Luật Thương mại: Chương VII hết hiệu lực từ 01/01/2028 theo Luật số 27/2026/QH16. (5.11.4)

## E. Phần kế thừa và cách làm

**27. Phần nào là của dự án công nghệ thông tin, phần nào là mới?**
Dùng lại: kho văn bản, bộ truy xuất và client gọi mô hình, làm cùng bạn Hoàng Sinh Hùng. Mới: tranh luận đa tác nhân, tra Điều độc lập với truy xuất, kiểm thứ bậc luật, cổng từ chối, bộ 150 tình huống, bộ chấm bốn tầng và toàn bộ thực nghiệm. (2.4.3, 4.2.1)

**28. Chi phí chạy là bao nhiêu?**
Gemini khoảng 79.000 đồng cho lần chạy chính và hai lần chạy bổ sung; gpt-oss khoảng 0,34 USD. Phần chấm tốn hơn: riêng bốn cấu hình của gpt-oss là 1,92 USD. Với Qwen, phần chấm khoảng 0,3 USD vì chỉ chấm suy luận; phần gọi mô hình thì xem số thật trong tài khoản DeepInfra trước ngày bảo vệ, khoá luận chưa ghi. (5.1.6, 5.10, Phụ lục A)

**29. Nếu làm lại thì em đổi gì?**
Ba việc: có đối chứng cùng số lượt gọi (lấy đa số nhiều câu của RAG), có hai người gán nhãn độc lập, và dùng một mô hình khác cho bộ kiểm chứng. (5.11.2, 6.3)

## Việc nên làm trước ngày bảo vệ

- Tự đọc lại 16 câu của B0 ở câu 17 để kể được một ví dụ mỗi loại.
- Mở sẵn Bảng 5.7, 5.8, 5.17, 5.19, 5.21, A.1 và Hình 4.1.
- Chốt cách trả lời câu 20 cho khớp với quy định của Khoa và với bản nộp.
