// Sinh slide báo cáo giữa kỳ KLTN theo phong cách NeuroDiagnosis (trắng, tiêu đề xanh đậm, thẻ xanh nhạt, logo góc phải).
// Chạy: node make_pptx.js <out.pptx>
const pptxgen = require("pptxgenjs");

const OUT = process.argv[2] || "out.pptx";
const C = { navy: "2C5EAD", blue: "1591DC", sky: "C4E2F5", pale: "EAF4FC", ink: "1F2937", gray: "6B7280",
            green: "16A34A", greenBg: "DCFCE7", amber: "B45309", amberBg: "FEF3C7", red: "DC2626", redBg: "FEE2E2", white: "FFFFFF" };
const FONT = "Arial";
const FOOT = "KLTN 2026–2027 | Khung Tự kiểm chứng Đa tác nhân cho suy luận pháp luật Việt Nam";

const pres = new pptxgen();
pres.layout = "LAYOUT_WIDE"; // 13.33 x 7.5 in, giống deck tham khảo
pres.author = "Phạm Huỳnh Quốc Đạt";
pres.title = "Báo cáo giữa kỳ KLTN";
pres.theme = { headFontFace: FONT, bodyFontFace: FONT };

pres.defineSlideMaster({
  title: "CONTENT",
  background: { color: C.white },
  objects: [
    { image: { path: "logos.png", x: 10.5, y: 0.18, w: 2.68, h: 1.08 } },
    { text: { text: FOOT, options: { x: 0.25, y: 7.05, w: 8, h: 0.3, fontFace: FONT, fontSize: 10.5, color: C.blue } } },
    { rect: { x: 12.45, y: 7.0, w: 0.6, h: 0.32, fill: { color: C.sky }, rectRadius: 0.16 } },
  ],
  slideNumber: { x: 12.45, y: 7.0, w: 0.6, h: 0.32, fontFace: FONT, fontSize: 11, color: C.navy, bold: true, align: "center" },
});

function contentSlide(title, subtitle) {
  const s = pres.addSlide({ masterName: "CONTENT" });
  s.addText(title.toUpperCase(), { x: 0.6, y: 0.32, w: 9.7, h: 0.6, fontFace: FONT, fontSize: 27, bold: true, color: C.navy, margin: 0, isTextBox: true });
  s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x: 0.62, y: 0.98, w: 0.08, h: 0.36, fill: { color: C.navy }, line: { color: C.navy }, rectRadius: 0.04 });
  s.addText(subtitle, { x: 0.8, y: 0.98, w: 9.5, h: 0.36, fontFace: FONT, fontSize: 14, color: C.blue, margin: 0, valign: "middle", isTextBox: true });
  return s;
}

function card(s, x, y, w, h, opts = {}) {
  s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x, y, w, h, rectRadius: 0.1,
    fill: { color: opts.fill || C.pale }, line: { color: opts.line || C.blue, width: opts.lineW ?? 1 } });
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

function arrow(s, x1, y1, x2, y2, color = C.blue, dash) {
  s.addShape(pres.shapes.LINE, { x: Math.min(x1, x2), y: Math.min(y1, y2), w: Math.abs(x2 - x1) || 0.001, h: Math.abs(y2 - y1) || 0.001,
    flipH: x2 < x1, flipV: y2 < y1, line: { color, width: 2, endArrowType: "triangle", dashType: dash || "solid" } });
}

function chip(s, t, x, y, w, fill = C.sky, color = C.navy, h = 0.34, size = 12) {
  s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x, y, w, h, rectRadius: h / 2, fill: { color: fill }, line: { color: fill } });
  s.addText(t, { x, y, w, h, fontFace: FONT, fontSize: size, bold: true, color, align: "center", valign: "middle", margin: 0, isTextBox: true });
}

// ---------- 1. Bìa ----------
{
  const s = pres.addSlide();
  s.background = { color: C.white };
  s.addShape(pres.shapes.RECTANGLE, { x: 8.6, y: 0, w: 4.73, h: 2.6, fill: { color: C.sky }, line: { color: C.sky } });
  s.addShape(pres.shapes.OVAL, { x: -1.0, y: 5.6, w: 3.0, h: 3.0, fill: { color: C.sky }, line: { color: C.sky } });
  s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x: 0.55, y: 0.55, w: 12.2, h: 6.3, rectRadius: 0.2, fill: { type: "none" }, line: { color: C.blue, width: 1 } });
  s.addImage({ path: "logos.png", x: 4.0, y: 0.75, w: 2.68, h: 1.08 });
  text(s, "KHUNG TỰ KIỂM CHỨNG ĐA TÁC NHÂN NHẰM GIẢM THIỂU HALLUCINATION CỦA LLM TRONG SUY LUẬN VĂN BẢN QUY PHẠM PHÁP LUẬT VIỆT NAM",
    0.9, 1.95, 7.6, 1.6, { size: 24, bold: true, color: C.ink, valign: "middle" });
  text(s, "A Multi-Agent Self-Verification Framework for Mitigating LLM Hallucination in Vietnamese Statutory Legal Reasoning",
    0.9, 3.55, 7.6, 0.6, { size: 13, color: C.blue, italic: true });
  ["RAG", "Multi-Agent Debate", "NLI", "Safe Abstention"].forEach((t, i) => chip(s, t, 0.95 + [0, 0.9, 2.95, 3.85][i], 4.3, [0.8, 1.95, 0.8, 1.75][i], i === 3 ? C.navy : C.pale, i === 3 ? C.white : C.navy, 0.34, 11));
  s.addText([
    { text: "BÁO CÁO TIẾN ĐỘ GIỮA KỲ — KHOÁ LUẬN TỐT NGHIỆP", options: { bold: true, color: C.navy, breakLine: true } },
    { text: "Trường Đại học Tôn Đức Thắng", options: { bold: true, color: C.navy } }, { text: " | Khoa Công nghệ Thông tin", options: { breakLine: true } },
    { text: "Năm học: ", options: { bold: true, color: C.navy } }, { text: "2026–2027", options: { breakLine: true } },
    { text: "Sinh viên thực hiện: ", options: { bold: true, color: C.navy } }, { text: "52300098 – Phạm Huỳnh Quốc Đạt", options: { breakLine: true } },
    { text: "Giảng viên hướng dẫn: ", options: { bold: true, color: C.navy } }, { text: "PGS.TS. Lê Anh Cường" },
  ], { x: 0.95, y: 4.9, w: 7.4, h: 1.7, fontFace: FONT, fontSize: 13, color: C.ink, paraSpaceAfter: 4, margin: 0, isTextBox: true });
  // Minh hoạ: ba lớp của khung đề xuất
  const layers = [["Tranh luận đa tác nhân", "3 tác nhân × 2 vòng"], ["Kiểm chứng 2 tầng", "Mệnh đề + trích dẫn, tra kho luật"], ["Cổng từ chối an toàn", "Trả lời hoặc từ chối có lý do"]];
  layers.forEach(([h, d], i) => {
    const x = 8.75 + i * 0.3, y = 3.0 + i * 1.05;
    s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x, y, w: 3.35, h: 0.9, rectRadius: 0.1, fill: { color: i === 2 ? C.navy : C.white },
      line: { color: C.blue, width: 1.25 }, shadow: { type: "outer", color: "9CA3AF", blur: 4, offset: 2, angle: 90, opacity: 0.35 } });
    text(s, h, x + 0.15, y + 0.08, 3.1, 0.38, { size: 14, bold: true, color: i === 2 ? C.white : C.navy });
    text(s, d, x + 0.15, y + 0.45, 3.1, 0.35, { size: 11.5, color: i === 2 ? C.sky : C.gray });
  });
  s.addNotes("Kính chào Thầy. Em là Phạm Huỳnh Quốc Đạt, MSSV 52300098. Hôm nay em xin báo cáo tiến độ giữa kỳ khoá luận tốt nghiệp với đề tài: Nghiên cứu và đề xuất Khung Tự kiểm chứng Đa tác nhân nhằm giảm thiểu hallucination của mô hình ngôn ngữ lớn trong suy luận văn bản quy phạm pháp luật Việt Nam. Bài báo cáo gồm ba phần: nhắc lại bài toán và thiết kế nghiên cứu, kết quả em đạt được đến thời điểm này, và đánh giá tiến độ cùng kế hoạch từ nay đến hạn nộp 23/01/2027.");
}

