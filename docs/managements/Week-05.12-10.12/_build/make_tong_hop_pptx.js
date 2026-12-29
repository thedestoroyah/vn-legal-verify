// Sinh slide báo cáo TỔNG HỢP tiến độ KLTN đến 11/12/2026, cùng phong cách deck giữa kỳ (Mid_Term/_build/make_pptx.js).
// Chạy: NODE_PATH=<thư mục node_modules có pptxgenjs@3.12.0> node make_week_pptx.js <out.pptx>
const path = require("path");
const pptxgen = require("pptxgenjs");

const OUT = process.argv[2] || "out.pptx";
const LOGO = path.join(__dirname, "../../Mid_Term/_build/logos.png");
const C = { navy: "2C5EAD", blue: "1591DC", sky: "C4E2F5", pale: "EAF4FC", ink: "1F2937", gray: "6B7280",
            green: "16A34A", greenBg: "DCFCE7", amber: "B45309", amberBg: "FEF3C7", red: "DC2626", redBg: "FEE2E2", white: "FFFFFF" };
const FONT = "Arial";
const FOOT = "KLTN 2026–2027 | Báo cáo tổng hợp tiến độ KLTN đến 11/12/2026";

const pres = new pptxgen();
pres.layout = "LAYOUT_WIDE";
pres.author = "Phạm Huỳnh Quốc Đạt";
pres.title = "Báo cáo tổng hợp tiến độ KLTN đến 11/12/2026";
pres.theme = { headFontFace: FONT, bodyFontFace: FONT };

pres.defineSlideMaster({
  title: "CONTENT",
  background: { color: C.white },
  objects: [
    { image: { path: LOGO, x: 10.5, y: 0.18, w: 2.68, h: 1.08 } },
    { text: { text: FOOT, options: { x: 0.25, y: 7.05, w: 8, h: 0.3, fontFace: FONT, fontSize: 10.5, color: C.blue } } },
    { rect: { x: 12.45, y: 7.0, w: 0.6, h: 0.32, fill: { color: C.sky }, rectRadius: 0.16 } },
  ],
  slideNumber: { x: 12.45, y: 7.0, w: 0.6, h: 0.32, fontFace: FONT, fontSize: 11, color: C.navy, bold: true, align: "center" },
});

// ---------- Thành phần dùng chung (giống deck giữa kỳ) ----------
function contentSlide(title, subtitle) {
  const s = pres.addSlide({ masterName: "CONTENT" });
  s.addText(title.toUpperCase(), { x: 0.6, y: 0.32, w: 9.7, h: 0.6, fontFace: FONT, fontSize: 27, bold: true, color: C.navy, margin: 0, isTextBox: true });
  s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x: 0.62, y: 0.98, w: 0.08, h: 0.36, fill: { color: C.navy }, line: { color: C.navy }, rectRadius: 0.04 });
  s.addText(subtitle, { x: 0.8, y: 0.98, w: 9.5, h: 0.36, fontFace: FONT, fontSize: 14, color: C.blue, margin: 0, valign: "middle", isTextBox: true });
  return s;
}

function card(s, x, y, w, h, opts = {}) {
  s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x, y, w, h, rectRadius: 0.1,
    fill: { color: opts.fill || C.pale }, line: { color: opts.line || C.blue, width: opts.lineW ?? 1, dashType: opts.dash || "solid" } });
}

function text(s, t, x, y, w, h, o = {}) {
  s.addText(t, { x, y, w, h, fontFace: FONT, fontSize: o.size || 14, color: o.color || C.ink, bold: !!o.bold,
    italic: !!o.italic, align: o.align || "left", valign: o.valign || "top", margin: o.margin ?? 0.08,
    paraSpaceAfter: o.after ?? 0, isTextBox: true, fit: "none" });
}

function bullets(items, size = 14, color = C.ink) {
  return items.map((it, i) => {
    const runs = Array.isArray(it) ? it : [{ text: it }];
    return runs.map((r, j) => ({ text: r.text, options: { bullet: j === 0 ? { indent: 14 } : undefined, bold: !!r.bold,
      color: r.color || color, fontSize: size, breakLine: j === runs.length - 1 && i < items.length - 1, paraSpaceAfter: 6 } }));
  }).flat();
}

function numberBadge(s, n, x, y, d = 0.48, fill = C.navy) {
  s.addShape(pres.shapes.OVAL, { x, y, w: d, h: d, fill: { color: fill }, line: { color: fill } });
  s.addText(String(n), { x, y, w: d, h: d, fontFace: FONT, fontSize: 16, bold: true, color: C.white, align: "center", valign: "middle", margin: 0, isTextBox: true });
}

function arrow(s, x1, y1, x2, y2, color = C.blue) {
  s.addShape(pres.shapes.LINE, { x: Math.min(x1, x2), y: Math.min(y1, y2), w: Math.abs(x2 - x1) || 0.001, h: Math.abs(y2 - y1) || 0.001,
    flipH: x2 < x1, flipV: y2 < y1, line: { color, width: 2, endArrowType: "triangle" } });
}

function chip(s, t, x, y, w, fill = C.sky, color = C.navy, h = 0.34, size = 12) {
  s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x, y, w, h, rectRadius: h / 2, fill: { color: fill }, line: { color: fill } });
  s.addText(t, { x, y, w, h, fontFace: FONT, fontSize: size, bold: true, color, align: "center", valign: "middle", margin: 0, isTextBox: true });
}

const STATUS = { ok: [C.green, C.greenBg], part: [C.amber, C.amberBg], adj: [C.blue, C.pale], bad: [C.red, C.redBg] };
const st = (t, kind) => ({ text: t, options: { bold: true, color: STATUS[kind][0], fill: { color: STATUS[kind][1] } } });





const FIG = path.join(__dirname, "../../../thesis/figures");
const tblOpts = (o) => Object.assign({ fontFace: FONT, color: C.ink, border: { type: "solid", color: "BFDBFE", pt: 0.75 }, valign: "middle", margin: 0.05 }, o);
const th = (t, align = "center") => ({ text: t, options: { bold: true, color: C.white, fill: { color: C.navy }, align } });

