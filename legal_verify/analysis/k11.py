"""Kế hoạch 6: so sánh K1, K2 (RAG một truy vấn k = 11) và J1–J5 (chấm lại câu trả lời Gemini bằng giám khảo mới). Chỉ đọc file.

Chạy: python -m legal_verify.analysis.k11 --split locked --k11-tag locked-v1-k11 --rejudge-tags locked-v1-j2
      --ref-tags locked-v1,locked-v1-x [--out FILE]
"""
import argparse
import json
import sys
from pathlib import Path

from legal_verify import qa_bridge
from legal_verify.analysis.model2 import GROUPS, describe
from legal_verify.analysis.outcomes import case_ok, cluster_of, load_rows
from legal_verify.analysis.stats import ALPHA, holm, paired_compare
from legal_verify.cases import DEFAULT_FILE, load_cases
from legal_verify.qa_bridge import article_key

CONFIGS = ("b1", "b1_wide", "b2", "b4")
REQUIRED = ("b1", "b1_k11", "b1_wide")
# (mã, A, B): chốt trước, chỉ số ok trên ca trả lời được, chiều đạt A > B, Holm trên đúng hai p
K_TESTS = (("K1", "b1_k11", "b1"), ("K2", "b1_wide", "b1_k11"))
# (mã, A, B, tập): kiểm độ nhạy theo giám khảo, p chưa hiệu chỉnh
J_TESTS = (("J1", "b2", "b1", "answerable"), ("J2", "b2", "b1_wide", "answerable"), ("J3", "b1_wide", "b1", "answerable"),
           ("J4", "b4", "b2", "all"), ("J5", "b4", "b1", "all"))
MISSING = "không chạy"


def check_rows(rows, n_cases):
    """Kiểm dòng chấm đủ và cùng một giám khảo trước khi so sánh.

    Args:
        rows: {config: {case_id: dòng chấm}}; n_cases: số case của split.
    Returns:
        Tên giám khảo duy nhất.
    Raises:
        ValueError: có cấu hình thiếu case, còn dòng `judge_error`, hoặc lẫn phiên bản giám khảo.
    """
    for config, by_id in rows.items():
        if len(by_id) != n_cases:
            raise ValueError(f"{config}: mới chấm {len(by_id)}/{n_cases} case")
        broken = sorted(i for i, r in by_id.items() if r["judge_error"])
        if broken:
            raise ValueError(f"{config}: giám khảo hỏng ở {', '.join(broken)}")
    judges = {r["judge_model"] for by_id in rows.values() for r in by_id.values()}
    if len(judges) != 1:
        raise ValueError(f"lẫn phiên bản giám khảo: {sorted(judges)}")
    return judges.pop()


def _compare(rows_a, rows_b, cases_by_id, subset):
    """`paired_compare` chỉ số ok của hai cấu hình trên tập `subset`; None nếu thiếu một bên."""
    if not rows_a or not rows_b:
        return None
    ids = {i for i, c in cases_by_id.items() if subset == "all" or not c.requires_abstention}
    a, b = ({i: case_ok(r) for i, r in rows.items() if i in ids} for rows in (rows_a, rows_b))
    return paired_compare(a, b, {i: cluster_of(c) for i, c in cases_by_id.items()})


def compare_k(rows, cases_by_id):
    """Chạy K1, K2 trên ca trả lời được.

    Returns:
        list (mã, A, B, Comparison hoặc None, p Holm); thiếu dữ liệu thì Comparison None, p tính là 1.
    """
    results = [(code, a, b, _compare(rows.get(a), rows.get(b), cases_by_id, "answerable")) for code, a, b in K_TESTS]
    return [(*r, p) for r, p in zip(results, holm([r[3].p if r[3] else 1.0 for r in results]))]


def compare_j(new_rows, old_rows, cases_by_id):
    """Chạy J1–J5 trên cùng câu trả lời với hai giám khảo.

    Returns:
        list (mã, A, B, Comparison theo giám khảo mới hoặc None, Comparison theo bản gốc hoặc None).
    """
    return [(code, a, b, *(_compare(rows.get(a), rows.get(b), cases_by_id, subset) for rows in (new_rows, old_rows)))
            for code, a, b, subset in J_TESTS]


