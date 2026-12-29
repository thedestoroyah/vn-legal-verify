"""Sinh báo cáo tiến độ tuần (4 chương) trên template docx giữa kỳ. Chạy: python make_week_docx.py <template.docx> <out.docx>"""
import sys

from docx import Document
from docx.oxml import OxmlElement
from docx.oxml.ns import qn

from week_content import (AFTER, ASKS, CURRENT_WEEK, DECISIONS, DEV_VS_LOCKED, LOCKED_ABSTAIN, LOCKED_NOTES, LOCKED_RUN, LOCKED_RUN_NOTES,
                          PLAN_CHECK, RISKS, THESIS_POINTS, week_range, weeks)
import make_docx as M  # Writer, strip_placeholders, fix_cover, signature của bộ giữa kỳ

COVER_LINE = "TIẾN ĐỘ 05/12 – 10/12"  # bìa chỉ đủ chỗ một dòng, dài hơn sẽ đẩy trang bìa sang 2 trang


def retitle_cover(doc):
    """Đổi dòng "BÁO CÁO GIỮA KỲ" trên bìa thành báo cáo tiến độ tuần."""
    for p in doc.paragraphs:
        for r in p.runs:
            if "GIỮA KỲ" in r.text:
                r.text = r.text.replace("GIỮA KỲ", COVER_LINE)


def chapter1(w):
    w.h1("TIẾN ĐỘ THỰC HIỆN VÀ KẾT QUẢ ĐẠT ĐƯỢC")
    w.para("Kỳ báo cáo tính từ sau báo cáo trước (20/11) đến 10/12/2026, ứng với tuần 16 đến đầu tuần 19 theo kế hoạch. Từ 21/11 đến 04/12 em hoàn tất và nộp DACNTT, "
           "đồng thời chờ Google gỡ lỗi thanh toán Gemini, nên không có phiên làm việc trên thực nghiệm. Công việc tập trung vào ba phiên 05/12, 09/12 và 10/12. "
           "Có ba kết quả chính: đã chạy được 8/10 cấu hình của tập kiểm thử cuối (122 case chưa từng dùng để chỉnh, chỉ chạy một lần; 1.041/1.220 câu) bằng khoá Gemini trả phí; "
           "đã có số liệu sơ bộ về khả năng từ chối trên tập kiểm thử cuối; và khoá luận đã có nháp Chương 1–4, khung Chương 5 và phần đầu.")
    w.h2("Chạy tập kiểm thử cuối (tag locked-v1)")
    w.para("10 cấu hình × 122 case, model gemini-3.1-flash-lite, τ = 0, chạy tuần tự để các biến thể ablation dùng chung kết quả tranh luận với B4. "
           "Cột Lượt LLM là số lượt gọi trung bình mỗi câu, gồm cả lượt trúng cache.")
    w.caption(1, "Tiến độ chạy tập kiểm thử cuối đến 10/12/2026, 18:46")
    w.table(["Cấu hình", "Thời gian chạy", "Số câu", "Lượt LLM"], LOCKED_RUN, [3.0, 6.2, 1.6, 1.4], size=10.5, center_cols=(2, 3))
    for lead, text in LOCKED_RUN_NOTES:
        w.bullet(text, lead)
    w.h2("Kết quả sơ bộ trên tập kiểm thử cuối: khả năng từ chối")
    w.para("Phần này tính trực tiếp từ câu trả lời và nhãn của case bằng đúng hàm của bộ chấm, chưa cần giám khảo. FAR là tỉ lệ trả lời ở ca thiếu căn cứ (càng thấp càng tốt), "
           "FRR là tỉ lệ từ chối ở ca trả lời được (càng thấp càng tốt). Đây là số liệu sơ bộ, chưa phải kết luận của khoá luận.")
    w.caption(1, "Từ chối đúng và từ chối nhầm của 8 cấu hình đã chạy đủ trên tập kiểm thử cuối")
    w.table(["Cấu hình", "Từ chối đúng", "FAR", "Từ chối nhầm", "FRR"], LOCKED_ABSTAIN, [3.6, 2.2, 1.8, 2.2, 1.8], size=10.5, center_cols=(1, 2, 3, 4))
    for lead, text in LOCKED_NOTES:
        w.bullet(text, lead)
    w.caption(1, "Đặt cạnh kết quả dev-v3 (28 case, đã báo cáo 20/11)")
    w.table(["Cấu hình", "Dev: đúng /28", "Dev: FAR", "Cuối: FAR", "Cuối: FRR"], DEV_VS_LOCKED, [3.2, 2.4, 2.0, 2.2, 2.2], size=10.5, center_cols=(1, 2, 3, 4))
    w.para("Ở cả hai tập, B4 có FAR thấp nhất và B0 cao nhất. Trên dev, B1, B1+, B2 và B3 cùng FAR 0,429; trên tập kiểm thử cuối, B2 tách khỏi nhóm này (0,545 so với 0,636–0,667). "
           "FAR trên tập kiểm thử cuối cao hơn dev ở mọi cấu hình; tập kiểm thử cuối có 33 ca thiếu căn cứ, nhiều và đa dạng hơn 7 ca của dev.")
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
         f"Đang thực hiện: tuần {CURRENT_WEEK}/25 (đã qua khoảng 75% thời gian)"),
        ("16/09 – 30/09/2026", "Báo cáo tiến độ giữa kỳ", "Đã báo cáo"),
        ("13/01 – 23/01/2027", "Nộp báo cáo cuối kỳ (Turnitin, hệ thống KLTN, ELIT; 03 cuốn in)", "Kế hoạch: bản thảo đầy đủ trước 13/01"),
        ("18/01 – 22/01/2027", "GVHD xác nhận ra hội đồng", "Kế hoạch: gửi bản hoàn chỉnh trước 15/01"),
        ("15/02 – 20/02/2027", "Gặp và báo cáo GV phản biện", "Chưa đến hạn"),
        ("01/03 – 06/03/2027", "Hội đồng bảo vệ KLTN", "Chưa đến hạn"),
    ], [3.2, 5.4, 3.4])
    w.h2("Đối chiếu với kế hoạch theo tuần")
    w.caption(2, "Kế hoạch tuần (cập nhật 20/11) và kết quả thực tế")
    w.table(["Tuần", "Kế hoạch", "Thực tế", "Đánh giá"], PLAN_CHECK, [2.4, 4.0, 4.0, 1.8], size=10.5)
    w.h2("Tự đánh giá")
    w.bullet("đã có khoá Gemini trả phí và chạy được 8/10 cấu hình của tập kiểm thử cuối, gồm đủ 6 cấu hình chính B0–B4; số liệu sơ bộ về khả năng từ chối nhất quán với dev. "
             "Phần viết đi sớm hơn lịch: đã có nháp Chương 1–4, khung Chương 5 và phần đầu, trong khi lịch đặt việc viết từ 31/12.", "Đã xong: ")
    w.bullet("thực nghiệm trễ khoảng 2 tuần so với lịch (tập kiểm thử cuối đặt ở tuần 17) do thanh toán Gemini bị chặn từ 17/11 đến 09/12; còn 2 ablation, chấm điểm và phân tích.", "Còn mở: ")
    w.bullet("dời chấm điểm sang tuần 19, phân tích sang tuần 20, dùng phần dự phòng của tuần 20–21. Hạn nộp 23/01/2027 giữ nguyên.", "Điều chỉnh: ")
    w.bullet("theo lời dặn của Thầy, nhóm KLTN họp và báo cáo kết quả với Thầy ngày 11/12/2026; báo cáo này là tài liệu cho buổi họp.", "Liên lạc GVHD: ")


