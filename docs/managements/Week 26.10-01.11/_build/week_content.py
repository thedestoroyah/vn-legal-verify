"""Nội dung báo cáo tiến độ tuần 26/10 – 01/11/2026 (docx, xlsx); dùng lại hằng số và lịch tuần của bộ giữa kỳ."""
import sys
from pathlib import Path

MID = Path(__file__).resolve().parents[2] / "Mid_Term" / "_build"
sys.path.insert(0, str(MID))

from content import ADVISOR, AFTER, STUDENT, WEEKS, fmt, week_range  # noqa: E402,F401

PERIOD = "26/10 – 01/11/2026"
REPORT_DATE = "30/10/2026"  # số liệu cập nhật sáng 30/10
CURRENT_WEEK = 13  # tuần 13 theo kế hoạch: 29/10 – 04/11

# Cập nhật lịch tuần ngày 29/10: (tuần, công việc cần làm mới hoặc None, công việc đã làm, % hoàn thành)
WEEK_UPDATES = {
    12: (None,
         "Hoàn tất ngày 29/10 (trễ 1 ngày): chạy thử đầu-cuối B0/B1/B1+ với API thật, sửa cách ghi phiên bản giám khảo, "
         "merge Kế hoạch 1 (152 test đạt); GVHD đồng ý cách ánh xạ baseline và chấp nhận B4 thua ở một số chiều; "
         "lập 23 ứng viên cặp xung đột, chọn 15 cặp; chọn câu gốc bằng rút ngẫu nhiên (seed 2026)", 1.0),
    13: (None,
         "Đến 30/10: 30/30 case một bước; làm sớm toàn bộ 20 case xung đột và 30 case nhiều bước của tuần 14; "
         "rà soát pháp lý toàn bộ 80 case (sửa 39 case), tác giả duyệt 100%. Chưa viết Chương 2 (dời sang tuần 14)", 0.5),
    14: ("Soạn ~22 case thiếu căn cứ (xoá dữ kiện quyết định); tra văn bản sửa đổi các Điều LTM nhóm nhiều bước; "
         "viết Chương 2 (phương pháp các bài báo nền tảng – theo góp ý GVHD); chốt người học Luật", None, None),
    15: ("Kiểm tra hợp lệ toàn bộ ~100 case; chia tập dev 20 / tập khoá ~80; chạy B0, B1, B1+ trên tập dev", None, None),
}


def weeks():
    """Trả lịch tuần của bộ giữa kỳ đã áp WEEK_UPDATES (cùng định dạng tuple với content.WEEKS)."""
    out = []
    for n, plan, done, pct, milestone, confirm in WEEKS:
        new_plan, new_done, new_pct = WEEK_UPDATES.get(n, (None, None, None))
        out.append((n, new_plan or plan, new_done or done, new_pct if new_pct is not None else pct, milestone,
                    confirm and n not in WEEK_UPDATES))
    return out


SMOKE = [
    ("Mua API trực tiếp (Google, DeepSeek)", "Giữ được Gemini Batch API (giảm 50%), free tier cho giai đoạn dev và phiên bản cố định"),
    ("Kiểm phiên bản giám khảo", "Lúc đầu không đạt: DeepSeek chỉ trả alias; đã sửa để ghi alias@system_fingerprint"),
    ("Chạy B0, B1, B1+ trên 3 case mẫu", "Đạt: 9/9 lượt chạy không lỗi"),
    ("Chấm điểm 4 tầng, xuất summary.md", "Đạt: giám khảo ghi phiên bản cụ thể vào từng dòng kết quả"),
    ("Định dạng trích dẫn của mô hình", "Đạt: câu trả lời có mã trong ngoặc vuông, không cần sửa prompt"),
    ("Chạy lại lần hai", "Đạt: calls = 0 (toàn bộ đọc từ cache, tái lập được)"),
]

