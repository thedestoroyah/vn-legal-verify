"""Sinh báo cáo tiến độ tuần (4 chương) trên template docx giữa kỳ. Chạy: python make_week_docx.py <template.docx> <out.docx>"""
import sys

from docx import Document
from docx.oxml import OxmlElement
from docx.oxml.ns import qn

import week_content as C  # nạp trước make_docx vì nó thêm Mid_Term/_build vào sys.path
import make_docx as M  # Writer, strip_placeholders, fix_cover, signature của bộ giữa kỳ

COVER_LINE = "TIẾN ĐỘ 19/12 – 25/12"  # bìa chỉ đủ chỗ một dòng, dài hơn sẽ đẩy trang bìa sang 2 trang


def retitle_cover(doc):
    """Đổi dòng "BÁO CÁO GIỮA KỲ" trên bìa thành báo cáo tiến độ tuần."""
    for p in doc.paragraphs:
        for r in p.runs:
            if "GIỮA KỲ" in r.text:
                r.text = r.text.replace("GIỮA KỲ", COVER_LINE)


def keep_short_tables(doc, max_rows=6):
    """Giữ mỗi bảng ngắn (không quá max_rows hàng) nằm trọn trên một trang."""
    for t in doc.tables:
        if len(t.rows) > max_rows:
            continue
        for row in t.rows[:-1]:
            for cell in row.cells:
                for p in cell.paragraphs:
                    p.paragraph_format.keep_with_next = True


def bullets(w, items):
    for lead, text in items:
        w.bullet(text, lead)


def chapter1(w):
    w.h1("TIẾN ĐỘ THỰC HIỆN VÀ KẾT QUẢ ĐẠT ĐƯỢC")
    w.para("Kỳ này em kiểm lại các kết luận của khoá luận trên một mô hình sinh thứ hai. Khung B4 vẫn ít trả lời khi thiếu dữ kiện hơn tranh luận đa tác nhân B2; "
           "còn lợi ích của tranh luận ở tình huống trả lời được thì chưa lặp lại. Em đã sửa cả 6 chương theo kết quả này và dựng được file docx 107 trang. "
           "Số liệu trong báo cáo tính đến 23/12/2026, ứng với tuần 20 của kế hoạch (17/12 – 23/12).")
    w.para(C.TERMS)
    w.h2("Lặp lại thực nghiệm trên mô hình sinh thứ hai")
    bullets(w, C.M2_SETUP)
    w.caption(1, "Bốn phép so sánh trên gpt-oss-120b (Holm trên 4 phép thử, α = 0,05)")
    w.table(["Mã", "So sánh (A với B)", "A và B; A − B [CI 95%]", "Cụm A/B", "p Holm", "Kết luận", "Gemini"], C.M2_TESTS,
            [0.9, 3.1, 3.4, 1.1, 1.1, 1.5, 1.2], size=10, center_cols=(0, 3, 4, 6))
    w.caption(1, "Bốn cấu hình trên hai mô hình (mô tả; hai mô hình được chấm bằng hai phiên bản giám khảo)")
    w.table(["Cấu hình", "Gemini: xử lý đúng", "Trả lời khi thiếu dữ kiện", "Từ chối nhầm", "gpt-oss: xử lý đúng", "Trả lời khi thiếu dữ kiện", "Từ chối nhầm"],
            C.M2_BOTH, [2.0, 1.7, 1.8, 1.5, 1.7, 1.8, 1.5], size=10, center_cols=(1, 2, 3, 4, 5, 6))
    bullets(w, C.M2_NOTES)
    w.h2("Tách số đoạn trích với cách tìm")
    w.para(C.K_SETUP)
    w.caption(1, "Hai phép so sánh K1, K2 (89 tình huống trả lời được, Holm trên 2 phép thử)")
    w.table(["Mã", "So sánh (A với B)", "A và B; A − B [CI 95%]", "Cụm A/B", "p Holm", "Kết quả"], C.K_TESTS, [0.9, 3.7, 3.7, 1.2, 1.2, 1.5], size=10, center_cols=(0, 3, 4, 5))
    w.caption(1, "Lượng văn bản đọc được và hành vi từ chối")
    w.table(["Cấu hình", "Số đoạn", "Số Điều", "Điều căn cứ có trong prompt", "Trả lời khi thiếu dữ kiện", "Từ chối nhầm"], C.K_RETRIEVAL,
            [3.4, 1.3, 1.3, 2.3, 2.2, 1.6], size=10, center_cols=(1, 2, 3, 4, 5))
    bullets(w, C.K_NOTES)
    w.h2("Chấm lại bằng phiên bản giám khảo mới")
    bullets(w, C.J_NOTES)
    w.h2("Đính chính so với báo cáo 12/12 – 18/12")
    w.para("Khi tính lại số liệu từ kết quả gốc, em thấy năm chỗ trong báo cáo và slide trước cần sửa. Kết luận của bốn phép thử chính H1–H4 không đổi.")
    w.caption(1, "Các chỗ đính chính")
    w.table(["Nội dung", "Báo cáo trước ghi", "Sửa thành"], C.CORRECTIONS, [2.6, 3.8, 5.6], size=10.5)
    w.h2("Viết khoá luận")
    bullets(w, C.THESIS_POINTS)
    w.h2("Rà lại nhãn của bộ dữ liệu")
    bullets(w, C.LABEL_NOTES)
    w.h2("Các quyết định của em trong kỳ")
    for d in C.DECISIONS:
        w.bullet(d)


