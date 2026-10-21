import openai
import pytest

from fakes import RAISE_RATE_LIMIT, FakeRetriever, chunk, make_llm
from legal_verify.prompts import ROLES


def test_rate_limit_sentinel_raises(tmp_path):
    llm = make_llm(tmp_path, author=[RAISE_RATE_LIMIT])
    with pytest.raises(openai.RateLimitError):
        llm.chat([{"role": "system", "content": ROLES["author"]}, {"role": "user", "content": "x"}])


def test_fake_retriever_and_chunk():
    r = FakeRetriever(results=[[chunk("LTM2005_Dieu306_Khoan1")]], articles={"BLDS2015_Dieu468": "văn bản"})
    assert r.search("q", 5, "2023-03-01")[0]["clause"] == "Khoản 1"
    assert r.search("q2", 3) == [] and r.searches == [("q", 5, "2023-03-01"), ("q2", 3, None)]
    assert r.get_article("BLDS2015", "468") == "văn bản" and r.lookups == [("BLDS2015", "468")]
