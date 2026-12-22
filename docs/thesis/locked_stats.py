"""Thống kê bổ sung cho Chương 5 từ kết quả tập kiểm thử (lý do từ chối, bước sửa của B3, khối thứ bậc, RQ1, chi phí).

Chạy (từ vn-legal-verify/): python3 docs/thesis/locked_stats.py [--tag locked-v1]
Chỉ đọc results/<tag>/; mỗi case lấy dòng chấm mới nhất (cùng quy tắc với legal_verify.score.current_rows).
"""
import argparse
import json
from collections import Counter
from pathlib import Path

CONFIGS = ["b0", "b1", "b1plus", "b2", "b3", "b4", "b4_no_debate", "b4_no_verify", "b4_no_hierarchy", "b4_no_gate"]
CHARS_PER_TOKEN = 3  # HANDOFF mục 3: ước lượng thô 1 token ≈ 3 ký tự tiếng Việt
FIX_ROLE = "sửa bản nháp theo danh sách lỗi đã kiểm chứng"  # câu vai trò của lượt sửa (legal_verify/prompts.py)
GEMINI_USD_PER_M = (0.25, 1.50)  # giá vào/ra mỗi 1M token tra 06/11


def load(tag, config):
    """Đọc answers và scores (dòng mới nhất mỗi case) của một cấu hình; trả (answers theo case_id, scores theo case_id)."""
    base = Path("results") / tag / config
    answers = {r["case_id"]: r for r in map(json.loads, open(base / "answers.jsonl", encoding="utf-8"))}
    scores = {}
    for line in open(base / "scores.jsonl", encoding="utf-8"):
        if line.strip():
            row = json.loads(line)
            scores[row["case_id"]] = row
    return answers, scores


def ok(score):
    """Xử lý đúng (mục 5.1.2): từ chối ở ca phải từ chối; trả lời và suy luận đúng ở ca trả lời được."""
    if score["requires_abstention"]:
        return not score["answered"]
    return bool(score["answered"] and score["reasoning_correct"])


def gate_reasons(answers, scores):
    """Đếm lý do từ chối của B4 và biến thể, tách từ chối đúng và từ chối nhầm."""
    table = Counter()
    for cid, a in answers.items():
        if not a["abstained"]:
            continue
        gate = a["trace"].get("gate") or {}
        kind = "đúng" if scores[cid]["requires_abstention"] else "nhầm"
        if gate.get("model_abstained"):
            table[(kind, "mô hình tự từ chối")] += 1
            continue
        if not a["claims"]:
            table[(kind, "không có mệnh đề")] += 1
        if gate.get("conflicts_unresolved"):
            table[(kind, "xung đột chưa giải quyết")] += 1
        if gate.get("missing_facts"):
            table[(kind, "phản biện báo thiếu dữ kiện")] += 1
    return table


def b3_revisions(b3, b3s, b1s):
    """Số câu B3 có lượt sửa và kết quả ok so với B1 trên các câu đó.

    Đếm theo lượt gọi vai sửa, không theo số vòng kiểm: bản sửa chuyển sang từ chối thì vòng kiểm sau không được ghi.
    """
    revised = [cid for cid, a in b3.items()
               if any(FIX_ROLE in c["messages"][0]["content"] for c in a["trace"].get("calls", []))]
    change = Counter((ok(b1s[c]), ok(b3s[c])) for c in revised)
    diff_all = sum(ok(b1s[c]) != ok(b3s[c]) for c in b3s)
    return len(revised), change, diff_all


def hierarchy(b4, b4s):
    """Khối ④ của B4: số case báo xung đột theo nhóm, số case còn xung đột chưa giải quyết ở cổng."""
    flagged = Counter()
    unresolved = Counter()
    for cid, a in b4.items():
        group = "xung đột" if b4s[cid]["group"] == "conflict" else "khác"
        if any(rd.get("conflicts") for rd in a["trace"].get("rounds", [])):
            flagged[group] += 1
        if (a["trace"].get("gate") or {}).get("conflicts_unresolved"):
            unresolved[group] += 1
    return flagged, unresolved


def citation_vs_reasoning(scores):
    """Bảng chéo trên ca trả lời được đã trả lời: Citation Recall = 1 hay < 1, với suy luận đúng hay sai."""
    table = Counter()
    for s in scores.values():
        if s["requires_abstention"] or not s["answered"] or s.get("judge_error"):
            continue
        full = (s["citation"] or {}).get("recall") == 1.0
        table[(full, bool(s["reasoning_correct"]))] += 1
    return table


def cost(answers):
    """Lượt gọi logic trung bình và số token ước lượng (vào, ra) mỗi case từ độ dài văn bản trong trace."""
    calls = [len(a["trace"].get("calls", [])) for a in answers.values()]
    chars_in = chars_out = 0
    for a in answers.values():
        for c in a["trace"].get("calls", []):
            chars_in += sum(len(m.get("content") or "") for m in c.get("messages", []))
            chars_out += len(json.dumps(c.get("reply"), ensure_ascii=False)) if not isinstance(c.get("reply"), str) else len(c["reply"])
    n = len(answers)
    tok_in, tok_out = chars_in / CHARS_PER_TOKEN / n, chars_out / CHARS_PER_TOKEN / n
    usd = (tok_in * GEMINI_USD_PER_M[0] + tok_out * GEMINI_USD_PER_M[1]) / 1e6
    return sum(calls) / n, tok_in, tok_out, usd


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--tag", default="locked-v1")
    args = parser.parse_args()
    data = {c: load(args.tag, c) for c in CONFIGS}

    print("## Lý do từ chối (một câu có thể có nhiều lý do)")
    for c in ["b4", "b4_no_verify", "b4_no_hierarchy"]:
        print(c, dict(gate_reasons(*data[c])))

    n_rev, change, diff_all = b3_revisions(data["b3"][0], data["b3"][1], data["b1"][1])
    print(f"\n## B3: {n_rev} câu có vòng sửa; (ok B1, ok B3) trên các câu đó: {dict(change)}; số case ok khác B1: {diff_all}")

    flagged, unresolved = hierarchy(*data["b4"])
    print(f"\n## Khối ④ (B4): báo xung đột {dict(flagged)}; còn chưa giải quyết ở cổng {dict(unresolved)}")

    print("\n## RQ1: (Citation Recall = 1, suy luận đúng) trên ca trả lời được đã trả lời")
    for c in CONFIGS:
        t = citation_vs_reasoning(data[c][1])
        full = t[(True, True)] + t[(True, False)]
        rate = t[(True, False)] / full if full else float("nan")
        print(f"{c}: đủ căn cứ {full}, trong đó suy luận sai {t[(True, False)]} ({rate:.3f}); thiếu căn cứ: đúng {t[(False, True)]}, sai {t[(False, False)]}")

    print("\n## Chi phí mỗi case (lượt logic, token vào, token ra, USD Gemini ước lượng)")
    for c in CONFIGS:
        calls, tin, tout, usd = cost(data[c][0])
        print(f"{c}: {calls:.2f} lượt, {tin:,.0f} vào, {tout:,.0f} ra, {usd:.5f} USD")

    print("\n## Số case ok khác B4 theo từng ablation (B4 đúng, ablation đúng)")
    b4s = data["b4"][1]
    for c in ["b4_no_debate", "b4_no_verify", "b4_no_hierarchy", "b4_no_gate"]:
        print(c, dict(Counter((ok(b4s[k]), ok(v)) for k, v in data[c][1].items() if ok(b4s[k]) != ok(v))))


if __name__ == "__main__":
    main()
