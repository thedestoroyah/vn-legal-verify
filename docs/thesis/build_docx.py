"""Dựng khoá luận docx từ docs/thesis/*.md theo mẫu của Khoa, dùng lại bộ dựng báo cáo của dự án công nghệ thông tin.

Chạy (từ vn-legal-verify/, cần pandoc; có OnlyOffice thì điền được số trang danh mục hình, bảng):
    PYTHONPATH=. $PY docs/thesis/build_docx.py [--out docs/thesis/khoa_luan.docx]
Markdown là nguồn duy nhất: sửa .md rồi chạy lại. Mở file bằng Word, Ctrl+A rồi F9 để cập nhật mục lục.
"""
import argparse
import importlib.util
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

from legal_verify.qa_bridge import QA_DIR, ROOT

THESIS = ROOT / "docs" / "thesis"
TEMPLATE = (ROOT / "docs" / "HƯỚNG DẪN BÁO CÁO" / "3. Template báo cáo" / "DỰ ÁN CNTT"
            / "TemplateCacMonDuAnVaThucTap_KhoaCNTT.dotx")
TITLE_VI = ("NGHIÊN CỨU VÀ ĐỀ XUẤT KHUNG TỰ KIỂM CHỨNG ĐA TÁC NHÂN NHẰM GIẢM THIỂU HALLUCINATION CỦA MÔ HÌNH "
            "NGÔN NGỮ LỚN TRONG SUY LUẬN VĂN BẢN QUY PHẠM PHÁP LUẬT VIỆT NAM")
TITLE_EN = ("A MULTI-AGENT SELF-VERIFICATION FRAMEWORK FOR MITIGATING LARGE LANGUAGE MODEL HALLUCINATION IN "
            "VIETNAMESE STATUTORY LEGAL REASONING")
AUTHOR = "Phạm Huỳnh Quốc Đạt"
YEAR = "2027"
STUDENT_2 = "HỌ VÀ TÊN SINH VIÊN 2 - MSSV"
KIND = "KHÓA LUẬN TỐT NGHIỆP"
# Cỡ chữ bảng (nửa point) theo số cột: 13pt không đủ chỗ cho bảng số liệu nhiều cột ở khổ đứng
TABLE_SIZES = ((6, 24), (8, 22), (10, 20), (99, 18))
BODY_TABLE_SIZE = 26  # cỡ chữ mà bộ dựng cũ dùng để ước bề rộng cột
WIDE_COLUMNS = 7      # từ số cột này, lề trong của ô thu lại để con số không bị bẻ dòng
WIDE_CELL_MARGIN = 45  # twips mỗi bên


def load_builder():
    """Nạp build_report.py của dự án công nghệ thông tin như một module (bản chép trong vendor/, không sửa)."""
    spec = importlib.util.spec_from_file_location("build_report", QA_DIR / "docs" / "report" / "build_report.py")
    module = importlib.util.module_from_spec(spec)
    sys.modules["build_report"] = module
    spec.loader.exec_module(module)
    return module


def section(md, heading):
    """Nội dung của mục có tiêu đề bắt đầu bằng `heading` (## hoặc ###), tới tiêu đề kế tiếp hoặc dòng '---'."""
    m = re.search(rf"^#+ {re.escape(heading)}[^\n]*\n(.*?)(?=^#+ |^---$|\Z)", md, re.M | re.S)
    if not m:
        raise ValueError(f"phan_dau.md thiếu mục {heading}")
    return m.group(1).strip()


