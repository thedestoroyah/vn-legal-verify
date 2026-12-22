# Kế hoạch 5: lặp lại trên mô hình sinh thứ hai

> **Tiến độ (22/12/2026 14:30):** Task 1–3 xong; Task 4 chạy và kiểm xong (`locked-m2` 122/122 × 4 cấu hình, 0 `invalid_json`, sao lưu `~/backups/locked-m2-2026-12-22/`), **còn chấm và `analysis.model2`** (chờ tác giả bảo chấm). Giám khảo: chấp nhận `73542ed2…` thay cho `bc19ba97…` (tác giả quyết 21/12; xem HANDOFF mục 0).
>
> **Trạng thái (21/12/2026):** tác giả duyệt, model `openai/gpt-oss-120b`, **nhà cung cấp DeepInfra** (`https://api.deepinfra.com/v1/openai`, đã nạp 5 USD) vì Groq không cho bật gói trả phí ("high demand" kéo dài). Lượt gọi thử: `content` là JSON sạch, phần suy luận ở trường riêng `reasoning_content`, phản hồi có `estimated_cost`. Task 1–2 xong; Task 3a bỏ (đã có gói trả phí). Mọi chỗ ghi Groq bên dưới đọc là DeepInfra, trừ phần nói về hạn mức Groq.

**Goal:** Trả lời câu hỏi "kết quả có phụ thuộc Gemini không" cho các kết luận chính: tranh luận hơn RAG (H1), phân vai tạo phần lớn mức tăng (X1, X2 của Kế hoạch 4), và khung từ chối ít hơn ở ca thiếu căn cứ. Chạy B1, `b1_wide`, B2, B4 trên 122 case tập kiểm thử bằng một mô hình sinh khác họ với cả Gemini (mô hình chính) lẫn DeepSeek (giám khảo).

**Bối cảnh:** HANDOFF mục 8, việc làm thêm số 4 (thứ tự 0 → 4 → 5 → 6 tác giả đồng ý 14/12); Chương 5 mục 5.10.4 và Chương 6 mục 6.2 ("một mô hình chính duy nhất"), mục 6.3 hướng 5. Đây là **thực nghiệm bổ sung**, ngoài Kế hoạch 3: không thay số của `locked-v1`, không đổi kết luận H1–H4 đã báo. File này chốt cấu hình, phép so sánh và cách đọc **trước khi chạy**.

## Thiết kế

**Mô hình (tác giả chọn, điểm 1 ở cuối).** Claude đề nghị `openai/gpt-oss-120b` qua Groq:
- Khác họ với Gemini và DeepSeek, nên giám khảo không chấm đầu ra của chính họ mình.
- Trọng số mở, nên người khác tải về chạy lại được, kể cả khi nhà cung cấp đổi phiên bản.
- Endpoint chuẩn OpenAI (`https://api.groq.com/openai/v1`), nên client hiện có dùng được, không sửa mã gọi model.
- Rẻ: theo tài liệu Groq (console.groq.com/docs/models, tra 21/12), 0,33 USD vào và 0,71 USD ra mỗi 1 triệu token ở gói Developer.
- Groq trả phần suy luận ở trường `reasoning` riêng, còn `content` chỉ chứa câu trả lời, nên không phải sửa bộ đọc JSON.
- Bất lợi: đây là mô hình suy luận (reasoning), khác kiểu với `gemini-3.1-flash-lite`. Token suy luận tính vào phần ra, và kết quả có thể tốt hơn chỉ vì mô hình mạnh hơn. Kế hoạch so các cấu hình với nhau trên cùng một mô hình, không so hai mô hình với nhau, nên điều này không làm hỏng phép so sánh.
- Phương án khác nếu Groq không thanh toán được: Qwen3-32B (Groq; chế độ suy nghĩ cần thêm tham số, phải sửa mã), hoặc cùng `gpt-oss-120b` qua nhà cung cấp khác chuẩn OpenAI. OpenRouter đã bị loại ngày 05/12 cho lần chạy Gemini vì điều khoản dữ liệu; với mô hình thứ hai, tác giả quyết lại.

**Giữ nguyên:** prompt, k = 5, bộ truy xuất, kho, τ = 0, temperature 0, file case (kiểm sha256), giám khảo `deepseek-flash@bc19ba97…`. Không truyền tham số riêng cho mô hình mới (`reasoning_effort` để mặc định của Groq) để mã pipeline giống hệt. **Không chỉnh prompt theo mô hình mới.** Tập phát triển chỉ dùng để kiểm lỗi cài đặt.

