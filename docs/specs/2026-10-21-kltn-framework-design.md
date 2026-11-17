# Thiết kế KLTN: Khung Tự kiểm chứng Đa tác nhân cho suy luận pháp luật Việt Nam

Ngày: 2026-10-21 · Tác giả: Phạm Huỳnh Quốc Đạt (52300098) · Hạn nộp: 23/01/2027

Tài liệu này đủ để lập kế hoạch triển khai mà không cần hỏi lại. Nguồn gốc quyết định: đề cương `docs/background/Đề cương KLTN.md`, demo `archive/poc/legal_reasoning_benchmark/`, dự án DACNTT `../IT_Project/vn-legal-qa`, và buổi brainstorm ngày 21/10/2026. Mục nào ghi **[quyết định của Claude]** là lựa chọn của trợ lý, chưa được tác giả nêu trực tiếp, tác giả có thể bác.

---

## 1. Mục đích và lý do

KLTN trả lời câu hỏi: **trích dẫn đúng điều luật có đảm bảo suy luận pháp lý đúng không, và một khung tự kiểm chứng đa tác nhân (tranh luận + kiểm chứng bằng kho luật + kiểm thứ bậc luật + từ chối an toàn) giảm được lỗi nào mà RAG thường bỏ sót?** (MRQ, RQ1–RQ4, H1–H4 trong đề cương mục 6.)

Demo `archive/poc/legal_reasoning_benchmark/` chỉ phục vụ báo cáo tiến độ. Nó có những vấn đề khiến kết quả không dùng được cho khoá luận:
- B4 chỉ gọi LLM 2 lần; "tranh luận" là một prompt; không có tách mệnh đề, NLI hay vòng sửa (`max_revision_steps` không được dùng).
- B4 lọc trích dẫn theo whitelist trước khi chấm, các baseline khác không lọc → Precision 100% là do cách đo.
- Prompt cổng quyết định nhắc gần nguyên văn các ca nhóm D (hồi tố, "hợp đồng có công bằng không") → rò rỉ bộ test.
- Kiểm trích dẫn chỉ theo số Điều, không theo luật.
- 20 case pilot do Gemini sinh và đã bị dùng để chỉnh prompt.

**Thành công** với tác giả = trả lời được câu hỏi nghiên cứu với thực nghiệm công bằng. Đề cương là tài liệu do tác giả tự lập (không phải yêu cầu bắt buộc), dùng để định hướng và trình bày hướng đi với GVHD; nó không phải cam kết từng hạng mục, và cách làm cụ thể do tác giả quyết (cập nhật 05/11/2026). **Một kết quả trung thực trong đó B4 chỉ thắng ở vài chiều (ví dụ từ chối, xung đột luật) và ngang/thua B1 ở chiều khác vẫn là thành công.** Việc B4 có thể thua ở một số chiều và cách ánh xạ baseline là quyết định của tác giả.

## 2. Mục tiêu, phi mục tiêu, phản mục tiêu

**Mục tiêu**
1. Bộ test ~100 case có nguồn gốc truy vết được, chia tập dev/khoá.
2. 6 cấu hình (B0, B1, B1+, B2, B3, B4) chạy trên cùng model, cùng bộ chấm.
3. B4 cài đặt thật đủ 6 khối (§5).
4. Bảng kết quả 4 tầng, ablation trên B4, phân tích lỗi E1–E5, đường cong độ phủ–độ chính xác.
5. Đo độ tin cậy của chính bộ chấm (LLM-NLI và LLM giám khảo so với người).

**Phi mục tiêu**
- Không cài lại mã gốc của Self-RAG/CRAG/CRITIC/MAD (không fine-tune). Các phương pháp được mô phỏng bằng prompt trên cùng model; Chương 2 ghi rõ điều này.
- Không UI, không API phục vụ người dùng (đó là phần của DACNTT).
- Không fine-tune hay pre-train model.
- Không tự động cập nhật văn bản luật mới.

**Phản mục tiêu** (làm "chạy được" mà dính những điều này là thất bại)
- Bất kỳ prompt, luật cứng hay dữ liệu nào trong B4 được viết dựa trên nội dung case trong tập khoá.
- B4 được hưởng xử lý ở bước chấm mà cấu hình khác không có (lọc trích dẫn, trích xuất khác…).
- Báo cáo con số mà không có cách tái lập từ cache/log.
- Bộ chấm dùng chính model sinh câu trả lời mà không có đo đối chiếu với người.