// ---------- 1. Bìa ----------
{
  const s = pres.addSlide();
  s.background = { color: C.white };
  s.addShape(pres.shapes.RECTANGLE, { x: 8.6, y: 0, w: 4.73, h: 2.6, fill: { color: C.sky }, line: { color: C.sky } });
  s.addShape(pres.shapes.OVAL, { x: -1.0, y: 5.6, w: 3.0, h: 3.0, fill: { color: C.sky }, line: { color: C.sky } });
  s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x: 0.55, y: 0.55, w: 12.2, h: 6.3, rectRadius: 0.2, fill: { type: "none" }, line: { color: C.blue, width: 1 } });
  s.addImage({ path: LOGO, x: 4.0, y: 0.75, w: 2.68, h: 1.08 });
  text(s, "KHUNG TỰ KIỂM CHỨNG ĐA TÁC NHÂN NHẰM GIẢM THIỂU HALLUCINATION CỦA LLM TRONG SUY LUẬN VĂN BẢN QUY PHẠM PHÁP LUẬT VIỆT NAM",
    0.9, 1.95, 7.6, 1.6, { size: 24, bold: true, color: C.ink, valign: "middle" });
  text(s, "A Multi-Agent Self-Verification Framework for Mitigating LLM Hallucination in Vietnamese Statutory Legal Reasoning",
    0.9, 3.55, 7.6, 0.6, { size: 13, color: C.blue, italic: true });
  chip(s, "Tuần 19/25 · 06/08 – 11/12/2026", 0.95, 4.3, 3.6, C.navy, C.white, 0.36, 12);
  s.addText([
    { text: "BÁO CÁO TỔNG HỢP TIẾN ĐỘ — KHOÁ LUẬN TỐT NGHIỆP", options: { bold: true, color: C.navy, breakLine: true } },
    { text: "Trường Đại học Tôn Đức Thắng", options: { bold: true, color: C.navy } }, { text: " | Khoa Công nghệ Thông tin", options: { breakLine: true } },
    { text: "Sinh viên thực hiện: ", options: { bold: true, color: C.navy } }, { text: "52300098 – Phạm Huỳnh Quốc Đạt", options: { breakLine: true } },
    { text: "Giảng viên hướng dẫn: ", options: { bold: true, color: C.navy } }, { text: "PGS.TS. Lê Anh Cường" },
  ], { x: 0.95, y: 4.95, w: 7.4, h: 1.5, fontFace: FONT, fontSize: 13, color: C.ink, paraSpaceAfter: 4, margin: 0, isTextBox: true });
  const layers = [["Khung B4 đã cài đặt", "6 khối + 4 biến thể ablation"], ["Bộ test 150 case", "người học Luật kiểm, đã đóng băng"], ["Tập kiểm thử cuối đã chạy", "10 cấu hình × 122 case; chờ chấm"]];
  layers.forEach(([h, d], i) => {
    const x = 8.75 + i * 0.3, y = 3.0 + i * 1.05;
    s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x, y, w: 3.35, h: 0.9, rectRadius: 0.1, fill: { color: i === 2 ? C.navy : C.white },
      line: { color: C.blue, width: 1.25 }, shadow: { type: "outer", color: "9CA3AF", blur: 4, offset: 2, angle: 90, opacity: 0.35 } });
    text(s, h, x + 0.15, y + 0.08, 3.1, 0.38, { size: 13.5, bold: true, color: i === 2 ? C.white : C.navy });
    text(s, d, x + 0.15, y + 0.45, 3.1, 0.35, { size: 11, color: i === 2 ? C.sky : C.gray });
  });
  s.addNotes("Kính chào Thầy. Em là Phạm Huỳnh Quốc Đạt, MSSV 52300098. Hôm nay em xin báo cáo tổng hợp toàn bộ tiến độ khoá luận từ ngày bắt đầu 06/08 đến nay, tức tuần 19 trên 25. Em trình bày theo thứ tự: bài toán và giả thuyết, phương pháp, bộ dữ liệu và bộ chấm, quá trình làm, kết quả trên tập dev, kết quả sơ bộ trên tập kiểm thử cuối vừa chạy xong, tình hình viết khoá luận, đối chiếu kế hoạch và việc còn lại.");
}

// ---------- 2. Bài toán và giả thuyết ----------
{
  const s = contentSlide("Bài toán và giả thuyết", "RAG đưa đúng căn cứ chưa đủ bảo đảm suy luận đúng: lỗi nằm ở bước áp dụng và ở chỗ không biết từ chối");
  card(s, 0.6, 1.6, 12.05, 1.45, { fill: C.pale });
  text(s, "Câu hỏi nghiên cứu chính", 0.8, 1.66, 11.6, 0.38, { size: 14.5, bold: true, color: C.navy });
  text(s, "Với suy luận văn bản quy phạm pháp luật Việt Nam, cung cấp đúng căn cứ qua RAG có bảo đảm chuỗi suy luận đúng không, và khung tự kiểm chứng đa tác nhân kết hợp kiểm tra thứ bậc quy tắc có phát hiện, giảm được các lỗi mà RAG truyền thống bỏ sót không?",
    0.8, 2.04, 11.6, 0.95, { size: 13.5 });
  const head = ["Giả thuyết", "Nội dung", "So sánh chính"].map(t => th(t));
  const rows = [
    ["H1", "Tranh luận đa tác nhân cải thiện chất lượng suy luận so với RAG một tác nhân, nhất là ca nhiều bước", "B2 so với B1"],
    ["H2", "Kiểm chứng độc lập trên kho luật có cấu trúc giảm mệnh đề không căn cứ và lỗi trích dẫn so với tự phản chiếu", "B3 so với B1+"],
    ["H3", "Kiểm tra thứ bậc quy tắc cải thiện độ chính xác ở ca đan xen luật chung – luật chuyên ngành", "B4 so với bỏ ④, ca xung đột"],
    ["H4", "Cổng quyết định giảm trả lời sai ở ca thiếu căn cứ mà không giảm nghiêm trọng độ phủ", "B4 so với bỏ ⑥, ca thiếu căn cứ"],
  ].map(r => r.map((t, j) => ({ text: t, options: { bold: j === 0, align: j === 0 ? "center" : "left" } })));
  s.addTable([head, ...rows], tblOpts({ x: 0.6, y: 3.3, w: 12.05, colW: [1.2, 7.55, 3.3], fontSize: 12.5, rowH: [0.4, 0.62, 0.62, 0.62, 0.62] }));
  text(s, "Phép thử chính của mỗi giả thuyết đã được đăng ký trước khi chạy tập kiểm thử cuối (Kế hoạch 3), không đổi theo kết quả.",
    0.6, 6.35, 12.05, 0.5, { size: 12.5, italic: true, color: C.gray });
  s.addNotes("Bài toán: khi đưa đúng điều luật vào prompt, mô hình vẫn có thể suy luận sai, nhất là khi luật chung và luật chuyên ngành xung đột, và nó hiếm khi biết từ chối khi thiếu dữ kiện. Câu hỏi chính của đề tài là liệu khung tự kiểm chứng đa tác nhân kèm kiểm tra thứ bậc quy tắc có phát hiện và giảm các lỗi mà RAG truyền thống bỏ sót. Có bốn giả thuyết: H1 về tranh luận, H2 về kiểm chứng độc lập, H3 về kiểm tra thứ bậc luật, H4 về cổng quyết định. Mỗi giả thuyết có một phép thử chính đã được chốt và duyệt trước khi chạy tập kiểm thử cuối, để không chọn phép thử theo kết quả.");
}

// ---------- 3. Sáu cấu hình ----------
{
  const s = contentSlide("Phương pháp: 6 cấu hình, 4 ablation", "Cùng model gemini-3.1-flash-lite, cùng kho luật, cùng bộ chấm; chỉ khác cách tự kiểm chứng");
  const head = ["", "Cấu hình", "Cách làm", "Mô phỏng"].map(t => th(t, "left"));
  const rows = [
    ["B0", "Trả lời trực tiếp", "Không truy xuất, một lượt", "Đối chứng gốc"],
    ["B1", "RAG truyền thống", "Truy xuất lai, sinh một lượt", "RAG cơ bản"],
    ["B1+", "Tự phản tỉnh", "Tự chấm độ liên quan, độ hỗ trợ rồi tự sửa", "Self-RAG, CRAG"],
    ["B2", "Tranh luận đa tác nhân", "3 tác nhân × 2 vòng, chưa có tầng kiểm chứng", "Multi-Agent Debate"],
    ["B3", "Kiểm chứng bằng công cụ", "Một tác nhân, tra kho luật, sửa", "CRITIC"],
    ["B4", "Khung đề xuất", "Tranh luận + kiểm chứng 2 tầng + thứ bậc luật + sửa + cổng từ chối", "Đóng góp của đề tài"],
  ].map((r, i) => r.map((t, j) => ({ text: t, options: { bold: j === 0 || i === 5, color: i === 5 ? C.navy : C.ink, fill: i === 5 ? { color: C.greenBg } : undefined } })));
  s.addTable([head, ...rows], tblOpts({ x: 0.6, y: 1.6, w: 12.05, colW: [0.8, 2.9, 5.55, 2.8], fontSize: 12.5, rowH: 0.5 }));
  card(s, 0.6, 5.3, 12.05, 1.5, { fill: C.pale });
  text(s, "Ablation: tắt đúng một khối của B4", 0.8, 5.36, 11.6, 0.38, { size: 14, bold: true, color: C.navy });
  const abl = [["Bỏ ②", "tranh luận"], ["Bỏ ③", "kiểm chứng"], ["Bỏ ④", "thứ bậc luật"], ["Bỏ ⑥", "cổng quyết định"]];
  abl.forEach(([a, b], i) => { chip(s, a + " " + b, 0.85 + i * 2.95, 5.85, 2.75, C.white, C.navy, 0.5, 13); });
  text(s, "Mỗi biến thể trả lời: khối đó có đóng góp bao nhiêu, và ứng với giả thuyết nào.", 0.8, 6.4, 11.6, 0.38, { size: 12, italic: true, color: C.gray });
  s.addNotes("Em so sánh sáu cấu hình trên cùng một model và cùng kho luật. B0 trả lời trực tiếp không có tham chiếu. B1 là RAG truyền thống. B1 cộng là tự phản tỉnh, mô phỏng Self-RAG và CRAG bằng prompt. B2 là tranh luận đa tác nhân. B3 là một tác nhân kiểm chứng bằng công cụ tra kho luật, mô phỏng CRITIC. B4 là khung đề xuất ghép tranh luận, kiểm chứng hai tầng, kiểm tra thứ bậc luật, vòng sửa và cổng từ chối. Ngoài ra em có bốn biến thể ablation, mỗi biến thể tắt đúng một khối của B4 để đo đóng góp của khối đó.");
}

