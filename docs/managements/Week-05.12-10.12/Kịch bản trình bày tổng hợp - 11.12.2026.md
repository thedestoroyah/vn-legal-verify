# Kịch bản trình bày tổng hợp tiến độ KLTN (họp với Thầy ngày 11/12/2026)

Viết cho: anh Đạt đọc hoặc nói với Thầy Cường, đi cùng deck `Slide báo cáo tổng hợp tiến độ KLTN - 11.12.2026.pptx` (15 slide). Nội dung giống ghi chú trình bày (speaker notes) trong từng slide.

Tổng khoảng 1.984 từ, nói chậm khoảng 12–15 phút.

**Ba điều nhớ khi nói:** (1) tập kiểm thử cuối đã chạy xong 10/10 nhưng **chưa chấm**, chưa kết luận H1–H4; (2) số ở slide 11 chỉ là khả năng từ chối, tính từ nhãn của case; (3) hai câu của B0 bị bộ lọc của Gemini chặn.

---

## Slide 1. Bìa

Kính chào Thầy. Em là Phạm Huỳnh Quốc Đạt, MSSV 52300098. Hôm nay em xin báo cáo tổng hợp toàn bộ tiến độ khoá luận từ ngày bắt đầu 06/08 đến nay, tức tuần 19 trên 25. Em trình bày theo thứ tự: bài toán và giả thuyết, phương pháp, bộ dữ liệu và bộ chấm, quá trình làm, kết quả trên tập dev, kết quả sơ bộ trên tập kiểm thử cuối vừa chạy xong, tình hình viết khoá luận, đối chiếu kế hoạch và việc còn lại.

## Slide 2. Bài toán và giả thuyết

Bài toán: khi đưa đúng điều luật vào prompt, mô hình vẫn có thể suy luận sai, nhất là khi luật chung và luật chuyên ngành xung đột, và nó hiếm khi biết từ chối khi thiếu dữ kiện. Câu hỏi chính của đề tài là liệu khung tự kiểm chứng đa tác nhân kèm kiểm tra thứ bậc quy tắc có phát hiện và giảm các lỗi mà RAG truyền thống bỏ sót. Có bốn giả thuyết: H1 về tranh luận, H2 về kiểm chứng độc lập, H3 về kiểm tra thứ bậc luật, H4 về cổng quyết định. Mỗi giả thuyết có một phép thử chính đã được chốt và duyệt trước khi chạy tập kiểm thử cuối, để không chọn phép thử theo kết quả.

## Slide 3. Sáu cấu hình

Em so sánh sáu cấu hình trên cùng một model và cùng kho luật. B0 trả lời trực tiếp không có tham chiếu. B1 là RAG truyền thống. B1 cộng là tự phản tỉnh, mô phỏng Self-RAG và CRAG bằng prompt. B2 là tranh luận đa tác nhân. B3 là một tác nhân kiểm chứng bằng công cụ tra kho luật, mô phỏng CRITIC. B4 là khung đề xuất ghép tranh luận, kiểm chứng hai tầng, kiểm tra thứ bậc luật, vòng sửa và cổng từ chối. Ngoài ra em có bốn biến thể ablation, mỗi biến thể tắt đúng một khối của B4 để đo đóng góp của khối đó.

## Slide 4. Khung B4

Đây là luồng sáu khối của B4. Khối một tách dữ kiện, loại quan hệ pháp luật và ngày xảy ra. Khối hai là tranh luận ba tác nhân hai vòng, rồi tổng hợp thành bản nháp gồm các mệnh đề kèm điều luật. Khối ba kiểm chứng hai tầng: tầng code kiểm mã điều có tồn tại và còn hiệu lực, tầng mệnh đề dùng NLI bắt buộc trích nguyên văn câu bằng chứng và code kiểm câu trích có thật. Khối bốn kiểm tra thứ bậc luật. Khối năm sửa tối đa hai vòng. Khối sáu là cổng quyết định, quyết định trả lời hay từ chối an toàn. Ngưỡng tau em đã chốt bằng 0 sau khi đo trên tập dev.

## Slide 5. Bộ dữ liệu