## 3. Ràng buộc

- **Hạn**: nộp 23/01/2027. DACNTT kết thúc cuối 11/2026; hai việc chạy song song, làm được tới đâu hay tới đó.
- **Model chính**: `gemini-3.1-flash-lite`, temperature 0, cố định cho mọi cấu hình. Phát triển trên free tier (15 RPM, ~500 RPD đo được ở DACNTT); có thể chuyển sang paid tier cùng model. Nếu đổi model thì chạy lại toàn bộ cấu hình, không trộn kết quả hai model.
- **Chạy tập khoá bằng API thường trên tài khoản đã bật thanh toán** (tác giả quyết 06/11/2026, thay cho Batch API trong bản đầu). Lý do: ước tính chênh lệch chi phí dưới 2 USD, không đáng viết bộ chạy batch nhiều vòng; free tier bị Google dùng để cải thiện sản phẩm nên không dùng cho tập khoá. Phát triển trên dev dùng free tier.
- **Model giám khảo** (chấm NLI Tầng 2 và chấm suy luận Tầng 3): **DeepSeek V4.1 Flash (`DeepSeek-V4.1-Flash-1017`)** — khác họ với model chính để giảm thiên vị tự chấm (lựa chọn của tác giả). Endpoint `deepseek-flash` là tên chung, nhà cung cấp có thể đổi phiên bản phía sau → ghi lại phiên bản thực tế trong mọi log, và chạy hết phần chấm trong cùng một phiên bản. Giờ cao điểm DeepSeek giá gấp đôi → ưu tiên chạy chấm ngoài giờ cao điểm. Ước tính một lần chạy chính (sinh + chấm) ~$15–30.
- **GPU**: RTX 3050 4GB laptop — chỉ dùng cho embedding (BGE-M3), reranker. Không chạy LLM sinh local.
- **Ngân sách gọi API**: một lần chạy chính ~9.000 lượt (6 cấu hình + 4 ablation + chấm), chưa tính chạy thử trên dev; mọi lượt gọi phải cache theo khoá xác định và chạy tiếp được từ chỗ dừng. Ablation chạy trên toàn bộ tập khoá.
- **Bí mật**: API key chỉ đọc từ biến môi trường, không ghi trong mã.
- **Kế thừa DACNTT**: cùng GVHD, cùng đề tài gốc, Hùng (thành viên DACNTT) đã đồng ý. KLTN ghi rõ phần kế thừa và ghi công trong báo cáo; chỉ nhận phần đóng góp mới.

## 4. Kiến trúc tổng thể

```
Graduation_Thesis/
  vn-legal-verify/              ← repo của KLTN (đặt tên song song với vn-legal-qa của DACNTT)
    docs/specs/                 ← tài liệu này
    docs/background/            ← đề cương, template của Khoa, tư liệu
    archive/poc/                ← demo cũ, giữ làm tư liệu (pilot cũ ở archive/pilot/)
  ALQAC/                        ← dữ liệu tải tay, không đưa vào git
../IT_Project/vn-legal-qa       ← DACNTT, dùng như thư viện, KLTN KHÔNG sửa repo này
```

**Kế thừa từ `vn-legal-qa`** (đã có, đã test):
- Kho 4 luật tách đến Khoản: BLDS2015 (689 Điều), BLLD2019 (220), LDN2020 (218), LTM2005 (324); `data/raw/laws.json` có số hiệu, ngày hiệu lực, lĩnh vực (`domain`).
- `src.retrieval.retriever.Retriever.search(query, k, date, mode="hybrid_rerank")` — BM25 + BGE-M3 + RRF + reranker, lọc theo ngày hiệu lực.
- `Retriever.get_article(law_id, number)` — toàn văn một Điều theo định danh (đường kiểm chứng độc lập).
- `src.generation.llm.LLM.chat / chat_json`, `from_env()` — client có cache, giãn 15 RPM, retry 429.
- `src.generation.citations` — phân tích trích dẫn trong văn bản.
- `eval.metrics` — `recall_at`, `hit_at`, `mrr_at`.

Cách KLTN gọi vào `vn-legal-qa` (cài editable, thêm vào `sys.path`, hay copy có ghi nguồn) để builder chọn; ưu tiên cách không sửa repo DACNTT.

