"""Kho văn bản luật chỉ đọc: kiểm tra mã trích dẫn, lấy toàn văn Điều, kiểm tra hiệu lực."""
import json

from legal_verify.qa_bridge import QA_DIR, article_chunks, article_key
from src.ingestion.legal_chunker import read_jsonl


class ArticleStore:
    """Tra cứu theo mã Khoản (`BLDS2015_Dieu468_Khoan1`) hoặc mã Điều (`BLDS2015_Dieu468`)."""

    def __init__(self, chunks, laws):
        """Args:
            chunks: chunk cấp Khoản của vn-legal-qa (dict có chunk_id, document, article_title, ...).
            laws: law_id -> {effective_date, expiry_date, ...}.
        """
        self._ids = frozenset(c["chunk_id"] for c in chunks)
        self._articles = {a["chunk_id"]: a for a in article_chunks(chunks)}
        self._laws = dict(laws)
        self.law_ids = frozenset(laws)

    @classmethod
    def from_qa(cls):
        """Dựng kho từ chunks.jsonl và laws.json của vn-legal-qa."""
        chunks = read_jsonl(QA_DIR / "data/processed/chunks.jsonl")
        laws = json.loads((QA_DIR / "data/raw/laws.json").read_text(encoding="utf-8"))
        return cls(chunks, laws)

    def exists(self, cid):
        """True nếu cid là mã Khoản hoặc mã Điều có trong kho."""
        return cid in self._ids or cid in self._articles

    def article_text(self, cid):
        """Toàn văn Điều chứa mã cid (dạng "<văn bản> Điều N. <tiêu đề>\\n<nội dung>"), None nếu không có."""
        art = self._articles.get(article_key(cid))
        if art is None:
            return None
        return f"{art['document']} {art['article']}. {art['article_title']}\n{art['content']}"

    def in_force(self, law_id, date):
        """Luật còn hiệu lực tại date (YYYY-MM-DD); date None nghĩa là hiện nay (chưa hết hiệu lực)."""
        law = self._laws[law_id]
        expiry = law.get("expiry_date")
        if date is None:
            return expiry is None
        return law["effective_date"] <= date and (expiry is None or date < expiry)
