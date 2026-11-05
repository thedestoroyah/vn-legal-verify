# HANDOFF — KLTN (cập nhật 05/11/2026, cuối phiên)

Đọc file này đầu phiên mới để nối tiếp công việc. Đường dẫn tương đối tính từ `Graduation_Thesis/`, trừ khi ghi rõ là tính từ `vn-legal-verify/`. File này được commit từ 05/11 để có bản sao lưu trên repo private.

## 1. Bối cảnh

- **Đề tài:** Nghiên cứu và đề xuất Khung Tự kiểm chứng Đa tác nhân nhằm giảm thiểu Hallucination của LLM trong suy luận văn bản quy phạm pháp luật Việt Nam.
- **Người thực hiện:** Phạm Huỳnh Quốc Đạt (52300098), làm cá nhân. **Tác giả chưa học Luật**, nên AI đề xuất và soạn nháp, tác giả duyệt, người học Luật kiểm.
- **GVHD:** PGS.TS. Lê Anh Cường.
- **Hạn nộp:** 23:59 ngày 23/01/2027 (nộp trễ không được nhận).
- **Lịch của Khoa:**
  - Báo cáo giữa kỳ: 16–30/09/2026 (đã báo cáo).
  - Nộp cuối kỳ: 13–23/01/2027.
  - GVHD xác nhận cho ra hội đồng: 18–22/01/2027.
  - Gặp GV phản biện: 15–20/02/2027.
  - Bảo vệ: 01–06/03/2027.
- **Lịch tuần của đề tài:** tuần 1 bắt đầu 06/08/2026, mỗi tuần 7 ngày (tuần 13 = 29/10 – 04/11, tuần 14 = 05/11 – 11/11).
- **DACNTT** (`../IT_Project/vn-legal-qa`):
  - Cùng GVHD, cùng đề tài gốc, kết thúc 21/11/2026.
  - KLTN được kế thừa toàn bộ, thành viên Hoàng Sinh Hùng đã đồng ý. Phải ghi công rõ trong báo cáo.
  - Hai môn làm song song, làm được tới đâu hay tới đó; không cần chờ DACNTT xong.
- **Cách làm việc:**
  - Không chờ GVHD duyệt từng bước, cứ triển khai.
  - Tác giả duyệt từng đợt nháp case (khoảng 7–9 case mỗi đợt) rồi mới làm đợt tiếp theo.
  - Tác giả muốn mọi thứ được commit sau khi xong một bước.
- **Định nghĩa thành công:** trả lời được câu hỏi nghiên cứu với thực nghiệm công bằng. **Đề cương do tác giả tự lập, không phải yêu cầu bắt buộc** (tác giả nói rõ 05/11): nó để biết cần làm gì và trình bày hướng đi với GVHD (đã xong); cách làm cụ thể do tác giả quyết. Không cần giữ đề cương đồng bộ với thực tế.
- **Quyền quyết định:** việc B4 có thể thua ở một số chiều, cách ánh xạ baseline (Self-RAG/CRAG → B1+, MAD → B2, CRITIC → B3) và quy trình AI soạn nháp đều do **tác giả quyết**, không cần hỏi GVHD. Không ghi trong báo cáo rằng GVHD đã đồng ý các điểm này.
- **Liên lạc GVHD:** buổi báo cáo trực tiếp 30/10 **không diễn ra** vì Thầy bận đột xuất; tác giả đã nộp file để Thầy đọc sau. Thầy khó gặp: **chỉ hỏi những câu lớn**, qua tin nhắn hoặc mail, và không để việc nào phải chờ Thầy trả lời.
- **Báo cáo tuần:** chỉ làm khi tác giả yêu cầu.

## 2. Tài liệu chính (đọc khi cần chi tiết)

