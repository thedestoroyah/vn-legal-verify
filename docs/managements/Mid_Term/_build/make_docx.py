"""Điền nội dung báo cáo giữa kỳ KLTN vào template docx của SV. Chạy: python make_docx.py <template.docx> <out.docx>"""
import sys

from docx import Document
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Pt, Twips

from content import (ADVISOR, AFTER, B4_BLOCKS, CONFIGS, MODULES, POC, REPORT_DATE, RETRIEVAL, RISKS, SEEDS,
                     STUDENT, WEEKS, week_range)

BULLET_NUM_ID = "10"   # numId gạch đầu dòng có sẵn trong template (lề 720)
TEXT_WIDTH = 8787      # bề rộng vùng chữ (twip) theo lề template: A4, trái 3,5 cm, phải 2 cm


class Writer:
    """Ghi nội dung nối tiếp vào cuối thân tài liệu, dùng style có sẵn của template."""

    def __init__(self, doc):
        self.doc = doc
        self.tables = {}
        self.chapters = 0

    def style(self, name):
        # template lưu tên "Heading 1" viết hoa, python-docx tra theo tên chuẩn hoá chữ thường nên tra trực tiếp
        return next(s for s in self.doc.styles if s.name == name)

    def h1(self, text):
        p = self.doc.add_paragraph(text, style=self.style("Heading 1"))
        p.paragraph_format.keep_with_next = True
        # chương 1 đã có ngắt trang sẵn trong template sau trang bìa
        p.paragraph_format.page_break_before = self.chapters > 0
        self.chapters += 1

    def h2(self, text):
        self.doc.add_paragraph(text, style=self.style("Heading 2")).paragraph_format.keep_with_next = True

    def para(self, text, bold_lead=None, align=WD_ALIGN_PARAGRAPH.JUSTIFY, italic=False, size=13):
        p = self.doc.add_paragraph()
        fmt_body(p, align)
        if bold_lead:
            r = p.add_run(bold_lead)
            r.bold = True
            r.font.size = Pt(size)
        r = p.add_run(text)
        r.italic = italic
        r.font.size = Pt(size)
        return p

    def bullet(self, text, bold_lead=None, level=0):
        p = self.para(text, bold_lead)
        num = OxmlElement("w:numPr")
        ilvl = OxmlElement("w:ilvl")
        ilvl.set(qn("w:val"), str(level))
        nid = OxmlElement("w:numId")
        nid.set(qn("w:val"), BULLET_NUM_ID)
        num.append(ilvl)
        num.append(nid)
        p._p.get_or_add_pPr().insert(0, num)
        p.paragraph_format.first_line_indent = None
        return p

    def caption(self, chapter, text):
        n = self.tables.get(chapter, 0) + 1
        self.tables[chapter] = n
        p = self.doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.space_before = Pt(6)
        p.paragraph_format.space_after = Pt(3)
        p.paragraph_format.keep_with_next = True
        r = p.add_run(f"Bảng {chapter}.{n}. ")
        r.bold = True
        r.font.size = Pt(12)
        r = p.add_run(text)
        r.italic = True
        r.font.size = Pt(12)

    def table(self, header, rows, widths, size=11, center_cols=()):
        t = self.doc.add_table(rows=1, cols=len(header))
        t.style = self.style("Table Grid")
        t.alignment = WD_TABLE_ALIGNMENT.CENTER
        scale = TEXT_WIDTH / sum(widths)
        widths = [int(w * scale) for w in widths]
        for i, text in enumerate(header):
            cell(t.rows[0].cells[i], text, size, bold=True, center=True, shade="D9E2F3", width=widths[i])
        mark_header(t.rows[0])
        for row in rows:
            new = t.add_row()
            new._tr.get_or_add_trPr().append(OxmlElement("w:cantSplit"))
            cells = new.cells
            for i, text in enumerate(row):
                cell(cells[i], str(text), size, center=i in center_cols, width=widths[i])
        self.doc.add_paragraph().paragraph_format.space_after = Pt(0)
        return t


def fmt_body(p, align=WD_ALIGN_PARAGRAPH.JUSTIFY):
    pf = p.paragraph_format
    p.alignment = align
    pf.line_spacing = 1.5
    pf.space_after = Pt(4)
    pf.first_line_indent = None


