"""Chấm answers.jsonl của từng cấu hình (code + giám khảo LLM), ghi scores.jsonl, summary.json và bảng summary.md.

Chạy: python -m legal_verify.score --split dev [--cases data/cases/cases.jsonl] [--configs b0,b1,b1plus] [--k 5] [--tag <tên>]
Đổi --k, --cases hoặc giám khảo giữa chừng thì phải dùng --tag mới (các dòng cũ trong scores.jsonl được tái sử dụng).
"""
import argparse
import dataclasses
import hashlib
import json
import os
import shlex
import sys
from datetime import datetime, timezone
from pathlib import Path

import openai

from legal_verify import qa_bridge
from legal_verify.cases import DEFAULT_FILE, load_cases
from legal_verify.pipelines.base import Answer, render
from legal_verify.run import done_ids
from legal_verify.scoring.judge import f_claim, judge_claims, judge_reasoning, model_version
from legal_verify.scoring.metrics import ERROR_TYPES, abstention_outcome, aggregate, citation_scores, classify_error, retrieval_scores
from legal_verify.store import ArticleStore

# (tiêu đề cột, khoá trong summary.json) theo đúng thứ tự bảng luận văn; E1..OTHER thêm sau từ summary["errors"]
COLUMNS = (("Coverage", "coverage"), ("FAR", "far"), ("FRR", "frr"), ("Selective Acc", "selective_accuracy"),
           ("Reasoning Acc", "reasoning_accuracy"), ("Cit P", "citation_precision"), ("Cit R", "citation_recall"),
           ("F_claim", "f_claim"), ("Recall@k", "retrieval_recall"), ("Precision@k", "retrieval_precision"),
           ("Điều đã đọc TB", "mean_seen_articles"), ("Lượt LLM TB", "mean_llm_requests"))


def score_answer(case, answer, store, judge, k):
    """Chấm một câu trả lời thành một dòng scores.jsonl.

    Giám khảo chỉ được gọi cho câu đã trả lời, không lỗi và ca trả lời được (các dòng còn lại bị loại khỏi
    trung bình Tầng 2 và `classify_error` trả E5/None trước nên gọi giám khảo chỉ tốn tiền).

    Args:
        case: Case; answer: Answer của cùng case; store: ArticleStore; judge: LLM của giám khảo; k: cho Recall/Precision@k.

    Returns:
        dict đúng schema scores.jsonl (JSON hoá được). Giám khảo không trả JSON hợp lệ thì `judge_error="invalid_json"`.

    Raises:
        openai.APIError: lỗi API của giám khảo (vd 429 hết quota); người gọi dừng và chạy lại sau.
    """
    answered = not answer.abstained
    cit = citation_scores(render(answer), case.gold_citations, store) if answered else None
    recall, precision = retrieval_scores(answer.first_retrieval, case.gold_citations, k)
    verdicts, reasoning, reason, judge_error = (), None, "", None
    if answered and not case.requires_abstention:
        if answer.error:
            reasoning, reason = False, answer.error
        else:
            text = render(answer)
            try:
                verdicts = judge_claims(judge, case, text, store)
            except ValueError:
                judge_error = "invalid_json"
            try:
                reasoning, reason = judge_reasoning(judge, case, text, store)
            except ValueError:
                judge_error = "invalid_json"
    scored = f_claim(verdicts)
    return {
        "case_id": case.id, "config": answer.config, "group": case.group, "domain": case.domain,
        "requires_abstention": case.requires_abstention, "answered": answered,
        "abstention_outcome": abstention_outcome(case, answer), "error": answer.error, "citation": cit,
        "retrieval_recall": recall, "retrieval_precision": precision,
        "claims": [dataclasses.asdict(v) for v in verdicts], "f_claim": scored,
        "reasoning_correct": reasoning, "reasoning_reason": reason,
        "error_type": classify_error(case, answer, cit, verdicts, reasoning),
        "seen_articles": len(answer.seen_articles), "llm_requests": answer.llm_requests, "judge_error": judge_error,
    }


def _cell(value):
    """Định dạng một ô của bảng: None -> "—", số thực 3 chữ số thập phân, còn lại giữ nguyên."""
    if value is None:
        return "—"
    return f"{value:.3f}" if isinstance(value, float) else str(value)


def write_summary_md(tag_dir, configs):
    """Ghi `summary.md` trong tag_dir: một hàng mỗi config (theo thứ tự `configs`) đọc từ <config>/summary.json.

    Args:
        tag_dir: thư mục results/<tag>; configs: tên config, mỗi config phải có summary.json.

    Returns:
        Path của summary.md. Raises FileNotFoundError nếu thiếu summary.json của một config.
    """
    tag_dir = Path(tag_dir)
    summaries = [json.loads((tag_dir / c / "summary.json").read_text(encoding="utf-8")) for c in configs]
    models = [", ".join(sorted({str(s.get(key)) for s in summaries})) for key in ("judge_model", "main_model")]
    header = ["Config", *(name for name, _ in COLUMNS), *ERROR_TYPES]
    lines = [f"Giám khảo: {models[0]} · Model chính: {models[1]}", "",
             "| " + " | ".join(header) + " |", "|" + "---|" * len(header)]
    for config, s in zip(configs, summaries):
        cells = [config, *(_cell(s[key]) for _, key in COLUMNS), *(_cell(s["errors"][e]) for e in ERROR_TYPES)]
        lines.append("| " + " | ".join(cells) + " |")
    path = tag_dir / "summary.md"
    path.write_text("\n".join(lines) + "\n", encoding="utf-8")
    return path


