"""So b4_v2 với b4 trên cả tập (Kế hoạch 7): mỗi mô hình sinh một phép thử, Holm trên số mô hình. Chỉ đọc file.

Chạy: python -m legal_verify.analysis.lean --split locked --out locked-q4 --runs "Qwen=locked-q4,Gemini=locked-v1-j2,gpt-oss=locked-m2,Gemini + Qwen=locked-v1-j2:b4_v2x"
Mỗi mục là tên=tag hoặc tên=tag:cấu hình (mặc định b4_v2). Mỗi tag phải có scores.jsonl của b4 và cấu hình đó, chấm bằng cùng một phiên bản giám khảo; ghi results/<out>/lean.md.
"""
import argparse
import sys
from pathlib import Path

from legal_verify import qa_bridge
from legal_verify.analysis.model2 import GROUPS, describe
from legal_verify.analysis.outcomes import answered, case_ok, cluster_of, load_rows
from legal_verify.analysis.stats import ALPHA, COVERAGE_MARGIN, holm, paired_compare
from legal_verify.cases import DEFAULT_FILE, load_cases

LEAN, FULL = "b4_v2", "b4"
MARGIN = COVERAGE_MARGIN  # Kế hoạch 7: biên "không kém" 0,10, cùng biên độ phủ của H4


def verdict(cmp, p_holm):
    """Cách đọc chốt trước cho một phép so (p đã hiệu chỉnh Holm)."""
    if cmp is None:
        return "thiếu dữ liệu"
    if p_holm < ALPHA:
        return "v2 hơn" if cmp.diff > 0 else "v2 kém hơn"
    return "không kém quá biên" if cmp.ci_low > -MARGIN else "chưa đủ để kết luận"


def compare(runs, cases_by_id):
    """So b4_v2 với b4 theo chỉ số ok trên mọi case.

    Args:
        runs: {tên mô hình: {config: {case_id: dòng chấm}}}; cases_by_id: {case_id: Case}.
    Returns:
        list (tên mô hình, Comparison hoặc None, p Holm, cách đọc) theo thứ tự của `runs`.
    """
    clusters = {i: cluster_of(c) for i, c in cases_by_id.items()}
    cmps = [paired_compare(*({i: case_ok(r) for i, r in rows.get(c, {}).items()} for c in (LEAN, FULL)), clusters)
            for rows in runs.values()]
    adjusted = holm([c.p if c else 1.0 for c in cmps])
    return [(label, c, p, verdict(c, p)) for label, c, p in zip(runs, cmps, adjusted)]


def _counts(rows, cases_by_id):
    """(xử lý đúng, từ chối đúng, từ chối nhầm), mỗi mục dạng "a/b"."""
    ok = [case_ok(r) for r in rows.values() if case_ok(r) is not None]
    refused = {need: [1 - answered(r) for i, r in rows.items() if cases_by_id[i].requires_abstention is need] for need in (True, False)}
    return [f"{sum(v):.0f}/{len(v)}" for v in (ok, refused[True], refused[False])]


def to_markdown(results, runs, cases_by_id, names):
    """Ba bảng: phép so, số đếm từ chối, tỉ lệ ok theo nhóm; `names` là {tên mô hình: cấu hình rút gọn thật sự được so}."""
    lines = [f"# Kế hoạch 7: {LEAN} so với {FULL}", "",
             f"Chỉ số ok trên mọi tình huống; Holm trên {len(results)} phép thử, α = 0,05; biên không kém {MARGIN:.2f} (cận dưới CI 95%).", "",
             f"| Mô hình | n | Cụm | {LEAN} | {FULL} | Chênh [CI 95%] | Cụm v2/B4 | p | p Holm | Đọc |",
             "|---|---|---|---|---|---|---|---|---|---|"]
    for label, c, p, reading in results:
        lines.append(f"| {label} | " + (f"{c.n} | {c.n_clusters} | {c.mean_a:.3f} | {c.mean_b:.3f} | {c.diff:+.3f} [{c.ci_low:.3f}, "
                     f"{c.ci_high:.3f}] | {c.wins_a}/{c.wins_b} | {c.p:.4f} | {p:.4f}" if c else "0" + " | —" * 7) + f" | {reading} |")
    lines += ["", "| Mô hình | Cấu hình | Xử lý đúng | Từ chối đúng | Từ chối nhầm |", "|---|---|---|---|---|"]
    show = lambda label, c: names[label] if c == LEAN else c
    lines += [f"| {label} | {show(label, c)} | " + " | ".join(_counts(rows[c], cases_by_id)) + " |" for label, rows in runs.items() for c in (LEAN, FULL)]
    lines += ["", "| Mô hình | Cấu hình | " + " | ".join(GROUPS) + " |", "|---|---|" + "---|" * len(GROUPS)]
    for label, rows in runs.items():
        for c, rate in describe({c: rows[c] for c in (LEAN, FULL)}, cases_by_id).items():
            lines.append(f"| {label} | {show(label, c)} | " + " | ".join("—" if rate[g] is None else f"{rate[g]:.3f}" for g in GROUPS) + " |")
    return "\n".join(lines) + "\n"


def main(argv=None):
    """Điểm vào CLI; trả 0 khi ghi xong, 2 khi một tag thiếu scores.jsonl của b4 hoặc b4_v2."""
    p = argparse.ArgumentParser(prog="legal_verify.analysis.lean")
    p.add_argument("--split", required=True, choices=["dev", "locked"])
    p.add_argument("--runs", required=True, help='các mục "tên=tag" hoặc "tên=tag:cấu hình", cách nhau bằng dấu phẩy')
    p.add_argument("--out", required=True, help="tag ghi lean.md")
    p.add_argument("--cases", type=Path, default=Path(DEFAULT_FILE))
    args = p.parse_args(argv)
    results_dir = qa_bridge.ROOT / "results"
    cases_by_id = {c.id: c for c in load_cases(args.cases) if c.split == args.split}
    runs, names = {}, {}
    for label, source in (item.split("=", 1) for item in args.runs.split(",")):
        tag, _, config = source.partition(":")
        names[label] = config or LEAN
        rows = load_rows(results_dir / tag, (names[label], FULL), cases_by_id)
        runs[label] = {LEAN if c == names[label] else c: r for c, r in rows.items()}
    missing = [label for label, rows in runs.items() if set(rows) != {LEAN, FULL}]
    if missing:
        print(f"Lỗi: thiếu scores.jsonl của cấu hình rút gọn hoặc {FULL} ở {missing}", file=sys.stderr)
        return 2
    md = to_markdown(compare(runs, cases_by_id), runs, cases_by_id, names)
    (results_dir / args.out / "lean.md").write_text(md, encoding="utf-8")
    print(md)
    return 0


if __name__ == "__main__":
    sys.exit(main())
