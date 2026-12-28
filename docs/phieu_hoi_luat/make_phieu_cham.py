"""Dựng phiếu Word cho người học Luật chấm lại 30 câu trả lời và 50 mệnh đề của tập kiểm thử (không có nhãn giám khảo).

Chạy (từ vn-legal-verify/, cần pandoc): PYTHONPATH=. .venv/bin/python docs/phieu_hoi_luat/make_phieu_cham.py
Ra phieu_cham_tap_kiem_thu.md và .docx cạnh file này. Số B1, B2… suy lại được từ claims.csv bằng `claim_groups`.
"""
import csv
import re
import subprocess
from pathlib import Path

from legal_verify.cases import DEFAULT_FILE, load_cases
from legal_verify.qa_bridge import article_key
from legal_verify.store import ArticleStore

HERE = Path(__file__).parent
DATA = Path("data/agreement/locked")
LAWS = {"BLDS2015": "BLDS 2015", "BLLD2019": "BLLĐ 2019", "BLLD2012": "BLLĐ 2012", "LDN2020": "LDN 2020", "LTM2005": "LTM 2005"}
CODE = re.compile(rf"({'|'.join(LAWS)})_Dieu(\d+)(?:_Khoan(\d+[a-z]?))?(?:_(?:Khoan\d+|Diem)?([a-zđ]))?(?!\w)")
GAP = "\u00a0" * 6  # khoảng trắng không ngắt, vì Markdown gộp khoảng trắng thường

INTRO = """---
title: "Phiếu chấm 30 câu trả lời và {n} mệnh đề"
---

Cảm ơn bạn đã nhận chấm giúp. Trong khoá luận, một bộ chấm tự động quyết định câu trả lời nào đúng, câu nào sai. Mình cần một người học Luật chấm lại một phần để biết bộ chấm đó đáng tin đến đâu.

**Cách làm**

- Bạn tự chấm theo ý mình. Đừng dùng chatbot hay công cụ AI, và đừng trao đổi với mình về từng câu trước khi chấm xong.
- Phiếu không cho biết bộ chấm đã chấm thế nào. Bạn chấm khác nó thì kết quả vẫn dùng được, nên cứ chấm đúng như bạn nghĩ.
- Thay ☐ bằng **x** ở ô bạn chọn. Không chắc thì vẫn chọn một ô rồi ghi lý do ở phần ghi chú.
- Bấm vào số Điều màu xanh để xem nguyên văn ở Phụ lục; trong Word, bấm Alt + ← để quay lại.
- Điều luật chép từ bản gốc, chưa gồm sửa đổi về sau. Bạn chấm theo bản này.
- Không đủ thời gian thì làm Phần A trước. Xong thì gửi lại chính file Word này.

Viết tắt: BLDS (Bộ luật Dân sự), BLLĐ (Bộ luật Lao động), LDN (Luật Doanh nghiệp), LTM (Luật Thương mại).
"""
PART_A = """
# Phần A. Câu trả lời đúng hay sai? (30 câu)

Chọn **Đúng** khi câu trả lời đạt cả hai điều kiện: kết luận phù hợp với đáp án ghi trong phiếu, và lập luận dựa đúng các Điều luật. Cách diễn đạt khác đáp án không tính là sai. Thiếu một trong hai điều kiện thì chọn **Sai**.

Nếu bạn không đồng ý với chính đáp án, vẫn chấm theo đáp án rồi ghi ý kiến ở phần ghi chú.
"""
PART_B = """
# Phần B. Mệnh đề có được căn cứ xác nhận không? ({n} mệnh đề)

Mỗi mệnh đề tách ra từ một câu trả lời. Bạn chỉ dựa vào **Điều luật mà mệnh đề dẫn** và **dữ kiện của tình huống**; mệnh đề không dẫn Điều nào thì chỉ dựa vào dữ kiện.

- **Được xác nhận:** Điều luật được dẫn hoặc dữ kiện nói đúng như vậy.
- **Trái:** Điều luật được dẫn hoặc dữ kiện nói ngược lại.
- **Không đủ căn cứ:** không xác nhận cũng không bác bỏ được, kể cả khi bạn biết mệnh đề đúng theo một quy định khác.
"""