def cell(c, text, size, bold=False, center=False, shade=None, width=None):
    c.text = ""
    p = c.paragraphs[0]
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER if center else WD_ALIGN_PARAGRAPH.LEFT
    p.paragraph_format.space_after = Pt(0)
    p.paragraph_format.line_spacing = 1.15
    r = p.add_run(text)
    r.bold = bold
    r.font.size = Pt(size)
    if width:
        c.width = Twips(width)
    if shade:
        tcpr = c._tc.get_or_add_tcPr()
        shd = OxmlElement("w:shd")
        shd.set(qn("w:val"), "clear")
        shd.set(qn("w:color"), "auto")
        shd.set(qn("w:fill"), shade)
        tcpr.append(shd)


def mark_header(row):
    """Lặp lại dòng tiêu đề bảng khi bảng sang trang."""
    trpr = row._tr.get_or_add_trPr()
    el = OxmlElement("w:tblHeader")
    el.set(qn("w:val"), "true")
    trpr.append(el)


def strip_placeholders(doc):
    """Xoá các tiêu đề giữ chỗ (Dddd, Ddddd, …) của template, giữ phần bìa và sectPr."""
    body = doc.element.body
    paras = list(body.iterchildren(qn("w:p")))
    start = next(i for i, p in enumerate(paras) if "".join(t.text or "" for t in p.iter(qn("w:t"))).strip() == "Dddd")
    for p in paras[start:]:
        body.remove(p)


def fix_cover(doc):
    for p in doc.paragraphs:
        for r in p.runs:
            if "NGHIỆM" in r.text:
                r.text = r.text.replace("NGHIỆM", "NGHIỆP")


