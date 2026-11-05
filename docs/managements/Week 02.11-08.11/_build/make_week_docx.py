"""Sinh báo cáo tiến độ tuần (4 chương) trên template docx giữa kỳ. Chạy: python make_week_docx.py <template.docx> <out.docx>"""
import sys

from docx import Document
from docx.oxml.ns import qn

from week_content import (AFTER, ASKS, CASE_MATRIX, CURRENT_WEEK, DECISIONS, DEV_NOTES, DEV_RESULTS, PLAN2_TASKS, PLAN_CHECK,
                          REPLAY, REVIEW_FINDINGS, RISKS, SMOKE_V3, SPLIT, TAU_CURVE, TEST_SET_STEPS, week_range, weeks)
import make_docx as M  # Writer, strip_placeholders, fix_cover, signature của bộ giữa kỳ
from docx.oxml import OxmlElement

COVER_LINE = "TIẾN ĐỘ 02/11 – 08/11"  # bìa chỉ đủ chỗ một dòng, dài hơn sẽ đẩy trang bìa sang 2 trang


def retitle_cover(doc):
    """Đổi dòng "BÁO CÁO GIỮA KỲ" trên bìa thành báo cáo tiến độ tuần."""
    for p in doc.paragraphs:
        for r in p.runs:
            if "GIỮA KỲ" in r.text:
                r.text = r.text.replace("GIỮA KỲ", COVER_LINE)


def chapter1(w):
    w.h1("TIẾN ĐỘ THỰC HIỆN VÀ KẾT QUẢ ĐẠT ĐƯỢC TUẦN NÀY")
    w.para("Kỳ báo cáo tính từ sau báo cáo trước (30/10) đến 06/11/2026, ứng với cuối tuần 13 và đầu tuần 14 theo kế hoạch. Có ba kết quả chính: "
           "bộ dữ liệu kiểm thử đủ 150 case, đã được người học Luật kiểm và đóng băng; Kế hoạch 2 đã cài đặt xong B2, B3, B4 cùng 4 biến thể ablation; "
           "và lần đầu có kết quả của cả 6 cấu hình trên tập dev. Các việc này sớm hơn kế hoạch khoảng 3–4 tuần.")
    w.h2("Bộ dữ liệu kiểm thử: 150 case, đã đóng băng")
    w.caption(1, "Số case theo luật và nhóm")
    w.table(["Văn bản", "Một bước", "Nhiều bước", "Xung đột", "Thiếu căn cứ", "Tổng"], CASE_MATRIX,
            [3.8, 1.6, 1.6, 1.6, 1.8, 1.6], center_cols=(1, 2, 3, 4, 5))
    w.caption(1, "Chia tập dev và tập khoá")
    w.table(["Tập", "Một bước", "Nhiều bước", "Xung đột", "Thiếu căn cứ", "Tổng"], SPLIT,
            [3.8, 1.6, 1.6, 1.6, 1.8, 1.6], center_cols=(1, 2, 3, 4, 5))
    for lead, text in TEST_SET_STEPS:
        w.bullet(text, lead)
    w.h2("Kế hoạch 2: cài đặt B2, B3, B4 và công cụ")
    w.para("Mỗi task do một tác nhân AI cài đặt theo TDD, một tác nhân khác review độc lập, sửa đến khi review sạch. Số bài kiểm thử tự động tăng từ 162 lên 305, đều đạt.")
    w.caption(1, "Các task của Kế hoạch 2")
    w.table(["Task", "Nội dung", "Tình trạng"], PLAN2_TASKS, [1, 8, 3], center_cols=(0,))
    w.h2("Rà soát toàn nhánh trước khi chạy thật")
    w.para("Trước khi dùng quota, tác giả cho chạy một lượt review toàn nhánh có dùng dữ liệu thật. Các lỗi tìm được đều đã sửa:")
    for lead, text in REVIEW_FINDINGS:
        w.bullet(text, lead)
    w.h2("Kết quả trên tập dev")
    w.para("Tag dev-v2, 20 case (16 trả lời được, 4 thiếu căn cứ), model gemini-3.1-flash-lite, giám khảo deepseek-flash, không có lỗi giám khảo. "
           "8 case dev mới chưa chạy cấu hình nào.")
    w.caption(1, "Kết quả 6 cấu hình trên 20 case dev")
    w.table(["Cấu hình", "Đúng /16", "Từ chối đúng /4", "Tổng /20", "Từ chối nhầm", "Cit P", "Cit R", "F_claim", "E1", "Lượt LLM"],
            DEV_RESULTS, [2.1, 1, 1.2, 1, 1.1, 1.1, 1.1, 1.2, 0.7, 1.1], size=10, center_cols=tuple(range(1, 10)))
    w.caption(1, "Đường cong độ phủ – độ chính xác của B4 theo τ")
    w.table(["τ", "Coverage", "Selective Acc", "FAR", "FRR", "Overall"], TAU_CURVE, [2.2, 2, 2.2, 1.8, 1.8, 2], center_cols=(0, 1, 2, 3, 4, 5))
    for lead, text in DEV_NOTES:
        w.bullet(text, lead)
    w.h2("Phân tích bộ kiểm chứng ③ và chỉnh sửa trên dev (06/11)")
    w.para("Vì B3 trùng hệt B1, tác giả phát lại riêng bước kiểm chứng trên 16 câu B3 đã trả lời (6 sai, 10 đúng). Kết quả cho thấy các mệnh đề mà bộ kiểm chứng nhận phần lớn là câu "
           "chép lại luật nên đúng thật, còn lỗi nằm ở phần áp dụng vào tình huống. Tuy nhiên, đưa thêm kết luận vào bước kiểm chứng không bắt được thêm câu sai nào:")
    w.caption(1, "Phát lại bước kiểm chứng trên 16 câu của B3")
    w.table(["Biến thể", "Bắt được câu sai", "Báo nhầm câu đúng"], REPLAY, [7, 2.5, 2.5], center_cols=(1, 2))
    w.para("Thử thêm prompt tách mệnh đề của giám khảo trên Gemini: bắt được 1/4 câu sai có chấm mệnh đề, trong khi DeepSeek với cùng prompt bắt 3/4 (lưu ý nhãn đúng/sai cũng do DeepSeek chấm nên "
           "so sánh này không độc lập hẳn). Như vậy hạn chế chủ yếu nằm ở việc model tự kiểm đầu ra của chính nó, không phải ở câu chữ prompt.")
    w.para("Tác giả chọn giữ Gemini và dùng prompt mới, đồng thời sửa một đợt các nguyên nhân khiến B4 từ chối nhầm (commit a74b8a9). Chạy thử trên 8 case (4 case từ chối nhầm và 4 case thiếu căn cứ):")
    w.caption(1, "Chạy thử B4 sau khi chỉnh trên 8 case dev")
    w.table(["Case", "Trước khi chỉnh", "Sau khi chỉnh"], SMOKE_V3, [3.6, 2.4, 6])
    w.para("Tính riêng 8 case này ở τ = 0,7, B4 được thêm ld_mh_06 nhưng mất tm_in_04 (từ chối đúng từ 4/4 xuống 3/4), nên chưa tăng; 12 case còn lại chưa chạy. "
           "Đây mới là kết quả chạy thử, chưa chấm giám khảo. Kết quả chính thức sẽ có sau lượt chạy dev-v3 trên 28 case.")
    w.h2("Các quyết định của tác giả trong tuần")
    for d in DECISIONS:
        w.bullet(d)


