"""Soạn nháp tình huống kiểm thử từ câu gốc bằng LLM; tác giả sẽ sửa tay thành case benchmark.

Chạy: python -m legal_verify.authoring --seeds data/seeds/seeds.jsonl (--ids a,b | --sample N --law BLDS2015) --out data/cases/drafts.jsonl
"""
import argparse
import json
import random
from pathlib import Path

from legal_verify.cases import DOMAIN_LAW
from legal_verify.prompts import ROLES
from legal_verify.qa_bridge import article_key, load_llm
from legal_verify.seeds import Seed
from legal_verify.store import ArticleStore

SAMPLE_SEED = 2026
_LAW_DOMAIN = {law: domain for domain, law in DOMAIN_LAW.items()}
_REQUIRED = ("question", "facts", "event_date", "acceptable_conclusion")

_INSTRUCTIONS = (
    "Viết lại câu hỏi gốc thành một tình huống ngắn 2-3 câu, có ngày cụ thể nằm trong thời gian luật còn hiệu lực, "
    "kết thúc bằng một câu hỏi. Tình huống phải giải được bằng các Điều luật dưới đây, không nêu số Điều trong tình huống. "
    'Chỉ trả về JSON: {"question": "tình huống kèm câu hỏi", "facts": ["tình tiết 1", ...], '
    '"event_date": "YYYY-MM-DD", "acceptable_conclusion": "kết luận chấp nhận được, nêu Điều căn cứ"}.'
)


def _law_of(code):
    return code.split("_Dieu")[0]


def draft_case(seed: Seed, llm, store) -> dict:
    """Nhờ LLM viết nháp tình huống từ một câu gốc (một lượt chat_json).

    Args:
        seed: câu gốc có Điều gold.
        llm: LLM của vn-legal-qa.
        store: ArticleStore để lấy toàn văn Điều gold.

    Returns:
        dict đủ trường của Case (facts và gold_citations là list), chưa kiểm duyệt (checked_by None, split None).

    Raises:
        ValueError: LLM trả JSON hỏng hoặc thiếu trường.
    """
    articles = dict.fromkeys(article_key(c) for c in seed.gold_citations)
    texts = "\n\n".join(store.article_text(a) for a in articles)
    user = f"Câu hỏi gốc: {seed.question}\nĐáp án gốc: {seed.answer}\n\nCác Điều luật căn cứ:\n{texts}\n\n{_INSTRUCTIONS}"
    out = llm.chat_json([{"role": "system", "content": ROLES["author"]}, {"role": "user", "content": user}])
    missing = [k for k in _REQUIRED if k not in out]
    if missing:
        raise ValueError(f"LLM thiếu trường {missing} cho {seed.seed_id}")
    return {
        "id": f"draft_{seed.seed_id}", "domain": _LAW_DOMAIN[_law_of(seed.gold_citations[0])], "group": "single_hop",
        "question": out["question"], "facts": list(out["facts"]), "event_date": out["event_date"],
        "gold_citations": list(seed.gold_citations), "acceptable_conclusion": out["acceptable_conclusion"],
        "requires_abstention": False, "source": "zalo" if seed.origin == "zalo" else "alqac",
        "parent_id": None, "checked_by": None, "reviewer_checked": False, "notes": f"seed={seed.seed_id}", "split": None,
    }


def _load_seeds(path):
    rows = (json.loads(ln) for ln in Path(path).read_text(encoding="utf-8").splitlines() if ln.strip())
    return [Seed(**{**r, "gold_citations": tuple(r["gold_citations"])}) for r in rows]


def _select(seeds, args):
    """Chọn seed theo --ids (giữ thứ tự nêu) hoặc --sample N của luật --law."""
    if args.ids:
        by_id = {s.seed_id: s for s in seeds}
        unknown = [i for i in args.ids.split(",") if i not in by_id]
        if unknown:
            raise SystemExit(f"không có seed: {unknown}")
        return [by_id[i] for i in args.ids.split(",")]
    pool = [s for s in seeds if _law_of(s.gold_citations[0]) == args.law]
    return random.Random(SAMPLE_SEED).sample(pool, min(args.sample, len(pool)))


def main(argv=None):
    """CLI: soạn nháp các seed đã chọn, nối vào --out, bỏ seed đã có `draft_<seed_id>` trong đó."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--seeds", type=Path, required=True)
    parser.add_argument("--out", type=Path, required=True)
    pick = parser.add_mutually_exclusive_group(required=True)
    pick.add_argument("--ids")
    pick.add_argument("--sample", type=int)
    parser.add_argument("--law", choices=sorted(_LAW_DOMAIN))
    args = parser.parse_args(argv)
    if args.sample is not None and not args.law:
        parser.error("--sample cần --law")
    chosen = _select(_load_seeds(args.seeds), args)
    done = set()
    if args.out.exists():
        done = {json.loads(ln)["id"] for ln in args.out.read_text(encoding="utf-8").splitlines() if ln.strip()}
    todo = [s for s in chosen if f"draft_{s.seed_id}" not in done]
    llm, store = load_llm("LLM"), ArticleStore.from_qa()
    args.out.parent.mkdir(parents=True, exist_ok=True)
    for seed in todo:
        draft = draft_case(seed, llm, store)
        with args.out.open("a", encoding="utf-8") as f:  # ghi từng nháp để lỗi giữa chừng không mất phần đã xong
            f.write(json.dumps(draft, ensure_ascii=False) + "\n")
    print(f"đã soạn {len(todo)} nháp, bỏ qua {len(chosen) - len(todo)} -> {args.out}")


if __name__ == "__main__":
    main()
