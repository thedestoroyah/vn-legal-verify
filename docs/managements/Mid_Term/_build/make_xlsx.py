"""Sinh file Excel kế hoạch KLTN theo bố cục mẫu kế hoạch của Khoa. Chạy: python make_xlsx.py <out.xlsx>"""
import sys
from datetime import datetime

from openpyxl import Workbook
from openpyxl.comments import Comment
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side

from content import ADVISOR, AFTER, MSSV, START, STUDENT, TITLE_VI, WEEKS

TNR = "Times New Roman"
THIN = Side(style="thin")
BOX = Border(left=THIN, right=THIN, top=THIN, bottom=THIN)
HEAD_FILL = PatternFill("solid", fgColor="E2EFDA")   # màu tiêu đề bảng của mẫu Khoa
MILE_FILL = PatternFill("solid", fgColor="D9EAD3")   # màu dòng mốc của mẫu Khoa
TODO_FILL = PatternFill("solid", fgColor="FFF2CC")   # ô SV cần tự xác nhận/bổ sung
WRAP = Alignment(horizontal="left", wrap_text=True, vertical="top")
CENTER = Alignment(horizontal="center", vertical="center", wrap_text=True)


def font(size=13, bold=False, italic=False):
    return Font(name=TNR, size=size, bold=bold, italic=italic)


def put(ws, ref, value, **style):
    c = ws[ref]
    c.value = value
    for k, v in style.items():
        setattr(c, k, v)
    return c


def build(path):
    wb = Workbook()
    ws = wb.active
    ws.title = "Kế hoạch KLTN"
    for col, w in {"A": 8, "B": 13, "C": 13, "D": 58, "E": 58, "F": 13}.items():
        ws.column_dimensions[col].width = w

    ws.merge_cells("A1:D1")
    put(ws, "A1", "TRƯỜNG ĐẠI HỌC TÔN ĐỨC THẮNG\nKHOA CÔNG NGHỆ THÔNG TIN", font=font(11, True), alignment=CENTER)
    ws.row_dimensions[1].height = 32
    ws.merge_cells("A2:F2")
    put(ws, "A2", "KẾ HOẠCH THỰC HIỆN KHOÁ LUẬN TỐT NGHIỆP - NĂM HỌC 2026–2027", font=font(16, True), alignment=CENTER)
    ws.row_dimensions[2].height = 26

    info = [
        (4, "THÔNG TIN SINH VIÊN", None, True),
        (5, "Họ và tên:", STUDENT, False),
        (6, "MSSV:", MSSV, False),
        (7, "THÔNG TIN ĐỀ TÀI", None, True),
        (8, "GV hướng dẫn:", ADVISOR, False),
        (9, "Mã đề tài:", "", False),
        (10, "Tên đề tài:", TITLE_VI, False),
        (11, "Ngày bắt đầu:", START.strftime("%d/%m/%Y"), False),
    ]
    for r, label, val, head in info:
        ws.merge_cells(f"A{r}:C{r}")
        put(ws, f"A{r}", label, font=font(13, head))
        if val is not None:
            ws.merge_cells(f"D{r}:F{r}")
            put(ws, f"D{r}", val, font=font(13, r == 10), alignment=Alignment(wrap_text=True, vertical="top"))
    ws["D9"].fill = TODO_FILL
    ws["D9"].comment = Comment("SV điền mã đề tài trên ELIT.", "Claude")
    ws.row_dimensions[10].height = 36

    hdr = 13
    for col, text in zip("ABCDEF", ["Tuần", "Từ", "Đến", "Công việc cần làm", "Công việc đã làm", "% hoàn thành"]):
        put(ws, f"{col}{hdr}", text, font=font(13, True), fill=HEAD_FILL, alignment=CENTER, border=BOX)

    first = hdr + 1
    for i, (n, plan, done, pct, milestone, confirm) in enumerate(WEEKS):
        r = first + i
        put(ws, f"A{r}", n, alignment=CENTER)
        if i == 0:
            put(ws, f"B{r}", datetime(START.year, START.month, START.day), alignment=CENTER)
        else:
            put(ws, f"B{r}", f"=C{r - 1}+1", alignment=CENTER)
        put(ws, f"C{r}", f"=B{r}+6", alignment=CENTER)
        put(ws, f"D{r}", plan, alignment=WRAP)
        put(ws, f"E{r}", done or (None if confirm else "Chưa đến hạn"), alignment=WRAP)
        put(ws, f"F{r}", pct, alignment=CENTER, number_format="0%")
        for col in "ABCDEF":
            c = ws[f"{col}{r}"]
            c.border = BOX
            c.font = font(13, milestone and col == "D")
            if milestone:
                c.fill = MILE_FILL
        ws[f"B{r}"].number_format = ws[f"C{r}"].number_format = "dd/mm/yyyy"
        if confirm:
            for col in "EF":
                ws[f"{col}{r}"].fill = TODO_FILL
            ws[f"E{r}"].comment = Comment("Dựng lại từ lịch sử trao đổi; SV xác nhận hoặc sửa cho đúng thực tế.", "Claude")
        lines = max(len(plan), len(done or "")) // (40 if milestone else 48) + 1
        ws.row_dimensions[r].height = max(20, 17 * lines)

    last = first + len(WEEKS) - 1
    r = last + 1
    for when, what in AFTER:
        ws.merge_cells(f"B{r}:C{r}")
        put(ws, f"B{r}", when, alignment=CENTER)
        ws.merge_cells(f"D{r}:F{r}")
        put(ws, f"D{r}", what.upper(), font=font(13, True), alignment=CENTER)
        for col in "ABCDEF":
            ws[f"{col}{r}"].border = BOX
            ws[f"{col}{r}"].fill = MILE_FILL
            if col != "D":
                ws[f"{col}{r}"].font = font()
        ws.row_dimensions[r].height = 20
        r += 1

    r += 1
    put(ws, f"A{r}", "Ghi chú:", font=font(12, True))
    put(ws, f"B{r}", "Dòng nền xanh: mốc của Khoa/đề tài. Ô nền vàng: SV cần xác nhận hoặc bổ sung. "
        "Tuần tính 7 ngày từ ngày bắt đầu (cột Từ/Đến là công thức).", font=font(12, italic=True))
    r += 1
    put(ws, f"B{r}", "% hoàn thành tuần 11 = 90%: chưa chạy thử đầu-cuối với API thật (cần khoá API).", font=font(12, italic=True))
    r += 2
    ws.merge_cells(f"E{r}:F{r}")
    put(ws, f"E{r}", "GIẢNG VIÊN HƯỚNG DẪN KÝ XÁC NHẬN", font=font(13, True), alignment=CENTER)
    ws.merge_cells(f"E{r + 1}:F{r + 1}")
    put(ws, f"E{r + 1}", "(Ký và ghi rõ họ và tên)", font=font(12, italic=True), alignment=CENTER)
    ws.merge_cells(f"E{r + 5}:F{r + 5}")
    put(ws, f"E{r + 5}", ADVISOR, font=font(13, True), alignment=CENTER)

    ws.freeze_panes = f"A{first}"
    ws.page_setup.orientation = "landscape"
    ws.page_setup.paperSize = ws.PAPERSIZE_A4
    ws.page_setup.fitToWidth = 1
    ws.page_setup.fitToHeight = 0
    ws.sheet_properties.pageSetUpPr.fitToPage = True
    ws.print_title_rows = f"{hdr}:{hdr}"
    ws.page_margins.left = ws.page_margins.right = 0.4
    wb.save(path)


if __name__ == "__main__":
    build(sys.argv[1])
