# vn-legal-verify

Khoá luận tốt nghiệp (Khoa CNTT, Đại học Tôn Đức Thắng, mã đề tài LV047): khung tự kiểm chứng đa tác nhân nhằm giảm hallucination của LLM trong suy luận văn bản quy phạm pháp luật Việt Nam.

README đầy đủ sẽ viết khi hoàn thành dự án.

## Thư mục

- `legal_verify/`: mã nguồn (bộ test, pipeline, chấm điểm)
- `tests/`: test
- `data/cases/`: bộ tình huống kiểm thử
- `docs/`: thiết kế, kế hoạch, báo cáo cho Khoa, tư liệu
- `archive/`: demo và pilot cũ, chỉ để tham khảo

## Chạy test

```fish
cp .env.example .env    # điền LLM_API_KEY, JUDGE_API_KEY
set -x PY "/home/thedestoroyah/0. Ton_Duc_Thang_University/HK7/IT_Project/vn-legal-qa/.venv/bin/python"
$PY -m pytest
```

## Chạy thực nghiệm

Cấu hình: `b0`, `b1`, `b1plus`, `b2`, `b3`, `b4`, `b4_no_debate`, `b4_no_verify`, `b4_no_hierarchy`, `b4_no_gate`.

```fish
$PY -m legal_verify.run --config b4 --split dev --tag <tag> --tau 0       # τ chốt 17/11 trên dev-v3; đổi prompt, mã pipeline, --k hoặc --tau thì dùng --tag mới
$PY -m legal_verify.score --split dev --tag <tag> --configs b0,b1,b1plus,b2,b3,b4
$PY -m legal_verify.tau derive --tag <tag> --config b4 --taus 0,0.5,0.6,0.7,0.8,0.9,1
$PY -m legal_verify.tau report --tag <tag> --config b4
$PY -m legal_verify.agreement export --tag <tag> --configs b0,b1,b1plus,b2,b3,b4 --out data/agreement
$PY -m legal_verify.agreement report --file data/agreement/claims.csv
$PY -m legal_verify.analysis --split dev --tag <tag>    # bảng, kiểm định H1–H4, biểu đồ → results/<tag>/analysis/
```