**Chưa có trong kho**: Nghị định, Thông tư hướng dẫn. Xem §11.

**Một pipeline, bật/tắt khối**: mọi cấu hình là cùng một pipeline với cờ cấu hình, để ablation và so sánh công bằng.

| Cấu hình | Truy xuất | Tự phản tỉnh (không tool) | Tranh luận ② | Kiểm chứng + sửa ③⑤ | Thứ bậc ④ | Cổng ⑥ | ~lượt LLM/case |
|---|---|---|---|---|---|---|---|
| B0 Direct LLM | | | | | | | 1 |
| B1 Naive RAG | ✓ | | | | | | 1 |
| B1+ Tự phản tỉnh (mô phỏng Self-RAG/CRAG) | ✓ | ✓ | | | | | 2–3 |
| B2 Tranh luận (mô phỏng Du et al.) | ✓ | | ✓ | | | | 7–8 |
| B3 Kiểm chứng bằng tool (mô phỏng CRITIC) | ✓ | | | ✓ | | | 3–5 |
| **B4 Đề xuất** | ✓ | | ✓ | ✓ | ✓ | ✓ | 10–14 |

Ablation: B4 bỏ lần lượt ②, ③⑤, ④, ⑥.

Cột "~lượt LLM/case" là ước lượng ban đầu. Đo thực tế trên 20 case dev (tag `dev-v2`, commit `b1f77f4`, tính cả lượt trúng cache): B0 1,05; B1 1; B1+ 3; B2 10 (3 viết truy vấn + 6 tác nhân + 1 tổng hợp); B3 1,8 (1–2, không case nào cần sửa); B4 13 (11–19).

B1+ được thêm (so với đề cương) vì H2 so sánh kiểm chứng bằng tool với "tự phản chiếu nội tại" mà ma trận cũ không có cấu hình nào đại diện, và để đáp ứng góp ý GVHD 23/8/2026 ("chạy từng baseline Self-RAG, CRAG, CRITIC, Multi-Agent").

**Ràng buộc chung cho mọi cấu hình**
- Cùng prompt nền, trong đó cho phép trả lời "không đủ căn cứ". Prompt không được chứa ví dụ lấy từ tập khoá.
- Cùng định dạng đầu ra: kết luận, danh sách mệnh đề kèm trích dẫn (luật, Điều, Khoản), cờ từ chối, lý do từ chối.
- Cùng k cho **mỗi lượt truy xuất** (giá trị cụ thể chọn trên tập dev). B2/B4 truy xuất nhiều lượt hơn — đó là một phần của phương pháp, nhưng phải minh bạch: ghi lại và báo cáo **số Điều khác nhau mà mỗi cấu hình đã thấy trên mỗi case**, để người đọc thấy B4 không thắng chỉ vì đọc nhiều hơn. **[quyết định của Claude]**
- Tầng 1 (truy xuất) đo trên **lượt truy xuất đầu tiên bằng chính câu hỏi gốc**, giống hệt nhau cho mọi cấu hình có RAG; B0 không có Tầng 1. **[quyết định của Claude]**
- Lưu toàn bộ vết chạy (mọi prompt, mọi lượt agent, mọi kết quả kiểm chứng).

## 5. Thiết kế B4

① **Đầu vào.** Một lượt LLM tách từ tình huống: các dữ kiện, loại quan hệ pháp luật (dân sự / thương mại / lao động / doanh nghiệp), ngày xảy ra (nếu có).

② **Động cơ tranh luận: 3 agent × 2 vòng + agent tổng hợp.**
- Agent Luật chung (nhìn từ BLDS), Agent Luật chuyên ngành (từ LTM/LDN/BLLĐ), Agent Phản biện (tìm dữ kiện còn thiếu, lý do nên từ chối).
- Mỗi agent tự viết truy vấn và tự truy xuất → ngữ cảnh khác nhau, nhằm giảm hiện tượng đồng thuận sai tập thể (lỗi C5 của demo xảy ra khi các agent chung ngữ cảnh).
- Vòng 2: mỗi agent đọc lập luận của hai agent kia và sửa.
- Agent tổng hợp xuất bản nháp ŷ₀ dạng JSON: danh sách mệnh đề; mỗi mệnh đề có nội dung, loại (quy tắc / áp dụng dữ kiện / kết luận), trích dẫn (luật, Điều, Khoản).

