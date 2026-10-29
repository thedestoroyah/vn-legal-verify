# HANDOFF — KLTN (cập nhật 29/10/2026)

Đọc file này đầu phiên mới để nối tiếp công việc. Đường dẫn tương đối tính từ `Graduation_Thesis/`.

## 1. Bối cảnh

- **Đề tài:** Nghiên cứu và đề xuất Khung Tự kiểm chứng Đa tác nhân nhằm giảm thiểu Hallucination của LLM trong suy luận văn bản quy phạm pháp luật Việt Nam.
- **Người thực hiện:** Phạm Huỳnh Quốc Đạt (52300098), làm cá nhân.
- **GVHD:** PGS.TS. Lê Anh Cường.
- **Hạn nộp:** 23:59 ngày 23/01/2027 (nộp trễ không được nhận).
- **Lịch của Khoa:**
  - Báo cáo giữa kỳ: 16–30/09/2026.
  - Nộp cuối kỳ: 13–23/01/2027.
  - GVHD xác nhận cho ra hội đồng: 18–22/01/2027.
  - Gặp GV phản biện: 15–20/02/2027.
  - Bảo vệ: 01–06/03/2027.
- **DACNTT** (`../IT_Project/vn-legal-qa`):
  - Cùng GVHD, cùng đề tài gốc, kết thúc 21/11/2026.
  - KLTN được kế thừa toàn bộ, thành viên Hoàng Sinh Hùng đã đồng ý. Phải ghi công rõ trong báo cáo.
  - Hai môn làm song song, làm được tới đâu hay tới đó; không cần chờ DACNTT xong.
- **Cách làm việc:** không chờ GVHD duyệt từng bước, cứ triển khai.
- **Định nghĩa thành công** (theo tác giả): làm đủ những gì đề cương hứa, với thực nghiệm công bằng. Nếu B4 chỉ thắng ở vài chiều thì vẫn là kết quả hợp lệ. GVHD chưa được hỏi về điểm này.

## 2. Tài liệu chính (đọc khi cần chi tiết)

| File | Nội dung |
|---|---|
| `docs/specs/2026-10-21-kltn-framework-design.md` | **Tài liệu thiết kế đã duyệt — nguồn sự thật.** Gồm 6 cấu hình, thiết kế B4, bộ test, chấm điểm, lịch |
| `docs/plans/2026-10-21-plan1-foundation-benchmark-scoring.md` | Kế hoạch 1 (12 task), đã thực hiện |
| `Đề cương KLTN.md` | Đề cương, đã cập nhật mục 3, 5, 7, 9, 10, 11, 12 (bản gốc lưu ở `vn-legal-verify/.superpowers/sdd/.../de-cuong-before-task12.md`). File `.docx` chưa sửa |
| `Gemini-Khoá luận tốt nghiệp-20261021-1442.md` | Lịch sử chat Gemini (13k dòng): chọn đề tài, đề cương, góp ý GVHD 23/08 |
| `conversation_history.md` | Nhật ký phiên làm demo `legal_reasoning_benchmark/` trên Antigravity |
| `legal_reasoning_benchmark/` | Demo PoC cũ, giữ làm tư liệu. **Không dùng kết quả của nó làm kết luận** (xem mục 6) |

## 3. Các quyết định đã chốt

- **Model chính:** `gemini-3.1-flash-lite`, temperature 0.
  - Dùng free tier để phát triển.
  - Lần chạy chính trên tập khoá dùng Gemini Batch API (rẻ hơn 50%).
  - Nếu đổi model thì chạy lại toàn bộ cấu hình, không trộn kết quả hai model.
- **Giám khảo:** DeepSeek V4.1 Flash (1017), gọi bằng tên `deepseek-flash` qua endpoint OpenAI-compatible `https://api.deepseek.com`.
  - API chỉ trả về alias, nên phiên bản được ghi là `alias@system_fingerprint` (hiện là `deepseek-flash@bc19ba97…`). Nếu fingerprint đổi giữa các lần chạy, cache giám khảo sẽ tách riêng và cần chấm lại.
  - API mua trực tiếp ở hai nơi, không qua OpenRouter: Gemini free tier (cần Batch API, không dùng được qua OpenRouter), DeepSeek đã nạp 2 USD.
  - Chọn khác họ với model chính để tránh thiên vị.
  - Giám khảo không được biết câu trả lời do cấu hình nào sinh ra.
- **GPU** RTX 3050 4GB chỉ dùng cho embedding và reranker, không chạy LLM local.
- **6 cấu hình:**

  | Cấu hình | Nội dung |
  |---|---|
  | B0 | Direct LLM |
  | B1 | Naive RAG |
  | B1+ | Tự phản tỉnh nội tại, mô phỏng Self-RAG/CRAG bằng prompt. Thêm để đáp ứng góp ý GVHD và để kiểm được H2 |
  | B2 | Tranh luận đa tác nhân |
  | B3 | Kiểm chứng bằng công cụ (CRITIC) |
  | B4 | Khung đề xuất |

  Ablation thực hiện trên B4.