Bộ test gồm 150 case trên bốn luật: Bộ luật Dân sự, Bộ luật Lao động, Luật Doanh nghiệp và Luật Thương mại, chia bốn nhóm: một bước, nhiều bước, xung đột luật và thiếu căn cứ. Em soạn từ các câu gốc ALQAC và Zalo, viết lại thành tình huống có ngày để kiểm tra hiệu lực, và đối chiếu văn bản gốc. Người học Luật kiểm độc lập, em duyệt cả 150 case. Em chia 28 case dev để chỉnh và 122 case kiểm thử cuối. Tập 122 case được đóng băng trước khi em xem kết quả B2 đến B4 trên dev, và chỉ chạy một lần. Giới hạn đã khoanh vùng: kho là bản gốc chưa hợp nhất các lần sửa đổi và không có Nghị định.

## Slide 6. Bộ chấm

Bộ chấm có bốn tầng. Hai tầng đầu tính bằng code so với nhãn vàng: truy xuất và trích dẫn, gồm cả việc phát hiện mã điều luật bịa. Hai tầng sau dùng model giám khảo DeepSeek, khác model chính Gemini: tầng mệnh đề gán nhãn có căn cứ hay không, và tầng lập luận so với kết luận chấp nhận được. Giám khảo không thấy nhãn vàng. Em đã chấm tay 50 mệnh đề và 30 câu trả lời để đo độ khớp: mệnh đề khớp 50 trên 50, câu trả lời khớp 26 trên 30 với hệ số kappa 0,64. Bốn câu lệch đều của B0, do giám khảo khắt khe hơn em ở cấp Khoản. Em ghi vào giới hạn và sẽ có phân tích độ nhạy.

## Slide 7. Hành trình

Em tóm tắt quá trình làm thành năm giai đoạn. Từ 06/08 đến cuối tháng 9 là nền tảng: chốt đề tài, viết đề cương với các câu hỏi nghiên cứu và giả thuyết, đọc tài liệu nền, cài demo năm cấu hình và báo cáo giữa kỳ. Tháng 10 là hạ tầng: kho luật kế thừa từ DACNTT, bộ truy xuất lai, repo chính thức và bộ chấm bốn tầng. Cuối tháng 10 đến 11/11 là bộ test: soạn 150 case, người học Luật kiểm, chia dev và kiểm thử cuối rồi đóng băng, cài B2 đến B4 và bốn ablation. Ngày 17/11 em chạy dev-v3, chấm tay, chốt tau bằng 0, review mã và viết kế hoạch phân tích. Từ 17/11 đến nay là giai đoạn chạy và viết: thanh toán Gemini bị chặn đến 09/12, em dùng thời gian đó viết nháp khoá luận, và từ 09/12 chạy xong 10 cấu hình trên tập kiểm thử cuối.

## Slide 8. Kết quả dev

Đây là kết quả dev-v3, lần chạy dev cuối cùng trên 28 case. B2 và B4 cùng đúng 24 trên 28. B4 từ chối đúng 6 trên 7 ca thiếu căn cứ nhưng từ chối nhầm 3 trên 21 ca trả lời được. B3 gần trùng B1, chỉ sửa được một câu và câu đó vẫn sai. Về quá trình: dev-v1 chạy B0 đến B1 cộng, rồi em phát hiện lỗi mã trích dẫn có ngoặc vuông khiến kho chỉ nhận 4 trên 34 mã, sửa lỗi này và cài B2 đến B4 ở dev-v2. Sau dev-v2 em chỉnh prompt đúng một đợt, thêm 8 case dev mới không dùng để chỉnh, rồi chạy dev-v3. Trên 8 case mới B2 và B4 đều đúng 8 trên 8, cho thấy không khớp quá mức. Đường cong ngưỡng tau đảo chiều so với dev-v2 nên em chốt tau bằng 0. Đây vẫn là số liệu dev, em không dùng làm kết luận.

## Slide 9. Ablation dev

Đây là ablation trên dev. Bỏ khối tranh luận thì B4 rơi từ 24 xuống 16, đúng bằng B3, nên tranh luận là khối đóng góp chính. Bỏ kiểm chứng hoặc bỏ cổng mỗi khối chỉ làm mất một case, còn bỏ thứ bậc luật không đổi case nào. Dev chỉ có 28 case và 7 ca xung đột nên chưa đủ để kết luận về giả thuyết H2 và H3. Đó là lý do cần tập kiểm thử cuối 122 case.

