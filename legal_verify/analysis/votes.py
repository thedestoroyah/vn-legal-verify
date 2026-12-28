"""Đường đánh đổi giữa từ chối đúng và từ chối nhầm khi đòi 1, 2, 3… phản biện cùng nêu dữ kiện thiếu (Kế hoạch 7, mô tả). Chỉ đọc file.

Chạy: python -m legal_verify.analysis.votes --split locked --wide locked-v1-j2 --out locked-q4 \\
        --critics "locked-v1-j2:b4_v2,locked-v1-j2:b4_v2x,locked-v1-jo:b4_v2x"
Mỗi phản biện là tag:cấu hình của một lần chạy b4_v2, b4_v2x trên cùng câu trả lời b1_wide; ghi results/<out>/votes.md.
"""
import argparse
import json
import sys
from pathlib import Path

from legal_verify import qa_bridge
from legal_verify.analysis.outcomes import case_ok, load_rows
from legal_verify.cases import DEFAULT_FILE, load_cases


def curve(rows, critics):
    """Số đếm ở từng mức phiếu.

    Args:
        rows: {case_id: dòng chấm b1_wide}; critics: list tập case_id mà từng phản biện nêu dữ kiện thiếu.
    Returns:
        list (số phiếu cần, từ chối đúng, từ chối nhầm, xử lý đúng), từ None (chỉ bản trả lời tự từ chối) rồi ngặt nhất tới 1 phiếu.
    """
    votes = {i: sum(i in c for c in critics) for i in rows}
    out = []
    for need in (None, *range(len(critics), 0, -1)):
        refused = {i for i, r in rows.items() if not r["answered"] or (need is not None and votes[i] >= need)}
        ok = sum(case_ok({**r, "answered": i not in refused}) == 1 for i, r in rows.items())
        right = sum(rows[i]["requires_abstention"] for i in refused)
        out.append((need, right, len(refused) - right, ok))
    return out


def _objections(path):
    """({case_id có nêu dữ kiện thiếu}, {mọi case_id}) đọc từ answers.jsonl của b4_v2 hoặc b4_v2x."""
    answers = [json.loads(line) for line in Path(path).read_text(encoding="utf-8").splitlines()]
    return ({a["case_id"] for a in answers if (a["trace"].get("gate") or {}).get("missing_facts")}, {a["case_id"] for a in answers})


def main(argv=None):
    """Điểm vào CLI; trả 0 khi ghi xong, 2 khi thiếu điểm b1_wide hoặc một phản biện chưa đọc đủ case."""
    p = argparse.ArgumentParser(prog="legal_verify.analysis.votes")
    p.add_argument("--split", required=True, choices=["dev", "locked"])
    p.add_argument("--wide", required=True, help="tag có scores.jsonl của b1_wide")
    p.add_argument("--critics", required=True, help='các mục "tag:cấu hình", cách nhau bằng dấu phẩy')
    p.add_argument("--out", required=True, help="tag ghi votes.md")
    p.add_argument("--cases", type=Path, default=Path(DEFAULT_FILE))
    args = p.parse_args(argv)
    results_dir = qa_bridge.ROOT / "results"
    cases_by_id = {c.id: c for c in load_cases(args.cases) if c.split == args.split}
    rows = load_rows(results_dir / args.wide, ["b1_wide"], cases_by_id).get("b1_wide", {})
    critics = [_objections(results_dir / item.replace(":", "/") / "answers.jsonl") for item in args.critics.split(",")]
    if set(rows) != set(cases_by_id) or any(read != set(cases_by_id) for _, read in critics):
        print("Lỗi: b1_wide chưa chấm đủ hoặc có phản biện chưa đọc đủ case", file=sys.stderr)
        return 2
    need_refusal = sum(c.requires_abstention for c in cases_by_id.values())
    lines = [f"# Từ chối theo số phản biện cùng nêu dữ kiện thiếu ({args.critics})", "", "Mô tả, không kiểm định.", "",
             "| Cần | Từ chối đúng | Từ chối nhầm | Xử lý đúng |", "|---|---|---|---|"]
    for need, right, wrong, ok in curve(rows, [flagged for flagged, _ in critics]):
        label = "không dùng phản biện" if need is None else f"{need} trong {len(critics)}"
        lines.append(f"| {label} | {right}/{need_refusal} | {wrong}/{len(rows) - need_refusal} | {ok}/{len(rows)} |")
    md = "\n".join(lines) + "\n"
    (results_dir / args.out / "votes.md").write_text(md, encoding="utf-8")
    print(md)
    return 0


if __name__ == "__main__":
    sys.exit(main())
