"""Dựng kho mở rộng (Kế hoạch 8): gộp văn bản và nạp thêm vào bản chép chỉ mục, chạy lại được."""
import importlib.util
import json

import pytest

from legal_verify.qa_bridge import ROOT
from src.ingestion.index import build_index
from src.ingestion.legal_chunker import write_jsonl

spec = importlib.util.spec_from_file_location("build_corpus", ROOT / "data" / "sub_law" / "build_corpus.py")
build_corpus = importlib.util.module_from_spec(spec)
spec.loader.exec_module(build_corpus)


def _chunk(cid):
    return {"law_id": cid.split("_")[0], "document": "Văn bản", "chapter": None, "section": None, "article": "Điều 1", "article_title": "Tiêu đề",
            "clause": None, "point": None, "effective_date": "2020-01-01", "expiry_date": None, "status": "", "chunk_id": cid, "content": f"nội dung {cid}"}


def _embed(texts):
    return [[float(len(t)), 1.0, 0.0] for t in texts]


@pytest.fixture
def corpora(tmp_path):
    """(kho cũ có chỉ mục hai đoạn, thư mục hai văn bản thêm vào)."""
    base, extra = tmp_path / "cu", tmp_path / "them"
    old = [_chunk("LTM2005_Dieu1"), _chunk("LTM2005_Dieu2")]
    (base / "data/raw").mkdir(parents=True)
    (base / "data/raw/laws.json").write_text(json.dumps({"LTM2005": {}}), encoding="utf-8")
    write_jsonl(base / "data/processed/chunks.jsonl", old)
    build_index(old, _embed, db_path=base / "chroma_db")
    extra.mkdir()
    (extra / "laws.json").write_text(json.dumps({"NDKM2018": {"parent_law": "LTM2005"}}), encoding="utf-8")
    write_jsonl(extra / "chunks.jsonl", [_chunk("NDKM2018_Dieu1"), _chunk("NDKM2018_Dieu2"), _chunk("NDKM2018_Dieu3")])
    return base, extra


def test_builds_merged_corpus_and_only_embeds_new_chunks(corpora, tmp_path):
    base, extra = corpora
    target, embedded = tmp_path / "kho", []
    chunks = build_corpus.merge(target, extra, base)
    assert [c["chunk_id"] for c in chunks][:3] == ["LTM2005_Dieu1", "LTM2005_Dieu2", "NDKM2018_Dieu1"] and len(chunks) == 5
    assert list(json.loads((target / "data/raw/laws.json").read_text(encoding="utf-8"))) == ["LTM2005", "NDKM2018"]

    def embed(texts):
        embedded.extend(texts)
        return _embed(texts)
    assert build_corpus.index(target, chunks, embed, base) == 3 and len(embedded) == 3 and all("NDKM2018" in t for t in embedded)
    assert build_corpus.index(target, chunks, embed, base) == 0 and len(embedded) == 3  # chạy lại không nạp thêm


def test_merge_rejects_duplicate_law_codes(corpora, tmp_path):
    base, _ = corpora
    clash = tmp_path / "trung"
    clash.mkdir()
    (clash / "laws.json").write_text(json.dumps({"LTM2005": {}}), encoding="utf-8")
    write_jsonl(clash / "chunks.jsonl", [_chunk("LTM2005_Dieu1")])
    with pytest.raises(ValueError, match="LTM2005"):
        build_corpus.merge(tmp_path / "kho", clash, base)


def test_reembeds_a_chunk_whose_text_changed(corpora, tmp_path):
    base, extra = corpora
    target, embedded = tmp_path / "kho", []
    build_corpus.index(target, build_corpus.merge(target, extra, base), _embed, base)
    fixed = [_chunk("NDKM2018_Dieu1"), {**_chunk("NDKM2018_Dieu2"), "content": "đã bỏ tiêu đề lẫn vào"}, _chunk("NDKM2018_Dieu3")]
    write_jsonl(extra / "chunks.jsonl", fixed)

    def embed(texts):
        embedded.extend(texts)
        return _embed(texts)
    assert build_corpus.index(target, build_corpus.merge(target, extra, base), embed, base) == 1
    assert len(embedded) == 1 and "đã bỏ tiêu đề lẫn vào" in embedded[0]
