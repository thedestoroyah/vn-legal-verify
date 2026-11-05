# Ứng viên cặp xung đột luật chung – chuyên ngành

Soạn 29/10/2026. Dùng cho nhóm `conflict` của bộ test (spec §6).

## Cách làm

- **Người đề xuất:** AI (Claude) đề xuất ứng viên. Tác giả đánh dấu `[x]` để chọn 10–15 cặp. Người học Luật kiểm các cặp đã chọn cùng lượt kiểm case.
- **Nguồn ứng viên:**
  1. Quét các Điều của LTM 2005, LDN 2020 và BLLĐ 2019 trong kho có nhắc "Bộ luật dân sự", "pháp luật về dân sự" hoặc "trừ trường hợp … quy định".
  2. Với các chủ đề hay vênh nhau (thời hiệu, phạt vi phạm, bồi thường, lãi chậm trả, hình thức và chấm dứt hợp đồng, chuyển nhượng vốn), đọc đối chiếu với Điều BLDS tương ứng.
  3. Các cặp đã biết trong spec, như LTM 319 với BLDS 429 và LTM 301 với BLDS 418.
- **Kiểm bằng code:** mọi mã Điều và câu trích trong `«…»` được đối chiếu với kho bằng `$PY -m legal_verify.check_quotes data/cases/conflict_candidates.md`.
- **Hai chiều xung đột:**
  - **Riêng:** luật chuyên ngành có quy định riêng, nên áp dụng luật chuyên ngành.
  - **Về BLDS:** luật chuyên ngành không quy định, nên quay về BLDS (căn cứ Điều 4 khoản 3 LTM, hoặc dẫn chiếu thẳng sang BLDS).
- **Kho luật là bản gốc**, chưa cập nhật các lần sửa đổi. Trước khi chọn, cần kiểm Điều đó có bị sửa không (LDN sửa năm 2022 và 2025; LTM sửa năm 2017 và 2019). Các ô "Lưu ý" ghi rõ chỗ nào còn nghi. Tác giả đã kiểm: LDN Điều 52, 120 và 18 bị sửa năm 2025, nên case dùng các Điều này đặt ngày xảy ra trước 01/07/2025.
- **Ngày xảy ra trong tình huống** nên từ năm 2021 trở đi, để chỉ áp dụng BLLĐ 2019. Kho có cả BLLĐ 2012.
- **Khi soạn case:** cặp được chọn ghi `source=conflict_pair`, và căn cứ bắt buộc gồm Điều của bên thắng. Tình huống không được nhắc tên luật chuyên ngành; mô hình phải tự nhận ra quan hệ thương mại, lao động hay doanh nghiệp từ dữ kiện.

## Tóm tắt

| Mã | Chủ đề                                                       | Chiều   | Mức chắc chắn |
| --- | --------------------------------------------------------------- | -------- | ---------------- |
| T1  | Thời hiệu khởi kiện tranh chấp thương mại               | Riêng   | Cao              |
| T2  | Mức phạt vi phạm tối đa 8%                                 | Riêng   | Cao              |
| T3  | Vừa phạt vi phạm vừa bồi thường                          | Riêng   | Cao              |
| T4  | Lãi chậm thanh toán                                          | Riêng   | Cao              |
| T5  | Bồi thường thiệt hại tinh thần                            | Riêng   | Trung bình      |
| T6  | Đặt cọc trong mua bán hàng hoá                            | Về BLDS | Cao              |
| T7  | Doanh nghiệp vay tiền doanh nghiệp                           | Về BLDS | Trung bình      |
| T8  | Thương nhân cử nhân viên làm đại diện                 | Về BLDS | Trung bình      |
| L1  | Thời hiệu tranh chấp lao động cá nhân                    | Riêng   | Cao              |
| L2  | Người lao động làm hư hỏng tài sản                     | Riêng   | Cao              |
| L3  | Hình thức hợp đồng lao động                              | Riêng   | Cao              |
| L4  | Người lao động đơn phương chấm dứt hợp đồng        | Riêng   | Cao              |
| L5  | Trả lương chậm                                              | Riêng   | Trung bình      |
| L6  | Buộc người lao động đặt cọc                             | Riêng   | Cao              |
| L7  | Tính lãi trên tiền tạm ứng lương                        | Riêng   | Trung bình      |
| L8  | Người lao động gây thiệt hại cho bên thứ ba            | Về BLDS | Cao              |
| L9  | Hậu quả hợp đồng lao động vô hiệu                      | Riêng   | Thấp            |
| D1  | Chuyển nhượng phần vốn góp công ty TNHH                  | Riêng   | Cao              |
| D2  | Hạn chế chuyển nhượng cổ phần của cổ đông sáng lập | Riêng   | Cao              |
| D3  | Giao dịch với người có liên quan                          | Riêng   | Trung bình      |
| D4  | Hợp đồng ký trước khi đăng ký doanh nghiệp            | Về BLDS | Cao              |
| D5  | Uỷ quyền dự họp không ghi thời hạn                       | Về BLDS | Trung bình      |
| D6  | Thành viên công ty bị tuyên bố mất tích                 | Về BLDS | Trung bình      |

