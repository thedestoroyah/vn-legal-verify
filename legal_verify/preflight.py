"""Kiểm tra trước khi chạy tập khoá: cây mã, freeze, .env, khoá gọi được, giám khảo, số dư DeepSeek, ước tính chi phí.

Chạy: python -m legal_verify.preflight [--tag locked-v1] [--dev-tag dev-v3] [--offline]
Mô hình sinh thứ hai (Kế hoạch 5): thêm --model openai/gpt-oss-120b --host api.deepinfra.com --configs b1,b1_wide,b2,b4
Mã thoát 0 nếu mọi mục đạt, 1 nếu có mục không đạt. Không in giá trị khoá.
"""
import argparse
import json
import os
import subprocess
import sys
from pathlib import Path

from legal_verify import qa_bridge
from legal_verify.cases import DEFAULT_FILE, load_cases
from legal_verify.pipelines.registry import CONFIGS
from legal_verify.run import locked_violations

ROOT = qa_bridge.ROOT
EXPECTED_MODEL = "gemini-3.1-flash-lite"  # HANDOFF mục 3: đổi model thì chạy lại toàn bộ
GEMINI_HOST = "generativelanguage.googleapis.com"
EXPECTED_JUDGE = "deepseek-flash@bc19ba97cbe016479903222bb1578db6"  # giám khảo của dev-v3; khác thì cache chấm tách riêng
LOCKED_CONFIGS = ["b0", "b1", "b1plus", "b2", "b3", "b4", "b4_no_debate", "b4_no_verify", "b4_no_hierarchy", "b4_no_gate"]
# HANDOFF mục 3: tối đa ~1,5 lượt chấm mỗi câu; 0,0039 USD/lượt đo trên dev-v3 (17/11), 0,0061 là cận trên cũ
JUDGE_CALLS_PER_ANSWER = 1.5
JUDGE_USD_PER_CALL = (0.0039, 0.0061)
DEEPSEEK_BALANCE_URL = "https://api.deepseek.com/user/balance"


def check_env(env, model=EXPECTED_MODEL, host=GEMINI_HOST):
    """Kiểm biến môi trường của tập khoá; trả danh sách lỗi (rỗng là đạt).

    model, host: model chính và host endpoint cần có; mặc định là Gemini của locked-v1.
    """
    errors = []
    if env.get("LLM_MODEL") != model:
        errors.append(f"LLM_MODEL là {env.get('LLM_MODEL')!r}, cần {model!r}")
    if host not in env.get("LLM_BASE_URL", ""):
        errors.append(f"LLM_BASE_URL không trỏ tới {host} (đổi nơi gọi phải quyết lại, HANDOFF mục 8)")
    key = env.get("LLM_API_KEY")
    if not key:
        errors.append("thiếu LLM_API_KEY")
    elif key in {env.get("LLM_API_KEY1"), env.get("LLM_API_KEY2")}:
        errors.append("LLM_API_KEY trùng một khoá free tier dự phòng (LLM_API_KEY1/2)")
    if not env.get("JUDGE_API_KEY"):
        errors.append("thiếu JUDGE_API_KEY")
    return errors


def estimate(dev_dir, n_locked, configs=LOCKED_CONFIGS):
    """Ước tính tập khoá từ mean_llm_requests trong summary.json của tag dev.

    Returns:
        dict: gemini_requests (lượt logic, là cận trên vì B3 và ablation trúng cache), judge_calls,
        judge_usd (thấp, cao), missing (cấu hình không có summary.json).
    """
    requests, missing = 0.0, []
    for c in configs:
        path = Path(dev_dir) / c / "summary.json"
        if not path.exists():
            missing.append(c)
            continue
        requests += json.loads(path.read_text(encoding="utf-8"))["mean_llm_requests"] * n_locked
    judge_calls = JUDGE_CALLS_PER_ANSWER * n_locked * len(configs)
    return {"gemini_requests": round(requests), "judge_calls": round(judge_calls),
            "judge_usd": tuple(round(judge_calls * p, 2) for p in JUDGE_USD_PER_CALL), "missing": missing}


def usd_balance(payload):
    """Lấy số dư USD từ phản hồi /user/balance của DeepSeek; None nếu không có mục USD."""
    for info in payload.get("balance_infos", []):
        if info.get("currency") == "USD":
            return float(info["total_balance"])
    return None


def _git(*args):
    return subprocess.run(["git", *args], cwd=ROOT, capture_output=True, text=True, check=True).stdout.strip()


def _existing_answers(tag_dir):
    """Số dòng answers.jsonl đã có theo cấu hình (chạy tiếp là hợp lệ, chỉ để biết)."""
    return {c: sum(1 for _ in (tag_dir / c / "answers.jsonl").open(encoding="utf-8"))
            for c in CONFIGS if (tag_dir / c / "answers.jsonl").exists()}


