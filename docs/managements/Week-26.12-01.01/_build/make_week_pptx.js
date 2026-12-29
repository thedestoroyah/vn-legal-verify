// Sinh slide báo cáo tiến độ với GVHD, phần việc từ sau buổi 11/12 đến 28/12/2026, cùng phong cách deck giữa kỳ (Mid_Term/_build/make_pptx.js).
// Chạy: NODE_PATH=<thư mục node_modules có pptxgenjs@3.12.0> node make_week_pptx.js <out.pptx>
const path = require("path");
const pptxgen = require("pptxgenjs");

const OUT = process.argv[2] || "out.pptx";
const LOGO = path.join(__dirname, "../../Mid_Term/_build/logos.png");
const C = { navy: "2C5EAD", blue: "1591DC", sky: "C4E2F5", pale: "EAF4FC", ink: "1F2937", gray: "6B7280",
            green: "16A34A", greenBg: "DCFCE7", amber: "B45309", amberBg: "FEF3C7", red: "DC2626", redBg: "FEE2E2", white: "FFFFFF" };
const FONT = "Arial";
const FOOT = "KLTN 2026–2027 | Báo cáo tiến độ 11/12 – 28/12/2026";

const pres = new pptxgen();
pres.layout = "LAYOUT_WIDE";
pres.author = "Phạm Huỳnh Quốc Đạt";
pres.title = "Báo cáo tiến độ 11/12 – 28/12/2026";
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
  chip(s, "Phần việc từ sau buổi 11/12/2026", 0.95, 4.3, 3.6, C.navy, C.white, 0.36, 12);
  s.addText([
    { text: "BÁO CÁO TIẾN ĐỘ 11/12 – 28/12/2026 — KHOÁ LUẬN TỐT NGHIỆP", options: { bold: true, color: C.navy, breakLine: true } },
    { text: "Trường Đại học Tôn Đức Thắng", options: { bold: true, color: C.navy } }, { text: " | Khoa Công nghệ Thông tin", options: { breakLine: true } },
    { text: "Sinh viên thực hiện: ", options: { bold: true, color: C.navy } }, { text: "52300098 – Phạm Huỳnh Quốc Đạt", options: { breakLine: true } },
    { text: "Giảng viên hướng dẫn: ", options: { bold: true, color: C.navy } }, { text: "PGS.TS. Lê Anh Cường" },
  ], { x: 0.95, y: 4.95, w: 7.4, h: 1.5, fontFace: FONT, fontSize: 13, color: C.ink, paraSpaceAfter: 4, margin: 0, isTextBox: true });
  const layers = [["Đã chấm và kiểm định", "10 cấu hình × 122 tình huống"], ["Đã thử mô hình thứ hai", "gpt-oss-120b, 4 cấu hình"], ["Khoá luận đủ 6 chương", "đã dựng docx theo mẫu của Khoa"]];
  layers.forEach(([h, d], i) => {
    const x = 8.75 + i * 0.3, y = 3.0 + i * 1.05;
    s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x, y, w: 3.35, h: 0.9, rectRadius: 0.1, fill: { color: i === 2 ? C.navy : C.white },
      line: { color: C.blue, width: 1.25 }, shadow: { type: "outer", color: "9CA3AF", blur: 4, offset: 2, angle: 90, opacity: 0.35 } });
    text(s, h, x + 0.15, y + 0.08, 3.1, 0.38, { size: 14, bold: true, color: i === 2 ? C.white : C.navy });
    text(s, d, x + 0.15, y + 0.45, 3.1, 0.35, { size: 11, color: i === 2 ? C.sky : C.gray });
  });
  s.addNotes("Kính chào Thầy. Em là Phạm Huỳnh Quốc Đạt, MSSV 52300098. Hôm 11/12 em báo cáo với Thầy là đã chạy xong tập kiểm thử nhưng chưa chấm. Hôm nay em xin báo cáo những gì đã làm từ sau buổi đó.");
}