## Slide 10. Tập kiểm thử cuối: đã chạy

Tập kiểm thử cuối đã chạy xong cả 10 cấu hình trên 122 case, tổng 1.220 câu, từ chiều 09/12 đến rạng sáng 11/12. Không có dòng hỏng hay case trùng. Em bảo đảm độ tin cậy bằng script kiểm tra trước mỗi lần chạy, mã không đổi suốt lần chạy, các ablation dùng chung kết quả tranh luận với B4 và em đã sao lưu kết quả ra ngoài repo. Có hai sự cố: Gemini báo quá tải hai lần, tổng khoảng 10 giờ, đây là lỗi phía Google và không làm mất dữ liệu; và B0 có hai câu bị bộ lọc chép nguyên văn của Gemini chặn vì B0 không có văn bản tham chiếu nên đọc lại điều luật từ trí nhớ. Em giữ nguyên hai câu này và sẽ khai trong khoá luận, không sửa prompt riêng cho B0 vì như vậy là chỉnh theo kết quả.

## Slide 11. Kết quả sơ bộ tập kiểm thử cuối

Đây là kết quả sơ bộ trên tập kiểm thử cuối, phần chỉ cần nhãn của case nên em tính được ngay, chưa cần giám khảo. Cột xanh là số ca thiếu căn cứ được từ chối đúng trên 33; cột cam là số ca trả lời được nhưng bị từ chối nhầm trên 89. B4 từ chối đúng 24 trên 33, gấp đôi B1 là 11. Khi bỏ tranh luận, kết quả về 12 trên 33, bằng B3. Khi bỏ cổng quyết định, từ chối đúng giảm còn 16 trên 33 và từ chối nhầm chỉ 3, nghĩa là cổng quyết định tạo ra phần lớn khả năng từ chối của B4. Bỏ thứ bậc luật cho kết quả từ chối giống hệt B4 ở cả 122 case, nhưng ảnh hưởng đến độ chính xác lập luận ở ca xung đột thì phải chờ chấm. Bỏ kiểm chứng giữ nguyên số từ chối đúng nhưng từ chối nhầm tăng từ 10 lên 18. Em nhấn mạnh đây mới là phần từ chối; độ chính xác lập luận, trích dẫn và kiểm định H1 đến H4 chỉ có sau khi chấm.

## Slide 12. Khoá luận

Về khoá luận, em theo cấu trúc sáu chương như báo cáo DACNTT. Chương 1 đến 4 đã có nháp đầy đủ, tổng khoảng 17 nghìn chữ; Chương 2 em đã tra lại toàn bộ nguồn trên trang gốc và thêm DOI. Chương 5 mới có khung gồm bộ dữ liệu, phương pháp, độ tin cậy bộ chấm và kết quả dev; phần kết quả tập kiểm thử cuối chờ chấm xong. Chương 6 chưa viết. Phần đầu gồm lời cảm ơn, cam đoan, tóm tắt, abstract và các danh mục cũng đã có nháp. Vì DACNTT đã nộp Turnitin nên em viết mới và kiểm trùng bằng script: Chương 1 trùng 3,7 phần trăm do tên chương, các chương còn lại dưới 0,5 phần trăm. Việc còn lại là điền kết quả Chương 5, viết Chương 6 và dựng file docx theo template của Khoa.

## Slide 13. Tiến độ so với kế hoạch

Về tiến độ, hôm nay là tuần 19 trên 25, đã qua khoảng 75 phần trăm thời gian, các mốc của Khoa không đổi. Phần đề cương, demo và giữa kỳ đúng hạn. Kho luật, bộ test và cài đặt B2 đến B4 em làm sớm hơn lịch. Tập kiểm thử cuối đặt ở tuần 17 nhưng thanh toán Gemini bị chặn từ 17/11 đến 09/12, nên chạy xong ngày 11/12, trễ khoảng 2 tuần. Việc chấm điểm và phân tích dời sang tuần 19 và 20, dùng phần dự phòng. Ngược lại phần viết khoá luận đi sớm: lịch đặt viết từ 31/12 nhưng em đã có nháp Chương 1 đến 4. Hạn nộp 23/01 giữ nguyên.

