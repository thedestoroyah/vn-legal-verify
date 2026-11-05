"""Nội dung dùng chung cho báo cáo giữa kỳ KLTN (docx, xlsx, pptx) để ba file khớp số liệu và lịch."""
from datetime import date, timedelta

START = date(2026, 8, 6)  # Khoa: SV thực hiện đề tài từ 06/08/2026
DEADLINE = date(2027, 1, 23)
REPORT_DATE = "21/10/2026"

STUDENT = "Phạm Huỳnh Quốc Đạt"
MSSV = "52300098"
ADVISOR = "PGS.TS. Lê Anh Cường"
TITLE_VI = ("Nghiên cứu và đề xuất Khung Tự kiểm chứng Đa tác nhân nhằm giảm thiểu Hallucination "
            "của Mô hình Ngôn ngữ Lớn trong suy luận văn bản quy phạm pháp luật Việt Nam")
TITLE_EN = ("A Multi-Agent Self-Verification Framework for Mitigating Large Language Model "
            "Hallucination in Vietnamese Statutory Legal Reasoning")

# (tuần, công việc cần làm, công việc đã làm, % hoàn thành hoặc None, mốc?, cần SV xác nhận?)
WEEKS = [
    (1, "Thống nhất tên đề tài và phạm vi với GVHD trên ELIT; khảo sát hướng nghiên cứu kiểm chứng LLM trong pháp lý",
        "Chốt đề tài trong cụm 4 luật: BLDS 2015, LDN 2020, LTM 2005, BLLĐ 2019", 1.0, False, True),
    (2, "Viết đề cương chi tiết (mục 1–12); thử nghiệm sơ bộ tính khả thi",
        "Hoàn thành đề cương: MRQ, RQ1–RQ4, giả thuyết H1–H4; pilot 20 tình huống phát hiện ca C5 (xung đột thời hiệu LTM–BLDS)", 1.0, False, False),
    (3, "Trình bày đề cương với GVHD; tổng quan tài liệu",
        "GVHD góp ý (23/08): chạy từng baseline Self-RAG, CRAG, CRITIC, Multi-Agent và trình bày lại phương pháp các bài báo; đọc và tóm tắt 8 bài báo nền tảng", 1.0, False, False),
    (4, "Cài đặt bản demo 5 cấu hình B0–B4 để hiểu từng phương pháp",
        "Demo legal_reasoning_benchmark: 5 pipeline B0–B4 trên Gemini 3.1 Flash-Lite, bộ đánh giá đa tầng, xuất CSV (26/08)", 1.0, False, False),
    (5, "Chạy thực nghiệm demo, phân tích kết quả lần 1",
        "Chạy lượt 1, phát hiện FAR của B0–B3 = 100% và lỗi định dạng CSV", 1.0, False, True),
    (6, "Hiệu chỉnh B4 (Decision Gate, Safe Abstention); xây bộ chấm có căn cứ",
        "Chạy lượt 2–3; bổ sung Grounded Legal Judge (NLI neo văn bản luật), mở rộng corpus demo lên 28 điều", 1.0, False, False),
    (7, "BÁO CÁO GIỮA KỲ theo kế hoạch Khoa (16/09–30/09/2026)",
        "Tổng kết demo; ghi nhận các hạn chế của demo cần khắc phục ở bản chính thức", 1.0, True, True),
    (8, "BÁO CÁO GIỮA KỲ theo kế hoạch Khoa (16/09–30/09/2026)",
        "", None, True, True),
    (9, "Chuẩn bị kho dữ liệu 4 luật dùng chung với DACNTT", "", None, False, True),
    (10, "Lập kế hoạch triển khai bản chính thức; xây kho dữ liệu luật",
        "Lập kế hoạch triển khai (08/10); kho 4 luật 1.451 Điều, 4.167 đoạn cấp Khoản, chỉ mục ChromaDB (kế thừa DACNTT Sprint 1)", 1.0, False, False),
    (11, "Truy xuất lai; chốt thiết kế chính thức; cài đặt nền tảng thực nghiệm",
        "Truy xuất Hybrid + Rerank Hit@5 = 0,904 (DACNTT Sprint 2); chốt tài liệu thiết kế; repo vn-legal-verify: B0/B1/B1+, bộ chấm 4 tầng, 148 test; nhập 418 câu gốc ALQAC/Zalo; cập nhật đề cương", 0.9, False, False),
    (12, "Báo cáo giữa kỳ với GVHD; chạy thử đầu-cuối với API thật (Gemini + DeepSeek) trên 3 case mẫu; lập danh sách 10–15 cặp quy định xung đột luật chung – luật chuyên ngành; chọn câu gốc cho nhóm một bước", "", None, True, False),
    (13, "Soạn ~30 case một bước (viết lại câu gốc thành tình huống có ngày), đối chiếu văn bản gốc; viết Chương 2 (phương pháp các bài báo nền tảng – theo góp ý GVHD)", "", None, False, False),
    (14, "Soạn ~30 case nhiều bước (ghép 2–3 Điều) và ~20 case xung đột luật (ưu tiên Luật Thương mại)", "", None, False, False),
    (15, "Soạn ~20 case thiếu căn cứ (xoá dữ kiện quyết định); kiểm tra hợp lệ; chia tập dev 20 / tập khoá ~80; chạy B0, B1, B1+ trên tập dev", "", None, False, False),
    (16, "Người học Luật kiểm độc lập mẫu 20–30 case, sửa nhãn; viết Kế hoạch 2 (B2, B3, B4)", "", None, False, False),
    (17, "ĐÓNG BĂNG TẬP KHOÁ (trước 30/11); cài B2 – tranh luận đa tác nhân (3 tác nhân × 2 vòng)", "", None, True, False),
    (18, "Cài B3 (kiểm chứng bằng công cụ) và B4 khối 1–3 (tách dữ kiện, tranh luận, kiểm chứng 2 tầng)", "", None, False, False),
    (19, "B4 khối 4–6 (thứ bậc luật, vòng sửa K = 2, cổng quyết định); chỉnh prompt, k, τ trên dev; chấm tay 50 cặp NLI + 30 câu trả lời để đo độ khớp giám khảo – người", "", None, False, False),
    (20, "Chạy tập khoá 6 cấu hình (Gemini Batch API) và 4 biến thể ablation; chấm điểm", "", None, True, False),
    (21, "Hoàn tất chấm điểm; phân tích lỗi E1–E5; kiểm định thống kê; vẽ biểu đồ", "", None, False, False),
    (22, "Viết Chương 1–3 (tổng quan, cơ sở lý thuyết, phương pháp)", "", None, False, False),
    (23, "Viết Chương 4–5 (thực nghiệm, kết luận); gửi bản thảo đầy đủ cho GVHD góp ý", "", None, False, False),
    (24, "Sửa theo góp ý; kiểm tra Turnitin; đóng gói source_code + readme.txt; GVHD ký xác nhận (18–22/01)", "", None, False, False),
    (25, "NỘP BÁO CÁO CUỐI KỲ trước 23:59 ngày 23/01/2027 (Turnitin + hệ thống KLTN + ELIT; 03 cuốn in)", "", None, True, False),
]

