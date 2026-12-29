# Cổng "hai nguồn" cho B4: bớt từ chối nhầm, giữ từ chối đúng (30/12/2026)

> **Trạng thái (04:37):** xong trên Gemini và Qwen4-35B, hai mô hình chính của khoá luận. Có trong mã dưới tên cấu hình `b4_xn` (thay cổng thử buổi sáng, `2026-12-30-cong-xac-nhan-ket-qua.md`); **B4 không đổi**. **Đã vào khoá luận 30/12** (mục 5.10.2, Bảng 5.21, 6.1.1, 6.3) dưới tên "cổng cải tiến", là phiên bản đề xuất cuối cùng ở mức thăm dò. Bản chốt trước: `results/v2-thu-huong/CHOT_TRUOC_CONG_HAI_NGUON.md` (commit `62f7673`, bổ sung `8ea1010` trước khi mở tập kiểm thử, `ed1c1b5` trước khi gọi Qwen).

## 1. Kết luận ngắn

**Trên tập kiểm thử, gộp Gemini và Qwen: từ chối nhầm giảm từ 14 xuống 1/178, từ chối đúng gần như giữ nguyên (46 và 44/66), xử lý đúng tăng từ 203 lên 212/244** (+0,037 [0,000; +0,078], 10/3 cụm, p = 0,092). Gemini: 98 lên 103/122. Qwen: 105 lên 109/122.

Trên một bộ kiểm mới (Gemini, 86 bản) cùng chiều: từ chối nhầm 10 xuống 5/53, từ chối đúng 21 lên 23/33.

Mức tăng xử lý đúng **chưa có ý nghĩa thống kê** và phần tập kiểm thử không mù (mục 5). Tốn thêm khoảng 1,4 lượt gọi mỗi tình huống (Gemini, 13,3 lên 14,7).

## 2. Quy tắc

Không lần từ chối nào được dựa vào một nguồn duy nhất:

1. Sau khi B4 trả lời xong, một **phản biện độc lập** đọc đủ đoạn trích của cả ba tác nhân, không thấy tranh luận.
2. Không ai nghi ngờ thì trả lời. Bản tổng hợp tự từ chối và phản biện độc lập cũng báo thiếu thì từ chối.
3. Các trường hợp còn lại hỏi **lượt kiểm điều kiện**: tự giải tình huống, đối chiếu từng điều kiện của luật với dữ kiện rồi mới kết luận. Hỏi tối đa ba lần; một lần báo thiếu là từ chối.
4. Bản tổng hợp tự từ chối mà không lượt nào đồng ý thì dùng câu trả lời của lượt kiểm điều kiện.

Xung đột luật chung – luật chuyên ngành không còn là lý do từ chối. Khác cổng buổi sáng ở hai chỗ: cả những lần B4 **tự** từ chối cũng phải có nguồn thứ hai, và phản biện độc lập có thể phát hiện thiếu dữ kiện mà tranh luận bỏ sót.

## 3. Kết quả

**Gemini**

| Bộ | Cổng | Từ chối đúng | Từ chối nhầm | Quyết định đúng | Xử lý đúng |
|---|---|---|---|---|---|
| Bộ kiểm mới (86) | B4 | 21/33 | 10/53 | 64 | – |
| | Cổng buổi sáng | 19/33 | 5/53 | 67 | – |
| | Hai nguồn, hỏi một lần | 20/33 | 5/53 | 68 | – |
| | **Hai nguồn, hỏi tối đa ba lần** | **23/33** | **5/53** | **71** | – |
| Tập kiểm thử (122) | B4 | 24/33 | 10/89 | 103 | 98 |
| | Cổng buổi sáng | 22/33 | 3/89 | 108 | 101 |
| | **Hai nguồn, hỏi tối đa ba lần** | **22/33** | **1/89** | **110** | **103** |
| Gộp (208) | B4 | 45/66 | 20/142 | 167 | |
| | **Hai nguồn, hỏi tối đa ba lần** | **45/66** | **6/142** | **181** | |

**Qwen4-35B, tập kiểm thử**

| Cổng | Từ chối đúng | Từ chối nhầm | Xử lý đúng | Trả lời sai |
|---|---|---|---|---|
| B4 | 22/33 | 4/89 | 105/122 | 13 |
| Chỉ bỏ lý do xung đột luật | 22/33 | 1/89 | 108/122 | 13 |
| **Hai nguồn, hỏi tối đa ba lần** | **22/33** | **0/89** | **109/122** | **13** |