## Slide 14. Kế hoạch còn lại

Việc còn lại chia ba giai đoạn. Giai đoạn một, từ nay đến 23/12: chấm 10 cấu hình bằng giám khảo DeepSeek ngoài giờ cao điểm, khoảng 13 giờ chạy nối tiếp, chi phí ước tính 7 đến 11 đô la; rồi chạy phân tích đã đăng ký trước để kiểm định H1 đến H4 và phân tích lỗi. Giai đoạn hai, từ 24/12 đến 06/01: điền kết quả Chương 5, viết Chương 6, gửi Thầy phần kết quả và hoàn thiện các chương, dựng file theo template. Giai đoạn ba giữ như kế hoạch: gửi bản thảo đầy đủ trước 13/01, sửa theo góp ý, kiểm tra Turnitin, Thầy ký xác nhận và nộp trước 23 giờ 59 ngày 23/01/2027.

## Slide 15. Rủi ro, xin ý kiến, cảm ơn

Về rủi ro. Rủi ro lớn nhất là kết quả chấm chưa có, nên em chưa biết H2 và H3 có được ủng hộ không; trên dev chưa đủ bằng chứng. Phép thử đã đăng ký trước nên em sẽ báo cáo đúng kết quả, kể cả khi ngược kỳ vọng. Giám khảo khắt hơn người ở cấp Khoản, em ghi vào giới hạn và làm phân tích độ nhạy. Việc chấm tốn khoảng 13 giờ và 7 đến 11 đô la, số dư đủ. Dữ liệu em đã sao lưu. Em có hai điều xin ý kiến Thầy: hướng trình bày phần kết quả của Chương 5 và những điểm Thầy muốn em nhấn mạnh; và lịch gửi bản thảo cùng lịch ký xác nhận, Thầy tiện nhận qua mail hay ELIT. Em xin cảm ơn Thầy đã lắng nghe.

---

## Phụ lục: trả lời nhanh nếu Thầy hỏi thêm

- **Ngưỡng τ là gì?** Ngưỡng F_claim của cổng quyết định ⑥ (tỉ lệ mệnh đề có căn cứ). Trên dev-v3, mọi τ > 0 chỉ chặn thêm câu trả lời đúng, FAR vẫn 0,143, nên chốt τ = 0. Cổng vẫn từ chối nhờ phản biện báo thiếu dữ kiện, phát hiện xung đột và câu không có mệnh đề nào.
- **dev-v1, v2, v3 khác gì nhau?** Ba lần chạy trên tập dev, mỗi lần sau một lần sửa: v1 → v2 sửa lỗi mã trích dẫn có ngoặc vuông (kho chỉ nhận 4/34 mã) và cài B2–B4; v2 → v3 chỉnh prompt một đợt và thêm 8 case dev mới, chốt τ = 0.
- **FAR, FRR lấy ở đâu khi chưa chấm?** Từ trường `abstained` của từng câu trả lời so với nhãn `requires_abstention` của case, bằng đúng hàm của bộ chấm. Không cần giám khảo.
- **Giám khảo chấm gì?** Hai việc: nhãn NLI từng mệnh đề (ra F_claim) và đúng/sai của lập luận so với kết luận chấp nhận được. Trích dẫn, truy xuất, từ chối tính bằng code.
- **Sao nói H2, H3 có thể không được ủng hộ?** Chỉ dựa trên dev: H2 B3 và B1+ khác nhau ở 2 case, H3 bỏ ④ không đổi case nào. Dev chỉ 28 case, 7 ca xung đột, nên chưa đủ bằng chứng; kết luận chờ tập kiểm thử cuối.
- **Sao trễ?** Thanh toán Gemini bị chặn từ 17/11 đến 09/12; từ 09/12 dùng khoá của một project khác đã bật thanh toán, cùng model và endpoint nên không phải chạy lại dev.
- **B0 hai câu lỗi là gì?** Gemini trả nội dung rỗng với lý do `content_filter: RECITATION` (bộ lọc chép nguyên văn) vì B0 không có văn bản tham chiếu. Em chạy lại một lần vẫn bị chặn, giữ nguyên và khai trong khoá luận; không sửa prompt riêng cho B0 vì đó là chỉnh theo kết quả.
- **Khi nào có kết quả chính thức?** Chấm DeepSeek khoảng 13 giờ, ngoài giờ cao điểm, dự kiến tuần 19–20; rồi chạy phân tích đã đăng ký trước.




  Đây là bốn phép thử chính. H1 đạt trên Gemini. H2 không đạt vì vòng sửa chạy ở 31 câu nhưng chỉ chuyển được 2 câu từ sai thành đúng. H3 không đạt, và em thấy phép thử này yếu: khối thứ bậc chỉ được gọi ở 9 trên 33 tình huống xung đột, còn khi bỏ khối đó thì kết quả đã gần chạm trần. H4 có hai điều kiện. Điều kiện giảm trả lời thì đạt. Điều kiện giữ độ phủ thì không, vì mức giảm có thể tới gần 14 điểm, vượt ngưỡng 10 điểm em đặt trước. Hai giả thuyết không đạt em vẫn báo đúng như vậy trong khoá luận.