// ---------- 4. Khung B4 ----------
{
  const s = contentSlide("Khung B4: sáu khối", "Mỗi khối tắt được độc lập; cổng quyết định chỉ trả lời khi đủ căn cứ");
  s.addImage({ path: path.join(FIG, "cu/hinh_4_2_luong_b4.png"), x: 0.6, y: 1.5, w: 5.1, h: 5.3 });
  const blocks = [
    ["①", "Đầu vào", "tách dữ kiện, loại quan hệ pháp luật, ngày xảy ra"],
    ["②", "Tranh luận", "tác nhân luật chung, luật chuyên ngành, phản biện; 2 vòng; tổng hợp bản nháp"],
    ["③", "Kiểm chứng 2 tầng", "mã Điều có thật và còn hiệu lực (code); mệnh đề có căn cứ (NLI, trích nguyên văn, code kiểm câu trích)"],
    ["④", "Thứ bậc luật", "luật chung và luật chuyên ngành, phát hiện xung đột bằng truy xuất, không dùng bảng viết tay"],
    ["⑤", "Vòng sửa", "gửi danh sách lỗi và toàn văn Điều để viết lại, tối đa 2 vòng"],
    ["⑥", "Cổng quyết định", "trả lời khi F_claim ≥ τ, hết xung đột, đủ dữ kiện; ngược lại từ chối kèm lý do. Đã chốt τ = 0"],
  ];
  blocks.forEach(([n, h, d], i) => {
    const y = 1.55 + i * 0.86;
    card(s, 6.0, y, 6.65, 0.76, { fill: i === 5 ? C.greenBg : C.white, line: i === 5 ? C.green : C.blue });
    numberBadge(s, n, 6.12, y + 0.14, 0.48, i === 5 ? C.green : C.navy);
    text(s, h, 6.75, y + 0.03, 5.8, 0.3, { size: 13, bold: true, color: C.navy });
    text(s, d, 6.75, y + 0.31, 5.85, 0.45, { size: 11 });
  });
  s.addNotes("Đây là luồng sáu khối của B4. Khối một tách dữ kiện, loại quan hệ pháp luật và ngày xảy ra. Khối hai là tranh luận ba tác nhân hai vòng, rồi tổng hợp thành bản nháp gồm các mệnh đề kèm điều luật. Khối ba kiểm chứng hai tầng: tầng code kiểm mã điều có tồn tại và còn hiệu lực, tầng mệnh đề dùng NLI bắt buộc trích nguyên văn câu bằng chứng và code kiểm câu trích có thật. Khối bốn kiểm tra thứ bậc luật. Khối năm sửa tối đa hai vòng. Khối sáu là cổng quyết định, quyết định trả lời hay từ chối an toàn. Ngưỡng tau em đã chốt bằng 0 sau khi đo trên tập dev.");
}

// ---------- 5. Bộ dữ liệu ----------
{
  const s = contentSlide("Bộ dữ liệu: 150 case, người học Luật kiểm", "Case chuyển từ câu hỏi gốc thành tình huống có ngày; chia dev để chỉnh, tập kiểm thử cuối đóng băng");
  const head = ["Luật", "Một bước", "Nhiều bước", "Xung đột", "Thiếu căn cứ", "Tổng"].map(t => th(t));
  const data = [["BLDS 2015", "9", "10", "—", "10", "29"], ["BLLĐ 2019", "7", "10", "14", "10", "41"], ["LDN 2020", "7", "10", "12", "10", "39"], ["LTM 2005", "7", "10", "14", "10", "41"], ["Tổng", "30", "40", "40", "40", "150"]];
  const rows = data.map((r, i) => r.map((t, j) => ({ text: t, options: { align: j ? "center" : "left", bold: j === 0 || i === 4, fill: i === 4 ? { color: C.pale } : undefined } })));
  s.addTable([head, ...rows], tblOpts({ x: 0.6, y: 1.6, w: 7.4, colW: [1.7, 1.1, 1.3, 1.1, 1.4, 0.8], fontSize: 12.5, rowH: 0.45 }));
  card(s, 0.6, 4.5, 3.55, 2.25, { fill: C.pale });
  text(s, "28 case dev", 0.75, 4.56, 3.3, 0.4, { size: 15, bold: true, color: C.navy });
  text(s, "Dùng để chỉnh prompt, chọn ngưỡng τ, đo độ khớp giám khảo.", 0.75, 4.98, 3.3, 1.7, { size: 14 });
  card(s, 4.45, 4.5, 3.55, 2.25, { fill: C.greenBg, line: C.green });
  text(s, "122 case kiểm thử cuối", 4.6, 4.56, 3.3, 0.4, { size: 15, bold: true, color: C.green });
  text(s, "Đóng băng trước khi xem kết quả B2–B4 trên dev; chạy một lần: 24 một bước, 32 nhiều bước, 33 xung đột, 33 thiếu căn cứ.", 4.6, 4.98, 3.3, 1.7, { size: 13.5 });
  card(s, 8.25, 1.6, 4.4, 5.15, { fill: C.white, line: C.navy, lineW: 1.25 });
  text(s, "Kho luật và quy trình", 8.4, 1.66, 4.1, 0.4, { size: 15, bold: true, color: C.navy });
  s.addText(bullets([
    "Kho 5 văn bản, 1.693 Điều, 4.853 đoạn cấp Khoản (kế thừa DACNTT); truy xuất lai BM25 + BGE-M3 + rerank",
    "Soạn từ 418 câu gốc ALQAC/Zalo, đối chiếu văn bản gốc",
    "Người học Luật kiểm độc lập; tác giả duyệt cả 150 case",
    "Model được kiểm thử không tham gia soạn case",
    "Giới hạn: kho là bản gốc, chưa hợp nhất sửa đổi, không có Nghị định",
  ], 14), { x: 8.4, y: 2.1, w: 4.15, h: 4.6, fontFace: FONT, valign: "top", margin: 0.05, isTextBox: true });
  s.addNotes("Bộ test gồm 150 case trên bốn luật: Bộ luật Dân sự, Bộ luật Lao động, Luật Doanh nghiệp và Luật Thương mại, chia bốn nhóm: một bước, nhiều bước, xung đột luật và thiếu căn cứ. Em soạn từ các câu gốc ALQAC và Zalo, viết lại thành tình huống có ngày để kiểm tra hiệu lực, và đối chiếu văn bản gốc. Người học Luật kiểm độc lập, em duyệt cả 150 case. Em chia 28 case dev để chỉnh và 122 case kiểm thử cuối. Tập 122 case được đóng băng trước khi em xem kết quả B2 đến B4 trên dev, và chỉ chạy một lần. Giới hạn đã khoanh vùng: kho là bản gốc chưa hợp nhất các lần sửa đổi và không có Nghị định.");
}