def stage(root):
    """Chép nội dung khoá luận vào cây thư mục mà bộ dựng cũ đọc (docs/report/ dưới `root`)."""
    report = root / "docs" / "report"
    report.mkdir(parents=True)
    shutil.copytree(THESIS / "figures", report / "figures")
    for n in range(1, 7):
        md = (THESIS / f"chuong{n}.md").read_text(encoding="utf-8")
        md = re.sub(r"!\[Hình (\d+\.\d+)\]\(([^)]+)\)", r"<!-- Hình \1: docs/report/\2 -->", md)
        (report / f"chuong{n}_draft.md").write_text(md, encoding="utf-8")
    shutil.copy(THESIS / "tai_lieu_tham_khao.md", report)
    refs = (report / "tai_lieu_tham_khao.md").read_text(encoding="utf-8")
    (report / "tai_lieu_tham_khao.md").write_text(re.sub(r"^# [^\n]*\n", "", refs), encoding="utf-8")
    front = (THESIS / "phan_dau.md").read_text(encoding="utf-8")
    thanks = section(front, "LỜI CẢM ƠN").split("TP. Hồ Chí Minh")[0]
    symbols = section(front, "DANH MỤC CÁC KÝ HIỆU VÀ CHỮ VIẾT TẮT")
    (report / "phan_dau.md").write_text(
        f"## Lời cảm ơn\n\n{thanks}\n\n## Tóm tắt\n\n{section(front, 'TÓM TẮT')}\n\n"
        f"## Abstract\n\n{section(front, 'ABSTRACT')}\n\n## Viết tắt\n\n{symbols}\n", encoding="utf-8")
    return report


def polish_tables(xml):
    """Không cắt một hàng qua hai trang, và cách đoạn văn ngay sau bảng một khoảng nhỏ."""
    def row(m):
        head, rest = m.group(1), m.group(2)
        if rest.startswith("<w:trPr>"):
            return head + rest.replace("<w:trPr>", "<w:trPr><w:cantSplit/>", 1)
        return f"{head}<w:trPr><w:cantSplit/></w:trPr>{rest}"
    xml = re.sub(r"(<w:tr(?: [^>]*)?>)((?:<w:trPr>)?)", row, xml)
    return re.sub(r'(</w:tbl>\s*<w:p><w:pPr><w:pStyle w:val="Nidungvnbn"/>)(</w:pPr>)',
                  r'\1<w:spacing w:before="120"/>\2', xml)


