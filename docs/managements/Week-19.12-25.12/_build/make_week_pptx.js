// Sinh slide báo cáo tiến độ 19/12 – 25/12/2026, cùng phong cách deck giữa kỳ (Mid_Term/_build/make_pptx.js).
// Chạy: NODE_PATH=<thư mục node_modules có pptxgenjs@3.12.0> node make_week_pptx.js <out.pptx>
const path = require("path");
const pptxgen = require("pptxgenjs");

const OUT = process.argv[2] || "out.pptx";
const LOGO = path.join(__dirname, "../../Mid_Term/_build/logos.png");
const C = { navy: "2C5EAD", blue: "1591DC", sky: "C4E2F5", pale: "EAF4FC", ink: "1F2937", gray: "6B7280",
            green: "16A34A", greenBg: "DCFCE7", amber: "B45309", amberBg: "FEF3C7", red: "DC2626", redBg: "FEE2E2", white: "FFFFFF" };
const FONT = "Arial";
const FOOT = "KLTN 2026–2027 | Báo cáo tiến độ tuần 19/12 – 25/12/2026";

const pres = new pptxgen();
pres.layout = "LAYOUT_WIDE";
pres.author = "Phạm Huỳnh Quốc Đạt";
pres.title = "Báo cáo tiến độ tuần 19/12 – 25/12/2026";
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




const barOpts = (o) => Object.assign({ barDir: "col", barGrouping: "clustered", showValue: true, dataLabelFontSize: 12, dataLabelColor: C.ink, dataLabelFontFace: FONT,
  catAxisLabelFontFace: FONT, valAxisLabelFontFace: FONT, catAxisLabelFontSize: 12.5, valAxisLabelFontSize: 10, valAxisMinVal: 0, valAxisMaxVal: 1, valAxisMajorUnit: 0.2,
  valGridLine: { color: "E5E7EB", size: 0.5 }, catGridLine: { style: "none" }, showLegend: true, legendPos: "b", legendFontFace: FONT, legendFontSize: 12 }, o);
const headRow = (cols) => cols.map(t => ({ text: t, options: { bold: true, color: C.white, fill: { color: C.navy }, align: "center" } }));
const tableOpts = (o) => Object.assign({ fontFace: FONT, fontSize: 13, color: C.ink, border: { type: "solid", color: "BFDBFE", pt: 0.75 }, valign: "middle", margin: 0.06 }, o);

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
  chip(s, "Số liệu đến 23/12/2026", 0.95, 4.3, 3.2, C.navy, C.white, 0.36, 12);
  s.addText([
    { text: "BÁO CÁO TIẾN ĐỘ 19/12 – 25/12/2026 — KHOÁ LUẬN TỐT NGHIỆP", options: { bold: true, color: C.navy, breakLine: true } },
    { text: "Trường Đại học Tôn Đức Thắng", options: { bold: true, color: C.navy } }, { text: " | Khoa Công nghệ Thông tin", options: { breakLine: true } },
    { text: "Sinh viên thực hiện: ", options: { bold: true, color: C.navy } }, { text: "52300098 – Phạm Huỳnh Quốc Đạt", options: { breakLine: true } },
    { text: "Giảng viên hướng dẫn: ", options: { bold: true, color: C.navy } }, { text: "PGS.TS. Lê Anh Cường" },
  ], { x: 0.95, y: 4.95, w: 7.4, h: 1.5, fontFace: FONT, fontSize: 13, color: C.ink, paraSpaceAfter: 4, margin: 0, isTextBox: true });
  const layers = [["Mô hình sinh thứ hai", "gpt-oss-120b, 4 cấu hình × 122"], ["Phần từ chối lặp lại", "lợi ích của tranh luận thì chưa"], ["Khoá luận 107 trang", "đã sửa một lượt cả 6 chương"]];
  layers.forEach(([h, d], i) => {
    const x = 8.75 + i * 0.3, y = 3.0 + i * 1.05;
    s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x, y, w: 3.35, h: 0.9, rectRadius: 0.1, fill: { color: i === 2 ? C.navy : C.white },
      line: { color: C.blue, width: 1.25 }, shadow: { type: "outer", color: "9CA3AF", blur: 4, offset: 2, angle: 90, opacity: 0.35 } });
    text(s, h, x + 0.15, y + 0.08, 3.1, 0.38, { size: 14, bold: true, color: i === 2 ? C.white : C.navy });
    text(s, d, x + 0.15, y + 0.45, 3.1, 0.35, { size: 11, color: i === 2 ? C.sky : C.gray });
  });
  s.addNotes("Kính chào Thầy. Em là Phạm Huỳnh Quốc Đạt, MSSV 52300098. Em xin báo cáo tiến độ khoá luận tuần 19/12 đến 25/12, số liệu tính đến 23/12. Tuần này em trả lời một câu hỏi: các kết luận của khoá luận có còn đúng khi đổi sang mô hình khác không.");
}