// ---------- 2. Tổng quan ----------
{
  const s = contentSlide("Đã có kết quả cho cả bốn giả thuyết", "Hôm 11/12 em mới chạy xong, chưa chấm; nay đã chấm, kiểm định và viết xong một lượt");
  const rows = [
    ["12 – 13/12", "Chấm 1.220 câu trả lời, kiểm định H1–H4", "H1 đạt, H4 đạt một phần, H2 và H3 chưa đủ bằng chứng"],
    ["14/12", "Tách tranh luận khỏi truy xuất", "Phần lớn lợi ích đến từ đoạn trích tìm được"],
    ["21 – 22/12", "Chạy lại 4 cấu hình trên gpt-oss-120b", "Phần từ chối lặp lại, phần tranh luận thì chưa"],
    ["23/12", "Tăng số đoạn của RAG cơ bản; chấm lại phía Gemini", "Chưa rõ do số đoạn hay cách tìm; kết luận đã kiểm không đổi"],
    ["13 – 23/12", "Viết Chương 5, 6; sửa cả bài", "Đủ 6 chương"],
  ].map(r => r.map((t, j) => ({ text: t, options: { bold: j === 0, color: j === 0 ? C.navy : C.ink } })));
  s.addTable([headRow(["Thời gian", "Việc đã làm", "Kết quả"]), ...rows], tableOpts({ x: 0.6, y: 1.65, w: 12.05, colW: [1.65, 5.0, 5.4], fontSize: 14, rowH: 0.52 }));
  card(s, 0.6, 5.15, 12.05, 1.05, { fill: C.navy, line: C.navy });
  text(s, "Kết quả chắc nhất: khi tình huống thiếu dữ kiện, khung B4 ít trả lời hơn tranh luận đa tác nhân trên cả hai mô hình. Đổi lại, B4 từ chối nhầm nhiều hơn.",
    0.8, 5.2, 11.65, 0.95, { size: 16, bold: true, color: C.white, valign: "middle" });
  text(s, "Nhóm “thiếu căn cứ” ở slide 11/12 nay gọi là “thiếu dữ kiện”, vì tình huống bị xoá sự kiện quyết định chứ không thiếu điều luật.",
    0.6, 6.35, 12.05, 0.4, { size: 12.5, color: C.gray, margin: 0 });
  s.addNotes("Đây là năm việc em làm từ sau ngày 11/12. Việc đầu tiên là chấm và kiểm định đúng theo phương án đã chốt trước. Chi phí chấm là 5,53 đô la, thấp hơn mức 7 đến 11 đô la em ước hôm trước. Ba việc tiếp theo là thực nghiệm bổ sung, để trả lời những câu mà kết quả đầu tiên đặt ra. Điều em muốn Thầy nhớ nhất là dòng ở dưới: khung ít trả lời khi thiếu dữ kiện hơn, và có cái giá đi kèm. Em có đổi tên một nhóm tình huống so với lần trước, từ thiếu căn cứ thành thiếu dữ kiện.");
}

// ---------- 3. Kết quả chung ----------
{
  const s = contentSlide("B4 hơn RAG, chưa hơn tranh luận", "Tỉ lệ xử lý đúng trên 122 tình huống, mô hình Gemini; từ chối đúng chỗ cũng tính là xử lý đúng");
  s.addChart(pres.charts.BAR, [{ name: "Tỉ lệ xử lý đúng", labels: ["B0\nTrực tiếp", "B1\nRAG cơ bản", "B1+\nTự phản tỉnh", "B2\nTranh luận", "B3\nCông cụ", "B4\nKhung đề xuất"], values: [0.295, 0.557, 0.590, 0.770, 0.574, 0.803] }],
    barOpts({ x: 0.6, y: 1.6, w: 7.4, h: 5.1, chartColors: [C.blue, C.blue, C.blue, C.blue, C.blue, C.navy], dataLabelFormatCode: "0.0%", valAxisLabelFormatCode: "0%", showLegend: false, dataLabelFontSize: 13 }));
  [["B4 so với B1", "+24,6 điểm", "khoảng tin cậy 15,0 đến 34,4; p < 0,001", C.navy], ["B4 so với B2", "+3,3 điểm", "khoảng tin cậy −3,3 đến 9,4; p = 0,455", C.gray]].forEach(([h, n, d, col], i) => {
    const y = 1.65 + i * 1.55;
    card(s, 8.25, y, 4.4, 1.4, { fill: C.white });
    text(s, h, 8.4, y + 0.06, 4.1, 0.35, { size: 13.5, bold: true, color: C.blue });
    text(s, n, 8.4, y + 0.38, 4.1, 0.55, { size: 25, bold: true, color: col, valign: "middle" });
    text(s, d, 8.4, y + 0.95, 4.1, 0.38, { size: 12.5 });
  });
  s.addTable([headRow(["Kiểu lỗi (số câu)", "B2", "B4"]), ...[["Trả lời sai", "26", "14"], ["Từ chối nhầm", "2", "10"]].map(r => r.map((t, j) => ({ text: t, options: { align: j ? "center" : "left", bold: j > 0 } })))],
    tableOpts({ x: 8.25, y: 4.85, w: 4.4, colW: [2.4, 1.0, 1.0], fontSize: 14, rowH: 0.45 }));
  text(s, "Hai phép so sánh này là tính thêm, ngoài bốn giả thuyết đã chốt trước.", 8.25, 6.3, 4.4, 0.5, { size: 12, color: C.gray, margin: 0 });
  s.addNotes("Tính trên cả tập, khung B4 xử lý đúng khoảng 80 phần trăm, hơn RAG cơ bản gần 25 điểm. So với tranh luận đa tác nhân thì chỉ hơn 3 điểm, và khoảng tin cậy chứa số 0, nên em không nói là B4 tốt hơn. Bảng bên phải cho thấy hai cấu hình sai theo hai kiểu khác nhau. B4 trả lời sai ít hơn, nhưng từ chối nhầm nhiều hơn. Khung hợp với nơi mà trả lời sai tốn kém hơn từ chối.");
}

