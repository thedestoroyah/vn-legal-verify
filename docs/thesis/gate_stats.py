"""Tính Bảng 5.21: B4 với cổng ban đầu và cổng cải tiến (cấu hình b4_xn) trên tập kiểm thử, Gemini và Qwen4-35B-A3B.

Chạy (từ vn-legal-verify/, chỉ đọc results/): PYTHONPATH=. $PY docs/thesis/gate_stats.py
results/cong-hai-nguon/<mô hình>/signals.json ghi ý kiến của từng nguồn ở mỗi tình huống, scores.jsonl là điểm của các câu trả lời được mở lại.
Phép so sánh là thăm dò, p chưa hiệu chỉnh.
"""
import json
from pathlib import Path

from legal_verify.analysis.outcomes import case_ok, cluster_of, load_rows
from legal_verify.analysis.stats import paired_compare
from legal_verify.cases import load_cases

RESULTS = Path("results")
MODELS = {"Gemini": ("locked-v1", "gemini"), "Qwen": ("locked-q4", "qwen")}


def refuses(signal):
    """Quyết định của cổng cải tiến từ ý kiến đã lưu (cùng quy tắc với `two_sources` trong pipelines/b4_framework.py).

    `checks` là các lượt kiểm điều kiện, True khi lượt đó báo thiếu; rỗng khi không ai nghi ngờ hoặc hai nguồn đã cùng từ chối.
    """
    return bool(signal["self_refused"] and signal["own_critic"]) or any(signal["checks"])


def outcomes(tag, folder, cases):
    """{cổng: {case_id: (từ chối, xử lý đúng)}} của một mô hình; câu B4 đã trả lời giữ nguyên điểm cũ."""
    rows = load_rows(RESULTS / tag, ["b4"], cases)["b4"]
    signals = json.loads((RESULTS / "cong-hai-nguon" / folder / "signals.json").read_text(encoding="utf-8"))
    reopened = {r["case_id"]: r for r in map(json.loads, (RESULTS / "cong-hai-nguon" / folder / "scores.jsonl").open(encoding="utf-8"))}
    assert {i: s["abstained"] for i, s in signals.items()} == {i: not r["answered"] for i, r in rows.items()}, "signals.json không khớp B4"
    old = {i: (not r["answered"], case_ok(r)) for i, r in rows.items()}
    new = {}
    for i, r in rows.items():
        refuse = refuses(signals[i])
        ok = float(refuse) if cases[i].requires_abstention else 0.0 if refuse else case_ok(r if r["answered"] else reopened[i])
        new[i] = (refuse, ok)
    return {"Ban đầu": old, "Cải tiến": new}


def describe(label, result, cases):
    """In số từ chối đúng, từ chối nhầm, trả lời sai và xử lý đúng; `result` có khoá (mô hình, case_id)."""
    right = sum(refuse for (_, i), (refuse, _) in result.items() if cases[i].requires_abstention)
    wrong = sum(refuse for (_, i), (refuse, _) in result.items() if not cases[i].requires_abstention)
    ok = int(sum(v for _, v in result.values()))
    print(f"  {label:9} từ chối đúng {right} | từ chối nhầm {wrong} | trả lời sai {len(result) - ok - wrong} | xử lý đúng {ok}/{len(result)} = {ok / len(result):.3f}")


def main():
    cases = {c.id: c for c in load_cases(Path("data/cases/cases.jsonl")) if c.split == "locked"}
    pooled = {"Ban đầu": {}, "Cải tiến": {}}
    runs = {}
    for name, (tag, folder) in MODELS.items():
        runs[name] = {gate: {(name, i): v for i, v in by_id.items()} for gate, by_id in outcomes(tag, folder, cases).items()}
        for gate in pooled:
            pooled[gate].update(runs[name][gate])
    for name, gates in {**runs, "Gộp": pooled}.items():
        print(name)
        for gate, result in gates.items():
            describe(gate, result, cases)
        ok = {gate: {k: v for k, (_, v) in result.items()} for gate, result in gates.items()}
        c = paired_compare(ok["Cải tiến"], ok["Ban đầu"], {k: cluster_of(cases[k[1]]) for k in ok["Ban đầu"]})
        print(f"  chênh lệch {c.diff:+.3f} [{c.ci_low:.3f}; {c.ci_high:.3f}], cụm {c.wins_a}/{c.wins_b}, p = {c.p:.3f}")


if __name__ == "__main__":
    main()
