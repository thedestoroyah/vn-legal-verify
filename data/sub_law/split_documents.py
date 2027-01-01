"""Tách nghị định, thông tư từ trang Cổng Pháp luật quốc gia thành chunk cùng định dạng với kho luật hiện có.

Chạy từ gốc repo: python data/sub_law/split_documents.py <thư mục chứa <ItemID>.html>
Trang nguồn: https://phapluat.gov.vn/legal-documents/<ItemID> (cùng ItemID với vbpl.vn).
"""
import html
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1]))
from legal_verify.qa_bridge import article_key  # noqa: E402
from src.ingestion.legal_chunker import chunk_law, write_jsonl  # noqa: E402

ARTICLE = re.compile(r"(?m)^\s*Điều (\d+)\.")
# Phần sau chữ ký là biểu mẫu, phụ lục: cũng có "Điều 1." nên phải cắt bỏ
END = re.compile(r"(?m)^\s*(Nơi nhận|TM\. CHÍNH PHỦ|KT\. BỘ TRƯỞNG|BỘ TRƯỞNG\s*$|Tiện ích\s*$|Ghi chú|Văn bản gốc|PHỤ LỤC)")

# Bộ tách chỉ biết Chương và Mục; dòng "Tiểu mục N" cùng dòng tên của nó sẽ dính vào Khoản cuối của Điều trước nếu không bỏ
SUBSECTION = re.compile(r"(?m)^\s*Tiểu mục \d+\s*\n.*\n")
HEADING = re.compile(r"(?m)^\s*(Chương|Mục|Tiểu mục) [IVXLC\d]+\s*$")

# Lỗi gõ của trang nguồn ở NĐ 01/2021: Khoản 1 Điều 16 thiếu dấu chấm, Khoản 1 Điều 57 thiếu số
FIXES = (("1 Trực tiếp nhận hồ sơ", "1. Trực tiếp nhận hồ sơ"),
         ("Cổ đông sáng lập quy định tại khoản 4 Điều 4", "1. Cổ đông sáng lập quy định tại khoản 4 Điều 4"))


def page_text(page):
    """Đổi HTML của trang thành văn bản, mỗi đoạn một dòng."""
    text = re.sub(r"(?s)<(script|style)[^>]*>.*?</\1>", " ", page)
    text = re.sub(r"(?i)<(br|/p|/div|/li|/h\d|/tr|/td)[^>]*>", "\n", text)
    text = html.unescape(re.sub(r"<[^>]+>", "", text)).replace("\xa0", " ")
    text = re.sub(r"\n\s*\n+", "\n", re.sub(r"[ \t]+", " ", text))
    for wrong, right in FIXES:
        text = re.sub(rf"\n\s*{wrong}", f"\n{right}", text)
    return text


def body(text):
    """Phần thân văn bản, từ Chương I (hoặc Điều 1) đến trước chữ ký."""
    first = ARTICLE.search(text).start()
    chapter = text.rfind("Chương I", 0, first)
    start = chapter if 0 <= chapter and first - chapter < 400 else first
    end = END.search(text, first)
    # tiêu đề Điều có trang đặt ở dòng kế
    return re.sub(r"(?m)^\s*(Điều \d+\.)\s*\n\s*", r"\1 ", SUBSECTION.sub("", text[start:end.start() if end else len(text)]))


def check(law_id, chunks):
    """Ném ValueError nếu thiếu Điều, số Khoản trong một Điều không liên tục, hoặc tiêu đề Chương, Mục lẫn vào nội dung."""
    if stray := [c["chunk_id"] for c in chunks if HEADING.search(c["content"])]:
        raise ValueError(f"{law_id}: tiêu đề lẫn vào nội dung {stray}")
    clauses = {}
    for c in chunks:
        clauses.setdefault(int(article_key(c["chunk_id"]).split("_Dieu")[1]), []).append(c["clause"])
    if sorted(clauses) != list(range(1, len(clauses) + 1)):
        raise ValueError(f"{law_id}: thiếu Điều")
    for number, names in clauses.items():
        got = [int(n.split()[-1]) for n in names if n]
        if got != list(range(1, len(got) + 1)):
            raise ValueError(f"{law_id} Điều {number}: số Khoản không liên tục {got}")


def main(src):
    laws = json.loads((HERE / "laws.json").read_text(encoding="utf-8"))
    out = []
    for law_id, law in laws.items():
        page = (Path(src) / f"{law['source'].rsplit('/', 1)[1]}.html").read_text(encoding="utf-8")
        chunks = chunk_law(body(page_text(page)), {"law_id": law_id, **law})
        check(law_id, chunks)
        print(f"{law_id}: {len({article_key(c['chunk_id']) for c in chunks})} Điều, {len(chunks)} đoạn")
        out += chunks
    write_jsonl(HERE / "chunks.jsonl", out)
    print(f"tổng {len(out)} đoạn")


if __name__ == "__main__":
    main(sys.argv[1])