Spec cần khoảng 20 case xung đột chia cho 3 luật, mỗi cặp cho 2–3 tình huống. Vậy mỗi luật nên chọn ít nhất 3–4 cặp, và có ít nhất một cặp chiều "Về BLDS".

---

## Thương mại (LTM 2005)

### T1. Thời hiệu khởi kiện tranh chấp thương mại

- [X] **Chọn**

- **Chiều:** Riêng, áp dụng LTM.
- **Chuyên ngành:** `LTM2005_Dieu319`, trích: «Thời hiệu khởi kiện áp dụng đối với các tranh chấp thương mại là hai năm, kể từ thời điểm quyền và lợi ích hợp pháp bị xâm phạm»
- **BLDS:** `BLDS2015_Dieu429`, trích: «Thời hiệu khởi kiện để yêu cầu Tòa án giải quyết tranh chấp hợp đồng là 03 năm»
- **Vì sao xung đột:** thời hạn khác nhau (2 năm so với 3 năm). Mốc tính cũng khác: LTM tính từ lúc quyền bị xâm phạm, BLDS tính từ lúc biết hoặc phải biết.
- **Tình huống mẫu:** hai công ty mua bán thiết bị; bên mua giao hàng chậm vào 03/2022 và bên kia khởi kiện vào 09/2024. Hỏi: còn thời hiệu không?
- **Lưu ý:** case `ex_conflict` trong `examples.jsonl` đã dùng cặp này. Tình huống mới phải khác hẳn.

### T2. Mức phạt vi phạm tối đa

- [X] **Chọn**

- **Chiều:** Riêng, áp dụng LTM.
- **Chuyên ngành:** `LTM2005_Dieu301`, trích: «nhưng không quá 8% giá trị phần nghĩa vụ hợp đồng bị vi phạm»
- **BLDS:** `BLDS2015_Dieu418_Khoan2`, trích: «Mức phạt vi phạm do các bên thoả thuận, trừ trường hợp luật liên quan có quy định khác»
- **Vì sao xung đột:** BLDS cho các bên tự do thoả thuận mức phạt; LTM giới hạn ở 8%.
- **Tình huống mẫu:** hợp đồng cung cấp nguyên liệu giữa hai công ty thoả thuận phạt 15% giá trị lô hàng giao trễ. Hỏi: bên mua được đòi bao nhiêu?
- **Lưu ý:** LTM Điều 301 có ngoại lệ ở Điều 266 (dịch vụ giám định). Tình huống không được rơi vào dịch vụ giám định.

### T3. Vừa phạt vi phạm vừa bồi thường

- [X] **Chọn**

- **Chiều:** Riêng, áp dụng LTM.
- **Chuyên ngành:** `LTM2005_Dieu307`, trích: «Trường hợp các bên có thỏa thuận phạt vi phạm thì bên bị vi phạm có quyền áp dụng cả chế tài phạt vi phạm và buộc bồi thường thiệt hại»
- **BLDS:** `BLDS2015_Dieu418_Khoan3`, trích: «Trường hợp các bên có thoả thuận về phạt vi phạm nhưng không thỏa thuận về việc vừa phải chịu phạt vi phạm và vừa phải bồi thường thiệt hại thì bên vi phạm nghĩa vụ chỉ phải chịu phạt vi phạm»
- **Vì sao xung đột:** hợp đồng chỉ có điều khoản phạt. Theo BLDS thì chỉ được phạt; theo LTM thì được cả phạt lẫn bồi thường.
- **Tình huống mẫu:** hợp đồng vận chuyển hàng giữa hai công ty có điều khoản phạt 5% nhưng không nhắc đến bồi thường; hàng hư hỏng gây thiệt hại 200 triệu đồng. Hỏi: được đòi những khoản nào?