def chapter1(w):
    w.h1("TỔNG QUAN ĐỀ TÀI VÀ CÂU HỎI NGHIÊN CỨU")
    w.h2("Bối cảnh và vấn đề nghiên cứu")
    w.para("Mô hình ngôn ngữ lớn (LLM) mở ra khả năng tự động hoá tra cứu và phân tích pháp lý, nhưng thường "
           "gặp hiện tượng bịa đặt (hallucination): viện dẫn điều khoản không tồn tại hoặc diễn giải sai quy định. "
           "Hệ thống RAG cơ bản chỉ truy xuất theo độ tương đồng ngữ nghĩa, không kiểm tra quan hệ bao hàm giữa căn cứ "
           "và câu trả lời; cơ chế tự sửa sai nội tại của một LLM đơn lẻ lại thiếu công cụ kiểm chứng khách quan.")
    w.para("Pháp luật Việt Nam thuộc hệ thống Dân luật, có cấu trúc phân cấp giữa luật chung (Bộ luật Dân sự) và "
           "luật chuyên ngành (Luật Doanh nghiệp, Luật Thương mại, Bộ luật Lao động). Nhiều tình huống đòi hỏi suy luận "
           "đa bước và xử lý xung đột theo nguyên tắc ưu tiên luật chuyên ngành (lex specialis), ví dụ thời hiệu khởi "
           "kiện 2 năm theo Điều 319 Luật Thương mại 2005 so với 3 năm theo Điều 429 Bộ luật Dân sự 2015.")
    w.para("Câu hỏi cốt lõi của đề tài: trích dẫn đúng điều luật có bảo đảm suy luận pháp lý đúng hay không, và một khung "
           "tự kiểm chứng đa tác nhân giảm được những lỗi nào mà RAG truyền thống bỏ sót.")
    w.h2("Mục tiêu nghiên cứu")
    w.bullet("xây dựng bộ dữ liệu kiểm thử khoảng 100 tình huống hướng căn cứ, có nhãn điều luật bắt buộc và "
             "các ca thiếu căn cứ.", "Bộ dữ liệu kiểm thử: ")
    w.bullet("cài đặt Khung Tự kiểm chứng Đa tác nhân gồm tranh luận đa tác nhân, kiểm chứng hai tầng (mệnh đề và "
             "trích dẫn) bằng kho luật có cấu trúc, kiểm tra thứ bậc luật và cơ chế từ chối an toàn.", "Khung đề xuất: ")
    w.bullet("so sánh có kiểm soát với các cấu hình đối chứng trên cùng một mô hình nền, đo 4 tầng chỉ số, "
             "thực hiện ablation và phân tích lỗi.", "Đánh giá thực nghiệm: ")
    w.h2("Câu hỏi nghiên cứu và giả thuyết")
    w.para("MRQ: Trong suy luận văn bản quy phạm pháp luật Việt Nam, cung cấp đúng căn cứ qua RAG có bảo đảm tính "
           "đúng đắn của chuỗi suy luận hay không, và khung tự kiểm chứng đa tác nhân kết hợp kiểm tra thứ bậc quy tắc "
           "có phát hiện, giảm thiểu được các lỗi mà RAG truyền thống bỏ sót hay không?", italic=True)
    w.caption(1, "Câu hỏi nghiên cứu thành phần và giả thuyết tương ứng")
    w.table(["Mã", "Câu hỏi nghiên cứu", "Giả thuyết"], [
        ("RQ1", "Mức sai lệch giữa trích dẫn đúng (citation correctness) và suy luận đúng (reasoning correctness)?",
         "—"),
        ("RQ2", "Tranh luận đa tác nhân đóng góp gì so với RAG một tác nhân; có xảy ra củng cố sai lầm tập thể?",
         "H1: tranh luận cải thiện suy luận đa bước, mức cải thiện phụ thuộc vào việc có kiểm chứng độc lập"),
        ("RQ3", "Kiểm chứng tương tác công cụ ở cấp mệnh đề kết hợp kiểm tra thứ bậc luật sửa được lỗi đến mức nào?",
         "H2: kiểm chứng trên kho luật có cấu trúc giảm mệnh đề không căn cứ so với tự phản tỉnh nội tại; "
         "H3: kiểm tra thứ bậc luật cải thiện các ca xung đột luật chung – chuyên ngành"),
        ("RQ4", "Từ chối an toàn có giảm tỷ lệ chấp nhận sai (FAR) trên ca thiếu căn cứ mà vẫn giữ độ phủ hợp lý?",
         "H4: cổng quyết định giảm trả lời sai ở ca thiếu dữ kiện mà không giảm nghiêm trọng độ phủ"),
    ], [1, 5, 6], center_cols=(0,))
    w.para("Kết quả sẽ được trình bày theo hướng dữ liệu ủng hộ hay bác bỏ từng giả thuyết; một kết quả trung thực "
           "trong đó khung đề xuất chỉ vượt trội ở một số chiều vẫn là kết quả hợp lệ.")
    w.h2("Phạm vi dữ liệu nghiên cứu")
    w.para("Đề tài tập trung vào 4 văn bản luật còn hiệu lực: Bộ luật Dân sự 2015 (689 Điều, luật chung), Luật Doanh "
           "nghiệp 2020 (218 Điều), Luật Thương mại 2005 (324 Điều) và Bộ luật Lao động 2019 (220 Điều). Nghị định, "
           "Thông tư hướng dẫn chỉ được bổ sung khi tình huống trong bộ kiểm thử thực sự cần đến.")