**Cấu hình và thứ tự chạy:** B2 → `b1_wide` → B4 → B1. B2 chạy trước để `b1_wide` (ba truy vấn) và B4 (phần tranh luận) dùng lại cache của B2 trên cùng mô hình, như ở `locked-v1`. Không chạy B0, B1+, B3 và các biến thể loại bỏ khối.

**Tag:** `dev-m2` (28 case), `locked-m2` (122 case). Không ghi vào `locked-v1` hay `locked-v1-x`.

**Cách chạy (không sửa `.env` của Gemini):** tác giả thêm vào `.env` bốn biến `M2_BASE_URL`, `M2_API_KEY`, `M2_MODEL`, `M2_MIN_INTERVAL`. Lệnh chạy nạp `.env` rồi ghi đè `LLM_*` bằng `M2_*` ngay trên dòng lệnh. Client ưu tiên biến shell hơn `.env`, và khoá cache gồm `base_url` và `model`, nên cache Gemini không bị đụng.

```
set -a; . ./.env; set +a
LLM_BASE_URL=$M2_BASE_URL LLM_API_KEY=$M2_API_KEY LLM_MODEL=$M2_MODEL LLM_MIN_INTERVAL=$M2_MIN_INTERVAL \
  PYTHONPATH=. $PY -m legal_verify.run --config b2 --split locked --allow-locked --tau 0 --tag locked-m2
```

**Phép so sánh (đăng ký trước cho kế hoạch này; Holm trên đúng 4 p, α = 0,05; cùng phương pháp Kế hoạch 3: `paired_compare`, bootstrap theo cụm 10.000 lần, seed 2026, kiểm định dấu trên cụm):**

| Mã | A với B | Chỉ số | Tập | Câu hỏi | Đối chiếu Gemini |
|---|---|---|---|---|---|
| M1 | B2 với B1 | `ok` | Trả lời được (89) | H1 có lặp lại không? | H1: +0,247 |
| M2 | B2 với `b1_wide` | `ok` | Trả lời được (89) | Vòng trao đổi có thêm gì ngoài phân vai? | X1: +0,045 |
| M3 | `b1_wide` với B1 | `ok` | Trả lời được (89) | Phân vai có giúp không? | X2: +0,202 |
| M4 | B4 với B2 | `answered` (thấp hơn là tốt) | Thiếu căn cứ (33) | Khung có từ chối nhiều hơn ở ca thiếu căn cứ không? | H4.a: −0,273 |

**Mô tả thêm (không kiểm định):** bảng đủ cột như Bảng 5.6 cho bốn cấu hình; `ok` theo bốn nhóm; FAR, FRR; số câu `invalid_json`; lượt gọi thật và lượt logic; số token nếu API trả về. Thêm bảng đặt cạnh nhau số liệu của hai mô hình trên cùng bốn cấu hình. Đây chỉ là mô tả, không kiểm định chênh lệch giữa hai mô hình.

**Cách đọc kết quả (chốt trước):**
- M1, M3: đạt và cùng chiều với Gemini thì kết luận tương ứng **lặp lại trên mô hình thứ hai**. Không đạt thì ghi là **chưa lặp lại được**, báo chênh lệch và CI, không viết rằng kết luận trên Gemini sai.
- M2: đọc như X1. Không đạt và chênh lệch < 0,05 thì không phát hiện đóng góp riêng của vòng trao đổi ở ca trả lời được. Đạt thì ghi rõ rằng **trên mô hình thứ hai, vòng trao đổi có đóng góp riêng**, tức kết luận X1 phụ thuộc mô hình.
- M4: đạt (B4 trả lời ít hơn B2) thì cơ chế từ chối của khung không chỉ có trên Gemini.
- Nếu hơn 5% số câu của một cấu hình vẫn `invalid_json` sau một lần chạy lại: dừng, báo tác giả, không sửa prompt hay bộ đọc rồi chạy lại.
- Kết quả nào cũng không đổi Kế hoạch 3, Kế hoạch 4 hay các bảng hiện có. Khoá luận thêm một mục ở Chương 5, sửa hạn chế "một mô hình chính" và hướng 5 ở Chương 6.

**Không làm:** không chạy lại hay chỉnh gì trên Gemini; không chấm tập phát triển (tiết kiệm khoảng 170 lượt chấm); không so trực tiếp hai mô hình bằng kiểm định.