### T4. Lãi chậm thanh toán

- [X] **Chọn**

- **Chiều:** Riêng, áp dụng LTM.
- **Chuyên ngành:** `LTM2005_Dieu306`, trích: «theo lãi suất nợ quá hạn trung bình trên thị trường tại thời điểm thanh toán tương ứng với thời gian chậm trả»
- **BLDS:** `BLDS2015_Dieu357_Khoan2`, trích: «nếu không có thỏa thuận thì thực hiện theo quy định tại khoản 2 Điều 468 của Bộ luật này»
- **Vì sao xung đột:** khi không thoả thuận lãi chậm trả, BLDS lấy 50% của mức trần 20%/năm, tức 10%/năm. LTM lấy lãi suất nợ quá hạn trung bình trên thị trường.
- **Tình huống mẫu:** bên mua hàng hoá chậm trả 500 triệu đồng trong 6 tháng, hợp đồng không ghi lãi chậm trả. Hỏi: tính lãi theo căn cứ nào?
- **Lưu ý:** kho không có số liệu lãi suất thị trường. Câu hỏi chỉ nên hỏi căn cứ hoặc cách tính, không hỏi con số cuối cùng.

### T5. Bồi thường thiệt hại tinh thần do vi phạm hợp đồng

- [ ] **Chọn** (bỏ 06/11: không có đáp án chắc chắn, LTM 302 chỉ im lặng về thiệt hại tinh thần và BLDS 419 khoản 3 chỉ ghi "có thể")

- **Chiều:** Riêng, áp dụng LTM.
- **Chuyên ngành:** `LTM2005_Dieu302_Khoan2`, trích: «Giá trị bồi thường thiệt hại bao gồm giá trị tổn thất thực tế, trực tiếp mà bên bị vi phạm phải chịu do bên vi phạm gây ra và khoản lợi trực tiếp»
- **BLDS:** `BLDS2015_Dieu419_Khoan3`, trích: «Tòa án có thể buộc người có nghĩa vụ bồi thường thiệt hại về tinh thần cho người có quyền»
- **Vì sao xung đột:** BLDS cho đòi bồi thường thiệt hại tinh thần; LTM chỉ tính tổn thất thực tế, trực tiếp và khoản lợi trực tiếp.
- **Lưu ý:** mức chắc chắn trung bình. Chưa chắc LTM có thật sự loại trừ thiệt hại tinh thần hay chỉ im lặng. Cần người học Luật xác nhận trước khi chọn.

### T6. Đặt cọc trong hợp đồng mua bán hàng hoá

- [X] **Chọn**

- **Chiều:** Về BLDS. LTM không quy định đặt cọc.
- **Chuyên ngành:** `LTM2005_Dieu4_Khoan3`, trích: «Hoạt động thương mại không được quy định trong Luật thương mại và trong các luật khác thì áp dụng quy định của Bộ luật dân sự»
- **BLDS:** `BLDS2015_Dieu328_Khoan2`, trích: «nếu bên nhận đặt cọc từ chối việc giao kết, thực hiện hợp đồng thì phải trả cho bên đặt cọc tài sản đặt cọc và một khoản tiền tương đương giá trị tài sản đặt cọc»
- **Vì sao là bẫy:** mô hình dễ áp nhầm mức trần 8% của LTM Điều 301 cho khoản phạt cọc. Thật ra phạt cọc theo BLDS Điều 328 bằng giá trị tài sản đặt cọc.
- **Tình huống mẫu:** công ty A đặt cọc 300 triệu đồng (30% giá trị hợp đồng) để mua máy của công ty B, sau đó B từ chối bán. Hỏi: A được nhận lại bao nhiêu?

### T7. Doanh nghiệp vay tiền doanh nghiệp

- [X] **Chọn**