// ---------- 2. Bối cảnh ----------
{
  const s = contentSlide("Bối cảnh và vấn đề nghiên cứu", "Trích dẫn đúng điều luật chưa chắc đã suy luận đúng");
  const items = [
    ["LLM bịa đặt căn cứ", "Viện dẫn điều khoản không tồn tại hoặc diễn giải sai quy định nhưng vẫn trình bày rất chắc chắn."],
    ["RAG chưa đủ", "RAG cơ bản chỉ truy xuất theo độ tương đồng, không kiểm quan hệ bao hàm giữa căn cứ và câu trả lời; tự sửa sai nội tại thiếu công cụ khách quan."],
    ["Luật Việt Nam phân cấp", "Luật chung (BLDS) và luật chuyên ngành (LTM, LDN, BLLĐ) có thể quy định khác nhau, cần áp dụng nguyên tắc ưu tiên luật chuyên ngành."],
  ];
  items.forEach(([h, d], i) => {
    const x = 0.6 + i * 4.1;
    card(s, x, 1.7, 3.85, 2.45);
    numberBadge(s, i + 1, x + 0.2, 1.88);
    text(s, h, x + 0.8, 1.88, 2.9, 0.48, { size: 16, bold: true, color: C.navy, valign: "middle" });
    text(s, d, x + 0.2, 2.5, 3.45, 1.6, { size: 15 });
  });
  card(s, 0.6, 4.5, 12.05, 1.75, { fill: C.white, line: C.navy, lineW: 1.25 });
  text(s, "Ví dụ ca xung đột thời hiệu (pilot C5)", 0.8, 4.63, 6, 0.4, { size: 15, bold: true, color: C.navy });
  text(s, "Bên mua khởi kiện đòi bồi thường do vi phạm hợp đồng mua bán hàng hoá sau 2 năm 6 tháng. Điều 429 BLDS 2015 cho thời hiệu 3 năm, "
    + "nhưng đây là quan hệ thương mại nên Điều 319 LTM 2005 (2 năm) được ưu tiên áp dụng: quyền khởi kiện đã hết. "
    + "Một hệ thống trích đúng Điều 429 vẫn có thể kết luận sai.", 0.8, 5.1, 11.6, 1.5, { size: 15 });
  s.addNotes("Bối cảnh của đề tài có ba điểm. Thứ nhất, LLM hay bịa căn cứ: nó trích điều luật nghe rất chắc chắn nhưng điều khoản có thể không tồn tại hoặc bị hiểu sai. Thứ hai, RAG cơ bản chỉ đưa vào các đoạn luật giống câu hỏi, không kiểm tra câu trả lời có thực sự được đoạn luật đó hỗ trợ không; còn để chính mô hình tự sửa thì nó không biết mình sai ở đâu. Thứ ba, pháp luật Việt Nam phân cấp giữa luật chung và luật chuyên ngành. Ví dụ ở dưới là ca C5 trong pilot: Bộ luật Dân sự cho thời hiệu 3 năm, nhưng tranh chấp thương mại phải áp dụng Luật Thương mại với 2 năm. Mô hình trích đúng Điều 429 vẫn có thể kết luận sai. Đây chính là khoảng cách giữa trích dẫn đúng và suy luận đúng mà đề tài muốn đo và giảm.");
}

// ---------- 3. Câu hỏi nghiên cứu ----------
{
  const s = contentSlide("Câu hỏi nghiên cứu và giả thuyết", "Một câu hỏi chính, bốn câu hỏi thành phần, bốn giả thuyết kiểm định được");
  card(s, 0.6, 1.65, 12.05, 1.0, { fill: C.navy, line: C.navy });
  text(s, "MRQ: Cung cấp đúng căn cứ qua RAG có bảo đảm suy luận pháp lý đúng không, và khung tự kiểm chứng đa tác nhân kết hợp kiểm tra thứ bậc luật có phát hiện, giảm được các lỗi RAG bỏ sót không?",
    0.8, 1.7, 11.7, 0.9, { size: 15, color: C.white, bold: true, valign: "middle" });
  const rqs = [
    ["RQ1", "Trích dẫn vs suy luận", "Mức sai lệch giữa trích dẫn đúng và suy luận đúng?", "Đo trực tiếp (lỗi E3)"],
    ["RQ2", "Tranh luận đa tác nhân", "Debate giúp gì so với RAG một tác nhân; có đồng thuận sai tập thể?", "H1"],
    ["RQ3", "Kiểm chứng độc lập", "Kiểm chứng bằng kho luật + thứ bậc luật sửa được lỗi đến mức nào?", "H2, H3"],
    ["RQ4", "Từ chối an toàn", "Giảm FAR trên ca thiếu căn cứ mà vẫn giữ độ phủ?", "H4"],
  ];
  rqs.forEach(([id, h, q, hyp], i) => {
    const x = 0.6 + i * 3.06;
    card(s, x, 2.95, 2.88, 3.0);
    chip(s, id, x + 0.18, 3.1, 0.8, C.navy, C.white);
    text(s, h, x + 0.15, 3.55, 2.6, 0.7, { size: 15, bold: true, color: C.navy });
    text(s, q, x + 0.15, 4.25, 2.6, 1.15, { size: 13 });
    chip(s, hyp, x + 0.18, 5.45, 2.5, C.white, C.blue, 0.34, 12);
  });
  text(s, "Kết quả được báo cáo theo hướng dữ liệu ủng hộ hay bác bỏ từng giả thuyết — khung đề xuất chỉ thắng ở một số chiều vẫn là kết quả hợp lệ.",
    0.6, 6.15, 12, 0.6, { size: 13, italic: true, color: C.gray });
  s.addNotes("Câu hỏi chính của đề tài là: cung cấp đúng căn cứ qua RAG có bảo đảm suy luận đúng không, và khung tự kiểm chứng đa tác nhân có giảm được các lỗi RAG bỏ sót không. Câu hỏi này tách thành bốn câu: RQ1 đo khoảng cách giữa trích dẫn đúng và suy luận đúng; RQ2 hỏi tranh luận đa tác nhân có giúp không, hay các tác nhân cùng nhau đồng thuận sai; RQ3 hỏi bước kiểm chứng độc lập bằng kho luật và kiểm tra thứ bậc luật sửa được lỗi tới đâu; RQ4 hỏi cơ chế từ chối có giảm trả lời sai ở ca thiếu căn cứ mà vẫn giữ độ phủ hay không. Một điểm em đã điều chỉnh so với lúc đầu: em sẽ trình bày kết quả theo hướng dữ liệu ủng hộ hay bác bỏ giả thuyết, chứ không đặt mục tiêu chứng minh khung đề xuất vượt trội ở mọi chỉ số.");
}

