"""Nhớ kết quả truy xuất xuống đĩa: các cấu hình của cùng một lần chạy hỏi lại đúng những truy vấn của nhau, mỗi lượt tìm mất khoảng 9 giây CPU."""
import hashlib
import json
import os
import threading
from pathlib import Path


class CachedRetriever:
    """Bọc một retriever có `search` và `by_id`; kết quả giống hệt retriever gốc vì truy xuất là tất định.

    Chỉ lưu mã chunk và điểm, nội dung lấy lại từ `by_id`. Đổi kho luật hay biến thể chỉ mục thì phải dùng `cache_dir` khác.
    Dùng được từ nhiều luồng: lượt tìm thật chạy lần lượt (mô hình rerank đã dùng hết nhân CPU).
    """

    def __init__(self, inner, cache_dir):
        self.inner, self.cache_dir = inner, Path(cache_dir)
        self._lock = threading.Lock()

    def _load(self, path):
        try:
            return json.loads(path.read_text(encoding="utf-8"))
        except (FileNotFoundError, json.JSONDecodeError):
            return None

    def search(self, query, k=5, date=None):
        """Như `inner.search(query, k, date=date)`: list chunk (dict) kèm `score`, theo thứ hạng."""
        raw = json.dumps([query, k, date], ensure_ascii=False)
        path = self.cache_dir / f"{hashlib.sha256(raw.encode()).hexdigest()}.json"
        pairs = self._load(path)
        if pairs is None:
            with self._lock:
                pairs = self._load(path)  # luồng khác có thể vừa tìm xong đúng truy vấn này
                if pairs is None:
                    pairs = [[c["chunk_id"], c["score"]] for c in self.inner.search(query, k, date=date)]
                    self.cache_dir.mkdir(parents=True, exist_ok=True)
                    tmp = path.with_suffix(f".{os.getpid()}.tmp")
                    tmp.write_text(json.dumps(pairs), encoding="utf-8")
                    tmp.replace(path)  # ghi nguyên tử: dừng giữa chừng không để lại file hỏng
        return [{**self.inner.by_id[cid], "score": score} for cid, score in pairs]