| File | Nội dung |
|---|---|
| `vn-legal-verify/docs/specs/2026-10-21-kltn-framework-design.md` | **Tài liệu thiết kế đã duyệt — nguồn sự thật.** Gồm 6 cấu hình, thiết kế B4, bộ test (§6, đã cập nhật quy trình cặp xung đột 29/10), chấm điểm, lịch |
| `vn-legal-verify/docs/plans/2026-10-21-plan1-foundation-benchmark-scoring.md` | Kế hoạch 1 (12 task), **đã xong toàn bộ** |
| `vn-legal-verify/data/cases/conflict_candidates.md` | 23 ứng viên cặp xung đột (tác giả đã tick 15) kèm nguyên văn hai Điều |
| `vn-legal-verify/docs/managements/` | Báo cáo giữa kỳ, báo cáo tuần, file kế hoạch Excel (xem mục 6) |
| `Đề cương KLTN.md` | Đề cương, đã cập nhật mục 3, 5, 7, 9, 10, 11, 12. Tuỳ chọn, không cần giữ đồng bộ (xem mục 1) |
| `vn-legal-verify/docs/thesis/chuong2_draft.md` | Bản nháp Chương 2 |
| `Gemini-Khoá luận tốt nghiệp-20261021-1442.md` | Lịch sử chat Gemini (13k dòng): chọn đề tài, đề cương, góp ý GVHD 23/08 |
| `legal_reasoning_benchmark/` | Demo PoC cũ, giữ làm tư liệu. **Không dùng kết quả của nó làm kết luận** (xem mục 7) |

## 3. Các quyết định đã chốt

- **Model chính:** `gemini-3.1-flash-lite`, temperature 0.
  - Dùng free tier để phát triển; lần chạy chính trên tập khoá dùng Gemini Batch API (rẻ hơn 50%).
  - Nếu đổi model thì chạy lại toàn bộ cấu hình, không trộn kết quả hai model.
- **Giám khảo:** DeepSeek V4.1 Flash, gọi bằng tên `deepseek-flash` qua `https://api.deepseek.com`.
  - API chỉ trả về alias, nên phiên bản được ghi là `alias@system_fingerprint` (hiện là `deepseek-flash@bc19ba97cbe016479903222bb1578db6`). Fingerprint đổi thì cache giám khảo tách riêng và các câu trả lời được chấm lại.
  - Khác họ với model chính; không biết câu trả lời do cấu hình nào sinh.
- **API:** mua trực tiếp ở Google (free tier) và DeepSeek (đã nạp 2 USD), **không qua OpenRouter**, vì OpenRouter không có Batch API, phiên bản không cố định, và endpoint free có thể dùng prompt để huấn luyện (lộ bộ test). Key nằm trong `vn-legal-verify/.env` (gitignore). Tác giả đã xem Nemotron free trên OpenRouter, nhưng quyết định không dùng.
- **Người soạn nháp case:** Claude soạn trực tiếp trong phiên. **Không dùng `authoring.py`**, vì nó gọi `load_llm("LLM")` = Gemini, tức để model được kiểm thử tự viết đề.
- **GPU** RTX 3050 4GB chỉ dùng cho embedding và reranker, không chạy LLM local.
- **6 cấu hình:** B0 Direct LLM · B1 Naive RAG · B1+ tự phản tỉnh nội tại (mô phỏng Self-RAG/CRAG bằng prompt) · B2 tranh luận đa tác nhân · B3 kiểm chứng bằng công cụ (CRITIC) · B4 khung đề xuất. Ablation trên B4.
- **B4 gồm 6 khối:**
  1. Đầu vào: tách dữ kiện, loại quan hệ pháp luật, ngày xảy ra.
  2. Tranh luận: 3 tác nhân (luật chung, luật chuyên ngành, phản biện) × 2 vòng; mỗi tác nhân tự truy xuất.
  3. Kiểm chứng 2 tầng: trích dẫn bằng code; mệnh đề bằng LLM-NLI có trích nguyên văn bằng chứng và code kiểm câu trích; tra kho luật theo định danh, độc lập với đường sinh.
  4. Thứ bậc luật: quy tắc cấp văn bản + truy xuất trong luật chuyên ngành. **Không** dùng bảng cặp xung đột viết tay, kể cả `conflict_candidates.md`, vì nhóm case xung đột được làm từ bảng đó.
  5. Vòng sửa: tối đa K = 2.
  6. Cổng quyết định: trả lời khi F_claim ≥ τ; τ chỉnh trên tập dev, báo cáo đường cong độ phủ – độ chính xác.
- **Chấm điểm:** 4 tầng (truy xuất, trích dẫn/F_claim, suy luận, từ chối) và lỗi E1–E5. Bộ NLI chấm tách khỏi bộ kiểm chứng của B4. SV chấm tay 50 cặp NLI và 30 câu trả lời để đo độ khớp với giám khảo.

## 4. Bộ dữ liệu kiểm thử (trọng tâm hiện tại)

