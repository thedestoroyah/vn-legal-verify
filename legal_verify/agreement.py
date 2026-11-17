"""Đo độ khớp giữa giám khảo LLM và nhãn tay của tác giả (R14), kèm khớp theo độ dài câu trích.

Chạy:
  python -m legal_verify.agreement export --tag <tag> [--configs b0,b1,...] [--out data/agreement] [--cases ...] [--force]
  python -m legal_verify.agreement report --file data/agreement/claims.csv   (hoặc answers.csv)
Người chấm điền cột human_label / human_correct; nên ẩn các cột từ cột judge_* trở đi để chấm mù.
Cách chấm (xem case_context = tình huống, cited_text = toàn văn các Điều đã trích):
  human_label: supported (văn bản luật trong cited_text hoặc dữ kiện trong case_context xác nhận mệnh đề),
               contradicted (mâu thuẫn với chúng), not_enough (không đủ căn cứ).
  human_correct: true khi kết luận phù hợp acceptable_conclusion VÀ lập luận dựa đúng các Điều; không phạt khác biệt cách diễn đạt.
"""
import argparse
import csv
import json
import random
import sys
from collections import Counter
from pathlib import Path

from legal_verify import qa_bridge
from legal_verify.cases import DEFAULT_FILE, load_cases
from legal_verify.pipelines.base import case_prompt, render
from legal_verify.qa_bridge import article_key
from legal_verify.score import _read_answers
from legal_verify.scoring.judge import LABELS, normalize
from legal_verify.store import ArticleStore

CLAIM_COLUMNS = ("case_id", "text", "citations", "case_context", "cited_text", "human_label", "judge_label", "config", "quote", "source", "quote_len", "quote_ok")
ANSWER_COLUMNS = ("case_id", "answer_text", "acceptable_conclusion", "case_context", "cited_text", "human_correct", "judge_correct", "config")
BOOLS = {"true": True, "đúng": True, "false": False, "sai": False}
# (nhãn nhóm, điều kiện theo quote_len) cho báo cáo claims
LENGTH_BUCKETS = (("<10", lambda n: n < 10), ("10–29", lambda n: 10 <= n < 30), ("≥30", lambda n: n >= 30))
MAX_CELL_CHARS = 30000  # Excel giới hạn 32767 ký tự mỗi ô và cắt im lặng
TRUNCATED_MARK = "\n[... đã cắt bớt ...]"
DEFAULT_CONFIGS = "b0,b1,b1plus,b2,b3,b4"


def sample_claims(score_rows, n=50, seed=2026):
    """Lấy ngẫu nhiên (xác định theo seed) tối đa n mệnh đề, phân tầng theo LENGTH_BUCKETS; `human_label` để rỗng.

    Mỗi nhóm độ dài câu trích được tối đa n // số nhóm mệnh đề, phần còn thiếu lấy ngẫu nhiên từ phần còn lại,
    để nhóm câu trích ngắn (ít nhưng quyết định MIN_QUOTE_CHARS) không bị mất khi lấy mẫu.

    Args:
        score_rows: dòng scores.jsonl; n: số mệnh đề tối đa (ít hơn thì lấy hết); seed: hạt giống.

    Returns:
        list dict khoá case_id, config, text, citations, judge_label, quote, source, quote_len, quote_ok, human_label.
    """
    pool = [{"case_id": r["case_id"], "config": r["config"], "text": c["text"], "citations": c["citations"],
             "judge_label": c["label"], "quote": c["quote"], "source": c["source"],
             "quote_len": len(normalize(c["quote"])), "quote_ok": c["quote_ok"], "human_label": ""}
            for r in sorted(score_rows, key=lambda r: (r["config"], r["case_id"])) for c in r["claims"]]
    rng, quota, picked = random.Random(seed), n // len(LENGTH_BUCKETS), []
    for _, in_bucket in LENGTH_BUCKETS:
        bucket = [i for i, c in enumerate(pool) if in_bucket(c["quote_len"])]
        picked += rng.sample(bucket, min(quota, len(bucket)))
    taken = set(picked)
    rest = [i for i in range(len(pool)) if i not in taken]
    picked += rng.sample(rest, min(n - len(picked), len(rest)))
    return [pool[i] for i in picked]