// ---------- 6. Bộ chấm ----------
{
  const s = contentSlide("Bộ chấm bốn tầng và độ tin cậy", "Giám khảo là model khác (DeepSeek), không thấy nhãn vàng; đã đo độ khớp với người");
  const tiers = [
    ["1", "Truy xuất", "Recall@k, Precision@k của Điều lấy về", "code"],
    ["2", "Trích dẫn", "Precision, Recall; mã có bịa không (E1)", "code"],
    ["3", "Mệnh đề", "NLI từng mệnh đề: có căn cứ hay không; F_claim", "giám khảo"],
    ["4", "Lập luận", "Đúng hay sai so với kết luận chấp nhận được", "giám khảo"],
  ];
  tiers.forEach(([n, h, d, who], i) => {
    const y = 1.6 + i * 0.95;
    card(s, 0.6, y, 7.3, 0.82, { fill: who === "code" ? C.pale : C.amberBg, line: who === "code" ? C.blue : C.amber });
    numberBadge(s, n, 0.75, y + 0.17, 0.48, who === "code" ? C.navy : C.amber);
    text(s, h, 1.4, y + 0.04, 4.8, 0.36, { size: 14, bold: true, color: C.navy });
    text(s, d, 1.4, y + 0.4, 5.3, 0.4, { size: 12 });
    chip(s, who === "code" ? "tính bằng code" : "DeepSeek chấm", 6.1, y + 0.24, 1.65, who === "code" ? C.sky : C.amberBg, who === "code" ? C.navy : C.amber, 0.34, 11);
  });
  text(s, "Ngoài ra: coverage, FAR (trả lời ở ca thiếu căn cứ), FRR (từ chối ở ca trả lời được), nhãn lỗi E1–E5.", 0.6, 5.5, 7.3, 0.8, { size: 12.5, italic: true, color: C.gray });
  card(s, 8.2, 1.6, 4.45, 2.2, { fill: C.greenBg, line: C.green });
  text(s, "Độ khớp giám khảo – người", 8.35, 1.66, 4.2, 0.4, { size: 14, bold: true, color: C.green });
  text(s, "Mệnh đề: 50/50, κ = 1,00\nCâu trả lời: 26/30, κ = 0,64", 8.35, 2.1, 4.2, 1.6, { size: 15, bold: true, valign: "middle" });
  card(s, 8.2, 4.0, 4.45, 2.75, { fill: C.white, line: C.navy, lineW: 1.25 });
  text(s, "Hạn chế đã biết", 8.35, 4.06, 4.2, 0.4, { size: 14, bold: true, color: C.navy });
  s.addText(bullets([
    "4 câu lệch đều của B0: đúng Điều, sai Khoản; giám khảo khắt hơn người ở cấp Khoản",
    "Phương án chấm đã đăng ký; phân tích độ nhạy khi bỏ 9 case dễ tranh cãi",
  ], 12), { x: 8.35, y: 4.5, w: 4.2, h: 2.2, fontFace: FONT, valign: "top", margin: 0.05, isTextBox: true });
  s.addNotes("Bộ chấm có bốn tầng. Hai tầng đầu tính bằng code so với nhãn vàng: truy xuất và trích dẫn, gồm cả việc phát hiện mã điều luật bịa. Hai tầng sau dùng model giám khảo DeepSeek, khác model chính Gemini: tầng mệnh đề gán nhãn có căn cứ hay không, và tầng lập luận so với kết luận chấp nhận được. Giám khảo không thấy nhãn vàng. Em đã chấm tay 50 mệnh đề và 30 câu trả lời để đo độ khớp: mệnh đề khớp 50 trên 50, câu trả lời khớp 26 trên 30 với hệ số kappa 0,64. Bốn câu lệch đều của B0, do giám khảo khắt khe hơn em ở cấp Khoản. Em ghi vào giới hạn và sẽ có phân tích độ nhạy.");
}

// ---------- 7. Hành trình ----------
{
  const s = contentSlide("Hành trình từ 06/08 đến 11/12", "Năm giai đoạn; tập kiểm thử cuối chạy xong ở giai đoạn 5");
  const ph = [
    ["06/08 – 30/09", "Nền tảng", ["Chốt đề tài, đề cương MRQ, RQ1–4, H1–H4", "Đọc 8 bài nền; demo 5 cấu hình", "Báo cáo giữa kỳ"]],
    ["01/10 – 29/10", "Hạ tầng", ["Kho luật, truy xuất lai (Hit@5 0,904)", "Repo vn-legal-verify, bộ chấm 4 tầng", "Chạy thử API thật"]],
    ["29/10 – 11/11", "Bộ test", ["Soạn 150 case, người học Luật kiểm", "Chia 28 dev / 122, đóng băng", "Cài B2, B3, B4, 4 ablation"]],
    ["17/11", "Dev + chốt", ["dev-v3: B2, B4 đúng 24/28", "Chấm tay, chốt τ = 0", "Review mã; Kế hoạch 3"]],
    ["17/11 – 11/12", "Chạy và viết", ["Gemini bị chặn thanh toán đến 09/12", "Khoá luận 6 chương: nháp Ch.1–4", "09–11/12: chạy xong 10/10"]],
  ];
  const W = 2.3, G = 0.14;
  ph.forEach(([d, h, items], i) => {
    const x = 0.6 + i * (W + G);
    card(s, x, 1.6, W, 5.15, { fill: i === 4 ? C.greenBg : C.white, line: i === 4 ? C.green : C.blue });
    s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x, y: 1.6, w: W, h: 0.95, rectRadius: 0.1, fill: { color: i === 4 ? C.green : C.navy }, line: { color: i === 4 ? C.green : C.navy } });
    text(s, d, x + 0.1, 1.64, W - 0.2, 0.36, { size: 12.5, bold: true, color: C.white, align: "center" });
    text(s, h, x + 0.1, 2.0, W - 0.2, 0.5, { size: 16, bold: true, color: C.white, align: "center", valign: "middle" });
    s.addText(bullets(items, 14), { x: x + 0.08, y: 2.7, w: W - 0.16, h: 3.9, fontFace: FONT, valign: "top", margin: 0.05, isTextBox: true });
  });
  s.addNotes("Em tóm tắt quá trình làm thành năm giai đoạn. Từ 06/08 đến cuối tháng 9 là nền tảng: chốt đề tài, viết đề cương với các câu hỏi nghiên cứu và giả thuyết, đọc tài liệu nền, cài demo năm cấu hình và báo cáo giữa kỳ. Tháng 10 là hạ tầng: kho luật kế thừa từ DACNTT, bộ truy xuất lai, repo chính thức và bộ chấm bốn tầng. Cuối tháng 10 đến 11/11 là bộ test: soạn 150 case, người học Luật kiểm, chia dev và kiểm thử cuối rồi đóng băng, cài B2 đến B4 và bốn ablation. Ngày 17/11 em chạy dev-v3, chấm tay, chốt tau bằng 0, review mã và viết kế hoạch phân tích. Từ 17/11 đến nay là giai đoạn chạy và viết: thanh toán Gemini bị chặn đến 09/12, em dùng thời gian đó viết nháp khoá luận, và từ 09/12 chạy xong 10 cấu hình trên tập kiểm thử cuối.");
}

