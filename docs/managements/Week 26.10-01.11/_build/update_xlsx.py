"""Cập nhật tại chỗ file kế hoạch KLTN theo WEEK_UPDATES (giữ nguyên mọi ô khác). Chạy: python update_xlsx.py <plan.xlsx>"""
import sys

from openpyxl import load_workbook
from openpyxl.comments import Comment
from openpyxl.styles import PatternFill

from week_content import WEEK_UPDATES

FIRST_ROW = 14  # dòng của tuần 1 trong bố cục make_xlsx.py giữa kỳ
TODO_FILL = PatternFill("solid", fgColor="FFF2CC")
NOTE = ("% tuần 11 = 90%: phần chạy thử đầu-cuối với API thật đã hoàn tất ngày 29/10 (tuần 12). "
        "Cập nhật 30/10: tuần 12–13 ghi kết quả; tuần 14–15 điều chỉnh vì case xung đột và nhiều bước đã làm sớm "
        "ở tuần 13 và Chương 2 dời sang tuần 14.")


def update(path):
    wb = load_workbook(path)
    ws = wb.active
    for n, (plan, done, pct) in WEEK_UPDATES.items():
        r = FIRST_ROW + n - 1
        assert ws[f"A{r}"].value == n, f"dòng {r} không phải tuần {n}"
        if plan:
            ws[f"D{r}"].value = plan
        if done:
            ws[f"E{r}"].value = done
            ws[f"F{r}"].value = pct
        if n == 13:  # tuần đang diễn ra: SV cập nhật lại cuối tuần
            for col in "EF":
                ws[f"{col}{r}"].fill = TODO_FILL
            ws[f"E{r}"].comment = Comment("Tuần đang diễn ra; SV cập nhật kết quả và % vào cuối tuần (04/11).", "Claude")
        text = max(len(ws[f"D{r}"].value or ""), len(ws[f"E{r}"].value or ""))
        ws.row_dimensions[r].height = max(20, 17 * (text // 44 + 1))
    note = next(c for row in ws.iter_rows(min_col=2, max_col=2) for c in row
                if isinstance(c.value, str) and c.value.startswith(("% hoàn thành tuần 11", "% tuần 11")))
    note.value = NOTE
    wb.save(path)


if __name__ == "__main__":
    update(sys.argv[1])
