"""Phân tích kết quả một lượt chạy: bảng, kiểm định H1–H4 đăng ký trước, biểu đồ. Chỉ đọc file, không gọi LLM.

Chạy: python -m legal_verify.analysis --split dev [--tag <tên>] [--cases data/cases/cases.jsonl] [--configs b0,b1,...] [--out <thư mục>]
Ghi analysis.md, analysis.json và 4 PNG vào results/<tag>/analysis (mặc định).
"""
import argparse
import json
import sys
from pathlib import Path

from legal_verify import qa_bridge, tau
from legal_verify.analysis.figures import write_figures
from legal_verify.analysis.outcomes import load_rows
from legal_verify.analysis.report import build_report
from legal_verify.cases import DEFAULT_FILE, load_cases
from legal_verify.pipelines.registry import CONFIGS


def _tau_curve(tag_dir):
    """Đường cong τ của B4 nếu đã có thư mục b4_tau* đã chấm, ngược lại None."""
    if not any(Path(tag_dir).glob("b4_tau*")):
        return None
    summaries = tau._collect_summaries(Path(tag_dir), "b4")
    return tau.curve_rows(summaries) if summaries else None


def main(argv=None):
    """Điểm vào CLI; trả 0 khi ghi xong, 2 khi không cấu hình nào có scores.jsonl."""
    p = argparse.ArgumentParser(prog="legal_verify.analysis")
    p.add_argument("--split", required=True, choices=["dev", "locked"])
    p.add_argument("--tag")
    p.add_argument("--cases", type=Path, default=Path(DEFAULT_FILE))
    p.add_argument("--configs", default=",".join(CONFIGS))
    p.add_argument("--out", type=Path)
    args = p.parse_args(argv)
    tag = args.tag or args.split
    tag_dir = qa_bridge.ROOT / "results" / tag
    cases_by_id = {c.id: c for c in load_cases(args.cases) if c.split == args.split}
    rows = load_rows(tag_dir, args.configs.split(","), cases_by_id)
    if not rows:
        print(f"Lỗi: không cấu hình nào có scores.jsonl trong {tag_dir}", file=sys.stderr)
        return 2
    for cfg, by_case in rows.items():
        # chấm dở (dừng vì 429) hoặc dòng theo nhãn cũ thì chỉ số của config tính trên tập con, phải báo
        if len(by_case) != len(cases_by_id):
            print(f"Cảnh báo: {cfg}: {len(by_case)}/{len(cases_by_id)} case có điểm hiện hành; chấm tiếp trước khi dùng số liệu",
                  file=sys.stderr)
    md, data = build_report(rows, cases_by_id, tag)
    out = args.out or tag_dir / "analysis"
    out.mkdir(parents=True, exist_ok=True)
    (out / "analysis.md").write_text(md, encoding="utf-8")
    (out / "analysis.json").write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    write_figures(data, _tau_curve(tag_dir), out)
    print(out / "analysis.md")
    return 0


if __name__ == "__main__":
    sys.exit(main())