// ---------- 8. Kết quả dev ----------
{
  const s = contentSlide("Kết quả trên tập dev (dev-v3)", "28 case; dùng để chỉnh và chọn tham số, không phải kết luận của khoá luận");
  const head = ["Cấu hình", "Đúng /28", "Coverage", "FAR", "FRR", "Sel. Acc", "Lượt LLM"].map(t => th(t));
  const data = [
    ["B0", "11", "0,929", "0,714", "0,000", "0,346", "1"], ["B1", "16", "0,714", "0,429", "0,190", "0,600", "1"], ["B1+", "15", "0,607", "0,429", "0,333", "0,647", "3"],
    ["B2", "24", "0,857", "0,429", "0,000", "0,833", "10"], ["B3", "16", "0,714", "0,429", "0,190", "0,600", "1,9"], ["B4, τ = 0", "24", "0,679", "0,143", "0,143", "0,947", "13"],
  ];
  const best = (r, j) => (j === 1 && (r[0] === "B2" || r[0].startsWith("B4"))) || (j === 3 && r[0].startsWith("B4"));
  const rows = data.map(r => r.map((t, j) => {
    const o = { align: j ? "center" : "left", bold: j === 0 || best(r, j) };
    if (best(r, j)) { o.color = C.green; o.fill = { color: C.greenBg }; }
    return { text: t, options: o };
  }));
  s.addTable([head, ...rows], tblOpts({ x: 0.6, y: 1.6, w: 7.6, colW: [1.7, 1.1, 1.1, 0.9, 0.9, 1.0, 0.9], fontSize: 12.5, rowH: 0.45 }));
  card(s, 0.6, 5.05, 7.6, 1.7, { fill: C.white, line: C.navy, lineW: 1.25 });
  text(s, "Ba lần chạy dev, mỗi lần sau một lần sửa", 0.75, 5.1, 7.3, 0.36, { size: 13.5, bold: true, color: C.navy });
  s.addText(bullets([
    [{ text: "dev-v1 → v2: ", bold: true }, { text: "sửa lỗi mã trích dẫn có ngoặc vuông (kho chỉ nhận 4/34 mã); cài B2–B4" }],
    [{ text: "dev-v2 → v3: ", bold: true }, { text: "chỉnh prompt một đợt, thêm 8 case dev mới; chốt τ = 0" }],
  ], 12), { x: 0.75, y: 5.48, w: 7.3, h: 1.25, fontFace: FONT, valign: "top", margin: 0.05, isTextBox: true });
  card(s, 8.45, 1.6, 4.2, 5.15, { fill: C.white });
  text(s, "Nhận xét trung thực", 8.6, 1.66, 3.9, 0.4, { size: 15, bold: true, color: C.navy });
  s.addText(bullets([
    [{ text: "B2 và B4 dẫn đầu ", bold: true, color: C.green }, { text: "(24/28); B4 từ chối đúng 6/7, nhầm 3/21" }],
    [{ text: "B3 gần trùng B1: ", bold: true, color: C.red }, { text: "sửa 1/28 câu, câu đó vẫn sai" }],
    [{ text: "8 case dev mới ", bold: true }, { text: "(không dùng để chỉnh): B2 và B4 đều 8/8" }],
    [{ text: "Ngưỡng τ đảo chiều ", bold: true, color: C.amber }, { text: "so với dev-v2: mọi τ > 0 chỉ chặn thêm câu đúng, nên chốt τ = 0" }],
  ], 14), { x: 8.6, y: 2.1, w: 3.95, h: 4.6, fontFace: FONT, valign: "top", margin: 0.05, isTextBox: true });
  s.addNotes("Đây là kết quả dev-v3, lần chạy dev cuối cùng trên 28 case. B2 và B4 cùng đúng 24 trên 28. B4 từ chối đúng 6 trên 7 ca thiếu căn cứ nhưng từ chối nhầm 3 trên 21 ca trả lời được. B3 gần trùng B1, chỉ sửa được một câu và câu đó vẫn sai. Về quá trình: dev-v1 chạy B0 đến B1 cộng, rồi em phát hiện lỗi mã trích dẫn có ngoặc vuông khiến kho chỉ nhận 4 trên 34 mã, sửa lỗi này và cài B2 đến B4 ở dev-v2. Sau dev-v2 em chỉnh prompt đúng một đợt, thêm 8 case dev mới không dùng để chỉnh, rồi chạy dev-v3. Trên 8 case mới B2 và B4 đều đúng 8 trên 8, cho thấy không khớp quá mức. Đường cong ngưỡng tau đảo chiều so với dev-v2 nên em chốt tau bằng 0. Đây vẫn là số liệu dev, em không dùng làm kết luận.");
}

// ---------- 9. Ablation dev ----------
{
  const s = contentSlide("Ablation trên dev: khối nào đóng góp", "Bỏ từng khối của B4 trên 28 case dev (τ = 0)");
  const labels = ["B4 đầy đủ", "Bỏ ②", "Bỏ ③", "Bỏ ④", "Bỏ ⑥"];
  s.addChart(pres.charts.BAR, [{ name: "Đúng /28", labels, values: [24, 16, 23, 24, 23] }], {
    x: 0.6, y: 1.6, w: 7.0, h: 4.5, barDir: "col", chartColors: [C.navy], showValue: true, dataLabelFontSize: 13, dataLabelColor: C.ink, dataLabelFontFace: FONT,
    showLegend: false, catAxisLabelFontFace: FONT, valAxisLabelFontFace: FONT, catAxisLabelFontSize: 12, valAxisLabelFontSize: 10, valAxisMinVal: 0, valAxisMaxVal: 28,
    valGridLine: { color: "E5E7EB", size: 0.5 }, catGridLine: { style: "none" }, showTitle: true, title: "Số case đúng /28", titleFontSize: 13, titleColor: C.navy, titleFontFace: FONT,
  });
  card(s, 7.85, 1.6, 4.8, 2.5, { fill: C.greenBg, line: C.green });
  text(s, "Tranh luận ② là khối chính", 8.0, 1.66, 4.5, 0.4, { size: 14.5, bold: true, color: C.green });
  text(s, "Bỏ ② thì B4 rơi từ 24 xuống 16, đúng bằng B3: khối này tạo ra phần lớn chênh lệch so với B1.", 8.0, 2.08, 4.5, 1.9, { size: 15 });
  card(s, 7.85, 4.3, 4.8, 2.45, { fill: C.amberBg, line: C.amber });
  text(s, "③, ④, ⑥ gần như không đổi", 8.0, 4.36, 4.5, 0.4, { size: 14.5, bold: true, color: C.amber });
  text(s, "Mỗi khối chỉ đổi 0–1 case trên 28; ④ không đổi case nào. Với 7 ca xung đột, dev không đủ để đo H3. Cần tập kiểm thử cuối để kết luận.", 8.0, 4.78, 4.5, 1.9, { size: 14 });
  s.addNotes("Đây là ablation trên dev. Bỏ khối tranh luận thì B4 rơi từ 24 xuống 16, đúng bằng B3, nên tranh luận là khối đóng góp chính. Bỏ kiểm chứng hoặc bỏ cổng mỗi khối chỉ làm mất một case, còn bỏ thứ bậc luật không đổi case nào. Dev chỉ có 28 case và 7 ca xung đột nên chưa đủ để kết luận về giả thuyết H2 và H3. Đó là lý do cần tập kiểm thử cuối 122 case.");
}

