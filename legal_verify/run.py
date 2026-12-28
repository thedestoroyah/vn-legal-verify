"""Chạy một cấu hình trên một split, ghi answers.jsonl và nối tiếp được.

Chạy: python -m legal_verify.run --config b1 --split dev [--cases data/cases/cases.jsonl] [--k 5] [--tau 0.0] [--tag <tên>] [--allow-locked] [--workers 1]
Đổi --k, --tau, file cases, prompt hoặc mã pipeline giữa chừng thì phải dùng --tag mới, nếu không các dòng cũ (chạy với thiết lập khác) bị tái sử dụng.
"""
import argparse
import dataclasses
import json
import shlex
import subprocess
import sys
import threading
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import openai

from legal_verify import qa_bridge
from legal_verify.cases import DEFAULT_FILE, frozen_violations, load_cases
from legal_verify.pipelines.base import Answer
from legal_verify.pipelines.registry import B4_FLAGS, CONFIGS, LEAN_CONFIGS, NEEDS_STORE, build_pipeline
from legal_verify.store import ArticleStore


def done_ids(path, is_current=None):
    """Đọc các `case_id` đã ghi trong một file JSONL (answers.jsonl, scores.jsonl); file chưa có thì trả set rỗng.

    `is_current(row) -> bool` (tuỳ chọn): chỉ dòng cho kết quả True mới tính là đã xong (vd dòng chấm theo nhãn cũ thì không).

    Dòng cuối không đọc được (bị ngắt giữa chừng khi Ctrl+C) coi như chưa xong: file được cắt về cuối dòng
    hợp lệ cuối cùng để lần ghi sau không dính vào mảnh dở. Dòng không đọc được ở giữa file là hỏng thật.

    Raises:
        ValueError: có dòng không phải cuối file mà không đọc được (kèm tên file và số dòng).
    """
    path = Path(path)
    if not path.exists():
        return set()
    data = path.read_bytes()
    lines = data.splitlines(keepends=True)
    ids, good_end = set(), 0
    for n, raw in enumerate(lines, 1):
        if raw.strip():
            try:
                row = json.loads(raw)
                if is_current is None or is_current(row):
                    ids.add(row["case_id"])
            except (ValueError, KeyError, TypeError):
                if n < len(lines):
                    raise ValueError(f"{path}:{n}: dòng không đọc được, file đã hỏng (kiểm tra thủ công)") from None
                path.write_bytes(data[:good_end])
                return ids
        good_end += len(raw)
    if data and not data.endswith(b"\n"):  # dòng cuối hợp lệ nhưng thiếu xuống dòng
        path.write_bytes(data + b"\n")
    return ids


DEFAULT_K = 5


def _git_sha():
    """Sha ngắn của HEAD repo này; không có git hoặc không phải repo thì None."""
    try:
        done = subprocess.run(["git", "rev-parse", "--short", "HEAD"], cwd=qa_bridge.ROOT, capture_output=True, text=True)
    except OSError:
        return None
    return done.stdout.strip() if done.returncode == 0 else None


def run_cases(pipeline, cases, out_path, llm, k=None, git_sha=None):
    """Chạy pipeline trên từng case, nối mỗi câu trả lời vào out_path (JSONL) và flush ngay.

    Args:
        pipeline: đối tượng có `run(case) -> Answer`.
        cases: list[Case]; case có case_id đã nằm trong out_path thì bỏ qua.
        out_path: Path của answers.jsonl (tạo mới nếu chưa có).
        llm: LLM dùng bởi pipeline; `llm_requests` ghi ra là chênh lệch `llm.requests` quanh case.
        k: số kết quả mỗi lượt truy xuất; ghi cùng tên model chính vào trace["k"], trace["model"] để bộ chấm đọc lại.
        git_sha: sha của mã đang chạy (None nếu không rõ); ghi vào trace["git_sha"] để bộ chấm phát hiện answers lẫn phiên bản.
            Mã kho luật đang dùng cũng được ghi, vào trace["corpus"].

    Returns:
        {"done": số case mới chạy, "skipped": số case bỏ qua, "stopped": None hoặc "<tên lỗi>: <thông điệp>"}.
        Lỗi openai.APIError (vd 429 hết quota sau khi SDK đã thử lại) làm dừng, case lỗi không được ghi.
        Mọi ngoại lệ khác được ném lên.
    """
    out_path = Path(out_path)
    seen = done_ids(out_path)
    done = skipped = 0
    with out_path.open("a", encoding="utf-8") as f:
        for case in cases:
            if case.id in seen:
                skipped += 1
                continue
            before = llm.requests
            try:
                answer = pipeline.run(case)
            except openai.APIError as e:
                return {"done": done, "skipped": skipped, "stopped": f"{type(e).__name__}: {e}"}
            answer = dataclasses.replace(answer, llm_requests=llm.requests - before,
                                         trace={**answer.trace, "model": llm.model, "k": k, "git_sha": git_sha, "corpus": qa_bridge.corpus_id()})
            f.write(json.dumps(answer.to_dict(), ensure_ascii=False) + "\n")
            f.flush()
            done += 1
    return {"done": done, "skipped": skipped, "stopped": None}


