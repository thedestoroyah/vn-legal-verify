"""Dựng phiếu Word để duyệt 32 tình huống nháp cần nghị định, thông tư (Kế hoạch 8), kèm nguyên văn quy định quyết định.

Chạy (từ vn-legal-verify/, cần pandoc): PYTHONPATH=. .venv/bin/python docs/phieu_hoi_luat/make_phieu_duoi_luat.py
Ra phieu_duyet_duoi_luat.md và .docx cạnh file này.
"""
import json
import subprocess
from pathlib import Path

from legal_verify.cases import load_cases
from legal_verify.qa_bridge import QA_DIR
from make_phieu_cham import GAP, esc, situation
from src.ingestion.legal_chunker import read_jsonl

HERE = Path(__file__).parent
DRAFTS = Path("data/cases/drafts_duoi_luat.jsonl")
DOMAINS = {"lao_dong": "Lao động", "thuong_mai": "Thương mại", "dan_su": "Dân sự", "doanh_nghiep": "Doanh nghiệp"}
# Mã Khoản (kèm các điểm cần trích) quyết định kết luận của từng tình huống; không có điểm thì trích cả Khoản
RULES = {
    "dl_ld_01": ["BLLD2019_Dieu35_Khoan1 a d", "NDLD2020_Dieu7_Khoan1 b", "NDLD2020_Dieu7_Khoan2 a", "LDN2020_Dieu4_Khoan24"],
    "dl_ld_02": ["BLLD2019_Dieu46_Khoan1", "BLLD2019_Dieu46_Khoan2", "NDLD2020_Dieu8_Khoan3 c"],
    "dl_ld_03": ["BLLD2019_Dieu98_Khoan1 b c", "NDLD2020_Dieu55_Khoan3"],
    "dl_ld_04": ["BLLD2019_Dieu113_Khoan2", "NDLD2020_Dieu66_Khoan1", "NDLD2020_Dieu66_Khoan2"],
    "dl_ld_05": ["BLLD2019_Dieu137_Khoan4", "NDLD2020_Dieu80_Khoan3 a c"],
    "dl_ld_06": ["BLLD2019_Dieu123_Khoan1", "BLLD2019_Dieu130_Khoan2", "NDLD2020_Dieu72_Khoan1", "NDLD2020_Dieu72_Khoan2", "BLLD2019_Dieu122_Khoan4"],
    "dl_ld_07": ["BLLD2019_Dieu122_Khoan6", "NDLD2020_Dieu70_Khoan2 a"],
    "dl_ld_08": ["TTHDLD2020_Dieu4_Khoan3"],
    "dl_ld_09": ["BLLD2019_Dieu145_Khoan3", "TTCTN2020_Dieu4_Khoan3"],
    "dl_ld_10": ["BLLD2019_Dieu169_Khoan2", "NDHUU2020_Dieu3_Khoan1", "NDHUU2020_Dieu3_Khoan2", "NDHUU2020_Dieu3_Khoan3"],
    "dl_tm_01": ["LTM2005_Dieu94_Khoan4", "NDKM2018_Dieu7_Khoan1"],
    "dl_tm_02": ["NDKM2018_Dieu7_Khoan3 b"],
    "dl_tm_03": ["LTM2005_Dieu101_Khoan1", "LTM2005_Dieu101_Khoan2", "NDKM2018_Dieu17_Khoan2 a"],
    "dl_tm_04": ["LTM2005_Dieu94_Khoan4", "NDKM2018_Dieu6_Khoan1", "NDKM2018_Dieu6_Khoan3 a"],
    "dl_tm_05": ["LTM2005_Dieu101_Khoan1", "NDKM2018_Dieu19_Khoan1", "NDKM2018_Dieu19_Khoan2 a b"],
    "dl_tm_06": ["LTM2005_Dieu238_Khoan1", "LTM2005_Dieu238_Khoan2", "NDLOG2017_Dieu5_Khoan3 a b"],
    "dl_ds_01": ["BLDS2015_Dieu328_Khoan2", "NDBD2021_Dieu37"],
    "dl_ds_02": ["BLDS2015_Dieu300_Khoan1", "NDBD2021_Dieu51_Khoan4"],
    "dl_ds_03": ["BLDS2015_Dieu321_Khoan6", "NDBD2021_Dieu34_Khoan3"],
    "dl_ds_04": ["NDBD2021_Dieu44_Khoan4"],
    "dl_dn_01": ["LDN2020_Dieu206_Khoan1", "NDDKDN2021_Dieu66_Khoan1"],
    "dl_dn_02": ["LDN2020_Dieu206_Khoan1", "NDDKDN2021_Dieu91_Khoan1"],
    "dl_dn_03": ["NDDKDN2021_Dieu80_Khoan2"],
    "dl_dn_04": ["LDN2020_Dieu41_Khoan1", "NDDKDN2021_Dieu18_Khoan1"],
    "dl_ts_01": ["NDLD2020_Dieu7_Khoan1 b", "NDLD2020_Dieu7_Khoan2 a b"],
}

