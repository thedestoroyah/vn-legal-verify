"""So sánh bổ sung của Kế hoạch 4 (tách tranh luận khỏi truy xuất): X1 b2 vs b1_wide, X2 b1_wide vs b1. Chỉ đọc file.

Chạy: python -m legal_verify.analysis.extra --split locked --main-tag locked-v1 --extra-tag locked-v1-x
Đọc b1, b2 từ results/<main-tag>, b1_wide từ results/<extra-tag>; ghi results/<extra-tag>/extra.md.
"""
import argparse
import sys
from pathlib import Path

from legal_verify import qa_bridge
from legal_verify.analysis.outcomes import case_ok, cluster_of, load_rows
from legal_verify.analysis.stats import ALPHA, holm, paired_compare
from legal_verify.cases import DEFAULT_FILE, load_cases

# (mã, A, B): Kế hoạch 4 chốt hai phép so sánh này, chỉ số ok trên ca trả lời được, Holm trên đúng 2 p
TESTS = (("X1", "b2", "b1_wide"), ("X2", "b1_wide", "b1"))


def compare(rows, cases_by_id):
    """Chạy X1, X2 trên ca trả lời được.

    Args:
        rows: {config: {case_id: dòng chấm}} có đủ b1, b2, b1_wide; cases_by_id: {case_id: Case}.
    Returns:
        list (mã, A, B, Comparison hoặc None, p Holm); thiếu dữ liệu thì Comparison None và p tính là 1.
    """
    answerable = {i for i, c in cases_by_id.items() if not c.requires_abstention}
    clusters = {i: cluster_of(c) for i, c in cases_by_id.items()}

    def values(config):
        return {i: case_ok(r) for i, r in rows.get(config, {}).items() if i in answerable}

    results = [(code, a, b, paired_compare(values(a), values(b), clusters)) for code, a, b in TESTS]
    adjusted = holm([r[3].p if r[3] else 1.0 for r in results])
    return [(*r, p) for r, p in zip(results, adjusted)]


def to_markdown(results, main_tag, extra_tag):
    """Bảng Markdown của X1, X2 (số dạng 0.000; p Holm < ALPHA thì đánh dấu đạt)."""
    lines = [f"# So sánh bổ sung (Kế hoạch 4): {main_tag} + {extra_tag}", "",
             "Chỉ số ok trên ca trả lời được; Holm trên 2 phép thử, α = 0,05; thăm dò, chạy sau khi đã thấy kết quả tập kiểm thử.", "",
             "| Mã | A vs B | n | Cụm | A | B | A − B [CI 95%] | Cụm A/B | p | p Holm | Đạt |",
             "|---|---|---|---|---|---|---|---|---|---|---|"]
    for code, a, b, cmp, p_holm in results:
        if cmp is None:
            lines.append(f"| {code} | {a} vs {b} | 0 | — | — | — | — | — | — | — | thiếu dữ liệu |")
            continue
        lines.append(f"| {code} | {a} vs {b} | {cmp.n} | {cmp.n_clusters} | {cmp.mean_a:.3f} | {cmp.mean_b:.3f} | "
                     f"{cmp.diff:+.3f} [{cmp.ci_low:.3f}, {cmp.ci_high:.3f}] | {cmp.wins_a}/{cmp.wins_b} | {cmp.p:.4f} | "
                     f"{p_holm:.4f} | {'có' if p_holm < ALPHA and cmp.diff > 0 else 'không'} |")
    return "\n".join(lines) + "\n"


def main(argv=None):
    """Điểm vào CLI; trả 0 khi ghi xong, 2 khi thiếu scores.jsonl của một trong ba cấu hình."""
    p = argparse.ArgumentParser(prog="legal_verify.analysis.extra")
    p.add_argument("--split", required=True, choices=["dev", "locked"])
    p.add_argument("--main-tag", required=True)
    p.add_argument("--extra-tag", required=True)
    p.add_argument("--cases", type=Path, default=Path(DEFAULT_FILE))
    args = p.parse_args(argv)
    results_dir = qa_bridge.ROOT / "results"
    cases_by_id = {c.id: c for c in load_cases(args.cases) if c.split == args.split}
    rows = {**load_rows(results_dir / args.main_tag, ["b1", "b2"], cases_by_id),
            **load_rows(results_dir / args.extra_tag, ["b1_wide"], cases_by_id)}
    missing = {"b1", "b2", "b1_wide"} - set(rows)
    if missing:
        print(f"Lỗi: thiếu scores.jsonl của {sorted(missing)}", file=sys.stderr)
        return 2
    md = to_markdown(compare(rows, cases_by_id), args.main_tag, args.extra_tag)
    out = results_dir / args.extra_tag / "extra.md"
    out.write_text(md, encoding="utf-8")
    print(md)
    return 0


if __name__ == "__main__":
    sys.exit(main())