PAIRS = [  # (mã, luật chuyên ngành, BLDS, chủ đề, chiều)
    ("T1", "LTM Điều 319", "BLDS Điều 429", "Thời hiệu khởi kiện (2 năm / 3 năm)", "Riêng"),
    ("T2", "LTM Điều 301", "BLDS Điều 418", "Mức phạt vi phạm tối đa 8%", "Riêng"),
    ("T3", "LTM Điều 307", "BLDS Điều 418", "Vừa phạt vi phạm vừa bồi thường", "Riêng"),
    ("T4", "LTM Điều 306", "BLDS Điều 357, 468", "Lãi chậm thanh toán", "Riêng"),
    ("T6", "LTM Điều 4", "BLDS Điều 328", "Đặt cọc trong mua bán hàng hoá", "Về BLDS"),
    ("L1", "BLLĐ Điều 190", "BLDS Điều 429", "Thời hiệu tranh chấp lao động (1 năm)", "Riêng"),
    ("L2", "BLLĐ Điều 129", "BLDS Điều 585", "Bồi thường do sơ suất (tối đa 3 tháng lương)", "Riêng"),
    ("L3", "BLLĐ Điều 14", "BLDS Điều 119", "Hình thức hợp đồng lao động", "Riêng"),
    ("L4", "BLLĐ Điều 35", "BLDS Điều 428", "Người lao động đơn phương chấm dứt", "Riêng"),
    ("L6", "BLLĐ Điều 17", "BLDS Điều 328", "Cấm buộc người lao động đặt cọc", "Riêng"),
    ("L8", "BLLĐ Điều 129", "BLDS Điều 597", "Người lao động gây thiệt hại cho bên thứ ba", "Về BLDS"),
    ("D1", "LDN Điều 52", "BLDS Điều 430", "Chuyển nhượng phần vốn góp TNHH", "Riêng"),
    ("D2", "LDN Điều 120", "BLDS Điều 430", "Hạn chế chuyển nhượng cổ phần sáng lập", "Riêng"),
    ("D4", "LDN Điều 18", "BLDS Điều 370", "Hợp đồng trước đăng ký doanh nghiệp", "Về BLDS"),
    ("D5", "LDN Điều 144", "BLDS Điều 140", "Uỷ quyền dự họp không ghi thời hạn", "Về BLDS"),
]

# (luật, một bước, nhiều bước, xung đột, thiếu căn cứ) — "đã có/mục tiêu"
CASE_MATRIX = [
    ("Bộ luật Dân sự 2015", "9/9", "9/9", "—", "0/7", "18/25"),
    ("Bộ luật Lao động 2019", "7/7", "7/7", "7/7", "0/5", "21/26"),
    ("Luật Doanh nghiệp 2020", "7/7", "7/7", "6/6", "0/5", "20/25"),
    ("Luật Thương mại 2005", "7/7", "7/7", "7/7", "0/5", "21/26"),
    ("Tổng", "30/30", "30/30", "20/20", "0/22", "80/102"),
]

METHOD = [
    ("Câu gốc: ", "rút ngẫu nhiên từ 418 câu ALQAC/Zalo (seed 2026), lấy theo thứ tự rút; chỉ bỏ câu hỏi định nghĩa và "
                  "câu có Điều đã dùng, mọi câu bị bỏ đều ghi lý do."),
    ("Luật Thương mại: ", "không có câu gốc nên rút ngẫu nhiên Điều từ 324 Điều LTM trong kho rồi viết tình huống."),
    ("Nhóm nhiều bước: ", "ghép cặp Điều theo dẫn chiếu chéo có sẵn trong luật (\"Điều X của Bộ luật này\"), rút ngẫu nhiên."),
    ("Người soạn nháp: ", "Claude (khác họ với mô hình được kiểm thử Gemini và giám khảo DeepSeek); không dùng Gemini để "
                         "soạn, tránh để mô hình được kiểm thử tự viết đề."),
    ("Rà soát pháp lý: ", "toàn bộ 80 case qua một lượt rà soát pháp lý độc lập; 39 case được bổ sung dữ kiện hoặc chỉnh câu chữ kết luận (nguyên tắc: lấp chỗ hở bằng dữ kiện thay vì viết kết luận rào đón), sau đó tác giả duyệt lại."),
    ("Duyệt: ", "tác giả đọc và duyệt 100% case; các case có điểm pháp lý chưa chắc được ghi chú để người học Luật ưu tiên kiểm."),
    ("Văn bản sửa đổi: ", "tác giả tra từng Điều đã dùng; LDN Điều 17, 18, 52, 120, 205, 212 bị sửa năm 2025 nên case đặt ngày "
                         "trước 01/07/2025; các Điều còn lại của LDN và LTM nhóm một bước không bị sửa; các Điều LTM nhóm "
                         "nhiều bước đang được tra."),
    ("Số liệu ngoài kho: ", "lương tối thiểu vùng, lương cơ sở được ghi sẵn trong dữ kiện vì kho chưa có Nghị định."),
]