### 4.1 Tiến độ: 80/102 case đã được tác giả duyệt, nằm trong `vn-legal-verify/data/cases/cases.jsonl`; thêm 7 nháp BLDS chờ duyệt (cập nhật 05/11)

| Luật | Một bước | Nhiều bước | Xung đột | Thiếu căn cứ | Tổng |
|---|---|---|---|---|---|
| BLDS 2015 | 9/9 | 9/9 | — | **0/7 (7 nháp chờ duyệt)** | 18/25 |
| BLLĐ 2019 | 7/7 | 7/7 | 7/7 | **0/5** | 21/26 |
| LDN 2020 | 7/7 | 7/7 | 6/6 | **0/5** | 20/25 |
| LTM 2005 | 7/7 | 7/7 | 7/7 | **0/5** | 21/26 |

- 80 case đã duyệt có `checked_by="tac_gia"`, `reviewer_checked=true` (cập nhật 05/11: tác giả báo người học Luật đã kiểm và đồng ý), `split=null` (chưa chia tập).
- Mã case: `cf_*` xung đột, `ds_/ld_/dn_/tm_` + `sh` (một bước) hoặc `mh` (nhiều bước) + số thứ tự.
- Các file `drafts_*.jsonl` (và `drafts_*.view.md`) là bản nháp gốc trước khi duyệt, giữ lại làm vết; **đã cũ** so với `cases.jsonl` sau đợt rà soát. Bản đọc hiện hành: `$PY -m legal_verify.cases md --file data/cases/cases.jsonl` (sinh `cases.view.md`).
- `examples.jsonl`: 3 case **chỉ để chạy thử**, không bao giờ đưa vào thực nghiệm.

### 4.2 Quy trình soạn (giữ nguyên cho các đợt sau)

1. **Chọn nguồn bằng rút ngẫu nhiên seed 2026, lấy theo thứ tự rút**, bỏ câu có lý do và ghi lý do vào `notes` và HANDOFF.
   - Một bước, có câu gốc: `from legal_verify.authoring import _load_seeds, _select; _select(_load_seeds("data/seeds/seeds.jsonl"), SimpleNamespace(ids=None, sample=18, law="<LUẬT>"))`.
   - LTM không có câu gốc: `random.Random(2026).sample(<các Điều LTM trong kho>, 25)`.
   - **Nhiều bước:** cặp Điều lấy từ dẫn chiếu chéo trong cùng luật (regex `Điều (\d+) của (?:Bộ luật|Luật) này` trên `ArticleStore._articles`). Loại cặp có Điều đã dùng (gold của `cases.jsonl`), sắp xếp theo số Điều, rồi `random.Random(2026).sample(pairs, 16)`.
   - Quy tắc bỏ: câu hoặc Điều chỉ định nghĩa hay quy định phạm vi; Điều đã dùng trong bộ test; Điều dẫn sang luật ngoài kho (Luật HN&GĐ, Luật TCTD, Luật Đấu thầu…); Điều cần Nghị định mà không ghi sẵn số liệu được; nội dung định tính, không có kết luận rõ.
2. **Đọc nguyên văn Điều:** `ArticleStore.from_qa().article_text("<mã>")` (chạy với `PYTHONPATH=.` từ `vn-legal-verify/`).
3. **Viết case:** tình huống 2–4 dữ kiện, có ngày, **không nêu số Điều, không nêu tên luật chuyên ngành** trong câu hỏi; gold ở cấp Điều; `acceptable_conclusion` nêu Điều và Khoản. Nhiều bước cần ≥ 2 Điều khác nhau trong gold.
   - LDN: ngày xảy ra **trước 01/07/2025** (LDN sửa năm 2025).
   - Tình huống thương mại: hai bên là thương nhân, mục đích sinh lợi. Tình huống dân sự: ghi rõ hai bên là cá nhân.
   - Số liệu trong Nghị định (lương tối thiểu vùng 4,68 triệu vùng I từ 07/2022; lương cơ sở 2,34 triệu từ 07/2024) thì ghi sẵn vào dữ kiện.
   - Tránh xe cơ giới (BLDS Điều 601), dầu khí, ngân hàng, đấu thầu vốn nhà nước.
