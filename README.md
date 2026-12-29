# vn-legal-verify

Khoá luận tốt nghiệp (Khoa CNTT, Đại học Tôn Đức Thắng, mã đề tài LV047): khung tự kiểm chứng đa tác nhân nhằm giảm hallucination của LLM trong suy luận văn bản quy phạm pháp luật Việt Nam.

Tính lại từng bảng, hình của khoá luận từ kết quả đã lưu (không cần khoá API): `docs/nop_bai/readme.txt`, mục 3. Gói nộp dựng bằng `docs/nop_bai/dong_goi.py`.

## Thư mục

- `legal_verify/`: mã nguồn (bộ test, pipeline, chấm điểm)
- `tests/`: test
- `data/cases/`: bộ tình huống kiểm thử
- `data/duoi_luat/`: 8 nghị định, thông tư đã tách, chưa dùng trong thực nghiệm nào (Kế hoạch 8, đề xuất)
- `docs/`: khoá luận (`docs/thesis/`), thiết kế, kế hoạch, báo cáo cho Khoa, tư liệu; trạng thái hiện hành ở `docs/HANDOFF.md`
- `archive/`: demo và pilot cũ, chỉ để tham khảo
- `vendor/vn-legal-qa/`: phần mã và kho luật của dự án công nghệ thông tin mà khoá luận dùng lại, chép nguyên văn (xem README trong đó)

## Cài đặt

```fish
uv venv --python 3.14 .venv
uv pip install torch==2.14.1 --index-url https://download.pytorch.org/whl/cpu    # bản mặc định kéo theo CUDA nặng vài GB
uv pip install -r requirements.txt
cp .env.example .env    # điền LLM_API_KEY, JUDGE_API_KEY
```

Chạy pipeline cần thêm chỉ mục `vendor/vn-legal-qa/chroma_db/` (không có trong git, cách lấy ở `vendor/vn-legal-qa/README.md`).

## Chạy test

```fish
set -x PY .venv/bin/python
$PY -m pytest
```

## Chạy thực nghiệm

Cấu hình: `b0`, `b1`, `b1plus`, `b2`, `b3`, `b4`, `b4_no_debate`, `b4_no_verify`, `b4_no_hierarchy`, `b4_no_gate`. Ngoài 10 cấu hình đăng ký trước còn `b1_wide` (Kế hoạch 4, mục cuối), `b4_v2` và `b4_v2x` (Kế hoạch 7), `b4_xn` (B4 với cổng "hai nguồn": mọi lần từ chối phải có một lượt kiểm ngoài tranh luận đồng ý).

```fish
$PY -m legal_verify.run --config b4 --split dev --tag <tag> --tau 0       # τ chốt 17/11 trên dev-v3; đổi prompt, mã pipeline, --k hoặc --tau thì dùng --tag mới
$PY -m legal_verify.score --split dev --tag <tag> --configs b0,b1,b1plus,b2,b3,b4
$PY -m legal_verify.tau derive --tag <tag> --config b4 --taus 0,0.5,0.6,0.7,0.8,0.9,1
$PY -m legal_verify.tau report --tag <tag> --config b4
$PY -m legal_verify.agreement export --tag <tag> --configs b0,b1,b1plus,b2,b3,b4 --out data/agreement
$PY -m legal_verify.agreement report --file data/agreement/claims.csv
$PY -m legal_verify.analysis --split dev --tag <tag>    # bảng, kiểm định H1–H4, biểu đồ → results/<tag>/analysis/
```

Kho luật mặc định là 5 văn bản trong `vendor/`. Đặt `LEGAL_CORPUS=data/duoi_luat/kho` cho mọi lệnh `run`, `score`, `cases` để dùng kho có thêm 8 nghị định, thông tư (dựng một lần bằng `data/duoi_luat/dung_kho.py`, khoảng 30 phút CPU). Mỗi câu trả lời ghi mã kho vào `trace["corpus"]`.

## Chạy tập khoá (một lần)

Điều kiện: `LLM_API_KEY` là khoá của project Gemini **đã bật thanh toán** (không dùng free tier); DeepSeek đủ tiền; chạy chấm ngoài giờ cao điểm DeepSeek (08–11 và 13–17 giờ Việt Nam, thứ Hai–Sáu).

