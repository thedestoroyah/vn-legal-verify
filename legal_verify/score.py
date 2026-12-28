"""Chấm answers.jsonl của từng cấu hình (code + giám khảo LLM), ghi scores.jsonl, summary.json và bảng summary.md.

Chạy: python -m legal_verify.score --split dev [--cases data/cases/cases.jsonl] [--configs b0,b1,b1plus] [--k <k>] [--tag <tên>]
--k mặc định lấy từ answers.jsonl (runner ghi trong trace). Đổi --cases hoặc giám khảo giữa chừng thì phải dùng --tag mới
(các dòng cũ trong scores.jsonl được tái sử dụng, trừ dòng chấm theo nhãn case đã đổi: bị chấm lại).
"""
import argparse
import dataclasses
import hashlib
import json
import os
import re
import shlex
import sys
from datetime import datetime, timezone
from pathlib import Path

import openai

from legal_verify import qa_bridge
from legal_verify.cases import DEFAULT_FILE, fingerprint, load_cases
from legal_verify.pipelines.base import Answer, render
from legal_verify.run import DEFAULT_K, done_ids, locked_violations
from legal_verify.scoring.judge import f_claim, judge_claims, judge_reasoning, model_version
from legal_verify.scoring.metrics import ERROR_TYPES, abstention_outcome, aggregate, citation_scores, classify_error, retrieval_scores
from legal_verify.store import ArticleStore

# (tiêu đề cột, khoá trong summary.json) theo đúng thứ tự bảng luận văn; E1..OTHER thêm sau từ summary["errors"]
COLUMNS = (("n", "n"), ("Coverage", "coverage"), ("FAR", "far"), ("FRR", "frr"), ("Selective Acc", "selective_accuracy"),
           ("Reasoning Acc", "reasoning_accuracy"), ("Cit P", "citation_precision"), ("Cit R", "citation_recall"),
           ("F_claim", "f_claim"), ("Recall@k", "retrieval_recall"), ("Precision@k", "retrieval_precision"),
           ("Điều đã đọc TB", "mean_seen_articles"), ("Lượt LLM TB", "mean_llm_requests"))


CLAIMS_SKIPPED = "claims_skipped"  # judge_error của dòng chấm bằng --no-claims: chạy lại không có cờ thì được chấm bù


