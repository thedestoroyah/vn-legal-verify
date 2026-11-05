"""Dò ngưỡng τ của cổng ⑥ (B4) từ tín hiệu đã lưu, không gọi lại LLM sinh/kiểm chứng; chỉ chọn τ trên tập dev.

Chạy:
  python -m legal_verify.tau derive --tag dev --config b4 --taus 0,0.5,0.6,0.7,0.8,0.9,1
  python -m legal_verify.tau report --tag dev --config b4
`derive` ghi results/<tag>/<config>_tau<τ:.2f>/answers.jsonl rồi in lệnh score tương ứng. Lưu ý: lệnh score đó ghi đè
`summary.md` của tag theo đúng `--configs` của nó, nên sau khi dò τ hãy chạy lại score với danh sách cấu hình đầy đủ.
"""
import argparse
import json
import re
import shlex
import sys
from pathlib import Path

from legal_verify import qa_bridge
from legal_verify.pipelines.b4_framework import apply_gate
from legal_verify.pipelines.base import Answer

CURVE_KEYS = ("tau", "coverage", "selective_accuracy", "far", "frr", "overall")


def derive(answers, tau):
    """Áp lại cổng ⑥ với ngưỡng `tau` lên từng Answer của B4; trả list[Answer] mới (claims, trace gọi LLM giữ nguyên)."""
    return [apply_gate(a, tau) for a in answers]


def curve_rows(summaries):
    """Đổi {τ: summary} thành các dòng {tau, coverage, selective_accuracy, far, frr, overall} sắp theo τ tăng dần.

    `overall` phải có sẵn trong summary (do `overall_from_scores` tính); thiếu khoá thì KeyError.
    """
    return [{"tau": t, **{k: summaries[t][k] for k in CURVE_KEYS[1:]}} for t in sorted(summaries)]


def overall_from_scores(path):
    """Tỉ lệ ca đúng trên toàn bộ ca: (trả lời được + đã trả lời đúng + phải từ chối + đã từ chối) / n.

    Mỗi case_id lấy dòng mới nhất trong scores.jsonl. Trả None nếu không có dòng nào.
    """
    lines = path.read_text(encoding="utf-8").splitlines()
    rows = list({r["case_id"]: r for r in map(json.loads, filter(str.strip, lines))}.values())
    ok = sum(r["answered"] is False if r["requires_abstention"] else (r["answered"] and r["reasoning_correct"] is True) for r in rows)
    return ok / len(rows) if rows else None


def _fmt(v):
    return "—" if v is None else f"{v:.3f}"


def _parse_taus(text):
    taus = [float(x) for x in text.split(",")]
    if not taus or any(not 0 <= t <= 1 for t in taus):
        raise ValueError("τ phải nằm trong [0, 1]")
    return taus


def _derive_cmd(args, taus):
    tag_dir = qa_bridge.ROOT / "results" / args.tag
    src = tag_dir / args.config / "answers.jsonl"
    if not src.exists():
        print(f"Lỗi: không thấy {src}", file=sys.stderr)
        return 1
    lines = [l for l in src.read_text(encoding="utf-8").splitlines() if l.strip()]
    answers = [Answer.from_dict(json.loads(l)) for l in lines]
    names = []
    for t in taus:
        name = f"{args.config}_tau{t:.2f}"
        out = tag_dir / name
        out.mkdir(parents=True, exist_ok=True)
        if (out / "scores.jsonl").exists():
            print(f"Cảnh báo: {out}/scores.jsonl đã có; dòng cũ LUÔN được dùng lại, không so nội dung answers; xoá scores.jsonl hoặc dùng --tag mới nếu muốn chấm lại.", file=sys.stderr)
        (out / "answers.jsonl").write_text("".join(json.dumps(a.to_dict(), ensure_ascii=False) + "\n" for a in derive(answers, t)), encoding="utf-8")
        names.append(name)
    print(shlex.join(["python", "-m", "legal_verify.score", "--split", "dev", "--tag", args.tag, "--configs", ",".join(names)]))
    return 0


def _collect_summaries(tag_dir, config):
    """{τ: summary kèm overall} cho các thư mục <config>_tau*; thư mục thiếu file thì cảnh báo và bỏ qua."""
    summaries = {}
    for d in sorted(tag_dir.glob(f"{config}_tau*")):
        m = re.fullmatch(rf"{re.escape(config)}_tau(\d+(?:\.\d+)?)", d.name)
        if not m or not d.is_dir():
            continue
        if not (d / "summary.json").exists() or not (d / "scores.jsonl").exists():
            print(f"Cảnh báo: {d} thiếu summary.json hoặc scores.jsonl, bỏ qua", file=sys.stderr)
            continue
        summary = json.loads((d / "summary.json").read_text(encoding="utf-8"))
        summaries[float(m.group(1))] = {**summary, "overall": overall_from_scores(d / "scores.jsonl")}
    return summaries


def _report_cmd(args):
    tag_dir = qa_bridge.ROOT / "results" / args.tag
    summaries = _collect_summaries(tag_dir, args.config)
    if not summaries:
        print(f"Lỗi: không có thư mục {args.config}_tau* nào đủ summary.json và scores.jsonl trong {tag_dir}", file=sys.stderr)
        return 1
    rows = curve_rows(summaries)
    lines = ["| " + " | ".join(CURVE_KEYS) + " |", "|" + "---|" * len(CURVE_KEYS)]
    lines += ["| " + " | ".join(str(r["tau"]) if k == "tau" else _fmt(r[k]) for k in CURVE_KEYS) + " |" for r in rows]
    (tag_dir / f"{args.config}_tau_curve.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    scored = [r for r in rows if r["overall"] is not None]
    if scored:
        best = max(scored, key=lambda r: (r["overall"], -r["tau"]))  # hoà thì τ nhỏ hơn
        print(f"τ đề xuất: {best['tau']} (overall={best['overall']:.3f})")
    else:
        print("Không có τ nào có overall để đề xuất.", file=sys.stderr)
    return 0


def main(argv=None):
    """Điểm vào CLI; mã thoát: 0 xong, 1 thiếu dữ liệu đầu vào (answers của config gốc hoặc thư mục τ)."""
    p = argparse.ArgumentParser(prog="legal_verify.tau")
    sub = p.add_subparsers(dest="cmd", required=True)
    for name in ("derive", "report"):
        s = sub.add_parser(name)
        s.add_argument("--tag", required=True)
        s.add_argument("--config", default="b4")
    sub.choices["derive"].add_argument("--taus", required=True)
    args = p.parse_args(argv)
    if args.cmd == "report":
        return _report_cmd(args)
    try:
        taus = _parse_taus(args.taus)
    except ValueError as e:
        p.error(f"--taus sai định dạng hoặc ngoài [0, 1]: {e}")
    return _derive_cmd(args, taus)


if __name__ == "__main__":
    sys.exit(main())
