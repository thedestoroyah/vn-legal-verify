"""Khối dùng chung cho các cấu hình nhiều bước (B2-B4): truy vấn chuẩn, tìm theo luật, ghi vết LLM, Điều đã thấy."""
from legal_verify import qa_bridge
from legal_verify.qa_bridge import article_key

# Văn bản gốc của từng quan hệ pháp lý (tra theo định danh, không dùng nhãn của bộ test).
RELATION_LAW = {"dan_su": "BLDS2015", "thuong_mai": "LTM2005", "lao_dong": "BLLD2019", "doanh_nghiep": "LDN2020"}


def with_sub_laws(law_ids):
    """`law_ids` cộng mọi nghị định, thông tư hướng dẫn các luật đó trong kho đang dùng (kho mặc định không có văn bản nào như vậy)."""
    return frozenset(law_ids) | {code for code, law in qa_bridge.LAWS.items() if law.get("parent_law") in law_ids}


def canonical_query(case):
    """Truy vấn truy xuất chuẩn của case: câu hỏi nối các dữ kiện (B1 và lượt đầu mọi cấu hình RAG đều dùng)."""
    return case.question + " " + " ".join(case.facts)


def search_laws(retriever, query, k, date, law_ids=None, pool=50):
    """Tìm chunk, tuỳ chọn chỉ giữ chunk thuộc `law_ids`.

    Args:
        retriever: có `search(query, k, date=)`. law_ids: frozenset mã luật hoặc None (không lọc).
        pool: số chunk lấy về trước khi lọc (để lọc xong vẫn còn đủ k).
    Returns:
        list chunk theo thứ hạng gốc, tối đa k phần tử.
    """
    if law_ids is None:
        return retriever.search(query, k, date=date)
    pooled = retriever.search(query, pool, date=date)
    return [c for c in pooled if c["law_id"] in law_ids][:k]


class TracingLLM:
    """Bọc LLM, ghi mọi lượt `chat_json` vào `log` dạng {"messages", "reply"} (reply None khi JSON hỏng)."""

    def __init__(self, llm):
        self._llm = llm
        self.log = []

    # đọc thẳng từ llm để bộ đếm lượt gọi luôn khớp
    requests = property(lambda self: self._llm.requests)
    calls = property(lambda self: self._llm.calls)
    model = property(lambda self: self._llm.model)

    def chat_json(self, messages, **params):
        """Như `llm.chat_json`, kèm ghi vết.

        Raises:
            ValueError: JSON hỏng sau lần thử lại (đã ghi reply=None trước khi ném).
        """
        try:
            reply = self._llm.chat_json(messages, **params)
        except ValueError:
            self.log.append({"messages": messages, "reply": None})
            raise
        self.log.append({"messages": messages, "reply": reply})
        return reply


class SeenArticles:
    """Tập các Điều (theo article_key) đã đưa vào prompt, giữ thứ tự xuất hiện đầu."""

    def __init__(self):
        self._keys = {}

    def add_chunks(self, chunks):
        """Thêm Điều của các chunk truy xuất được."""
        self._keys.update(dict.fromkeys(article_key(c["chunk_id"]) for c in chunks))

    def add_ids(self, ids, store):
        """Thêm Điều của các mã được tra theo định danh; bỏ mã không có trong `store`."""
        self._keys.update(dict.fromkeys(article_key(i) for i in ids if store.exists(i)))

    def keys(self):
        """Các mã Điều đã thấy, theo thứ tự xuất hiện đầu."""
        return tuple(self._keys)