def score_answer(case, answer, store, judge, k, with_claims=True):
    """Chấm một câu trả lời thành một dòng scores.jsonl.

    Giám khảo chỉ được gọi cho câu đã trả lời, không lỗi và ca trả lời được (các dòng còn lại bị loại khỏi
    trung bình Tầng 2 và `classify_error` trả E5/None trước nên gọi giám khảo chỉ tốn tiền).

    Args:
        case: Case; answer: Answer của cùng case; store: ArticleStore; judge: LLM của giám khảo; k: cho Recall/Precision@k.
        with_claims: False thì không chấm từng mệnh đề (lượt tốn nhất); claims rỗng, f_claim None, judge_error=CLAIMS_SKIPPED,
            và error_type không phân được E2.

    Returns:
        dict đúng schema scores.jsonl (JSON hoá được). Giám khảo không trả JSON hợp lệ thì `judge_error="invalid_json"`.

    Raises:
        openai.APIError: lỗi API của giám khảo (vd 429 hết quota); người gọi dừng và chạy lại sau.
    """
    answered = not answer.abstained
    cit = citation_scores(render(answer), case.gold_citations, store, case.acceptable_citations) if answered else None
    recall, precision = retrieval_scores(answer.first_retrieval, case.gold_citations, k)
    verdicts, reasoning, reason, judge_error = (), None, "", None
    if answered and not case.requires_abstention:
        if answer.error:
            reasoning, reason = False, answer.error
        else:
            text = render(answer)
            try:
                verdicts, judge_error = (judge_claims(judge, case, text, store), None) if with_claims else ((), CLAIMS_SKIPPED)
            except ValueError:
                judge_error = "invalid_json"
            try:
                reasoning, reason = judge_reasoning(judge, case, text, store)
            except ValueError:
                judge_error = "invalid_json"
    # câu trả lời hỏng JSON đã trả lời và sai nên F_claim = 0 (không phải None, vì None bị bỏ khỏi trung bình)
    scored = 0.0 if answered and answer.error and not case.requires_abstention else f_claim(verdicts)
    return {
        "case_id": case.id, "labels_fingerprint": fingerprint(case)["labels"], "config": answer.config, "group": case.group, "domain": case.domain,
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
    models = [", ".join(sorted({m for s in summaries for m in s[key]})) or "—" for key in ("judge_models", "main_models")]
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
    """Đọc answers.jsonl (chỉ đọc, không sửa file của runner) thành list[Answer].

    Dòng cuối không đọc được (runner bị ngắt giữa chừng) bị bỏ qua kèm cảnh báo trên stderr.

    Raises:
        ValueError: dòng giữa file không đọc được, case_id lặp lại, hoặc có case_id ngoài split (sai --cases hoặc --split).
    """
    lines = [(n, l) for n, l in enumerate(path.read_text(encoding="utf-8").splitlines(), 1) if l.strip()]
    answers = []
    for i, (n, line) in enumerate(lines):
        try:
            answers.append(Answer.from_dict(json.loads(line)))
        except (ValueError, KeyError, TypeError):
            if i < len(lines) - 1:
                raise ValueError(f"{path}:{n}: dòng không đọc được, file đã hỏng (kiểm tra thủ công)") from None
            print(f"Cảnh báo: {path}:{n}: dòng cuối không đọc được, bỏ qua (runner có thể bị ngắt giữa chừng)", file=sys.stderr)
    ids = [a.case_id for a in answers]
    dupes = sorted({i for i in ids if ids.count(i) > 1})
    if dupes:  # hai tiến trình cùng ghi một config: chấm cả hai là tốn tiền và dòng sau thắng lặng lẽ
        raise ValueError(f"{path}: case_id lặp lại (hai lần chạy ghi chung file?): {', '.join(dupes)}")
    strays = sorted({a.case_id for a in answers if a.case_id not in cases_by_id})
    if strays:
        raise ValueError(f"{path}: case_id không thuộc split đã chọn (sai --cases hoặc --split?): {', '.join(strays)}")
    return answers


def _labels_by_id(cases_by_id):
    """{case_id: vân tay nhãn hiện tại}, dùng để loại dòng chấm theo nhãn cũ."""
    return {i: fingerprint(c)["labels"] for i, c in cases_by_id.items()}


def _score_config(answers, cases_by_id, scores_path, store, judge, k, judge_name, with_claims=True):
    """Chấm các câu trả lời chưa có trong scores_path, ghi nối tiếp từng dòng kèm `judge_model`; trả None hoặc "<tên lỗi>: <thông điệp>".

    Dòng cũ chấm theo nhãn khác nhãn hiện tại của case (sửa gold/kết luận/requires_abstention) coi như chưa chấm.
    """
    labels = _labels_by_id(cases_by_id)
    # dòng giám khảo hỏng chấm lại ở lần chạy sau (chat_json đã xoá cache hỏng nên là lượt gọi mới);
    # dòng bỏ chấm mệnh đề chỉ coi là xong khi lần này cũng bỏ
    fine = {None} if with_claims else {None, CLAIMS_SKIPPED}
    seen = done_ids(scores_path, lambda row: row.get("labels_fingerprint") == labels.get(row["case_id"])
                    and row.get("judge_error") in fine)
    with scores_path.open("a", encoding="utf-8") as f:
        for answer in answers:
            if answer.case_id in seen:
                continue
            try:
                row = {**score_answer(cases_by_id[answer.case_id], answer, store, judge, k, with_claims), "judge_model": judge_name}
            except openai.APIError as e:
                return f"{type(e).__name__}: {e}"
            f.write(json.dumps(row, ensure_ascii=False) + "\n")
            f.flush()
    return None


def current_rows(scores_path, labels):
    """Dòng chấm hiện hành của một config: chỉ giữ dòng có vân tay nhãn khớp `labels[case_id]`, mỗi case lấy dòng mới nhất.

    Args:
        scores_path: đường dẫn scores.jsonl; labels: {case_id: vân tay nhãn} của các case trong split.

    Returns:
        list dòng (dict); case không có trong `labels` hoặc dòng thiếu vân tay bị bỏ.
    """
    lines = Path(scores_path).read_text(encoding="utf-8").splitlines()
    current = [r for r in map(json.loads, filter(str.strip, lines)) if r.get("labels_fingerprint") == labels.get(r["case_id"])]
    return list({r["case_id"]: r for r in current}.values())


def _write_summary(config_dir, answers, judge_name, cases_sha, labels):
    """Ghi summary.json của một config; `judge_models` là các phiên bản giám khảo thật sự đã chấm các dòng.

    Chỉ giữ dòng có vân tay nhãn khớp `labels[case_id]` (dòng thiếu vân tay hoặc case đã bị loại thì bỏ), rồi mỗi case lấy
    dòng mới nhất; nhờ vậy đổi nhãn rồi đổi về vẫn dùng đúng dòng cũ. `main_models` là các model chính ghi trong answers (thiếu thì lấy $LLM_MODEL).

    Returns:
        (judge_models, main_models), mỗi cái là list giá trị khác nhau đã sắp xếp, để người gọi cảnh báo khi lẫn nhiều giá trị.
    """
    rows = current_rows(config_dir / "scores.jsonl", labels)
    models = sorted({r["judge_model"] for r in rows if r.get("judge_model")})
    main_models = sorted({a.trace["model"] for a in answers if a.trace.get("model")}) or [m for m in [os.environ.get("LLM_MODEL")] if m]
    summary = {**aggregate(rows), "judge_model": judge_name, "judge_models": models,
               "main_model": main_models[0] if main_models else None, "main_models": main_models,
               "scored_at": datetime.now(timezone.utc).isoformat(), "cases_file_sha256": cases_sha}
    (config_dir / "summary.json").write_text(json.dumps(summary, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    return models, main_models


def _stop_message(args, tag, reason):
    """Thông báo dừng do lỗi API kèm lệnh chạy lại."""
    resume = ["python", "-m", "legal_verify.score", "--split", args.split, "--cases", str(args.cases),
              "--configs", args.configs, "--tag", tag]
    if args.k is not None:
        resume += ["--k", str(args.k)]
    return (f"Dừng do lỗi API ({reason}). Chạy lại sau khi quota phục hồi để tiếp tục từ case kế tiếp:\n"
            f"  {shlex.join(resume)}\n"
            "Nếu lỗi không phải hết quota (vd 400) thì cần kiểm tra thủ công trước khi chạy lại.")


def _collect_answers(configs, tag_dir, cases_by_id):
    """{config: list[Answer]} cho các config có answers.jsonl (thiếu thì cảnh báo và bỏ qua); None nếu file không hợp lệ.

    Config mới trả lời một phần split thì cảnh báo trên stderr (chỉ số khi đó tính trên tập con, không so sánh được).
    """
    todo = {}
    for config in configs:
        path = tag_dir / config / "answers.jsonl"
        if not path.exists():
            print(f"Cảnh báo: không thấy {path}, bỏ qua config {config}", file=sys.stderr)
            continue
        try:
            todo[config] = _read_answers(path, cases_by_id)
        except ValueError as e:
            print(e, file=sys.stderr)
            return None
        if len(todo[config]) < len(cases_by_id):
            print(f"Cảnh báo: config {config} mới có {len(todo[config])}/{len(cases_by_id)} câu trả lời; "
                  "chỉ số chỉ tính trên phần đã chạy, chạy tiếp legal_verify.run để đủ split.", file=sys.stderr)
    return todo


def _resolve_ks(todo, requested):
    """{config: k} lấy từ trace["k"] mà runner đã ghi; config không có giá trị ghi sẵn thì dùng `requested` hoặc DEFAULT_K.

    Returns:
        dict, hoặc None (đã in lỗi ra stderr) nếu answers của một config lẫn nhiều k hoặc khác --k đã cho.
    """
    ks = {}
    for config, answers in todo.items():
        recorded = {a.trace["k"] for a in answers if a.trace.get("k") is not None}
        if len(recorded) > 1:
            print(f"Lỗi: answers của config {config} lẫn nhiều giá trị k ({sorted(recorded)}); chạy lại với --tag mới.", file=sys.stderr)
            return None
        if recorded and requested is not None and requested not in recorded:
            print(f"Lỗi: --k {requested} khác k={recorded.pop()} đã ghi trong answers của config {config}.", file=sys.stderr)
            return None
        ks[config] = recorded.pop() if recorded else (DEFAULT_K if requested is None else requested)
    return ks


def _versioned_judge(judge, version):
    """LLM giám khảo cùng client/model nhưng cache riêng theo phiên bản thật, để verdict cũ không lẫn sang phiên bản khác."""
    cache = qa_bridge.ROOT / ".cache" / "judge" / re.sub(r"[^\w.-]", "_", version)
    return qa_bridge.LLM(judge.client, judge.model, cache, judge.base_url, judge.min_interval)


def _score_all(todo, ks, cases_by_id, tag_dir, store, judge, with_claims=True):
    """Dò phiên bản giám khảo rồi chấm lần lượt các config; trả (judge đã gắn cache theo phiên bản, tên phiên bản, lý do dừng do lỗi API hoặc None)."""
    try:
        judge_name = model_version(judge)  # gọi thật không cache; gọi trước khi chấm để mọi dòng mang đúng phiên bản
        judge = _versioned_judge(judge, judge_name)
        for config, answers in todo.items():
            stopped = _score_config(answers, cases_by_id, tag_dir / config / "scores.jsonl", store, judge, ks[config], judge_name, with_claims)
            if stopped:
                return judge, None, stopped
    except openai.APIError as e:
        return judge, None, f"{type(e).__name__}: {e}"
    return judge, judge_name, None


def _warn_mixed(label, kind, config, values):
    if len(values) > 1:
        print(f"Cảnh báo: {label} {config} lẫn nhiều {kind} ({', '.join(values)}); dùng --tag mới để chạy lại sạch.", file=sys.stderr)


def main(argv=None):
    """Điểm vào CLI; trả mã thoát: 0 xong, 1 không có answers nào, 2 bị chặn (guard locked, answers không khớp file cases hoặc k mâu thuẫn), 3 dừng do lỗi API."""
    p = argparse.ArgumentParser(prog="legal_verify.score")
    p.add_argument("--split", required=True, choices=["dev", "locked"])
    p.add_argument("--cases", type=Path, default=Path(DEFAULT_FILE))
    p.add_argument("--configs", default="b0,b1,b1plus")
    p.add_argument("--k", type=int, help="mặc định: k mà runner đã ghi trong answers.jsonl")
    p.add_argument("--tag")
    p.add_argument("--no-claims", action="store_true", help="chỉ chấm lập luận (đủ cho các phép so theo ok); chạy lại không có cờ này để chấm bù mệnh đề")
    args = p.parse_args(argv)
    tag, configs = args.tag or args.split, args.configs.split(",")
    tag_dir = qa_bridge.ROOT / "results" / tag
    all_cases = load_cases(args.cases)
    violations = locked_violations(all_cases, args.cases) if args.split == "locked" else []
    if violations:  # cùng guard với run: chấm tập locked cũng cần freeze hợp lệ
        print("\n".join(violations), file=sys.stderr)
        return 2
    cases_by_id = {c.id: c for c in all_cases if c.split == args.split}

    todo = _collect_answers(configs, tag_dir, cases_by_id)  # kiểm tra hết trước khi tải giám khảo/kho (chậm, tốn quota)
    if todo is None:
        return 2
    if not todo:
        print(f"Không có config nào có answers.jsonl trong {tag_dir}; chạy legal_verify.run trước.", file=sys.stderr)
        return 1
    ks = _resolve_ks(todo, args.k)
    if ks is None:
        return 2
    store = ArticleStore.from_qa()
    missing = sorted({g for c in cases_by_id.values() for g in c.gold_citations if not store.exists(g)})
    if missing:  # chấm nhầm kho thì giám khảo thiếu văn bản Điều căn cứ mà không ai biết
        print(f"Lỗi: kho đang dùng không có Điều căn cứ {', '.join(missing)}; đặt LEGAL_CORPUS đúng kho rồi chấm lại.", file=sys.stderr)
        return 2
    judge, judge_name, stopped = _score_all(todo, ks, cases_by_id, tag_dir, store, qa_bridge.load_llm("JUDGE"), not args.no_claims)
    if stopped:
        print(_stop_message(args, tag, stopped))
    else:
        sha = hashlib.sha256(args.cases.read_bytes()).hexdigest()
        labels = _labels_by_id(cases_by_id)
        for config, answers in todo.items():
            judge_models, main_models = _write_summary(tag_dir / config, answers, judge_name, sha, labels)
            _warn_mixed("scores.jsonl của config", "phiên bản giám khảo", config, judge_models)
            _warn_mixed("answers của config", "model chính", config, main_models)
            _warn_mixed("answers của config", "git_sha", config, sorted({a.trace.get("git_sha") or "không rõ" for a in answers}))
        write_summary_md(tag_dir, [c for c in configs if (tag_dir / c / "summary.json").exists()])
    print(f"calls={judge.calls} requests={judge.requests}")
    return 3 if stopped else 0


if __name__ == "__main__":
    sys.exit(main())