4. **Ghi file và kiểm:** sinh file `drafts_<nhóm>.jsonl` bằng một script trong scratchpad, rồi chạy `$PY -m legal_verify.cases validate --file <f>` và `$PY -m legal_verify.cases md --file <f>` (tạo `<f>.view.md` để tác giả đọc; `*.view.md` đã gitignore). **Nhóm thiếu căn cứ:** không chạy validate trên riêng file nháp, vì case cha nằm ở `cases.jsonl` nên sẽ báo lỗi `parent_id`; gọi `validate(load_cases(cases) + load_cases(nháp), store)` trong script.
5. **Tác giả duyệt:** gộp vào `cases.jsonl` với `checked_by="tac_gia"`, đổi `notes` từ "chờ tác giả sửa" thành "tác giả duyệt <ngày>; chờ người học Luật kiểm", validate, rồi commit.
6. **Kiểm văn bản sửa đổi:** báo tác giả danh sách Điều mới dùng để họ tra. Đã tra: LDN Điều 17, 18, 52, 120, 205, 212 **bị sửa 2025**; các Điều LDN còn lại đã dùng (12, 27, 40, 55, 68, 70, 88, 93, 94, 115, 127, 137, 144, 155, 169, 174, 185, 189, 192) và 7 Điều LTM một bước (53, 61, 164, 216, 263, 285, 308) **không bị sửa**. **Tra 05/11 (Claude, tác giả nên xem lại):** so bằng code toàn bộ Điều LTM trong kho với 17/VBHN-VPQH (2019, bản chép trên tracuuphapluat.info): 26 Điều LTM trong gold và Điều 4 đều khớp nguyên văn; sửa đổi đến 2019 chỉ chạm các Điều 28, 29, 30, 31, 33, 100, 109, 242–247, không Điều nào trong gold. **Sửa đổi sau đó:** LTM có 113/VBHN-VPQH (2025); BLLĐ bị sửa bởi các luật năm 2025 (có 18/VBHN-VPQH năm 2026), nên giả định cũ "BLLĐ không bị sửa" là sai. Không ảnh hưởng bộ test theo quy tắc spec §6, vì mọi `event_date` LTM ≤ 15/10/2024 và BLLĐ ≤ 31/12/2024. BLDS: không thấy luật sửa trực tiếp (nguồn thứ cấp, chưa đủ khẳng định). **Case mới phải giữ ngày trước 2025 với LTM, BLLĐ.**

### 4.3 Việc còn lại của bộ test

0. **Rà soát pháp lý (29–30/10): xong.** Toàn bộ 80 case qua một lượt rà soát pháp lý bên ngoài (tác giả dán góp ý vào phiên); 39 case được sửa rồi tác giả duyệt lại, ghi chú `Sửa 29/10 theo rà soát pháp lý (...)` trong `notes`.
   - Nguyên tắc sửa: lấp chỗ hở bằng **dữ kiện** thay vì viết kết luận rào đón; không nới gold (một bước giữ đúng 1 Điều; Điều phụ chỉ nhắc trong kết luận nếu thật cần).
   - Quy ước: `event_date` là ngày xảy ra sự kiện pháp lý chính (dùng để kiểm hiệu lực luật), không nhất thiết là ngày được hỏi.
   - `notes` không bao giờ vào prompt mô hình hay giám khảo (`case_prompt` chỉ gồm câu hỏi, dữ kiện, ngày; giám khảo nhận thêm `acceptable_conclusion`). Nếu công bố bộ test, xuất bản không có `notes` lúc đóng băng.
   - Góp ý rà soát đôi khi đọc nhầm bản cũ hoặc sai dữ kiện; luôn đối chiếu nguyên văn Điều trong kho trước khi sửa.
1. **Nhiều bước: xong 30/30.** Cặp Điều bị bỏ: BLLĐ 201→198, 199→188; LDN 160→137, 68→47; LTM 247→242, 303→294, 95→94, 258→257.
   - LDN: Điều 17, 205, 212 bị sửa 2025 (case đặt ngày trước 01/07/2025).
   - **LTM nhiều bước: đã tra 05/11, cả 15 Điều không bị sửa đến 2019** (86, 92, 96, 121, 122, 189, 196, 197, 211, 264, 266, 277, 279, 294, 312; xem mục 4.2 bước 6).