Hôm trước, trên tập phát triển, em nói tranh luận là khối đóng góp nhiều nhất. Nhưng trong cấu hình tranh luận, mỗi tác nhân tự tìm luật, nên nó vừa có tranh luận vừa đọc gấp đôi số điều luật. Em tách ra bằng cách cho RAG một lượt đọc đúng những đoạn đó, không tranh luận. Kết quả là phần lớn khoảng cách đã được lấp. Phần còn lại, 4,5 điểm, thì chưa đủ để kết luận. Ở nhóm thiếu dữ kiện thì khác: đọc nhiều hơn lại làm mô hình trả lời nhiều hơn. Kết quả này làm yếu giả thuyết của em, nhưng em thấy cần báo với Thầy.




Tập đoạn trích đó khác của B1 ở hai điểm: nhiều đoạn hơn, và được tìm bằng ba truy vấn. Em thử tách xem điểm nào quan trọng hơn, nhưng chưa phân định được. Cả hai bước đều tăng, mà 89 tình huống chưa đủ để khẳng định bước nào. Điều em thấy là với cùng khoảng 8 điều luật, ba truy vấn tìm trúng căn cứ nhiều hơn: 91 phần trăm so với 77 phần trăm.




Mọi kết quả ở trên đều chạy trên Gemini, nên em cần biết đổi mô hình thì kết luận có còn đúng không. Em chọn gpt-oss 120b của OpenAI vì nó khác họ với cả Gemini lẫn giám khảo DeepSeek, và trọng số công khai nên người khác chạy lại được. Em không chỉnh prompt cho mô hình mới. Ở các tình huống trả lời được, tranh luận chỉ còn hơn RAG cơ bản khoảng 8 điểm, và chưa có ý nghĩa thống kê. Vì vậy em không nói tranh luận giúp ích nói chung, mà chỉ nói là đã thấy trên Gemini.

Khi đã có đủ điều luật trong prompt, gpt-oss vẫn sai khoảng 30 phần trăm, Gemini dưới 11 phần trăm. Nhưng prompt em chỉnh trên Gemini và mẫu còn nhỏ, nên em chưa kết luận nguyên nhân. Em chỉ nói lợi ích của tranh luận phụ thuộc vào mô hình, chưa lặp lại được



Đây là kết quả chắc nhất của khoá luận. Với 33 tình huống thiếu dữ kiện quyết định, hệ thống nên từ chối. Trên Gemini, tranh luận vẫn trả lời hơn một nửa, còn B4 chỉ khoảng một phần tư. Trên gpt-oss, hai con số là 72,7 và 42,4 phần trăm. Phép so sánh trên gpt-oss là phép thử chính, chốt trước khi chạy, và đạt. Trên Gemini nó là phép thử thăm dò. Cái giá là B4 từ chối nhầm 10 và 12 tình huống, nhiều hơn hẳn tranh luận. Con số này không cần giám khảo chấm, vì chỉ đếm câu có trả lời hay không. Vì vậy em đặt đóng góp chính của khoá luận ở đây.
