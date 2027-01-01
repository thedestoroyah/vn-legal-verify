# Bản chép từ vn-legal-qa

Phần mã và dữ liệu của dự án công nghệ thông tin `vn-legal-qa` (Phạm Huỳnh Quốc Đạt, Hoàng Sinh Hùng, 2026) mà khoá luận dùng lại, để repo này chạy độc lập.

- Nguồn: <https://github.com/TheDestoroyah/vn-legal-qa>, commit `333efff321ff4d4cf96279cf53c18d9f8baa916` (lịch sử repo nguồn đã viết lại ngày 01/01/2027, mã cũ là `1ee8d55`). Chép nguyên văn, giữ cấu trúc thư mục. **Không sửa** file ở đây; phần mới của khoá luận nằm trong `legal_verify/`.
- `src/`, `eval/metrics.py`: gọi LLM có cache, tách Điều, truy xuất BM25 + BGE-M3 + reranker, độ đo truy xuất.
- `data/processed/chunks.jsonl`, `data/raw/laws.json`: kho luật cấp Khoản và hiệu lực văn bản.
- `eval/test_cases.json`: nguồn câu Zalo cho `legal_verify.seeds`.
- `docs/`: bộ dựng docx và script xuất PDF mà `docs/thesis/build_docx.py` dùng.

`chroma_db/` (chỉ mục dense, 117 MB) không nằm trong git. Thiếu thì giải nén `chroma_db.zip` nộp kèm dự án vào thư mục này, hoặc nạp lại (khoảng 2 giờ trên CPU), chạy tại đây:

```bash
../../.venv/bin/python -m src.ingestion.index --variant clause_header --rebuild
```