def sample_answers(score_rows, answers, cases_by_id, n=30, seed=2026):
    """Lấy ngẫu nhiên tối đa n câu trả lời đã được giám khảo chấm lập luận (reasoning_correct khác None).

    Args:
        score_rows: dòng scores.jsonl; answers: list Answer (tra theo (config, case_id), dòng không có answer thì bỏ);
        cases_by_id: {case_id: Case} để lấy acceptable_conclusion.

    Returns:
        list dict khoá case_id, config, answer_text, acceptable_conclusion, judge_correct, human_correct (rỗng).
    """
    by_key = {(a.config, a.case_id): a for a in answers}
    pool = [{"case_id": r["case_id"], "config": r["config"], "answer_text": render(by_key[k]),
             "acceptable_conclusion": cases_by_id[r["case_id"]].acceptable_conclusion,
             "judge_correct": r["reasoning_correct"], "human_correct": ""}
            for r in sorted(score_rows, key=lambda r: (r["config"], r["case_id"]))
            if r["answered"] and r["reasoning_correct"] is not None
            and (k := (r["config"], r["case_id"])) in by_key and r["case_id"] in cases_by_id]
    return random.Random(seed).sample(pool, min(n, len(pool)))


def agreement(pairs):
    """Tỉ lệ đồng ý và Cohen's kappa giữa hai người chấm.

    Args:
        pairs: list (nhãn người chấm 1, nhãn người chấm 2).

    Returns:
        {"n", "agreement", "kappa"}; n=0 thì agreement=None; kappa=None khi n=0 hoặc kỳ vọng ngẫu nhiên bằng 1.
    """
    n = len(pairs)
    if n == 0:
        return {"n": 0, "agreement": None, "kappa": None}
    observed = sum(a == b for a, b in pairs) / n
    first, second = Counter(a for a, _ in pairs), Counter(b for _, b in pairs)
    expected = sum(first[x] * second[x] for x in first) / n**2
    return {"n": n, "agreement": observed, "kappa": None if expected == 1 else (observed - expected) / (1 - expected)}


def _latest_rows(path):
    """Dòng mới nhất mỗi (config, case_id) trong scores.jsonl (dòng chấm lại ghi sau thắng)."""
    latest = {}
    for line in path.read_text(encoding="utf-8").splitlines():
        if line.strip():
            row = json.loads(line)
            latest[(row["config"], row["case_id"])] = row
    return list(latest.values())


def _cited_text(ids, store):
    """Toàn văn các Điều được trích (không trùng theo article_key), mỗi Điều mở đầu bằng "[mã]".

    Mã không có trong kho ghi "[mã] (không có trong kho)"; không lọc hiệu lực. Dài quá MAX_CELL_CHARS thì cắt và thêm TRUNCATED_MARK.
    """
    seen, parts = set(), []
    for cid in ids:
        if article_key(cid) not in seen:
            seen.add(article_key(cid))
            parts.append(f"[{cid}] {store.article_text(cid)}" if store.exists(cid) else f"[{cid}] (không có trong kho)")
    text = "\n\n".join(parts)
    return text if len(text) <= MAX_CELL_CHARS else text[:MAX_CELL_CHARS - len(TRUNCATED_MARK)] + TRUNCATED_MARK


def _write_csv(path, columns, rows):
    """Ghi CSV utf-8-sig (mở được bằng Excel); citations nối bằng ", ", bool ghi true/false."""
    def cell(v):
        return ", ".join(v) if isinstance(v, list) else str(v).lower() if isinstance(v, bool) else v
    with path.open("w", encoding="utf-8-sig", newline="") as f:
        w = csv.writer(f)
        w.writerow(columns)
        w.writerows([cell(r[c]) for c in columns] for r in rows)