AFTER = [
    ("15/02 – 20/02/2027", "Gặp và báo cáo GV phản biện"),
    ("01/03 – 06/03/2027", "Bảo vệ trước Hội đồng KLTN"),
    ("07/03 – 06/04/2027", "Chỉnh sửa (nếu có) và nộp cuốn báo cáo mạ vàng về Khoa"),
]


def week_range(n):
    """Trả (ngày bắt đầu, ngày kết thúc) của tuần n (tuần 7 ngày, tính từ START)."""
    s = START + timedelta(days=7 * (n - 1))
    return s, s + timedelta(days=6)


def fmt(d):
    return d.strftime("%d/%m/%Y")


CONFIGS = [
    ("B0", "Direct LLM", "Không truy xuất, trả lời trực tiếp", "Đối chứng gốc", "1"),
    ("B1", "Naive RAG", "Truy xuất lai + sinh một lượt", "RAG truyền thống", "1"),
    ("B1+", "Tự phản tỉnh nội tại", "Mô hình tự chấm độ liên quan/độ hỗ trợ rồi tự sửa, không dùng công cụ", "Self-RAG, CRAG (mô phỏng bằng prompt)", "2–3"),
    ("B2", "Tranh luận đa tác nhân", "3 tác nhân × 2 vòng, chưa có tầng kiểm chứng", "Multi-Agent Debate (Du et al.)", "7–8"),
    ("B3", "Kiểm chứng bằng công cụ", "Một tác nhân + tra kho luật + sửa", "CRITIC (Gou et al.)", "3–5"),
    ("B4", "Khung đề xuất", "Tranh luận + kiểm chứng 2 tầng + thứ bậc luật + cổng từ chối", "Đóng góp của đề tài", "10–14"),
]

B4_BLOCKS = [
    ("Đầu vào", "Tách dữ kiện, loại quan hệ pháp luật (dân sự/thương mại/lao động/doanh nghiệp) và ngày xảy ra."),
    ("Tranh luận", "Ba tác nhân: Luật chung (BLDS), Luật chuyên ngành, Phản biện; mỗi tác nhân tự truy xuất; 2 vòng; tác nhân tổng hợp xuất bản nháp dạng JSON gồm các mệnh đề kèm (luật, Điều, Khoản)."),
    ("Kiểm chứng 2 tầng", "Tầng trích dẫn bằng code (mã tồn tại? còn hiệu lực tại ngày xảy ra?); tầng mệnh đề bằng LLM-NLI, bắt buộc trích nguyên văn câu bằng chứng và code kiểm câu trích có thật. Tra kho luật theo định danh, độc lập với đường sinh."),
    ("Thứ bậc luật", "Quy tắc cấp văn bản (BLDS là luật chung; LTM/LDN/BLLĐ là luật chuyên ngành) + truy xuất trong luật chuyên ngành để phát hiện xung đột; không dùng bảng cặp xung đột viết tay (tránh lộ đáp án)."),
    ("Vòng sửa", "Có lỗi ở khối 3 hoặc 4 thì gửi danh sách lỗi và toàn văn Điều liên quan để viết lại; tối đa K = 2 vòng."),
    ("Cổng quyết định", "Trả lời khi F_claim ≥ τ, không còn xung đột chưa giải quyết và không thiếu dữ kiện quyết định; ngược lại từ chối an toàn kèm lý do và hướng dẫn có điều kiện. τ chọn trên tập dev, báo cáo đường cong độ phủ – độ chính xác."),
]