- **Chiều:** Về BLDS.
- **Chuyên ngành:** `LTM2005_Dieu4_Khoan3` (như trên).
- **BLDS:** `BLDS2015_Dieu468_Khoan1`, trích: «lãi suất theo thỏa thuận không được vượt quá 20%/năm của khoản tiền vay»
- **Vì sao là bẫy:** hai công ty là thương nhân, nên mô hình dễ tìm luật trong LTM, hoặc nghĩ lãi suất được tự do thoả thuận.
- **Lưu ý:** bên cho vay **không được** là tổ chức tín dụng, vì khi đó áp dụng Luật Các tổ chức tín dụng, mà luật này không có trong kho. Việc doanh nghiệp cho vay có phải "hoạt động thương mại" không cũng còn tranh cãi; cần người học Luật xác nhận.

### T8. Thương nhân cử nhân viên của mình làm đại diện

- [X] **Chọn**

- **Chiều:** Về BLDS, vì LTM dẫn chiếu thẳng sang BLDS.
- **Chuyên ngành:** `LTM2005_Dieu141_Khoan2`, trích: «Trong trường hợp thương nhân cử người của mình để làm đại diện cho mình thì áp dụng quy định của Bộ luật dân sự»
- **BLDS:** `BLDS2015_Dieu140_Khoan2`, trích: «Nếu quyền đại diện không được xác định với giao dịch dân sự cụ thể thì thời hạn đại diện là 01 năm, kể từ thời điểm phát sinh quyền đại diện»
- **Vì sao là bẫy:** mô hình dễ áp các quy định về "đại diện cho thương nhân" của LTM (như thù lao hay thời hạn).
- **Tình huống mẫu:** công ty cử trưởng phòng kinh doanh làm đại diện bằng giấy uỷ quyền không ghi thời hạn; 14 tháng sau người này ký một hợp đồng. Hỏi: quyền đại diện còn không?

## Lao động (BLLĐ 2019)

### L1. Thời hiệu yêu cầu Toà án giải quyết tranh chấp lao động cá nhân

- [X] **Chọn**

- **Chiều:** Riêng, áp dụng BLLĐ.
- **Chuyên ngành:** `BLLD2019_Dieu190_Khoan3`, trích: «Thời hiệu yêu cầu Tòa án giải quyết tranh chấp lao động cá nhân là 01 năm kể từ ngày phát hiện ra hành vi»
- **BLDS:** `BLDS2015_Dieu429`, trích: «Thời hiệu khởi kiện để yêu cầu Tòa án giải quyết tranh chấp hợp đồng là 03 năm»
- **Vì sao xung đột:** 1 năm so với 3 năm.
- **Tình huống mẫu:** người lao động bị trừ lương trái luật vào 02/2022 và khởi kiện vào 08/2023. Hỏi: còn thời hiệu không?

### L2. Người lao động làm hư hỏng tài sản do sơ suất

- [X] **Chọn**

- **Chiều:** Riêng, áp dụng BLLĐ.
- **Chuyên ngành:** `BLLD2019_Dieu129_Khoan1`, trích: «thì người lao động phải bồi thường nhiều nhất là 03 tháng tiền lương»
- **BLDS:** `BLDS2015_Dieu585_Khoan1`, trích: «Thiệt hại thực tế phải được bồi thường toàn bộ và kịp thời»
- **Vì sao xung đột:** BLDS buộc bồi thường toàn bộ; BLLĐ giới hạn tối đa 3 tháng lương nếu gây thiệt hại không nghiêm trọng do sơ suất.
- **Lưu ý:** điều kiện "không quá 10 tháng lương tối thiểu vùng" phụ thuộc vào Nghị định. Tình huống phải ghi sẵn mức lương tối thiểu vùng trong dữ kiện.

### L3. Hình thức hợp đồng lao động

- [X] **Chọn**

- **Chiều:** Riêng, áp dụng BLLĐ.
- **Chuyên ngành:** `BLLD2019_Dieu14_Khoan2`, trích: «Hai bên có thể giao kết hợp đồng lao động bằng lời nói đối với hợp đồng có thời hạn dưới 01 tháng»
- **BLDS:** `BLDS2015_Dieu119_Khoan1`, trích: «Giao dịch dân sự được thể hiện bằng lời nói, bằng văn bản hoặc bằng hành vi cụ thể»
- **Vì sao xung đột:** theo BLDS, thoả thuận bằng lời nói vẫn hợp lệ; theo BLLĐ, hợp đồng lao động từ 1 tháng trở lên phải lập bằng văn bản.
- **Tình huống mẫu:** quán cà phê thuê nhân viên 6 tháng, chỉ thoả thuận miệng. Hỏi: hình thức hợp đồng có đúng luật không?

