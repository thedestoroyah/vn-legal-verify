"""Sinh báo cáo tiến độ tuần (4 chương) trên template docx giữa kỳ. Chạy: python make_week_docx.py <template.docx> <out.docx>"""
import sys

from docx import Document
from docx.oxml.ns import qn

from week_content import (AFTER, ASKS, CASE_MATRIX, CURRENT_WEEK, METHOD, PAIRS, PERIOD, PLAN_CHECK, RISKS, SMOKE,
                          TOOLS, week_range, weeks)
import make_docx as M  # Writer, strip_placeholders, fix_cover, signature của bộ giữa kỳ
from docx.oxml import OxmlElement

COVER_LINE = "TIẾN ĐỘ 26/10 – 01/11"  # bìa chỉ đủ chỗ một dòng, dài hơn sẽ đẩy trang bìa sang 2 trang


def retitle_cover(doc):
    """Đổi dòng "BÁO CÁO GIỮA KỲ" trên bìa thành báo cáo tiến độ tuần."""
    for p in doc.paragraphs:
        for r in p.runs:
            if "GIỮA KỲ" in r.text:
                r.text = r.text.replace("GIỮA KỲ", COVER_LINE)


def chapter1(w):
    w.h1("TIẾN ĐỘ THỰC HIỆN VÀ KẾT QUẢ ĐẠT ĐƯỢC TUẦN NÀY")
    w.para("Kỳ báo cáo từ 22/10 đến 30/10/2026, tương ứng tuần 12 và đầu tuần 13 theo kế hoạch. Trọng tâm là hoàn tất "
           "nền tảng thực nghiệm (Kế hoạch 1) và bắt đầu bộ dữ liệu kiểm thử chính thức. Đến 30/10, bộ test có 80 case "
           "đã được tác giả duyệt và qua một lượt rà soát pháp lý, trên tổng mục tiêu khoảng 100 case.")
    w.h2("Hoàn tất nền tảng thực nghiệm (Kế hoạch 1)")
    w.para("Việc còn lại của Kế hoạch 1 là chạy thử đầu-cuối với API thật trên 3 case mẫu (chỉ để chạy thử, không bao "
           "giờ đưa vào thực nghiệm). Kết quả từng bước kiểm tra:")
    w.caption(1, "Các bước chạy thử đầu-cuối với API thật")
    w.table(["Bước kiểm tra", "Kết quả"], SMOKE, [4.5, 7.5])
    w.bullet("DeepSeek chỉ trả về tên gọi chung deepseek-flash, nên không biết khi nào phía máy chủ đổi mô hình. Tác giả "
             "sửa để ghi phiên bản giám khảo dạng alias@system_fingerprint (fingerprint ổn định qua nhiều lần gọi); cache "
             "chấm điểm tách theo phiên bản, nên nếu fingerprint đổi thì các câu trả lời được chấm lại thay vì trộn kết quả.",
             "Lỗi phát hiện và đã sửa: ")
    w.bullet("ở case xung đột mẫu, B0 trích đúng Điều 319 Luật Thương mại (thời hiệu 2 năm), còn B1 chỉ truy xuất được "
             "các Điều của Bộ luật Dân sự và kết luận sai theo thời hiệu 3 năm. Chỉ mục có đủ 4 luật (truy vấn có chữ "
             "\"thương mại\" trả đúng Điều 319), nên đây chính là loại lỗi mà nhóm case xung đột cần đo. Với 3 case mẫu, "
             "các con số chưa có ý nghĩa thống kê.", "Quan sát ban đầu: ")
    w.bullet("nhánh plan1-foundation đã được hợp nhất vào main; 152 bài kiểm thử tự động đều đạt.", "Mã nguồn: ")
    w.h2("Ý kiến của GVHD")
    w.bullet("GVHD đồng ý cách ánh xạ các bài báo vào cấu hình đối chứng: Self-RAG/CRAG → B1+, Multi-Agent Debate → B2, "
             "CRITIC → B3.")
    w.bullet("GVHD chấp nhận kết quả trung thực trong đó khung đề xuất B4 thua ở một số chiều (ví dụ độ phủ, chi phí). "
             "Tài liệu thiết kế đã được cập nhật theo hai ý này.")
    w.h2("Danh sách cặp quy định xung đột luật chung – luật chuyên ngành")
    w.para("Vì tác giả chưa học Luật, quy trình được điều chỉnh: AI đề xuất ứng viên từ kho luật, tác giả chọn, người học "
           "Luật kiểm các cặp đã chọn. Ứng viên lấy từ ba nguồn: (1) quét các Điều của LTM, LDN, BLLĐ có dẫn chiếu \"Bộ luật "
           "dân sự\" hoặc \"pháp luật về dân sự\"; (2) đối chiếu theo chủ đề hay vênh nhau (thời hiệu, phạt vi phạm, bồi "
           "thường, lãi chậm trả, hình thức và chấm dứt hợp đồng, chuyển nhượng vốn); (3) các cặp đã biết trong đề cương. "
           "Mọi mã Điều và câu trích nguyên văn được code đối chiếu với kho (0 lỗi). Từ 23 ứng viên, tác giả chọn 15 cặp, "
           "có đủ hai chiều: luật chuyên ngành có quy định riêng (Riêng) và luật chuyên ngành không quy định nên quay về "
           "BLDS (Về BLDS).")
    w.caption(1, "15 cặp quy định xung đột đã chọn")
    w.table(["Mã", "Luật chuyên ngành", "BLDS 2015", "Chủ đề", "Chiều"], PAIRS, [0.9, 2.3, 2.3, 5, 1.5],
            size=10.5, center_cols=(0, 4))
    w.h2("Bộ dữ liệu kiểm thử: 80 case đã duyệt")
    w.caption(1, "Số case đã duyệt so với mục tiêu theo luật và nhóm")
    w.table(["Văn bản", "Một bước", "Nhiều bước", "Xung đột", "Thiếu căn cứ", "Tổng"], CASE_MATRIX,
            [3.8, 1.6, 1.6, 1.6, 1.8, 1.6], center_cols=(1, 2, 3, 4, 5))
    w.para("Nhóm xung đột thuộc lĩnh vực luật chuyên ngành nên Bộ luật Dân sự không có case xung đột; phần 20% đó chuyển "
           "sang các nhóm còn lại của Dân sự. Quy trình soạn bảo đảm nguồn gốc truy vết được và hạn chế chọn lọc chủ quan:")
    for lead, text in METHOD:
        w.bullet(text, lead)
    w.caption(1, "Công cụ hỗ trợ soạn và kiểm bộ test")
    w.table(["Lệnh", "Chức năng"], TOOLS, [2.5, 9.5])