0. Kiểm tra trước: `PYTHONPATH=. $PY -m legal_verify.preflight` (mã thoát 0 mới chạy; `--offline` bỏ các mục gọi mạng). Kiểm cây mã, freeze, `.env`, khoá Gemini gọi được, phiên bản giám khảo, số dư DeepSeek, và in ước tính chi phí. Riêng việc khoá thuộc project đã bật thanh toán thì phải kiểm tay.
1. Cây mã sạch: `git status --porcelain legal_verify` không in gì (`git_sha` trong trace không ghi thay đổi chưa commit).
2. Chạy **tuần tự**, đúng thứ tự dưới, không chạy song song hai cấu hình: B3 dùng lại bản nháp của B1, các ablation dùng lại tranh luận của B4 qua cache; chạy song song thì hai tiến trình cùng gọi Gemini và chênh lệch ablation lẫn nhiễu lấy mẫu.

   ```bash
   for c in b0 b1 b1plus b2 b3 b4 b4_no_debate b4_no_verify b4_no_hierarchy b4_no_gate; do
     PYTHONPATH=. $PY -m legal_verify.run --config $c --split locked --allow-locked --tau 0 --tag locked-v1 || break
   done
   ```
   Mã thoát 3 (hết quota, lỗi API): chạy lại đúng lệnh in ra, câu đã xong được bỏ qua.
3. Trước khi chấm, kiểm:
   - câu hỏng JSON: `grep -c '"error": "invalid_json"' results/locked-v1/*/answers.jsonl`; có thì xoá các dòng đó và chạy lại cùng tag (phần còn lại phát lại từ cache). Chỉ chạy lại một lần: nếu vẫn lỗi thì thường là Gemini trả nội dung rỗng do bộ lọc (`finish_reason` dạng `content_filter: RECITATION`), lặp lại ở temperature 0; giữ dòng đó (bộ chấm tính là đã trả lời, nhãn OTHER) và khai nguyên nhân, không sửa prompt của riêng cấu hình đó. `locked-v1`: B0 bị 2/122 câu;
   - các ablation dùng chung tranh luận với B4 ở mọi case (in `0` là đúng):
     ```bash
     $PY -c "import json;L=lambda c:{(r:=json.loads(l))['case_id']:r['trace'].get('debate') for l in open(f'results/locked-v1/{c}/answers.jsonl')};b=L('b4');print(sum(L(c).get(i)!=d for c in ('b4_no_verify','b4_no_hierarchy','b4_no_gate') for i,d in b.items()))"
     ```
4. Chấm đủ 10 cấu hình (mặc định của `--configs` chỉ là B0–B1+): `PYTHONPATH=. $PY -m legal_verify.score --split locked --tag locked-v1 --configs b0,b1,b1plus,b2,b3,b4,b4_no_debate,b4_no_verify,b4_no_hierarchy,b4_no_gate`. Dừng giữa chừng thì chạy lại; câu giám khảo hỏng được chấm lại.
5. Phân tích: `PYTHONPATH=. $PY -m legal_verify.analysis --split locked --tag locked-v1` (cảnh báo nếu cấu hình nào chấm thiếu case).
6. Sao lưu `results/` và `.cache/` ra ngoài repo.

## Thực nghiệm bổ sung: tách tranh luận khỏi truy xuất (Kế hoạch 4)

`b1_wide`: RAG một lượt bằng prompt B1, đọc đúng tập đoạn trích gộp của ba tác nhân B2 (ba truy vấn trúng cache của B2). Chạy dưới tag riêng, không ghi vào `locked-v1`. Kế hoạch và quy tắc đọc kết quả: `docs/plans/2026-12-14-plan4-retrieval-vs-debate.md`.

```bash
PYTHONPATH=. $PY -m legal_verify.run --config b1_wide --split locked --allow-locked --tag locked-v1-x
PYTHONPATH=. $PY -m legal_verify.score --split locked --tag locked-v1-x --configs b1_wide      # ngoài giờ cao điểm DeepSeek, một tiến trình
PYTHONPATH=. $PY -m legal_verify.analysis.extra --split locked --main-tag locked-v1 --extra-tag locked-v1-x   # X1, X2 → results/locked-v1-x/extra.md
```

Kiểm sau khi chạy: `seen_articles` của `b1_wide` phải trùng của B2 cùng split ở mọi case.

## Các thực nghiệm bổ sung khác

| Kế hoạch | Nội dung | Tag kết quả |
|---|---|---|
| 5 | Lặp lại trên `gpt-oss-120b` | `locked-m2` |
| 6 | RAG một truy vấn k = 11; chấm lại bằng phiên bản giám khảo mới | `locked-v1-k11`, `locked-v1-j2` |
| 7 | Qwen4-35B và B4 v2 (rút gọn, 5 lượt gọi) | `locked-q4`, `locked-v1-j2`, `locked-v1-jo`, `locked-m2` |

Thiết kế, phép so chốt trước và cách đọc nằm trong file kế hoạch cùng số ở `docs/plans/`.