- **B4 gồm 6 khối:**
  1. Đầu vào: tách dữ kiện, loại quan hệ pháp luật, ngày xảy ra.
  2. Tranh luận: 3 tác nhân (luật chung, luật chuyên ngành, phản biện) × 2 vòng; mỗi tác nhân tự truy xuất.
  3. Kiểm chứng 2 tầng:
     - Tầng trích dẫn: kiểm bằng code.
     - Tầng mệnh đề: LLM làm NLI, bắt buộc trích nguyên văn câu bằng chứng, code kiểm câu trích có thật.
     - Tra kho luật theo định danh, độc lập với đường sinh.
  4. Thứ bậc luật: quy tắc cấp văn bản, cộng truy xuất trong luật chuyên ngành. **Không** dùng bảng cặp xung đột viết tay, để tránh lộ đáp án.
  5. Vòng sửa: tối đa K = 2.
  6. Cổng quyết định: trả lời khi F_claim ≥ τ; τ chỉnh trên tập dev, báo cáo cả đường cong độ phủ – độ chính xác.
- **Bộ test:**
  - Khoảng 100 case, 25 case mỗi luật.
  - Tỉ lệ nhóm một bước / nhiều bước / xung đột / thiếu căn cứ = 30/30/20/20.
  - Câu gốc lấy từ ALQAC/Zalo, viết lại thành tình huống có ngày; bỏ câu trắc nghiệm.
  - Case xung đột thuộc lĩnh vực luật chuyên ngành, gồm cả chiều "luật chuyên ngành không quy định thì quay về BLDS".
  - Nhóm thiếu căn cứ: xoá dữ kiện quyết định của một case đủ dữ kiện.
  - Người học Luật kiểm mẫu 20–30 case **trước khi** đóng băng. Tác giả chịu trách nhiệm về bộ test.
  - Chia tập: 20 dev, khoảng 80 khoá; đóng băng trước 30/11.
  - Văn bản luật chuẩn là bản gốc trong kho; khi soạn tránh các Điều đã bị sửa đổi.
- **Chấm điểm:** 4 tầng (truy xuất, trích dẫn/F_claim, suy luận, từ chối) và phân loại lỗi E1–E5.
  - Bộ NLI dùng để chấm tách hẳn khỏi bộ kiểm chứng bên trong B4.
  - SV chấm tay 50 cặp NLI và 30 câu trả lời để đo độ khớp với giám khảo.
- **Lịch:**

  | Giai đoạn | Việc chính |
  |---|---|
  | 22/10 – 30/11 | Bộ test, chạy B0/B1/B1+ trên dev |
  | Tháng 12 | B2, B3, B4; thực nghiệm chính; ablation |
  | Tháng 01/2027 | Viết và nộp |

## 4. Mã nguồn `vn-legal-verify/` (repo git riêng)

- **Trạng thái git:** Kế hoạch 1 đã merge vào `main` (fast-forward ngày 29/10). Toàn bộ 149 test đều đạt.
- **Python:** dùng venv của DACNTT:
  `PY="/home/thedestoroyah/0. Ton_Duc_Thang_University/HK7/IT_Project/vn-legal-qa/.venv/bin/python"`.
  Không sửa gì trong repo `vn-legal-qa`.
- **Các module:**

  | Module | Vai trò |
  |---|---|
  | `qa_bridge.py` | Cầu nối sang vn-legal-qa |
  | `store.py` | Tra Điều, kiểm hiệu lực |
  | `cases.py` | Schema, validate, split, freeze (có CLI) |
  | `seeds.py` | Nhập câu gốc |
  | `authoring.py` | LLM soạn nháp tình huống |
  | `pipelines/` | b0, b1, b1plus |
  | `run.py` | Bộ chạy |
  | `scoring/metrics.py`, `scoring/judge.py` | Chỉ số bằng code; giám khảo |
  | `score.py` | Lệnh chấm, xuất `summary.md` |

- **Dữ liệu:**
  - `data/cases/examples.jsonl`: 3 case **chỉ để chạy thử**, không bao giờ đưa vào thực nghiệm.
  - `data/seeds/seeds.jsonl`: 418 câu gốc (BLDS 318, BLLĐ 80, LDN 21, LTM 0). Thư mục này đã gitignore.
- **Nguồn ALQAC:** `ALQAC/` (tải tay từ HF `nguyenlab/ALQAC`). Chỉ phủ BLDS và BLLĐ; LDN lấy từ Zalo; LTM không có nguồn nào.
- **Sổ theo dõi tiến độ:** `vn-legal-verify/.superpowers/sdd/2026-10-21-plan1-foundation-benchmark-scoring/progress.md` — các ruling R1–R18, các lỗi nhỏ để sau, các finding đã park.
- **Task 11 phần B: xong 29/10.** Chạy thử b0/b1/b1plus trên `examples` bằng API thật; chấm điểm ra `results/examples/summary.md` (`results/` đã gitignore); câu trả lời có mã trích dẫn trong ngoặc vuông, nên không cần sửa R9; chạy lại lần hai in `calls=0`.
  - Nhận xét: ở case xung đột, B1 chỉ truy xuất được BLDS và bỏ sót LTM Điều 319 vì tình huống không nhắc "thương mại". Chỉ mục có đủ 4 luật, nên đây đúng là loại lỗi bộ test cần đo. Ở 3 case này b1plus cho kết quả giống hệt b1.