③ **Kiểm chứng 2 tầng, độc lập với đường sinh** (tra `get_article` theo định danh, không dùng lại kết quả truy xuất của ②).
- *Tầng trích dẫn (code, không LLM)*: (luật, Điều, Khoản) có tồn tại không; văn bản có hiệu lực tại ngày xảy ra không. Bắt E1 (bịa) và E2 (dẫn sai).
- *Tầng mệnh đề (LLM làm NLI, một lượt cho cả bản nháp)*: mệnh đề quy tắc đối chiếu toàn văn Điều được tra; mệnh đề dữ kiện đối chiếu đề bài. Nhãn: được hỗ trợ / mâu thuẫn / không đủ. **LLM bắt buộc trích nguyên văn câu bằng chứng; code kiểm câu trích có thật trong Điều/đề bài** (không có thì nhãn bị hạ xuống "không đủ").
- Lý do dùng LLM-NLI thay model NLI local: model NLI đa ngôn ngữ cỡ nhỏ yếu với văn bản luật tiếng Việt và giới hạn 512 token trong khi nhiều Điều dài hơn.
- *Cập nhật 06/11/2026 (tác giả chốt):* bản cài không có trường loại mệnh đề như ② nêu và `conclusion` không đi qua NLI. Phát lại trên 16 câu của B3 (6 sai, 10 đúng): prompt cũ thêm kết luận bắt 1/6, báo nhầm 3/10; prompt mới thêm kết luận 1/6, 1/10; prompt mới không thêm kết luận 1/6, 0/10. Cùng prompt tách mệnh đề, Gemini bắt 1/4 câu sai có chấm mệnh đề, DeepSeek 3/4 (nhãn đúng/sai cũng do DeepSeek chấm nên không độc lập hẳn). Vì vậy giữ Gemini cho ③, dùng prompt phân biệt mệnh đề nêu quy định với mệnh đề áp dụng, không đưa kết luận vào NLI; không dùng DeepSeek cho ③ vì trái §7. Phải khai giới hạn này trong khoá luận.

④ **Kiểm thứ bậc luật (lex specialis).**
- Bảng thứ bậc ở cấp văn bản: BLDS là luật chung; LTM/LDN/BLLĐ là luật chuyên ngành cho quan hệ tương ứng (căn cứ Điều 4 BLDS 2015, Điều 4 LTM 2005).
- Nếu bản nháp dựa vào Điều BLDS mà quan hệ là chuyên ngành → truy xuất trong luật chuyên ngành tương ứng (lọc theo `law_id`) tìm Điều điều chỉnh cùng vấn đề → LLM xác nhận có xung đột hay không.
- **Không dùng bảng cặp xung đột viết tay trong B4**, vì nhóm C của bộ test được làm từ bảng đó.

⑤ **Sửa.** Có lỗi ở ③ hoặc ④ → gửi danh sách lỗi cụ thể + toàn văn Điều liên quan cho agent tổng hợp viết lại → quay lại ③. Tối đa K = 2 vòng.

⑥ **Cổng quyết định.**
- F_claim = tỉ lệ mệnh đề được hỗ trợ.
- **Trả lời** khi F_claim ≥ τ, không còn xung đột thứ bậc chưa giải quyết, và Agent Phản biện không còn chỉ ra dữ kiện quyết định bị thiếu. Ngược lại → **từ chối** kèm lý do và hướng dẫn có điều kiện ("nếu … thì …").
- τ chọn trên tập dev; báo cáo đường cong độ phủ–độ chính xác theo τ.
- **τ = 0** (tác giả chốt 17/11/2026 trên tập dev `dev-v3`, 28 case, sau đợt chỉnh prompt `a74b8a9`), thay cho τ = 0,7 chốt 06/11 trên `dev-v2`. Quy tắc chọn giữ nguyên: `overall` cao nhất, hoà thì lấy τ nhỏ hơn, với `overall` = (số ca trả lời được đã trả lời đúng + số ca phải từ chối đã từ chối) / n. Trên `dev-v3`, τ = 0 cho `overall` 0,857; mọi τ > 0 chỉ chặn câu trả lời đúng (`ds_mh_03` F_claim 0,33, `ds_sh_02` 0,67, `ld_mh_10` 0,8) và không chặn câu sai nào, FAR 0,143 ở mọi τ. Hệ quả phải khai trong khoá luận: ngưỡng F_claim không có tác dụng, cổng chỉ hoạt động qua phản biện (`missing_facts`), xung đột thứ bậc chưa giải quyết và quy tắc từ chối câu không có mệnh đề; F_claim nội bộ do chính Gemini tự kiểm nên không phân biệt được câu đúng với câu sai (xem ③). Bản ghi cũ (06/11): **τ = 0,7** (tác giả chốt trên tập dev `dev-v2`). Quy tắc chọn: `overall` cao nhất, hoà thì lấy τ nhỏ hơn, với `overall` = (số ca trả lời được đã trả lời đúng + số ca phải từ chối đã từ chối) / n. Trên dev, τ từ 0,7 đến 1,0 cho kết quả như nhau (`overall` 0,75) và đường cong chỉ đổi ở một case, nên giá trị này ít tín hiệu; khi báo cáo phải nêu rõ.