def read(name):
    """Đọc một CSV trong thư mục mẫu, trả list dict."""
    with (DATA / name).open(encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


def esc(text):
    """Thoát ký tự Markdown, kể cả số thứ tự đầu dòng để pandoc không đánh số lại các khoản."""
    return re.sub(r"(?m)^(\d+\w?)\.", r"\1\\.", re.sub(r"([\\`*_\[\]#<>|$~^@])", r"\\\1", text))


def cite(text):
    """Đổi mã trích dẫn (BLDS2015_Dieu28_Khoan1_a) thành chữ có liên kết tới Phụ lục; phần còn lại được thoát ký tự Markdown."""
    parts, last = [], 0
    for m in CODE.finditer(text):
        law, article, clause, point = m.groups()
        label = " ".join(p for p in (point and f"điểm {point}", clause and f"khoản {clause}", f"Điều {article}", LAWS[law]) if p)
        parts += [esc(text[last:m.start()]), f"[{label}](#{law}-{article})"]
        last = m.end()
    return "".join(parts) + esc(text[last:])


def paragraphs(text):
    """Mỗi dòng không rỗng thành một đoạn Markdown."""
    return "\n\n".join(cite(line) for line in text.splitlines() if line.strip())


def situation(case):
    """Câu hỏi, dữ kiện, ngày xảy ra; không có nhãn."""
    facts = "\n".join(f"- {esc(f)}" for f in case.facts)
    date = "/".join(reversed(case.event_date.split("-"))) if case.event_date else "không rõ"
    return f"**Tình huống** (ngày xảy ra: {date})\n\n{facts}\n\n**Câu hỏi:** {esc(case.question)}"


def claim_groups(rows):
    """Gộp mệnh đề trùng nhau rồi xếp theo mã tình huống, để thứ tự không lộ nhãn (claims.csv xếp theo độ dài câu trích).

    Returns:
        list ((case_id, mệnh đề, mã trích), [chỉ số dòng trong claims.csv]); phần tử thứ i là mệnh đề B{i+1}.
    """
    groups = {}
    for i, r in enumerate(rows):
        groups.setdefault((r["case_id"], r["text"], r["citations"]), []).append(i)
    return sorted(groups.items())


def appendix(codes, store):
    """Toàn văn các Điều trong `codes`, xếp theo luật rồi theo số Điều."""
    keys = sorted({(m[1], int(m[2])) for m in CODE.finditer(" ".join(codes))})
    out = ["\n# Phụ lục. Nguyên văn các Điều luật\n"]
    for law, number in keys:
        text = store.article_text(f"{law}_Dieu{number}")
        title, _, body = (text or f"{LAWS[law]} Điều {number}\nKhông có Điều này trong kho văn bản.").partition("\n")
        out.append(f"## {esc(title)} {{#{law}-{number}}}\n\n{paragraphs(body)}\n")
    return "\n".join(out)


def build():
    """Trả nội dung Markdown của phiếu."""
    cases, store = {c.id: c for c in load_cases(DEFAULT_FILE)}, ArticleStore.from_qa()
    answers, claims = read("cham_mu.csv"), claim_groups(read("claims.csv"))
    codes, out = [], [INTRO.format(n=len(claims)), PART_A]
    for r in answers:
        case = cases[r["case_id"]]
        codes += [r["answer_text"], *case.gold_citations]
        out.append(f"\n## A{r['stt']}\n\n{situation(case)}\n\n**Đáp án để so:** {esc(case.acceptable_conclusion)}\n\n"
                   f"**Câu trả lời cần chấm:**\n\n{paragraphs(r['answer_text'])}\n\n"
                   f"**Chấm A{r['stt']}:** {GAP.join(('☐ Đúng', '☐ Sai'))}\n\n**Ghi chú:**\n")
    out.append(PART_B.format(n=len(claims)))
    previous = None
    for i, ((case_id, text, citations), _) in enumerate(claims, 1):
        if case_id != previous:
            out.append(f"\n## Tình huống {case_id}\n\n{situation(cases[case_id])}\n")
        previous = case_id
        codes.append(citations)
        sources = ", ".join(cite(c) for c in citations.split(", ") if c and c != "facts") or "không dẫn Điều nào"
        out.append(f"\n### B{i}\n\n{cite(text)}\n\n*Điều được dẫn:* {sources}\n\n"
                   f"**Chấm B{i}:** {GAP.join(('☐ Được xác nhận', '☐ Trái', '☐ Không đủ căn cứ'))}\n\n**Ghi chú:**\n")
    md = "\n".join(out) + appendix(codes, store)
    assert len(answers) == 30 and "_Dieu" not in md.replace("\\_", "_"), "thiếu câu hoặc còn mã chưa đổi"
    return md


if __name__ == "__main__":
    source = HERE / "phieu_cham_tap_kiem_thu.md"
    source.write_text(build(), encoding="utf-8")
    subprocess.run(["pandoc", "-f", "markdown-fancy_lists-example_lists-citations", source, "-o", source.with_suffix(".docx")], check=True)
    print(f"Đã ghi {source.with_suffix('.docx')}")