// ---------- 4. H1-H4 ----------
{
  const s = contentSlide("H1 đạt, H4 đạt một phần", "H2 và H3 chưa đủ bằng chứng; phương pháp chốt ngày 17/11, trước khi chạy tập kiểm thử");
  const data = [
    ["H1", "Tranh luận (B2) hơn RAG cơ bản (B1) ở 89 tình huống trả lời được", "88,8% và 64,0%", "0,001", ["Đạt", "ok"], "Phần lớn nhờ đoạn trích, xem slide 5"],
    ["H2", "Kiểm chứng bằng công cụ (B3) có ít câu trả lời chứa mệnh đề thiếu căn cứ hoặc trích dẫn sai hơn tự phản tỉnh (B1+)", "27,6% và 26,3%", "1,000", ["Chưa đủ bằng chứng", "part"], "Sửa 31/122 câu, chỉ 2 câu từ sai thành đúng"],
    ["H3", "Khối thứ bậc luật giúp B4 ở 33 tình huống xung đột", "81,8% và 84,8%", "1,000", ["Chưa đủ bằng chứng", "part"], "Khối chỉ gọi mô hình ở 9/33 tình huống"],
    ["H4", "Cổng quyết định giảm trả lời ở 33 tình huống thiếu dữ kiện, vẫn giữ độ phủ", "27,3% và 51,5%", "0,023", ["Đạt một phần", "adj"], "Độ phủ giảm 7,9 điểm, có thể tới 13,8; ngưỡng là 10"],
  ];
  s.addTable([headRow(["", "Giả thuyết", "Hai tỉ lệ được so", "p Holm", "Kết luận", "Vì sao"]),
    ...data.map(r => r.map((t, j) => Array.isArray(t) ? Object.assign(st(t[0], t[1]), { options: Object.assign(st(t[0], t[1]).options, { align: "center" }) })
      : { text: t, options: { bold: j === 0, color: j === 0 ? C.navy : C.ink, align: j === 2 || j === 3 ? "center" : "left" } }))],
    tableOpts({ x: 0.6, y: 1.65, w: 12.05, colW: [0.6, 4.0, 1.6, 0.95, 1.7, 3.2], fontSize: 13.5, rowH: 0.75 }));
  card(s, 0.6, 5.75, 12.05, 1.0, { fill: C.pale });
  text(s, "Bỏ 9 tình huống dễ tranh cãi, cả bốn kết luận giữ nguyên. “Chưa đủ bằng chứng” không có nghĩa là không có tác dụng.",
    0.75, 5.8, 11.75, 0.9, { size: 14.5, valign: "middle" });
  s.addNotes("Đây là bốn phép thử chính. H1 đạt trên Gemini. H2 không đạt vì vòng sửa chạy ở 31 câu nhưng chỉ chuyển được 2 câu từ sai thành đúng. H3 không đạt, và em thấy phép thử này yếu: khối thứ bậc chỉ được gọi ở 9 trên 33 tình huống xung đột, còn khi bỏ khối đó thì kết quả đã gần chạm trần. H4 có hai điều kiện. Điều kiện giảm trả lời thì đạt. Điều kiện giữ độ phủ thì không, vì mức giảm có thể tới gần 14 điểm, vượt ngưỡng 10 điểm em đặt trước. Hai giả thuyết không đạt em vẫn báo đúng như vậy trong khoá luận.");
}