// ---------- 4. Kiến trúc B4 ----------
{
  const s = contentSlide("Kiến trúc khung đề xuất (B4)", "Sáu khối, hai đường dẫn độc lập: đường sinh dùng truy xuất, đường kiểm chứng tra kho luật theo định danh");
  const box = (n, h, d, x, y, w, hh, dark) => {
    card(s, x, y, w, hh, dark ? { fill: C.navy, line: C.navy } : {});
    numberBadge(s, n, x + 0.12, y + 0.12, 0.4, dark ? C.blue : C.navy);
    text(s, h, x + 0.58, y + 0.1, w - 0.65, 0.45, { size: 14, bold: true, color: dark ? C.white : C.navy, valign: "middle" });
    text(s, d, x + 0.12, y + 0.6, w - 0.22, hh - 0.65, { size: 12, color: dark ? C.sky : C.ink });
  };
  box(1, "Đầu vào", "Tách dữ kiện, loại quan hệ pháp luật, ngày xảy ra", 0.6, 1.75, 2.1, 1.85);
  arrow(s, 2.75, 2.67, 3.05, 2.67);
  card(s, 3.1, 1.75, 3.1, 1.85);
  numberBadge(s, 2, 3.22, 1.87, 0.4);
  text(s, "Tranh luận", 3.68, 1.85, 2.4, 0.45, { size: 14, bold: true, color: C.navy, valign: "middle" });
  ["Luật chung", "Luật chuyên ngành", "Phản biện"].forEach((t, i) => chip(s, t, 3.25, 2.4 + i * 0.38, 2.8, C.white, C.navy, 0.32, 11));
  arrow(s, 6.25, 2.67, 6.55, 2.67);
  s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x: 6.6, y: 1.55, w: 6.05, h: 2.35, rectRadius: 0.12, fill: { color: C.white }, line: { color: C.amber, width: 1.5, dashType: "dash" } });
  text(s, "VÒNG SỬA LỖI — tối đa K = 2", 6.75, 1.58, 4, 0.3, { size: 11, bold: true, color: C.amber, margin: 0 });
  box(3, "Kiểm chứng 2 tầng", "Trích dẫn bằng code; mệnh đề bằng LLM-NLI có kiểm câu trích", 6.75, 1.9, 1.85, 1.85);
  arrow(s, 8.62, 2.82, 8.78, 2.82);
  box(4, "Thứ bậc luật", "Phát hiện xung đột luật chung – chuyên ngành", 8.8, 1.9, 1.85, 1.85);
  arrow(s, 10.67, 2.82, 10.83, 2.82);
  box(5, "Sửa", "Gửi lỗi cụ thể + toàn văn Điều, viết lại", 10.85, 1.9, 1.65, 1.85);
  arrow(s, 9.6, 3.95, 9.6, 4.25);
  box(6, "Cổng quyết định", "F_claim ≥ τ, hết xung đột, đủ dữ kiện → trả lời; ngược lại → từ chối", 7.7, 4.3, 3.8, 1.25, true);
  arrow(s, 7.65, 4.92, 6.95, 4.92, C.green);
  arrow(s, 11.55, 4.92, 11.85, 4.92, C.red);
  card(s, 4.3, 4.45, 2.6, 0.95, { fill: C.greenBg, line: C.green });
  text(s, "Trả lời: kết luận + trích dẫn đã kiểm", 4.4, 4.5, 2.4, 0.85, { size: 12.5, bold: true, color: C.green, valign: "middle" });
  card(s, 11.9, 4.3, 0.85, 1.25, { fill: C.redBg, line: C.red });
  text(s, "Từ chối", 11.9, 4.3, 0.85, 1.25, { size: 12, bold: true, color: C.red, align: "center", valign: "middle", margin: 0 });
  const notes = [["Độc lập", "Khối 3 tra kho luật theo (luật, Điều), không dùng lại kết quả truy xuất của khối 2"],
                 ["Chống lộ đáp án", "Khối 4 dùng quy tắc cấp văn bản, không dùng bảng cặp xung đột viết tay"],
                 ["Chọn τ trên dev", "Báo cáo cả đường cong độ phủ – độ chính xác theo τ"]];
  notes.forEach(([h, d], i) => {
    const x = 0.6 + i * 4.1;
    s.addText([{ text: h + ": ", options: { bold: true, color: C.navy } }, { text: d }], { x, y: 5.95, w: 3.9, h: 0.85, fontFace: FONT, fontSize: 12.5, color: C.ink, margin: 0.08, valign: "top", isTextBox: true });
  });
  s.addNotes("Đây là kiến trúc khung đề xuất B4. Khối 1 tách dữ kiện, loại quan hệ pháp luật và ngày xảy ra. Khối 2 là tranh luận với ba tác nhân đóng ba vai: luật chung, luật chuyên ngành và phản biện; mỗi tác nhân tự truy xuất nên ngữ cảnh khác nhau, để tránh lỗi cả nhóm cùng sai như ca C5 trong demo. Bản nháp đi vào vòng sửa lỗi tối đa hai lần gồm ba khối: khối 3 kiểm chứng hai tầng — tầng trích dẫn bằng code xem điều khoản có tồn tại và còn hiệu lực không, tầng mệnh đề dùng LLM làm NLI, bắt buộc trích nguyên văn câu bằng chứng và code kiểm câu trích đó có thật; khối 4 kiểm tra xung đột luật chung và luật chuyên ngành; khối 5 gửi lỗi cụ thể để viết lại. Cuối cùng cổng quyết định chọn trả lời hoặc từ chối an toàn. Điểm quan trọng nhất là đường kiểm chứng tra kho luật theo định danh, độc lập với đường truy xuất, nên em gọi đó là kiểm chứng độc lập.");
}

