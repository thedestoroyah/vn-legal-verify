"""
Kiem tra va in ra noi dung chi tiet cac ket qua de phan tich cham diem.
"""

import csv
import json

with open("results.csv", "r", encoding="utf-8") as f:
    rows = list(csv.DictReader(f))

cases = {}
for r in rows:
    cid = r["id"]
    if cid not in cases:
        cases[cid] = {
            "group": r["group"],
            "question": r["question"],
            "pipelines": {}
        }
    cases[cid]["pipelines"][r["pipeline"]] = {
        "answer": r["answer"],
        "retrieved": r["retrieved"]
    }

for cid, cdata in cases.items():
    print("=" * 80)
    print(f"CASE {cid} | GROUP: {cdata['group']}")
    print(f"QUESTION: {cdata['question']}")
    for p_name in ["Direct LLM", "Naive RAG", "Multi-Agent RAG"]:
        p_res = cdata["pipelines"].get(p_name, {})
        print(f"\n--- [{p_name}] ---")
        if p_res.get("retrieved"):
            print(f"Retrieved: {p_res['retrieved']}")
        ans_preview = p_res.get("answer", "")
        print(f"Answer:\n{ans_preview}\n")