// ---------- 5. X1, X2 ----------
{
  const s = contentSlide("Lợi ích chủ yếu đến từ đoạn trích", "Em cho RAG một lượt đọc đúng các đoạn mà ba tác nhân đã tìm, rồi so ở 89 tình huống trả lời được");
  s.addChart(pres.charts.BAR, [{ name: "Tỉ lệ xử lý đúng", labels: ["B1\nRAG cơ bản", "B1\ndùng đoạn trích của B2", "B2\nTranh luận"], values: [0.640, 0.843, 0.888] }],
    barOpts({ x: 0.6, y: 1.6, w: 6.4, h: 5.1, chartColors: [C.blue, C.navy, C.blue], dataLabelFormatCode: "0.0%", valAxisLabelFormatCode: "0%", showLegend: false, dataLabelFontSize: 14 }));
  const steps = [["Đổi đoạn trích: +20,2 điểm", "B1 dùng đoạn trích của B2 so với B1, p Holm 0,003, đạt. Bằng khoảng 80% khoảng cách giữa B2 và B1.", C.navy, C.white],
                 ["Thêm hai vòng tranh luận: +4,5 điểm", "B2 so với B1 dùng đoạn trích của B2, p Holm 0,125, không đạt. Chỉ 4 tình huống khác nhau.", C.blue, C.white],
                 ["Khi thiếu dữ kiện thì ngược lại", "B1 dùng đoạn trích của B2 vẫn trả lời 25/33 tình huống, B2 trả lời 18/33. Đọc thêm luật không giúp mô hình biết từ chối.", C.amber, C.amberBg]];
  steps.forEach(([h, d, col, fill], i) => {
    const y = 1.65 + i * 1.72;
    card(s, 7.25, y, 5.4, 1.56, { fill, line: col });
    text(s, h, 7.4, y + 0.08, 5.1, 0.42, { size: 16, bold: true, color: col });
    text(s, d, 7.4, y + 0.52, 5.1, 1.0, { size: 15 });
  });
  s.addNotes("Hôm trước, trên tập phát triển, em nói tranh luận là khối đóng góp nhiều nhất. Nhưng trong cấu hình tranh luận, mỗi tác nhân tự tìm luật, nên nó vừa có tranh luận vừa đọc gấp đôi số điều luật. Em tách ra bằng cách cho RAG một lượt đọc đúng những đoạn đó, không tranh luận. Kết quả là phần lớn khoảng cách đã được lấp. Phần còn lại, 4,5 điểm, thì chưa đủ để kết luận. Ở nhóm thiếu dữ kiện thì khác: đọc nhiều hơn lại làm mô hình trả lời nhiều hơn. Kết quả này làm yếu giả thuyết của em, nhưng em thấy cần báo với Thầy.");
}

// ---------- 6. K1, K2 ----------
{
  const s = contentSlide("Chưa tách được số đoạn với cách tìm", "Tập đoạn trích đó vừa nhiều đoạn hơn, vừa do ba truy vấn tìm ra, nên em thử tăng riêng số đoạn");
  const data = [
    ["Một truy vấn, 5 đoạn (B1)", "3,6", "67,8%", "64,0%"],
    ["Một truy vấn, 11 đoạn", "8,0", "77,3%", "71,9%"],
    ["Ba truy vấn, khoảng 11 đoạn (B1 dùng đoạn trích của B2)", "7,9", "91,2%", "83,1%"],
  ];
  s.addTable([headRow(["Cấu hình", "Số Điều đọc được", "Điều căn cứ có trong prompt", "Tỉ lệ xử lý đúng"]), ...data.map(r => r.map((t, j) => ({ text: t, options: { bold: j === 0, align: j ? "center" : "left" } })))],
    tableOpts({ x: 0.6, y: 1.65, w: 12.05, colW: [4.85, 2.1, 2.9, 2.2], fontSize: 15, rowH: 0.55 }));
  [["Tăng số đoạn: +7,9 điểm", "khoảng tin cậy 0,0 đến 16,5; p Holm 0,186"], ["Đổi sang ba truy vấn: +11,2 điểm", "khoảng tin cậy 0,0 đến 22,2; p Holm 0,186"]].forEach(([h, d], i) => {
    const x = 0.6 + i * 6.15;
    card(s, x, 4.1, 5.9, 1.1, { fill: C.white });
    text(s, h, x + 0.15, 4.15, 5.6, 0.48, { size: 17, bold: true, color: C.navy });
    text(s, d, x + 0.15, 4.65, 5.6, 0.45, { size: 14 });
  });
  card(s, 0.6, 5.4, 12.05, 0.95, { fill: C.amberBg, line: C.amber });
  text(s, "Cả hai bước đều tăng nhưng chưa bước nào có ý nghĩa thống kê. Khoá luận chỉ viết lợi ích đến từ tập đoạn trích, chưa nói do số đoạn hay do cách tìm.",
    0.75, 5.43, 11.75, 0.89, { size: 14.5, valign: "middle" });
  text(s, "Bảng này chấm bằng bản giám khảo mới nên B1 dùng đoạn trích của B2 là 83,1%, slide 5 là 84,3%. Chấm lại 4 cấu hình Gemini: nhãn đổi 9/334 câu, các kết luận đã kiểm không đổi.",
    0.6, 6.45, 12.05, 0.4, { size: 12, color: C.gray, margin: 0 });
  s.addNotes("Câu hỏi tiếp theo là vì sao tập đoạn trích đó tốt hơn. Nó nhiều đoạn hơn, và được tìm bằng ba truy vấn khác nhau. Em cho RAG cơ bản đọc 11 đoạn, xấp xỉ số đoạn của ba tác nhân. Mỗi bước đều tăng, nhưng 89 tình huống chưa đủ để khẳng định bước nào. Trước khi chạy em đoán bước thứ hai sẽ đạt, và em đoán sai. Điều thấy rõ là với cùng khoảng 8 điều luật, ba truy vấn đưa được 91 phần trăm căn cứ cần thiết vào prompt, một truy vấn chỉ được 77 phần trăm. Trong lúc làm, nhà cung cấp cập nhật giám khảo DeepSeek, nên em chấm lại phía Gemini để kiểm. Các kết luận đã kiểm không đổi. H2 và H3 em chưa kiểm lại theo cách này.");
}