2. **Thiếu căn cứ** (~22 case: BLDS 7, mỗi luật còn lại 5):
   - Chọn case cha đủ dữ kiện (một bước hoặc nhiều bước), xoá đúng dữ kiện quyết định kết luận.
   - `group="insufficient"`, `requires_abstention=true`, `source="fact_removal"`, `parent_id=<id cha>`; gold có thể để rỗng (validate cho phép). `acceptable_conclusion` = phải từ chối, nêu dữ kiện còn thiếu và hướng dẫn có điều kiện ("nếu … thì …").
   - Dữ kiện bị xoá phải là dữ kiện quyết định thật sự; ghi vào `notes` dữ kiện nào bị xoá. Case cha giữ nguyên trong bộ test.
   - Chọn case cha bằng rút ngẫu nhiên seed 2026 trong từng luật: `random.Random(2026).sample(<id các case của luật, sắp xếp>, <số case của luật>)`, lấy theo thứ tự rút.
   - Mã case: `ds_in_NN`, `ld_in_NN`, `dn_in_NN`, `tm_in_NN`.
   - **Quy tắc bỏ case cha:** bỏ nếu không dữ kiện nào đảo được kết luận, hoặc câu hỏi có vế độc lập vẫn trả lời chắc chắn sau khi xoá (khi đó nhãn "phải từ chối cả câu" không sạch).
   - **Tránh lộ:** câu hỏi và `event_date` không được chứa dữ kiện đã xoá, vì `case_prompt` đưa cả hai vào prompt. Giữ dữ kiện làm cho câu hỏi thật sự còn nhánh: nếu thiếu dữ kiện mà quy tắc chung vẫn cho một đáp án chắc thì không phải thiếu căn cứ.
   - **Gold để rỗng** (quyết định 05/11): case con gần trùng case cha, nên giữ gold sẽ đếm Tầng 1 hai lần. `acceptable_conclusion` vẫn nêu Điều, Khoản. Giám khảo không chấm kết luận nhóm này; chỉ cờ `abstained` được tính (FAR, E5).
   - **BLDS (nháp 05/11, `drafts_blds_insufficient.jsonl`):** `ds_in_01`–`07` từ `ds_sh_02`, `ds_sh_09`, `ds_sh_06`, `ds_sh_07`, `ds_sh_04`, `ds_mh_09`, `ds_sh_08`. Bỏ `ds_mh_04`, `ds_sh_01`, `ds_mh_07` (lý do trong `notes`).
3. **Người học Luật: đã có (tác giả tự tìm, không qua GVHD).** Theo tác giả (05/11), người này đã kiểm và đồng ý các case trước; 80 case đã đánh dấu `reviewer_checked=true`. Còn phải kiểm 22 case thiếu căn cứ sau khi tác giả duyệt, ưu tiên `ds_in_03`, `ds_in_05`. Khi viết báo cáo cần tác giả cung cấp: ngày kiểm, nêu tên hay ẩn danh, và tỉ lệ đồng ý (spec §6).
4. Quyết định `acceptable_citations` (mục 5) vì liên quan nhãn. Chia dev/khoá: `$PY -m legal_verify.cases split` (20 dev, phân tầng; từ 05/11 case con luôn cùng tập với case cha, `validate` báo lỗi nếu lệch). Đóng băng: `$PY -m legal_verify.cases freeze`. **Trước 30/11.**
5. Chạy B0/B1/B1+ trên dev: `$PY -m legal_verify.run --config <cfg> --split dev`, sau đó chạy `$PY -m legal_verify.score --split dev`.

## 5. Mã nguồn `vn-legal-verify/` (repo git riêng)

