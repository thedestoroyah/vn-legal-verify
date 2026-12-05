"""Sinh báo cáo tiến độ tuần (4 chương) trên template docx giữa kỳ. Chạy: python make_week_docx.py <template.docx> <out.docx>"""
import sys

from docx import Document
from docx.oxml.ns import qn

from week_content import (ABLATION, ABLATION_NOTES, AFTER, AGREEMENT, AGREEMENT_NOTES, ASKS, CHAPTER2_POINTS, CURRENT_WEEK, DECISIONS,
                          DEV_NOTES, DEV_RESULTS, PLAN3_POINTS, PLAN3_TESTS, PLAN_CHECK, REVIEW_FINDINGS, RISKS, TAU_CURVE, week_range, weeks)
import make_docx as M  # Writer, strip_placeholders, fix_cover, signature của bộ giữa kỳ
from docx.oxml import OxmlElement

COVER_LINE = "TIẾN ĐỘ 16/11 – 22/11"  # bìa chỉ đủ chỗ một dòng, dài hơn sẽ đẩy trang bìa sang 2 trang


def retitle_cover(doc):
    """Đổi dòng "BÁO CÁO GIỮA KỲ" trên bìa thành báo cáo tiến độ tuần."""
    for p in doc.paragraphs:
        for r in p.runs:
            if "GIỮA KỲ" in r.text:
                r.text = r.text.replace("GIỮA KỲ", COVER_LINE)


def chapter1(w):
    w.h1("TIẾN ĐỘ THỰC HIỆN VÀ KẾT QUẢ ĐẠT ĐƯỢC TUẦN NÀY")
    w.para("Kỳ báo cáo tính từ sau báo cáo trước (06/11) đến 20/11/2026, ứng với tuần 14 đến đầu tuần 16 theo kế hoạch. Từ 07/11 đến 16/11 không có phiên làm việc nào trên thực nghiệm; "
           "phần lớn công việc làm trong ngày 17/11. Có bốn kết quả chính: lần đầu có kết quả đầy đủ của 6 cấu hình và 4 biến thể ablation trên 28 case dev; "
           "đã đo độ khớp giữa giám khảo và người và chốt tham số; đã viết và cài phương pháp phân tích đăng ký trước; và đã có nháp Chương 2.")
    w.h2("Kết quả trên tập dev (dev-v3, 28 case)")
    w.para("Tag dev-v3, 28 case (21 trả lời được, 7 thiếu căn cứ), model gemini-3.1-flash-lite, giám khảo deepseek-flash, τ = 0. "
           "Cột Đúng là số case trả lời đúng hoặc từ chối đúng. Đây là số liệu trên tập dev, chưa phải kết luận của khoá luận.")
    w.caption(1, "Kết quả 6 cấu hình trên 28 case dev")
    w.table(["Cấu hình", "Đúng /28", "Coverage", "FAR", "FRR", "Selective Acc", "F_claim", "Lượt LLM"], DEV_RESULTS,
            [2.3, 1.3, 1.5, 1.2, 1.2, 1.8, 1.4, 1.3], size=10, center_cols=tuple(range(1, 8)))
    for lead, text in DEV_NOTES:
        w.bullet(text, lead)
    w.h2("Ablation: bỏ từng khối của B4")
    w.caption(1, "Kết quả 4 biến thể ablation trên 28 case dev (τ = 0)")
    w.table(["Biến thể", "Đúng /28", "Coverage", "FAR", "FRR", "So với B4"], ABLATION, [3.2, 1.4, 1.6, 1.3, 1.3, 3.2], size=10, center_cols=(1, 2, 3, 4))
    for lead, text in ABLATION_NOTES:
        w.bullet(text, lead)
    w.caption(1, "Đường cong độ phủ – độ chính xác của B4 theo τ")
    w.table(["τ", "Coverage", "Selective Acc", "FAR", "FRR", "Overall"], TAU_CURVE, [2.2, 2, 2.2, 1.8, 1.8, 2], center_cols=(0, 1, 2, 3, 4, 5))
    w.h2("Đo độ khớp giám khảo – người và chốt tham số")
    w.caption(1, "Độ khớp giữa tác giả (chấm mù) và giám khảo DeepSeek")
    w.table(["Mẫu chấm tay", "Khớp", "Cohen κ"], AGREEMENT, [7, 2.5, 2.5], center_cols=(1, 2))
    for lead, text in AGREEMENT_NOTES:
        w.bullet(text, lead)
    w.h2("Phân tích đăng ký trước (Kế hoạch 3)")
    for lead, text in PLAN3_POINTS:
        w.bullet(text, lead)
    w.caption(1, "Bốn phép thử chính, chạy thử công cụ trên dev-v3")
    w.table(["Mã", "Phép thử", "Kết quả trên 28 case dev", "Kết luận"], PLAN3_TESTS, [1, 4.2, 4.6, 2.2], size=10, center_cols=(0,))
    w.h2("Review cuối mã trước khi chạy tập khoá")
    w.para("Tác giả cho một tác nhân AI độc lập review toàn bộ mã của Kế hoạch 2 trước khi chạy tập khoá. Các lỗi tìm được đều đã sửa, có test đi kèm:")
    for lead, text in REVIEW_FINDINGS:
        w.bullet(text, lead)
    w.h2("Viết khoá luận: Chương 2")
    for lead, text in CHAPTER2_POINTS:
        w.bullet(text, lead)
    w.h2("Các quyết định của tác giả")
    for d in DECISIONS:
        w.bullet(d)


