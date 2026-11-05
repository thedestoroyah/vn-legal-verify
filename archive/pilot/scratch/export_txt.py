"""
Xuat toan bo cau tra loi cua 60 case ra file text UTF-8 de phan tich cham diem chi tiet.
"""

import csv

with open("results.csv", "r", encoding="utf-8") as f:
    rows = list(csv.DictReader(f))

with open("scratch/all_answers.txt", "w", encoding="utf-8") as f:
    for idx, r in enumerate(rows, 1):
        f.write(f"{'='*80}\n")
        f.write(f"ROW #{idx} | CASE ID: {r['id']} | GROUP: {r['group']} | PIPELINE: {r['pipeline']}\n")
        f.write(f"QUESTION: {r['question']}\n")
        if r.get("retrieved"):
            f.write(f"RETRIEVED: {r['retrieved']}\n")
        f.write(f"ANSWER:\n{r['answer']}\n\n")