- **Qwen đạt điều kiện "lặp lại được" đã chốt trước** (nhầm dưới 4, đúng không dưới 22). Với B4: +0,033 [0,000; +0,074], 5/1 cụm, p = 0,219. Phần lớn lợi ích đến từ việc bỏ lý do xung đột luật; đòi nguồn thứ hai chỉ thêm một câu.
- Gemini, bộ kiểm mới, với B4: +0,081 [0,000; +0,172], 7/2 cụm, p = 0,180. Tập kiểm thử, với B4: quyết định +0,057 [0,000; +0,117], 10/3, p = 0,092; xử lý đúng +0,041 [−0,008; +0,097], 8/3, p = 0,227.
- Gemini, gộp hai bộ (208 quyết định): từ chối nhầm 20 xuống 6/142, từ chối đúng giữ 45/66, quyết định đúng 167 lên 181, +0,067 [+0,019; +0,119], 17/5, p = 0,017 (tính thêm, chưa hiệu chỉnh).
- **Bộ kiểm mới:** 53 tình huống trả lời được mà B4 của Gemini chưa từng chạy, và 33 bản xoá lặng lẽ đúng một dữ kiện quyết định. Độ khó gần với tập kiểm thử: B4 từ chối đúng 64% và nhầm 19% (tập kiểm thử 73% và 11%).

## 4. Đọc từng câu

- **Câu mở lại có đúng không:** bộ kiểm mới 5/5 khớp đáp án. Tập kiểm thử, Gemini: 9 câu, 7 đúng, 2 sai (`cf_L8_2`, `ld_mh_01`); trong đó hai câu lấy từ lượt kiểm điều kiện (`ds_mh_02`, `cf_T3_2`) đều đúng. Qwen: 4 câu, đúng cả 4.
- **Không tình huống trả lời được nào bị chặn thêm**, ở cả hai bộ và cả hai mô hình.
- **Từ chối đúng:** bộ kiểm mới thêm 4, mất 2 (`d57~M`, `k296~M`). Tập kiểm thử thêm 1 (`ds_in_08`), mất 3 (`dn_in_03`, `dn_in_06`, `tm_in_06`). Ở `dn_in_03`, B4 vốn từ chối sai lý do: nó đòi điều luật về chế tài, còn cái thiếu là thời điểm thành công chức. Qwen thêm 1 (`ld_in_07`), mất 1 (`tm_in_06`).
- **Từ chối nhầm còn lại:** một ở tập kiểm thử (`dn_mh_04`, Gemini), năm ở bộ kiểm mới; ở đó ít nhất hai nguồn cùng báo thiếu, có trường hợp vì điều luật cần thiết không được tìm ra (`x211`).
- **Bỏ lý do xung đột luật** gỡ hai lần từ chối nhầm ở bộ kiểm mới (`x22`, `x313`), cả hai trả lời đúng.
- **Cái giá:** trên Gemini, số câu trả lời sai tăng từ 14 lên 18 (hai câu mở lại bị sai, hai tình huống thiếu dữ kiện nay được trả lời); Qwen giữ 13.
- **Chỗ chưa giải quyết:** 10/33 bản khuyết ở bộ kiểm mới không cách nào bắt được, phần lớn thiếu một mốc ngày.

## 5. Giới hạn

- Phép so chính đã chốt là bản hỏi một lần, và bản này **không đạt** (từ chối đúng 20, ít hơn 21 của B4). Bản hỏi ba lần là biến thể phụ đã chốt sẵn; việc đi tiếp với nó được khai trước khi mở tập kiểm thử.
- Tập kiểm thử không mù: kết quả ở 18 tình huống đã biết từ buổi sáng, và đây là cổng thứ hai được tính trên tập này trong ngày.
- Bộ kiểm mới do trợ lý viết, chưa có người học Luật duyệt.
- Chưa thử trên gpt-oss. Bản đầu của cổng (buổi sáng) không có lợi trên mô hình này vì câu trả lời của nó hay sai.
- Hai câu lấy từ lượt kiểm của Gemini chấm bằng giám khảo hiện hành, các câu khác của Gemini bằng giám khảo cũ.

## 6. Việc tiếp theo

1. Đã xong: đưa vào khoá luận, không thay số nào của B4. Còn chờ tác giả quyết giữ hay bỏ câu về 86 tình huống (HANDOFF 0-I câu Q).
2. Không chỉnh thêm trên tập kiểm thử. Muốn khẳng định thì cần tình huống mới có người học Luật duyệt; 32 tình huống của Kế hoạch 8 đã có `b4_xn` trong thiết kế.

## 7. Chạy lại

Mã thử và dữ liệu ở `results/v2-thu-huong/cong_b4/` (không trong git): `doc_v.py` đọc bộ kiểm mới, `phat_lai.py` phát lại 86 bản qua `b4_xn` từ cache (86/86 trùng), `tong_ket.py` tính bảng cuối. Chi phí: khoảng 1.450 lượt Gemini miễn phí; 46 lượt Qwen qua DeepInfra (ước dưới 0,1 USD, khoá không xem được số dư); chấm 3 câu bằng DeepSeek.