// ---------- 2. Tổng quan ----------
{
  const s = contentSlide("Phần từ chối vẫn đúng khi đổi mô hình", "Lợi ích của tranh luận ở tình huống trả lời được thì chưa lặp lại trên mô hình thứ hai");
  const stats = [["42,4%", "B4 trả lời khi thiếu dữ kiện trên gpt-oss-120b; B2 là 72,7%"], ["12/89", "tình huống trả lời được bị B4 từ chối nhầm; B2 không từ chối câu nào"],
                 ["9/334", "nhãn suy luận đổi khi chấm lại bằng giám khảo mới"], ["107", "trang khoá luận, dựng theo template của Khoa"]];
  stats.forEach(([n, d], i) => {
    const x = 0.6 + i * 3.06;
    card(s, x, 1.65, 2.88, 1.6, { fill: C.pale });
    text(s, n, x, 1.72, 2.88, 0.75, { size: 32, bold: true, color: C.navy, align: "center", valign: "middle", margin: 0 });
    text(s, d, x + 0.1, 2.48, 2.68, 0.72, { size: 12, align: "center", margin: 0 });
  });
  card(s, 0.6, 3.5, 6.9, 3.25, { fill: C.white });
  text(s, "Việc đã làm", 0.8, 3.6, 6.5, 0.42, { size: 17, bold: true, color: C.navy });
  s.addText(bullets([
    [{ text: "21–22/12: ", bold: true }, { text: "chạy và chấm mô hình sinh thứ hai" }],
    [{ text: "22/12: ", bold: true }, { text: "tính lại số liệu, sửa 6 chương, dựng docx" }],
    [{ text: "23/12: ", bold: true }, { text: "chạy B1 với k = 11, chấm lại phía Gemini" }],
    [{ text: "23/12: ", bold: true }, { text: "nháp hỏi đáp và dàn ý slide bảo vệ" }],
  ], 15.5), { x: 0.8, y: 4.1, w: 6.55, h: 2.55, fontFace: FONT, valign: "top", margin: 0.05, isTextBox: true });
  card(s, 7.75, 3.5, 4.9, 3.25, { fill: C.white, line: C.navy });
  text(s, "Quyết định của em", 7.95, 3.6, 4.5, 0.42, { size: 17, bold: true, color: C.navy });
  s.addText(bullets([
    "Đặt đóng góp chính ở phần từ chối khi thiếu dữ kiện",
    "Đưa B4 v2 vào hướng phát triển, không làm trong khoá luận này",
    "Đổi tên nhóm \"thiếu căn cứ\" thành \"thiếu dữ kiện\"",
  ], 15), { x: 7.95, y: 4.1, w: 4.55, h: 2.55, fontFace: FONT, valign: "top", margin: 0.05, isTextBox: true });
  s.addNotes("Kết quả quan trọng nhất của tuần: khi thiếu dữ kiện, khung B4 vẫn ít trả lời hơn tranh luận đa tác nhân B2, trên cả hai mô hình. Đổi lại, B4 từ chối nhầm một phần tình huống trả lời được. Còn việc B2 hơn RAG cơ bản B1 thì trên mô hình thứ hai em chưa thấy rõ. Vì vậy em đặt đóng góp chính của khoá luận ở phần từ chối. B4 phiên bản hai em không làm nữa, để ở hướng phát triển. Tên nhóm em đổi thành thiếu dữ kiện, vì các tình huống này bị xoá sự kiện quyết định chứ không thiếu điều luật.");
}

