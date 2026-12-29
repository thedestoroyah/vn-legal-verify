# Kế hoạch 8: thử khung khi kho có thêm nghị định, thông tư

> **Trạng thái (28/12/2026, 21:14): tác giả đã duyệt cách làm.** Phần việc chia nhỏ ở `docs/plans/2026-12-28-plan8-nghi-dinh-thong-tu.md`. Lúc duyệt chưa gọi mô hình nào trên 32 tình huống. Phép so được chốt lại lần cuối khi đóng băng tình huống, trước khi chạy.

**Vì sao làm.** GVHD đề nghị (buổi 28/12) thêm nghị định, thông tư. Trong 150 tình huống hiện có, chỉ 11 tình huống có căn cứ là Điều giao Chính phủ hoặc Bộ quy định chi tiết, nên chỉ thêm văn bản vào kho mà giữ bộ tình huống cũ thì gần như không đo được gì. Phải có tình huống mới.

## Cách làm đề xuất

- Kho thứ hai = năm văn bản cũ + 8 nghị định, thông tư. Kho cũ, 150 tình huống và mọi kết quả đã báo **giữ nguyên**.
- 32 tình huống mới: 24 trả lời được, câu nào cũng cần ít nhất một Điều của nghị định hoặc thông tư; 8 thiếu dữ kiện.
- Chạy cùng cấu hình trên **cả hai kho**. Kho cũ cho biết hệ thống làm gì khi thiếu văn bản; kho mới cho biết thêm văn bản thì được gì.

Điểm đáng đo nhất là ở kho cũ: luật chỉ nói "theo quy định của Chính phủ" hoặc nói chung chung, hệ thống có biết là mình thiếu căn cứ không, hay trả lời sai một cách chắc chắn. Câu hỏi này nối tiếp phần từ chối, tức đóng góp chính của khoá luận.

## Văn bản (đã tải và tách, `data/duoi_luat/`)

Nguồn: Cổng Pháp luật quốc gia (Bộ Tư pháp), cùng mã số với vbpl.vn. Tình trạng hiệu lực đọc trên cổng ngày 28/12/2026.

| Mã | Văn bản | Hướng dẫn | Điều / đoạn | Có hiệu lực | Tình trạng |
|---|---|---|---|---|---|
| NDLD2020 | NĐ 145/2020 điều kiện lao động, quan hệ lao động | BLLĐ | 115 / 402 | 01/02/2021 | Hết hiệu lực một phần |
| NDHUU2020 | NĐ 135/2020 tuổi nghỉ hưu | BLLĐ | 9 / 21 | 01/01/2021 | Hết hiệu lực một phần |
| TTHDLD2020 | TT 10/2020/TT-BLĐTBXH hợp đồng lao động | BLLĐ | 12 / 51 | 01/01/2021 | Còn hiệu lực |
| TTCTN2020 | TT 09/2020/TT-BLĐTBXH lao động chưa thành niên | BLLĐ | 13 / 47 | 15/03/2021 | Hết hiệu lực một phần |
| NDKM2018 | NĐ 81/2018 xúc tiến thương mại | LTM | 33 / 118 | 15/07/2018 | Hết hiệu lực một phần |
| NDLOG2017 | NĐ 163/2017 dịch vụ logistics | LTM | 8 / 33 | 20/02/2018 | Còn hiệu lực |
| NDBD2021 | NĐ 21/2021 bảo đảm thực hiện nghĩa vụ | BLDS | 62 / 176 | 15/05/2021 | Còn hiệu lực |
| NDDKDN2021 | NĐ 01/2021 đăng ký doanh nghiệp | LDN | 101 / 401 | 04/01/2021 | Hết hiệu lực từ 01/07/2025 |

Tổng 353 Điều, 1.249 đoạn, thêm khoảng 26% so với kho cũ (4.853 đoạn).