**Chi phí và thời gian (ước lượng, chỉ biết chính xác sau khi chạy):**
- Mô hình sinh, tập kiểm thử: theo `locked-v1` khoảng 2.000 lượt thật (B2 khoảng 1.220, B4 khoảng 540 vì trùng cache tranh luận, B1 122, `b1_wide` 122), khoảng 2,7 triệu token vào và 0,45 triệu token ra, chưa tính token suy luận. Nếu mỗi lượt có thêm 500–1.500 token suy luận thì cả tập kiểm thử và tập phát triển tốn khoảng **2,3–4,1 USD**. **Gói miễn phí** của Groq cho model này giới hạn 10 lượt/phút, 100 lượt/ngày, 8K token/phút, 200K token/ngày (tài liệu Groq, tra 21/12). Với khoảng 2.460 lượt và hơn 3 triệu token, chạy hết phải mất khoảng 25 ngày, quá hạn nộp. Gói miễn phí chỉ đủ chạy thử khoảng 5 case mỗi ngày (một case qua bốn cấu hình tốn khoảng 16 lượt). Gói Developer cho 1K lượt/phút, 250K token/phút.
- Giám khảo: khoảng 1,5 lượt chấm mỗi câu × 4 × 122 ≈ 730 lượt, khoảng **2,8–4,5 USD** ở đơn giá 0,0039–0,0061 USD/lượt. Số dư DeepSeek ước khoảng 6 USD (chưa đọc lại sau `locked-v1-x`), nên có thể phải nạp thêm. `preflight` đọc số dư trước khi chấm.
- Thời gian: chạy sinh khoảng 1–3 giờ tuỳ giãn cách. Chấm khoảng 4 giờ (`locked-v1-x`: 176 lượt mất khoảng 1 giờ), chỉ chấm ngoài 08–11 và 13–17 giờ, thứ Hai–Sáu.

## Các bước

### Task 1: `preflight` nhận mô hình thứ hai (xong 21/12)

- [x] Test trong `tests/test_preflight.py`: mặc định vẫn đòi `gemini-3.1-flash-lite` và host Gemini (hành vi cũ); với `--model openai/gpt-oss-120b --host api.groq.com` thì nhận đúng model, host đó và báo lỗi nếu `LLM_MODEL` khác.
- [x] Chạy test, phải đỏ.
- [x] Thêm hai tham số `--model`, `--host` vào `preflight.py`, mặc định bằng hằng hiện có.
- [x] Chạy cả bộ test, phải xanh (hiện 358). Commit.

### Task 2: Phân tích M1–M4 (xong 21/12; chạy thử trên số Gemini ra đúng H1, X1, X2, H4.a)

- [x] Test `tests/test_analysis_model2.py` với dữ liệu giả: một phép so sánh A hơn B rõ; M4 dùng `answered` trên ca thiếu căn cứ; thiếu file thì trả mã 2.
- [x] Chạy test, phải đỏ.
- [x] Cài `legal_verify/analysis/model2.py` (CLI `python -m legal_verify.analysis.model2 --split locked --tag locked-m2 --ref-tags locked-v1,locked-v1-x`). Module dùng lại `load_rows`, `case_ok`, `answered`, `cluster_of`, `paired_compare`, `holm`, ghi `results/locked-m2/model2.md`: bảng M1–M4 và bảng mô tả đặt cạnh số Gemini.
- [x] Chạy cả bộ test. Commit.

### Task 3a: ~~Chạy thử 5 case bằng gói miễn phí~~ (bỏ 21/12: đã có gói trả phí ở DeepInfra)

- [ ] Lấy 5 case dev, mỗi nhóm ít nhất một case, ghi vào `results/smoke-m2/cases.jsonl`. Chạy bốn cấu hình với `--split dev --cases results/smoke-m2/cases.jsonl --tag smoke-m2`, `M2_MIN_INTERVAL=20`.
- [ ] Kiểm: JSON đọc được, nội dung không lẫn phần suy luận, `b1_wide` trùng tập Điều của B2, lượt gọi thật, token mỗi lượt (ước từ trace). Không chấm. Nếu hỏng thì dừng và báo tác giả trước khi trả tiền.

### Task 3: Tập phát triển (`dev-m2`), chỉ kiểm công cụ (xong 21/12 18:06: 28/28 × 4, 0 `invalid_json`, `b1_wide` trùng Điều B2 28/28, B4 trùng tranh luận B2 25/28, DeepInfra 0,07 USD)

