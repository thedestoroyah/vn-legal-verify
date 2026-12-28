# Kế hoạch 7: b4_v2 so với b4

Chỉ số ok trên mọi tình huống; Holm trên 1 phép thử, α = 0,05; biên không kém 0.10 (cận dưới CI 95%).

| Mô hình | n | Cụm | b4_v2 | b4 | Chênh [CI 95%] | Cụm v2/B4 | p | p Holm | Đọc |
|---|---|---|---|---|---|---|---|---|---|
| Qwen | 122 | 77 | 0.779 | 0.861 | -0.082 [-0.156, -0.008] | 6/15 | 0.0784 | 0.0784 | chưa đủ để kết luận |

| Mô hình | Cấu hình | Xử lý đúng | Từ chối đúng | Từ chối nhầm |
|---|---|---|---|---|
| Qwen | b4_v2 | 95/122 | 16/33 | 2/89 |
| Qwen | b4 | 105/122 | 22/33 | 4/89 |

| Mô hình | Cấu hình | single_hop | multi_hop | conflict | insufficient |
|---|---|---|---|---|---|
| Qwen | b4_v2 | 0.917 | 0.875 | 0.879 | 0.485 |
| Qwen | b4 | 1.000 | 0.906 | 0.909 | 0.667 |