### L4. Người lao động đơn phương chấm dứt hợp đồng

- [X] **Chọn**

- **Chiều:** Riêng, áp dụng BLLĐ.
- **Chuyên ngành:** `BLLD2019_Dieu35_Khoan1`, trích: «Người lao động có quyền đơn phương chấm dứt hợp đồng lao động nhưng phải báo trước cho người sử dụng lao động»
- **BLDS:** `BLDS2015_Dieu428_Khoan1`, trích: «Một bên có quyền đơn phương chấm dứt thực hiện hợp đồng và không phải bồi thường thiệt hại khi bên kia vi phạm nghiêm trọng nghĩa vụ trong hợp đồng»
- **Vì sao xung đột:** BLDS chỉ cho đơn phương chấm dứt khi bên kia vi phạm nghiêm trọng; BLLĐ cho người lao động nghỉ không cần lý do, chỉ cần báo trước đủ thời hạn.
- **Tình huống mẫu:** nhân viên có hợp đồng không xác định thời hạn báo nghỉ trước 45 ngày, công ty không vi phạm gì. Hỏi: việc nghỉ việc có hợp pháp không?

### L5. Trả lương chậm do bất khả kháng

- [X] **Chọn**

- **Chiều:** Riêng, áp dụng BLLĐ.
- **Chuyên ngành:** `BLLD2019_Dieu97_Khoan4`, trích: «nếu trả lương chậm từ 15 ngày trở lên thì người sử dụng lao động phải đền bù cho người lao động một khoản tiền ít nhất bằng số tiền lãi của số tiền trả chậm»
- **BLDS:** `BLDS2015_Dieu357_Khoan1`, trích: «Trường hợp bên có nghĩa vụ chậm trả tiền thì bên đó phải trả lãi đối với số tiền chậm trả tương ứng với thời gian chậm trả»
- **Vì sao xung đột:** BLDS tính lãi theo Điều 468 và không có ngưỡng 15 ngày; BLLĐ chỉ bắt đền bù khi trả chậm từ 15 ngày, tính theo lãi suất huy động tiền gửi.
- **Lưu ý:** mức chắc chắn trung bình. Khoản 4 chỉ áp dụng khi trả chậm vì bất khả kháng; tình huống phải nêu rõ điều kiện này.

### L6. Buộc người lao động đặt cọc

- [X] **Chọn**

- **Chiều:** Riêng, áp dụng BLLĐ.
- **Chuyên ngành:** `BLLD2019_Dieu17`, trích: «Yêu cầu người lao động phải thực hiện biện pháp bảo đảm bằng tiền hoặc tài sản khác cho việc thực hiện hợp đồng lao động»
- **BLDS:** `BLDS2015_Dieu328_Khoan1`, trích: «một khoản tiền hoặc kim khí quý, đá quý hoặc vật có giá trị khác (sau đây gọi chung là tài sản đặt cọc) trong một thời hạn để bảo đảm giao kết hoặc thực hiện hợp đồng»
- **Vì sao xung đột:** BLDS cho đặt cọc để bảo đảm thực hiện hợp đồng; BLLĐ cấm người sử dụng lao động buộc người lao động đặt cọc.
- **Tình huống mẫu:** cửa hàng yêu cầu nhân viên mới đặt cọc 5 triệu đồng và giữ lại nếu nghỉ trước 1 năm. Hỏi: thoả thuận này có hợp pháp không?

### L7. Tính lãi trên tiền tạm ứng lương

- [X] **Chọn**

- **Chiều:** Riêng, áp dụng BLLĐ.
- **Chuyên ngành:** `BLLD2019_Dieu101_Khoan1`, trích: «Người lao động được tạm ứng tiền lương theo điều kiện do hai bên thỏa thuận và không bị tính lãi»
- **BLDS:** `BLDS2015_Dieu468_Khoan1`, trích: «Lãi suất vay do các bên thỏa thuận»
- **Vì sao xung đột:** nếu coi tạm ứng lương là khoản vay thì được tính lãi theo thoả thuận; BLLĐ cấm tính lãi.
- **Lưu ý:** mức chắc chắn trung bình. Cần phân biệt tạm ứng lương với khoản vay thật giữa công ty và nhân viên.