// ---------- 3. Mô hình sinh thứ hai ----------
{
  const s = contentSlide("Em chạy lại 4 cấu hình trên gpt-oss-120b", "Để biết kết luận có phụ thuộc vào Gemini không; phép so sánh và cách đọc chốt trước khi chạy");
  const rows = [
    ["Mô hình sinh", "gemini-3.1-flash-lite", "gpt-oss-120b (OpenAI, trọng số mở), qua DeepInfra"],
    ["Cấu hình", "10", "4: B1, B1 đọc rộng, B2, B4"],
    ["Tập kiểm thử", "122 tình huống", "Giữ nguyên 122 tình huống"],
    ["Prompt, truy xuất, k, τ", "k = 5, τ = 0", "Giữ nguyên, không chỉnh theo mô hình mới"],
    ["Thời gian chạy", "09/12 – 11/12", "21/12 21:23 – 22/12 14:21, không câu nào hỏng"],
    ["Chi phí sinh", "khoảng 82.000 đồng, gồm cả B1 đọc rộng", "khoảng 0,34 USD"],
    ["Giám khảo DeepSeek", "Bản cũ, 5,53 USD", "Bản mới, 1,92 USD"],
  ].map(r => r.map((t, j) => ({ text: t, options: { bold: j === 0, color: j === 0 ? C.navy : C.ink } })));
  s.addTable([headRow(["", "Lần chạy chính", "Lần chạy lặp lại"]), ...rows], tableOpts({ x: 0.6, y: 1.65, w: 12.05, colW: [2.75, 3.3, 6.0], fontSize: 14, rowH: 0.45 }));
  card(s, 0.6, 5.55, 12.05, 1.2, { fill: C.amberBg, line: C.amber });
  text(s, "Nhà cung cấp cập nhật giám khảo trong khoảng 14/12–21/12 và không cho chọn lại bản cũ. Bốn cấu hình mới cùng chấm bằng bản mới nên so với nhau được. Phía Gemini em đã chấm lại để kiểm (slide 7).",
    0.75, 5.6, 11.75, 1.1, { size: 14, valign: "middle" });
  s.addNotes("Mọi kết quả trước đây đều chạy trên Gemini, nên em cần biết kết luận có đứng được trên mô hình khác không. Em chọn gpt-oss 120b vì nó khác họ với cả Gemini lẫn giám khảo DeepSeek, và trọng số công khai nên người khác chạy lại được. Em không chỉnh prompt cho mô hình mới. B1 đọc rộng là RAG một lượt, nhưng đọc đúng tập đoạn trích mà ba tác nhân của B2 đã tìm. Lần chạy mất khoảng 17 giờ. Có một việc ngoài dự kiến: giám khảo DeepSeek bị nhà cung cấp cập nhật giữa hai đợt chấm. Em xử lý bằng cách chấm lại phía Gemini, lát nữa em trình bày.");
}

// ---------- 4. M4: từ chối ----------
{
  const s = contentSlide("B4 ít trả lời khi thiếu dữ kiện hơn", "Tỉ lệ trả lời ở 33 tình huống thiếu dữ kiện, càng thấp càng tốt; M4 đạt với p Holm 0,008");
  const labels = ["B1", "B1 đọc rộng", "B2", "B4"];
  s.addChart(pres.charts.BAR, [{ name: "Gemini", labels, values: [0.667, 0.758, 0.545, 0.273] }, { name: "gpt-oss-120b", labels, values: [0.697, 0.697, 0.727, 0.424] }],
    barOpts({ x: 0.6, y: 1.6, w: 7.4, h: 5.1, chartColors: [C.blue, C.navy], dataLabelFormatCode: "0.0%", valAxisLabelFormatCode: "0%" }));
  text(s, "Cái giá: từ chối nhầm ở 89 tình huống trả lời được", 8.25, 1.65, 4.4, 0.7, { size: 15, bold: true, color: C.navy });
  const data = [["B1", "9/89", "6/89"], ["B1 đọc rộng", "1/89", "2/89"], ["B2", "2/89", "0/89"], ["B4", "10/89", "12/89"]];
  s.addTable([headRow(["", "Gemini", "gpt-oss"]), ...data.map((r, i) => r.map((t, j) => ({ text: t, options: { bold: i === 3, align: j ? "center" : "left", color: i === 3 && j ? C.amber : C.ink } })))],
    tableOpts({ x: 8.25, y: 2.4, w: 4.4, colW: [1.8, 1.3, 1.3], fontSize: 14, rowH: 0.42 }));
  card(s, 8.25, 4.85, 4.4, 1.9, { fill: C.pale });
  text(s, "Trên cả 122 tình huống, B4 cao hơn B2 0,033 (Gemini) và 0,066 (gpt-oss). Cả hai chênh lệch chưa có ý nghĩa thống kê.", 8.4, 4.9, 4.1, 1.8, { size: 14.5, valign: "middle" });
  s.addNotes("Đây là kết quả chắc nhất. Với 33 tình huống thiếu dữ kiện, hệ thống nên từ chối. Trên Gemini, B2 vẫn trả lời hơn một nửa, B4 chỉ còn khoảng một phần tư. Trên gpt-oss, B2 trả lời 72,7 phần trăm, B4 trả lời 42,4 phần trăm. Phép so sánh này đã chốt trước và đạt. Bảng bên phải là cái giá: B4 từ chối nhầm 10 tình huống trên Gemini và 12 trên gpt-oss. Vì được phần này mất phần kia, nên tính chung cả tập, B4 chưa hơn B2 một cách chắc chắn. Khoá luận viết đúng như vậy.");
}