def chapter2(w):
    w.h1("ĐÁNH GIÁ TIẾN ĐỘ SO VỚI KẾ HOẠCH CỦA KHOA")
    w.h2("Đối chiếu với các mốc của Khoa")
    w.caption(2, "Kế hoạch của Khoa và tình trạng thực hiện")
    w.table(["Thời gian", "Mốc của Khoa", "Tình trạng"], [
        ("06/08/2026 – 23/01/2027", "SV thực hiện đề tài (165 ngày)",
         f"Đang thực hiện: tuần {CURRENT_WEEK}/25 (đã qua 15 tuần, khoảng 60% thời gian)"),
        ("16/09 – 30/09/2026", "Báo cáo tiến độ giữa kỳ", "Đã báo cáo"),
        ("13/01 – 23/01/2027", "Nộp báo cáo cuối kỳ (Turnitin, hệ thống KLTN, ELIT; 03 cuốn in)", "Kế hoạch: bản thảo đầy đủ trước 13/01"),
        ("18/01 – 22/01/2027", "GVHD xác nhận ra hội đồng", "Kế hoạch: gửi bản hoàn chỉnh trước 15/01"),
        ("15/02 – 20/02/2027", "Gặp và báo cáo GV phản biện", "Chưa đến hạn"),
        ("01/03 – 06/03/2027", "Hội đồng bảo vệ KLTN", "Chưa đến hạn"),
    ], [3.2, 5.4, 3.4])
    w.h2("Đối chiếu với kế hoạch theo tuần")
    w.caption(2, "Kế hoạch tuần (cập nhật 06/11) và kết quả thực tế")
    w.table(["Tuần", "Kế hoạch", "Thực tế", "Đánh giá"], PLAN_CHECK, [2.4, 4.2, 3.8, 1.8], size=10.5)
    w.h2("Tự đánh giá")
    w.bullet("mã thực nghiệm, bộ chấm và phương pháp phân tích đều xong trước tập khoá; kết quả dev-v3 đo được và đã đo độ khớp giám khảo. "
             "Công việc dồn vào một ngày (17/11) sau mười ngày không làm, nên việc của tuần 14 trễ khoảng 6 ngày nhưng bù hết trong tuần 15.", "Đã xong: ")
    w.bullet("chưa chạy được tập khoá vì Google chưa cho bật thanh toán; chưa nạp DeepSeek; nháp Chương 2 chờ duyệt; Chương 1 và 3 chưa có dàn ý.", "Còn mở: ")
    w.bullet("lịch giữ nguyên (tập khoá ở tuần 17, 26/11 – 02/12). Nếu thanh toán Gemini kéo dài sang tuần 17 thì dùng phần dự phòng của tuần 20–21 và phải quyết lại nơi chạy. Hạn nộp 23/01/2027 giữ nguyên.", "Điều chỉnh: ")
    w.bullet("buổi báo cáo 30/10 không diễn ra; tác giả đã nộp file để Thầy đọc. Chưa có phản hồi mới của Thầy trong kỳ này.", "Liên lạc GVHD: ")


def chapter3(w):
    w.h1("KẾ HOẠCH CHI TIẾT TỪ NAY ĐẾN KHI KẾT THÚC ĐỀ TÀI")
    w.para("Phần chỉnh và đo trên dev đã xong, nên các tuần tới xoay quanh lần chạy tập khoá một lần ở tuần 17, rồi phân tích theo phương pháp đã đăng ký trước. "
           "Tuần 20–21 để dự phòng. Tháng 01/2027 giữ nguyên như báo cáo giữa kỳ.")
    w.caption(3, "Kế hoạch theo tuần (cập nhật 20/11/2026)")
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
