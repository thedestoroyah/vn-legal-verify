# Cổng "hai nguồn" cho B4: bớt từ chối nhầm, giữ từ chối đúng (30/12/2026)

> **Trạng thái (04:25):** xong trên Gemini. Có trong mã dưới tên cấu hình `b4_xn` (thay cổng thử buổi sáng, `2026-12-30-cong-xac-nhan-ket-qua.md`); **B4 không đổi**. Chưa vào khoá luận. Bản chốt trước: `results/v2-thu-huong/CHOT_TRUOC_CONG_HAI_NGUON.md` (commit `62f7673`, bổ sung `8ea1010` trước khi mở tập kiểm thử).

## 1. Kết luận ngắn

Trên Gemini, gộp một bộ kiểm mới và tập kiểm thử (208 quyết định): từ chối nhầm giảm từ **20 xuống 6/142**, từ chối đúng **giữ nguyên 45/66**, quyết định đúng tăng từ 167 lên 181 (+0,067 [+0,019; +0,119], 17/5 cụm, p = 0,017). Tốn thêm khoảng 1,4 lượt gọi mỗi tình huống (13,3 lên 14,7).

Con số p này **tính thêm, chưa hiệu chỉnh**, và phần tập kiểm thử không mù (mục 5). Xét riêng từng bộ thì chưa bộ nào có ý nghĩa thống kê. Trên riêng tập kiểm thử, từ chối đúng giảm nhẹ, 24 xuống 22/33.

## 2. Quy tắc

Không lần từ chối nào được dựa vào một nguồn duy nhất:

1. Sau khi B4 trả lời xong, một **phản biện độc lập** đọc đủ đoạn trích của cả ba tác nhân, không thấy tranh luận.
2. Không ai nghi ngờ thì trả lời. Bản tổng hợp tự từ chối và phản biện độc lập cũng báo thiếu thì từ chối.
3. Các trường hợp còn lại hỏi **lượt kiểm điều kiện**: tự giải tình huống, đối chiếu từng điều kiện của luật với dữ kiện rồi mới kết luận. Hỏi tối đa ba lần; một lần báo thiếu là từ chối.
4. Bản tổng hợp tự từ chối mà không lượt nào đồng ý thì dùng câu trả lời của lượt kiểm điều kiện.

Xung đột luật chung – luật chuyên ngành không còn là lý do từ chối. Khác cổng buổi sáng ở hai chỗ: cả những lần B4 **tự** từ chối cũng phải có nguồn thứ hai, và phản biện độc lập có thể phát hiện thiếu dữ kiện mà tranh luận bỏ sót.

## 3. Kết quả, Gemini

| Bộ | Cổng | Từ chối đúng | Từ chối nhầm | Quyết định đúng | Xử lý đúng |
|---|---|---|---|---|---|
| Bộ kiểm mới (86) | B4 | 21/33 | 10/53 | 64 | – |
| | Cổng buổi sáng | 19/33 | 5/53 | 67 | – |
| | Hai nguồn, hỏi một lần | 20/33 | 5/53 | 68 | – |
| | **Hai nguồn, hỏi tối đa ba lần** | **23/33** | **5/53** | **71** | – |
| Tập kiểm thử (122) | B4 | 24/33 | 10/89 | 103 | 98 |
| | Cổng buổi sáng | 22/33 | 3/89 | 108 | 101 |
| | **Hai nguồn, hỏi tối đa ba lần** | **22/33** | **1/89** | **110** | **101–103** |
| Gộp (208) | B4 | 45/66 | 20/142 | 167 | |
| | **Hai nguồn, hỏi tối đa ba lần** | **45/66** | **6/142** | **181** | |

- Bộ kiểm mới, với B4: +0,081 [0,000; +0,172], 7/2 cụm, p = 0,180. Tập kiểm thử, với B4: quyết định +0,057 [0,000; +0,117], 10/3, p = 0,092; xử lý đúng +0,025 đến +0,041, p = 0,51 đến 0,23.
- **Bộ kiểm mới:** 53 tình huống trả lời được mà B4 của Gemini chưa từng chạy, và 33 bản xoá lặng lẽ đúng một dữ kiện quyết định. Độ khó gần với tập kiểm thử: B4 từ chối đúng 64% và nhầm 19% (tập kiểm thử 73% và 11%).

## 4. Đọc từng câu

- **Câu mở lại có đúng không:** bộ kiểm mới 5/5 khớp đáp án. Tập kiểm thử có 9 câu: 7 câu đã chấm thì 5 đúng, 2 sai; 2 câu lấy từ lượt kiểm (`ds_mh_02`, `cf_T3_2`) chưa chấm, đọc tay thì khớp kết luận của đáp án. Vì vậy xử lý đúng nhiều khả năng là 103.
- **Không tình huống trả lời được nào bị chặn thêm** ở cả hai bộ.
- **Từ chối đúng:** bộ kiểm mới thêm 4, mất 2 (`d57~M`, `k296~M`). Tập kiểm thử thêm 1 (`ds_in_08`), mất 3 (`dn_in_03`, `dn_in_06`, `tm_in_06`). Ở `dn_in_03`, B4 vốn từ chối sai lý do: nó đòi điều luật về chế tài, còn cái thiếu là thời điểm thành công chức.
- **Từ chối nhầm còn lại:** một ở tập kiểm thử (`dn_mh_04`), năm ở bộ kiểm mới; mọi nguồn đều cùng báo thiếu, có trường hợp vì điều luật cần thiết không được tìm ra (`x211`).
- **Bỏ lý do xung đột luật** gỡ hai lần từ chối nhầm ở bộ kiểm mới (`x22`, `x313`), cả hai trả lời đúng.
- **Chỗ chưa giải quyết:** 10/33 bản khuyết ở bộ kiểm mới không cách nào bắt được, phần lớn thiếu một mốc ngày.

## 5. Giới hạn

- Phép so chính đã chốt là bản hỏi một lần, và bản này **không đạt** (từ chối đúng 20, ít hơn 21 của B4). Bản hỏi ba lần là biến thể phụ đã chốt sẵn; việc đi tiếp với nó được khai trước khi mở tập kiểm thử.
- Tập kiểm thử không mù: kết quả ở 18 tình huống đã biết từ buổi sáng, và đây là cổng thứ hai được tính trên tập này trong ngày.
- Bộ kiểm mới do trợ lý viết, chưa có người học Luật duyệt.
- Mới thử trên Gemini.

## 6. Việc tiếp theo

1. Chấm hai câu còn lại của Gemini bằng DeepSeek (2 lượt).
2. Thử trên Qwen, mô hình thứ hai của khoá luận: tối đa 69 lượt qua DeepInfra, ước khoảng 0,12 USD, và chấm vài câu được mở lại. Cả hai chờ tác giả đồng ý chi.
3. Không chỉnh thêm trên tập kiểm thử. Muốn khẳng định thì cần tình huống mới có người học Luật duyệt.

## 7. Chạy lại

Mã thử và dữ liệu ở `results/v2-thu-huong/cong_b4/` (không trong git): `doc_v.py` đọc bộ kiểm mới, `phat_lai.py` phát lại 86 bản qua `b4_xn` từ cache (86/86 trùng). Chi phí: 0 đồng, khoảng 1.450 lượt Gemini miễn phí.
