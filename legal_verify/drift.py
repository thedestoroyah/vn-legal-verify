"""Kiểm mô hình sinh có đổi hành vi từ một lần chạy cũ không: sinh lại B1 hai lần rồi so tập Điều trích và quyết định từ chối.

Chạy: python -m legal_verify.drift --tag dev-v3 --split dev
"""
import argparse
import json
import sys
import tempfile
from pathlib import Path

from legal_verify import qa_bridge
from legal_verify.cases import DEFAULT_FILE, load_cases
from legal_verify.pipelines.b1_rag import draft_answer
from legal_verify.qa_bridge import article_key

K = 5
# Số case lệch thêm so với dao động sẵn có (mới–mới) còn chấp nhận được; chốt trước trong Kế hoạch 6
MAX_EXTRA = 3


def signature(claims, abstained):
    """Chữ ký một câu trả lời: (có từ chối không, tập Điều được trích)."""
    return bool(abstained), frozenset(article_key(c) for claim in claims for c in claim["citations"])


def changes(a, b):
    """Số `case_id` có ở cả hai dict {case_id: chữ ký} mà chữ ký khác nhau."""
    return sum(a[i] != b[i] for i in a.keys() & b.keys())


def _generate(llm, retriever, cases):
    """{case_id: chữ ký} của một lượt B1 với cache tạm mới, nên mọi lượt gọi là thật; câu JSON hỏng có chữ ký None."""
    with tempfile.TemporaryDirectory() as cache:
        fresh = qa_bridge.LLM(llm.client, llm.model, Path(cache), llm.base_url, llm.min_interval)
        fields = {c.id: draft_answer(fresh, retriever, c, K)[1] for c in cases}
    return {i: signature(f[0], f[2]) if f else None for i, f in fields.items()}


def main(argv=None):
    """Điểm vào CLI: in hai số lệch; trả 0 khi (cũ–mới) − (mới–mới) ≤ MAX_EXTRA, 1 khi lớn hơn. Lỗi API được để nổi lên."""
    p = argparse.ArgumentParser(prog="legal_verify.drift")
    p.add_argument("--tag", required=True)
    p.add_argument("--split", required=True, choices=["dev"])
    args = p.parse_args(argv)
    lines = (qa_bridge.ROOT / "results" / args.tag / "b1" / "answers.jsonl").read_text(encoding="utf-8").splitlines()
    old = {r["case_id"]: None if r["error"] else signature(r["claims"], r["abstained"])
           for r in map(json.loads, filter(str.strip, lines))}
    cases = [c for c in load_cases(DEFAULT_FILE) if c.split == args.split]
    if old.keys() != {c.id for c in cases}:
        raise ValueError(f"results/{args.tag}/b1 không khớp tập {args.split}")
    llm, retriever = qa_bridge.load_llm("LLM"), qa_bridge.load_retriever()
    first, second = (_generate(llm, retriever, cases) for _ in range(2))
    x, y = changes(old, first), changes(first, second)
    print(f"cũ–mới = {x}/{len(cases)}, mới–mới = {y}/{len(cases)}")
    return 0 if x - y <= MAX_EXTRA else 1


if __name__ == "__main__":
    sys.exit(main())