- **Ngày xảy ra đặt từ 2022 đến tháng 5/2024** để các Điều dùng làm căn cứ còn nguyên nội dung. Đã soát các lần sửa trước mốc này: NĐ 17/2020 chỉ sửa Điều 29 và biểu mẫu của NĐ 81; NĐ 35/2022 và NĐ 10/2024 chỉ đụng Điều 4, 31, 62 của NĐ 145 (nguồn thứ cấp); TT 08/2023 chỉ sửa Điều 6 của TT 09. Không tìm thấy lần sửa nào của NĐ 01/2021 trước khi bị thay thế, nhưng chưa tra được lược đồ chính thức. Các lần sửa lớn đều muộn hơn: NĐ 128/2024 (01/12/2024), NĐ 158/2025, 129/2025, 168/2025 (01/07/2025), NĐ 239/2026.
- **Hạn chế của bản tách:** không có phụ lục và biểu mẫu; công thức ở Điều 57 NĐ 145 là ảnh nên bị mất. Không tình huống nào dựa vào các phần này.

## Tình huống (`data/cases/drafts_duoi_luat.jsonl`)

Bản đọc kèm nguyên văn quy định: `docs/phieu_hoi_luat/phieu_duyet_duoi_luat.docx` (25 trang).

| Lĩnh vực | Trả lời được | Thiếu dữ kiện |
|---|---|---|
| Lao động | 10 | 3 |
| Thương mại | 6 | 3 |
| Dân sự | 4 | 1 |
| Doanh nghiệp | 4 | 1 |

Ví dụ chỗ đọc luật thôi dễ trả lời sai:

| Tình huống | Chỉ đọc luật | Đúng |
|---|---|---|
| Giám đốc nghỉ việc, báo trước 45 ngày | Đủ (Điều 35 BLLĐ) | Không đủ, phải 120 ngày (NĐ 145) |
| Đòi bồi thường tài sản sau hơn 7 tháng | Còn thời hiệu 12 tháng (Điều 123 BLLĐ) | Hết, chỉ 06 tháng (NĐ 145) |
| Làm hỏng lô hàng 1,2 tỷ, không khai giá trị | Bồi thường 1,2 tỷ (Điều 238 LTM) | Tối đa 500 triệu (NĐ 163) |
| Chuyển 10 triệu không ghi là đặt cọc | Mất cọc (Điều 328 BLDS) | Coi là tiền trả trước (NĐ 21) |

Đã kiểm bằng chương trình: mọi mã Điều có thật và còn hiệu lực vào ngày xảy ra; 24/24 tình huống trả lời được cần văn bản dưới luật. **Chưa có người nào kiểm nội dung pháp lý.**

## Phép so (chốt khi tác giả duyệt, trước khi chạy)

Cấu hình: B1, `b1_wide`, B4 (và `b4_xn`, chỉ mô tả, xem phân tích phụ bên dưới); mô hình Gemini. Kiểm định dấu chính xác, Holm trên 3 p, α = 0,05.

| Mã | So sánh | Chỉ số | Tập |
|---|---|---|---|
| N1 | B4: kho mới với kho cũ | xử lý đúng | 24 trả lời được |
| N2 | B4 với B1, trên kho cũ | tỉ lệ trả lời sai, thấp hơn là đạt | 24 trả lời được |
| N3 | B4 với `b1_wide`, trên kho mới | xử lý đúng | cả 32 |

Báo mô tả: từ chối đúng và nhầm; tỉ lệ tìm được Điều của nghị định, thông tư; khối thứ bậc báo xung đột ở đâu, đúng hay sai; độ phủ Điều căn cứ trên 28 tình huống phát triển cũ với kho cũ và kho mới, để biết thêm văn bản có làm nhiễu không.

Với 24 cặp, cần khoảng 8–0 hoặc 10–1 mới đạt sau Holm. N1 có khả năng đạt; N2, N3 thì không chắc.

