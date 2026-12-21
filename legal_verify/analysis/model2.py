"""So sánh M1–M4 của Kế hoạch 5 (mô hình sinh thứ hai) và bảng mô tả đặt cạnh số của mô hình chính. Chỉ đọc file.

Chạy: python -m legal_verify.analysis.model2 --split locked --tag locked-m2 --ref-tags locked-v1,locked-v1-x
Đọc b1, b1_wide, b2, b4 từ results/<tag> (mô hình thứ hai) và từ các tag tham chiếu (mô hình chính);
ghi results/<tag>/model2.md.
"""
import argparse
import sys
from pathlib import Path

from legal_verify import qa_bridge
from legal_verify.analysis.outcomes import answered, case_ok, cluster_of, load_rows
from legal_verify.analysis.stats import ALPHA, holm, paired_compare
from legal_verify.cases import DEFAULT_FILE, load_cases

CONFIGS = ("b1", "b1_wide", "b2", "b4")
GROUPS = ("single_hop", "multi_hop", "conflict", "insufficient")
# (mã, A, B, chỉ số, tập, chiều đạt): Kế hoạch 5 chốt bốn phép so sánh này, Holm trên đúng 4 p
TESTS = (("M1", "b2", "b1", "ok", "answerable", 1),
         ("M2", "b2", "b1_wide", "ok", "answerable", 1),
         ("M3", "b1_wide", "b1", "ok", "answerable", 1),
         ("M4", "b4", "b2", "answered", "insufficient", -1))  # M4: B4 trả lời ít hơn ở ca thiếu căn cứ mới là đạt


def compare(rows, cases_by_id):
    """Chạy M1–M4.

    Args:
        rows: {config: {case_id: dòng chấm}}; cases_by_id: {case_id: Case}.
    Returns:
        list (mã, A, B, chỉ số, chiều đạt, Comparison hoặc None, p Holm); thiếu dữ liệu thì Comparison None, p tính là 1.
    """
    subsets = {"answerable": {i for i, c in cases_by_id.items() if not c.requires_abstention},
               "insufficient": {i for i, c in cases_by_id.items() if c.requires_abstention}}
    metrics = {"ok": case_ok, "answered": answered}
    clusters = {i: cluster_of(c) for i, c in cases_by_id.items()}

    def values(config, metric, subset):
        return {i: metrics[metric](r) for i, r in rows.get(config, {}).items() if i in subsets[subset]}

    results = [(code, a, b, metric, sign, paired_compare(values(a, metric, subset), values(b, metric, subset), clusters))
               for code, a, b, metric, subset, sign in TESTS]
    adjusted = holm([r[5].p if r[5] else 1.0 for r in results])
    return [(*r, p) for r, p in zip(results, adjusted)]


def describe(rows, cases_by_id):
    """Tỉ lệ ok toàn tập và theo nhóm: {config: {"all" | nhóm: tỉ lệ}}; config không có dòng thì bỏ."""
    out = {}
    for config, by_id in rows.items():
        def rate(ids):
            vals = [case_ok(by_id[i]) for i in ids if i in by_id and case_ok(by_id[i]) is not None]
            return sum(vals) / len(vals) if vals else None
        out[config] = {"all": rate(cases_by_id), **{g: rate([i for i, c in cases_by_id.items() if c.group == g])
                                                     for g in GROUPS}}
    return out


def _fmt(x):
    return "—" if x is None else f"{x:.3f}"


def to_markdown(results, desc, ref_desc, tag, ref_tags):
    """Bảng M1–M4 và bảng mô tả hai mô hình (số dạng 0.000)."""
    lines = [f"# Kế hoạch 5: mô hình sinh thứ hai ({tag}), tham chiếu {ref_tags}", "",
             "Holm trên 4 phép thử, α = 0,05; M1–M3 chỉ số ok trên ca trả lời được, M4 tỉ lệ trả lời trên ca thiếu căn cứ "
             "(B4 thấp hơn là đạt).", "",
             "| Mã | A vs B | Chỉ số | n | Cụm | A | B | A − B [CI 95%] | Cụm A/B | p | p Holm | Đạt |",
             "|---|---|---|---|---|---|---|---|---|---|---|---|"]
    for code, a, b, metric, sign, cmp, p_holm in results:
        if cmp is None:
            lines.append(f"| {code} | {a} vs {b} | {metric} | 0 | — | — | — | — | — | — | — | thiếu dữ liệu |")
            continue
        passed = p_holm < ALPHA and cmp.diff * sign > 0
        lines.append(f"| {code} | {a} vs {b} | {metric} | {cmp.n} | {cmp.n_clusters} | {cmp.mean_a:.3f} | {cmp.mean_b:.3f} | "
                     f"{cmp.diff:+.3f} [{cmp.ci_low:.3f}, {cmp.ci_high:.3f}] | {cmp.wins_a}/{cmp.wins_b} | {cmp.p:.4f} | "
                     f"{p_holm:.4f} | {'có' if passed else 'không'} |")
    lines += ["", "## Tỉ lệ ok (mô tả): mô hình thứ hai / mô hình chính", "",
              "| Cấu hình | Toàn tập | " + " | ".join(GROUPS) + " |", "|---|---|" + "---|" * len(GROUPS)]
    for config in CONFIGS:
        cells = [f"{_fmt(desc.get(config, {}).get(k))} / {_fmt(ref_desc.get(config, {}).get(k))}" for k in ("all", *GROUPS)]
        lines.append(f"| {config} | " + " | ".join(cells) + " |")
    return "\n".join(lines) + "\n"


def main(argv=None):
    """Điểm vào CLI; trả 0 khi ghi xong, 2 khi thiếu scores.jsonl của cấu hình nào ở tag chính."""
    p = argparse.ArgumentParser(prog="legal_verify.analysis.model2")
    p.add_argument("--split", required=True, choices=["dev", "locked"])
    p.add_argument("--tag", required=True)
    p.add_argument("--ref-tags", required=True, help="các tag của mô hình chính, cách nhau bằng dấu phẩy")
    p.add_argument("--cases", type=Path, default=Path(DEFAULT_FILE))
    args = p.parse_args(argv)
    results_dir = qa_bridge.ROOT / "results"
    cases_by_id = {c.id: c for c in load_cases(args.cases) if c.split == args.split}
    rows = load_rows(results_dir / args.tag, CONFIGS, cases_by_id)
    missing = set(CONFIGS) - set(rows)
    if missing:
        print(f"Lỗi: thiếu scores.jsonl của {sorted(missing)} ở {args.tag}", file=sys.stderr)
        return 2
    ref_rows = {}
    for ref in args.ref_tags.split(","):
        ref_rows.update(load_rows(results_dir / ref, [c for c in CONFIGS if c not in ref_rows], cases_by_id))
    md = to_markdown(compare(rows, cases_by_id), describe(rows, cases_by_id), describe(ref_rows, cases_by_id),
                     args.tag, args.ref_tags)
    (results_dir / args.tag / "model2.md").write_text(md, encoding="utf-8")
    print(md)
    return 0


if __name__ == "__main__":
    sys.exit(main())
