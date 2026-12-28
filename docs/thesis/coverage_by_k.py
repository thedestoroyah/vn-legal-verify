"""Đo phần truy xuất trên tập phát triển: tăng k của một truy vấn có kéo thêm Điều căn cứ không, so với ba truy vấn của B2.

Chạy (từ vn-legal-verify/, không gọi API, khoảng 15 phút trên CPU): PYTHONPATH=. $PY docs/thesis/coverage_by_k.py
Đặt LEGAL_CORPUS=data/duoi_luat/kho để đo trên kho có nghị định, thông tư: ba truy vấn đã lưu được tìm lại trên kho đang dùng.
"""
import json

from legal_verify.cases import load_cases
from legal_verify.debate import AGENTS, POOL, _law_filter
from legal_verify.pipelines.common import canonical_query, search_laws
from legal_verify.qa_bridge import CORPUS_DIR, article_key, corpus_id, load_retriever

KS = (5, 11, 15, 50)
WIDE = "results/dev-x/b1_wide/answers.jsonl"


def report(name, seen, gold):
    """In số Điều trung bình và tỉ lệ Điều căn cứ có trong `seen` ({case_id: tập Điều})."""
    size = sum(len(seen[i]) for i in gold) / len(gold)
    cover = [len(gold[i] & seen[i]) / len(gold[i]) for i in gold]
    print(f"{name}: {size:.1f} Điều, độ phủ căn cứ {sum(cover) / len(cover):.3f}, đủ mọi Điều {cover.count(1)}/{len(gold)}")


def agents_read(retriever, case, queries):
    """Các Điều ba tác nhân của B2 đọc với `queries` {tác nhân: truy vấn}: mỗi truy vấn k = 5, lọc luật như khi chạy B2."""
    return {article_key(c["chunk_id"]) for a in AGENTS
            for c in search_laws(retriever, queries[a], 5, case.event_date, _law_filter(a, None), POOL)}


def main():
    print(f"kho {CORPUS_DIR} ({corpus_id()})")
    cases = [c for c in load_cases("data/cases/cases.jsonl") if c.split == "dev" and not c.requires_abstention]
    gold = {c.id: {article_key(g) for g in c.gold_citations} for c in cases}
    retriever = load_retriever()
    ranked = {c.id: [article_key(x["chunk_id"]) for x in retriever.search(canonical_query(c), max(KS), date=c.event_date)]
              for c in cases}
    for k in KS:
        report(f"một truy vấn, k = {k}", {i: set(r[:k]) for i, r in ranked.items()}, gold)
    queries = {r["case_id"]: r["trace"]["queries"] for r in map(json.loads, open(WIDE, encoding="utf-8"))}
    report("ba truy vấn của B2, mỗi truy vấn k = 5", {c.id: agents_read(retriever, c, queries[c.id]) for c in cases}, gold)


if __name__ == "__main__":
    main()