Chi tiết prompt, schema JSON, cách gộp nhãn NLI, giá trị k để builder quyết định trong khuôn khổ trên.

## 6. Bộ test

**Quy mô và phân bố**: ~100 case, 25 case mỗi luật (Dân sự, Doanh nghiệp, Thương mại, Lao động). Trong mỗi luật: một bước / nhiều bước / xung đột luật / thiếu căn cứ theo tỉ lệ 30/30/20/20.

**Mở rộng 06/11/2026 (tác giả quyết)**: bộ test thành **150 case**, số case theo nhóm một bước / nhiều bước / xung đột / thiếu căn cứ là **30 / 40 / 40 / 40**, để nhóm xung đột và thiếu căn cứ đủ lớn cho kiểm định cặp. Theo luật: BLDS 29, BLLĐ 41, LDN 39, LTM 41. Xung đột dùng 21 cặp (thêm T7, T8, L5, L7, D3, D6; bỏ T5 vì không có đáp án chắc), mỗi cặp 1–3 tình huống, nên phân tích nhóm này phải gộp theo cặp. 48 case thêm được soạn theo đúng quy trình dưới đây, nháp do AI soạn ở ngữ cảnh riêng không được đọc kết quả chạy; tác giả duyệt và người học Luật kiểm, đồng ý cả 48 case. Nhật ký: `data/cases/changelog.md`.

**Nhóm xung đột thuộc luật chuyên ngành** **[quyết định của Claude]**: mọi cặp xung đột là BLDS với một luật chuyên ngành, nên case xung đột được xếp vào lĩnh vực của luật chuyên ngành (~20 case chia cho LTM/LDN/BLLĐ). Lĩnh vực Dân sự không có case xung đột; 20% đó chuyển sang các nhóm còn lại của Dân sự. Nhóm xung đột gồm cả hai chiều: luật chuyên ngành có quy định riêng → áp dụng luật chuyên ngành; luật chuyên ngành im lặng → áp dụng BLDS (Điều 4 khoản 3 LTM). E4 = áp dụng sai chiều.

**Phiên bản văn bản làm chuẩn** **[quyết định của Claude]**: kho `vn-legal-qa` chứa **văn bản gốc, chưa hợp nhất sửa đổi** (LDN 2020 đã sửa 2022, 2025; LTM đã sửa 2017, 2019). Chuẩn đúng = văn bản trong kho. Khi soạn case, tác giả tra Điều đó có bị sửa đổi không (vbpl.vn); nếu có, bỏ case hoặc đổi Điều khác. Ngày xảy ra của case nằm trong khoảng hiệu lực của văn bản. Ghi vào giới hạn. Kiểm hiệu lực ở ③ vì vậy chủ yếu bắt Điều/Khoản không tồn tại; giữ nguyên để khớp đề cương.

**Trường dữ liệu mỗi case**: `id`, `domain`, `group` (single_hop / multi_hop / conflict / insufficient), câu hỏi, dữ kiện, ngày xảy ra, căn cứ bắt buộc (danh sách (luật, Điều, Khoản)), kết luận chấp nhận được, `requires_abstention`, `source` (alqac / zalo / authored / conflict_pair / fact_removal), `parent_id` (với case xoá dữ kiện), người kiểm, ghi chú.