// ---------- 5. Ma trận cấu hình ----------
{
  const s = contentSlide("Ma trận 6 cấu hình thực nghiệm", "Cùng mô hình nền Gemini 3.1 Flash-Lite, cùng prompt nền, cùng bộ chấm — chỉ khác các khối được bật");
  const head = ["Cấu hình", "Tên", "Mô tả", "Đại diện cho", "Lượt LLM/case"].map(t => ({ text: t, options: { bold: true, color: C.white, fill: { color: C.navy }, align: "center" } }));
  const rows = [
    ["B0", "Direct LLM", "Không truy xuất, trả lời trực tiếp", "Đối chứng gốc", "1"],
    ["B1", "Naive RAG", "Truy xuất lai + sinh một lượt", "RAG truyền thống", "1"],
    ["B1+", "Tự phản tỉnh nội tại", "Tự chấm độ liên quan/độ hỗ trợ rồi tự sửa, không công cụ", "Self-RAG, CRAG (prompt)", "2–3"],
    ["B2", "Tranh luận đa tác nhân", "3 tác nhân × 2 vòng, chưa kiểm chứng", "Multi-Agent Debate", "7–8"],
    ["B3", "Kiểm chứng bằng công cụ", "Một tác nhân + tra kho luật + sửa", "CRITIC", "3–5"],
    ["B4", "Khung đề xuất", "Tranh luận + kiểm chứng 2 tầng + thứ bậc luật + cổng từ chối", "Đóng góp của đề tài", "10–14"],
  ].map((r, i) => r.map((t, j) => ({ text: t, options: { bold: j === 0 || i === 5, color: i === 5 ? C.navy : C.ink, fill: { color: i === 5 ? C.sky : (i % 2 ? C.pale : C.white) }, align: j === 0 || j === 4 ? "center" : "left" } })));
  s.addTable([head, ...rows], { x: 0.6, y: 1.65, w: 12.05, colW: [1.25, 2.6, 4.3, 2.6, 1.3], fontFace: FONT, fontSize: 13, border: { type: "solid", color: "BFDBFE", pt: 0.75 }, rowH: 0.5, valign: "middle", margin: 0.05 });
  const tips = [["B1+ mới thêm", "Đáp ứng góp ý của Thầy (Self-RAG, CRAG) và kiểm được H2: tự phản tỉnh nội tại vs kiểm chứng bằng công cụ."],
                ["Ablation trên B4", "Bỏ lần lượt: tranh luận · kiểm chứng + sửa · thứ bậc luật · cổng quyết định."],
                ["Mô phỏng bằng prompt", "Không huấn luyện lại mô hình gốc của bài báo; Chương 2 trình bày rõ cách ánh xạ."]];
  tips.forEach(([h, d], i) => {
    const x = 0.6 + i * 4.1;
    card(s, x, 5.82, 3.85, 1.05, { fill: C.white });
    text(s, h, x + 0.15, 5.86, 3.6, 0.34, { size: 13.5, bold: true, color: C.navy });
    text(s, d, x + 0.15, 6.18, 3.6, 0.66, { size: 12 });
  });
  s.addNotes("Để so sánh công bằng, cả sáu cấu hình là cùng một pipeline, chỉ khác các khối được bật, chạy trên cùng mô hình Gemini 3.1 Flash-Lite và cùng bộ chấm. B0 là LLM trả lời trực tiếp, B1 là Naive RAG. B1+ là cấu hình em mới thêm sau góp ý của Thầy hôm 23/8: nó mô phỏng nguyên lý Self-RAG và CRAG — mô hình tự chấm đoạn luật có liên quan không, câu trả lời có được hỗ trợ không, rồi tự sửa, nhưng không được dùng công cụ. Nhờ có B1+, giả thuyết H2 so sánh tự phản tỉnh nội tại với kiểm chứng bằng công cụ mới kiểm được. B2 là tranh luận đa tác nhân theo Du và cộng sự, B3 là kiểm chứng bằng công cụ theo CRITIC, và B4 là khung đề xuất. Các phương pháp được mô phỏng bằng prompt chứ không huấn luyện lại mô hình gốc, vì Self-RAG gốc cần fine-tune mô hình 7B và mỗi bài dùng một mô hình khác nhau thì không so sánh công bằng được.");
}

// ---------- 6. Bộ test và đánh giá ----------
{
  const s = contentSlide("Bộ dữ liệu kiểm thử và hệ thống đánh giá", "Khoảng 100 tình huống có nguồn gốc truy vết được, chấm 4 tầng chỉ số");
  card(s, 0.6, 1.65, 5.9, 5.15, { fill: C.white });
  text(s, "Bộ dữ liệu kiểm thử", 0.8, 1.75, 5.5, 0.42, { size: 17, bold: true, color: C.navy });
  const groups = [["Một bước", "30%"], ["Nhiều bước", "30%"], ["Xung đột luật", "20%"], ["Thiếu căn cứ", "20%"]];
  groups.forEach(([g, p], i) => {
    const x = 0.8 + i * 1.4;
    card(s, x, 2.25, 1.28, 1.0, { fill: C.pale });
    text(s, p, x, 2.28, 1.28, 0.5, { size: 20, bold: true, color: C.navy, align: "center", margin: 0 });
    text(s, g, x, 2.75, 1.28, 0.42, { size: 11.5, color: C.ink, align: "center", margin: 0 });
  });
  s.addText(bullets([
    [{ text: "Quy mô: ", bold: true }, { text: "25 tình huống × 4 luật (BLDS, LDN, LTM, BLLĐ)" }],
    [{ text: "Nguồn: ", bold: true }, { text: "câu có nhãn từ ALQAC/Zalo; cặp xung đột do SV lập; xoá dữ kiện để tạo ca thiếu căn cứ" }],
    [{ text: "Kiểm định: ", bold: true }, { text: "đối chiếu văn bản gốc; người học Luật kiểm mẫu 20–30 case" }],
    [{ text: "Chia tập: ", bold: true }, { text: "20 dev để chỉnh; ~80 khoá, đóng băng bằng mã băm, chạy một lần" }],
  ], 13), { x: 0.8, y: 3.4, w: 5.55, h: 3.3, fontFace: FONT, valign: "top", margin: 0.05, isTextBox: true });

  card(s, 6.75, 1.65, 5.9, 5.15, { fill: C.white });
  text(s, "Đánh giá 4 tầng", 6.95, 1.75, 5.5, 0.42, { size: 17, bold: true, color: C.navy });
  const tiers = [["1", "Truy xuất", "Recall@k, Precision@k theo (luật, Điều)"], ["2", "Trích dẫn & căn cứ", "Citation P/R, F_claim (NLI từng mệnh đề)"],
                 ["3", "Suy luận", "Giám khảo LLM so với kết luận chuẩn"], ["4", "Từ chối", "Coverage, Selective Acc, FAR, FRR"]];
  tiers.forEach(([n, h, d], i) => {
    const y = 2.25 + i * 0.78;
    numberBadge(s, n, 6.95, y + 0.08, 0.44);
    text(s, h, 7.5, y, 4.9, 0.36, { size: 14, bold: true, color: C.navy });
    text(s, d, 7.5, y + 0.33, 4.9, 0.36, { size: 12.5 });
  });
  card(s, 6.95, 5.45, 5.5, 1.2, { fill: C.pale, line: C.sky });
  text(s, "Giám khảo DeepSeek V4.1 Flash (khác họ mô hình), không biết cấu hình nào sinh câu trả lời; đo độ khớp với 50 cặp NLI và 30 câu SV chấm tay. Lỗi phân loại E1–E5.",
    7.05, 5.5, 5.3, 1.1, { size: 12.5 });
  s.addNotes("Về bộ dữ liệu kiểm thử: khoảng 100 tình huống, mỗi luật 25 tình huống, chia bốn nhóm một bước, nhiều bước, xung đột luật và thiếu căn cứ theo tỉ lệ 30-30-20-20. Thay vì để AI sinh toàn bộ như bản pilot, câu gốc lấy từ ALQAC và Zalo đã có người gán nhãn; nhóm xung đột em tự lập danh sách cặp quy định; nhóm thiếu căn cứ tạo bằng cách xoá dữ kiện quyết định của một case đủ dữ kiện. Em đối chiếu từng case với văn bản gốc và nhờ một người học Luật kiểm độc lập một mẫu. 20 case dùng để chỉnh, khoảng 80 case khoá chỉ chạy một lần. Đánh giá có bốn tầng: truy xuất, trích dẫn và căn cứ, suy luận, và từ chối. Giám khảo là DeepSeek, khác họ với mô hình sinh để tránh thiên vị, và không biết câu trả lời do cấu hình nào sinh ra; em sẽ chấm tay một mẫu để đo độ khớp của giám khảo với người.");
}