// ---------- 5. M1-M3 ----------
{
  const s = contentSlide("Tranh luận chưa cho lợi ích tương tự", "Tỉ lệ xử lý đúng ở 89 tình huống trả lời được; M1, M2, M3 đều không đạt trên gpt-oss-120b");
  const labels = ["B1", "B1 đọc rộng", "B2"];
  s.addChart(pres.charts.BAR, [{ name: "Gemini", labels, values: [0.640, 0.843, 0.888] }, { name: "gpt-oss-120b", labels, values: [0.506, 0.618, 0.584] }],
    barOpts({ x: 0.6, y: 1.6, w: 5.3, h: 5.1, chartColors: [C.blue, C.navy], dataLabelFormatCode: "0.00" }));
  const data = [
    ["M1", "B2 với B1", "+0,079\n[−0,048; 0,202]", "0,754", "+0,247"],
    ["M2", "B2 với B1 đọc rộng", "−0,034\n[−0,129; 0,054]", "0,754", "+0,045"],
    ["M3", "B1 đọc rộng với B1", "+0,112\n[−0,011; 0,233]", "0,331", "+0,202"],
  ];
  s.addTable([headRow(["Mã", "So sánh", "Chênh lệch trên gpt-oss", "p Holm", "Trên Gemini"]), ...data.map(r => r.map((t, j) => ({ text: t, options: { bold: j === 0, align: j === 1 ? "left" : "center" } })))],
    tableOpts({ x: 6.15, y: 1.65, w: 6.5, colW: [0.6, 2.0, 1.9, 0.9, 1.1], rowH: 0.65 }));
  card(s, 6.15, 4.75, 6.5, 2.0, { fill: C.pale });
  s.addText(bullets([
    "M1 và M3 cùng chiều với Gemini nhưng nhỏ hơn, khoảng tin cậy chứa 0",
    "Em ghi là chưa lặp lại được, không coi kết quả trên Gemini là sai",
  ], 14.5), { x: 6.3, y: 4.8, w: 6.2, h: 1.9, fontFace: FONT, valign: "middle", margin: 0.05, isTextBox: true });
  s.addNotes("Ở các tình huống trả lời được thì khác. Trên Gemini, B2 hơn B1 gần 25 điểm phần trăm, đó là giả thuyết H1. Trên gpt-oss, khoảng cách chỉ còn khoảng 8 điểm và khoảng tin cậy chứa số 0. Việc đọc rộng cũng vậy, có tăng nhưng chưa đủ chắc. Em không kết luận H1 sai, vì kết quả trên Gemini vẫn đứng. Em chỉ ghi là chưa lặp lại được trên mô hình thứ hai. Đây là điểm hội đồng có thể hỏi, nên em nêu thẳng ở Chương 5, Chương 6 và tóm tắt.");
}

// ---------- 6. K1, K2 ----------
{
  const s = contentSlide("Chưa tách được số đoạn với cách tìm", "B1 đọc rộng khác B1 ở cả hai điểm, nên em chạy thêm B1 với k = 11 trên Gemini");
  const data = [
    ["Một truy vấn, k = 5", "5,0", "3,6", "0,678", "0,640"],
    ["Một truy vấn, k = 11", "11,0", "8,0", "0,773", "0,719"],
    ["Ba truy vấn (B1 đọc rộng)", "10,7", "7,9", "0,912", "0,831"],
  ];
  s.addTable([headRow(["Cấu hình", "Số đoạn", "Số Điều", "Điều căn cứ có trong prompt", "Tỉ lệ xử lý đúng"]), ...data.map(r => r.map((t, j) => ({ text: t, options: { bold: j === 0, align: j ? "center" : "left" } })))],
    tableOpts({ x: 0.6, y: 1.65, w: 12.05, colW: [3.6, 1.6, 1.6, 2.95, 2.3], fontSize: 15, rowH: 0.55 }));
  const tests = [["K1 · Tăng số đoạn (k = 5 lên 11)", "+0,079 [0,000; 0,165]\np Holm 0,186, không đạt"], ["K2 · Đổi sang ba truy vấn, cùng số đoạn", "+0,112 [0,000; 0,222]\np Holm 0,186, không đạt"]];
  tests.forEach(([h, d], i) => {
    const x = 0.6 + i * 6.15;
    card(s, x, 4.1, 5.9, 1.3, { fill: C.white });
    text(s, h, x + 0.15, 4.15, 5.6, 0.42, { size: 15, bold: true, color: C.navy });
    text(s, d, x + 0.15, 4.57, 5.6, 0.8, { size: 14.5 });
  });
  card(s, 0.6, 5.6, 12.05, 1.15, { fill: C.amberBg, line: C.amber });
  text(s, "Em đã dự đoán K2 đạt, nhưng kết quả không như vậy. Khoá luận giữ cách viết trung tính. Đoạn cuối mục 5.9 phải viết lại ở tuần 21, vì kết quả này chưa có trong bản hiện tại.",
    0.75, 5.65, 11.75, 1.05, { size: 14.5, valign: "middle" });
  s.addNotes("Slide này trả lời câu hỏi mức tăng của B2 đến từ đâu. Phần lớn đến từ tập đoạn trích mà ba tác nhân tìm được. Nhưng tập đó vừa nhiều đoạn hơn, vừa được tìm bằng ba truy vấn khác nhau. Em cho B1 đọc 11 đoạn, xấp xỉ B1 đọc rộng, để tách hai yếu tố. Cả hai bước đều cho mức tăng dương, nhưng chưa bước nào đủ ý nghĩa thống kê. Tập phát triển từng gợi ý rằng tăng số đoạn không thêm được căn cứ nào. Trên tập kiểm thử thì có thêm, từ 0,678 lên 0,773, nên em phải sửa đoạn đó trong bài.");
}