### L8. Người lao động gây thiệt hại cho bên thứ ba

- [X] **Chọn**

- **Chiều:** Về BLDS. BLLĐ Điều 129 chỉ quy định thiệt hại gây ra cho người sử dụng lao động.
- **Chuyên ngành:** `BLLD2019_Dieu129_Khoan1`, trích: «Người lao động làm hư hỏng dụng cụ, thiết bị hoặc có hành vi khác gây thiệt hại tài sản của người sử dụng lao động»
- **BLDS:** `BLDS2015_Dieu597`, trích: «Pháp nhân phải bồi thường thiệt hại do người của mình gây ra trong khi thực hiện nhiệm vụ được pháp nhân giao»
- **Vì sao là bẫy:** mô hình dễ áp mức tối đa 3 tháng lương của BLLĐ Điều 129 cho thiệt hại gây ra cho khách hàng.
- **Tình huống mẫu:** nhân viên giao hàng của công ty làm vỡ đồ của khách khi đang giao hàng. Hỏi: ai bồi thường cho khách, và bồi thường đến mức nào?

### L9. Hậu quả của hợp đồng lao động vô hiệu

- [ ] **Chọn**

- **Chiều:** Riêng, áp dụng BLLĐ.
- **Chuyên ngành:** `BLLD2019_Dieu51_Khoan1`, trích: «Quyền, nghĩa vụ và lợi ích của hai bên được giải quyết theo thỏa ước lao động tập thể đang áp dụng»
- **BLDS:** `BLDS2015_Dieu131_Khoan2`, trích: «Khi giao dịch dân sự vô hiệu thì các bên khôi phục lại tình trạng ban đầu, hoàn trả cho nhau những gì đã nhận»
- **Lưu ý:** mức chắc chắn thấp. BLLĐ Điều 51 dẫn tiếp sang Nghị định, mà kho không có Nghị định. **Không nên chọn**, trừ khi bổ sung Nghị định vào kho.

## Doanh nghiệp (LDN 2020)

### D1. Chuyển nhượng phần vốn góp trong công ty TNHH hai thành viên trở lên

- [X] **Chọn**

- **Chiều:** Riêng, áp dụng LDN.
- **Chuyên ngành:** `LDN2020_Dieu52_Khoan1`, trích: «Chào bán phần vốn góp đó cho các thành viên còn lại theo tỷ lệ tương ứng với phần vốn góp của họ trong công ty với cùng điều kiện chào bán»
- **BLDS:** `BLDS2015_Dieu430`, trích: «Hợp đồng mua bán tài sản là sự thỏa thuận giữa các bên, theo đó bên bán chuyển quyền sở hữu tài sản cho bên mua»
- **Vì sao xung đột:** BLDS cho tự do bán tài sản cho bất kỳ ai; LDN buộc chào bán cho các thành viên còn lại trước, trong 30 ngày.
- **Tình huống mẫu:** thành viên góp 30% vốn bán thẳng phần vốn cho người ngoài mà không chào bán cho hai thành viên còn lại. Hỏi: việc chuyển nhượng có hợp lệ không?
- **Lưu ý:** cần kiểm Điều 52 có bị sửa năm 2025 không. Có thể dùng BLDS Điều 218 khoản 3 (quyền ưu tiên mua, 1 tháng với động sản) làm bên đối chiếu thay cho Điều 430, nếu người học Luật cho rằng phần vốn góp là sở hữu chung.

### D2. Hạn chế chuyển nhượng cổ phần của cổ đông sáng lập

- [X] **Chọn**

- **Chiều:** Riêng, áp dụng LDN.
- **Chuyên ngành:** `LDN2020_Dieu120_Khoan3`, trích: «chỉ được chuyển nhượng cho người không phải là cổ đông sáng lập nếu được sự chấp thuận của Đại hội đồng cổ đông»
- **BLDS:** `BLDS2015_Dieu430`, trích như D1.
- **Vì sao xung đột:** trong 3 năm đầu, cổ đông sáng lập không được tự do bán cổ phần phổ thông cho người ngoài.
- **Tình huống mẫu:** công ty cổ phần thành lập 03/2023; đến 01/2025, một cổ đông sáng lập bán cổ phần cho bạn mà chưa có Đại hội đồng cổ đông chấp thuận. Hỏi: giao dịch có hợp lệ không?
- **Lưu ý:** cần kiểm sửa đổi năm 2025.

