"""Đo phần truy xuất trên tập phát triển: tăng k của một truy vấn có kéo thêm Điều căn cứ không, so với ba truy vấn của B2.

Chạy (từ vn-legal-verify/, không gọi API, khoảng 5 phút trên CPU): PYTHONPATH=. $PY docs/thesis/coverage_by_k.py
"""
import json

from legal_verify.cases import load_cases
from legal_verify.pipelines.common import canonical_query
from legal_verify.qa_bridge import article_key, load_retriever

KS = (5, 11, 15, 50)
WIDE = "results/dev-x/b1_wide/answers.jsonl"


def report(name, seen, gold):
    """In số Điều trung bình và tỉ lệ Điều căn cứ có trong `seen` ({case_id: tập Điều})."""
    size = sum(len(seen[i]) for i in gold) / len(gold)
    cover = [len(gold[i] & seen[i]) / len(gold[i]) for i in gold]
    print(f"{name}: {size:.1f} Điều, độ phủ căn cứ {sum(cover) / len(cover):.3f}, đủ mọi Điều {cover.count(1)}/{len(gold)}")


def main():
    cases = [c for c in load_cases("data/cases/cases.jsonl") if c.split == "dev" and not c.requires_abstention]
    gold = {c.id: {article_key(g) for g in c.gold_citations} for c in cases}
    retriever = load_retriever()
    ranked = {c.id: [article_key(x["chunk_id"]) for x in retriever.search(canonical_query(c), max(KS), date=c.event_date)]
              for c in cases}
    for k in KS:
        report(f"một truy vấn, k = {k}", {i: set(r[:k]) for i, r in ranked.items()}, gold)
    wide = {r["case_id"]: {article_key(s) for s in r["seen_articles"]} for r in map(json.loads, open(WIDE, encoding="utf-8"))}
    report("ba truy vấn của B2, mỗi truy vấn k = 5", wide, gold)


if __name__ == "__main__":
    main()
