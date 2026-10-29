from types import SimpleNamespace

from legal_verify.check_quotes import check_quotes

TEXTS = {"LTM2005_Dieu319": "Luật Thương mại 2005 Điều 319. Thời hiệu khởi kiện\nThời hiệu   khởi kiện là hai năm, kể từ thời điểm"}
STORE = SimpleNamespace(exists=lambda cid: cid.startswith("LTM2005_Dieu319"),
                        article_text=lambda cid: TEXTS.get(cid.split("_Khoan")[0]))


def test_accepts_quote_found_in_article_ignoring_whitespace():
    assert check_quotes("`LTM2005_Dieu319_Khoan1`, trích: «khởi kiện là hai\nnăm»", STORE) == []


def test_reports_unknown_id_and_wrong_quote():
    errors = check_quotes("`LTM2005_Dieu999` và `LTM2005_Dieu319`, trích: «ba năm»", STORE)
    assert errors == ["không có trong kho: LTM2005_Dieu999", "câu trích không khớp LTM2005_Dieu319: «ba năm»"]
