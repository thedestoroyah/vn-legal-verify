"""Đếm trang thân bài (Chương 1 đến hết Chương 6), kể cả và không kể bảng: Trường giới hạn 80 trang không tính bảng biểu, phụ lục.

Chạy (từ vn-legal-verify/, khoảng 25 giây, không ghi vào docs/): PYTHONPATH=. $PY docs/thesis/dem_trang.py
Không chạy cùng lúc với build_docx.py: OnlyOffice dùng chung thư mục tạm nên hai lượt dựng làm hỏng nhau.
"""
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

import build_docx

TABLE = re.compile(r"(?m)^(?:\|.*|\*\*Bảng \d+\.\d+\.\*\*.*)\n?")


def body_pages(source, tables=True):
    """Dựng PDF từ các chương trong `source` rồi trả số trang từ đầu Chương 1 tới trước danh mục tài liệu tham khảo.

    Raises:
        RuntimeError: không dựng được PDF, hoặc không thấy đủ sáu chương.
    """
    with tempfile.TemporaryDirectory() as tmp:
        folder = Path(tmp) / "thesis"
        shutil.copytree(source, folder, ignore=shutil.ignore_patterns("*.docx", "*.pdf", "__pycache__"))
        if not tables:
            for path in folder.glob("chuong[1-6].md"):
                path.write_text(TABLE.sub("", path.read_text(encoding="utf-8")), encoding="utf-8")
        build_docx.THESIS, pdf = folder, folder / "o.pdf"
        sys.argv = ["build_docx", "--out", str(folder / "o.docx"), "--pdf", str(pdf)]
        build_docx.main()
        text = subprocess.run(["pdftotext", "-layout", str(pdf), "-"], capture_output=True, text=True).stdout
    pages = text.split("\f")
    chapters = [i for i, p in enumerate(pages) if re.search(r"(?m)^\s*CHƯƠNG \d\b", p) and "....." not in p]
    refs = [i for i, p in enumerate(pages) if re.search(r"(?m)^\s*TÀI LIỆU THAM KHẢO\s*$", p) and "....." not in p]
    if len(chapters) != 6 or not refs:
        raise RuntimeError(f"không dựng đủ sáu chương (thấy {len(chapters)})")
    return refs[-1] - chapters[0]


if __name__ == "__main__":
    here = Path(__file__).resolve().parent
    print("kể cả bảng:", body_pages(here), "trang")
    print("không kể bảng:", body_pages(here, tables=False), "trang (giới hạn 80)")