def chapter2(w):
    w.h1("KIẾN TRÚC HỆ THỐNG VÀ PHƯƠNG PHÁP TRIỂN KHAI")
    w.h2("Hạ tầng dữ liệu kép")
    w.para("Đề tài kế thừa hạ tầng của Dự án Công nghệ Thông tin (cùng GVHD, cùng đề tài gốc; thành viên Hoàng Sinh Hùng "
           "đã đồng ý), gồm hai đường dẫn độc lập:")
    w.bullet("kho 4 luật phân đoạn đến cấp Khoản (4.167 đoạn), truy xuất lai BM25 + BGE-M3 hợp nhất bằng RRF và "
             "tái xếp hạng bằng bge-reranker-v2-m3, có lọc theo ngày hiệu lực.", "Đường sinh (Vector DB): ")
    w.bullet("tra toàn văn một Điều theo định danh (luật, Điều) và kiểm tra hiệu lực tại ngày xảy ra sự việc; "
             "tác nhân kiểm chứng dùng đường này nên không phụ thuộc lỗi truy xuất tương đồng.",
             "Đường kiểm chứng (kho luật có cấu trúc): ")
    w.para("Mã nguồn riêng của khoá luận nằm trong kho vn-legal-verify, gọi vn-legal-qa như một thư viện và không "
           "sửa mã của dự án kia.")
    w.h2("Ma trận cấu hình thực nghiệm")
    w.para("Mọi cấu hình là cùng một pipeline với các khối được bật/tắt, chạy trên cùng mô hình nền "
           "gemini-3.1-flash-lite (temperature 0), cùng prompt nền và cùng bộ chấm. Các phương pháp của bài báo "
           "được mô phỏng bằng prompt, không huấn luyện lại mô hình gốc.")
    w.caption(2, "Sáu cấu hình thực nghiệm")
    w.table(["Cấu hình", "Tên", "Mô tả", "Đại diện cho", "Lượt LLM/case"],
            [(c[0], c[1], c[2], c[3], c[4]) for c in CONFIGS], [1.2, 2.2, 4.5, 3, 1.4], center_cols=(0, 4))
    w.para("Ablation thực hiện trên B4 bằng cách bỏ lần lượt khối tranh luận, khối kiểm chứng và sửa, khối thứ bậc luật "
           "và cổng quyết định.")
    w.h2("Thiết kế khung đề xuất B4")
    w.caption(2, "Sáu khối của khung đề xuất")
    w.table(["Khối", "Chức năng"], [(f"{i}. {n}", d) for i, (n, d) in enumerate(B4_BLOCKS, 1)], [2.3, 9.7])
    w.h2("Bộ dữ liệu kiểm thử hướng căn cứ")
    w.bullet("khoảng 100 tình huống, 25 tình huống mỗi luật; mỗi luật chia 4 nhóm một bước / nhiều bước / "
             "xung đột luật / thiếu căn cứ theo tỉ lệ 30/30/20/20.", "Quy mô: ")
    w.bullet("câu hỏi đã có người gán nhãn từ ALQAC và Zalo (viết lại thành tình huống có ngày); danh sách cặp quy "
             "định xung đột do SV tự lập cho nhóm xung đột; xoá dữ kiện quyết định để tạo ca thiếu căn cứ.", "Nguồn: ")
    w.bullet("LLM soạn nháp, SV đối chiếu từng case với văn bản gốc; một người học Luật kiểm độc lập mẫu 20–30 case; "
             "báo cáo tỉ lệ đồng ý.", "Kiểm định: ")
    w.bullet("20 case dev dùng để chỉnh prompt, k và ngưỡng τ; khoảng 80 case khoá chỉ chạy một lần khi ra kết quả "
             "cuối; tập khoá được đóng băng bằng mã băm, mọi sửa nhãn sau khi đóng băng phải ghi nhật ký.", "Chia tập: ")
    w.h2("Hệ thống đánh giá 4 tầng và nguyên tắc so sánh công bằng")
    w.caption(2, "Các tầng chỉ số đánh giá")
    w.table(["Tầng", "Chỉ số", "Cách tính"], [
        ("1. Truy xuất", "Recall@k, Precision@k", "Code, theo (luật, Điều), trên mọi case"),
        ("2. Trích dẫn và căn cứ", "Citation Precision/Recall, F_claim",
         "Code cho trích dẫn; LLM-NLI cho từng mệnh đề, có kiểm câu trích bằng chứng"),
        ("3. Suy luận", "Reasoning accuracy", "Giám khảo LLM so với kết luận chuẩn và toàn văn Điều căn cứ"),
        ("4. Từ chối", "Coverage, Selective accuracy, FAR, FRR", "Code; kèm đường cong độ phủ – độ chính xác theo τ"),
    ], [2.6, 3.6, 5.8])
    w.bullet("mọi cấu hình đi qua cùng một bộ trích xuất trích dẫn và bộ chấm; không cấu hình nào được lọc trích dẫn "
             "trước khi chấm; prompt không chứa nội dung của bất kỳ case nào.", "Công bằng: ")
    w.bullet("giám khảo dùng mô hình khác họ (DeepSeek V4.1 Flash), không biết cấu hình nào sinh câu trả lời; "
             "SV chấm tay 50 cặp mệnh đề – Điều và 30 câu trả lời để đo độ khớp với giám khảo.", "Giám khảo: ")
    w.bullet("E1 bịa trích dẫn, E2 dẫn sai điều khoản, E3 trích đúng nhưng suy luận sai, E4 sai xung đột luật, "
             "E5 không từ chối khi thiếu dữ kiện.", "Phân loại lỗi: ")