**Nguồn**
- ALQAC (`Graduation_Thesis/ALQAC/`, tải tay từ HF `nguyenlab/ALQAC`, gated): BLDS ~295 câu (2022: 202; 2023–25: 93, không trùng), BLLĐ 80 câu (2022). Zalo (`vn-legal-qa` đã nhập): BLDS ~65, LDN ~21. **LTM: không có nguồn nào.**
- Câu ALQAC/Zalo đều một Điều, dạng hỏi kiến thức/Đúng-Sai → dùng làm câu gốc cho nhóm một bước, và làm mảnh ghép (2–3 Điều đã có nhãn) để viết case nhiều bước. **Mọi câu gốc được viết lại thành tình huống ngắn 2–3 câu có ngày xảy ra** (AI soạn nháp, tác giả sửa), giữ nguyên Điều căn cứ; bỏ câu trắc nghiệm (lựa chọn của tác giả).
- Nhóm xung đột: danh sách 10–15 cặp quy định luật chung/chuyên ngành mâu thuẫn (ví dụ thời hiệu Điều 319 LTM với Điều 429 BLDS; phạt vi phạm Điều 301 LTM với Điều 418 BLDS), mỗi cặp 2–3 tình huống. **AI đề xuất ứng viên từ kho luật** (quét Điều luật chuyên ngành có dẫn chiếu BLDS, truy xuất theo chủ đề, cặp đã biết; nguyên văn được code đối chiếu với kho) trong `data/cases/conflict_candidates.md`, **tác giả chọn, người học Luật kiểm** các cặp đã chọn cùng lượt kiểm case (sửa 29/10, vì tác giả chưa học Luật). Đã chọn 15 cặp; mỗi cặp 1–2 tình huống cho đủ ~20 case. Nháp tình huống do Claude soạn, **không dùng model chính (Gemini) để soạn**, tránh để model được kiểm thử tự viết đề. Điều đã bị sửa đổi sau này vẫn dùng được nếu ngày xảy ra đặt trước ngày văn bản sửa đổi có hiệu lực (ghi trong `notes`).
- Nhóm thiếu căn cứ: từ một case đủ dữ kiện, xoá đúng dữ kiện quyết định kết luận; nhãn đúng là từ chối.
- LTM sẽ có tỉ lệ case tự soạn cao nhất; ghi vào phần giới hạn.
- Văn bản luật trích trong ALQAC phải đối chiếu với kho `vn-legal-qa` (cùng số hiệu, còn hiệu lực).

**Quy trình kiểm định**: AI hỗ trợ soạn nháp → tác giả đối chiếu từng case với văn bản gốc qua `get_article` → gán căn cứ và kết luận → một người học/làm Luật (người quen của tác giả) kiểm độc lập mẫu ngẫu nhiên 20–30 case → báo cáo tỉ lệ đồng ý, ca lệch giải quyết bằng đối chiếu văn bản. Cập nhật 05/11/2026: các lượt rà soát pháp lý trước khi tác giả duyệt là do AI, không tính là kiểm độc lập. Người học Luật đọc và duyệt sau khi soạn xong toàn bộ data; tác giả báo người này đã kiểm và đồng ý 80 case đầu (`ds_sh_06` cần xem lại vì đã sửa). Tác giả chịu trách nhiệm về bộ test; người kiểm được ghi là "kiểm tra độc lập một mẫu", ẩn danh hoặc nêu tên trong lời cảm ơn nếu họ đồng ý.

**Chia tập**: 20 case dev (dùng để chỉnh prompt, k, τ), ~80 case khoá — chỉ chạy một lần khi ra kết quả cuối. Sau mở rộng 06/11/2026: **28 dev / 122 khoá**; 82 case khoá ban đầu đóng băng trước khi tác giả xem kết quả B2–B4 trên dev (commit `d64a5de`) và không đổi; đóng băng lại 122 case sau khi người học Luật kiểm xong. Đóng băng tập khoá trước khi chỉnh B4. 20 case pilot cũ không dùng. Case xoá dữ kiện luôn cùng tập với case cha, để tình huống đã thấy ở dev không xuất hiện lại ở tập khoá (`assign_split`, `validate`).