**Đo truy xuất ngày 29/12** (`docs/thesis/coverage_by_k.py`, không gọi mô hình ngôn ngữ), độ phủ Điều căn cứ trên 21 tình huống trả lời được trong 28 tình huống phát triển; trong ngoặc là số tình huống đọc đủ mọi Điều:

| Cách tìm | Kho cũ (`e4dcf92b8a36`) | Kho mở rộng (`f02ba276c191`) |
|---|---|---|
| Một truy vấn, k = 5 | 0,714 (13/21) | 0,667 (12/21) |
| Một truy vấn, k = 11 | 0,714 (13/21) | 0,690 (12/21) |
| Một truy vấn, k = 50 | 0,810 (16/21) | 0,810 (16/21) |
| Ba truy vấn, mỗi truy vấn k = 5 | 0,881 (16/21) | 0,833 (14/21) |

- Kho cũ ra đúng số đã báo trong khoá luận (0,714 và 0,881), nên hai cột so được với nhau.
- Cột kho mở rộng đo lại lúc 00:58, sau khi bỏ tiêu đề tiểu mục dính vào bảy Khoản của Nghị định 21/2021; số không đổi so với lần đo đầu.
- Với ba truy vấn, hai tình huống mất một Điều căn cứ, và danh sách đọc của cả hai có nghị định cùng chủ đề: `tm_mh_01` mất Điều 92 Luật Thương mại (có nghị định khuyến mại), `cf_D4_2` mất Điều 18 Luật Doanh nghiệp (có nghị định đăng ký doanh nghiệp). 8/21 tình huống đọc ít nhất một Điều dưới luật.
- Chênh lệch chỉ là 1–2 trong 21 tình huống, chưa đủ để nói kho rộng hơn thì tìm kém hơn. Các tình huống này soạn khi kho chỉ có luật, nên Điều dưới luật được đọc thêm vẫn có thể liên quan.

## Phân tích phụ: cổng xác nhận trước khi từ chối (bổ sung 30/12, tác giả đồng ý)

Lúc ghi: 32 tình huống chưa đóng băng, chưa mô hình nào chạy trên chúng.

- **Vì sao:** trên tập kiểm thử, cổng mới bớt từ chối nhầm (26 xuống 11/267, gộp ba mô hình) nhưng xử lý đúng chỉ từ 272 lên 277/366 (p = 0,508), và phép thử đó không mù (`docs/plans/2026-12-30-cong-xac-nhan-ket-qua.md`). 32 tình huống này là dữ liệu mới duy nhất có sẵn.
- **Cấu hình `b4_xn`:** như B4, chỉ khác cổng. *Đổi lúc 04:25 ngày 30/12, vẫn trước khi đóng băng:* dùng cổng "hai nguồn" thay cho bản đầu, vì tốt hơn trên một bộ kiểm mới (`docs/plans/2026-12-30-cong-hai-nguon-ket-qua.md`). Mọi lần từ chối, kể cả khi bản tổng hợp tự từ chối, phải có một lượt kiểm ngoài tranh luận đồng ý; xung đột luật không còn là lý do từ chối. Câu trả lời giữ nguyên của B4, trừ khi B4 tự từ chối mà không lượt nào đồng ý thì lấy câu của lượt kiểm.
- **Quy mô:** lượt kiểm chạy ở 15/122 tình huống của tập kiểm thử, nên ở đây chỉ khoảng 4–6/32. Kết quả cho biết chiều, **không đủ để kết luận**. Không tính p, không vào Holm; N1–N3 giữ nguyên.
- **Kho mở rộng (phần chính):** từ chối nhầm trên 24, từ chối đúng trên 8, xử lý đúng trên 32, so với B4.
- **Kho cũ (chỗ dễ gây hại nhất):** ở đây phần lớn tình huống không đủ văn bản để trả lời đúng, nên từ chối là an toàn. Lượt kiểm chỉ hỏi dữ kiện đã đủ chưa, không hỏi văn bản đã đủ chưa. Đo số câu trả lời sai tăng thêm so với B4.