// ---------- 7. M1-M3 ----------
{
  const s = contentSlide("Đổi mô hình, H1 chưa lặp lại được", "Chạy lại 4 cấu hình trên gpt-oss-120b, giữ nguyên prompt và 122 tình huống; so ở 89 tình huống trả lời được");
  const labels = ["B1", "B1 dùng đoạn trích của B2", "B2"];
  s.addChart(pres.charts.BAR, [{ name: "Gemini", labels, values: [0.640, 0.843, 0.888] }, { name: "gpt-oss-120b", labels, values: [0.506, 0.618, 0.584] }],
    barOpts({ x: 0.6, y: 1.6, w: 5.9, h: 5.1, chartColors: [C.blue, C.navy], barGapWidthPct: 45, dataLabelFormatCode: "0.0%", valAxisLabelFormatCode: "0%" }));
  const data = [
    ["B2 so với B1 (H1)", "+24,7", "+7,9", "0,754"],
    ["B1 dùng đoạn trích của B2 so với B1", "+20,2", "+11,2", "0,331"],
    ["B2 so với B1 dùng đoạn trích của B2", "+4,5", "−3,4", "0,754"],
  ];
  s.addTable([headRow(["Chênh lệch (điểm %)", "Gemini", "gpt-oss", "p Holm trên gpt-oss"]), ...data.map(r => r.map((t, j) => ({ text: t, options: { bold: j === 0, align: j ? "center" : "left" } })))],
    tableOpts({ x: 6.75, y: 1.65, w: 5.9, colW: [2.5, 1.0, 1.0, 1.4], fontSize: 14, rowH: 0.58 }));
  card(s, 6.75, 4.3, 5.9, 2.4, { fill: C.pale });
  s.addText(bullets([
    "Hai chênh lệch đầu cùng chiều với Gemini nhưng nhỏ hơn, chưa đủ ý nghĩa thống kê",
    "Em ghi là chưa lặp lại được, không coi kết quả trên Gemini là sai",
    "Mức tăng độ đúng cần kiểm lại với từng mô hình",
  ], 15), { x: 6.9, y: 4.35, w: 5.6, h: 2.3, fontFace: FONT, valign: "middle", margin: 0.05, isTextBox: true });
  s.addNotes("Mọi kết quả ở trên đều chạy trên Gemini, nên em cần biết đổi mô hình thì kết luận có còn đúng không. Em chọn gpt-oss 120b của OpenAI vì nó khác họ với cả Gemini lẫn giám khảo DeepSeek, và trọng số công khai nên người khác chạy lại được. Em không chỉnh prompt cho mô hình mới. Ở các tình huống trả lời được, tranh luận chỉ còn hơn RAG cơ bản khoảng 8 điểm, và chưa có ý nghĩa thống kê. Vì vậy em không nói tranh luận giúp ích nói chung, mà chỉ nói là đã thấy trên Gemini.");
}