TOOLS = [
    ("check_quotes", "Đối chiếu mã Điều và câu trích nguyên văn trong tài liệu với kho luật (40 mã, 43 câu trích: 0 lỗi)"),
    ("cases md", "Sinh bản đọc .view.md từ file JSONL để tác giả và người học Luật kiểm"),
    ("cases validate", "Kiểm 11 luật hợp lệ cho từng case (80/80 case đạt)"),
]

PLAN_CHECK = [  # (tuần, kế hoạch, thực tế, đánh giá)
    ("11 (15–21/10)", "Nền tảng thực nghiệm, 148 test", "Còn chạy thử đầu-cuối; hoàn tất 29/10", "Trễ 1 tuần, đã bù"),
    ("12 (22–28/10)", "Báo cáo GVHD; chạy thử API thật; cặp xung đột; chọn câu gốc", "Hoàn tất 29/10", "Trễ 1 ngày"),
    ("13 (29/10–04/11)", "~30 case một bước; viết Chương 2", "30/30 case một bước; Chương 2 chưa viết", "Đang thực hiện"),
    ("14 (05–11/11)", "~30 case nhiều bước, ~20 case xung đột", "Xong sớm: 20/20 xung đột, 30/30 nhiều bước", "Vượt trước"),
]

RISKS = [
    ("Tác giả chưa học Luật, khó tự lập cặp xung đột và kiểm kết luận",
     "AI đề xuất ứng viên từ kho luật, code kiểm câu trích; tác giả duyệt từng case; người học Luật kiểm mẫu; ghi rõ quy trình trong báo cáo."),
    ("Chưa chốt người học Luật kiểm bộ test",
     "Liên hệ trong tuần 14; gửi bản đọc .view.md, ưu tiên các case có ghi chú cần xác nhận; nếu thiếu người, báo GVHD để xin hỗ trợ."),
    ("Kho luật là bản gốc, chưa cập nhật sửa đổi",
     "Tra từng Điều đã dùng; với Điều đã sửa thì đặt ngày xảy ra trước ngày sửa đổi có hiệu lực và ghi trong ghi chú case."),
    ("Kho chưa có Nghị định (lương tối thiểu vùng, lương cơ sở, lãi suất thị trường)",
     "Ghi sẵn số liệu vào dữ kiện, hoặc chỉ hỏi căn cứ áp dụng thay vì con số; tránh lĩnh vực có Nghị định riêng."),
    ("Thiên vị khi soạn đề và khi chấm",
     "Mô hình được kiểm thử không soạn đề; giám khảo khác họ, mù cấu hình; phiên bản giám khảo ghi kèm fingerprint, đổi phiên bản thì chấm lại."),
    ("Chương 2 bị dời do dồn sức cho bộ test",
     "Viết trong tuần 14 song song với nhóm thiếu căn cứ (việc soạn ít phụ thuộc mã nguồn)."),
    ("Quota free tier của Gemini khi chạy tập dev",
     "Mọi lượt gọi được cache và chạy tiếp được; lần chạy chính trên tập khoá dùng Batch API trả phí."),
    ("Làm song song DACNTT đến 21/11/2026",
     "Hạ tầng dùng chung; tháng 11 KLTN chủ yếu soạn và kiểm bộ test."),
]

ASKS = [
    "Thầy có thể giới thiệu người học Luật để kiểm độc lập mẫu 20–30 case không?",
    "Quy trình \"AI đề xuất và soạn nháp – tác giả duyệt – người học Luật kiểm\" có chấp nhận được không, cần ghi gì thêm trong báo cáo?",
]