def judge_flips(new_rows, old_rows):
    """{config: (số nhãn `reasoning_correct` đổi, số case cả hai lần chấm đều có nhãn)} cho cấu hình có ở cả hai bên."""
    out = {}
    for config in new_rows.keys() & old_rows.keys():
        pairs = [(r["reasoning_correct"], old_rows[config][i]["reasoning_correct"])
                 for i, r in new_rows[config].items() if i in old_rows[config]]
        both = [(n, o) for n, o in pairs if n is not None and o is not None]
        out[config] = (sum(n != o for n, o in both), len(both))
    return out


def coverage(seen, cases_by_id):
    """Độ phủ truy xuất trên ca trả lời được.

    Args:
        seen: {case_id: danh sách mã Điều/Khoản cấu hình đã đọc}; cases_by_id: {case_id: Case}.
    Returns:
        (số Điều trung bình, tỉ lệ Điều căn cứ có trong `seen` lấy trung bình theo case).
    """
    pairs = [({article_key(s) for s in seen[i]}, {article_key(g) for g in c.gold_citations})
             for i, c in cases_by_id.items() if not c.requires_abstention]
    return sum(len(s) for s, _ in pairs) / len(pairs), sum(len(s & g) / len(g) for s, g in pairs) / len(pairs)


def _cells(cmp):
    """Các ô "n | A | B | A − B [CI] | cụm A/B | p" của một Comparison (None: mọi ô ghi `không chạy`)."""
    if cmp is None:
        return [MISSING] * 6
    return [str(cmp.n), f"{cmp.mean_a:.3f}", f"{cmp.mean_b:.3f}", f"{cmp.diff:+.3f} [{cmp.ci_low:.3f}, {cmp.ci_high:.3f}]",
            f"{cmp.wins_a}/{cmp.wins_b}", f"{cmp.p:.4f}"]


def _table(header, rows):
    return ["| " + " | ".join(header) + " |", "|" + "---|" * len(header), *("| " + " | ".join(r) + " |" for r in rows), ""]


def to_markdown(judge, k_results, j_results, flips, cover, desc):
    """Bảng kết quả Kế hoạch 6.

    Args:
        judge: tên giám khảo mới; k_results: từ `compare_k`; j_results: từ `compare_j`; flips: từ `judge_flips`;
        cover: {config: kết quả `coverage`}; desc: kết quả `model2.describe`.
    Returns:
        Chuỗi markdown.
    """
    lines = [f"# Kế hoạch 6 (giám khảo {judge})", "", "## K1, K2: ok trên ca trả lời được, Holm trên 2 phép thử, α = 0,05", ""]
    lines += _table(["Mã", "A vs B", "n", "A", "B", "A − B [CI 95%]", "Cụm A/B", "p", "p Holm", "Đạt"],
                    [[code, f"{a} vs {b}", *_cells(cmp), f"{p:.4f}" if cmp else MISSING,
                      MISSING if cmp is None else "có" if p < ALPHA and cmp.diff > 0 else "không"]
                     for code, a, b, cmp, p in k_results])
    lines += ["## Truy xuất trên ca trả lời được", ""]
    lines += _table(["Cấu hình", "Số Điều TB", "Độ phủ Điều căn cứ"], [[c, f"{n:.1f}", f"{r:.3f}"] for c, (n, r) in cover.items()])
    lines += ["## J1–J5: cùng câu trả lời, giám khảo mới và bản gốc (p chưa hiệu chỉnh)", ""]
    lines += _table(["Mã", "A vs B", "n", "A mới", "B mới", "A − B mới [CI 95%]", "Cụm mới", "p mới",
                     "A gốc", "B gốc", "A − B gốc [CI 95%]", "Cụm gốc", "p gốc"],
                    [[code, f"{a} vs {b}", *_cells(new), *_cells(old)[1:]] for code, a, b, new, old in j_results])
    lines += ["## Nhãn suy luận đổi giữa hai giám khảo", ""]
    lines += _table(["Cấu hình", "Đổi", "Tổng"], [[c, str(flips[c][0]), str(flips[c][1])] for c in sorted(flips)])
    lines += ["## Tỉ lệ ok theo nhóm (mô tả, giám khảo mới)", ""]
    lines += _table(["Cấu hình", "Toàn tập", *GROUPS],
                    [[c, *("—" if d[g] is None else f"{d[g]:.3f}" for g in ("all", *GROUPS))] for c, d in desc.items()])
    return "\n".join(lines)