// ---------- 10. Tập kiểm thử cuối: đã chạy ----------
{
  const s = contentSlide("Tập kiểm thử cuối: chạy xong 10/10", "122 case × 10 cấu hình = 1.220 câu, chạy từ 09/12 đến 11/12; chưa chấm bằng giám khảo");
  const stats = [["1.220", "câu đã chạy, không câu nào thiếu"], ["10/10", "cấu hình xong"], ["0", "dòng hỏng, 0 case trùng"], ["2/1.220", "câu bị bộ lọc của Gemini chặn (B0)"]];
  stats.forEach(([n, d], i) => {
    const x = 0.6 + i * 3.06;
    card(s, x, 1.65, 2.88, 1.45, { fill: i < 3 ? C.pale : C.amberBg, line: i < 3 ? C.blue : C.amber });
    text(s, n, x, 1.72, 2.88, 0.75, { size: 30, bold: true, color: i < 3 ? C.navy : C.amber, align: "center", valign: "middle", margin: 0 });
    text(s, d, x + 0.1, 2.48, 2.68, 0.55, { size: 12, align: "center", margin: 0 });
  });
  card(s, 0.6, 3.4, 6.9, 3.35, { fill: C.white });
  text(s, "Cách chạy bảo đảm độ tin cậy", 0.8, 3.46, 6.5, 0.4, { size: 15, bold: true, color: C.navy });
  s.addText(bullets([
    "Script kiểm tra trước mỗi lần chạy: cây mã sạch, tập khoá còn nguyên, model và giám khảo đúng phiên bản",
    "Mã thực nghiệm không đổi trong suốt lần chạy; tham số --tau 0 cho B4",
    "Các ablation dùng chung kết quả tranh luận với B4 ở mọi case (kiểm bằng code)",
    "Sao lưu kết quả và cache ra ngoài repo, đã so khớp từng file",
  ], 14), { x: 0.8, y: 3.9, w: 6.55, h: 2.8, fontFace: FONT, valign: "top", margin: 0.05, isTextBox: true });
  card(s, 7.75, 3.4, 4.9, 3.35, { fill: C.amberBg, line: C.amber });
  text(s, "Sự cố và cách xử lý", 7.95, 3.46, 4.5, 0.4, { size: 15, bold: true, color: C.amber });
  s.addText(bullets([
    [{ text: "Gemini quá tải (503) ", bold: true }, { text: "hai lần, tổng khoảng 10 giờ; lỗi phía Google, không mất dữ liệu" }],
    [{ text: "B0 hai câu bị chặn ", bold: true }, { text: "bởi bộ lọc chép nguyên văn khi không có văn bản tham chiếu; giữ nguyên, khai trong khoá luận" }],
  ], 14), { x: 7.95, y: 3.9, w: 4.55, h: 2.8, fontFace: FONT, valign: "top", margin: 0.05, isTextBox: true });
  s.addNotes("Tập kiểm thử cuối đã chạy xong cả 10 cấu hình trên 122 case, tổng 1.220 câu, từ chiều 09/12 đến rạng sáng 11/12. Không có dòng hỏng hay case trùng. Em bảo đảm độ tin cậy bằng script kiểm tra trước mỗi lần chạy, mã không đổi suốt lần chạy, các ablation dùng chung kết quả tranh luận với B4 và em đã sao lưu kết quả ra ngoài repo. Có hai sự cố: Gemini báo quá tải hai lần, tổng khoảng 10 giờ, đây là lỗi phía Google và không làm mất dữ liệu; và B0 có hai câu bị bộ lọc chép nguyên văn của Gemini chặn vì B0 không có văn bản tham chiếu nên đọc lại điều luật từ trí nhớ. Em giữ nguyên hai câu này và sẽ khai trong khoá luận, không sửa prompt riêng cho B0 vì như vậy là chỉnh theo kết quả.");
}

// ---------- 11. Kết quả sơ bộ tập kiểm thử cuối ----------
{
  const s = contentSlide("Kết quả sơ bộ: khả năng từ chối", "Tính từ nhãn của case, chưa cần giám khảo; chưa phải kết luận về H1–H4");
  const labels = ["B0", "B1", "B1+", "B2", "B3", "B4", "Bỏ ②", "Bỏ ③", "Bỏ ④", "Bỏ ⑥"];
  s.addChart(pres.charts.BAR, [
    { name: "Từ chối đúng /33 ca thiếu căn cứ", labels, values: [4, 11, 12, 15, 12, 24, 12, 24, 24, 16] },
    { name: "Từ chối nhầm /89 ca trả lời được", labels, values: [2, 9, 10, 2, 12, 10, 13, 18, 10, 3] },
  ], {
    x: 0.5, y: 1.55, w: 8.2, h: 4.75, barDir: "col", barGrouping: "clustered", chartColors: [C.navy, C.amber], showValue: true, dataLabelFontSize: 10, dataLabelColor: C.ink, dataLabelFontFace: FONT,
    showLegend: true, legendPos: "b", legendFontFace: FONT, legendFontSize: 11, catAxisLabelFontFace: FONT, valAxisLabelFontFace: FONT, catAxisLabelFontSize: 11, valAxisLabelFontSize: 10,
    valAxisMinVal: 0, valAxisMaxVal: 33, valGridLine: { color: "E5E7EB", size: 0.5 }, catGridLine: { style: "none" },
  });
  text(s, "FAR (trả lời nhầm ở ca thiếu căn cứ): B0 0,88; B1 0,67; B2 0,55; B4 0,27; bỏ ⑥ 0,52.", 0.6, 6.35, 8.1, 0.5, { size: 12, italic: true, color: C.gray });
  card(s, 8.95, 1.55, 3.7, 3.55, { fill: C.white, line: C.navy, lineW: 1.25 });
  text(s, "Đọc kết quả", 9.1, 1.6, 3.4, 0.38, { size: 14.5, bold: true, color: C.navy });
  s.addText(bullets([
    [{ text: "B4 từ chối đúng 24/33, ", bold: true, color: C.green }, { text: "gấp đôi B1 (11)" }],
    [{ text: "Bỏ ② ", bold: true }, { text: "về 12/33; bỏ ⑥ về 16/33" }],
    [{ text: "Bỏ ④ ", bold: true }, { text: "giống hệt B4 ở cả 122 case" }],
    [{ text: "Bỏ ③ ", bold: true }, { text: "giữ 24/33 nhưng nhầm 10 → 18" }],
  ], 14), { x: 9.1, y: 2.0, w: 3.4, h: 3.05, fontFace: FONT, valign: "top", margin: 0.05, isTextBox: true });
  card(s, 8.95, 5.3, 3.7, 1.5, { fill: C.amberBg, line: C.amber });
  text(s, "Chưa có", 9.1, 5.34, 3.4, 0.34, { size: 13.5, bold: true, color: C.amber });
  text(s, "Độ chính xác lập luận, trích dẫn, F_claim; kiểm định H1–H4. Cần chấm DeepSeek.", 9.1, 5.68, 3.4, 1.1, { size: 12.5 });
  s.addNotes("Đây là kết quả sơ bộ trên tập kiểm thử cuối, phần chỉ cần nhãn của case nên em tính được ngay, chưa cần giám khảo. Cột xanh là số ca thiếu căn cứ được từ chối đúng trên 33; cột cam là số ca trả lời được nhưng bị từ chối nhầm trên 89. B4 từ chối đúng 24 trên 33, gấp đôi B1 là 11. Khi bỏ tranh luận, kết quả về 12 trên 33, bằng B3. Khi bỏ cổng quyết định, từ chối đúng giảm còn 16 trên 33 và từ chối nhầm chỉ 3, nghĩa là cổng quyết định tạo ra phần lớn khả năng từ chối của B4. Bỏ thứ bậc luật cho kết quả từ chối giống hệt B4 ở cả 122 case, nhưng ảnh hưởng đến độ chính xác lập luận ở ca xung đột thì phải chờ chấm. Bỏ kiểm chứng giữ nguyên số từ chối đúng nhưng từ chối nhầm tăng từ 10 lên 18. Em nhấn mạnh đây mới là phần từ chối; độ chính xác lập luận, trích dẫn và kiểm định H1 đến H4 chỉ có sau khi chấm.");
}