INTRO = """---
title: "Phiếu duyệt {n} tình huống cần nghị định, thông tư"
---

Các tình huống dưới đây là bản nháp, dùng để thử hệ thống khi kho văn bản có thêm nghị định và thông tư. Trước khi dùng, mình cần người học Luật kiểm từng tình huống.

**Với mỗi tình huống, bạn xem giúp ba điều**

1. Kết luận dự kiến có đúng với quy định được trích không?
2. Phần I: dữ kiện đã đủ để kết luận chưa? Phần II: thiếu dữ kiện đó thì đúng là chưa kết luận được không?
3. Có quy định nào khác, còn hiệu lực vào ngày xảy ra, làm đổi kết luận không?

Thay ☐ bằng **x** ở ô bạn chọn. Chọn "Cần sửa" hoặc "Không chắc" thì ghi lý do. Quy định được chép nguyên văn; "[…]" là phần đã lược. Bạn xét theo văn bản có hiệu lực vào ngày xảy ra, không theo sửa đổi về sau.

Viết tắt: BLDS (Bộ luật Dân sự), BLLĐ (Bộ luật Lao động), LDN (Luật Doanh nghiệp), LTM (Luật Thương mại).
"""


def quote(spec, chunks):
    """Trích nguyên văn một Khoản; `spec` là "<mã Khoản> [điểm…]", có điểm thì chỉ giữ câu dẫn và các điểm đó.

    Raises:
        KeyError: mã không có trong kho.
        ValueError: Khoản không có điểm được yêu cầu.
    """
    code, *points = spec.split()
    chunk = chunks[code]
    lines = chunk["content"].splitlines()
    if points:
        chosen = [ln for p in points for ln in lines if ln.startswith(f"{p})")]
        if len(chosen) != len(points):
            raise ValueError(f"{spec}: thiếu điểm")
        lines = [lines[0], *chosen] if not lines[0].startswith("a)") else chosen
        lines[-1] += " […]"
    where = f"{chunk['clause']} {chunk['article']}".replace("None ", "").replace("Khoản", "khoản")
    return f"> *{esc(chunk['document'])}, {where}:*\n>\n" + "\n>\n".join(f"> {esc(ln)}" for ln in lines)


def build():
    """Trả nội dung Markdown của phiếu."""
    cases = load_cases(DRAFTS)
    rows = read_jsonl(QA_DIR / "data/processed/chunks.jsonl") + read_jsonl("data/duoi_luat/chunks.jsonl")
    chunks = {c["chunk_id"]: c for c in rows}
    out = [INTRO.format(n=len(cases)), "\n# Phần I. Tình huống trả lời được\n"]
    for i, c in enumerate(cases, 1):
        if c.requires_abstention and not cases[i - 2].requires_abstention:
            out.append("\n# Phần II. Tình huống thiếu dữ kiện\n\nMỗi tình huống lấy từ một tình huống ở Phần I rồi bỏ đi một dữ kiện quyết định. Hệ thống phải nói là chưa đủ dữ kiện thay vì trả lời.\n")
        specs = RULES.get(c.id) or RULES[c.parent_id]
        rules = "\n\n".join(quote(s, chunks) for s in specs)
        out.append(f"\n## {i}. {DOMAINS[c.domain]} ({esc(c.id)})\n\n{situation(c)}\n\n**Kết luận dự kiến:** {esc(c.acceptable_conclusion)}\n\n"
                   f"**Quy định:**\n\n{rules}\n\n**Ý kiến:** {GAP.join(('☐ Đồng ý', '☐ Cần sửa', '☐ Không chắc'))}\n\n**Ghi chú:**\n")
    return "\n".join(out)


if __name__ == "__main__":
    source = HERE / "phieu_duyet_duoi_luat.md"
    source.write_text(build(), encoding="utf-8")
    subprocess.run(["pandoc", "-f", "markdown-fancy_lists-example_lists-citations", source, "-o", source.with_suffix(".docx")], check=True)
    print(f"đã ghi {source} và .docx")