// ---------- 7. Kết quả 1: Đề cương, tổng quan, góp ý ----------
{
  const s = contentSlide("Kết quả 1: Thiết kế nghiên cứu và tổng quan", "Đề cương hoàn chỉnh, 8 công trình nền tảng, đã điều chỉnh theo góp ý của Thầy");
  const steps = [["08/2026", "Đề cương 12 mục", "MRQ, RQ1–RQ4, H1–H4; pilot 20 tình huống phát hiện ca C5"],
                 ["23/08", "Góp ý của Thầy", "Chạy từng baseline Self-RAG, CRAG, CRITIC, Multi-Agent; trình bày lại phương pháp các bài báo"],
                 ["24–25/08", "Tổng quan tài liệu", "Self-RAG, CRAG, CRITIC, MAD, LegalBench, LegalBench-RAG, ALCE, RAGAS: cơ chế, điểm mạnh, điểm nghẽn"],
                 ["10/2026", "Cập nhật đề cương", "Thêm B1+; bài NLLP 2026 (luật lao động VN); kết quả ghi theo ủng hộ/bác bỏ"]];
  s.addShape(pres.shapes.LINE, { x: 1.0, y: 2.25, w: 11.3, h: 0, line: { color: C.sky, width: 4 } });
  steps.forEach(([d, h, t], i) => {
    const x = 0.6 + i * 3.06;
    s.addShape(pres.shapes.OVAL, { x: x + 0.25, y: 2.05, w: 0.4, h: 0.4, fill: { color: C.navy }, line: { color: C.white, width: 2 } });
    text(s, d, x + 0.75, 2.02, 2.1, 0.45, { size: 14, bold: true, color: C.blue, valign: "middle" });
    card(s, x, 2.7, 2.88, 2.35);
    text(s, h, x + 0.15, 2.8, 2.6, 0.45, { size: 15.5, bold: true, color: C.navy });
    text(s, t, x + 0.15, 3.25, 2.6, 1.75, { size: 14 });
  });
  card(s, 0.6, 5.35, 12.05, 1.4, { fill: C.white, line: C.navy, lineW: 1.25 });
  text(s, "Cách đáp ứng góp ý của Thầy", 0.8, 5.45, 6, 0.4, { size: 15, bold: true, color: C.navy });
  text(s, "Mỗi bài báo được ánh xạ vào một cấu hình chạy trên cùng mô hình và cùng bộ test: Self-RAG/CRAG → B1+, Multi-Agent Debate → B2, CRITIC → B3. Chương 2 của khoá luận trình bày lại phương pháp từng bài và điểm nghẽn khi áp dụng cho luật Việt Nam.",
    0.8, 5.85, 11.7, 0.85, { size: 13 });
  s.addNotes("Kết quả đầu tiên là phần thiết kế nghiên cứu. Tháng 8 em hoàn thành đề cương 12 mục với câu hỏi nghiên cứu và giả thuyết, kèm một pilot 20 tình huống, chính pilot này cho ra ca C5. Ngày 23/8 Thầy góp ý chạy từng baseline và trình bày lại phương pháp các bài báo, nên em đã đọc và phân tích 8 công trình nền tảng. Tháng 10 em cập nhật đề cương: thêm cấu hình B1+, bổ sung một bài mới ở hội thảo NLLP 2026 cũng làm kiểm chứng cho luật lao động Việt Nam — em trích dẫn và nêu rõ điểm khác: đề tài của em hoàn toàn tiếng Việt, 4 luật có quan hệ luật chung – chuyên ngành, có tranh luận đa tác nhân và cổng từ chối. Về góp ý của Thầy, em ánh xạ mỗi bài báo vào một cấu hình chạy trên cùng mô hình và cùng bộ test để so sánh công bằng.");
}

// ---------- 8. Kết quả 2: PoC ----------
{
  const s = contentSlide("Kết quả 2: Bản thử nghiệm khả thi (PoC)", "Demo 5 cấu hình trên 20 tình huống pilot — chứng minh khả thi và chỉ ra những gì phải làm lại");
  s.addChart(pres.charts.BAR, [{ name: "Soundness (%)", labels: ["B0", "B1", "B2", "B3", "B4"], values: [76.5, 97.0, 88.8, 81.8, 98.0] }], {
    x: 0.6, y: 1.6, w: 5.9, h: 3.45, barDir: "col", chartColors: [C.blue], showValue: true, dataLabelPosition: "outEnd", dataLabelFontSize: 11,
    dataLabelColor: C.ink, dataLabelFormatCode: "0.0", showTitle: true, title: "Độ đúng suy luận (Soundness, %)", titleFontSize: 13, titleColor: C.navy,
    titleFontFace: FONT, catAxisLabelFontFace: FONT, valAxisLabelFontFace: FONT, catAxisLabelColor: C.ink, valAxisLabelColor: C.gray,
    catAxisLabelFontSize: 12, valAxisLabelFontSize: 10, valAxisMinVal: 0, valAxisMaxVal: 100, valGridLine: { color: "E5E7EB", size: 0.5 },
    catGridLine: { style: "none" }, showLegend: false, dataLabelFontFace: FONT,
  });
  const stats = [["FAR = 100%", "B0–B3 không biết từ chối khi thiếu căn cứ"], ["FAR = 0%", "Chỉ B4 từ chối đúng (Coverage 0,65)"], ["97,0% vs 98,0%", "Naive RAG đúng suy luận sát B4"]];
  stats.forEach(([n, d], i) => {
    const x = 0.6 + i * 2.0;
    card(s, x, 5.25, 1.88, 1.5, { fill: C.pale });
    text(s, n, x + 0.05, 5.32, 1.78, 0.5, { size: i === 2 ? 15 : 18, bold: true, color: i === 0 ? C.red : C.navy, align: "center", valign: "middle" });
    text(s, d, x + 0.08, 5.82, 1.72, 0.9, { size: 11.5, align: "center" });
  });
  card(s, 6.8, 1.6, 5.85, 5.15, { fill: C.white, line: C.amber, lineW: 1.25 });
  text(s, "Vì sao chưa dùng làm kết luận được", 7.0, 1.72, 5.5, 0.42, { size: 16, bold: true, color: C.amber });
  s.addText(bullets([
    [{ text: "Chấm chưa công bằng: ", bold: true }, { text: "B4 được lọc trích dẫn theo danh sách trắng trước khi chấm, cấu hình khác thì không → Precision 100% một phần do cách đo." }],
    [{ text: "Lộ đáp án: ", bold: true }, { text: "prompt cổng quyết định nhắc gần nguyên văn các ca thiếu căn cứ." }],
    [{ text: "Kiểm trích dẫn thô: ", bold: true }, { text: "chỉ theo số Điều, không phân biệt văn bản luật." }],
    [{ text: "Bộ test yếu: ", bold: true }, { text: "20 tình huống do AI sinh, đã dùng để chỉnh prompt." }],
  ], 13), { x: 7.0, y: 2.2, w: 5.5, h: 3.5, fontFace: FONT, valign: "top", margin: 0.05, isTextBox: true });
  chip(s, "→ Thiết kế chính thức sửa cả bốn điểm", 7.0, 6.1, 5.45, C.navy, C.white, 0.42, 13);
  s.addNotes("Kết quả thứ hai là bản thử nghiệm khả thi. Em cài 5 cấu hình B0 đến B4 trên Gemini và chạy trên 20 tình huống pilot. Biểu đồ là độ đúng suy luận theo bộ thẩm định có neo văn bản luật. Có hai quan sát: B0 đến B3 không biết từ chối khi thiếu căn cứ, FAR bằng 100%, chỉ B4 từ chối đúng; và Naive RAG có độ đúng suy luận rất sát B4. Tuy nhiên em tự đánh giá kết quả này chưa dùng làm kết luận được, vì bốn lý do bên phải: B4 được lọc trích dẫn trước khi chấm còn các cấu hình khác thì không, prompt của B4 nhắc gần nguyên văn các ca bẫy, kiểm trích dẫn chỉ theo số Điều, và bộ test do AI sinh lại đã dùng để chỉnh prompt. Vì vậy thiết kế chính thức em trình bày lúc nãy sửa đúng bốn điểm này.");
}