POC = [  # lượt chạy demo thứ 3 trên 20 tình huống pilot
    ("B0 Direct LLM", "84,8%", "87,5%", "1,00", "100%", "76,5%"),
    ("B1 Naive RAG", "95,8%", "78,3%", "1,00", "100%", "97,0%"),
    ("B2 Multi-Agent", "86,4%", "75,0%", "1,00", "100%", "88,8%"),
    ("B3 Critic", "87,0%", "87,5%", "1,00", "100%", "81,8%"),
    ("B4 Đề xuất (demo)", "100%", "80,8%", "0,65", "0%", "98,0%"),
]

RETRIEVAL = [  # DACNTT RQ1, 146 câu, biến thể clause_header
    ("BM25", "0,842", "0,748", "0,119", "12 ms"),
    ("Dense (BGE-M3)", "0,897", "0,822", "0,079", "143 ms"),
    ("Hybrid (RRF)", "0,890", "0,806", "0,084", "146 ms"),
    ("Hybrid + Rerank", "0,904", "0,871", "0,070", "5.562 ms"),
]

SEEDS = [
    ("Bộ luật Dân sự 2015", "318", "ALQAC 2022–2025, Zalo"),
    ("Bộ luật Lao động 2019", "80", "ALQAC 2022"),
    ("Luật Doanh nghiệp 2020", "21", "Zalo"),
    ("Luật Thương mại 2005", "0", "Không có nguồn – tự soạn"),
]

MODULES = [
    ("Cầu nối vn-legal-qa, ArticleStore", "Tra Điều theo định danh (luật, Điều), kiểm hiệu lực theo ngày"),
    ("Khung dữ liệu case", "Kiểm hợp lệ 11 luật, chia dev/khoá phân tầng, đóng băng bằng mã băm"),
    ("Câu gốc và soạn nháp", "Nhập 418 câu ALQAC/Zalo; LLM soạn nháp tình huống để SV sửa"),
    ("B0, B1, B1+", "Chung một hợp đồng đầu ra; B1+ dùng chung bản nháp với B1"),
    ("Bộ chạy", "Chạy tiếp sau khi hết quota; chặn chạy tập khoá nếu tập này đã bị sửa"),
    ("Bộ chấm 4 tầng", "Chỉ số bằng code + giám khảo DeepSeek mù cấu hình, kiểm câu trích, phân loại lỗi E1–E5"),
]

RISKS = [
    ("Bộ test tốn công, Luật Thương mại không có câu gốc",
     "Bắt đầu soạn ngay từ tuần 12; dùng LLM soạn nháp + đối chiếu văn bản gốc; ghi tỉ lệ case tự soạn của LTM vào phần giới hạn."),
    ("Thẩm định pháp lý bộ test",
     "Một người học Luật kiểm độc lập mẫu 20–30 case trước khi đóng băng; báo cáo tỉ lệ đồng ý; SV chịu trách nhiệm về bộ test."),
    ("Giới hạn API miễn phí (≈500 lượt/ngày) và chi phí",
     "Cache mọi lượt gọi, chạy tiếp sau khi dừng; lần chạy chính dùng Gemini Batch API (giảm 50%), ước tính tổng chi phí khoảng 15–30 USD."),
    ("Độ tin cậy của giám khảo LLM",
     "Giám khảo khác họ mô hình (DeepSeek), không biết cấu hình nào sinh câu trả lời; code kiểm câu trích bằng chứng; đo độ khớp với 50 cặp NLI và 30 câu chấm tay."),
    ("Phiên bản mô hình bị thay đổi giữa chừng",
     "Ghi phiên bản thật vào từng dòng kết quả; cache tách theo phiên bản; không trộn kết quả của hai mô hình."),
    ("Kho luật là bản gốc, chưa cập nhật các lần sửa đổi (LDN 2022, 2025; LTM 2017, 2019)",
     "Khi soạn case tránh các Điều đã bị sửa đổi; ghi vào phần giới hạn."),
    ("Nghiên cứu mới trùng hướng (NLLP 2026, luật lao động Việt Nam)",
     "Trích dẫn và nêu rõ khác biệt: hoàn toàn tiếng Việt, 4 luật có quan hệ luật chung – chuyên ngành, tranh luận đa tác nhân, cổng từ chối."),
    ("Làm song song DACNTT đến 21/11/2026",
     "Hạ tầng dùng chung nên không làm lại; tháng 11 KLTN tập trung soạn bộ test (ít phụ thuộc mã nguồn)."),
]
