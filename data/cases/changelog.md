# Nhật ký thay đổi tập khoá

Ghi mọi thay đổi với tập `locked` sau khi đóng băng: sửa nhãn (kèm lý do) hoặc thêm case. Không sửa câu hỏi, dữ kiện của case đã khoá.

## 06/11/2026: mở rộng bộ test từ 102 lên 150 case, đóng băng lại

- Lý do: tăng cỡ mẫu cho nhóm xung đột và thiếu căn cứ để kiểm định được H về từ chối và xung đột luật (tác giả quyết 06/11). Tỉ lệ nhóm mới 30/40/40/40.
- Cách soạn: case cha và cặp Điều rút bằng seed 2026 như quy trình cũ; nháp do subagent soạn ở ngữ cảnh riêng, bị cấm đọc kết quả chạy, prompt và mã pipeline; AI rà soát, tác giả duyệt từng đợt, người học Luật kiểm và đồng ý cả 48 case (tác giả báo 06/11).
- Đóng băng lần đầu (82 case, commit d64a5de) được làm trước khi tác giả xem kết quả B2–B4 trên dev; 82 case đó không đổi nội dung hay nhãn.
- Thêm 40 case vào tập khoá: cf_D2_2, cf_D3_1, cf_D3_2, cf_D6_1, cf_D6_2, cf_L1_2, cf_L2_2, cf_L3_2, cf_L4_2, cf_L5_1, cf_L7_1, cf_T1_2, cf_T2_3, cf_T3_2, cf_T4_2, cf_T7_1, cf_T8_1, dn_in_06, dn_in_07, dn_in_08, dn_in_09, dn_in_10, dn_mh_08, dn_mh_09, dn_mh_10, ds_in_08, ds_in_09, ds_mh_10, ld_in_07, ld_in_08, ld_in_09, ld_in_10, ld_mh_08, ld_mh_09, tm_in_06, tm_in_07, tm_in_08, tm_in_09, tm_mh_08, tm_mh_10.
- Thêm 8 case vào tập dev (20 lên 28): 3 case con theo case cha dev (ds_in_10, ld_in_06, tm_in_10) và 5 case rút phân tầng (assign_split, n_dev=28, seed 2026).
- Đóng băng lại bằng `cases freeze --force` (122 case khoá).