def _load_tags(tags, cases_by_id):
    """Gộp dòng chấm của CONFIGS từ nhiều tag (tag đứng trước thắng) và ghi lại tag của từng cấu hình."""
    rows, source = {}, {}
    for tag in tags.split(","):
        found = load_rows(qa_bridge.ROOT / "results" / tag, [c for c in CONFIGS if c not in rows], cases_by_id)
        rows.update(found)
        source.update(dict.fromkeys(found, tag))
    return rows, source


def _seen(tag, config):
    """{case_id: seen_articles} đọc từ answers.jsonl."""
    lines = (qa_bridge.ROOT / "results" / tag / config / "answers.jsonl").read_text(encoding="utf-8").splitlines()
    return {r["case_id"]: r["seen_articles"] for r in map(json.loads, filter(str.strip, lines))}


def main(argv=None):
    """Điểm vào CLI: in bảng, ghi file khi có --out; trả 0 khi xong, 2 khi thiếu cấu hình hoặc `check_rows` báo lỗi ở bản mới hay bản gốc."""
    p = argparse.ArgumentParser(prog="legal_verify.analysis.k11")
    p.add_argument("--split", required=True, choices=["dev", "locked"])
    p.add_argument("--k11-tag", required=True)
    p.add_argument("--rejudge-tags", required=True, help="các tag chấm bằng giám khảo mới, cách nhau bằng dấu phẩy")
    p.add_argument("--ref-tags", required=True, help="các tag chấm bằng giám khảo gốc, cách nhau bằng dấu phẩy")
    p.add_argument("--cases", type=Path, default=Path(DEFAULT_FILE))
    p.add_argument("--out", type=Path)
    args = p.parse_args(argv)
    cases_by_id = {c.id: c for c in load_cases(args.cases) if c.split == args.split}
    new, source = _load_tags(args.rejudge_tags, cases_by_id)
    k11_rows = load_rows(qa_bridge.ROOT / "results" / args.k11_tag, ["b1"], cases_by_id)
    rows = {**new, **({"b1_k11": k11_rows["b1"]} if k11_rows else {})}
    missing = [c for c in REQUIRED if c not in rows]
    if missing:
        print(f"Lỗi: thiếu scores.jsonl của {missing}", file=sys.stderr)
        return 2
    try:
        judge = check_rows(rows, len(cases_by_id))
    except ValueError as e:
        print(f"Lỗi: {e}", file=sys.stderr)
        return 2
    old, _ = _load_tags(args.ref_tags, cases_by_id)
    try:  # bản gốc thiếu dòng thì cột "gốc" và số nhãn đổi sẽ tính trên tập con mà không ai thấy
        if new.keys() - old.keys():
            raise ValueError(f"thiếu scores.jsonl của {sorted(new.keys() - old.keys())}")
        check_rows(old, len(cases_by_id))
    except ValueError as e:
        print(f"Lỗi ở bản gốc ({args.ref_tags}): {e}", file=sys.stderr)
        return 2
    seen = {"b1": (source["b1"], "b1"), "b1_k11": (args.k11_tag, "b1"), "b1_wide": (source["b1_wide"], "b1_wide")}
    md = to_markdown(judge, compare_k(rows, cases_by_id), compare_j(new, old, cases_by_id), judge_flips(new, old),
                     {c: coverage(_seen(*where), cases_by_id) for c, where in seen.items()}, describe(rows, cases_by_id))
    print(md)
    if args.out:
        args.out.write_text(md + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    sys.exit(main())