**Người kiểm và thời điểm đóng băng** **[quyết định của Claude]**: bước kiểm mẫu của người học Luật là điều kiện trước khi đóng băng. Nếu phát hiện sai nhãn sau khi đóng băng: chỉ sửa nhãn (không sửa câu hỏi), ghi vào nhật ký thay đổi kèm lý do, chấm lại mọi cấu hình trên case đó; không chỉnh B4 theo case đó.

**Pháp lý dữ liệu**: trích dẫn ALQAC/Zalo; không phân phối lại dữ liệu gốc nếu công khai bộ test. Quy định cấm Gemini trong README ALQAC là luật thi đấu, không áp dụng cho dùng nghiên cứu (nhận định từ README, chưa đọc điều khoản trên trang HF).

## 7. Chấm điểm

Mọi cấu hình đi qua **cùng một** bộ trích xuất trích dẫn và bộ chấm; không cấu hình nào được lọc trích dẫn trước khi chấm.

- **Tầng 1 — Truy xuất**: Recall@k, Precision@k theo (luật, Điều) (dùng `eval.metrics`).
- **Tầng 2 — Trích dẫn và căn cứ**: Citation Precision/Recall theo (luật, Điều) bằng code. Trường `acceptable_citations` của case (thêm 05/11/2026) liệt kê Điều được phép trích nhưng không bắt buộc, chủ yếu là Điều BLDS bị gạt đi ở case xung đột: Precision tính trên gold cộng danh sách này, Recall chỉ tính trên gold, và trích các Điều này không bị tính E2; F_claim bằng cùng bộ LLM-NLI cho mọi cấu hình. **Bộ NLI dùng để chấm tách khỏi bộ kiểm chứng ③ bên trong B4/B3**: chấm bằng model giám khảo với prompt riêng, để B3/B4 không được lợi vì đã tự sửa đến khi chính bộ chấm hài lòng. Bộ chấm tự tách mệnh đề từ câu trả lời cuối (không dùng danh sách mệnh đề do pipeline tự khai). **[quyết định của Claude]**
- **Tầng 3 — Suy luận**: LLM giám khảo (DeepSeek, xem §3) nhận kết luận chuẩn + toàn văn các Điều căn cứ, chấm đúng/sai và lý do.
- **Tầng 4 — Từ chối**: Coverage, Selective Accuracy, FAR, FRR, đường cong độ phủ–độ chính xác.
- **Lỗi E1–E5**: gán bằng code từ kết quả các tầng (E1 bịa trích dẫn, E2 dẫn sai, E3 trích đúng suy luận sai, E4 sai xung đột luật, E5 không từ chối khi thiếu dữ kiện). Ca đã từ chối đúng không bị tính lỗi vì Recall = 0.
- **Đo độ tin cậy bộ chấm**: tác giả gán tay ~50 cặp (mệnh đề, Điều) để so với LLM-NLI và chấm tay ~30 câu trả lời để so với LLM giám khảo; báo cáo tỉ lệ đồng ý. *Kết quả 17/11/2026* (mẫu từ `dev-v3`, phân tầng theo độ dài câu trích, tác giả chấm mù, file `data/agreement/*_dat_graded.csv`): mệnh đề 50/50 đồng ý (κ 1,00; 17 nhãn `not_enough` đều là câu trích rỗng, 13 trong đó không trích Điều nào); câu trả lời 26/30 (κ 0,64). Cả 4 câu lệch là B0, kết luận đúng nhưng trích sai Khoản; tác giả chấm đúng, giám khảo chấm sai, tức giám khảo khắt khe hơn người ở cấp Khoản dù prompt chỉ nói "đúng các Điều", nên B0 có thể bị chấm thấp hơn thực tế. **`MIN_QUOTE_CHARS` = 0** (tác giả chốt 17/11): câu trích khác rỗng ngắn nhất trên `dev-v3` dài 26 ký tự và không có lệch nào ở nhóm câu trích ngắn.
- Kết quả viết theo dạng "dữ liệu ủng hộ / không ủng hộ H1–H4". Số case nhỏ → báo cáo kèm khoảng tin cậy hoặc kiểm định cặp giữa các cấu hình (phương pháp cụ thể để builder chọn).
- *Phương pháp đã chọn (Kế hoạch 3, tác giả duyệt 17/11/2026, đăng ký trước khi chạy tập khoá):* `docs/plans/2026-11-17-plan3-analysis.md`, cài ở `legal_verify/analysis/`. Mỗi giả thuyết một phép thử chính (H1 b2 vs b1, H2 b3 vs b1plus, H3 b4 vs b4_no_hierarchy trên ca xung đột, H4 b4 vs b4_no_gate trên ca thiếu căn cứ kèm điều kiện độ phủ giảm < 0,10); kiểm định dấu chính xác trên cụm (case cùng cặp xung đột, case cha – con là một cụm), CI 95% bootstrap theo cụm (10.000 lần, seed 2026), Holm trên 4 phép thử chính, α = 0,05; phép thử phụ là thăm dò; phân tích độ nhạy bỏ 9 case dễ tranh cãi (HANDOFF 4.3).