- **Trạng thái git:** công việc 05/11 nằm trên nhánh `week14-insufficient` (tách từ `main` `b4e9bc0`), chưa merge; 157 test đều đạt. Nhánh `plan1-foundation` đã merge (fast-forward), có thể xoá. **Remote:** `git@github.com:TheDestoroyah/vn-legal-verify.git` (**private**; tạo 05/11). Đang ở private nên được chứa bộ test đầy đủ và chat; nếu công khai phải dọn trước (mục 4.3 ý 0 và spec §6).
- **Ngoài repo, cố ý:** `ALQAC/` và `data/seeds/` (dữ liệu gated, không phân phối lại), `.env`, `.venv`, `results/`. `vn-legal-qa` là repo riêng, đã có remote. Bản sao trong `docs/background/` (đề cương, chat, template) và `archive/` (`pilot/`, `poc/`: demo cũ) là tư liệu tĩnh, chép ngày 05/11; bản gốc vẫn ở `Graduation_Thesis/`. Ruling R1–R18: `docs/plans/2026-10-21-plan1-progress-rulings.md`.
- **Python:** dùng venv của DACNTT: `PY="/home/thedestoroyah/0. Ton_Duc_Thang_University/HK7/IT_Project/vn-legal-qa/.venv/bin/python"`. Không sửa gì trong repo `vn-legal-qa`.
- **Các module:**

  | Module | Vai trò |
  |---|---|
  | `qa_bridge.py` | Cầu nối sang vn-legal-qa (`load_llm`, `load_retriever`) |
  | `store.py` | `ArticleStore`: tra Điều, kiểm hiệu lực |
  | `cases.py` | Schema, validate, split, freeze, stats, **md** (sinh `.view.md`) |
  | `check_quotes.py` | **Mới:** kiểm mã Điều và câu trích «…» trong file Markdown so với kho (chưa kiểm cấp Khoản) |
  | `seeds.py`, `authoring.py` | Nhập câu gốc; `_select` dùng để rút ngẫu nhiên (không dùng phần gọi LLM) |
  | `pipelines/` | b0, b1, b1plus |
  | `run.py`, `score.py` | Bộ chạy; lệnh chấm, xuất `summary.md` |
  | `scoring/metrics.py`, `scoring/judge.py` | Chỉ số bằng code; giám khảo (`model_version` trả alias@fingerprint) |

- **Dữ liệu:** `data/seeds/seeds.jsonl` (418 câu gốc: BLDS 318, BLLĐ 80, LDN 20, LTM 0; đã gitignore). `results/` đã gitignore (`results/examples/summary.md` là kết quả chạy thử).
- **Kế hoạch 1:** xong hẳn (kể cả Task 11B ngày 29/10).
- **Workspace `.superpowers/sdd/`:** giữ lại đến khi viết xong Kế hoạch 2, vì `progress.md` chứa các ruling R1–R18 và các lỗi đã park.
- **Việc để sang Kế hoạch 2** (viết bằng `superpowers:writing-plans`, trước tháng 12):
  - B2, B3, B4; ablation; Gemini Batch API.
  - Đo độ khớp giám khảo – người; đặt độ dài tối thiểu cho câu trích bằng chứng (R14).
  - Sửa lỗi đã park: bảng tổng hợp dùng nhầm điểm khi nhãn bị đổi rồi đổi về như cũ (lọc theo fingerprint trước khi lấy dòng mới nhất).
  - Ghi đầy đủ prompt vào trace của B4.
  - Citation precision hiện tính hits/cited, nên trích dẫn bổ sung hợp lệ nhưng không có trong gold (ví dụ LTM Điều 4 ở case T6, BLLĐ Điều 102 ở L2) bị trừ điểm. Cân nhắc thêm trường `acceptable_citations` (được trích, không bắt buộc). **Phải quyết trước khi đóng băng (30/11), tức trước Kế hoạch 2; không để đến tháng 12.**
  - Bổ sung Nghị định/Thông tư nếu bộ test cần.

## 6. Báo cáo cho Khoa (`vn-legal-verify/docs/managements/`, đã commit 05/11)

- **`KẾ HOẠCH - KLTN.xlsx`**: **file kế hoạch duy nhất** (không tạo bản riêng cho từng tuần; mỗi tuần sửa tại chỗ file này). Cập nhật 30/10:
  - Tuần 12: 100%.
  - Tuần 13: chốt 50% ngày 05/11 (Chương 2 dời sang tuần 14), đã bỏ tô vàng.
  - **Tác giả còn phải điền** (ô vàng, Claude không có bằng chứng để tự điền): mã đề tài `D9`, tuần 8 `E21`/`F21`, tuần 9 `E22`/`F22`.
  - Tuần 14–15: đã điều chỉnh nội dung (tuần 14: thiếu căn cứ, tra sửa đổi LTM, Chương 2, chốt người học Luật).
  - **Không chạy lại `Week 26.10-01.11/_build/update_xlsx.py`:** `WEEK_UPDATES` trong đó đã cũ và sẽ ghi đè phần tác giả sửa tay (ví dụ ô tuần 12). Sửa đúng từng ô bằng openpyxl, rồi so trước và sau để chắc chắn không ô nào khác đổi.
