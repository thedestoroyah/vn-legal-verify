# vn-legal-verify

Kiểm chứng suy luận pháp lý tiếng Việt (đồ án tốt nghiệp): benchmark, cấu hình tác tử và bộ chấm lỗi trích dẫn/suy luận.

## Quan hệ với vn-legal-qa

Dự án dùng lại `vn-legal-qa` (DACNTT, tác giả Hùng) như thư viện qua `sys.path` (xem `legal_verify/qa_bridge.py`),
không sửa mã của nó. Đường dẫn mặc định `../../IT_Project/vn-legal-qa`, đổi bằng biến `VN_LEGAL_QA_DIR`.

## Cài đặt và chạy

```fish
cp .env.example .env    # điền LLM_API_KEY, JUDGE_API_KEY
set -x PY ../../IT_Project/vn-legal-qa/.venv/bin/python
$PY -m pytest
```