class Prefetched:
    """Pipeline chạy trước các case bằng nhiều luồng; vòng chạy vẫn lấy kết quả và ghi file theo đúng thứ tự case.

    Mỗi luồng một pipeline và một LLM riêng, vì bộ đếm và giãn cách nằm trong đối tượng LLM. Dùng với `with` để dừng các luồng
    khi vòng chạy dừng giữa chừng (case đã chạy xong nằm trong cache nên chạy lại rất nhanh).
    """

    def __init__(self, build, cases, workers, llm):
        """build: hàm không tham số trả pipeline mới; llm: LLM mà vòng chạy đọc bộ đếm `requests`."""
        self.build, self.llm, self.local = build, llm, threading.local()
        self.pool = ThreadPoolExecutor(workers)
        self.futures = {c.id: self.pool.submit(self._run, c) for c in cases}

    def _run(self, case):
        if not hasattr(self.local, "pipeline"):
            self.local.pipeline = self.build()
        return self.local.pipeline.run(case)

    def run(self, case):
        """Kết quả của case; lỗi trong luồng (vd openai.APIError) được ném lại ở đây."""
        answer = self.futures[case.id].result()
        self.llm.requests += answer.llm_requests
        return answer

    def __enter__(self):
        return self

    def __exit__(self, *exc):
        self.pool.shutdown(cancel_futures=True)


def locked_violations(cases, cases_path):
    """Các vi phạm đóng băng của tập locked (freeze.json và changelog.md nằm cạnh cases_path); thiếu freeze.json cũng là vi phạm."""
    folder = Path(cases_path).parent
    try:
        return frozen_violations(cases, folder / "freeze.json", folder / "changelog.md")
    except FileNotFoundError:
        return [f"thiếu {folder / 'freeze.json'}: tập locked chưa được đóng băng"]


def _other_corpora(path):
    """Mã các kho luật khác kho đang dùng đã ghi trong answers.jsonl; file chưa có, hoặc câu cũ không ghi mã kho, thì bỏ qua."""
    if not path.exists():
        return set()
    lines = path.read_text(encoding="utf-8").splitlines(keepends=True)
    recorded = {json.loads(line)["trace"].get("corpus") for line in lines if line.endswith("\n")}  # dòng cuối ghi dở để done_ids xử lý
    return recorded - {None, qa_bridge.corpus_id()}


def _select_cases(args):
    """Trả (cases của split, danh sách vi phạm cần chặn); split locked cần --allow-locked và freeze hợp lệ."""
    cases = load_cases(args.cases)
    if args.split != "locked":
        return [c for c in cases if c.split == args.split], []
    if not args.allow_locked:
        return [], ["split locked cần --allow-locked"]
    return [c for c in cases if c.split == "locked"], locked_violations(cases, args.cases)