def chapter3(w):
    w.h1("TIẾN ĐỘ THỰC HIỆN VÀ KẾT QUẢ ĐẠT ĐƯỢC ĐẾN GIỮA KỲ")
    w.para(f"Tính đến ngày {REPORT_DATE}, đề tài đã hoàn thành giai đoạn thiết kế nghiên cứu, bản thử nghiệm khả thi, "
           "hạ tầng dữ liệu và nền tảng thực nghiệm chính thức (các cấu hình B0, B1, B1+ và bộ chấm). Bộ dữ liệu kiểm "
           "thử chính thức và các cấu hình B2, B3, B4 là phần việc của giai đoạn tiếp theo.")
    w.h2("Đề cương và tổng quan tài liệu")
    w.bullet("hoàn thiện đề cương 12 mục, hệ thống hoá MRQ, RQ1–RQ4 và giả thuyết H1–H4.", "Đề cương: ")
    w.bullet("đọc và phân tích cơ chế, điểm mạnh, điểm nghẽn khi áp dụng cho luật Việt Nam của 8 công trình nền tảng: "
             "Self-RAG, CRAG, CRITIC, Multi-Agent Debate, LegalBench, LegalBench-RAG, ALCE, RAGAS.", "Tổng quan: ")
    w.bullet("GVHD góp ý ngày 23/08/2026: chạy từng baseline (Self-RAG, CRAG, CRITIC, Multi-Agent) và trình bày lại "
             "phương pháp của các bài báo. Đề tài đáp ứng bằng ma trận 6 cấu hình (bổ sung B1+ mô phỏng Self-RAG/CRAG) "
             "và kế hoạch viết Chương 2 trình bày phương pháp từng bài.", "Góp ý của GVHD: ")
    w.bullet("phát hiện công trình mới tại NLLP 2026 (arXiv:2609.27376) về kiểm chứng câu trả lời cho luật lao động "
             "Việt Nam; đề cương đã được cập nhật để trích dẫn và nêu rõ điểm khác biệt.", "Cập nhật khoảng trống: ")
    w.h2("Bản thử nghiệm khả thi (PoC) và bài học")
    w.para("Bản demo legal_reasoning_benchmark cài 5 cấu hình B0–B4 trên Gemini 3.1 Flash-Lite, chạy trên 20 tình "
           "huống pilot do AI sinh, có bộ thẩm định viên neo văn bản luật (Grounded Legal Judge). Kết quả lượt chạy thứ 3:")
    w.caption(3, "Kết quả bản demo trên 20 tình huống pilot (lượt chạy thứ 3)")
    w.table(["Cấu hình", "Citation P", "Citation R", "Coverage", "FAR", "Soundness"],
            POC, [3.4, 1.7, 1.7, 1.6, 1.3, 1.8], center_cols=(1, 2, 3, 4, 5))
    w.para("Demo cho thấy quy trình khả thi và cho hai quan sát quan trọng: Naive RAG đạt độ đúng suy luận rất sát B4, "
           "và chỉ B4 biết từ chối khi thiếu căn cứ. Tuy nhiên kết quả demo chưa dùng được làm kết luận khoa học vì:")
    w.bullet("B4 được lọc trích dẫn theo danh sách trắng trước khi chấm, các cấu hình khác thì không.")
    w.bullet("Prompt của cổng quyết định nhắc gần nguyên văn các ca thiếu căn cứ trong bộ test.")
    w.bullet("Kiểm trích dẫn chỉ theo số Điều, chưa phân biệt văn bản luật; 20 tình huống do AI sinh và đã dùng để chỉnh prompt.")
    w.para("Các hạn chế này là cơ sở cho thiết kế chính thức ở Chương 2: chấm chung một bộ, tách tập dev/khoá, kiểm "
           "trích dẫn theo cặp (luật, Điều) và bộ test có nguồn gốc truy vết được.")
    w.h2("Hạ tầng dữ liệu và truy xuất")
    w.para("Kho 4 luật (1.451 Điều, 4.167 đoạn cấp Khoản) và bộ truy xuất đa tầng được kế thừa từ Dự án Công nghệ "
           "Thông tin, đã đo trên 146 câu hỏi kiểm thử:")
    w.caption(3, "Chất lượng truy xuất của hạ tầng kế thừa (146 câu, phân đoạn Khoản kèm tiêu đề)")
    w.table(["Phương pháp", "Hit@5", "MRR@10", "DRM@5", "Độ trễ"], RETRIEVAL, [3.5, 1.8, 1.8, 1.8, 2],
            center_cols=(1, 2, 3, 4))
    w.h2("Nền tảng thực nghiệm chính thức (vn-legal-verify)")
    w.para("Kế hoạch triển khai 1 gồm 12 hạng mục đã hoàn thành theo quy trình kiểm thử trước (TDD), mỗi hạng mục "
           "được rà soát độc lập trước khi chuyển sang hạng mục kế tiếp; toàn bộ 148 bài kiểm thử tự động đều đạt.")
    w.caption(3, "Các thành phần đã hoàn thành")
    w.table(["Thành phần", "Chức năng"], MODULES, [4, 8])
    w.para("Việc còn lại của kế hoạch 1: chạy thử đầu-cuối với API thật (Gemini và DeepSeek) trên 3 case mẫu để xác "
           "nhận định dạng trích dẫn của mô hình và phiên bản thật của giám khảo.")
    w.h2("Nguồn câu gốc cho bộ dữ liệu kiểm thử")
    w.caption(3, "Câu gốc đã có người gán nhãn điều luật, sau khi lọc theo phạm vi 4 luật")
    w.table(["Văn bản", "Số câu", "Nguồn"], SEEDS, [4.5, 1.5, 6], center_cols=(1,))
    w.para("Các câu ALQAC/Zalo chỉ gắn một Điều và ở dạng hỏi kiến thức hoặc Đúng/Sai nên sẽ được viết lại thành tình "
           "huống ngắn có ngày xảy ra; Luật Thương mại và nhóm xung đột, thiếu căn cứ phải tự soạn.")