def chapter2(w):
    w.h1("ĐÁNH GIÁ TIẾN ĐỘ SO VỚI KẾ HOẠCH CỦA KHOA")
    w.h2("Đối chiếu với các mốc của Khoa")
    w.caption(2, "Kế hoạch của Khoa và tình trạng thực hiện")
    w.table(["Thời gian", "Mốc của Khoa", "Tình trạng"], [
        ("06/08/2026 – 23/01/2027", "SV thực hiện đề tài (165 ngày)",
         f"Đang thực hiện: tuần {CURRENT_WEEK}/25 (đã qua 13 tuần, khoảng 52% thời gian)"),
        ("16/09 – 30/09/2026", "Báo cáo tiến độ giữa kỳ", "Đã báo cáo"),
        ("13/01 – 23/01/2027", "Nộp báo cáo cuối kỳ (Turnitin, hệ thống KLTN, ELIT; 03 cuốn in)", "Kế hoạch: bản thảo đầy đủ trước 13/01"),
        ("18/01 – 22/01/2027", "GVHD xác nhận ra hội đồng", "Kế hoạch: gửi bản hoàn chỉnh trước 15/01"),
        ("15/02 – 20/02/2027", "Gặp và báo cáo GV phản biện", "Chưa đến hạn"),
        ("01/03 – 06/03/2027", "Hội đồng bảo vệ KLTN", "Chưa đến hạn"),
    ], [3.2, 5.4, 3.4])
    w.h2("Đối chiếu với kế hoạch theo tuần")
    w.caption(2, "Kế hoạch tuần và kết quả thực tế")
    w.table(["Tuần", "Kế hoạch", "Thực tế", "Đánh giá"], PLAN_CHECK, [2.4, 4.2, 3.4, 2], size=10.5)
    w.h2("Tự đánh giá")
    w.bullet("bộ test đã đủ, đã được người học Luật kiểm và đóng băng từ 06/11 (hạn 30/11), lại mở rộng từ khoảng 100 lên 150 case; B2, B3, B4 đã cài xong và chạy dev, sớm khoảng 3–4 tuần.",
             "Vượt tiến độ: ")
    w.bullet("bộ kiểm chứng ③ gần như chưa có tác dụng và B4 từ chối nhầm nhiều, lần chỉnh đầu chưa làm tăng kết quả trên 8 case chạy thử; chưa chạy 28 case và 4 ablation trên dev; tác giả chưa chấm tay 50 cặp NLI và 30 câu trả lời; "
             "Chương 2 mới là bản nháp.", "Còn mở: ")
    w.bullet("thời gian dư của tháng 11 dành cho việc chỉnh trên dev và đo độ khớp giám khảo, rồi đưa lần chạy tập khoá lên cuối tháng 11. Hạn nộp 23/01/2027 giữ nguyên.", "Điều chỉnh: ")
    w.bullet("buổi báo cáo 30/10 không diễn ra; tác giả đã nộp file để Thầy đọc.", "Liên lạc GVHD: ")


def chapter3(w):
    w.h1("KẾ HOẠCH CHI TIẾT TỪ NAY ĐẾN KHI KẾT THÚC ĐỀ TÀI")
    w.para("Vì bộ test và B2–B4 đã xong sớm, các tuần 14–21 được điều chỉnh: phần còn lại của tháng 11 chỉnh và đo trên dev, chạy tập khoá từ cuối tháng 11, tháng 12 phân tích và viết; "
           "tuần 20–21 để dự phòng. Tháng 01/2027 giữ nguyên như báo cáo giữa kỳ.")
    w.caption(3, "Kế hoạch theo tuần (cập nhật 06/11/2026)")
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