- [x] Tác giả lấy khoá, thêm `M2_*` vào `.env` và báo Claude tên biến (không dán giá trị).
- [x] `preflight --model … --host …`; chạy bốn cấu hình theo thứ tự trên, chạy nền, ghi log ra `results/dev-m2-run.log`.
- [x] Kiểm: 28/28 câu mỗi cấu hình; số câu `invalid_json`; `seen_articles` của `b1_wide` trùng B2 `dev-m2` ở mọi case; `trace.debate` của B4 khớp B2 ở phần dùng chung; lượt gọi thật của `b1_wide` khoảng 1 mỗi case. Không chấm, không chỉnh prompt.
- [x] Báo tác giả số `invalid_json`, lượt gọi, chi phí thật trên console trước khi chạy tập kiểm thử.

### Task 4: Tập kiểm thử (`locked-m2`) (chạy 21/12 21:23 – 22/12 14:21; kiểm, sao lưu, chấm và phân tích xong 22/12)

- [x] `preflight`; chạy như Task 3 với `--split locked --allow-locked --tau 0 --tag locked-m2`. Xoá dòng `invalid_json` và chạy lại một lần (như README "Chạy tập khoá"), rồi kiểm như Task 3 (122/122). Sao lưu `results/locked-m2/` và `.cache/` vào `~/backups/locked-m2-<ngày>/`.
- [x] Chấm ngoài giờ cao điểm, **một tiến trình** (`ps -eo pid,args | grep "[l]egal_verify"` trước khi chạy): `score --split locked --tag locked-m2 --configs b1,b1_wide,b2,b4`. Kiểm `judge_failures` = 0 và giám khảo **`73542ed2…`** ở mọi dòng (sửa 21/12: DeepSeek đã đổi phiên bản, tác giả chấp nhận bản mới; `bc19ba97…` không còn gọi được). Preflight sẽ báo [LỖI] ở dòng giám khảo, đó là bình thường.
- [x] `analysis.model2`; sao lưu lại sau khi chấm. Báo tác giả bảng kết quả trước khi viết vào khoá luận.

### Task 5: Viết vào khoá luận (xong 22/12, commit `1771253` và các commit sau)

- [x] **[Khung đã soạn 21/12: mục 5.10, Bảng 5.19–5.20, còn các ô `[TODO-M2]`; đã đánh số lại 5.11, 5.12]** Chương 5: thêm mục "Lặp lại trên mô hình sinh thứ hai" sau mục 5.9 (Thảo luận thành 5.11, Tiểu kết thành 5.12; sửa tham chiếu). Khai rõ đây là thực nghiệm bổ sung có kế hoạch chốt trước, chạy sau khi đã thấy kết quả Gemini. Sửa 5.11 và hạn chế "một mô hình chính". **Khai thêm:** B4 dùng lại tranh luận của B2 ở 107/122 case (Gemini 118/122), 15 case lệch ở vòng 1 của một tác nhân vì cache lượt JSON hỏng bị xoá (HANDOFF mục 0.1).
- [x] Chương 6: sửa 6.1.1, RQ2 và RQ4 nếu kết quả liên quan, hạn chế 6.2, hướng 5 ở 6.3. Phần đầu: sửa tóm tắt, abstract, danh mục bảng.
- [x] Kiểm trùng 8 từ, cập nhật HANDOFF, commit.

## Điểm tác giả cần duyệt

1. **[Đã quyết 21/12: `openai/gpt-oss-120b` qua Groq]** Mô hình và nhà cung cấp. Thanh toán do tác giả lo; Groq chưa cho bật gói trả phí ("high demand"). Nếu kéo dài, có thể dùng cùng model ở nhà cung cấp khác có endpoint chuẩn OpenAI; khi đó ghi rõ nhà cung cấp trong khoá luận và giữ một nhà cung cấp cho cả lần chạy.
2. Bốn cấu hình B1, `b1_wide`, B2, B4 (không chạy biến thể loại bỏ khối) và thứ tự chạy.
3. Bốn phép so sánh M1–M4 (Holm trên 4 p) và cách đọc kết quả ở trên.
4. Không chấm tập phát triển; ngưỡng dừng 5% `invalid_json`.
5. Ngân sách: khoảng 2,3–4,1 USD Groq và 2,8–4,5 USD DeepSeek (có thể phải nạp thêm DeepSeek).