def _export(args):
    """Lệnh export: ghi claims.csv, answers.csv; 1 nếu file đã có (không --force) hoặc không có dòng điểm nào."""
    targets = [args.out / "claims.csv", args.out / "answers.csv"]
    existing = [t for t in targets if t.exists()]
    if existing and not args.force:
        print(f"Lỗi: {', '.join(map(str, existing))} đã tồn tại (có thể chứa nhãn tay); dùng --force để ghi đè.", file=sys.stderr)
        return 1
    cases_by_id = {c.id: c for c in load_cases(args.cases)}
    tag_dir = qa_bridge.ROOT / "results" / args.tag
    rows, answers = [], []
    for config in args.configs.split(","):
        scores, answered = tag_dir / config / "scores.jsonl", tag_dir / config / "answers.jsonl"
        if not (scores.exists() and answered.exists()):
            print(f"Cảnh báo: thiếu scores.jsonl hoặc answers.jsonl của config {config}, bỏ qua.", file=sys.stderr)
            continue
        rows += _latest_rows(scores)
        answers += _read_answers(answered, cases_by_id)
    if not rows:
        print("Lỗi: không có dòng điểm nào để lấy mẫu.", file=sys.stderr)
        return 1
    store = ArticleStore.from_qa()
    by_key = {(a.config, a.case_id): a for a in answers}

    def with_context(row, ids):
        return {**row, "case_context": case_prompt(cases_by_id[row["case_id"]]), "cited_text": _cited_text(ids, store)}

    claim_rows = [with_context(r, r["citations"]) for r in sample_claims(rows)]
    answer_rows = [with_context(r, [c for claim in by_key[(r["config"], r["case_id"])].claims for c in claim["citations"]])
                   for r in sample_answers(rows, answers, cases_by_id)]
    args.out.mkdir(parents=True, exist_ok=True)
    _write_csv(targets[0], CLAIM_COLUMNS, claim_rows)
    _write_csv(targets[1], ANSWER_COLUMNS, answer_rows)
    print(f"Đã ghi {targets[0]} và {targets[1]}. Chấm tay cột human_*; ẩn các cột từ judge_* trở đi để chấm mù.")
    print("human_label: supported (cited_text hoặc case_context xác nhận mệnh đề) | contradicted (mâu thuẫn) | not_enough (không đủ căn cứ).\n"
          "human_correct: true khi kết luận phù hợp acceptable_conclusion VÀ lập luận dựa đúng các Điều, không phạt khác biệt diễn đạt; false nếu không.")
    return 0


def _pairs(rows, human_col, judge_col, parse):
    """[(người, giám khảo, dòng CSV)] của các dòng đã chấm; dòng để trống bị bỏ. ValueError nêu số dòng CSV nếu nhãn người không hợp lệ."""
    pairs = []
    for line, row in enumerate(rows, 2):
        raw = row[human_col].strip().casefold()
        if raw:
            pairs.append((parse(raw, line), parse(row[judge_col].strip().casefold(), line), row))
    return pairs


def _parse_label(raw, line):
    if raw not in LABELS:
        raise ValueError(f"dòng {line}: nhãn '{raw}' không thuộc {LABELS}")
    return raw


def _parse_bool(raw, line):
    if raw not in BOOLS:
        raise ValueError(f"dòng {line}: giá trị '{raw}' không phải true/false/đúng/sai")
    return BOOLS[raw]


def _print_stats(title, pairs):
    s = agreement(pairs)
    fmt = lambda v: "—" if v is None else f"{v:.3f}"
    print(f"{title}: n={s['n']} đồng ý={fmt(s['agreement'])} kappa={fmt(s['kappa'])}")


def _report(args):
    """Lệnh report: in đồng ý và kappa (claims: thêm theo nhóm độ dài câu trích); 1 nếu không có dòng chấm hoặc nhãn sai."""
    with args.file.open(encoding="utf-8-sig", newline="") as f:
        rows = list(csv.DictReader(f))
    is_claims = bool(rows) and "human_label" in rows[0]
    try:
        triples = (_pairs(rows, "human_label", "judge_label", _parse_label) if is_claims
                   else _pairs(rows, "human_correct", "judge_correct", _parse_bool))
    except (KeyError, ValueError) as e:
        print(f"Lỗi: {e}", file=sys.stderr)
        return 1
    if not triples:
        print("Lỗi: chưa có dòng nào được chấm tay.", file=sys.stderr)
        return 1
    _print_stats("Tổng", [(h, j) for h, j, _ in triples])
    if is_claims:
        for name, in_bucket in LENGTH_BUCKETS:
            _print_stats(f"Câu trích {name} ký tự", [(h, j) for h, j, r in triples if in_bucket(int(r["quote_len"]))])
    return 0


def main(argv=None):
    """Điểm vào CLI; trả mã thoát 0 xong, 1 lỗi (xem `_export`, `_report`)."""
    p = argparse.ArgumentParser(prog="legal_verify.agreement")
    sub = p.add_subparsers(dest="command", required=True)
    e = sub.add_parser("export")
    e.add_argument("--tag", required=True)
    e.add_argument("--configs", default=DEFAULT_CONFIGS)
    e.add_argument("--out", type=Path, default=Path("data/agreement"))
    e.add_argument("--cases", type=Path, default=Path(DEFAULT_FILE))
    e.add_argument("--force", action="store_true", help="ghi đè claims.csv/answers.csv đã có (mất nhãn tay!)")
    r = sub.add_parser("report")
    r.add_argument("--file", required=True, type=Path)
    args = p.parse_args(argv)
    return _export(args) if args.command == "export" else _report(args)


if __name__ == "__main__":
    sys.exit(main())