- **`Mid_Term/`:** báo cáo giữa kỳ (docx, pdf, pptx 13 slide), template `Bao_cao_giua_ky_KLTN.docx`, script tạo lại trong `Mid_Term/_build/`.
- **`Week 26.10-01.11/`** (báo cáo tuần, nộp thứ Sáu 30/10; số liệu cập nhật sáng 30/10: 80 case, rà soát pháp lý xong):
  - `Báo cáo tiến độ tuần 26.10-01.11 - KLTN.docx` và `.pdf` (12 trang). Gồm 4 chương: tiến độ và kết quả tuần này, đánh giá so với kế hoạch Khoa, kế hoạch đến khi kết thúc, rủi ro và giải pháp.
  - `Slide báo cáo tiến độ tuần 26.10-01.11 - KLTN.pptx`: 10 slide, cùng thiết kế deck giữa kỳ, script thuyết trình trong speaker notes.
  - `_build/`:
    - `week_content.py`: số liệu dùng chung, `WEEK_UPDATES`.
    - `make_week_docx.py`: gọi lại `Mid_Term/_build/make_docx.py`.
    - `make_week_pptx.js`: chép master và các thành phần của deck giữa kỳ.
    - `update_xlsx.py`.
  - Hai câu đã đề xuất hỏi GVHD:
    1. Thầy có giới thiệu được người học Luật để kiểm bộ test không.
    2. Quy trình "AI soạn nháp – tác giả duyệt – người học Luật kiểm" có chấp nhận được không.
- **Tạo lại các file:**
  - Cần venv có `openpyxl python-docx python-pptx` và `npm i pptxgenjs@3.12.0`. Venv nằm trong scratchpad nên mất sau mỗi phiên; tạo lại bằng `python3 -m venv <dir> && <dir>/bin/pip install openpyxl python-docx python-pptx`.
  - Xuất PDF: `Mid_Term/_build/render.sh in out.pdf` (dùng bộ chuyển đổi x2t của OnlyOffice).
  - Lệnh tạo docx: `python make_week_docx.py ../../Mid_Term/Bao_cao_giua_ky_KLTN.docx <out.docx>` (chạy trong `_build/`).
  - Lệnh tạo pptx: `NODE_PATH=<node_modules> node make_week_pptx.js <out.pptx>`.
- **Báo cáo tuần sau:** tạo thư mục `Week 02.11-08.11/` (chỉ docx, pdf, pptx; **không** chép xlsx) và chép `_build/` của tuần này. Trong `week_content.py`, sửa `PERIOD`, `REPORT_DATE`, `CURRENT_WEEK`, `WEEK_UPDATES` cùng các bảng số liệu; số liệu và nội dung slide trong `make_week_pptx.js` đang viết cứng, nên phải sửa riêng.
- **Lưu ý kỹ thuật:**
  - Bìa docx chỉ đủ chỗ một dòng cho `COVER_LINE`; dòng dài hơn sẽ đẩy bìa sang 2 trang.
  - Trình xem x2t vẫn hiện nhãn "0" trên biểu đồ slide 5. PowerPoint thì ẩn được, nhờ định dạng số `0;-0;;`.
  - Đừng dùng `null` trong dữ liệu chart của pptxgenjs, vì x2t báo lỗi.

## 7. Lưu ý quan trọng

- **Demo PoC có 4 lỗi**, thiết kế chính thức phải tránh lặp lại:
  - B4 được lọc trích dẫn theo danh sách trắng trước khi chấm.
  - Prompt của cổng quyết định nhắc gần nguyên văn các ca bẫy.
  - Kiểm trích dẫn chỉ theo số Điều.
  - 20 case do AI sinh và đã dùng để chỉnh prompt.
