"""Sinh báo cáo tiến độ tuần (4 chương) trên template docx giữa kỳ. Chạy: python make_week_docx.py <template.docx> <out.docx>"""
import sys

from docx import Document
from docx.oxml import OxmlElement
from docx.oxml.ns import qn

from week_content import (AFTER, ABLATION, ASKS, CURRENT_WEEK, DECISIONS, EXTRA, EXTRA_GROUPS, EXTRA_NOTES, HYPOTHESES, HYPOTHESIS_NOTES,
                          LOCKED_RESULTS, LOCKED_RUN, LOCKED_RUN_NOTES, PLAN_CHECK, RISKS, SCORING_NOTES, THESIS_POINTS, week_range, weeks)
import make_docx as M  # Writer, strip_placeholders, fix_cover, signature của bộ giữa kỳ

COVER_LINE = "TIẾN ĐỘ 12/12 – 18/12"  # bìa chỉ đủ chỗ một dòng, dài hơn sẽ đẩy trang bìa sang 2 trang


def retitle_cover(doc):
    """Đổi dòng "BÁO CÁO GIỮA KỲ" trên bìa thành báo cáo tiến độ tuần."""
    for p in doc.paragraphs:
        for r in p.runs:
            if "GIỮA KỲ" in r.text:
                r.text = r.text.replace("GIỮA KỲ", COVER_LINE)


def chapter1(w):
    w.h1("TIẾN ĐỘ THỰC HIỆN VÀ KẾT QUẢ ĐẠT ĐƯỢC")
    w.para("Kỳ báo cáo tính từ sau báo cáo trước (10/12) đến 18/12/2026, ứng với tuần 19 theo kế hoạch (10/12 – 16/12). Công việc tập trung vào ba đợt: sáng 11/12 (chạy xong tập kiểm thử), "
           "12–13/12 (chấm điểm, phân tích đăng ký trước, điền Chương 5) và 14/12 (Chương 6, phân tích bổ sung). Kho mã và kết quả không đổi sau 14/12, nên số liệu dưới đây là số liệu đến thời điểm đó. "
           "Có bốn kết quả chính: tập kiểm thử đã chạy xong và chấm xong 10/10 cấu hình (1.220 câu, không lỗi giám khảo); "
           "phân tích đăng ký trước cho H1 ủng hộ, H4 ủng hộ một phần, H2 và H3 chưa đủ bằng chứng; phân tích bổ sung cho thấy phần lớn lợi thế của tranh luận so với B1 đến từ việc đọc gấp đôi số Điều; "
           "và khoá luận đã có nháp đủ 6 chương cùng phần đầu.")
    w.h2("Hoàn tất chạy tập kiểm thử (locked-v1)")
    w.caption(1, "Phần còn lại của lần chạy, hoàn tất 11/12/2026 lúc 02:59")
    w.table(["Cấu hình", "Thời gian chạy", "Số câu", "Lượt LLM"], LOCKED_RUN, [3.0, 6.2, 1.6, 1.4], size=10.5, center_cols=(2, 3))
    for lead, text in LOCKED_RUN_NOTES:
        w.bullet(text, lead)
    w.h2("Chấm điểm bằng giám khảo DeepSeek")
    for lead, text in SCORING_NOTES:
        w.bullet(text, lead)
    w.h2("Kết quả phân tích đã đăng ký trước")
    w.para("Chỉ số ok là trả lời đúng hoặc từ chối đúng. FAR là tỉ lệ trả lời ở ca thiếu căn cứ, FRR là tỉ lệ từ chối ở ca trả lời được (càng thấp càng tốt); F_claim là tỉ lệ mệnh đề trích dẫn được giám khảo xác nhận. "
           "Bốn phép thử chính đã đăng ký từ 17/11, trước khi chạy tập kiểm thử, hiệu chỉnh Holm, α = 0,05; các so sánh khác chỉ là thăm dò.")
    w.caption(1, "Kết quả 10 cấu hình trên 122 case của tập kiểm thử")
    w.table(["Cấu hình", "ok [CI 95%]", "FAR", "FRR", "F_claim", "Lượt LLM"], LOCKED_RESULTS, [3.6, 3.2, 1.2, 1.2, 1.4, 1.4], size=10, center_cols=(1, 2, 3, 4, 5))
    w.caption(1, "Bốn phép thử chính của phân tích đăng ký trước")
    w.table(["Mã", "So sánh", "Giá trị; chênh lệch [CI 95%]", "p Holm", "Kết luận"], HYPOTHESES, [0.9, 4.0, 4.3, 1.3, 2.0], size=10, center_cols=(0, 3))
    for lead, text in HYPOTHESIS_NOTES:
        w.bullet(text, lead)
    w.caption(1, "Thực nghiệm loại bỏ khối: B4 so với từng cấu hình bỏ một khối (ok trên 122 case, thăm dò)")
    w.table(["Cấu hình bỏ khối", "ok khi bỏ", "B4 − bỏ khối [CI 95%]", "Thắng B4/bỏ"], ABLATION, [3.6, 2.0, 4.4, 2.0], size=10.5, center_cols=(1, 2, 3))
    w.h2("Phân tích bổ sung: tách tranh luận khỏi truy xuất (Kế hoạch 4)")
    for lead, text in EXTRA_NOTES[:2]:
        w.bullet(text, lead)
    w.caption(1, "Hai phép so sánh bổ sung (ok trên ca trả lời được, n = 89; Holm trên 2 p)")
    w.table(["Mã", "So sánh", "Giá trị; chênh lệch [CI 95%]", "Cụm", "p Holm", "Kết quả"], EXTRA, [0.9, 3.7, 3.9, 1.1, 1.2, 1.7], size=10, center_cols=(0, 3, 4, 5))
    w.caption(1, "ok theo nhóm case: b1_wide nằm giữa B1 và B2 ở các nhóm trả lời được, thấp nhất ở nhóm thiếu căn cứ")
    w.table(["Cấu hình", "Một bước", "Nhiều bước", "Xung đột", "Thiếu căn cứ", "Toàn tập"], EXTRA_GROUPS, [2.6, 2.0, 2.2, 2.0, 2.3, 1.9], size=10.5, center_cols=(1, 2, 3, 4, 5))
    for lead, text in EXTRA_NOTES[2:]:
        w.bullet(text, lead)
    w.h2("Viết khoá luận")
    for lead, text in THESIS_POINTS:
        w.bullet(text, lead)
    w.h2("Các quyết định của em trong kỳ")
    for d in DECISIONS:
        w.bullet(d)


