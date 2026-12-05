"""So chuỗi 8 từ trùng giữa nháp khoá luận và văn bản DACNTT (kiểm sơ bộ trước Turnitin).

Chạy: pdftotext -layout <DACNTT.pdf> dacntt.txt && python3 docs/thesis/check_overlap.py dacntt.txt docs/thesis/chuong4.md
"""
import re, sys
from pathlib import Path
N = 8
def words(path):
    return re.findall(r"\w+", Path(path).read_text(encoding="utf-8").lower())
ref, draft = words(sys.argv[1]), words(sys.argv[2])
grams = {tuple(ref[i:i+N]) for i in range(len(ref)-N+1)}
hit = [i for i in range(len(draft)-N+1) if tuple(draft[i:i+N]) in grams]
covered = set(j for i in hit for j in range(i, i+N))
print(f"{len(covered)}/{len(draft)} từ ({100*len(covered)/max(len(draft),1):.1f}%) nằm trong chuỗi {N} từ trùng")
spans, start, prev = [], None, None
for i in hit:
    if start is None or i > prev + 1: 
        if start is not None: spans.append((start, prev))
        start = i
    prev = i
if start is not None: spans.append((start, prev))
for a, b in sorted(spans, key=lambda s: s[0]-s[1])[:8]:
    print("  -", " ".join(draft[a:b+N]))