// ---------- 9. Kết quả 3: Hạ tầng + nền tảng ----------
{
  const s = contentSlide("Kết quả 3: Hạ tầng và nền tảng thực nghiệm", "Kế thừa kho luật, truy xuất từ Dự án CNTT; mã nguồn khoá luận đã có B0, B1, B1+ và bộ chấm");
  const stats = [["1.451", "Điều luật (4 bộ luật)"], ["4.167", "đoạn cấp Khoản"], ["0,904", "Hit@5 Hybrid + Rerank"], ["148", "bài kiểm thử tự động đạt"], ["418", "câu gốc có nhãn"]];
  stats.forEach(([n, d], i) => {
    const x = 0.6 + i * 2.43;
    card(s, x, 1.65, 2.25, 1.45, { fill: i < 3 ? C.pale : C.white });
    text(s, n, x, 1.72, 2.25, 0.75, { size: 30, bold: true, color: C.navy, align: "center", valign: "middle", margin: 0 });
    text(s, d, x, 2.48, 2.25, 0.5, { size: 12.5, align: "center", margin: 0 });
  });
  text(s, "Kế thừa Dự án CNTT (cùng GVHD, cùng đề tài gốc)", 0.6, 3.35, 5.9, 0.4, { size: 15, bold: true, color: C.navy });
  s.addText(bullets([
    "Kho BLDS 2015, BLLĐ 2019, LDN 2020, LTM 2005 tách đến Khoản, có ngày hiệu lực",
    "Truy xuất BM25 + BGE-M3 + RRF + reranker; lọc theo ngày xảy ra",
    "Tra toàn văn Điều theo (luật, Điều) cho đường kiểm chứng",
    "Ghi công thành viên Hoàng Sinh Hùng; không sửa mã dự án kia",
  ], 13), { x: 0.6, y: 3.8, w: 5.9, h: 2.9, fontFace: FONT, valign: "top", margin: 0.05, isTextBox: true });
  text(s, "Mã nguồn khoá luận (12 hạng mục, đã rà soát)", 6.8, 3.35, 5.9, 0.4, { size: 15, bold: true, color: C.navy });
  const mods = [["Khung dữ liệu case", "kiểm hợp lệ, chia dev/khoá, đóng băng"], ["B0 · B1 · B1+", "chung một hợp đồng đầu ra"],
                ["Bộ chạy", "chạy tiếp sau khi hết quota, chặn tập khoá bị sửa"], ["Bộ chấm 4 tầng", "giám khảo mù cấu hình, kiểm câu trích, E1–E5"]];
  mods.forEach(([h, d], i) => {
    const y = 3.82 + i * 0.72;
    card(s, 6.8, y, 5.85, 0.62, { fill: C.white, line: C.sky });
    s.addText([{ text: h + "  ", options: { bold: true, color: C.navy } }, { text: d, options: { color: C.ink } }], { x: 6.9, y, w: 5.7, h: 0.62, fontFace: FONT, fontSize: 13, valign: "middle", margin: 0.05, isTextBox: true });
  });
  s.addNotes("Kết quả thứ ba là hạ tầng. Vì Dự án Công nghệ Thông tin cùng Thầy hướng dẫn và cùng đề tài gốc, em kế thừa kho 4 luật với 1.451 Điều, tách thành 4.167 đoạn cấp Khoản, và bộ truy xuất lai có reranker đạt Hit@5 là 0,904 trên 146 câu hỏi. Bạn Hùng đã đồng ý và em sẽ ghi công rõ trong báo cáo. Phần mã nguồn riêng của khoá luận nằm trong kho vn-legal-verify: em đã hoàn thành 12 hạng mục gồm khung dữ liệu cho bộ test có kiểm hợp lệ, chia tập và đóng băng; ba cấu hình B0, B1, B1+; bộ chạy có thể chạy tiếp khi hết quota API và chặn chạy tập khoá nếu tập này bị sửa; và bộ chấm 4 tầng. Toàn bộ 148 bài kiểm thử tự động đều đạt. Em cũng đã lọc được 418 câu gốc có nhãn điều luật cho bộ test.");
}