def chapter2(w):
    w.h1("ĐÁNH GIÁ TIẾN ĐỘ SO VỚI KẾ HOẠCH CỦA KHOA")
    w.h2("Đối chiếu với các mốc của Khoa")
    w.caption(2, "Kế hoạch của Khoa và tình trạng thực hiện")
    w.table(["Thời gian", "Mốc của Khoa", "Tình trạng"], [
        ("06/08/2026 – 23/01/2027", "SV thực hiện đề tài (165 ngày)",
         f"Đang thực hiện: tuần {CURRENT_WEEK}/25 (đã qua 12 tuần, khoảng 48% thời gian)"),
        ("16/09 – 30/09/2026", "Báo cáo tiến độ giữa kỳ", "Đã báo cáo; GVHD đã phản hồi hai câu hỏi mở"),
        ("13/01 – 23/01/2027", "Nộp báo cáo cuối kỳ (Turnitin, hệ thống KLTN, ELIT; 03 cuốn in)", "Kế hoạch: bản thảo đầy đủ trước 13/01"),
        ("18/01 – 22/01/2027", "GVHD xác nhận ra hội đồng", "Kế hoạch: gửi bản hoàn chỉnh trước 15/01"),
        ("15/02 – 20/02/2027", "Gặp và báo cáo GV phản biện", "Chưa đến hạn"),
        ("01/03 – 06/03/2027", "Hội đồng bảo vệ KLTN", "Chưa đến hạn"),
    ], [3.2, 5.4, 3.4])
    w.h2("Đối chiếu với kế hoạch theo tuần")
    w.caption(2, "Kế hoạch tuần và kết quả thực tế")
    w.table(["Tuần", "Kế hoạch", "Thực tế", "Đánh giá"], PLAN_CHECK, [2, 4.2, 3.8, 2], size=10.5)
    w.h2("Tự đánh giá")
    w.bullet("Kế hoạch 1 đã hoàn tất; bộ test đạt 80/102 case (78%) và đã qua rà soát pháp lý; nhóm một bước, nhiều bước "
             "và xung đột đã đủ, sớm hơn kế hoạch tuần 14.", "Đúng hoặc vượt tiến độ: ")
    w.bullet("Chương 2 (phương pháp các bài báo) chưa viết; nhóm thiếu căn cứ chưa bắt đầu; chưa chốt người học Luật "
             "kiểm bộ test.", "Chậm hoặc còn mở: ")
    w.bullet("tuần 14 tập trung vào nhóm thiếu căn cứ và Chương 2; tuần 15 kiểm hợp lệ, chia tập và chạy "
             "B0/B1/B1+ trên tập dev. Mốc đóng băng tập khoá trước 30/11 và hạn nộp 23/01/2027 giữ nguyên.", "Điều chỉnh: ")


