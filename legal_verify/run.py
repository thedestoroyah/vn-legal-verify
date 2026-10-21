"""Chạy một cấu hình trên một split, ghi answers.jsonl và nối tiếp được.

Chạy: python -m legal_verify.run --config b1 --split dev [--cases data/cases/cases.jsonl] [--k 5] [--tag <tên>] [--allow-locked]
"""
import argparse
import dataclasses
import json
import shlex
import sys
from pathlib import Path

import openai

from legal_verify import qa_bridge
from legal_verify.cases import DEFAULT_FILE, frozen_violations, load_cases
from legal_verify.pipelines import CONFIGS, build_pipeline


def run_cases(pipeline, cases, out_path, llm):
    """Chạy pipeline trên từng case, nối mỗi câu trả lời vào out_path (JSONL) và flush ngay.

    Args:
        pipeline: đối tượng có `run(case) -> Answer`.
        cases: list[Case]; case có case_id đã nằm trong out_path thì bỏ qua.
        out_path: Path của answers.jsonl (tạo mới nếu chưa có).
        llm: LLM dùng bởi pipeline; `llm_requests` ghi ra là chênh lệch `llm.requests` quanh case.

    Returns:
        {"done": số case mới chạy, "skipped": số case bỏ qua, "stopped": None hoặc "<tên lỗi>: <thông điệp>"}.
        Lỗi openai.APIError (vd 429 hết quota sau khi SDK đã thử lại) làm dừng, case lỗi không được ghi.
        Mọi ngoại lệ khác được ném lên.
    """
    out_path = Path(out_path)
    done_ids = set()
    if out_path.exists():
        done_ids = {json.loads(ln)["case_id"] for ln in out_path.read_text(encoding="utf-8").splitlines() if ln.strip()}
    done = skipped = 0
    with out_path.open("a", encoding="utf-8") as f:
        for case in cases:
            if case.id in done_ids:
                skipped += 1
                continue
            before = llm.requests
            try:
                answer = pipeline.run(case)
            except openai.APIError as e:
                return {"done": done, "skipped": skipped, "stopped": f"{type(e).__name__}: {e}"}
            answer = dataclasses.replace(answer, llm_requests=llm.requests - before)
            f.write(json.dumps(answer.to_dict(), ensure_ascii=False) + "\n")
            f.flush()
            done += 1
    return {"done": done, "skipped": skipped, "stopped": None}


def _select_cases(args):
    """Trả (cases của split, danh sách vi phạm cần chặn); split locked cần --allow-locked và freeze hợp lệ."""
    cases = load_cases(args.cases)
    if args.split != "locked":
        return [c for c in cases if c.split == args.split], []
    if not args.allow_locked:
        return [], ["split locked cần --allow-locked"]
    folder = args.cases.parent
    try:
        violations = frozen_violations(cases, folder / "freeze.json", folder / "changelog.md")
    except FileNotFoundError:
        violations = [f"thiếu {folder / 'freeze.json'}: tập locked chưa được đóng băng"]
    return [c for c in cases if c.split == "locked"], violations


def main(argv=None):
    """Điểm vào CLI; trả mã thoát: 0 xong, 2 bị chặn bởi guard locked, 3 dừng do lỗi API."""
    p = argparse.ArgumentParser(prog="legal_verify.run")
    p.add_argument("--config", required=True, choices=sorted(CONFIGS))
    p.add_argument("--split", required=True, choices=["dev", "locked"])
    p.add_argument("--cases", type=Path, default=Path(DEFAULT_FILE))
    p.add_argument("--k", type=int, default=5)
    p.add_argument("--tag")
    p.add_argument("--allow-locked", action="store_true")
    args = p.parse_args(argv)
    tag = args.tag or args.split

    cases, violations = _select_cases(args)
    if violations:  # guard chạy trước khi tải LLM/retriever (chậm, tốn quota)
        print("\n".join(violations), file=sys.stderr)
        return 2
    llm = qa_bridge.load_llm("LLM")
    retriever = None if args.config == "b0" else qa_bridge.load_retriever()
    pipeline = build_pipeline(args.config, llm, retriever, args.k)
    out_dir = qa_bridge.ROOT / "results" / tag / args.config
    out_dir.mkdir(parents=True, exist_ok=True)
    stats = run_cases(pipeline, cases, out_dir / "answers.jsonl", llm)
    print(f"done={stats['done']} skipped={stats['skipped']}")
    if stats["stopped"]:
        resume = ["python", "-m", "legal_verify.run", "--config", args.config, "--split", args.split,
                  "--cases", str(args.cases), "--k", str(args.k), "--tag", tag]
        print(f"Dừng do lỗi API ({stats['stopped']}). Chạy lại sau khi quota phục hồi để tiếp tục từ case kế tiếp:\n"
              f"  {shlex.join(resume + ['--allow-locked'] * args.allow_locked)}")
    print(f"calls={llm.calls} requests={llm.requests}")
    return 3 if stats["stopped"] else 0


if __name__ == "__main__":
    sys.exit(main())