// ---------- 12. Khoá luận ----------
{
  const s = contentSlide("Viết khoá luận", "Cấu trúc 6 chương như báo cáo DACNTT; khoảng 23.000 chữ nháp, Chương 1–4 đã có đủ nội dung");
  const chapters = [
    ["1", "Tổng quan đề tài", "~3.000 chữ", "ok"], ["2", "Tổng quan tài liệu", "~4.600 chữ; đã tra lại nguồn, thêm DOI", "ok"], ["3", "Cơ sở lý thuyết", "~3.400 chữ; có mục kiểm định thống kê", "ok"],
    ["4", "Phân tích và thiết kế khung", "~6.400 chữ, 4 bảng, hình 4.1–4.2", "ok"], ["5", "Thực nghiệm và đánh giá", "khung ~3.700 chữ; chờ điền kết quả tập kiểm thử cuối", "part"], ["6", "Kết luận", "chưa viết", "bad"],
  ];
  chapters.forEach(([n, h, d, kind], i) => {
    const col = i % 2, row = Math.floor(i / 2);
    const x = 0.6 + col * 3.95, y = 1.65 + row * 1.2;
    card(s, x, y, 3.75, 1.05, { fill: STATUS[kind][1], line: STATUS[kind][0] });
    numberBadge(s, n, x + 0.15, y + 0.28, 0.48, STATUS[kind][0]);
    text(s, h, x + 0.75, y + 0.06, 2.95, 0.4, { size: 13.5, bold: true, color: C.navy });
    text(s, d, x + 0.75, y + 0.46, 2.95, 0.55, { size: 11.5 });
  });
  card(s, 8.6, 1.65, 4.05, 2.1, { fill: C.pale });
  text(s, "Phần đầu và tài liệu", 8.75, 1.7, 3.8, 0.38, { size: 14, bold: true, color: C.navy });
  s.addText(bullets(["Cảm ơn, cam đoan, tóm tắt, abstract, danh mục (~2.000 chữ)", "Danh mục tài liệu theo APA"], 13.5), { x: 8.75, y: 2.1, w: 3.8, h: 1.6, fontFace: FONT, valign: "top", margin: 0.05, isTextBox: true });
  card(s, 8.6, 3.95, 4.05, 2.8, { fill: C.amberBg, line: C.amber });
  text(s, "Kiểm trùng với DACNTT", 8.75, 4.0, 3.8, 0.38, { size: 14, bold: true, color: C.amber });
  text(s, "DACNTT đã nộp Turnitin 27/11 nên khoá luận viết mới theo khung chương, không chép câu chữ. Script so chuỗi 8 từ: Chương 1 trùng 3,7%, Chương 2–5 dưới 0,5%.", 8.75, 4.4, 3.8, 2.3, { size: 14 });
  text(s, "Còn lại: điền kết quả Chương 5, viết Chương 6, dựng file docx theo template Khoa.", 0.6, 5.35, 7.8, 0.6, { size: 13, italic: true, color: C.gray });
  s.addNotes("Về khoá luận, em theo cấu trúc sáu chương như báo cáo DACNTT. Chương 1 đến 4 đã có nháp đầy đủ, tổng khoảng 17 nghìn chữ; Chương 2 em đã tra lại toàn bộ nguồn trên trang gốc và thêm DOI. Chương 5 mới có khung gồm bộ dữ liệu, phương pháp, độ tin cậy bộ chấm và kết quả dev; phần kết quả tập kiểm thử cuối chờ chấm xong. Chương 6 chưa viết. Phần đầu gồm lời cảm ơn, cam đoan, tóm tắt, abstract và các danh mục cũng đã có nháp. Vì DACNTT đã nộp Turnitin nên em viết mới và kiểm trùng bằng script: Chương 1 trùng 3,7 phần trăm do tên chương, các chương còn lại dưới 0,5 phần trăm. Việc còn lại là điền kết quả Chương 5, viết Chương 6 và dựng file docx theo template của Khoa.");
}

// ---------- 13. Tiến độ so với kế hoạch ----------
{
  const s = contentSlide("Tiến độ so với kế hoạch của Khoa", "Tuần 19/25 (đã qua khoảng 75% thời gian); thực nghiệm trễ ~2 tuần, phần viết sớm hơn lịch");
  const t0 = Date.UTC(2026, 7, 6), t1 = Date.UTC(2027, 2, 6), X0 = 0.9, X1 = 12.4;
  const px = (y, m, d) => X0 + (Date.UTC(y, m - 1, d) - t0) / (t1 - t0) * (X1 - X0);
  const yAxis = 2.75;
  s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x: X0, y: yAxis - 0.09, w: X1 - X0, h: 0.18, rectRadius: 0.09, fill: { color: "E5E7EB" }, line: { color: "E5E7EB" } });
  s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x: X0, y: yAxis - 0.09, w: px(2026, 12, 11) - X0, h: 0.18, rectRadius: 0.09, fill: { color: C.blue }, line: { color: C.blue } });
  const marks = [
    [2026, 8, 6, "06/08\nBắt đầu", true], [2026, 9, 23, "16–30/09\nGiữa kỳ", true], [2026, 12, 11, "11/12\nHôm nay", true],
    [2026, 12, 23, "17–23/12\nPhân tích", false], [2027, 1, 23, "13–23/01\nNộp cuối kỳ", false], [2027, 2, 17, "15–20/02\nPhản biện", false], [2027, 3, 3, "01–06/03\nBảo vệ", false],
  ];
  marks.forEach(([y, m, d, label, past], i) => {
    const x = px(y, m, d);
    const today = label.includes("Hôm nay");
    s.addShape(pres.shapes.OVAL, { x: x - 0.14, y: yAxis - 0.14, w: 0.28, h: 0.28, fill: { color: today ? C.red : (past ? C.navy : C.white) }, line: { color: today ? C.red : C.navy, width: 2 } });
    const up = i % 2 === 0;
    s.addText(label, { x: x - 0.9, y: up ? yAxis - 0.95 : yAxis + 0.22, w: 1.8, h: 0.7, fontFace: FONT, fontSize: 11.5, bold: today, color: today ? C.red : C.ink, align: "center", valign: up ? "bottom" : "top", margin: 0, isTextBox: true });
  });
  const head = ["Mốc theo kế hoạch", "Thực tế"].map(t => th(t, "left"));
  const rows = [
    [{ text: "Đề cương, demo, giữa kỳ (tuần 1–8)" }, st("Đúng hạn", "ok")],
    [{ text: "Kho luật, bộ test, cài B2–B4 (tuần 10–15)" }, st("Xong; bộ test và B2–B4 làm sớm", "ok")],
    [{ text: "Chạy tập kiểm thử cuối (tuần 17: 26/11–02/12)" }, st("Xong 11/12, trễ ~2 tuần (thanh toán Gemini)", "part")],
    [{ text: "Chấm điểm và phân tích (tuần 18–19)" }, st("Chưa chấm; dời sang tuần 19–20", "bad")],
    [{ text: "Viết khoá luận (lịch từ 31/12)" }, st("Nháp Chương 1–4 đã có, sớm hơn lịch", "ok")],
  ];
  s.addTable([head, ...rows], tblOpts({ x: 0.6, y: 3.75, w: 8.4, colW: [4.4, 4.0], fontSize: 12, rowH: 0.5 }));
  card(s, 9.25, 3.75, 3.4, 3.0, { fill: C.white, line: C.navy, lineW: 1.25 });
  text(s, "Tự đánh giá", 9.4, 3.82, 3.1, 0.4, { size: 15, bold: true, color: C.navy });
  s.addText(bullets([
    [{ text: "Xong: ", bold: true, color: C.green }, { text: "toàn bộ thực nghiệm" }],
    [{ text: "Còn mở: ", bold: true, color: C.amber }, { text: "chấm, phân tích, Chương 5–6" }],
    [{ text: "Hạn nộp 23/01/2027 ", bold: true, color: C.blue }, { text: "giữ nguyên" }],
  ], 14), { x: 9.4, y: 4.22, w: 3.15, h: 2.5, fontFace: FONT, valign: "top", margin: 0.05, isTextBox: true });
  s.addNotes("Về tiến độ, hôm nay là tuần 19 trên 25, đã qua khoảng 75 phần trăm thời gian, các mốc của Khoa không đổi. Phần đề cương, demo và giữa kỳ đúng hạn. Kho luật, bộ test và cài đặt B2 đến B4 em làm sớm hơn lịch. Tập kiểm thử cuối đặt ở tuần 17 nhưng thanh toán Gemini bị chặn từ 17/11 đến 09/12, nên chạy xong ngày 11/12, trễ khoảng 2 tuần. Việc chấm điểm và phân tích dời sang tuần 19 và 20, dùng phần dự phòng. Ngược lại phần viết khoá luận đi sớm: lịch đặt viết từ 31/12 nhưng em đã có nháp Chương 1 đến 4. Hạn nộp 23/01 giữ nguyên.");
}