def chapter2(w):
    w.h1("ĐÁNH GIÁ TIẾN ĐỘ SO VỚI KẾ HOẠCH CỦA KHOA")
    w.h2("Đối chiếu với các mốc của Khoa")
    w.caption(2, "Kế hoạch của Khoa và tình trạng thực hiện")
    w.table(["Thời gian", "Mốc của Khoa", "Tình trạng"], [
        ("06/08/2026 – 23/01/2027", "SV thực hiện đề tài (165 ngày)",
         f"Đang thực hiện: tuần {C.CURRENT_WEEK}/25 (đã qua khoảng 83% thời gian)"),
        ("16/09 – 30/09/2026", "Báo cáo tiến độ giữa kỳ", "Đã báo cáo"),
        ("13/01 – 23/01/2027", "Nộp báo cáo cuối kỳ (Turnitin, hệ thống KLTN, ELIT; 03 cuốn in)", "Kế hoạch: bản thảo đầy đủ trước 13/01"),
        ("18/01 – 22/01/2027", "GVHD xác nhận ra hội đồng", "Kế hoạch: gửi bản hoàn chỉnh trước 15/01"),
        ("15/02 – 20/02/2027", "Gặp và báo cáo GV phản biện", "Chưa đến hạn"),
        ("01/03 – 06/03/2027", "Hội đồng bảo vệ KLTN", "Chưa đến hạn; đã có dàn ý slide và nháp hỏi đáp"),
    ], [3.2, 5.4, 3.4])
    w.h2("Đối chiếu với kế hoạch theo tuần")
    w.caption(2, "Kế hoạch tuần (cập nhật 18/12) và kết quả thực tế đến 23/12")
    w.table(["Tuần", "Kế hoạch", "Thực tế", "Đánh giá"], C.PLAN_CHECK, [2.2, 3.8, 4.4, 1.8], size=10.5)
    w.h2("Tự đánh giá")
    w.bullet("mọi thực nghiệm dự kiến cho khoá luận, gồm cả mô hình sinh thứ hai; một lượt sửa cả 6 chương; bản docx đầu tiên.", "Đã xong: ")
    w.bullet("viết kết quả k = 11 và lần chấm lại vào khoá luận; đọc duyệt toàn văn; gửi Thầy Chương 5–6; gói source_code và readme.txt.", "Còn mở: ")
    w.bullet("phần thực nghiệm và viết đi trước lịch khoảng một tuần. Em dùng thời gian này để đọc duyệt và sửa theo góp ý, không mở thêm thí nghiệm. Hạn nộp 23/01/2027 giữ nguyên.", "Điều chỉnh: ")


def chapter3(w):
    w.h1("KẾ HOẠCH CHI TIẾT TỪ NAY ĐẾN KHI KẾT THÚC ĐỀ TÀI")
    w.para("Từ tuần 21, em tập trung hoàn thiện bản thảo và lấy góp ý của Thầy.")
    w.caption(3, "Kế hoạch theo tuần (cập nhật 23/12/2026)")
    rows = []
    for n, plan, *_ in C.weeks()[C.CURRENT_WEEK - 1:]:
        s, e = C.week_range(n)
        rows.append((str(n), f"{s:%d/%m} – {e:%d/%m}", plan))
    w.table(["Tuần", "Thời gian", "Công việc"], rows, [1, 2.4, 8.6], center_cols=(0, 1))
    w.para("Sau khi nộp: " + "; ".join(f"{a}: {b[0].lower()}{b[1:]}" for a, b in C.AFTER) + ".")


def chapter4(w):
    w.h1("KHÓ KHĂN, RỦI RO VÀ GIẢI PHÁP KHẮC PHỤC")
    w.caption(4, "Rủi ro và giải pháp")
    w.table(["Khó khăn / rủi ro", "Giải pháp"], C.RISKS, [4.8, 7.2])
    w.h2("Đề xuất xin ý kiến GVHD")
    for a in C.ASKS:
        w.bullet(a)


def build(template, out):
    """Dựng báo cáo từ template .docx giữa kỳ (đường dẫn) và ghi ra out."""
    doc = Document(template)
    M.strip_placeholders(doc)
    M.fix_cover(doc)
    retitle_cover(doc)
    w = M.Writer(doc)
    for ch in (chapter1, chapter2, chapter3, chapter4):
        ch(w)
    keep_short_tables(doc)
    M.signature(w)
    doc.tables[-1].rows[0]._tr.get_or_add_trPr().append(OxmlElement("w:cantSplit"))  # không tách khung ký qua 2 trang
    body = doc.element.body  # sectPr phải là phần tử cuối của body
    sect = body.find(qn("w:sectPr"))
    body.remove(sect)
    body.append(sect)
    doc.save(out)


if __name__ == "__main__":
    build(sys.argv[1], sys.argv[2])