// ---------- 7. Chấm lại và đính chính ----------
{
  const s = contentSlide("Em đính chính năm chỗ của báo cáo trước", "Tính lại từ kết quả gốc; kết luận của H1–H4 không đổi");
  const data = [
    ["Độ ổn định của giám khảo", "Nhãn suy luận lệch 0,5%, F_claim lệch 18,6%", "Tối đa 4,2% (3/72) và 39,7% (119/300), sau khi bỏ các cặp đọc lại từ cache"],
    ["Vòng sửa của B3", "Chạy ở 27/122 câu, sửa đúng 1", "Chạy ở 31/122 câu, 2 câu từ sai thành đúng"],
    ["Vì sao B2 hơn B1", "Khoảng 80% nhờ đọc gấp đôi số Điều", "Nhờ tập đoạn trích của ba tác nhân; chưa tách số đoạn với cách tìm"],
    ["Thứ hạng của B4", "Cao nhất (0,803)", "Bỏ thứ bậc đạt 0,811; B4 chưa hơn B2 có ý nghĩa thống kê"],
    ["Khối thứ bậc (H3)", "Gần như không đổi kết quả", "Chỉ gọi mô hình ở 9/33 tình huống xung đột, phép thử còn yếu"],
  ];
  s.addTable([headRow(["Nội dung", "Báo cáo 12/12 – 18/12 ghi", "Sửa thành"]), ...data.map(r => r.map((t, j) => ({ text: t, options: { bold: j === 0, color: j === 1 ? C.gray : C.ink } })))],
    tableOpts({ x: 0.6, y: 1.65, w: 12.05, colW: [2.75, 3.9, 5.4], fontSize: 13.5, rowH: 0.56 }));
  card(s, 0.6, 5.5, 12.05, 1.25, { fill: C.pale });
  text(s, "Chấm lại 4 cấu hình Gemini bằng giám khảo mới: nhãn suy luận đổi ở 9/334 lượt. B2 vẫn hơn B1 0,247 và B4 vẫn hơn B1 0,246. H2 và H3 chưa kiểm lại theo cách này.",
    0.75, 5.55, 11.75, 1.15, { size: 14.5, valign: "middle" });
  s.addNotes("Khi soát lại khoá luận, em tính lại mọi con số từ kết quả gốc và thấy năm chỗ trong báo cáo tuần trước cần sửa. Chỗ đáng chú ý nhất là độ ổn định của giám khảo. Tuần trước em tính trên mọi cặp chấm đôi, nhưng hai tiến trình dùng chung cache nên nhiều cặp chỉ là một lượt chấm đọc lại. Bỏ các cặp đó đi thì mức lệch cao hơn em đã báo. Nhãn suy luận vẫn khá ổn định, còn nhãn từng mệnh đề thì dao động nhiều, nên H2 phải đọc thận trọng. Phần dưới là lần chấm lại bằng giám khảo mới, các kết luận đã kiểm không đổi.");
}