- **Workspace `.superpowers/sdd/`:** giữ lại cho đến khi viết xong Kế hoạch 2, vì `progress.md` còn các ruling và lỗi đã park.
- **`docs/managements/`:** chưa commit (có file pptx 22MB không liên quan).
- **Việc để sang Kế hoạch 2** (viết bằng `superpowers:writing-plans`):
  - B2, B3, B4; ablation; Gemini Batch API.
  - Đo độ khớp giám khảo – người; đặt độ dài tối thiểu cho câu trích bằng chứng (R14).
  - Sửa lỗi đã park: bảng tổng hợp dùng nhầm điểm khi nhãn bị đổi rồi đổi về như cũ — lọc theo fingerprint trước khi lấy dòng mới nhất.
  - Ghi đầy đủ prompt vào trace của B4.
  - Bổ sung Nghị định/Thông tư nếu bộ test cần.

## 5. Báo cáo giữa kỳ (đã làm xong 21/10)

- **Trong `Mid_Term/`:**
  - `Báo cáo giữa kỳ - KLTN.docx` và `.pdf` (16 trang, viết trên template `Bao_cao_giua_ky_KLTN.docx`; template giữ nguyên).
  - `Slide báo cáo giữa kỳ - KLTN.pptx` (13 slide, script thuyết trình nằm trong speaker notes).
  - `KẾ HOẠCH - KLTN.xlsx`.
- **Script để tạo lại:** `Mid_Term/_build/`.
  - `content.py` là nội dung dùng chung cho cả ba file.
  - `render.sh` dùng bộ chuyển đổi x2t của OnlyOffice để xuất PDF, vì máy không có LibreOffice.
  - Cần một venv có openpyxl, python-pptx, python-docx và `npm i pptxgenjs@3.12.0`.
- **Tác giả cần tự xác nhận:**
  - Các ô "đã làm" của tuần 1, 5, 7, 8, 9 (tô vàng trong Excel) là suy ra từ lịch sử chat.
  - Mốc giữa kỳ của Khoa (16–30/09) đã qua.
  - Ngày ký để trống.
  - Mã đề tài trong Excel để trống.
- **Lưu ý:** trình xem x2t hiện chữ tràn sang ô trống bên cạnh, nên các ô "đã làm" của tuần tương lai được điền "Chưa đến hạn".

## 6. Lưu ý quan trọng

- **Demo PoC có 4 lỗi**, vì vậy thiết kế chính thức phải tránh lặp lại:
  - B4 được lọc trích dẫn theo danh sách trắng trước khi chấm, các cấu hình khác thì không.
  - Prompt của cổng quyết định nhắc gần nguyên văn các ca thiếu căn cứ.
  - Kiểm trích dẫn chỉ theo số Điều, không phân biệt luật.
  - 20 case do AI sinh và đã dùng để chỉnh prompt.
- **Bài liên quan:** NLLP 2026, arXiv:2609.27376, *Cross-Lingual Legal QA for Vietnamese Labour Law… Verifier-Guided Correction*.
  - Đề tài phải trích dẫn bài này và nêu khác biệt: hoàn toàn tiếng Việt; 4 luật có quan hệ luật chung – chuyên ngành; tranh luận đa tác nhân; cổng từ chối.
  - Trong đề cương còn 3 chỗ `<!-- TODO: kiểm lại với bài gốc -->` và TODO tên tác giả.
- **Kho luật** (kế thừa vn-legal-qa) là bản gốc, chưa cập nhật các lần sửa đổi: LDN sửa năm 2022 và 2025, LTM sửa năm 2017 và 2019.
- **API key Gemini cũ** từng ghi cứng trong code (đã gỡ, chuyển sang biến môi trường). Tác giả nói sẽ thu hồi trên Google AI Studio.

## 7. Việc tiếp theo (theo thứ tự)

1. Thứ Sáu 30/10: báo cáo tiến độ với GVHD và hỏi câu "B4 không thắng mọi chiều". Thầy đã đồng ý cách ánh xạ baseline. Báo cáo tiến độ tuần 26/10–01/11 làm sau.
2. Bắt đầu bộ test (đang trễ khoảng 1 tuần):
   - Lập danh sách 10–15 cặp quy định xung đột luật chung – chuyên ngành.
   - Chọn câu gốc, soạn nháp bằng `$PY -m legal_verify.authoring --seeds data/seeds/seeds.jsonl --sample N --law BLDS2015 --out data/cases/drafts.jsonl`.
   - Sửa tay rồi đưa vào `data/cases/cases.jsonl`.
   - Kiểm tra bằng `$PY -m legal_verify.cases validate`.
   - LTM không có câu gốc, nên phải tự viết từ đầu.
3. Viết Kế hoạch 2 trước tháng 12.