def chapter4(w):
    w.h1("ĐÁNH GIÁ TIẾN ĐỘ SO VỚI KẾ HOẠCH CỦA KHOA")
    w.h2("Đối chiếu với các mốc của Khoa")
    w.caption(4, "Kế hoạch của Khoa và tình trạng thực hiện")
    w.table(["Thời gian", "Mốc của Khoa", "Tình trạng"], [
        ("05/07 – 21/07/2026", "Đăng ký nhóm và hướng đề tài trên ELIT", "Hoàn thành"),
        ("23/07 – 04/08/2026", "Thống nhất tên đề tài với GVHD; Trưởng BM, Trưởng khoa phê duyệt", "Hoàn thành"),
        ("06/08/2026 – 23/01/2027", "SV thực hiện đề tài (165 ngày)", "Đang thực hiện: 11/25 tuần (44% thời gian)"),
        ("16/09 – 30/09/2026", "Báo cáo tiến độ giữa kỳ (sau 6 tuần)", "Thực hiện bằng báo cáo này"),
        ("13/01 – 23/01/2027", "Nộp báo cáo cuối kỳ (Turnitin, hệ thống KLTN, ELIT; 03 cuốn in)", "Kế hoạch: bản thảo đầy đủ trước 13/01"),
        ("18/01 – 22/01/2027", "GVHD xác nhận ra hội đồng", "Kế hoạch: gửi bản hoàn chỉnh trước 15/01"),
        ("15/02 – 20/02/2027", "Gặp và báo cáo GV phản biện", "Chưa đến hạn"),
        ("01/03 – 06/03/2027", "Hội đồng bảo vệ KLTN", "Chưa đến hạn"),
    ], [3.2, 5.6, 3.2])
    w.h2("Đối chiếu với kế hoạch trong đề cương")
    w.caption(4, "Các cột mốc của đề cương")
    w.table(["Mốc", "Nội dung theo đề cương", "Tình trạng"], [
        ("08–09/2026", "M1 thiết kế nghiên cứu; M2 kho văn bản và benchmark v0, PoC đầu-cuối",
         "Hoàn thành: đề cương, tổng quan, PoC 5 cấu hình trên 20 tình huống"),
        ("10/2026", "M3 kho tri thức, định tuyến, động cơ tranh luận, baseline B0–B2",
         "Phần lớn: kho luật, truy xuất, B0/B1/B1+, bộ chấm 4 tầng xong; định tuyến và B2 dời sang tháng 12"),
        ("11/2026", "M4 tác nhân kiểm chứng, cổng quyết định, B4; đóng băng benchmark",
         "Điều chỉnh: tháng 11 tập trung bộ test 100 case, đóng băng trước 30/11"),
        ("12/2026", "M5–M6 thực nghiệm chính, ablation, phân tích lỗi",
         "Điều chỉnh: thêm cài đặt B2, B3, B4 trước khi chạy thực nghiệm"),
        ("01/2027", "M7 hoàn thiện báo cáo, nộp trước 23/01/2027", "Giữ nguyên"),
    ], [1.8, 5, 5.2])
    w.h2("Tự đánh giá")
    w.bullet("thiết kế nghiên cứu, hạ tầng dữ liệu, truy xuất và bộ chấm hoàn thành sớm hơn dự kiến nhờ kế thừa Dự án "
             "Công nghệ Thông tin.", "Đúng hoặc vượt tiến độ: ")
    w.bullet("bộ dữ liệu kiểm thử chính thức mới có 418 câu gốc, chưa soạn case nào; các cấu hình B2, B3, B4 chưa bắt "
             "đầu. Phần lõi đề xuất chậm khoảng một tháng so với đề cương.", "Chậm tiến độ: ")
    w.bullet("dời B2–B4 sang tháng 12 để tháng 11 dồn sức cho bộ test (việc ít phụ thuộc mã nguồn, làm song song được "
             "với Dự án Công nghệ Thông tin kết thúc 21/11); mốc nộp 23/01/2027 không đổi.", "Điều chỉnh: ")