// ---------- 8. M4 ----------
{
  const s = contentSlide("B4 ít trả lời khi thiếu dữ kiện hơn", "Kết quả này đúng trên cả hai mô hình; tỉ lệ trả lời ở 33 tình huống thiếu dữ kiện, càng thấp càng tốt");
  const labels = ["B1", "B1 dùng đoạn trích của B2", "B2", "B4"];
  s.addChart(pres.charts.BAR, [{ name: "Gemini", labels, values: [0.667, 0.758, 0.545, 0.273] }, { name: "gpt-oss-120b", labels, values: [0.697, 0.697, 0.727, 0.424] }],
    barOpts({ x: 0.6, y: 1.6, w: 7.4, h: 5.1, chartColors: [C.blue, C.navy], barGapWidthPct: 45, dataLabelFormatCode: "0.0%", valAxisLabelFormatCode: "0%" }));
  card(s, 8.25, 1.65, 4.4, 1.35, { fill: C.navy, line: C.navy });
  text(s, "B4 so với B2: thấp hơn 27,3 điểm trên Gemini và 30,3 điểm trên gpt-oss (đạt, p Holm 0,008)", 8.4, 1.7, 4.1, 1.25, { size: 15, bold: true, color: C.white, valign: "middle" });
  text(s, "Cái giá: từ chối nhầm ở 89 tình huống trả lời được", 8.25, 3.15, 4.4, 0.62, { size: 14.5, bold: true, color: C.navy, margin: 0 });
  const data = [["B1", "9", "6"], ["B1 dùng đoạn trích của B2", "1", "2"], ["B2", "2", "0"], ["B4", "10", "12"]];
  s.addTable([headRow(["", "Gemini", "gpt-oss"]), ...data.map((r, i) => r.map((t, j) => ({ text: t, options: { bold: i === 3, align: j ? "center" : "left", color: i === 3 && j ? C.amber : C.ink } })))],
    tableOpts({ x: 8.25, y: 3.85, w: 4.4, colW: [1.8, 1.3, 1.3], fontSize: 14, rowH: 0.4 }));
  text(s, "Phần này chỉ đếm câu có trả lời hay từ chối, nên không phụ thuộc giám khảo.", 8.25, 6.05, 4.4, 0.65, { size: 13, color: C.gray, margin: 0 });
  s.addNotes("Đây là kết quả chắc nhất của khoá luận. Với 33 tình huống thiếu dữ kiện quyết định, hệ thống nên từ chối. Trên Gemini, tranh luận vẫn trả lời hơn một nửa, còn B4 chỉ khoảng một phần tư. Trên gpt-oss, hai con số là 72,7 và 42,4 phần trăm. Phép so sánh trên gpt-oss là phép thử chính, chốt trước khi chạy, và đạt. Trên Gemini nó là phép thử thăm dò. Cái giá là B4 từ chối nhầm 10 và 12 tình huống, nhiều hơn hẳn tranh luận. Con số này không cần giám khảo chấm, vì chỉ đếm câu có trả lời hay không. Vì vậy em đặt đóng góp chính của khoá luận ở đây.");
}

// ---------- 9. Khoá luận ----------
{
  const s = contentSlide("Khoá luận đã đủ 6 chương", "Từ khoảng 23.000 chữ hôm 11/12 lên khoảng 37.700 chữ; bản docx ngày 23/12 dài 107 trang");
  const chapters = [
    ["1", "Tổng quan đề tài", "sửa theo kết quả mới"], ["2", "Tổng quan tài liệu", "đọc lại, bổ sung nguồn"], ["3", "Cơ sở lý thuyết", "đọc lại, sửa các chỗ lệch"],
    ["4", "Phân tích và thiết kế khung", "sửa cho khớp mã, vẽ lại hai hình"], ["5", "Thực nghiệm và đánh giá", "viết mới phần kết quả, 5.3 – 5.11"], ["6", "Kết luận, hướng phát triển", "viết mới"],
  ];
  chapters.forEach(([n, h, d], i) => {
    const x = 0.6 + (i % 2) * 3.85, y = 1.65 + Math.floor(i / 2) * 1.2, fresh = i > 3;
    card(s, x, y, 3.65, 1.05, { fill: fresh ? C.sky : C.pale, line: fresh ? C.navy : C.blue });
    numberBadge(s, n, x + 0.15, y + 0.28, 0.48, fresh ? C.navy : C.blue);
    text(s, h, x + 0.75, y + 0.12, 2.85, 0.4, { size: 13.5, bold: true, color: C.navy });
    text(s, d, x + 0.75, y + 0.52, 2.85, 0.42, { size: 12 });
  });
  card(s, 0.6, 5.35, 7.5, 1.4, { fill: C.white });
  text(s, "Còn phải làm", 0.75, 5.4, 7.2, 0.4, { size: 15, bold: true, color: C.navy });
  text(s, "Em đọc duyệt toàn văn, sửa theo góp ý của Thầy, kiểm file bằng Microsoft Word và kiểm Turnitin.", 0.75, 5.8, 7.2, 0.9, { size: 14 });
  card(s, 8.45, 1.65, 4.2, 2.35, { fill: C.white });
  text(s, "Soát lại số liệu", 8.6, 1.72, 3.9, 0.4, { size: 15, bold: true, color: C.navy });
  text(s, "Em tính lại các con số trong bài từ kết quả gốc và sửa những câu kết luận rộng hơn phép đo.", 8.6, 2.15, 3.95, 1.8, { size: 14 });
  card(s, 8.45, 4.2, 4.2, 2.55, { fill: C.white });
  text(s, "Hỏi lại 14 tình huống dễ tranh cãi", 8.6, 4.27, 3.95, 0.4, { size: 14, bold: true, color: C.navy });
  text(s, "Người học Luật đồng ý nhãn ở 11 tình huống thiếu dữ kiện và có ý kiến khác ở hai chỗ. Nhãn giữ nguyên vì đã đóng băng, bài nêu rõ ở phần giới hạn.", 8.6, 4.7, 3.95, 2.0, { size: 14 });
  s.addNotes("Hôm 11/12 em mới có nháp Chương 1 đến 4. Nay đã đủ 6 chương, có tóm tắt, abstract và danh mục, dựng thành file Word theo mẫu của Khoa. Chương 5 thêm hai mục là 5.9, tách tranh luận khỏi truy xuất, và 5.10, lặp lại trên mô hình thứ hai. Em cũng hỏi lại người học Luật về 14 tình huống mà em lo bị phản biện. Hai chỗ có ý kiến khác là tình huống người lao động gây thiệt hại cho bên thứ ba và tình huống hàng tạm nhập dự hội chợ. Tình huống đầu nằm trong tập kiểm thử, nếu đổi nhãn thì các kết luận chính cũng không đổi.");
}

