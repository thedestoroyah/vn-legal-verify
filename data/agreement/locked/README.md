# Đo độ khớp giám khảo với người trên tập kiểm thử (đã chấm 28/12/2026)

## Lần 1: tác giả chấm, có dùng công cụ hỗ trợ (số đang có trong khoá luận)

**Kết quả:** khớp 22/30 (0,733), κ = 0,368. Giám khảo đúng, người sai: 5 câu (stt 7, 8, 14, 26, 27); người đúng, giám khảo sai: 3 câu (15, 22, 30). Ở stt 26, câu trả lời trích đến cấp Điểm nên phiếu ghi "không có trong kho" dù Điều có thật.

- Phiếu của lần này đã xoá theo ý tác giả (28/12); nhãn còn ở cột `human_correct` của `answers.csv`.

## Lần 2: tác giả tự chấm lại, không dùng công cụ (28/12/2026, chưa đưa vào khoá luận)

**Kết quả:** khớp với giám khảo 20/30 (0,667), κ = 0,211; khớp với lần 1 24/30 (κ = 0,55). Người sai, giám khảo đúng: stt 3, 7, 14, 19, 27, 29; người đúng, giám khảo sai: 15, 20, 22, 30. Nhãn ở `grading_sheet_round2.csv`, giữ nguyên như tác giả chấm, không chép sang `answers.csv`.

Tác giả chấm theo kiến thức của mình và không chắc đúng sai. Đối chiếu với `acceptable_conclusion` thì nhãn ở stt 3, 19, 20 không theo hướng dẫn chấm (3 và 19 trùng kết luận và Điều nhưng ghi sai; 20 thiếu tiền cấp dưỡng nhưng ghi đúng). Số này vì vậy phản ánh cả hạn chế của người chấm, không chỉ của giám khảo. Không sửa nhãn sau khi đã so. Nếu nộp, khoá luận phải nêu cả hai lần chấm.

## Lần 3: người học Luật chấm, không dùng công cụ (chưa có kết quả)

Chốt ngày 28/12/2026, trước khi có người chấm:

- **Phiếu gửi đi:** `docs/phieu_hoi_luat/phieu_cham_tap_kiem_thu.docx`, dựng bằng `make_phieu_cham.py` cùng thư mục. Phần A là đúng 30 câu ở `grading_sheet.csv`. Phần B là 50 mệnh đề của tập kiểm thử (`claims.csv`, lệnh export ở dưới, hạt giống 2026), còn 47 sau khi gộp câu trùng; câu trùng nhận cùng một nhãn.
- **Khác phiếu cũ:** mã trích đến cấp Điểm vẫn dẫn tới nguyên văn Điều; Phần B xếp theo mã tình huống, vì thứ tự trong `claims.csv` làm lộ nhãn (nhãn không đủ căn cứ nằm liền ở đầu). Mẫu mệnh đề ngày 17/11 mắc lỗi này.
- **Cách dùng kết quả:** cao hay thấp đều đưa vào Bảng 5.4 làm số chính, thay hai mẫu ngày 17/11 (chấm có công cụ, file có sẵn nhãn giám khảo). Khoá luận không nêu hai lần tác giả chấm (22/30 và 20/30) nữa; tác giả quyết định ngày 01/01/2027, khi chưa có kết quả của người học Luật, thay quy ước cũ là vẫn nêu cả hai. Trước khi phiếu về, bài giữ 22/30 vì đó là số duy nhất đo trên tập kiểm thử.
- **Không gửi cho người chấm:** `answers.csv`, `claims.csv` (có nhãn giám khảo).

## File và cách làm

- `grading_sheet.csv`: 30 câu trả lời để chấm mù, không có tên cấu hình và nhãn giám khảo. **Chỉ mở file này khi chấm.** Điền cột `human_correct`: `true` khi kết luận phù hợp `acceptable_conclusion` và lập luận dựa đúng các Điều, không phạt khác biệt cách diễn đạt; ngược lại `false`. Không chắc thì vẫn chọn và ghi lý do ở `ghi_chu`.
- `answers.csv`: cùng 30 câu, cùng thứ tự, có nhãn giám khảo. Không mở trước khi chấm xong.
- Cách rút: `legal_verify.agreement export --tag locked-v1 --configs b0,b1,b1plus,b2,b3,b4`, hạt giống 2026, giống mẫu trên tập phát triển (Bảng 5.4).
- Chấm xong: chép cột `human_correct` sang `answers.csv` theo `stt`, chạy `legal_verify.agreement report --file data/agreement/locked/answers.csv`.
