from legal_verify.store import ArticleStore


def test_exists_accepts_clause_and_article_ids(store):
    assert store.exists("BLDS2015_Dieu468_Khoan1") and store.exists("BLDS2015_Dieu468")
    assert not store.exists("BLDS2015_Dieu999") and not store.exists("BLDS_Dieu468")


def test_article_text_joins_clauses(store):
    text = store.article_text("BLDS2015_Dieu468_Khoan2")
    assert text.startswith("Bộ luật Dân sự 2015 Điều 468.")
    assert "1. " in text and "2. " in text
    assert store.article_text("BLDS2015_Dieu999") is None


def test_in_force_window(store):
    assert store.in_force("BLDS2015", "2020-01-01") and not store.in_force("BLDS2015", "2016-12-31")
    assert not store.in_force("BLLD2012", "2021-01-01") and store.in_force("BLLD2012", "2020-12-31")
    assert store.in_force("BLDS2015", None) and not store.in_force("BLLD2012", None)


def test_from_qa_loads_four_laws():
    s = ArticleStore.from_qa()
    assert {"BLDS2015", "LDN2020", "LTM2005", "BLLD2019"} <= s.law_ids
    assert s.exists("LTM2005_Dieu319") and s.exists("BLDS2015_Dieu429")