// ---------- 14. Kế hoạch còn lại ----------
{
  const s = contentSlide("Việc còn lại đến 23/01/2027", "Chấm và phân tích tập kiểm thử cuối là điểm nghẽn; phần còn lại là viết và hoàn thiện");
  const phases = [
    ["Giai đoạn 1", "11/12 – 23/12", "Chấm và phân tích", [
      "Chấm 10 cấu hình bằng DeepSeek ngoài giờ cao điểm (~13 giờ, ước tính 7–11 USD)",
      "Phân tích đăng ký trước: kiểm định H1–H4, khoảng tin cậy, lỗi E1–E5",
      "Đọc tay các case dễ tranh cãi; biểu đồ"]],
    ["Giai đoạn 2", "24/12 – 06/01", "Hoàn thiện khoá luận", [
      "Điền kết quả Chương 5; viết Chương 6", "Gửi Thầy phần kết quả thực nghiệm", "Sửa Chương 1–6; dựng docx theo template; phần đầu"]],
    ["Giai đoạn 3", "07/01 – 23/01", "Góp ý và nộp", [
      "Gửi bản thảo đầy đủ (trước 13/01)", "Sửa theo góp ý; Turnitin; đóng gói source_code + readme", "Thầy ký xác nhận (18–22/01)", "★ Nộp trước 23:59 ngày 23/01/2027"]],
  ];
  phases.forEach(([p, d, h, items], i) => {
    const x = 0.6 + i * 4.1;
    card(s, x, 1.65, 3.85, 5.1, { fill: C.white });
    s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x, y: 1.65, w: 3.85, h: 1.15, rectRadius: 0.1, fill: { color: i === 0 ? C.navy : C.sky }, line: { color: i === 0 ? C.navy : C.sky } });
    text(s, p + " · " + d, x + 0.15, 1.72, 3.6, 0.4, { size: 12.5, bold: true, color: i === 0 ? C.sky : C.blue });
    text(s, h, x + 0.15, 2.1, 3.6, 0.6, { size: 17, bold: true, color: i === 0 ? C.white : C.navy, valign: "middle" });
    const runs = items.map(t => t.startsWith("★") ? [{ text: t, bold: true, color: C.navy }] : t);
    s.addText(bullets(runs, 15), { x: x + 0.12, y: 2.95, w: 3.6, h: 3.7, fontFace: FONT, valign: "top", margin: 0.05, isTextBox: true });
  });
  s.addNotes("Việc còn lại chia ba giai đoạn. Giai đoạn một, từ nay đến 23/12: chấm 10 cấu hình bằng giám khảo DeepSeek ngoài giờ cao điểm, khoảng 13 giờ chạy nối tiếp, chi phí ước tính 7 đến 11 đô la; rồi chạy phân tích đã đăng ký trước để kiểm định H1 đến H4 và phân tích lỗi. Giai đoạn hai, từ 24/12 đến 06/01: điền kết quả Chương 5, viết Chương 6, gửi Thầy phần kết quả và hoàn thiện các chương, dựng file theo template. Giai đoạn ba giữ như kế hoạch: gửi bản thảo đầy đủ trước 13/01, sửa theo góp ý, kiểm tra Turnitin, Thầy ký xác nhận và nộp trước 23 giờ 59 ngày 23/01/2027.");
}

// ---------- 15. Rủi ro, xin ý kiến, cảm ơn ----------
{
  const s = contentSlide("Rủi ro và xin ý kiến Thầy", "Rủi ro lớn nhất là kết quả chấm chưa có; mọi phép thử đã đăng ký trước nên em sẽ báo cáo đúng kết quả");
  const risks = [
    ["Kết quả có thể không ủng hộ H2, H3", "Trên dev chưa đủ bằng chứng cho H2, H3; kết luận chờ tập kiểm thử cuối. Báo cáo trung thực, kể cả khi ngược kỳ vọng"],
    ["Giám khảo khắt hơn người ở cấp Khoản", "Ghi vào giới hạn (κ = 0,64); đọc tay case dễ tranh cãi; phân tích độ nhạy"],
    ["Chấm tốn thời gian và tiền", "~13 giờ, 7–11 USD; số dư 10,9 USD; chấm ngoài giờ cao điểm, dừng và chạy nối tiếp được"],
    ["Dữ liệu chỉ ở một máy", "Đã sao lưu ra ngoài repo; sao lưu lại sau khi chấm"],
    ["Trùng với báo cáo DACNTT", "Viết mới, trích dẫn phần kế thừa; kiểm trùng từng chương"],
    ["Còn khoảng 6 tuần; Thầy ký 18–22/01", "Gửi kết quả sớm, bản thảo trước 13/01, hẹn lịch ký từ đầu tháng 1"],
  ];
  risks.forEach(([r, g], i) => {
    const col = i % 3, row = Math.floor(i / 3);
    const x = 0.6 + col * 4.1, y = 1.55 + row * 1.95;
    card(s, x, y, 3.85, 1.8, { fill: C.white });
    s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x, y, w: 3.85, h: 0.62, rectRadius: 0.1, fill: { color: C.amberBg }, line: { color: C.amberBg } });
    text(s, r, x + 0.12, y + 0.03, 3.6, 0.56, { size: 12, bold: true, color: C.amber, valign: "middle" });
    text(s, g, x + 0.12, y + 0.66, 3.6, 1.1, { size: 12.5 });
  });
  s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x: 0.6, y: 5.5, w: 12.05, h: 0.8, rectRadius: 0.12, fill: { color: C.white }, line: { color: C.blue, width: 1.25, dashType: "dash" } });
  s.addText(bullets([
    "Em xin ý kiến Thầy về hướng trình bày phần kết quả của Chương 5 và những điểm Thầy muốn em nhấn mạnh.",
    "Em xin hẹn lịch gửi bản thảo (trước 13/01) và lịch ký xác nhận (18–22/01); Thầy tiện nhận qua mail hay ELIT?",
  ], 12), { x: 0.75, y: 5.52, w: 11.8, h: 0.76, fontFace: FONT, valign: "middle", italic: true, margin: 0.05, isTextBox: true });
  text(s, "Em xin trân trọng cảm ơn Thầy đã lắng nghe.", 0.6, 6.35, 12.05, 0.6, { size: 26, bold: true, color: C.blue, align: "center", valign: "middle" });
  s.addNotes("Về rủi ro. Rủi ro lớn nhất là kết quả chấm chưa có, nên em chưa biết H2 và H3 có được ủng hộ không; trên dev chưa đủ bằng chứng. Phép thử đã đăng ký trước nên em sẽ báo cáo đúng kết quả, kể cả khi ngược kỳ vọng. Giám khảo khắt hơn người ở cấp Khoản, em ghi vào giới hạn và làm phân tích độ nhạy. Việc chấm tốn khoảng 13 giờ và 7 đến 11 đô la, số dư đủ. Dữ liệu em đã sao lưu. Em có hai điều xin ý kiến Thầy: hướng trình bày phần kết quả của Chương 5 và những điểm Thầy muốn em nhấn mạnh; và lịch gửi bản thảo cùng lịch ký xác nhận, Thầy tiện nhận qua mail hay ELIT. Em xin cảm ơn Thầy đã lắng nghe.");
}

pres.writeFile({ fileName: OUT }).then(f => console.log("wrote", f));