def chapter5(w):
    w.h1("KẾ HOẠCH CHI TIẾT TỪ NAY ĐẾN KHI KẾT THÚC ĐỀ TÀI")
    w.para("Kế hoạch chia thành ba giai đoạn: bộ dữ liệu kiểm thử và nền tảng (22/10 – 30/11), khung đề xuất và thực "
           "nghiệm chính (01/12 – 31/12), viết và nộp báo cáo (01/01 – 23/01/2027).")
    w.caption(5, "Kế hoạch theo tuần")
    rows = []
    for n, plan, *_ in WEEKS[11:]:
        s, e = week_range(n)
        rows.append((str(n), f"{s:%d/%m} – {e:%d/%m}", plan))
    w.table(["Tuần", "Thời gian", "Công việc"], rows, [1, 2.4, 8.6], center_cols=(0, 1))
    w.para("Sau khi nộp: " + "; ".join(f"{a}: {b[0].lower()}{b[1:]}" for a, b in AFTER) + ".")


def chapter6(w):
    w.h1("KHÓ KHĂN, RỦI RO VÀ GIẢI PHÁP KHẮC PHỤC")
    w.caption(6, "Rủi ro và giải pháp")
    w.table(["Khó khăn / rủi ro", "Giải pháp"], RISKS, [4.2, 7.8])


def signature(w):
    p = w.para("TP. Hồ Chí Minh, ngày ..... tháng ..... năm 2026", align=WD_ALIGN_PARAGRAPH.RIGHT, italic=True)
    p.paragraph_format.space_before = Pt(12)
    p.paragraph_format.keep_with_next = True
    t = w.doc.add_table(rows=1, cols=2)
    t.alignment = WD_TABLE_ALIGNMENT.CENTER
    left, right = t.rows[0].cells
    for c, lines in ((left, ["GIẢNG VIÊN HƯỚNG DẪN", "(Ký và ghi rõ họ tên)", "", "", "", ADVISOR]),
                     (right, ["SINH VIÊN THỰC HIỆN",
                              "(Ký và ghi rõ họ tên)", "", "", STUDENT])):
        c.text = ""
        for i, line in enumerate(lines):
            p = c.paragraphs[0] if i == 0 else c.add_paragraph()
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            p.paragraph_format.space_after = Pt(0)
            r = p.add_run(line)
            r.bold = line.isupper() or line in (ADVISOR, STUDENT)
            r.italic = line.startswith("(")
            r.font.size = Pt(13)


def build(template, out):
    doc = Document(template)
    strip_placeholders(doc)
    fix_cover(doc)
    w = Writer(doc)
    for ch in (chapter1, chapter2, chapter3, chapter4, chapter5, chapter6):
        ch(w)
    signature(w)
    # sectPr phải là phần tử cuối của body
    body = doc.element.body
    sect = body.find(qn("w:sectPr"))
    body.remove(sect)
    body.append(sect)
    doc.save(out)


if __name__ == "__main__":
    build(sys.argv[1], sys.argv[2])
