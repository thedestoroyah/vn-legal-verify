# Kế hoạch 7: b4_v2 so với b4

Chỉ số ok trên mọi tình huống; Holm trên 1 phép thử, α = 0,05; biên không kém 0.10 (cận dưới CI 95%).

| Mô hình | n | Cụm | b4_v2 | b4 | Chênh [CI 95%] | Cụm v2/B4 | p | p Holm | Đọc |
|---|---|---|---|---|---|---|---|---|---|
| Hội đồng | 122 | 77 | 0.779 | 0.803 | -0.025 [-0.086, 0.039] | 6/9 | 0.6072 | 0.6072 | không kém quá biên |

| Mô hình | Cấu hình | Xử lý đúng | Từ chối đúng | Từ chối nhầm |
|---|---|---|---|---|
| Hội đồng | b4_v2p | 95/122 | 22/33 | 4/89 |
| Hội đồng | b4 | 98/122 | 24/33 | 10/89 |

| Mô hình | Cấu hình | single_hop | multi_hop | conflict | insufficient |
|---|---|---|---|---|---|
| Hội đồng | b4_v2p | 0.917 | 0.688 | 0.879 | 0.667 |
| Hội đồng | b4 | 1.000 | 0.719 | 0.818 | 0.727 |
