"""So khung trên kho có thêm nghị định, thông tư với kho chỉ có luật (Kế hoạch 8): N1–N3, Holm trên ba phép thử. Chỉ đọc file.

Chạy: python -m legal_verify.analysis.sub_law --cases data/sub_law/cases.jsonl --old sub-law-old --new sub-law-new
Ghi results/<new>/sub_law.md. Hai tag phải chạy trên hai kho khác nhau (trace["corpus"]) và do cùng một phiên bản giám khảo chấm.
"""
import argparse
import json
import sys
from pathlib import Path

from legal_verify import qa_bridge
from legal_verify.analysis.outcomes import case_ok, cluster_of, load_rows
from legal_verify.analysis.stats import ALPHA, holm, paired_compare
from legal_verify.cases import DOMAIN_LAW, load_cases
from legal_verify.qa_bridge import article_key

CONFIGS = ("b1", "b1_wide", "b4", "b4_xn")  # b4_xn chỉ để mô tả, không thuộc N1–N3
STATUTES = frozenset(DOMAIN_LAW.values())
OLD, NEW = "kho cũ", "kho mở rộng"


def wrong_answer(row):
    """1.0 nếu đã trả lời mà sai, 0.0 nếu trả lời đúng hoặc từ chối; None khi giám khảo hỏng. Chỉ dùng cho ca trả lời được."""
    if not row["answered"]:
        return 0.0
    return None if row["reasoning_correct"] is None else float(row["reasoning_correct"] is not True)


# mã: (mô tả, A, B, chỉ số, chỉ xét ca trả lời được, dấu của A − B khi đạt); chốt trong Kế hoạch 8
TESTS = {"N1": ("B4: kho mở rộng với kho cũ", (NEW, "b4"), (OLD, "b4"), case_ok, True, 1),
         "N2": ("B4 với B1 trên kho cũ, tỉ lệ trả lời sai", (OLD, "b4"), (OLD, "b1"), wrong_answer, True, -1),
         "N3": ("B4 với b1_wide trên kho mở rộng", (NEW, "b4"), (NEW, "b1_wide"), case_ok, False, 1)}


def _verdict(cmp, p_holm, sign):
    if cmp is None:
        return "thiếu dữ liệu"
    if p_holm >= ALPHA:
        return "chưa đủ bằng chứng"
    return "đạt" if cmp.diff * sign > 0 else "trái chiều"


def compare(old, new, cases_by_id):
    """Ba phép thử chốt trước.

    Args:
        old, new: {cấu hình: {case_id: dòng chấm}} của kho cũ và kho mở rộng; cases_by_id: {case_id: Case}.
    Returns:
        list (mã, Comparison hoặc None, p Holm, cách đọc) theo thứ tự N1, N2, N3.
    """
    rows, clusters = {OLD: old, NEW: new}, {i: cluster_of(c) for i, c in cases_by_id.items()}

    def values(side, metric, answerable_only):
        return {i: metric(r) for i, r in rows[side[0]].get(side[1], {}).items()
                if not (answerable_only and cases_by_id[i].requires_abstention)}
    cmps = [paired_compare(values(a, metric, only), values(b, metric, only), clusters) for _, a, b, metric, only, _ in TESTS.values()]
    adjusted = holm([c.p if c else 1.0 for c in cmps])
    return [(code, c, p, _verdict(c, p, test[-1])) for (code, test), c, p in zip(TESTS.items(), cmps, adjusted)]


def _count_row(name, config, rows, answers, cases_by_id):
    """Một dòng đếm: đúng, sai, từ chối trên ca trả lời được; từ chối đúng; số ca đã đọc đủ mọi Điều căn cứ là nghị định, thông tư."""
    able = {i: r for i, r in rows.items() if not cases_by_id[i].requires_abstention}
    lacking = [r for i, r in rows.items() if cases_by_id[i].requires_abstention]
    wanted = {i: {article_key(g) for g in cases_by_id[i].gold_citations if g.partition("_")[0] not in STATUTES} for i in able}
    read = sum(wanted[i] <= set(answers[i]["seen_articles"]) for i in able)
    refused = sum(not r["answered"] for r in able.values())
    return (f"| {name} | {config} | {sum(case_ok(r) == 1 for r in able.values())} | {sum(wrong_answer(r) == 1 for r in able.values())} | {refused} "
            f"| {sum(not r['answered'] for r in lacking)}/{len(lacking)} | {read}/{len(able)} |")


