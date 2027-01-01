"""Dựng kho mở rộng data/sub_law/kho/ (5 văn bản của vn-legal-qa cộng 8 nghị định, thông tư), cùng bố cục để chọn bằng LEGAL_CORPUS.

Chạy từ gốc repo, khoảng 30 phút CPU, cần khoảng 3 GB RAM trống; dừng giữa chừng thì chạy lại, đoạn đã nạp được bỏ qua:
    PYTHONPATH=. .venv/bin/python data/sub_law/build_corpus.py
"""
import json
import shutil
import time
from pathlib import Path

import chromadb

from legal_verify.qa_bridge import QA_DIR, read_laws
from src.ingestion.index import COLLECTION, build_index, make_embedder
from src.ingestion.legal_chunker import read_jsonl, write_jsonl

HERE = Path(__file__).resolve().parent
STEP = 128  # số đoạn nạp mỗi lượt, để dừng giữa chừng không mất nhiều


def merge(target, extra=HERE, base=QA_DIR):
    """Ghi laws.json và chunks.jsonl gộp vào `target/data/`, văn bản cũ trước.

    Returns:
        list mọi chunk của kho mới.
    Raises:
        ValueError: `extra` có mã văn bản đã nằm trong `base`.
    """
    old, new = read_laws(base), json.loads((Path(extra) / "laws.json").read_text(encoding="utf-8"))
    if clash := sorted(old.keys() & new.keys()):
        raise ValueError(f"mã văn bản đã có trong kho cũ: {', '.join(clash)}")
    chunks = read_jsonl(Path(base) / "data/processed/chunks.jsonl") + read_jsonl(Path(extra) / "chunks.jsonl")
    laws_path = Path(target) / "data/raw/laws.json"
    laws_path.parent.mkdir(parents=True, exist_ok=True)
    laws_path.write_text(json.dumps({**old, **new}, ensure_ascii=False, indent=2), encoding="utf-8")
    write_jsonl(Path(target) / "data/processed/chunks.jsonl", chunks)
    return chunks


def index(target, chunks, embed, base=QA_DIR):
    """Chép chỉ mục của `base` (nếu `target` chưa có) rồi nạp các chunk còn thiếu hoặc đã đổi nội dung; trả số chunk vừa nạp.

    Raises:
        RuntimeError: nạp xong mà số đoạn trong chỉ mục khác số chunk của kho.
    """
    db = Path(target) / "chroma_db"
    if not db.exists():
        shutil.copytree(Path(base) / "chroma_db", db)
    collection = chromadb.PersistentClient(path=str(db)).get_collection(COLLECTION)
    stored = collection.get(include=["documents"])
    present, start = dict(zip(stored["ids"], stored["documents"])), time.perf_counter()
    todo = [c for c in chunks if present.get(c["chunk_id"]) != c["content"]]
    for i in range(0, len(todo), STEP):
        build_index(todo[i:i + STEP], embed, db_path=db)
        print(f"{min(i + STEP, len(todo))}/{len(todo)} đoạn, {time.perf_counter() - start:.0f}s", flush=True)
    if collection.count() != len(chunks):
        raise RuntimeError(f"chỉ mục có {collection.count()} đoạn, kho có {len(chunks)}: xoá {db} rồi chạy lại")
    return len(todo)


def main():
    target = HERE / "kho"
    chunks = merge(target)
    added = index(target, chunks, make_embedder())
    print(f"{len(read_laws(target))} văn bản, {len(chunks)} đoạn; đã nạp {added} đoạn mới")


if __name__ == "__main__":
    main()