def chapter2(w):
    w.h1("ĐÁNH GIÁ TIẾN ĐỘ SO VỚI KẾ HOẠCH CỦA KHOA")
    w.h2("Đối chiếu với các mốc của Khoa")
    w.caption(2, "Kế hoạch của Khoa và tình trạng thực hiện")
    w.table(["Thời gian", "Mốc của Khoa", "Tình trạng"], [
        ("06/08/2026 – 23/01/2027", "SV thực hiện đề tài (165 ngày)",
         f"Đang thực hiện: tuần {CURRENT_WEEK}/25 (đã qua khoảng 80% thời gian)"),
        ("16/09 – 30/09/2026", "Báo cáo tiến độ giữa kỳ", "Đã báo cáo"),
        ("13/01 – 23/01/2027", "Nộp báo cáo cuối kỳ (Turnitin, hệ thống KLTN, ELIT; 03 cuốn in)", "Kế hoạch: bản thảo đầy đủ trước 13/01"),
        ("18/01 – 22/01/2027", "GVHD xác nhận ra hội đồng", "Kế hoạch: gửi bản hoàn chỉnh trước 15/01"),
        ("15/02 – 20/02/2027", "Gặp và báo cáo GV phản biện", "Chưa đến hạn"),
        ("01/03 – 06/03/2027", "Hội đồng bảo vệ KLTN", "Chưa đến hạn"),
    ], [3.2, 5.4, 3.4])
    w.h2("Đối chiếu với kế hoạch theo tuần")
    w.caption(2, "Kế hoạch tuần (cập nhật 10/12) và kết quả thực tế")
    w.table(["Tuần", "Kế hoạch", "Thực tế", "Đánh giá"], PLAN_CHECK, [2.4, 3.8, 4.2, 1.8], size=10.5)
    w.h2("Tự đánh giá")
    w.bullet("tập kiểm thử chạy và chấm đủ 10/10 cấu hình, đã phân tích theo phương pháp đăng ký trước, đọc tay các case dễ tranh cãi và case B2 sai; Chương 5 có đủ kết quả, Chương 6 và phần đầu có nháp. "
             "Em còn làm thêm Kế hoạch 4 để trả lời câu hỏi tranh luận hay truy xuất đóng góp nhiều hơn.", "Đã xong: ")
    w.bullet("viết kết quả Kế hoạch 4 vào khoá luận; duyệt lại Chương 1–6; dựng file docx theo template của Khoa; chi phí Gemini thực tế và tên người học Luật ở lời cảm ơn.", "Còn mở: ")
    w.bullet("thực nghiệm chính, đã trễ khoảng 2 tuần ở báo cáo trước, nay đã xong và đi trước lịch cập nhật 10/12 khoảng 1,5 tuần ở phần phân tích và viết. Em dùng khoảng đó cho việc làm thêm; "
             "việc duyệt và dựng docx dời sang sau việc làm thêm nhưng vẫn trong tuần 22. Hạn nộp 23/01/2027 giữ nguyên.", "Điều chỉnh: ")


def chapter3(w):
    w.h1("KẾ HOẠCH CHI TIẾT TỪ NAY ĐẾN KHI KẾT THÚC ĐỀ TÀI")
    w.para("Thực nghiệm chính đã xong, các tuần tới xoay quanh việc viết kết quả bổ sung vào khoá luận, làm thêm một thực nghiệm nếu được duyệt, rồi duyệt, sửa và dựng file nộp. "
           "Mỗi việc làm thêm có kế hoạch riêng, em duyệt trước khi sửa mã hay chạy, và được khai riêng trong khoá luận, không thay số của phần đăng ký trước. Tháng 01/2027 giữ nguyên như báo cáo giữa kỳ.")
    w.caption(3, "Kế hoạch theo tuần (cập nhật 18/12/2026)")
    rows = []
    for n, plan, *_ in weeks()[CURRENT_WEEK - 1:]:
        s, e = week_range(n)
        rows.append((str(n), f"{s:%d/%m} – {e:%d/%m}", plan))
    w.table(["Tuần", "Thời gian", "Công việc"], rows, [1, 2.4, 8.6], center_cols=(0, 1))
    w.para("Sau khi nộp: " + "; ".join(f"{a}: {b[0].lower()}{b[1:]}" for a, b in AFTER) + ".")


def chapter4(w):
    w.h1("KHÓ KHĂN, RỦI RO VÀ GIẢI PHÁP KHẮC PHỤC")
    w.caption(4, "Rủi ro và giải pháp")
    w.table(["Khó khăn / rủi ro", "Giải pháp"], RISKS, [4.8, 7.2])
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