// ---------- 8. Khoá luận ----------
{
  const s = contentSlide("Khoá luận đã có bản docx 107 trang", "Đã sửa một lượt cả 6 chương; khoảng 37.700 chữ, tuần trước khoảng 33.000");
  const chapters = [
    ["1", "Tổng quan đề tài", "~3.300 chữ", "ok"], ["2", "Tổng quan tài liệu", "~4.600 chữ", "ok"], ["3", "Cơ sở lý thuyết", "~3.500 chữ", "ok"],
    ["4", "Phân tích và thiết kế khung", "~6.500 chữ", "ok"], ["5", "Thực nghiệm và đánh giá", "~14.200 chữ; còn thêm k = 11", "part"], ["6", "Kết luận, hướng phát triển", "~1.800 chữ; còn thêm k = 11", "part"],
  ];
  chapters.forEach(([n, h, d, kind], i) => {
    const col = i % 2, row = Math.floor(i / 2);
    const x = 0.6 + col * 3.85, y = 1.65 + row * 1.12;
    card(s, x, y, 3.65, 0.98, { fill: STATUS[kind][1], line: STATUS[kind][0] });
    numberBadge(s, n, x + 0.15, y + 0.25, 0.48, STATUS[kind][0]);
    text(s, h, x + 0.75, y + 0.08, 2.85, 0.4, { size: 13, bold: true, color: C.navy });
    text(s, d, x + 0.75, y + 0.46, 2.85, 0.45, { size: 11.5 });
  });
  card(s, 0.6, 5.1, 7.5, 1.65, { fill: C.white });
  text(s, "Còn lại", 0.75, 5.15, 7.2, 0.4, { size: 15, bold: true, color: C.navy });
  text(s, "Viết kết quả k = 11 và lần chấm lại vào Chương 5, 6. Đọc duyệt toàn văn. Kiểm file bằng Microsoft Word.", 0.75, 5.55, 7.2, 1.15, { size: 14 });
  card(s, 8.45, 1.65, 4.2, 2.45, { fill: C.white });
  text(s, "Thay đổi chính", 8.6, 1.72, 3.9, 0.4, { size: 15, bold: true, color: C.navy });
  s.addText(bullets([
    "Thêm mục 5.9 và 5.10",
    "Viết lại nguyên nhân của H2, H3, H4 theo vết chạy",
    "Chương 6 xoay quanh phần từ chối",
  ], 13.5), { x: 8.6, y: 2.15, w: 3.95, h: 1.9, fontFace: FONT, valign: "top", margin: 0.05, isTextBox: true });
  card(s, 8.45, 4.3, 4.2, 2.45, { fill: C.white });
  text(s, "Rà lại 14 tình huống dễ tranh cãi", 8.6, 4.37, 3.95, 0.4, { size: 14, bold: true, color: C.navy });
  text(s, "Người học Luật đồng ý nhãn ở 11 tình huống thiếu dữ kiện, có ý kiến khác ở cặp L8 và cặp hội chợ. Nhãn giữ nguyên vì đã đóng băng; mục 5.11.4 nêu rõ.", 8.6, 4.78, 3.95, 1.9, { size: 13.5 });
  s.addNotes("Khoá luận đã dựng được thành file Word theo template của Khoa, 107 trang, trong đó thân bài khoảng 85 trang kể cả bảng và hình. Bốn chương đầu đã sửa xong một lượt. Chương 5 và 6 còn phải thêm kết quả k bằng 11 vừa có ngày 23/12. Mức trùng với báo cáo dự án công nghệ thông tin ở các chương cao nhất là 3,4 phần trăm. Về dữ liệu, 14 tình huống dễ tranh cãi đã được hỏi lại. Hai chỗ có ý kiến khác nhãn em nêu rõ trong phần giới hạn. Nếu nhận thêm Điều 600 ở cặp L8 thì bốn kết luận chính cũng không đổi.");
}