| Đọc là | Khi |
|---|---|
| Lặp lại được | Kho mở rộng: mở lại ít nhất một câu và xử lý đúng không giảm. Kho cũ: câu trả lời sai tăng không quá 1 |
| Không lặp lại | Xử lý đúng trên kho mở rộng giảm, hoặc câu trả lời sai trên kho cũ tăng từ 2 |
| Không cho biết gì | Không mở lại câu nào ở cả hai kho |
| Chưa rõ | Các trường hợp còn lại |

**Dự đoán:** kho mở rộng mở lại 1–2 câu, xử lý đúng bằng hoặc hơn B4 một câu; kho cũ mở lại 1–3 câu, phần lớn sai. Dù kết quả thế nào, B4 vẫn là cấu hình đề xuất của khoá luận.

## Phải sửa trong mã (sau khi duyệt)

1. `qa_bridge.py`, `store.py`: chọn thư mục kho bằng biến môi trường, mặc định là kho cũ.
2. `prompts.py`: bảng mã văn bản có thêm 8 dòng khi dùng kho mới. Prompt của kho cũ không đổi một byte (có test băm).
3. `hierarchy.py`: mệnh đề trích luật thì tra thêm nghị định, thông tư hướng dẫn luật đó; thêm quy tắc "luật giao thì áp dụng quy định chi tiết, trái luật thì áp dụng luật".
3b. **Bổ sung 28/12, khi viết kế hoạch chi tiết:** `debate.py` lọc cứng theo bốn luật (tác nhân luật chung chỉ đọc BLDS, tác nhân luật chuyên ngành chỉ đọc luật của quan hệ), nên chỉ thêm văn bản vào kho thì hai tác nhân này không bao giờ thấy nghị định. Bộ lọc phải gồm cả văn bản hướng dẫn các luật đó.
3c. Ghi mã kho vào vết của từng câu trả lời, để phép so hai kho không bị chạy nhầm kho mà không biết.
4. Nạp chỉ mục mới cạnh chỉ mục cũ: khoảng 30 phút CPU.

## Lịch và chi phí

| Ngày | Việc | Ai làm |
|---|---|---|
| 29–30/12 | Duyệt cách làm, đọc và sửa 32 tình huống | Tác giả |
| Đến 04/01 | Kiểm 32 tình huống bằng phiếu | Người học Luật |
| 05–06/01 | Sửa theo ý kiến, đóng băng, nạp chỉ mục, chạy, chấm | Máy |
| 07/01 | Một mục ngắn ở Chương 5 (khoảng 1,5 trang, một bảng), sửa 6.3 | |
| **08/01** | **Hạn chót.** Chưa có người kiểm thì dùng phương án lùi | |

Khoảng 1.200 lượt Gemini, vừa hạn mức miễn phí một ngày (1.500). Chấm lập luận khoảng 0,2 USD DeepSeek.

**Phương án lùi:** không ai kiểm kịp thì chỉ báo phần kho (8 văn bản, 353 Điều) và phép đo truy xuất, không báo tỉ lệ trả lời đúng; phần còn lại đưa vào hướng phát triển.

## Không làm

- Không thay kho của 150 tình huống đã đóng băng, không chạy lại tập kiểm thử trên kho mới.
- Không nạp thêm bản sửa đổi 2024–2026 của các nghị định. Muốn thử hiệu lực theo thời gian thì làm sau.
- Không viết "đã phủ văn bản dưới luật": 8 văn bản chỉ là một phần nhỏ.

## Tác giả đã quyết và còn chờ

1. **Đồng ý** cách làm: kho thứ hai và tình huống mới (28/12).
2. **Còn chờ:** có nhờ được người học Luật kiểm thêm 32 tình huống trước 04/01 không? Người này đang giữ phiếu chấm 30 câu và 47 mệnh đề; nếu chỉ làm được một việc thì phiếu cũ quan trọng hơn.