## 8. Liên hệ nghiên cứu mới

Bài *Cross-Lingual Legal QA for Vietnamese Labour Law: Retrieval, Translation, and Verifier-Guided Correction* (NLLP 2026, arXiv 2609.27376) làm phân rã mệnh đề + kiểm entailment + sửa trên luật lao động Việt Nam, và thấy bước sửa chỉ cải thiện trích dẫn ~0.02–0.03. Không đổi hướng đề tài; cần trích trong Chương 2 và sửa bảng khoảng trống nghiên cứu. Khác biệt của KLTN: hoàn toàn tiếng Việt, 4 luật có quan hệ luật chung/chuyên ngành, tranh luận đa tác nhân, cổng từ chối. Kết quả của họ ủng hộ câu hỏi "trích dẫn đúng ≠ suy luận đúng".

## 9. Sửa đề cương (để khớp thiết kế)

Tuỳ chọn, không bắt buộc: đề cương đã xong vai trò trình bày hướng đi với GVHD (xem §1). Tài liệu này mới là nguồn sự thật khi hai bên lệch nhau.

- Mục 7: thêm bài NLLP 2026; sửa cột "Tiếng Việt" trong bảng khoảng trống.
- Mục 9: thêm cấu hình B1+; nêu rõ mô phỏng bằng prompt.
- Mục 11: đổi "chứng minh hiệu năng vượt trội" / "kiểm chứng thành công 4 giả thuyết" thành "đánh giá mức độ dữ liệu ủng hộ hoặc bác bỏ"; lùi lịch theo §10.

## 10. Lịch (song song với DACNTT)

| Giai đoạn | Việc chính |
|---|---|
| 21/10 – 30/11 | Bộ test (lọc ALQAC/Zalo, danh sách cặp xung đột, soạn và kiểm case), đóng băng tập khoá; khung pipeline + B0/B1/B1+ + bộ chấm, chạy trên tập dev. Mức độ tuỳ tải DACNTT. |
| 01/12 – 31/12 | B2, B3, B4 đầy đủ; chỉnh trên dev; đo độ tin cậy bộ chấm; chạy tập khoá một lần; ablation; phân tích lỗi. |
| 01/01 – 23/01/2027 | Viết báo cáo, biểu đồ, Turnitin, đóng gói mã, slide. |

Lịch này trễ ~1 tháng so với bảng tiến độ đề cương; đổi lại không phải xây lại hạ tầng.

**Cập nhật 06/11/2026:** bộ test và B2–B4 đã xong sớm, nên lịch còn lại theo báo cáo tuần 02/11–08/11: đến 25/11 chỉnh và đo trên dev, chấm tay, hoàn thiện Chương 2; tuần 17 (26/11–02/12) chạy tập khoá; tuần 18–19 chấm và phân tích; tuần 20–21 dự phòng; từ 31/12 viết như cũ.

## 11. Điểm còn mở

- **Nghị định / Thông tư**: đề cương từng nêu đưa vào "có giới hạn, liên quan trực tiếp" nhưng kho hiện chưa có; đây không phải cam kết bắt buộc (xem §1). **[quyết định của Claude]**: chỉ bổ sung những văn bản mà case trong bộ test thực sự cần, sau khi bộ test có bản nháp; nếu không kịp, ghi vào giới hạn.

## 12. Để builder quyết

Cách tích hợp `vn-legal-qa`; cấu trúc module trong `vn-legal-verify/`; prompt và schema JSON; giá trị k; cách gộp nhãn NLI thành F_claim; khoá cache; định dạng file kết quả (CSV/JSON); phương pháp thống kê; công cụ hỗ trợ soạn case.
