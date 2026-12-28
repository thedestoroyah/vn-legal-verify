"""Hội đồng phản biện (Kế hoạch 7): từ chối khi đủ số phản biện độc lập cùng nêu dữ kiện thiếu. Tính từ các lần chạy đã có, không gọi API.

Chạy: python -m legal_verify.analysis.votes --split locked --wide locked-v1-j2 --out locked-q4 \\
        --critics "locked-v1-j2:b4_v2,locked-v1-j2:b4_v2x,locked-v1-jo:b4_v2x" --panel 2
Mỗi phản biện là tag:cấu hình của một lần chạy b4_v2, b4_v2x trên cùng câu trả lời b1_wide. Ghi results/<out>/votes.md (mô tả mọi mức phiếu);
--answers b4_no_gate thì cho biết B4 ra sao nếu thay phản biện trong tranh luận bằng phản biện đã nêu.
Có --panel N thì ghi thêm dòng chấm của hội đồng đòi N phiếu vào results/<wide>/b4_v2p/scores.jsonl để `analysis.lean` so với b4.
"""
import argparse
import json
import sys
from pathlib import Path

from legal_verify import qa_bridge
from legal_verify.analysis.outcomes import case_ok, load_rows
from legal_verify.cases import DEFAULT_FILE, load_cases


PANEL = "b4_v2p"  # cấu hình suy ra: b1_wide trả lời, hội đồng phản biện bỏ phiếu


def _refused(rows, critics, need):
    """Tập case bị từ chối: bản trả lời tự từ chối, hoặc có ít nhất `need` phản biện nêu dữ kiện thiếu (None: không xét phản biện)."""
    return {i for i, r in rows.items() if not r["answered"] or (need is not None and sum(i in c for c in critics) >= need)}


def panel_rows(rows, critics, need):
    """Dòng chấm của hội đồng đòi `need` phiếu: giữ nguyên câu trả lời và điểm của b1_wide, chỉ đổi quyết định từ chối."""
    refused = _refused(rows, critics, need)
    return {i: {**r, "config": PANEL, "answered": i not in refused} for i, r in rows.items()}


def curve(rows, critics):
    """Số đếm ở từng mức phiếu.

    Args:
        rows: {case_id: dòng chấm b1_wide}; critics: list tập case_id mà từng phản biện nêu dữ kiện thiếu.
    Returns:
        list (số phiếu cần, từ chối đúng, từ chối nhầm, xử lý đúng), từ None (chỉ bản trả lời tự từ chối) rồi ngặt nhất tới 1 phiếu.
    """
    out = []
    for need in (None, *range(len(critics), 0, -1)):
        refused = _refused(rows, critics, need)
        ok = sum(case_ok(r) == 1 for r in panel_rows(rows, critics, need).values())
        right = sum(rows[i]["requires_abstention"] for i in refused)
        out.append((need, right, len(refused) - right, ok))
    return out


def _objections(path):
    """({case_id có nêu dữ kiện thiếu}, {mọi case_id}) đọc từ answers.jsonl của b4_v2 hoặc b4_v2x."""
    answers = [json.loads(line) for line in Path(path).read_text(encoding="utf-8").splitlines()]
    return ({a["case_id"] for a in answers if (a["trace"].get("gate") or {}).get("missing_facts")}, {a["case_id"] for a in answers})


def main(argv=None):
    """Điểm vào CLI; trả 0 khi ghi xong, 2 khi thiếu điểm của cấu hình trả lời hoặc một phản biện chưa đọc đủ case."""
    p = argparse.ArgumentParser(prog="legal_verify.analysis.votes")
    p.add_argument("--split", required=True, choices=["dev", "locked"])
    p.add_argument("--wide", required=True, help="tag có scores.jsonl của cấu hình trả lời")
    p.add_argument("--answers", default="b1_wide", help="cấu hình trả lời, mặc định b1_wide")
    p.add_argument("--critics", required=True, help='các mục "tag:cấu hình", cách nhau bằng dấu phẩy')
    p.add_argument("--out", required=True, help="tag ghi votes.md")
    p.add_argument("--panel", type=int, help=f"số phiếu cần để từ chối: ghi results/<wide>/{PANEL}/scores.jsonl")
    p.add_argument("--cases", type=Path, default=Path(DEFAULT_FILE))
    args = p.parse_args(argv)
    results_dir = qa_bridge.ROOT / "results"
    cases_by_id = {c.id: c for c in load_cases(args.cases) if c.split == args.split}
    rows = load_rows(results_dir / args.wide, [args.answers], cases_by_id).get(args.answers, {})
    critics = [_objections(results_dir / item.replace(":", "/") / "answers.jsonl") for item in args.critics.split(",")]
    if set(rows) != set(cases_by_id) or any(read != set(cases_by_id) for _, read in critics):
        print(f"Lỗi: {args.answers} chưa chấm đủ hoặc có phản biện chưa đọc đủ case", file=sys.stderr)
        return 2
    flagged = [ids for ids, _ in critics]
    if args.panel:
        folder = results_dir / args.wide / PANEL
        folder.mkdir(parents=True, exist_ok=True)
        (folder / "scores.jsonl").write_text("".join(json.dumps(r, ensure_ascii=False) + "\n" for r in panel_rows(rows, flagged, args.panel).values()),
                                             encoding="utf-8")
    need_refusal = sum(c.requires_abstention for c in cases_by_id.values())
    lines = [f"# Từ chối theo số phản biện cùng nêu dữ kiện thiếu ({args.answers}; {args.critics})", "", "Mô tả, không kiểm định.", "",
             "| Cần | Từ chối đúng | Từ chối nhầm | Xử lý đúng |", "|---|---|---|---|"]
    for need, right, wrong, ok in curve(rows, flagged):
        label = "không dùng phản biện" if need is None else f"{need} trong {len(critics)}"
        lines.append(f"| {label} | {right}/{need_refusal} | {wrong}/{len(rows) - need_refusal} | {ok}/{len(rows)} |")
    md = "\n".join(lines) + "\n"
    (results_dir / args.out / "votes.md").write_text(md, encoding="utf-8")
    print(md)
    return 0


if __name__ == "__main__":
    sys.exit(main())