def to_markdown(results, runs, cases_by_id):
    """Báo cáo: bảng phép thử, bảng đếm, các câu cổng xác nhận mở lại, danh sách xung đột khối thứ bậc báo ở B4 trên kho mở rộng (để đọc tay).

    `runs` là {tên kho: (dòng chấm theo cấu hình, câu trả lời theo cấu hình)}.
    """
    lines = ["# Kế hoạch 8: kho có nghị định, thông tư so với kho chỉ có luật", "",
             f"Kiểm định dấu theo cụm, Holm trên {len(results)} phép thử, α = 0,05.", "",
             "| Mã | So sánh A với B | n | Cụm | A | B | A − B [CI 95%] | Cụm A/B | p | p Holm | Đọc |", "|---|---|---|---|---|---|---|---|---|---|---|"]
    for code, c, p, reading in results:
        lines.append(f"| {code} | {TESTS[code][0]} | " + (f"{c.n} | {c.n_clusters} | {c.mean_a:.3f} | {c.mean_b:.3f} | {c.diff:+.3f} [{c.ci_low:.3f}, "
                     f"{c.ci_high:.3f}] | {c.wins_a}/{c.wins_b} | {c.p:.4f} | {p:.4f}" if c else "0" + " | —" * 7) + f" | {reading} |")
    lines += ["", "| Kho | Cấu hình | Đúng | Sai | Từ chối | Từ chối đúng (thiếu dữ kiện) | Đọc đủ Điều dưới luật |", "|---|---|---|---|---|---|---|"]
    lines += [_count_row(name, c, rows[c], answers[c], cases_by_id) for name, (rows, answers) in runs.items() for c in CONFIGS]
    reopened = [f"- {name}, {i}: " + ("thiếu dữ kiện mà trả lời" if cases_by_id[i].requires_abstention else {1.0: "đúng", 0.0: "sai"}.get(case_ok(r), "giám khảo hỏng"))
                for name, (rows, _) in runs.items() for i, r in rows["b4_xn"].items() if r["answered"] and not rows["b4"][i]["answered"]]
    lines += ["", "Cổng xác nhận mở lại câu B4 từ chối:" + ("" if reopened else " không có"), "", *reopened]
    lines += ["", "Xung đột khối thứ bậc báo ở B4, kho mở rộng (đọc tay để biết đúng hay sai):", ""]
    lines += [f"- {i}: {x['special_citation']}, {x['reason']}" for i, a in runs[NEW][1]["b4"].items()
              for r in a["trace"].get("rounds") or [] for x in r["conflicts"]]
    return "\n".join(lines) + "\n"


def _load(tag_dir, cases_by_id):
    """(dòng chấm, câu trả lời) của một tag, mỗi cái {cấu hình: {case_id: dict}}; cấu hình thiếu file thì không có khoá."""
    answers = {}
    for config in CONFIGS:
        path = tag_dir / config / "answers.jsonl"
        if path.exists():
            answers[config] = {a["case_id"]: a for a in map(json.loads, path.read_text(encoding="utf-8").splitlines())}
    return load_rows(tag_dir, CONFIGS, cases_by_id), answers


def _problems(runs, cases_by_id):
    """Các lý do khiến hai tag không so được với nhau; rỗng là so được."""
    out, corpora, judges = [], {}, set()
    for name, (rows, answers) in runs.items():
        short = [c for c in CONFIGS if set(rows.get(c, {})) != set(cases_by_id) or set(answers.get(c, {})) != set(cases_by_id)]
        if short:
            out.append(f"{name} thiếu câu trả lời hoặc điểm ở {', '.join(short)}")
        corpora[name] = {a["trace"].get("corpus") for by_id in answers.values() for a in by_id.values()}
        if len(corpora[name]) > 1:
            out.append(f"{name} lẫn câu trả lời của nhiều kho: {sorted(map(str, corpora[name]))}")
        judges |= {r.get("judge_model") for by_id in rows.values() for r in by_id.values()}
    if corpora[OLD] and corpora[OLD] == corpora[NEW]:
        out.append(f"hai tag chạy trên cùng một kho {sorted(map(str, corpora[OLD]))}; có thể quên đặt LEGAL_CORPUS")
    if len(judges) > 1:
        out.append(f"điểm do nhiều phiên bản giám khảo chấm: {sorted(map(str, judges))}")
    return out


def main(argv=None):
    """Điểm vào CLI; trả 0 khi ghi xong, 2 khi hai tag không so được với nhau (thiếu dữ liệu, nhầm kho, lẫn giám khảo)."""
    p = argparse.ArgumentParser(prog="legal_verify.analysis.sub_law")
    p.add_argument("--cases", type=Path, required=True)
    p.add_argument("--old", required=True, help="tag chạy trên kho chỉ có luật")
    p.add_argument("--new", required=True, help="tag chạy trên kho mở rộng")
    args = p.parse_args(argv)
    results_dir, cases_by_id = qa_bridge.ROOT / "results", {c.id: c for c in load_cases(args.cases)}
    runs = {name: _load(results_dir / tag, cases_by_id) for name, tag in ((OLD, args.old), (NEW, args.new))}
    if problems := _problems(runs, cases_by_id):
        print("\n".join(f"Lỗi: {x}" for x in problems), file=sys.stderr)
        return 2
    md = to_markdown(compare(runs[OLD][0], runs[NEW][0], cases_by_id), runs, cases_by_id)
    (results_dir / args.new / "sub_law.md").write_text(md, encoding="utf-8")
    print(md)
    return 0


if __name__ == "__main__":
    sys.exit(main())