def main(argv=None):
    """Điểm vào CLI; trả mã thoát: 0 xong, 2 bị chặn (guard locked, hoặc tag đã có câu chạy trên kho luật khác), 3 dừng do lỗi API."""
    p = argparse.ArgumentParser(prog="legal_verify.run")
    p.add_argument("--config", required=True, choices=sorted(CONFIGS))
    p.add_argument("--split", required=True, choices=["dev", "locked"])
    p.add_argument("--cases", type=Path, default=Path(DEFAULT_FILE))
    p.add_argument("--k", type=int, default=DEFAULT_K, help="đổi --k hoặc --cases thì phải dùng --tag mới")
    p.add_argument("--tau", type=float, help="ngưỡng F_claim của cổng ⑥ (B4), mặc định 0 trên dev, bắt buộc với B4 trên locked; đổi --tau thì dùng --tag mới")
    p.add_argument("--tag")
    p.add_argument("--allow-locked", action="store_true")
    p.add_argument("--workers", type=int, default=1, help="số case chạy song song; file vẫn ghi theo thứ tự case")
    p.add_argument("--drafts", type=Path, help="answers.jsonl của b1_wide cùng mô hình: b4_v2, b4_v2x dùng đúng câu đã lưu thay vì chạy lại")
    args = p.parse_args(argv)
    if args.drafts and args.config not in LEAN_CONFIGS:
        p.error(f"--drafts chỉ dùng cho {', '.join(sorted(LEAN_CONFIGS))}")
    if args.tau is None:
        # quên --tau ở lần chạy tập khoá thì B4 chạy sai ngưỡng mà không báo, nên bắt buộc tường minh
        if args.split == "locked" and args.config in B4_FLAGS:
            p.error("--split locked với cấu hình B4 cần --tau tường minh (τ đã chốt trên dev)")
        args.tau = 0.0
    if not 0 <= args.tau <= 1:  # nan cũng rơi vào đây
        p.error(f"--tau phải nằm trong [0, 1], nhận {args.tau}")
    tag = args.tag or args.split

    cases, violations = _select_cases(args)
    out_path = qa_bridge.ROOT / "results" / tag / args.config / "answers.jsonl"
    if other := _other_corpora(out_path):
        violations = [*violations, f"{out_path} có câu trả lời chạy trên kho khác ({', '.join(sorted(other))}): đặt LEGAL_CORPUS đúng kho đó, hoặc dùng --tag mới"]
    if violations:  # guard chạy trước khi tải LLM/retriever (chậm, tốn quota)
        print("\n".join(violations), file=sys.stderr)
        return 2
    drafts = None
    if args.drafts:
        drafts = {a.case_id: a for a in map(Answer.from_dict, map(json.loads, args.drafts.read_text(encoding="utf-8").splitlines()))}
    llm = qa_bridge.load_llm("LLM")
    retriever = None if args.config == "b0" or drafts is not None else qa_bridge.load_retriever()
    store = ArticleStore.from_qa() if args.config in NEEDS_STORE else None
    def build(llm):
        return build_pipeline(args.config, llm, retriever, args.k, store, args.tau, drafts)

    out_path.parent.mkdir(parents=True, exist_ok=True)
    git_sha = _git_sha()
    if args.workers > 1:
        seen = done_ids(out_path)
        todo = [c for c in cases if c.id not in seen]
        with Prefetched(lambda: build(qa_bridge.load_llm("LLM")), todo, args.workers, llm) as pipeline:
            stats = run_cases(pipeline, cases, out_path, llm, args.k, git_sha)
    else:
        stats = run_cases(build(llm), cases, out_path, llm, args.k, git_sha)
    print(f"done={stats['done']} skipped={stats['skipped']}")
    if stats["stopped"]:
        resume = ["python", "-m", "legal_verify.run", "--config", args.config, "--split", args.split,
                  "--cases", str(args.cases), "--k", str(args.k), "--tau", str(args.tau), "--tag", tag]
        print(f"Dừng do lỗi API ({stats['stopped']}). Chạy lại sau khi quota phục hồi để tiếp tục từ case kế tiếp:\n"
              f"  {shlex.join(resume + ['--allow-locked'] * args.allow_locked)}\n"
              "Nếu lỗi không phải hết quota (vd 400) thì cần kiểm tra thủ công trước khi chạy lại.")
    print(f"calls={llm.calls} requests={llm.requests}")
    return 3 if stats["stopped"] else 0


if __name__ == "__main__":
    sys.exit(main())
