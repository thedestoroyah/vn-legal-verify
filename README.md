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
