# vn-legal-verify

Kiểm chứng suy luận pháp lý tiếng Việt (đồ án tốt nghiệp): benchmark, cấu hình tác tử và bộ chấm lỗi trích dẫn/suy luận.

## Quan hệ với vn-legal-qa

Dự án dùng lại `vn-legal-qa` (DACNTT, tác giả Hùng) như thư viện qua `sys.path` (xem `legal_verify/qa_bridge.py`),
không sửa mã của nó. Đường dẫn mặc định `../../IT_Project/vn-legal-qa`, đổi bằng biến `VN_LEGAL_QA_DIR`.

## Cài đặt và chạy

```fish
cp .env.example .env    # điền LLM_API_KEY, JUDGE_API_KEY
set -x PY "/home/thedestoroyah/0. Ton_Duc_Thang_University/HK7/IT_Project/vn-legal-qa/.venv/bin/python"
$PY -m pytest
```

## Chạy thử

Chạy thử đầu-cuối trên 3 case mẫu `data/cases/examples.jsonl` (chỉ để smoke test, không đưa vào `cases.jsonl`). Từ thư mục gốc dự án:

```fish
cp .env.example .env    # rồi điền LLM_API_KEY (Gemini) và JUDGE_API_KEY (DeepSeek)
$PY -m legal_verify.cases validate --file data/cases/examples.jsonl
for cfg in b0 b1 b1plus
    $PY -m legal_verify.run --config $cfg --split dev --cases data/cases/examples.jsonl --tag examples
end
$PY -m legal_verify.score --split dev --cases data/cases/examples.jsonl --tag examples
```

Kết quả nằm ở `results/examples/`: mỗi cấu hình có `answers.jsonl` (3 dòng), bảng tổng hợp ở `results/examples/summary.md`.