def shrink_tables(builder):
    """Bọc hàm chia cột: bảng nhiều cột dùng chữ nhỏ hơn, bề rộng cột ước theo đúng cỡ chữ đó."""
    original = builder._fit_columns
    widths = {k: getattr(builder, k) for k in ("CHAR_TWIPS", "UPPER_TWIPS", "DIGIT_TWIPS", "CODE_TWIPS")}
    padding = builder.CELL_PAD_TWIPS

    def fit(table):
        columns = len(re.findall(r"<w:gridCol ", table))
        size = next(s for limit, s in TABLE_SIZES if columns <= limit)
        for name, value in widths.items():
            setattr(builder, name, value * size // BODY_TABLE_SIZE)
        if columns >= WIDE_COLUMNS:
            builder.CELL_PAD_TWIPS = 2 * WIDE_CELL_MARGIN + 20
            margin = "".join(f'<w:{side} w:w="{WIDE_CELL_MARGIN}" w:type="dxa"/>' for side in ("left", "right"))
            table = table.replace("<w:tblLook", f"<w:tblCellMar>{margin}</w:tblCellMar><w:tblLook", 1)
        table = original(table)
        builder.CELL_PAD_TWIPS = padding
        for name, value in widths.items():
            setattr(builder, name, value)
        mark = f'<w:sz w:val="{size}"/><w:szCs w:val="{size}"/>'
        table = re.sub(r"<w:r>(?!<w:rPr>)", f"<w:r><w:rPr>{mark}</w:rPr>", table)
        return re.sub(r"<w:rPr>((?:(?!</w:rPr>|<w:sz ).)*)</w:rPr>", rf"<w:rPr>\1{mark}</w:rPr>", table)
    builder._fit_columns = fit
    postprocess = builder.postprocess_body
    builder.postprocess_body = lambda body: polish_tables(postprocess(body))


def confirmation_page(builder, document):
    """Chèn trang xác nhận của Hội đồng (mẫu của Trường) ngay trước trang cam đoan."""
    start = builder._find_paragraph(document, "CÔNG TRÌNH ĐƯỢC HOÀN THÀNH")[0]

    def paragraph(text, align="left", bold=False, breaks=False):
        run = f'<w:r><w:rPr>{"<w:b/>" if bold else ""}<w:sz w:val="26"/></w:rPr><w:t xml:space="preserve">{text}</w:t></w:r>'
        page = "<w:pageBreakBefore/>" if breaks else ""
        return f'<w:p><w:pPr>{page}<w:spacing w:before="120" w:after="120" w:line="360" w:lineRule="auto"/><w:jc w:val="{align}"/></w:pPr>{run}</w:p>'
    end = document.index("</w:p>", start) + len("</w:p>")
    document = document[:start] + builder._with_page_break_before(document[start:end]) + document[end:]
    gap = paragraph("")
    page = "".join([
        paragraph("Công trình được hoàn thành tại Trường Đại học Tôn Đức Thắng", breaks=True), gap,
        paragraph(f"Cán bộ hướng dẫn khoa học: {builder.ADVISOR}"),
        paragraph("(Ghi rõ học hàm, học vị, họ tên và chữ ký)", "center"), gap, gap,
        paragraph("Khóa luận tốt nghiệp được bảo vệ tại Hội đồng đánh giá Khóa luận tốt nghiệp của Trường Đại học "
                  "Tôn Đức Thắng vào ngày … /… /……", "both"), gap,
        paragraph("Xác nhận của Chủ tịch Hội đồng đánh giá Khóa luận tốt nghiệp và Trưởng khoa quản lý chuyên ngành sau "
                  "khi nhận Khóa luận tốt nghiệp đã được sửa chữa (nếu có).", "both"), gap,
        paragraph("CHỦ TỊCH HỘI ĐỒNG                                        TRƯỞNG KHOA", "center", bold=True)])
    return document[:start] + page + document[start:]


def single_author(builder):
    """Bọc bước điền phần đầu: khoá luận một tác giả, gọi là khoá luận thay cho dự án."""
    original = builder.fill_front_matter

    def fill(document, files, template, root):
        document = original(document, files, template, root)
        start = builder._find_paragraph(document, "xin cam đoan")[0]
        end = builder._find_paragraph(document, "chịu trách nhiệm", start)[1]
        pledge = document[start:end].replace("Chúng tôi", "Tôi").replace("chúng tôi", "tôi")
        pledge = pledge.replace("Dự án", "Khóa luận tốt nghiệp")
        return confirmation_page(builder, document[:start] + pledge + document[end:])
    builder.fill_front_matter = fill


def append_appendix(builder):
    """Bọc bước điền phần đầu: có phu_luc.md thì ghép sau tài liệu tham khảo, mỗi dòng `# PHỤ LỤC …` mở một trang mới.

    Chú thích viết `**Bảng A.1.** …`; bảng, hình ở phụ lục không vào danh mục hình, bảng.
    """
    source = THESIS / "phu_luc.md"
    if not source.is_file():
        return
    original = builder.fill_front_matter

    def fill(document, files, template, root):
        document = original(document, files, template, root)
        start, end = builder._heading_span(document, "TÀI LIỆU THAM KHẢO")
        md = re.sub(r"(?m)^\*\*((?:Bảng|Hình) [A-Z]\.\d+)\.\*\* (.*)$", r'::: {custom-style="Caption"}\n\1: \2\n:::',
                    source.read_text(encoding="utf-8"))
        xml = ""
        for i, (title, text) in enumerate(re.findall(r"^# ([^\n]+)\n(.*?)(?=^# |\Z)", md, re.M | re.S)):
            part = builder.pandoc_part(text, template, root)
            part.body = builder.postprocess_body(part.body)
            xml += builder.set_paragraph_text(document[start:end], title) + builder.merge_part(files, part, f"P{i}")
        at = document.rindex("<w:sectPr")
        return document[:at] + xml + document[at:]
    builder.fill_front_matter = fill


def tighten_cover(builder):
    """Bìa một trang dù tên đề tài dài bảy dòng: giới hạn số đoạn trống đệm sau tên tác giả, loại công trình, chuyên ngành."""
    keep = {builder.FRONT_TEXT["HỌ VÀ TÊN SINH VIÊN 1 - MSSV"]: 1, KIND: 0, builder.FRONT_TEXT["TÊN CHUYÊN NGÀNH"]: 2}

    def drop(document):
        cover_end = document.index("<w:sectPr")
        last, blanks = "", 0

        def one(m):
            nonlocal last, blanks
            text = builder._text(m.group(0)).strip()
            if text or "<w:drawing" in m.group(0):
                last, blanks = text or last, 0
                return m.group(0)
            blanks += 1
            return m.group(0) if blanks <= keep.get(last, 99) else ""
        return builder._INNER_PARAGRAPH.sub(one, document[:cover_end]) + document[cover_end:]
    builder.drop_cover_spacers = drop


def render(docx, pdf):
    """Render PDF bằng OnlyOffice qua topdf.sh của dự án cũ; trả False nếu thiếu công cụ."""
    script = QA_DIR / "docs" / "managements" / "tools" / "topdf.sh"
    try:
        subprocess.run(["bash", str(script), str(docx), str(pdf)], check=True, capture_output=True, timeout=600)
    except (OSError, subprocess.SubprocessError):
        return False
    return Path(pdf).exists()


def configure(builder, report, out):
    """Đặt lại các hằng số của bộ dựng (tên đề tài, tác giả, mẫu, nơi ghi) cho khoá luận."""
    builder.REPORT_DIR, builder.KHUNG, builder.OUT = report, TEMPLATE, out
    builder.VI_TITLE, builder.EN_TITLE, builder.AUTHORS = TITLE_VI, TITLE_EN, AUTHOR
    dates = {k: v.replace("2026", YEAR) for k, v in builder.FRONT_TEXT.items() if "2026" in v}
    builder.FRONT_TEXT = {**builder.FRONT_TEXT, **dates, STUDENT_2: "", "TÊN ĐỀ TÀI": TITLE_VI, "TITLE": TITLE_EN,
                          "DỰ ÁN CÔNG NGHỆ THÔNG TIN": KIND}
    tighten_cover(builder)
    shrink_tables(builder)
    single_author(builder)
    append_appendix(builder)


def page_numbers(builder, report, out):
    """Số trang in của mọi chú thích hình, bảng, đọc từ bản PDF; rỗng nếu không render được."""
    with tempfile.TemporaryDirectory() as tmp:
        pdf = Path(tmp) / "r.pdf"
        if not render(out, pdf):
            return {}
        text = subprocess.run(["pdftotext", str(pdf), "-"], check=True, capture_output=True, text=True).stdout
    chapters = "\n".join(p.read_text(encoding="utf-8") for p in sorted(report.glob("chuong*_draft.md")))
    labels = [f"{k} {n}" for k, n in re.findall(r"^\*\*(Hình|Bảng) (\d+\.\d+)\.\*\*", chapters, re.M)]
    return builder.caption_pages(text, labels)


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--out", type=Path, default=THESIS / "khoa_luan.docx")
    parser.add_argument("--pdf", type=Path, help="render thêm bản PDF để xem")
    args = parser.parse_args()
    builder, out = load_builder(), args.out.resolve()
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        report = stage(root)
        configure(builder, report, out)
        warnings = builder.build(TEMPLATE, out, root)
        pages = page_numbers(builder, report, out)
        if pages:  # dòng danh mục đã có sẵn từ lượt đầu, điền số trang không làm đổi số dòng
            builder.build(TEMPLATE, out, root, pages)
        else:
            warnings.append("không render được PDF: danh mục hình, bảng chưa có số trang")
    if args.pdf and not render(out, args.pdf.resolve()):
        warnings.append("không ghi được PDF")
    for w in warnings:
        print("CẢNH BÁO:", w)
    print(f"Đã ghi {out} ({len(warnings)} cảnh báo)")


if __name__ == "__main__":
    main()