def chapter3(w):
    w.h1("KẾ HOẠCH CHI TIẾT TỪ NAY ĐẾN KHI KẾT THÚC ĐỀ TÀI")
    w.para("Kế hoạch giữ ba giai đoạn như báo cáo giữa kỳ: bộ dữ liệu kiểm thử và nền tảng (đến 30/11), khung đề xuất và "
           "thực nghiệm chính (tháng 12), viết và nộp báo cáo (tháng 01/2027). Tuần 14 và 15 được điều chỉnh ngày 29/10 "
           "theo tiến độ thực tế.")
    w.caption(3, "Kế hoạch theo tuần (cập nhật 30/10/2026)")
    rows = []
    for n, plan, *_ in weeks()[CURRENT_WEEK - 1:]:
        s, e = week_range(n)
        rows.append((str(n), f"{s:%d/%m} – {e:%d/%m}", plan))
    w.table(["Tuần", "Thời gian", "Công việc"], rows, [1, 2.4, 8.6], center_cols=(0, 1))
    w.para("Sau khi nộp: " + "; ".join(f"{a}: {b[0].lower()}{b[1:]}" for a, b in AFTER) + ".")


def chapter4(w):
    w.h1("KHÓ KHĂN, RỦI RO VÀ GIẢI PHÁP KHẮC PHỤC")
    w.caption(4, "Rủi ro và giải pháp")
    w.table(["Khó khăn / rủi ro", "Giải pháp"], RISKS, [4.2, 7.8])
    w.h2("Đề xuất xin ý kiến GVHD")
    for a in ASKS:
        w.bullet(a)


def build(template, out):
    doc = Document(template)
    M.strip_placeholders(doc)
    M.fix_cover(doc)
    retitle_cover(doc)
    w = M.Writer(doc)
    for ch in (chapter1, chapter2, chapter3, chapter4):
        ch(w)
    M.signature(w)
    doc.tables[-1].rows[0]._tr.get_or_add_trPr().append(OxmlElement("w:cantSplit"))  # không tách khung ký qua 2 trang
    body = doc.element.body  # sectPr phải là phần tử cuối của body
    sect = body.find(qn("w:sectPr"))
    body.remove(sect)
    body.append(sect)
    doc.save(out)


if __name__ == "__main__":
    build(sys.argv[1], sys.argv[2])
