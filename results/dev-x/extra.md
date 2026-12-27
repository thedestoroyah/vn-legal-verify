# So sánh bổ sung (Kế hoạch 4): dev-v3 + dev-x

Chỉ số ok trên ca trả lời được; Holm trên 2 phép thử, α = 0,05; thăm dò, chạy sau khi đã thấy kết quả tập kiểm thử.

| Mã | A vs B | n | Cụm | A | B | A − B [CI 95%] | Cụm A/B | p | p Holm | Đạt |
|---|---|---|---|---|---|---|---|---|---|---|
| X1 | b2 vs b1_wide | 21 | 21 | 0.952 | 1.000 | -0.048 [-0.143, 0.000] | 0/1 | 1.0000 | 1.0000 | không |
| X2 | b1_wide vs b1 | 21 | 21 | 1.000 | 0.571 | +0.429 [0.238, 0.620] | 9/0 | 0.0039 | 0.0078 | có |
