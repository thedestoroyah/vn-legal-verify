from fakes import chunk
from legal_verify.retrieval_cache import CachedRetriever


class Inner:
    def __init__(self):
        self.by_id = {i: {k: v for k, v in chunk(i).items() if k != "score"} for i in ("BLDS2015_Dieu1", "BLDS2015_Dieu2")}
        self.calls = []

    def search(self, query, k=5, date=None):
        self.calls.append((query, k, date))
        return [{**self.by_id[i], "score": 0.25} for i in list(self.by_id)[:k]]


def test_repeated_search_reads_disk_and_returns_identical_chunks(tmp_path):
    inner = Inner()
    first = CachedRetriever(inner, tmp_path).search("vay", 2, date="2024-01-01")
    again = CachedRetriever(inner, tmp_path).search("vay", 2, date="2024-01-01")  # đối tượng khác: đọc từ đĩa
    assert again == first and len(first) == 2 and len(inner.calls) == 1


def test_query_k_and_date_are_part_of_the_key(tmp_path):
    inner = Inner()
    r = CachedRetriever(inner, tmp_path)
    for args in (("vay", 2, None), ("vay", 1, None), ("vay", 2, "2024-01-01"), ("thuê", 2, None)):
        r.search(args[0], args[1], date=args[2])
    assert len(inner.calls) == 4


def test_corrupt_cache_file_is_recomputed(tmp_path):
    inner = Inner()
    r = CachedRetriever(inner, tmp_path)
    first = r.search("vay", 2)
    next(tmp_path.glob("*.json")).write_text("{hỏng")
    assert r.search("vay", 2) == first and len(inner.calls) == 2