// ---------- 10. Tiến độ so với kế hoạch Khoa ----------
{
  const s = contentSlide("Đánh giá tiến độ so với kế hoạch của Khoa", "Đã qua 11/25 tuần (44% thời gian thực hiện); mốc nộp 23/01/2027 giữ nguyên");
  const t0 = Date.UTC(2026, 7, 6), t1 = Date.UTC(2027, 2, 6), X0 = 0.9, X1 = 12.4;
  const px = (y, m, d) => X0 + (Date.UTC(y, m - 1, d) - t0) / (t1 - t0) * (X1 - X0);
  const yAxis = 2.75;
  s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x: X0, y: yAxis - 0.09, w: X1 - X0, h: 0.18, rectRadius: 0.09, fill: { color: "E5E7EB" }, line: { color: "E5E7EB" } });
  s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x: X0, y: yAxis - 0.09, w: px(2026, 10, 21) - X0, h: 0.18, rectRadius: 0.09, fill: { color: C.blue }, line: { color: C.blue } });
  const marks = [
    [2026, 8, 6, "06/08\nBắt đầu", true], [2026, 9, 23, "16–30/09\nGiữa kỳ (Khoa)", true], [2026, 10, 21, "21/10\nHôm nay", true],
    [2026, 11, 30, "30/11\nĐóng băng bộ test", false], [2027, 1, 23, "13–23/01\nNộp cuối kỳ", false], [2027, 2, 17, "15–20/02\nPhản biện", false], [2027, 3, 3, "01–06/03\nBảo vệ", false],
  ];
  marks.forEach(([y, m, d, label, past], i) => {
    const x = px(y, m, d);
    const today = label.includes("Hôm nay");
    s.addShape(pres.shapes.OVAL, { x: x - 0.14, y: yAxis - 0.14, w: 0.28, h: 0.28, fill: { color: today ? C.red : (past ? C.navy : C.white) }, line: { color: today ? C.red : C.navy, width: 2 } });
    const up = i % 2 === 0;
    s.addText(label, { x: x - 0.9, y: up ? yAxis - 0.95 : yAxis + 0.22, w: 1.8, h: 0.7, fontFace: FONT, fontSize: 11.5, bold: today, color: today ? C.red : C.ink, align: "center", valign: up ? "bottom" : "top", margin: 0, isTextBox: true });
  });
  const head = ["Mốc theo đề cương", "Nội dung", "Tình trạng"].map(t => ({ text: t, options: { bold: true, color: C.white, fill: { color: C.navy } } }));
  const st = (t, kind) => ({ text: t, options: { bold: true, color: { ok: C.green, part: C.amber, adj: C.blue }[kind], fill: { color: { ok: C.greenBg, part: C.amberBg, adj: C.pale }[kind] } } });
  const rows = [
    [{ text: "08–09/2026 (M1–M2)" }, { text: "Thiết kế nghiên cứu, PoC đầu-cuối" }, st("Hoàn thành", "ok")],
    [{ text: "10/2026 (M3)" }, { text: "Kho luật, truy xuất, baseline, bộ chấm" }, st("Phần lớn — B2 dời sang 12/2026", "part")],
    [{ text: "11/2026 (M4)" }, { text: "Bộ test 100 case, đóng băng trước 30/11" }, st("Điều chỉnh", "adj")],
    [{ text: "12/2026 (M5–M6)" }, { text: "B2, B3, B4; thực nghiệm chính, ablation" }, st("Điều chỉnh", "adj")],
    [{ text: "01/2027 (M7)" }, { text: "Viết và nộp báo cáo trước 23/01/2027" }, st("Giữ nguyên", "ok")],
  ];
  s.addTable([head, ...rows], { x: 0.6, y: 3.85, w: 8.1, colW: [2.2, 3.6, 2.3], fontFace: FONT, fontSize: 12.5, color: C.ink, border: { type: "solid", color: "BFDBFE", pt: 0.75 }, rowH: 0.48, valign: "middle", margin: 0.06 });
  card(s, 8.95, 3.85, 3.7, 2.9, { fill: C.white, line: C.navy, lineW: 1.25 });
  text(s, "Tự đánh giá", 9.1, 3.95, 3.4, 0.4, { size: 15, bold: true, color: C.navy });
  s.addText(bullets([
    [{ text: "Vượt: ", bold: true, color: C.green }, { text: "hạ tầng, truy xuất, bộ chấm" }],
    [{ text: "Chậm ~1 tháng: ", bold: true, color: C.amber }, { text: "bộ test chính thức (0/100 case), B2–B4 chưa bắt đầu" }],
    [{ text: "Bù: ", bold: true, color: C.blue }, { text: "tháng 11 dồn cho bộ test, tháng 12 cho B2–B4" }],
  ], 12.5), { x: 9.05, y: 4.38, w: 3.5, h: 2.3, fontFace: FONT, valign: "top", margin: 0.05, isTextBox: true });
  s.addNotes("Về tiến độ so với kế hoạch của Khoa: thời gian thực hiện là từ 06/08/2026 đến 23/01/2027, đến hôm nay em đã đi được 11 trên 25 tuần, khoảng 44% thời gian. Mốc báo cáo giữa kỳ của Khoa là 16 đến 30/9, và báo cáo hôm nay là phần báo cáo đó. Phía sau là mốc đóng băng bộ test 30/11 em tự đặt, nộp cuối kỳ 13 đến 23/01, gặp phản biện giữa tháng 2 và bảo vệ đầu tháng 3. So với kế hoạch trong đề cương: phần thiết kế và PoC đã xong; tháng 10 xong phần lớn — kho luật, truy xuất, baseline và bộ chấm — nhưng B2 dời sang tháng 12. Em tự đánh giá phần hạ tầng đi nhanh hơn dự kiến nhờ kế thừa, nhưng phần lõi — bộ test chính thức và B2 đến B4 — chậm khoảng một tháng. Cách bù là tháng 11 dồn sức cho bộ test, vì việc này ít phụ thuộc code và làm song song được với Dự án Công nghệ Thông tin kết thúc ngày 21/11; tháng 12 dành cho B2 đến B4. Mốc nộp không đổi.");
}

// ---------- 11. Kế hoạch ----------
{
  const s = contentSlide("Kế hoạch từ nay đến 23/01/2027", "Ba giai đoạn: bộ test → khung đề xuất và thực nghiệm → viết và nộp");
  const phases = [
    ["Giai đoạn 1", "22/10 – 30/11/2026", "Bộ test và nền tảng", [
      "Chạy thử đầu-cuối với API thật (Gemini + DeepSeek)",
      "Danh sách 10–15 cặp quy định xung đột",
      "Soạn ~100 case theo 4 nhóm, đối chiếu văn bản gốc",
      "Người học Luật kiểm mẫu 20–30 case",
      "★ Đóng băng tập khoá trước 30/11"]],
    ["Giai đoạn 2", "01/12 – 31/12/2026", "Khung đề xuất và thực nghiệm", [
      "Cài B2 (tranh luận), B3 (kiểm chứng công cụ)",
      "Cài B4 đủ 6 khối; chỉnh trên tập dev",
      "Đo độ khớp giám khảo – người",
      "Chạy tập khoá 6 cấu hình + 4 ablation (Batch API)",
      "Phân tích lỗi E1–E5, thống kê"]],
    ["Giai đoạn 3", "01/01 – 23/01/2027", "Viết và nộp", [
      "Chương 1–3 (tuần 31/12 – 06/01)",
      "Chương 4–5, gửi Thầy góp ý (trước 13/01)",
      "Turnitin, đóng gói source_code + readme",
      "Thầy ký xác nhận (18–22/01)",
      "★ Nộp trước 23:59 ngày 23/01/2027"]],
  ];
  phases.forEach(([p, d, h, items], i) => {
    const x = 0.6 + i * 4.1;
    card(s, x, 1.65, 3.85, 5.1, { fill: C.white });
    s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x, y: 1.65, w: 3.85, h: 1.15, rectRadius: 0.1, fill: { color: i === 1 ? C.navy : C.sky }, line: { color: i === 1 ? C.navy : C.sky } });
    text(s, p + " · " + d, x + 0.15, 1.72, 3.6, 0.4, { size: 13, bold: true, color: i === 1 ? C.sky : C.blue });
    text(s, h, x + 0.15, 2.1, 3.6, 0.6, { size: 17, bold: true, color: i === 1 ? C.white : C.navy, valign: "middle" });
    s.addText(bullets(items.map(t => t.startsWith("★") ? [{ text: t, bold: true, color: C.navy }] : t), 14.5), { x: x + 0.12, y: 2.95, w: 3.6, h: 3.7, fontFace: FONT, valign: "top", margin: 0.05, isTextBox: true });
  });
  s.addNotes("Kế hoạch từ nay đến hạn nộp chia ba giai đoạn. Giai đoạn 1 đến hết tháng 11: em chạy thử đầu-cuối với API thật, lập danh sách cặp quy định xung đột, soạn khoảng 100 case theo bốn nhóm và đối chiếu với văn bản gốc, nhờ người học Luật kiểm một mẫu, và đóng băng tập khoá trước 30/11. Giai đoạn 2 là tháng 12: cài B2, B3 và B4 đủ sáu khối, chỉnh trên tập dev, đo độ khớp của giám khảo với người, rồi chạy tập khoá cho sáu cấu hình cùng bốn biến thể ablation bằng Batch API, sau đó phân tích lỗi. Giai đoạn 3 là tháng 1: viết các chương, gửi Thầy góp ý trước 13/01, kiểm tra Turnitin, đóng gói mã nguồn, xin Thầy ký xác nhận trong khoảng 18 đến 22/01 và nộp trước 23 giờ 59 ngày 23/01/2027.");
}