// ---------- 9. Tiến độ ----------
{
  const s = contentSlide("Tiến độ đang sớm khoảng một tuần", "Tuần 21/25, đã qua khoảng 83% thời gian; các mốc của Khoa giữ nguyên");
  const t0 = Date.UTC(2026, 7, 6), t1 = Date.UTC(2027, 2, 6), X0 = 0.9, X1 = 12.4;
  const px = (y, m, d) => X0 + (Date.UTC(y, m - 1, d) - t0) / (t1 - t0) * (X1 - X0);
  const yAxis = 2.75;
  s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x: X0, y: yAxis - 0.09, w: X1 - X0, h: 0.18, rectRadius: 0.09, fill: { color: "E5E7EB" }, line: { color: "E5E7EB" } });
  s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x: X0, y: yAxis - 0.09, w: px(2026, 12, 25) - X0, h: 0.18, rectRadius: 0.09, fill: { color: C.blue }, line: { color: C.blue } });
  const marks = [
    [2026, 8, 6, "06/08\nBắt đầu", true], [2026, 9, 23, "16–30/09\nGiữa kỳ", true], [2026, 12, 11, "11/12\nChạy xong", true], [2026, 12, 25, "25/12\nBáo cáo này", true],
    [2027, 1, 13, "13/01\nBản thảo", false], [2027, 1, 23, "23/01\nNộp cuối kỳ", false], [2027, 2, 17, "15–20/02\nPhản biện", false], [2027, 3, 3, "01–06/03\nBảo vệ", false],
  ];
  marks.forEach(([y, m, d, label, past], i) => {
    const x = px(y, m, d);
    const today = label.includes("Báo cáo này");
    s.addShape(pres.shapes.OVAL, { x: x - 0.14, y: yAxis - 0.14, w: 0.28, h: 0.28, fill: { color: today ? C.red : (past ? C.navy : C.white) }, line: { color: today ? C.red : C.navy, width: 2 } });
    const up = i % 2 === 0;
    s.addText(label, { x: x - 0.9, y: up ? yAxis - 0.95 : yAxis + 0.22, w: 1.8, h: 0.7, fontFace: FONT, fontSize: 11.5, bold: today, color: today ? C.red : C.ink, align: "center", valign: up ? "bottom" : "top", margin: 0, isTextBox: true });
  });
  const rows = [
    [{ text: "20 (17–23/12)" }, { text: "Viết kết quả bổ sung; lập kế hoạch mô hình thứ hai" }, st("Xong", "ok")],
    [{ text: "21 (24–30/12)" }, { text: "Chạy mô hình thứ hai; gửi Thầy Chương 5–6" }, st("Chạy xong 22/12; chưa gửi Thầy", "adj")],
    [{ text: "22 (31/12–06/01)" }, { text: "Duyệt, sửa 6 chương; dựng docx" }, st("Sửa một lượt, có docx; còn duyệt", "adj")],
    [{ text: "23 (07–13/01)" }, { text: "Gửi bản thảo đầy đủ" }, { text: "Chưa đến hạn" }],
  ];
  s.addTable([headRow(["Tuần", "Kế hoạch (cập nhật 18/12)", "Thực tế đến 23/12"]), ...rows], tableOpts({ x: 0.6, y: 3.85, w: 12.05, colW: [2.2, 5.45, 4.4], fontSize: 14, rowH: 0.55 }));
  s.addNotes("Việc của tuần 20 đã xong. Phần chạy mô hình thứ hai vốn xếp ở tuần 21, em làm xong từ ngày 22/12. File docx xếp ở tuần 22 cũng đã dựng được. Việc còn nợ của tuần 21 là gửi Thầy Chương 5 và 6. Em giữ nguyên các mốc sau, dùng khoảng thời gian sớm hơn để đọc duyệt và sửa.");
}

// ---------- 10. Kế hoạch ----------
{
  const s = contentSlide("Từ nay em chỉ hoàn thiện bản thảo", "Không mở thêm thí nghiệm mới; hạn nộp 23:59 ngày 23/01/2027");
  const phases = [
    ["Tuần 21", "24/12 – 30/12", "Gửi Thầy Chương 5–6", ["Viết kết quả k = 11 và lần chấm lại vào khoá luận", "Đọc lại toàn bộ bản thảo", "Gửi Thầy Chương 5 và 6"]],
    ["Tuần 22–23", "31/12 – 13/01", "Bản thảo đầy đủ", ["Sửa theo góp ý, kiểm docx bằng Word", "Chấm tay 30 câu của tập kiểm thử nếu kịp", "Chuẩn bị source_code, readme.txt, slide bảo vệ", "Gửi bản thảo đầy đủ trước 13/01"]],
    ["Tuần 24–25", "14/01 – 23/01", "Ký và nộp", ["Sửa theo góp ý, kiểm tra Turnitin", "Thầy ký xác nhận (18–22/01)", "Nộp trên Turnitin, hệ thống KLTN, ELIT và 03 cuốn in"]],
  ];
  phases.forEach(([p, d, h, items], i) => {
    const x = 0.6 + i * 4.1;
    card(s, x, 1.65, 3.85, 5.1, { fill: C.white });
    s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x, y: 1.65, w: 3.85, h: 1.15, rectRadius: 0.1, fill: { color: i === 0 ? C.navy : C.sky }, line: { color: i === 0 ? C.navy : C.sky } });
    text(s, p + " · " + d, x + 0.15, 1.72, 3.6, 0.4, { size: 13, bold: true, color: i === 0 ? C.sky : C.blue });
    text(s, h, x + 0.15, 2.1, 3.6, 0.6, { size: 18, bold: true, color: i === 0 ? C.white : C.navy, valign: "middle" });
    s.addText(bullets(items, 15), { x: x + 0.12, y: 2.95, w: 3.6, h: 3.7, fontFace: FONT, valign: "top", margin: 0.05, isTextBox: true });
  });
  s.addNotes("Tuần 21 em viết nốt kết quả vừa có vào khoá luận, đọc lại toàn bộ và gửi Thầy Chương 5, 6. Hai tuần sau em sửa theo góp ý và gửi bản thảo đầy đủ trước 13/01. Việc chấm tay 30 câu là để đo giám khảo khớp với người đến đâu trên tập kiểm thử, em làm nếu kịp. Từ 14/01 em sửa lần cuối, kiểm tra Turnitin, xin Thầy ký rồi nộp.");
}