def chapter3(w):
    w.h1("KẾ HOẠCH CHI TIẾT TỪ NAY ĐẾN KHI KẾT THÚC ĐỀ TÀI")
    w.para("Các tuần tới xoay quanh việc chạy nốt tập kiểm thử cuối, chấm điểm và phân tích theo phương pháp đã đăng ký trước, rồi điền phần kết quả vào Chương 5 và viết Chương 6. "
           "Tháng 01/2027 giữ nguyên như báo cáo giữa kỳ.")
    w.caption(3, "Kế hoạch theo tuần (cập nhật 10/12/2026)")
    rows = []
    for n, plan, *_ in weeks()[CURRENT_WEEK - 1:]:
        s, e = week_range(n)
        rows.append((str(n), f"{s:%d/%m} – {e:%d/%m}", plan))
    w.table(["Tuần", "Thời gian", "Công việc"], rows, [1, 2.4, 8.6], center_cols=(0, 1))
    w.para("Sau khi nộp: " + "; ".join(f"{a}: {b[0].lower()}{b[1:]}" for a, b in AFTER) + ".")


def chapter4(w):
    w.h1("KHÓ KHĂN, RỦI RO VÀ GIẢI PHÁP KHẮC PHỤC")
    w.caption(4, "Rủi ro và giải pháp")
    w.table(["Khó khăn / rủi ro", "Giải pháp"], RISKS, [4.6, 7.4])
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
