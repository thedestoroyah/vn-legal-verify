# Đo độ khớp giám khảo với người trên tập kiểm thử (chưa chấm)

- `cham_mu.csv`: 30 câu trả lời để chấm mù, không có tên cấu hình và nhãn giám khảo. **Chỉ mở file này khi chấm.** Điền cột `human_correct`: `true` khi kết luận phù hợp `acceptable_conclusion` và lập luận dựa đúng các Điều, không phạt khác biệt cách diễn đạt; ngược lại `false`. Không chắc thì vẫn chọn và ghi lý do ở `ghi_chu`.
- `answers.csv`: cùng 30 câu, cùng thứ tự, có nhãn giám khảo. Không mở trước khi chấm xong.
- Cách rút: `legal_verify.agreement export --tag locked-v1 --configs b0,b1,b1plus,b2,b3,b4`, hạt giống 2026, giống mẫu trên tập phát triển (Bảng 5.4).
- Chấm xong: chép cột `human_correct` sang `answers.csv` theo `stt`, chạy `legal_verify.agreement report --file data/agreement/locked/answers.csv`.