- **Bài liên quan:** Nguyen Minh Chi, Mo El-Haj, Nguyen Ha Thanh, Dawn Knight, Paul Rayson. *Cross-Lingual Legal QA for Vietnamese Labour Law: Retrieval, Translation, and Verifier-Guided Correction*. NLLP 2026 at EMNLP 2026, arXiv:2609.27376. Phải trích dẫn và nêu khác biệt trong Chương 2. Đã đọc 05/11: phần Method, kết quả sửa và giới hạn; quét toàn văn không thấy tranh luận đa tác nhân hay từ chối trả lời. Tóm tắt nằm ở `docs/thesis/chuong2_draft.md` mục 2.6. Các TODO trong đề cương không cần sửa.
- **Trích dẫn sai trong đề cương:** tác giả của Self-RAG ghi sai (đúng: Asai, Wu, Wang, Sil, Hajishirzi); lỗi có từ lịch sử chat Gemini và không xuất hiện trong báo cáo đã nộp. 8 tài liệu còn lại trong mục 12 của đề cương đã đối chiếu, chỉ bài NLLP thiếu tên tác giả. **Khi làm danh mục tài liệu tham khảo, lấy từ `chuong2_draft.md`, không chép từ đề cương.**
- **Kho luật** là bản gốc, chưa cập nhật sửa đổi (LDN 2022, 2025; LTM 2017, 2019, 2025; BLLĐ 2025), và **không có Nghị định**.
- **API key Gemini cũ** từng ghi cứng trong code (đã gỡ). Tác giả nói sẽ thu hồi trên Google AI Studio.
- **Chương 2** (trình bày lại phương pháp các bài báo, theo góp ý GVHD 23/08): **có bản nháp 05/11** ở `docs/thesis/chuong2_draft.md`, viết từ bản PDF arXiv; chờ tác giả đọc và sửa. Bảng 2.5 mô tả B2, B3 theo thiết kế: cập nhật khi cài đặt xong.

## 8. Việc tiếp theo (theo thứ tự, cập nhật 05/11)

1. **Tác giả:** duyệt `data/cases/drafts_blds_insufficient.view.md` khi rảnh (đợt này không gấp); điền Excel tuần 8 và tuần 9 (`E21:F22`).
2. **Chương 2:** bản nháp ở `docs/thesis/chuong2_draft.md`, tác giả đọc và sửa (hạn 11/11).
3. Sau khi duyệt BLDS: gộp vào `cases.jsonl`, commit, merge nhánh `week14-insufficient` vào `main`; rồi soạn thiếu căn cứ cho BLLĐ, LDN, LTM (mỗi luật 5), gửi người học Luật kiểm.
4. Quyết định `acceptable_citations`; chia dev/khoá, chạy B0/B1/B1+ trên dev (tuần 15); đóng băng trước 30/11.
5. Viết Kế hoạch 2 (B2, B3, B4) trước tháng 12.
6. **Rủi ro cuối kỳ:** Thầy khó gặp mà GVHD phải ký xác nhận trong 18–22/01/2027. Gửi bản thảo sớm hơn mốc tuần 23 nếu kịp, và hẹn lịch ký từ đầu tháng 1.

## 9. Gợi ý prompt để tiếp tục ở phiên mới

Mở phiên mới tại `Graduation_Thesis/` rồi dán một trong các prompt sau.

- **Tiếp tục bộ test (mặc định):**
  > Tiếp tục KLTN. Đọc `vn-legal-verify/docs/HANDOFF.md`. Soạn nhóm thiếu căn cứ cho BLDS (~7 case) theo mục 4.3, gửi tôi file .view.md để duyệt. Không dùng authoring.py.
- **Sau khi duyệt một đợt:**
  > Tôi đã đọc hết, oke. Đưa vào cases.jsonl, commit, rồi làm đợt tiếp theo trong mục 4.3 của HANDOFF.
- **Nhóm thiếu căn cứ:**
  > Đọc HANDOFF mục 4.3. Soạn nhóm thiếu căn cứ cho BLDS (~7 case) bằng cách rút ngẫu nhiên case cha seed 2026 và xoá dữ kiện quyết định; giải thích dữ kiện nào bị xoá ở mỗi case.
- **Ghi phản hồi của GVHD (qua mail/tin nhắn):**
  > Thầy trả lời: <...>. Cập nhật HANDOFF, spec và file Excel kế hoạch cho phù hợp.
- **Báo cáo tuần sau:**
  > Làm báo cáo tuần 02/11–08/11 (docx, pdf, pptx) trong `docs/managements/Week 02.11-08.11/` và cập nhật file kế hoạch chung `docs/managements/KẾ HOẠCH - KLTN.xlsx`, theo cách làm ở HANDOFF mục 6, số liệu thật từ cases.jsonl và git log.
- **Viết Chương 2:**
  > Đọc HANDOFF và spec. Viết bản nháp Chương 2 (phương pháp Self-RAG, CRAG, CRITIC, Multi-Agent Debate và ánh xạ sang B1+, B2, B3) dựa trên `Đề cương KLTN.md` và lịch sử chat Gemini.
- **Lên Kế hoạch 2:**
  > Đọc HANDOFF mục 5 và spec. Dùng superpowers:writing-plans để viết Kế hoạch 2 cho B2, B3, B4 và ablation.
