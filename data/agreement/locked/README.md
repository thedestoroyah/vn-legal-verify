# Đo độ khớp giám khảo với người trên tập kiểm thử (đã chấm 28/12/2026)

**Cách chấm thực tế:** tác giả chấm, có dùng công cụ hỗ trợ.

**Kết quả:** khớp 22/30 (0,733), κ = 0,368. Giám khảo đúng, người sai: 5 câu (stt 7, 8, 14, 26, 27); người đúng, giám khảo sai: 3 câu (15, 22, 30). Ở stt 26, câu trả lời trích đến cấp Điểm nên phiếu ghi "không có trong kho" dù Điều có thật.

- `cham_mu_da_cham.csv`: phiếu đã chấm, có ghi chú từng câu; cột `human_correct` đã chép sang `answers.csv`.

- `cham_mu.csv`: 30 câu trả lời để chấm mù, không có tên cấu hình và nhãn giám khảo. **Chỉ mở file này khi chấm.** Điền cột `human_correct`: `true` khi kết luận phù hợp `acceptable_conclusion` và lập luận dựa đúng các Điều, không phạt khác biệt cách diễn đạt; ngược lại `false`. Không chắc thì vẫn chọn và ghi lý do ở `ghi_chu`.
- `answers.csv`: cùng 30 câu, cùng thứ tự, có nhãn giám khảo. Không mở trước khi chấm xong.
- Cách rút: `legal_verify.agreement export --tag locked-v1 --configs b0,b1,b1plus,b2,b3,b4`, hạt giống 2026, giống mẫu trên tập phát triển (Bảng 5.4).
- Chấm xong: chép cột `human_correct` sang `answers.csv` theo `stt`, chạy `legal_verify.agreement report --file data/agreement/locked/answers.csv`.