def offline_checks(args):
    """Các mục không gọi mạng; trả (danh sách (tên, đạt, chi tiết), số case locked)."""
    results = []
    dirty = _git("status", "--porcelain", "legal_verify")
    results.append(("cây mã legal_verify sạch", not dirty, f"HEAD {_git('rev-parse', '--short', 'HEAD')}" if not dirty else dirty))
    cases = load_cases(args.cases)
    locked = [c for c in cases if c.split == "locked"]
    violations = locked_violations(cases, args.cases)
    results.append(("freeze tập locked hợp lệ", not violations, f"{len(locked)} case locked" if not violations else "; ".join(violations)))
    try:
        qa_bridge.load_llm("LLM")  # nạp .env vào os.environ, không gọi mạng
        env_errors = check_env(os.environ, args.model, args.host)
    except RuntimeError as e:
        env_errors = [str(e)]
    results.append((".env đúng model, endpoint và khoá", not env_errors, "; ".join(env_errors) or args.model))
    return results, len(locked)


def online_checks(min_balance):
    """Các mục gọi mạng (mỗi mục một lượt rất nhỏ, không cache); lỗi của mục nào ghi vào mục đó."""
    import openai
    import requests
    from legal_verify.scoring.judge import model_version
    results = []
    try:
        name = model_version(qa_bridge.load_llm("LLM"))
        results.append(("mô hình chính gọi được bằng LLM_API_KEY", True, name))
    except (openai.APIError, RuntimeError) as e:
        results.append(("mô hình chính gọi được bằng LLM_API_KEY", False, f"{type(e).__name__}: {e}"))
    try:
        name = model_version(qa_bridge.load_llm("JUDGE"))
        results.append(("giám khảo đúng phiên bản dev-v3", name == EXPECTED_JUDGE, name))
    except (openai.APIError, RuntimeError) as e:
        results.append(("giám khảo đúng phiên bản dev-v3", False, f"{type(e).__name__}: {e}"))
    try:
        resp = requests.get(DEEPSEEK_BALANCE_URL, timeout=30,
                            headers={"Authorization": f"Bearer {os.environ.get('JUDGE_API_KEY', '')}"})
        resp.raise_for_status()
        balance = usd_balance(resp.json())
        ok = balance is not None and balance >= min_balance
        results.append((f"số dư DeepSeek ≥ {min_balance} USD", ok, f"{balance} USD" if balance is not None else "không có mục USD"))
    except (requests.RequestException, ValueError, KeyError) as e:
        results.append((f"số dư DeepSeek ≥ {min_balance} USD", False, f"{type(e).__name__}: {e}"))
    return results


def main(argv=None):
    """Điểm vào CLI; in từng mục và ước tính, trả 0 nếu mọi mục đạt, 1 nếu không."""
    p = argparse.ArgumentParser(prog="legal_verify.preflight")
    p.add_argument("--cases", type=Path, default=Path(DEFAULT_FILE))
    p.add_argument("--tag", default="locked-v1")
    p.add_argument("--dev-tag", default="dev-v3", help="tag dev dùng để ước tính lượt gọi")
    p.add_argument("--offline", action="store_true", help="bỏ các mục gọi mạng")
    p.add_argument("--model", default=EXPECTED_MODEL, help="LLM_MODEL cần có (mặc định Gemini của locked-v1)")
    p.add_argument("--host", default=GEMINI_HOST, help="host phải có trong LLM_BASE_URL")
    p.add_argument("--configs", default=",".join(LOCKED_CONFIGS), help="các cấu hình sẽ chạy, cách nhau bằng dấu phẩy")
    args = p.parse_args(argv)
    configs = args.configs.split(",")

    results, n_locked = offline_checks(args)
    est = estimate(ROOT / "results" / args.dev_tag, n_locked, configs)
    if not args.offline:
        results += online_checks(min_balance=est["judge_usd"][0])  # ngưỡng theo đơn giá đo gần nhất; cận trên chỉ in ra
    for name, ok, detail in results:
        print(f"[{'ĐẠT' if ok else 'LỖI'}] {name}: {detail}")

    interval = float(os.environ.get("LLM_MIN_INTERVAL") or 0)
    print(f"\nƯớc tính ({n_locked} case × {len(configs)} cấu hình, từ {args.dev_tag}):")
    print(f"  Mô hình chính: ≤ {est['gemini_requests']} lượt logic (lượt thật ít hơn nhờ cache; HANDOFF ước ~2.700); "
          f"giãn cách LLM_MIN_INTERVAL={interval}s → ≥ {est['gemini_requests'] * interval / 3600:.1f} giờ nếu mọi lượt là thật")
    print(f"  Giám khảo: ≤ {est['judge_calls']} lượt, {est['judge_usd'][0]}–{est['judge_usd'][1]} USD; chấm ngoài 08–11 và 13–17 giờ VN thứ Hai–Sáu")
    if est["missing"]:
        print(f"  Thiếu summary.json của {', '.join(est['missing'])}: ước tính Gemini thấp hơn thực tế")
    existing = _existing_answers(ROOT / "results" / args.tag)
    if existing:
        print(f"  results/{args.tag} đã có answers: {existing} (chạy tiếp sẽ bỏ qua câu đã xong)")
    print("  Kiểm tay: LLM_API_KEY thuộc project đã bật thanh toán (API không cho biết tier).")
    return 0 if all(ok for _, ok, _ in results) else 1


if __name__ == "__main__":
    sys.exit(main())