def _read_answers(path, cases_by_id):
    """Đọc answers.jsonl thành list[Answer]; ValueError nếu có case_id ngoài split (sai file cases hoặc sai --split)."""
    done_ids(path)  # sửa dòng cuối bị cắt dở giống runner
    answers = [Answer.from_dict(json.loads(l)) for l in path.read_text(encoding="utf-8").splitlines() if l.strip()]
    strays = sorted({a.case_id for a in answers if a.case_id not in cases_by_id})
    if strays:
        raise ValueError(f"{path}: case_id không thuộc split đã chọn (sai --cases hoặc --split?): {', '.join(strays)}")
    return answers


def _score_config(answers, cases_by_id, scores_path, store, judge, k):
    """Chấm các câu trả lời chưa có trong scores_path, ghi nối tiếp từng dòng; trả None hoặc "<tên lỗi>: <thông điệp>"."""
    seen = done_ids(scores_path)
    with scores_path.open("a", encoding="utf-8") as f:
        for answer in answers:
            if answer.case_id in seen:
                continue
            try:
                row = score_answer(cases_by_id[answer.case_id], answer, store, judge, k)
            except openai.APIError as e:
                return f"{type(e).__name__}: {e}"
            f.write(json.dumps(row, ensure_ascii=False) + "\n")
            f.flush()
    return None


def _write_summary(config_dir, judge_name, cases_sha):
    rows = [json.loads(l) for l in (config_dir / "scores.jsonl").read_text(encoding="utf-8").splitlines() if l.strip()]
    summary = {**aggregate(rows), "judge_model": judge_name, "main_model": os.environ.get("LLM_MODEL"),
               "scored_at": datetime.now(timezone.utc).isoformat(), "cases_file_sha256": cases_sha}
    (config_dir / "summary.json").write_text(json.dumps(summary, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def main(argv=None):
    """Điểm vào CLI; trả mã thoát: 0 xong, 2 answers không khớp file cases, 3 dừng do lỗi API của giám khảo."""
    p = argparse.ArgumentParser(prog="legal_verify.score")
    p.add_argument("--split", required=True, choices=["dev", "locked"])
    p.add_argument("--cases", type=Path, default=Path(DEFAULT_FILE))
    p.add_argument("--configs", default="b0,b1,b1plus")
    p.add_argument("--k", type=int, default=5)
    p.add_argument("--tag")
    args = p.parse_args(argv)
    tag, configs = args.tag or args.split, args.configs.split(",")
    tag_dir = qa_bridge.ROOT / "results" / tag
    cases_by_id = {c.id: c for c in load_cases(args.cases) if c.split == args.split}

    todo = {}  # đọc và kiểm tra hết trước khi tải giám khảo/kho (chậm, tốn quota)
    for config in configs:
        path = tag_dir / config / "answers.jsonl"
        if not path.exists():
            print(f"Cảnh báo: không thấy {path}, bỏ qua config {config}", file=sys.stderr)
            continue
        try:
            todo[config] = _read_answers(path, cases_by_id)
        except ValueError as e:
            print(e, file=sys.stderr)
            return 2
    judge, store = qa_bridge.load_llm("JUDGE"), ArticleStore.from_qa()
    stopped = None
    for config, answers in todo.items():
        stopped = _score_config(answers, cases_by_id, tag_dir / config / "scores.jsonl", store, judge, args.k)
        if stopped:
            break
    if not stopped:
        try:
            judge_name = model_version(judge)  # một lượt gọi thật không cache, nên chỉ gọi một lần mỗi lần chạy
        except openai.APIError as e:
            stopped = f"{type(e).__name__}: {e}"
    if stopped:
        resume = ["python", "-m", "legal_verify.score", "--split", args.split, "--cases", str(args.cases),
                  "--configs", args.configs, "--k", str(args.k), "--tag", tag]
        print(f"Dừng do lỗi API ({stopped}). Chạy lại sau khi quota phục hồi để tiếp tục từ case kế tiếp:\n"
              f"  {shlex.join(resume)}\n"
              "Nếu lỗi không phải hết quota (vd 400) thì cần kiểm tra thủ công trước khi chạy lại.")
    else:
        sha = hashlib.sha256(args.cases.read_bytes()).hexdigest()
        for config in todo:
            _write_summary(tag_dir / config, judge_name, sha)
        with_summary = [c for c in configs if (tag_dir / c / "summary.json").exists()]
        if with_summary:
            write_summary_md(tag_dir, with_summary)
    print(f"calls={judge.calls} requests={judge.requests}")
    return 3 if stopped else 0


if __name__ == "__main__":
    sys.exit(main())