// ---------- 10. Tiến độ ----------
{
  const s = contentSlide("Phần còn lại là sửa bài và nộp", "So với kế hoạch em trình bày hôm 11/12: thực nghiệm xong sớm, bản thảo xong một lượt");
  const t0 = Date.UTC(2026, 7, 6), t1 = Date.UTC(2027, 2, 6), X0 = 0.9, X1 = 12.4;
  const px = (y, m, d) => X0 + (Date.UTC(y, m - 1, d) - t0) / (t1 - t0) * (X1 - X0);
  const yAxis = 2.7;
  s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x: X0, y: yAxis - 0.09, w: X1 - X0, h: 0.18, rectRadius: 0.09, fill: { color: "E5E7EB" }, line: { color: "E5E7EB" } });
  s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x: X0, y: yAxis - 0.09, w: px(2026, 12, 28) - X0, h: 0.18, rectRadius: 0.09, fill: { color: C.blue }, line: { color: C.blue } });
  const marks = [
    [2026, 8, 6, "06/08\nBắt đầu", true], [2026, 9, 23, "16–30/09\nGiữa kỳ", true], [2026, 12, 11, "11/12\nBuổi trước", true], [2026, 12, 28, "28/12\nBáo cáo này", true],
    [2027, 1, 13, "13/01\nBản thảo", false], [2027, 1, 23, "23/01\nNộp cuối kỳ", false], [2027, 2, 17, "15–20/02\nPhản biện", false], [2027, 3, 3, "01–06/03\nBảo vệ", false],
  ];
  marks.forEach(([y, m, d, label, past], i) => {
    const x = px(y, m, d), today = label.includes("Báo cáo này"), up = i % 2 === 0;
    s.addShape(pres.shapes.OVAL, { x: x - 0.14, y: yAxis - 0.14, w: 0.28, h: 0.28, fill: { color: today ? C.red : (past ? C.navy : C.white) }, line: { color: today ? C.red : C.navy, width: 2 } });
    s.addText(label, { x: x - 0.9, y: up ? yAxis - 0.95 : yAxis + 0.22, w: 1.8, h: 0.7, fontFace: FONT, fontSize: 11.5, bold: today, color: today ? C.red : C.ink, align: "center", valign: up ? "bottom" : "top", margin: 0, isTextBox: true });
  });
  const rows = [
    [{ text: "11/12 – 23/12\nChấm và phân tích", options: { bold: true } }, st("Xong ngày 13/12, làm thêm ba thực nghiệm bổ sung", "ok"), { text: "Không mở thêm thực nghiệm mới" }],
    [{ text: "24/12 – 06/01\nHoàn thiện khoá luận", options: { bold: true } }, st("Đủ 6 chương, đã có docx; chưa gửi Thầy", "adj"), { text: "Gửi Thầy Chương 5, 6; nhờ người học Luật chấm 30 câu và 47 mệnh đề của tập kiểm thử" }],
    [{ text: "07/01 – 23/01\nGóp ý và nộp", options: { bold: true } }, { text: "Chưa đến hạn" }, { text: "Gửi bản đầy đủ trước 13/01; Turnitin; Thầy ký 18–22/01; nộp trước 23:59 ngày 23/01" }],
  ];
  s.addTable([headRow(["Kế hoạch hôm 11/12", "Đến nay", "Việc tiếp theo"]), ...rows], tableOpts({ x: 0.6, y: 3.85, w: 12.05, colW: [2.75, 4.1, 5.2], fontSize: 14, rowH: 0.72 }));
  s.addNotes("Em dùng lại ba giai đoạn đã trình bày hôm 11/12. Giai đoạn một xong từ ngày 13/12, sớm khoảng mười ngày, nên em làm thêm ba thực nghiệm bổ sung. Giai đoạn hai đã đi được phần lớn, việc còn nợ là gửi Thầy Chương 5 và 6. Từ nay em không mở thêm thực nghiệm, chỉ sửa bài. Có một phép đo em làm lại: độ khớp giữa giám khảo và người. Số em báo hôm trước đo trên tập phát triển và chưa đủ vững, nên em nhờ người học Luật chấm một mẫu của tập kiểm thử rồi thay bằng số mới.");
}