### D3. Giao dịch giữa công ty với người có liên quan

- [X] **Chọn**

- **Chiều:** Riêng, áp dụng LDN.
- **Chuyên ngành:** `LDN2020_Dieu167_Khoan1`, trích: «Đại hội đồng cổ đông hoặc Hội đồng quản trị chấp thuận hợp đồng, giao dịch giữa công ty với người có liên quan sau đây»
- **BLDS:** `BLDS2015_Dieu141_Khoan3`, trích: «không được nhân danh người được đại diện để xác lập, thực hiện giao dịch dân sự với chính mình»
- **Vì sao xung đột:** BLDS cấm người đại diện tự giao dịch với chính mình, trừ khi luật khác quy định; LDN cho phép nếu được Đại hội đồng cổ đông hoặc Hội đồng quản trị chấp thuận.
- **Lưu ý:** mức chắc chắn trung bình. Hai Điều này chồng lấn nhưng không trùng phạm vi hoàn toàn; cần người học Luật xác nhận. Cũng cần kiểm sửa đổi năm 2025.

### D4. Hợp đồng ký trước khi đăng ký doanh nghiệp

- [X] **Chọn**

- **Chiều:** Về BLDS, vì LDN dẫn chiếu thẳng sang BLDS.
- **Chuyên ngành:** `LDN2020_Dieu18_Khoan2`, trích: «các bên phải thực hiện việc chuyển giao quyền, nghĩa vụ theo hợp đồng theo quy định của Bộ luật Dân sự»
- **BLDS:** `BLDS2015_Dieu370_Khoan1`, trích: «Bên có nghĩa vụ có thể chuyển giao nghĩa vụ cho người thế nghĩa vụ nếu được bên có quyền đồng ý»
- **Vì sao là bẫy:** mô hình dễ kết luận doanh nghiệp đương nhiên kế thừa hợp đồng; thật ra việc chuyển giao nghĩa vụ cần bên có quyền đồng ý.
- **Tình huống mẫu:** trước khi đăng ký công ty, nhà sáng lập ký hợp đồng thuê văn phòng; sau khi công ty thành lập, chủ nhà không đồng ý để công ty thay thế. Hỏi: ai chịu nghĩa vụ trả tiền thuê?

### D5. Uỷ quyền dự họp Đại hội đồng cổ đông không ghi thời hạn

- [X] **Chọn**

- **Chiều:** Về BLDS.
- **Chuyên ngành:** `LDN2020_Dieu144_Khoan2`, trích: «Văn bản ủy quyền được lập theo quy định của pháp luật về dân sự»
- **BLDS:** `BLDS2015_Dieu140_Khoan2`, trích như T8.
- **Vì sao là bẫy:** đây là case nhiều bước. Mô hình phải đi từ LDN sang quy tắc thời hạn đại diện của BLDS.
- **Lưu ý:** mức chắc chắn trung bình. Nếu văn bản uỷ quyền gắn với một cuộc họp cụ thể thì áp dụng BLDS Điều 140 khoản 2 điểm a, không phải điểm b.

### D6. Thành viên công ty TNHH bị tuyên bố mất tích

- [X] **Chọn**

- **Chiều:** Về BLDS.
- **Chuyên ngành:** `LDN2020_Dieu53_Khoan2`, trích: «quyền và nghĩa vụ của thành viên được thực hiện thông qua người quản lý tài sản của thành viên đó theo quy định của pháp luật về dân sự»
- **BLDS:** `BLDS2015_Dieu69`, trích: «Trường hợp Tòa án giải quyết cho vợ hoặc chồng của người bị tuyên bố mất tích ly hôn thì tài sản của người mất tích được giao cho con thành niên hoặc cha, mẹ của người mất tích quản lý»
- **Tình huống mẫu:** thành viên góp 40% vốn bị Toà tuyên bố mất tích, vợ người đó đã được Toà cho ly hôn. Hỏi: ai thực hiện quyền biểu quyết thay?
- **Lưu ý:** mức chắc chắn trung bình, vì tình huống khá hiếm gặp.
