"""Đối chiếu mã Điều và câu trích «…» trong một file Markdown với kho luật (dùng cho danh sách cặp xung đột).

Chạy: python -m legal_verify.check_quotes data/cases/conflict_candidates.md
"""
import re
import sys
from pathlib import Path

_ID_RE = re.compile(r"`([A-Z]+\d{4}_Dieu\d+(?:_Khoan\d+)?)`")
_QUOTE_RE = re.compile(r"`([A-Z]+\d{4}_Dieu\d+(?:_Khoan\d+)?)`, trích: «([^»]+)»")


def _squash(s):
    return " ".join(s.split())


def check_quotes(text, store):
    """Trả danh sách lỗi (rỗng nếu mọi mã có trong kho và mọi câu trích nằm nguyên văn trong Điều tương ứng).

    Args:
        text: nội dung Markdown; mã viết trong backtick, câu trích theo dạng `` `<mã>`, trích: «…» ``.
        store: có `exists(cid)` và `article_text(cid)` như ArticleStore.
    """
    errors = [f"không có trong kho: {cid}" for cid in dict.fromkeys(_ID_RE.findall(text)) if not store.exists(cid)]
    # shortcut: chỉ kiểm câu trích nằm trong Điều, chưa kiểm đúng Khoản; nâng cấp nếu ArticleStore lộ text cấp Khoản
    for cid, quote in _QUOTE_RE.findall(text):
        if store.exists(cid) and _squash(quote) not in _squash(store.article_text(cid)):
            errors.append(f"câu trích không khớp {cid}: «{quote}»")
    return errors


def main(argv=None):
    """Điểm vào CLI; in từng lỗi, trả mã thoát 0 nếu sạch, 1 nếu có lỗi."""
    from legal_verify.store import ArticleStore  # import trễ để test không phải nạp kho thật
    path = Path((argv or sys.argv[1:])[0])
    errors = check_quotes(path.read_text(encoding="utf-8"), ArticleStore.from_qa())
    for e in errors:
        print(e)
    print(f"{len(errors)} lỗi")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
