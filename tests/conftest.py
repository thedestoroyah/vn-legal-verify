import pytest

from legal_verify.store import ArticleStore


def _chunk(law_id, document, number, title, clause, content, effective_date):
    suffix = f"_Khoan{clause}" if clause else ""
    return {"law_id": law_id, "document": document, "article": f"Điều {number}", "article_title": title,
            "clause": f"Khoản {clause}" if clause else None, "chunk_id": f"{law_id}_Dieu{number}{suffix}",
            "content": content, "effective_date": effective_date, "expiry_date": None}


@pytest.fixture
def store():
    """ArticleStore dựng từ chunk giả, đủ cho các test không cần dữ liệu thật."""
    blds = ("BLDS2015", "Bộ luật Dân sự 2015")
    chunks = [
        _chunk(*blds, 468, "Lãi suất", 1, "Lãi suất vay do các bên thỏa thuận, không được vượt quá 20%/năm của khoản tiền vay.", "2017-01-01"),
        _chunk(*blds, 468, "Lãi suất", 2, "Trường hợp lãi suất vượt quá thì phần vượt không có hiệu lực.", "2017-01-01"),
        _chunk(*blds, 357, "Trách nhiệm do chậm thực hiện nghĩa vụ trả tiền", None, "Bên chậm trả tiền phải trả lãi.", "2017-01-01"),
        _chunk("LTM2005", "Luật Thương mại 2005", 306, "Quyền yêu cầu tiền lãi do chậm thanh toán", None, "Bên bị vi phạm có quyền yêu cầu tiền lãi.", "2006-01-01"),
    ]
    laws = {
        "BLDS2015": {"effective_date": "2017-01-01", "expiry_date": None},
        "LTM2005": {"effective_date": "2006-01-01", "expiry_date": None},
        "BLLD2012": {"effective_date": "2013-05-01", "expiry_date": "2021-01-01"},
    }
    return ArticleStore(chunks, laws)