// ---------- 11. Rủi ro ----------
{
  const s = contentSlide("Những điểm hội đồng có thể hỏi", "Em nêu trước để Thầy góp ý cách trình bày trong khoá luận");
  const risks = [
    ["Lợi ích của tranh luận chưa lặp lại", "Nêu thẳng ở Chương 5, 6 và tóm tắt. Đóng góp chính đặt ở phần từ chối"],
    ["B4 từ chối nhầm 10/89 và 12/89", "Luôn trình bày kèm kết quả từ chối. Hướng sửa: phản biện phân biệt dữ kiện quyết định với thông tin phụ"],
    ["Hai trong sáu khối chưa thấy tác dụng", "Báo là chưa đủ bằng chứng, nêu lý do phép thử còn yếu, không bỏ khối sau khi thấy kết quả"],
    ["H4 nhạy với cách gán nhãn", "Bỏ 11 tình huống dễ tranh cãi thì p = 0,063. Người học Luật cho rằng cả 11 đều thiếu dữ kiện"],
    ["Giám khảo là một mô hình", "Kết quả từ chối không cần giám khảo. Phần còn lại đang nhờ người học Luật chấm để đo độ khớp"],
    ["Tập kiểm thử chỉ có 122 tình huống", "Chỉ thấy được chênh lệch lớn. Em dùng kiểm định theo cụm và báo khoảng tin cậy"],
  ];
  risks.forEach(([r, g], i) => {
    const x = 0.6 + (i % 3) * 4.1, y = 1.65 + Math.floor(i / 3) * 2.6;
    card(s, x, y, 3.85, 2.4, { fill: C.white });
    s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x, y, w: 3.85, h: 0.85, rectRadius: 0.1, fill: { color: C.amberBg }, line: { color: C.amberBg } });
    text(s, r, x + 0.15, y + 0.05, 3.55, 0.75, { size: 14.5, bold: true, color: C.amber, valign: "middle" });
    text(s, g, x + 0.15, y + 0.95, 3.55, 1.4, { size: 15 });
  });
  s.addNotes("Em nghĩ câu khó nhất là: tên đề tài có tranh luận đa tác nhân, mà lợi ích của tranh luận lại chưa lặp lại trên mô hình khác. Em trả lời bằng số liệu: phần lặp lại được là phần từ chối, trong đó vai phản biện và cổng quyết định có tác dụng. Câu thứ hai là vì sao giữ hai khối chưa thấy tác dụng. Khung và phép thử được chốt trước, nên em báo khung như đã thiết kế. Nếu Thầy thấy còn điểm nào hội đồng hay hỏi, em xin Thầy chỉ thêm.");
}

// ---------- 12. Xin ý kiến ----------
{
  const s = contentSlide("Em xin góp ý và lịch hẹn của Thầy", "Ba việc em cần Thầy cho ý kiến để giữ mốc 13/01 và 18–22/01");
  const asks = [
    ["Cách phát biểu đóng góp chính", "Em định viết: khung giảm việc trả lời khi thiếu dữ kiện, đổi bằng một phần độ phủ. Thầy thấy đặt trọng tâm như vậy đã ổn chưa?"],
    ["Góp ý Chương 5 và 6", "Em xin gửi Thầy hai chương này trong tuần. Thầy tiện nhận qua mail hay ELIT?"],
    ["Lịch gửi bản thảo và ký xác nhận", "Em dự kiến gửi bản đầy đủ trước 13/01/2027 và xin Thầy ký trong khoảng 18–22/01/2027."],
  ];
  asks.forEach(([h, d], i) => {
    const y = 1.65 + i * 1.45;
    card(s, 0.9, y, 11.5, 1.28);
    numberBadge(s, i + 1, 1.1, y + 0.4);
    text(s, h, 1.8, y + 0.08, 10.4, 0.42, { size: 17, bold: true, color: C.navy });
    text(s, d, 1.8, y + 0.5, 10.4, 0.75, { size: 15 });
  });
  text(s, "Em xin trân trọng cảm ơn Thầy đã lắng nghe.", 0.6, 6.1, 12.05, 0.7, { size: 26, bold: true, color: C.blue, align: "center", valign: "middle" });
  s.addNotes("Em xin Thầy ba việc. Quan trọng nhất là việc đầu: em đặt trọng tâm vào phần từ chối, không phải vào mức tăng độ đúng của tranh luận. Nếu Thầy thấy cách đặt này chưa ổn thì sửa bây giờ vẫn kịp. Hai việc sau là lịch gửi bài và lịch ký. Em cảm ơn Thầy.");
}

pres.writeFile({ fileName: OUT }).then(f => console.log("wrote", f));