// ---------- 12. Rủi ro ----------
{
  const s = contentSlide("Khó khăn, rủi ro và giải pháp", "Rủi ro lớn nhất nằm ở bộ test và độ tin cậy của bộ chấm");
  const risks = [
    ["Bộ test tốn công; LTM không có câu gốc", "Soạn từ tuần 12, LLM soạn nháp + đối chiếu văn bản; ghi tỉ lệ case tự soạn vào giới hạn"],
    ["Thẩm định pháp lý", "Người học Luật kiểm độc lập mẫu 20–30 case trước khi đóng băng; báo cáo tỉ lệ đồng ý"],
    ["Quota API (≈500 lượt/ngày), chi phí", "Cache mọi lượt gọi, chạy tiếp được; lần chạy chính dùng Batch API, ước tính 15–30 USD"],
    ["Giám khảo LLM có thể sai", "Khác họ mô hình, mù cấu hình, code kiểm câu trích; đo độ khớp với người"],
    ["Kho luật là bản gốc chưa cập nhật sửa đổi", "Tránh các Điều đã bị sửa đổi khi soạn case; ghi vào giới hạn"],
    ["Bài NLLP 2026 cùng hướng", "Trích dẫn, nêu rõ khác biệt: tiếng Việt, 4 luật, tranh luận, cổng từ chối"],
  ];
  risks.forEach(([r, g], i) => {
    const col = i % 3, row = Math.floor(i / 3);
    const x = 0.6 + col * 4.1, y = 1.65 + row * 2.6;
    card(s, x, y, 3.85, 2.4, { fill: C.white });
    s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x, y, w: 3.85, h: 0.95, rectRadius: 0.1, fill: { color: C.amberBg }, line: { color: C.amberBg } });
    text(s, r, x + 0.15, y + 0.05, 3.55, 0.85, { size: 14, bold: true, color: C.amber, valign: "middle" });
    text(s, g, x + 0.15, y + 1.05, 3.55, 1.3, { size: 14 });
  });
  s.addNotes("Em xác định sáu rủi ro chính. Lớn nhất là bộ test: tốn công, và Luật Thương mại không có câu gốc nào, nên em bắt đầu soạn ngay từ tuần này và ghi rõ tỉ lệ case tự soạn vào phần giới hạn. Thứ hai là thẩm định pháp lý: em không phải người học luật, nên sẽ nhờ một người học Luật kiểm độc lập một mẫu và báo cáo tỉ lệ đồng ý. Thứ ba là giới hạn API miễn phí: mọi lượt gọi đều được cache và chạy tiếp được, lần chạy chính dùng Batch API với chi phí ước tính khoảng 15 đến 30 đô. Thứ tư là giám khảo LLM có thể sai, nên em dùng giám khảo khác họ mô hình, không cho biết cấu hình, có code kiểm câu trích và đo độ khớp với người. Thứ năm là kho luật đang là bản gốc chưa cập nhật các lần sửa đổi, em sẽ tránh các Điều đã bị sửa. Cuối cùng là bài NLLP 2026 cùng hướng, em trích dẫn và nêu rõ điểm khác biệt.");
}

// ---------- 13. Kết luận ----------
{
  const s = contentSlide("Tổng kết và đề xuất", "Nền tảng đã sẵn sàng, trọng tâm tháng 11 là bộ dữ liệu kiểm thử");
  const done = [["Thiết kế nghiên cứu", "MRQ, RQ1–RQ4, H1–H4; 6 cấu hình đáp ứng góp ý của Thầy"],
                ["PoC đầu-cuối", "Chứng minh khả thi; chỉ ra 4 điểm phải làm lại"],
                ["Hạ tầng + nền tảng", "Kho 4 luật, truy xuất Hit@5 0,904; B0/B1/B1+, bộ chấm 4 tầng, 148 test"],
                ["Kế hoạch còn lại", "Bộ test (11/2026) → B2–B4 + thực nghiệm (12/2026) → viết, nộp (01/2027)"]];
  done.forEach(([h, d], i) => {
    const col = i % 2, row = Math.floor(i / 2);
    const x = 0.9 + col * 5.9, y = 1.7 + row * 1.35;
    card(s, x, y, 5.6, 1.15);
    numberBadge(s, i + 1, x + 0.18, y + 0.33);
    text(s, h, x + 0.8, y + 0.08, 4.7, 0.42, { size: 15, bold: true, color: C.navy });
    text(s, d, x + 0.8, y + 0.48, 4.7, 0.62, { size: 12.5 });
  });
  s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x: 0.9, y: 4.55, w: 11.5, h: 1.1, rectRadius: 0.12, fill: { color: C.white }, line: { color: C.blue, width: 1.25, dashType: "dash" } });
  text(s, "Em xin ý kiến Thầy: (1) cách ánh xạ Self-RAG/CRAG → B1+, CRITIC → B3, MAD → B2 đã đáp ứng góp ý chưa; (2) Thầy có chấp nhận kết quả trung thực khi B4 chỉ vượt trội ở một số chiều không.",
    1.05, 4.6, 11.2, 1.0, { size: 14, color: C.ink, valign: "middle", italic: true });
  text(s, "Em xin trân trọng cảm ơn Thầy đã lắng nghe.", 0.6, 5.95, 12.05, 0.7, { size: 30, bold: true, color: C.blue, align: "center", valign: "middle" });
  s.addNotes("Tóm lại, đến giữa kỳ em đã hoàn thành thiết kế nghiên cứu, một PoC đầu-cuối cho thấy hướng đi khả thi và chỉ ra những điểm phải làm lại, cùng với hạ tầng và nền tảng thực nghiệm chính thức. Trọng tâm tháng 11 là bộ dữ liệu kiểm thử, tháng 12 là B2 đến B4 và thực nghiệm, tháng 1 viết và nộp. Em xin hai ý kiến của Thầy: thứ nhất, cách em ánh xạ các bài báo vào các cấu hình B1+, B2, B3 đã đáp ứng góp ý của Thầy chưa; thứ hai, nếu làm công bằng mà khung đề xuất chỉ vượt trội ở một số chiều, ví dụ từ chối an toàn và xung đột luật, thì Thầy có chấp nhận đó là kết quả của khoá luận không. Em xin cảm ơn Thầy đã lắng nghe.");
}

pres.writeFile({ fileName: OUT }).then(f => console.log("wrote", f));