// ---------- 11. Rủi ro ----------
{
  const s = contentSlide("Những điểm hội đồng có thể hỏi", "Cách em xử lý từng điểm trong khoá luận và trong kế hoạch");
  const risks = [
    ["Lợi ích của tranh luận chưa lặp lại", "Nêu ở Chương 5, 6 và tóm tắt. Đóng góp chính đặt ở phần từ chối, đã lặp lại trên hai mô hình"],
    ["B4 từ chối nhầm 10/89 và 12/89", "Trình bày kèm mọi kết quả về từ chối. Hướng sửa cổng quyết định ghi ở mục 6.3"],
    ["H4 nhạy với cách gán nhãn", "Bỏ 11 tình huống dễ tranh cãi thì p = 0,063; đã khai ở mục 5.4. Phép thử chính vẫn tính trên đủ 33"],
    ["Giám khảo đổi phiên bản, chưa đo với người trên tập kiểm thử", "Chấm lại Gemini: kết luận đã kiểm không đổi. Đã có phiếu chấm mù 30 câu"],
    ["Đoạn cuối mục 5.9 không còn đúng", "Kết quả k = 11 đến ngày 23/12. Sửa ở tuần 21, trước khi gửi Thầy"],
    ["Còn khoảng 4 tuần, chưa đọc duyệt toàn văn", "Không thêm thí nghiệm. Mốc cứng: bản thảo trước 13/01, ký 18–22/01"],
  ];
  risks.forEach(([r, g], i) => {
    const col = i % 3, row = Math.floor(i / 3);
    const x = 0.6 + col * 4.1, y = 1.65 + row * 2.6;
    card(s, x, y, 3.85, 2.4, { fill: C.white });
    s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x, y, w: 3.85, h: 0.85, rectRadius: 0.1, fill: { color: C.amberBg }, line: { color: C.amberBg } });
    text(s, r, x + 0.15, y + 0.05, 3.55, 0.75, { size: 14, bold: true, color: C.amber, valign: "middle" });
    text(s, g, x + 0.15, y + 0.95, 3.55, 1.4, { size: 14 });
  });
  s.addNotes("Câu khó nhất là vì sao gọi là khung tranh luận mà lợi ích của tranh luận lại chưa lặp lại. Em trả lời bằng số liệu: phần từ chối là phần lặp lại, còn mức tăng độ đúng cần kiểm lại với từng mô hình. Câu thứ hai là B4 từ chối nhầm nhiều hơn B2, em luôn trình bày hai mặt cùng lúc. H4 thì nhạy với nhãn: bỏ 11 tình huống dễ tranh cãi, hiệu gần như giữ nguyên nhưng mất ý nghĩa thống kê, do còn ít tình huống lệch. Hai điểm cuối là việc em phải làm trong tuần 21.");
}

// ---------- 12. Xin ý kiến ----------
{
  const s = contentSlide("Em xin góp ý và lịch hẹn của Thầy", "Hai việc em cần Thầy cho ý kiến để giữ mốc 13/01 và 18–22/01");
  const asks = [
    ["Chương 5 và 6", "Em xin gửi Thầy trong tuần 21 (24–30/12). Em mong Thầy góp ý trước hết về cách phát biểu đóng góp chính ở mục 6.1: khung giảm trả lời khi thiếu dữ kiện, đổi bằng một phần độ phủ."],
    ["Lịch gửi bản thảo và ký xác nhận", "Em dự kiến gửi bản thảo đầy đủ trước 13/01/2027 và xin Thầy ký trong khoảng 18–22/01/2027."],
  ];
  asks.forEach(([h, d], i) => {
    const y = 1.75 + i * 1.95;
    card(s, 0.9, y, 11.5, 1.7);
    numberBadge(s, i + 1, 1.1, y + 0.6);
    text(s, h, 1.8, y + 0.12, 10.4, 0.45, { size: 18, bold: true, color: C.navy });
    text(s, d, 1.8, y + 0.6, 10.4, 1.0, { size: 16 });
  });
  text(s, "Em xin trân trọng cảm ơn Thầy đã lắng nghe.", 0.6, 5.85, 12.05, 0.7, { size: 28, bold: true, color: C.blue, align: "center", valign: "middle" });
  s.addNotes("Em xin Thầy hai việc. Thứ nhất, em gửi Chương 5 và 6 trong tuần 21, và mong Thầy xem trước hết cách em phát biểu đóng góp chính. Nếu cách đặt này chưa ổn thì sửa bây giờ vẫn kịp. Thứ hai, em xin lịch gửi bản thảo đầy đủ và lịch ký xác nhận. Em cảm ơn Thầy.");
}

pres.writeFile({ fileName: OUT }).then(f => console.log("wrote", f));
