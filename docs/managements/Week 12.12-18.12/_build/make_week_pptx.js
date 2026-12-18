// Sinh slide báo cáo tiến độ 12/12 – 18/12/2026, cùng phong cách deck giữa kỳ (Mid_Term/_build/make_pptx.js).
// Chạy: NODE_PATH=<thư mục node_modules có pptxgenjs@3.12.0> node make_week_pptx.js <out.pptx>
const path = require("path");
const pptxgen = require("pptxgenjs");

const OUT = process.argv[2] || "out.pptx";
const LOGO = path.join(__dirname, "../../Mid_Term/_build/logos.png");
const C = { navy: "2C5EAD", blue: "1591DC", sky: "C4E2F5", pale: "EAF4FC", ink: "1F2937", gray: "6B7280",
            green: "16A34A", greenBg: "DCFCE7", amber: "B45309", amberBg: "FEF3C7", red: "DC2626", redBg: "FEE2E2", white: "FFFFFF" };
const FONT = "Arial";
const FOOT = "KLTN 2026–2027 | Báo cáo tiến độ tuần 12/12 – 18/12/2026";

const pres = new pptxgen();
pres.layout = "LAYOUT_WIDE";
pres.author = "Phạm Huỳnh Quốc Đạt";
pres.title = "Báo cáo tiến độ tuần 12/12 – 18/12/2026";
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
  chip(s, "Tuần 19 · 11/12 – 18/12/2026", 0.95, 4.3, 3.2, C.navy, C.white, 0.36, 12);
  s.addText([
    { text: "BÁO CÁO TIẾN ĐỘ 12/12 – 18/12/2026 — KHOÁ LUẬN TỐT NGHIỆP", options: { bold: true, color: C.navy, breakLine: true } },
    { text: "Trường Đại học Tôn Đức Thắng", options: { bold: true, color: C.navy } }, { text: " | Khoa Công nghệ Thông tin", options: { breakLine: true } },
    { text: "Sinh viên thực hiện: ", options: { bold: true, color: C.navy } }, { text: "52300098 – Phạm Huỳnh Quốc Đạt", options: { breakLine: true } },
    { text: "Giảng viên hướng dẫn: ", options: { bold: true, color: C.navy } }, { text: "PGS.TS. Lê Anh Cường" },
  ], { x: 0.95, y: 4.95, w: 7.4, h: 1.5, fontFace: FONT, fontSize: 13, color: C.ink, paraSpaceAfter: 4, margin: 0, isTextBox: true });
  const layers = [["Tập kiểm thử 10/10 cấu hình", "đã chạy và chấm, 1.220 câu"], ["H1 ủng hộ, H4 một phần", "H2, H3 chưa đủ bằng chứng"], ["Khoá luận đủ 6 chương", "nháp; còn viết Kế hoạch 4"]];
  layers.forEach(([h, d], i) => {
    const x = 8.75 + i * 0.3, y = 3.0 + i * 1.05;
    s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x, y, w: 3.35, h: 0.9, rectRadius: 0.1, fill: { color: i === 2 ? C.navy : C.white },
      line: { color: C.blue, width: 1.25 }, shadow: { type: "outer", color: "9CA3AF", blur: 4, offset: 2, angle: 90, opacity: 0.35 } });
    text(s, h, x + 0.15, y + 0.08, 3.1, 0.38, { size: 14, bold: true, color: i === 2 ? C.white : C.navy });
    text(s, d, x + 0.15, y + 0.45, 3.1, 0.35, { size: 11, color: i === 2 ? C.sky : C.gray });
  });
  s.addNotes("Kính chào Thầy. Em là Phạm Huỳnh Quốc Đạt, MSSV 52300098. Em xin báo cáo kết quả khoá luận từ sau báo cáo ngày 10/12 đến hôm nay, 18/12. Số liệu em báo cáo là số liệu đến 14/12, vì kho mã và kết quả không đổi sau thời điểm đó. Kết quả chính: tập kiểm thử đã chạy xong và chấm xong cả 10 cấu hình; phân tích đăng ký trước cho H1 ủng hộ, H4 ủng hộ một phần, H2 và H3 chưa đủ bằng chứng; và khoá luận đã có nháp đủ 6 chương.");
}

// ---------- 2. Tổng quan ----------
{
  const s = contentSlide("Tổng quan kỳ báo cáo", "11/12 – 14/12: chạy xong và chấm xong tập kiểm thử, phân tích đăng ký trước, khoá luận đủ nháp 6 chương");
  const stats = [["1.220", "câu đã chạy và chấm (10 cấu hình × 122 case), 0 lỗi giám khảo"], ["0,803", "ok của B4, cao nhất (B2 0,770; B1 0,557)"], ["+0,247", "B2 hơn B1 ở ca trả lời được (H1, p Holm 0,0013)"], ["~33.000", "chữ nháp khoá luận: Chương 1–6, phần đầu, tài liệu"]];
  stats.forEach(([n, d], i) => {
    const x = 0.6 + i * 3.06;
    card(s, x, 1.65, 2.88, 1.45, { fill: i < 3 ? C.pale : C.white });
    text(s, n, x, 1.72, 2.88, 0.75, { size: 32, bold: true, color: C.navy, align: "center", valign: "middle", margin: 0 });
    text(s, d, x + 0.1, 2.48, 2.68, 0.55, { size: 12, align: "center", margin: 0 });
  });
  card(s, 0.6, 3.4, 6.9, 3.35, { fill: C.white });
  text(s, "Việc đã làm", 0.8, 3.5, 6.5, 0.42, { size: 17, bold: true, color: C.navy });
  s.addText(bullets([
    [{ text: "11/12: ", bold: true }, { text: "chạy nốt 2 ablation, tập kiểm thử đủ 10/10 cấu hình lúc 02:59" }],
    [{ text: "12–13/12: ", bold: true }, { text: "chấm 10 cấu hình bằng DeepSeek; sao lưu" }],
    [{ text: "13/12 tối: ", bold: true }, { text: "phân tích đăng ký trước, đọc tay case; điền Chương 5" }],
    [{ text: "14/12: ", bold: true }, { text: "Chương 6; Kế hoạch 4 tách tranh luận khỏi truy xuất" }],
  ], 15), { x: 0.8, y: 3.95, w: 6.55, h: 2.75, fontFace: FONT, valign: "top", margin: 0.05, isTextBox: true });
  card(s, 7.75, 3.4, 4.9, 3.35, { fill: C.greenBg, line: C.green });
  text(s, "Quyết định của em", 7.95, 3.5, 4.5, 0.42, { size: 17, bold: true, color: C.green });
  s.addText(bullets([
    [{ text: "Giữ 2 câu RECITATION ", bold: true, color: C.green }, { text: "của B0, nêu đúng nguyên nhân" }],
    [{ text: "Giữ dòng chấm ghi sau ", bold: true, color: C.green }, { text: "ở 976 câu chấm đôi, khai ở Chương 5" }],
    [{ text: "Làm thêm Kế hoạch 4 ", bold: true, color: C.green }, { text: "và dời duyệt, dựng docx sau việc làm thêm" }],
  ], 14.5), { x: 7.95, y: 3.95, w: 4.55, h: 2.75, fontFace: FONT, valign: "top", margin: 0.05, isTextBox: true });
  s.addNotes("Đây là tổng quan. Bốn con số: 1.220 câu đã chạy và chấm, tức 10 cấu hình nhân 122 case, giám khảo không hỏng lượt nào; B4 có tỉ lệ ok cao nhất, 0,803, B2 là 0,770 và B1 là 0,557; giả thuyết H1 ủng hộ, B2 hơn B1 0,247 ở ca trả lời được; và khoá luận có khoảng 33 nghìn chữ nháp, so với 23 nghìn ở báo cáo trước. Bên trái là các việc theo ngày. Bên phải là ba quyết định: giữ nguyên hai câu bị bộ lọc RECITATION chặn và nêu đúng nguyên nhân, giữ dòng chấm ghi sau ở các câu chấm đôi và khai ở Chương 5, và làm thêm một phân tích bổ sung rồi dời việc duyệt và dựng file docx sang sau đó.");
}

// ---------- 3. Chạy xong và chấm điểm ----------
{
  const s = contentSlide("Hoàn tất chạy và chấm điểm", "Tập kiểm thử (122 case, chưa từng dùng để chỉnh) × 10 cấu hình = 1.220 câu");
  const steps = [
    ["11/12 02:59", "Chạy xong 10/10", "Bỏ thứ bậc ④ (57 câu còn lại) và bỏ cổng ⑥ (122 câu); ~18 giờ chạy thực, 8.660 lượt logic"],
    ["11/12", "Kiểm toàn vẹn, sao lưu", "10 file đọc được, không dòng hỏng; vết tranh luận của 3 ablation trùng B4 ở cả 122 case"],
    ["12/12 22:25 – 13/12 02:40", "Chấm bằng DeepSeek", "Ngoài giờ cao điểm; 0 lượt hỏng, một phiên bản giám khảo; tốn 5,53 USD"],
    ["13/12 tối", "Phân tích đăng ký trước", "Holm trên 4 phép thử; đọc tay 9 case dễ tranh cãi và 10 case B2 sai; sao lưu lần 2"],
  ];
  steps.forEach(([when, h, d], i) => {
    const y = 1.6 + i * 1.3;
    card(s, 0.6, y, 7.4, 1.15, { fill: i === 0 ? C.pale : C.white });
    numberBadge(s, i + 1, 0.78, y + 0.33);
    text(s, h, 1.45, y + 0.05, 3.2, 0.4, { size: 14.5, bold: true, color: C.navy });
    text(s, when, 4.55, y + 0.07, 3.35, 0.36, { size: 11.5, bold: true, color: C.blue, align: "right" });
    text(s, d, 1.45, y + 0.45, 6.45, 0.68, { size: 12 });
  });
  card(s, 8.25, 1.6, 4.4, 2.6, { fill: C.amberBg, line: C.amber });
  text(s, "Sơ suất: chấm trùng", 8.4, 1.67, 4.1, 0.4, { size: 14.5, bold: true, color: C.amber });
  text(s, "Hai tiến trình chấm cùng ghi một file: 976/1.220 câu có hai dòng chấm. Giữ dòng ghi sau; dùng dòng đầu thì lệch dưới 0,015, kết luận không đổi. Đã khai ở Chương 5. Mặt có ích: nhãn suy luận chỉ lệch 3/639 cặp (0,5%).",
    8.4, 2.07, 4.1, 2.1, { size: 12 });
  card(s, 8.25, 4.4, 4.4, 2.35, { fill: C.white, line: C.navy, lineW: 1.25 });
  text(s, "Hai câu B0 trả về rỗng", 8.4, 4.47, 4.1, 0.4, { size: 14.5, bold: true, color: C.navy });
  text(s, "Không phải JSON hỏng như báo cáo trước: bộ lọc chống chép nguyên văn (RECITATION) của Gemini chặn khi B0 đọc lại điều luật từ trí nhớ. Chạy lại vẫn bị chặn; giữ nguyên, tính là sai.",
    8.4, 4.87, 4.1, 1.85, { size: 12 });
  s.addNotes("Em chạy nốt hai ablation sáng 11/12, xong lúc 02:59: bỏ thứ bậc còn 57 câu và bỏ cổng 122 câu. Tổng cộng 10 cấu hình, khoảng 18 giờ chạy thực và 8.660 lượt gọi logic. Em kiểm toàn vẹn: không dòng hỏng, và vết tranh luận của ba ablation trùng B4 ở cả 122 case, nên chênh lệch chỉ do khối bị tắt. Hai câu của B0 trả về rỗng; em đã sửa nhận định ở báo cáo trước: đó không phải JSON hỏng mà do bộ lọc RECITATION của Gemini, nên em giữ nguyên và nêu rõ ở Chương 5. Em chấm từ tối 12/12 đến rạng sáng 13/12, không lỗi, tốn 5,53 đô. Có một sơ suất vận hành: hai tiến trình chấm giống nhau cùng ghi một file, nên 976 trong 1.220 câu có hai dòng chấm. Em giữ dòng ghi sau, đúng quy tắc của bộ chấm, đo được dùng dòng đầu thì lệch dưới 0,015 và không kết luận nào đổi, và em đã khai ở Chương 5. Tối 13/12 em chạy phân tích đã đăng ký trước và đọc tay các case.");
}

// ---------- 4. Kết quả chính ----------
{
  const s = contentSlide("Kết quả chính trên tập kiểm thử", "ok = trả lời đúng hoặc từ chối đúng, trên 122 case; B4 cao nhất, B2 đứng sau, B0 thấp nhất");
  const labels = ["B0", "B1", "B1+", "B2", "B3", "B4", "Bỏ ②", "Bỏ ③", "Bỏ ④", "Bỏ ⑥"];
  s.addChart(pres.charts.BAR, [{ name: "ok", labels, values: [0.295, 0.557, 0.590, 0.770, 0.574, 0.803, 0.574, 0.746, 0.811, 0.779] }], {
    x: 0.6, y: 1.6, w: 8.0, h: 4.6, barDir: "col", barGrouping: "clustered", showValue: true, dataLabelFontSize: 11.5, dataLabelColor: C.ink, dataLabelFontFace: FONT, dataLabelFormatCode: "0.00",
    chartColors: [C.blue, C.blue, C.blue, C.blue, C.blue, C.navy, C.sky, C.sky, C.sky, C.sky], showLegend: false,
    catAxisLabelFontFace: FONT, valAxisLabelFontFace: FONT, catAxisLabelFontSize: 12, valAxisLabelFontSize: 10, valAxisMinVal: 0, valAxisMaxVal: 1, valAxisMajorUnit: 0.2,
    valGridLine: { color: "E5E7EB", size: 0.5 }, catGridLine: { style: "none" },
  });
  text(s, "Xanh: 5 cấu hình so sánh (B0–B3) · Xanh đậm: B4 · Xanh nhạt: bỏ khối ② tranh luận, ③ kiểm chứng, ④ thứ bậc, ⑥ cổng", 0.6, 6.25, 8.0, 0.5, { size: 11.5, italic: true, color: C.gray });
  card(s, 8.85, 1.6, 3.8, 5.15, { fill: C.white, line: C.navy, lineW: 1.25 });
  text(s, "Đọc kết quả", 9.0, 1.67, 3.5, 0.4, { size: 15, bold: true, color: C.navy });
  s.addText(bullets([
    [{ text: "B4 0,803 ", bold: true, color: C.green }, { text: "[0,736; 0,867], B2 0,770, B1 0,557" }],
    [{ text: "Bỏ tranh luận: ", bold: true }, { text: "0,803 → 0,574, khối đóng góp lớn nhất" }],
    [{ text: "B3 ≈ B1+: ", bold: true }, { text: "kiểm chứng bằng công cụ gần như không thêm" }],
    [{ text: "Bỏ thứ bậc ④ ", bold: true }, { text: "còn nhỉnh hơn B4 (0,811)" }],
    [{ text: "B4 hơn B2 ", bold: true, color: C.amber }, { text: "chỉ nhờ cổng từ chối; ở ca trả lời được B4 0,831 thấp hơn B2 0,888" }],
  ], 12.5), { x: 9.0, y: 2.1, w: 3.55, h: 4.6, fontFace: FONT, valign: "top", margin: 0.05, isTextBox: true });
  s.addNotes("Đây là tỉ lệ ok của 10 cấu hình trên 122 case, ok là trả lời đúng hoặc từ chối đúng. B4 cao nhất với 0,803; B2 là 0,770; B1 là 0,557; B0 chỉ 0,295. Ba cột xanh nhạt bên phải là các ablation. Bỏ tranh luận, ok tụt từ 0,803 xuống 0,574, bằng B3, nên tranh luận là khối đóng góp lớn nhất. B3 gần như bằng B1 cộng. Bỏ khối thứ bậc thậm chí nhỉnh hơn B4 một chút, nên khối này không có tác dụng. Điều em muốn nói thẳng là B4 hơn B2 chủ yếu nhờ cổng từ chối; nếu chỉ xét ca trả lời được thì B4 0,831 thấp hơn B2 0,888, khác biệt chưa có ý nghĩa thống kê.");
}

// ---------- 5. Bốn giả thuyết ----------
{
  const s = contentSlide("Phân tích đăng ký trước: H1–H4", "Bốn phép thử chính đăng ký từ 17/11, trước khi chạy tập kiểm thử; hiệu chỉnh Holm, α = 0,05");
  const hyps = [
    ["H1", "Tranh luận cải thiện suy luận", "B2 hơn B1 ở ca trả lời được: 0,888 so với 0,640, +0,247 [0,130; 0,366]; p Holm 0,0013", "Ủng hộ", "ok"],
    ["H2", "Kiểm chứng công cụ giảm mệnh đề lỗi", "B3 so với B1+: 0,276 so với 0,263, p Holm 1,0. Vòng sửa của B3 chỉ sửa đúng 1/27 câu", "Chưa đủ bằng chứng", "part"],
    ["H3", "Thứ bậc luật giúp ở nhóm xung đột", "B4 so với bỏ ④: 0,818 so với 0,848, p Holm 1,0. B4 còn thua B2 (0,818 so với 0,939), phần lớn do từ chối nhầm", "Chưa đủ bằng chứng", "part"],
    ["H4", "Cổng giảm trả lời nhầm, giữ độ phủ", "27,3% so với 51,5% khi bỏ cổng, p Holm 0,023; nhưng độ phủ 0,888 so với 0,966, không đạt điều kiện", "Ủng hộ một phần", "adj"],
  ];
  hyps.forEach(([code, h, d, verdict, kind], i) => {
    const col = i % 2, row = Math.floor(i / 2);
    const x = 0.6 + col * 6.2, y = 1.65 + row * 2.6;
    card(s, x, y, 5.95, 2.4, { fill: C.white, line: STATUS[kind][0], lineW: 1.5 });
    s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x, y, w: 5.95, h: 0.62, rectRadius: 0.1, fill: { color: STATUS[kind][1] }, line: { color: STATUS[kind][1] } });
    text(s, code + " · " + h, x + 0.15, y + 0.05, 4.0, 0.52, { size: 13, bold: true, color: C.navy, valign: "middle" });
    chip(s, verdict, x + 4.1, y + 0.14, 1.75, STATUS[kind][0], C.white, 0.34, 10.5);
    text(s, d, x + 0.15, y + 0.75, 5.65, 1.6, { size: 15 });
  });
  s.addNotes("Đây là bốn phép thử chính em đã đăng ký từ 17/11, trước khi chạy tập kiểm thử, hiệu chỉnh Holm. H1 ủng hộ: B2 hơn B1 ở ca trả lời được 0,247, p sau hiệu chỉnh 0,0013. H2 chưa đủ bằng chứng: kiểm chứng bằng công cụ của B3 không giảm được mệnh đề có vấn đề, vòng sửa chạy ở 27 câu và chỉ sửa đúng 1. H3 chưa đủ bằng chứng: khối thứ bậc không đổi kết quả; B4 còn thua B2 ở nhóm xung đột vì từ chối nhầm. H4 ủng hộ một phần: cổng giảm tỉ lệ trả lời ở ca thiếu căn cứ từ 51,5 xuống 27,3 phần trăm, nhưng điều kiện giữ độ phủ không đạt, vì B4 từ chối nhầm 10 trong 89 ca trả lời được. Em đọc tay 9 case dễ tranh cãi và bỏ chúng khỏi phép thử thì cả bốn kết luận không đổi.");
}

// ---------- 6. Từ chối và ablation ----------
{
  const s = contentSlide("Từ chối và thực nghiệm loại bỏ khối", "Đóng góp riêng của khung nằm ở cổng từ chối; đổi lại B4 từ chối nhầm nhiều hơn B2");
  const labels = ["B0", "B1", "B1+", "B2", "B3", "B4", "Bỏ ⑥"];
  s.addChart(pres.charts.BAR, [
    { name: "FAR: trả lời ở ca thiếu căn cứ", labels, values: [0.879, 0.667, 0.636, 0.545, 0.636, 0.273, 0.515] },
    { name: "FRR: từ chối ở ca trả lời được", labels, values: [0.022, 0.101, 0.112, 0.022, 0.135, 0.112, 0.034] },
  ], {
    x: 0.6, y: 1.6, w: 7.2, h: 4.5, barDir: "col", barGrouping: "clustered", chartColors: [C.navy, C.amber], showValue: true, dataLabelFontSize: 10.5, dataLabelColor: C.ink, dataLabelFontFace: FONT, dataLabelFormatCode: "0.00",
    showLegend: true, legendPos: "b", legendFontFace: FONT, legendFontSize: 11, catAxisLabelFontFace: FONT, valAxisLabelFontFace: FONT, catAxisLabelFontSize: 12, valAxisLabelFontSize: 10,
    valAxisMinVal: 0, valAxisMaxVal: 1, valAxisMajorUnit: 0.2, valGridLine: { color: "E5E7EB", size: 0.5 }, catGridLine: { style: "none" },
  });
  text(s, "Cả hai chỉ số càng thấp càng tốt. 33 ca thiếu căn cứ (phải từ chối), 89 ca trả lời được.", 0.6, 6.2, 7.2, 0.5, { size: 11.5, italic: true, color: C.gray });
  const head = ["B4 − bỏ khối", "ok khi bỏ", "Chênh lệch", "Thắng"].map(t => ({ text: t, options: { bold: true, color: C.white, fill: { color: C.navy }, align: "center" } }));
  const data = [["Bỏ tranh luận ②", "0,574", "+0,230", "29/5"], ["Bỏ kiểm chứng ③", "0,746", "+0,057", "7/2"], ["Bỏ thứ bậc ④", "0,811", "−0,008", "0/1"], ["Bỏ cổng ⑥", "0,779", "+0,025", "8/5"]];
  const rows = data.map((r, i) => r.map((t, j) => ({ text: t, options: { align: j ? "center" : "left", bold: j === 0 || (i === 0 && j === 2), color: i === 0 && j === 2 ? C.green : C.ink } })));
  s.addTable([head, ...rows], { x: 8.05, y: 1.6, w: 4.6, colW: [1.75, 0.95, 1.1, 0.8], fontFace: FONT, fontSize: 12, color: C.ink, border: { type: "solid", color: "BFDBFE", pt: 0.75 }, rowH: 0.45, valign: "middle", margin: 0.05 });
  card(s, 8.05, 4.0, 4.6, 2.75, { fill: C.white, line: C.navy, lineW: 1.25 });
  text(s, "Đọc kết quả", 8.2, 4.07, 4.3, 0.4, { size: 14.5, bold: true, color: C.navy });
  s.addText(bullets([
    [{ text: "B4 trả lời nhầm 27,3% ", bold: true, color: C.green }, { text: "ca thiếu căn cứ, B2 54,5%" }],
    [{ text: "Đổi lại ", bold: true, color: C.amber }, { text: "B4 từ chối nhầm 10/89, B2 chỉ 2/89" }],
    [{ text: "Tranh luận ②", bold: true }, { text: " là khối chính; ④ không tác dụng" }],
  ], 12), { x: 8.2, y: 4.47, w: 4.35, h: 2.25, fontFace: FONT, valign: "top", margin: 0.05, isTextBox: true });
  s.addNotes("Bên trái là hai chỉ số về từ chối. Cột xanh đậm là tỉ lệ trả lời ở ca thiếu căn cứ, tức trả lời lẽ ra phải từ chối. B4 chỉ trả lời nhầm 27,3 phần trăm, B2 là 54,5, B1 là 66,7. Cột cam là tỉ lệ từ chối nhầm ở ca trả lời được. B4 từ chối nhầm 11,2 phần trăm, tức 10 trong 89 ca, còn B2 chỉ 2,2 phần trăm. Đây là cái giá của cổng. Bên phải là thực nghiệm bỏ từng khối của B4: bỏ tranh luận làm ok giảm 0,230, rất rõ; bỏ kiểm chứng giảm 0,057 nhưng chưa có ý nghĩa; bỏ thứ bậc gần như không đổi; bỏ cổng giảm 0,025, nhưng cổng làm tăng hẳn khả năng từ chối ở ca thiếu căn cứ.");
}

// ---------- 7. Tranh luận hay truy xuất ----------
{
  const s = contentSlide("Tranh luận hay đọc rộng hơn? (Kế hoạch 4)", "Ngoài đăng ký trước: b1_wide = RAG một lượt đọc đúng tập Điều mà ba tác nhân B2 truy xuất");
  s.addChart(pres.charts.BAR, [{ name: "ok ở ca trả lời được (n = 89)", labels: ["B1", "b1_wide", "B2"], values: [0.640, 0.843, 0.888] }], {
    x: 0.6, y: 1.65, w: 5.0, h: 3.5, barDir: "col", barGrouping: "clustered", showValue: true, dataLabelFontSize: 13, dataLabelColor: C.ink, dataLabelFontFace: FONT, dataLabelFormatCode: "0.00",
    chartColors: [C.sky, C.blue, C.navy], showLegend: false, catAxisLabelFontFace: FONT, valAxisLabelFontFace: FONT, catAxisLabelFontSize: 13, valAxisLabelFontSize: 10,
    valAxisMinVal: 0, valAxisMaxVal: 1, valAxisMajorUnit: 0.2, valGridLine: { color: "E5E7EB", size: 0.5 }, catGridLine: { style: "none" },
  });
  text(s, "ok ở ca trả lời được (n = 89). B1 đọc 3,6 Điều, B2 đọc 7,8 Điều.", 0.6, 5.15, 5.0, 0.4, { size: 11.5, italic: true, color: C.gray });
  card(s, 0.6, 5.65, 5.0, 1.1, { fill: C.amberBg, line: C.amber });
  text(s, "Ngoài đăng ký trước: chạy sau khi đã thấy kết quả tập kiểm thử; kế hoạch duyệt trước khi chạy. b1_wide dùng prompt B1, B2 tổng hợp theo câu vai riêng.", 0.7, 5.68, 4.8, 1.05, { size: 11.5, valign: "middle" });
  card(s, 5.85, 1.65, 6.8, 1.5, { fill: C.greenBg, line: C.green });
  text(s, "X2 · Đọc rộng giúp rõ", 6.0, 1.7, 6.5, 0.4, { size: 14.5, bold: true, color: C.green });
  text(s, "b1_wide hơn B1 +0,202 [0,092; 0,310], 22/5 cụm, p Holm 0,003. Khoảng 80% mức B2 hơn B1 đến từ việc đọc gấp đôi số Điều.", 6.0, 2.1, 6.5, 1.0, { size: 12.5 });
  card(s, 5.85, 3.3, 6.8, 1.5, { fill: C.amberBg, line: C.amber });
  text(s, "X1 · Không phát hiện đóng góp riêng của tranh luận", 6.0, 3.35, 6.5, 0.4, { size: 14.5, bold: true, color: C.amber });
  text(s, "B2 hơn b1_wide chỉ +0,045 [0,011; 0,091], 4/0 cụm, p Holm 0,125; theo quy tắc chốt trước (chênh lệch dưới 0,05) là không đạt.", 6.0, 3.75, 6.5, 1.0, { size: 12.5 });
  card(s, 5.85, 4.95, 6.8, 1.8, { fill: C.white, line: C.navy, lineW: 1.25 });
  text(s, "Ở ca thiếu căn cứ, tranh luận vẫn hơn", 6.0, 5.0, 6.5, 0.4, { size: 14.5, bold: true, color: C.navy });
  text(s, "ok nhóm thiếu căn cứ: b1_wide 0,242 · B1 0,333 · B2 0,455 · B4 0,727. FAR của b1_wide 0,758, cao hơn cả B1 (0,667): đọc rộng không giúp từ chối. H1 vẫn ủng hộ nhưng phần lớn là nhờ truy xuất.",
    6.0, 5.4, 6.5, 1.3, { size: 12.5 });
  s.addNotes("Đây là câu hỏi khó nhất mà hội đồng có thể hỏi: B2 và B4 hơn B1 là nhờ tranh luận, hay chỉ vì chúng đọc gấp đôi số Điều, 7,8 so với 3,6? Em thêm cấu hình b1_wide: truy xuất một lượt, dùng prompt của B1, nhưng được cấp đúng tập đoạn trích mà ba tác nhân của B2 đã truy xuất. Kế hoạch được duyệt trước khi chạy và em chốt trước cách đọc kết quả. Kết quả: b1_wide hơn B1 0,202, rất rõ, nên khoảng 80 phần trăm lợi thế của B2 so với B1 đến từ việc đọc rộng. B2 chỉ hơn b1_wide 0,045, chưa đạt ngưỡng em đã đặt, nên em không phát hiện được đóng góp riêng của tranh luận ở ca trả lời được. Tuy vậy, ở ca thiếu căn cứ, tranh luận vẫn hơn rõ: 0,455 so với 0,242, và đọc rộng thì không giúp từ chối, tỉ lệ trả lời nhầm còn cao hơn B1. Em sẽ khai đây là phân tích bổ sung chạy sau khi thấy kết quả, và viết lại phần diễn giải H1 ở Chương 5 và 6.");
}

// ---------- 8. Viết khoá luận ----------
{
  const s = contentSlide("Viết khoá luận", "Đủ nháp 6 chương, phần đầu và tài liệu (~33.000 chữ, trước ~23.000); chưa có Kế hoạch 4");
  const chapters = [
    ["1", "Tổng quan đề tài", "~3.100 chữ", "ok"], ["2", "Tổng quan tài liệu", "~4.600 chữ", "ok"], ["3", "Cơ sở lý thuyết", "~3.400 chữ", "ok"],
    ["4", "Phân tích và thiết kế khung", "~6.500 chữ, hình 4.1–4.2", "ok"], ["5", "Thực nghiệm và đánh giá", "~10.400 chữ; Bảng 5.6–5.16, Hình 5.1–5.5; cần thêm Kế hoạch 4", "part"], ["6", "Kết luận và hướng phát triển", "~2.000 chữ; cần sửa theo Kế hoạch 4", "part"],
  ];
  chapters.forEach(([n, h, d, kind], i) => {
    const col = i % 2, row = Math.floor(i / 2);
    const x = 0.6 + col * 3.85, y = 1.65 + row * 1.12;
    card(s, x, y, 3.65, 0.98, { fill: STATUS[kind][1], line: STATUS[kind][0] });
    numberBadge(s, n, x + 0.15, y + 0.25, 0.48, STATUS[kind][0]);
    text(s, h, x + 0.75, y + 0.06, 2.85, 0.4, { size: 13, bold: true, color: C.navy });
    text(s, d, x + 0.75, y + 0.44, 2.85, 0.52, { size: 11 });
  });
  card(s, 0.6, 5.1, 7.5, 1.65, { fill: C.pale });
  text(s, "Chưa làm", 0.75, 5.15, 7.2, 0.4, { size: 14.5, bold: true, color: C.navy });
  text(s, "Viết kết quả Kế hoạch 4 vào Chương 5–6 và phần đầu; duyệt lại Chương 1–6; dựng file docx theo template của Khoa; điền chi phí Gemini thực tế và tên người học Luật ở lời cảm ơn.", 0.75, 5.55, 7.2, 1.15, { size: 12.5 });
  card(s, 8.45, 1.65, 4.2, 2.5, { fill: C.pale });
  text(s, "Phần đầu và nhất quán", 8.6, 1.72, 3.9, 0.4, { size: 14.5, bold: true, color: C.navy });
  s.addText(bullets([
    "Tóm tắt, abstract có kết quả; danh mục hình và bảng cập nhật",
    "Thống nhất tên \"tập kiểm thử\", \"tập phát triển\"; sửa RQ2 cho khớp cài đặt",
  ], 12), { x: 8.6, y: 2.12, w: 3.95, h: 2.0, fontFace: FONT, valign: "top", margin: 0.05, isTextBox: true });
  card(s, 8.45, 4.35, 4.2, 2.4, { fill: C.amberBg, line: C.amber });
  text(s, "Kiểm trùng với DACNTT", 8.6, 4.42, 3.9, 0.4, { size: 14.5, bold: true, color: C.amber });
  text(s, "Chuỗi 8 từ: Chương 5 0,1%, Chương 6 1,9%, Chương 1 3,6% (tiêu đề), phần đầu 10,9% (toàn bộ ở lời cam đoan theo mẫu của Khoa).", 8.6, 4.82, 3.9, 1.9, { size: 12 });
  s.addNotes("Khoá luận đã có nháp đủ sáu chương, phần đầu và danh mục tài liệu, khoảng 33 nghìn chữ, so với 23 nghìn ở báo cáo trước. Chương 5 đã điền đầy đủ kết quả tập kiểm thử với Bảng 5.6 đến 5.16 và Hình 5.1 đến 5.5, khai sự cố chấm trùng và nguyên nhân hai câu RECITATION. Chương 6 em viết xong nháp ngày 14/12: kết quả theo năm mục tiêu, trả lời bốn câu hỏi nghiên cứu, hạn chế và bảy hướng phát triển. Chương 5 và 6 chưa phản ánh Kế hoạch 4, em sẽ viết khi xem xong kết quả. Em đã kiểm trùng với báo cáo DACNTT đã nộp Turnitin: các chương mới dưới 2 phần trăm; phần đầu 10,9 phần trăm là do lời cam đoan theo mẫu bắt buộc của Khoa. Việc chưa làm: duyệt lại, dựng file docx, và điền hai chỗ chờ thông tin.");
}

// ---------- 9. Tiến độ ----------
{
  const s = contentSlide("Đánh giá tiến độ so với kế hoạch của Khoa", "Tuần 20/25 (đã qua khoảng 80% thời gian); thực nghiệm chính đã xong, phân tích và viết đi trước lịch");
  const t0 = Date.UTC(2026, 7, 6), t1 = Date.UTC(2027, 2, 6), X0 = 0.9, X1 = 12.4;
  const px = (y, m, d) => X0 + (Date.UTC(y, m - 1, d) - t0) / (t1 - t0) * (X1 - X0);
  const yAxis = 2.75;
  s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x: X0, y: yAxis - 0.09, w: X1 - X0, h: 0.18, rectRadius: 0.09, fill: { color: "E5E7EB" }, line: { color: "E5E7EB" } });
  s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x: X0, y: yAxis - 0.09, w: px(2026, 12, 18) - X0, h: 0.18, rectRadius: 0.09, fill: { color: C.blue }, line: { color: C.blue } });
  const marks = [
    [2026, 8, 6, "06/08\nBắt đầu", true], [2026, 9, 23, "16–30/09\nGiữa kỳ", true], [2026, 12, 11, "11/12\nChạy xong", true], [2026, 12, 18, "18/12\nHôm nay", true],
    [2027, 1, 13, "13/01\nBản thảo", false], [2027, 1, 23, "23/01\nNộp cuối kỳ", false], [2027, 2, 17, "15–20/02\nPhản biện", false], [2027, 3, 3, "01–06/03\nBảo vệ", false],
  ];
  marks.forEach(([y, m, d, label, past], i) => {
    const x = px(y, m, d);
    const today = label.includes("Hôm nay");
    s.addShape(pres.shapes.OVAL, { x: x - 0.14, y: yAxis - 0.14, w: 0.28, h: 0.28, fill: { color: today ? C.red : (past ? C.navy : C.white) }, line: { color: today ? C.red : C.navy, width: 2 } });
    const up = i % 2 === 0;
    s.addText(label, { x: x - 0.9, y: up ? yAxis - 0.95 : yAxis + 0.22, w: 1.8, h: 0.7, fontFace: FONT, fontSize: 11.5, bold: today, color: today ? C.red : C.ink, align: "center", valign: up ? "bottom" : "top", margin: 0, isTextBox: true });
  });
  const head = ["Tuần", "Kế hoạch (cập nhật 10/12)", "Thực tế"].map(t => ({ text: t, options: { bold: true, color: C.white, fill: { color: C.navy } } }));
  const rows = [
    [{ text: "17 (26/11–02/12)" }, { text: "Chạy tập kiểm thử 10 × 122" }, st("Xong 11/12; trễ ~2 tuần", "part")],
    [{ text: "18 (03–09/12)" }, { text: "Chấm điểm; sao lưu; đọc tay" }, st("Xong 13/12; trễ ~1 tuần", "part")],
    [{ text: "19 (10–16/12)" }, { text: "Chạy nốt 2 ablation; chấm; sao lưu" }, st("Xong", "ok")],
    [{ text: "20 (17–23/12)" }, { text: "Phân tích đăng ký trước; Chương 5" }, st("Làm trước 13/12", "adj")],
    [{ text: "21–22 (24/12–06/01)" }, { text: "Chương 6; sửa; dựng docx; phần đầu" }, st("Chương 6 nháp; chưa dựng docx", "adj")],
  ];
  s.addTable([head, ...rows], { x: 0.6, y: 3.75, w: 8.1, colW: [1.95, 3.25, 2.9], fontFace: FONT, fontSize: 11.5, color: C.ink, border: { type: "solid", color: "BFDBFE", pt: 0.75 }, rowH: 0.5, valign: "middle", margin: 0.06 });
  card(s, 8.95, 3.75, 3.7, 3.0, { fill: C.white, line: C.navy, lineW: 1.25 });
  text(s, "Tự đánh giá", 9.1, 3.82, 3.4, 0.4, { size: 15, bold: true, color: C.navy });
  s.addText(bullets([
    [{ text: "Xong: ", bold: true, color: C.green }, { text: "thực nghiệm chính, phân tích, nháp 6 chương" }],
    [{ text: "Còn mở: ", bold: true, color: C.amber }, { text: "Kế hoạch 4 vào luận văn; duyệt; docx" }],
    [{ text: "Điều chỉnh: ", bold: true, color: C.blue }, { text: "dùng phần dôi cho việc làm thêm; hạn nộp giữ nguyên" }],
  ], 12), { x: 9.05, y: 4.22, w: 3.5, h: 2.5, fontFace: FONT, valign: "top", margin: 0.05, isTextBox: true });
  s.addNotes("Về tiến độ, hôm nay là tuần 20 trên 25, đã qua khoảng 80 phần trăm thời gian, các mốc của Khoa không đổi. Thực nghiệm chính đã xong: tập kiểm thử chạy xong 11/12 và chấm xong 13/12, trễ khoảng 1 đến 2 tuần so với lịch ban đầu vì chờ khoá Gemini trả phí. Nhưng phân tích đăng ký trước, đọc tay, phần kết quả của Chương 5 và nháp Chương 6 em đã làm trước lịch cập nhật ngày 10/12 khoảng một tuần rưỡi. Em dùng phần dôi đó cho một phân tích bổ sung. Việc duyệt lại Chương 1 đến 6 và dựng file docx dời sang sau, nhưng vẫn trong tuần 22. Hạn nộp 23/01 giữ nguyên.");
}

// ---------- 10. Kế hoạch ----------
{
  const s = contentSlide("Kế hoạch từ nay đến 23/01/2027", "Viết kết quả bổ sung, làm thêm nếu được duyệt, rồi duyệt, dựng file và nộp");
  const phases = [
    ["Giai đoạn 1", "17/12 – 30/12/2026", "Kết quả bổ sung và làm thêm", [
      "★ Tuần 20: viết Kế hoạch 4 vào Chương 5–6, phần đầu",
      "Lập kế hoạch việc làm thêm tiếp theo (mô hình sinh thứ hai cho B1, B2, B4), duyệt trước khi chạy",
      "Tuần 21: chạy theo kế hoạch được duyệt; B4 v2 chỉ nếu còn thời gian; gửi Thầy Chương 5–6"]],
    ["Giai đoạn 2", "31/12/2026 – 13/01/2027", "Duyệt và dựng file", [
      "Tuần 22: duyệt, sửa Chương 1–6 theo kết quả làm thêm", "Dựng docx theo template; điền chi phí Gemini; phần đầu",
      "★ Tuần 23: gửi bản thảo đầy đủ cho Thầy (trước 13/01)"]],
    ["Giai đoạn 3", "14/01 – 23/01/2027", "Góp ý và nộp", [
      "Sửa theo góp ý; Turnitin; đóng gói source_code + readme", "Thầy ký xác nhận (18–22/01)", "★ Nộp trước 23:59 ngày 23/01/2027"]],
  ];
  phases.forEach(([p, d, h, items], i) => {
    const x = 0.6 + i * 4.1;
    card(s, x, 1.65, 3.85, 5.1, { fill: C.white });
    s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x, y: 1.65, w: 3.85, h: 1.15, rectRadius: 0.1, fill: { color: i === 0 ? C.navy : C.sky }, line: { color: i === 0 ? C.navy : C.sky } });
    text(s, p + " · " + d, x + 0.15, 1.72, 3.6, 0.4, { size: 12.5, bold: true, color: i === 0 ? C.sky : C.blue });
    text(s, h, x + 0.15, 2.1, 3.6, 0.6, { size: 17, bold: true, color: i === 0 ? C.white : C.navy, valign: "middle" });
    const runs = items.map(t => t.startsWith("★") ? [{ text: t, bold: true, color: C.navy }] : t);
    s.addText(bullets(runs, 12.5), { x: x + 0.12, y: 2.95, w: 3.6, h: 3.7, fontFace: FONT, valign: "top", margin: 0.05, isTextBox: true });
  });
  s.addNotes("Kế hoạch chia ba giai đoạn. Giai đoạn 1: em viết kết quả Kế hoạch 4 vào Chương 5, 6 và phần đầu, rồi lập kế hoạch cho việc làm thêm tiếp theo, dự kiến là chạy mô hình sinh thứ hai cho B1, B2, B4 để xem kết luận có phụ thuộc Gemini không. Mỗi việc làm thêm em lập kế hoạch riêng, duyệt trước khi chạy. B4 phiên bản hai, sửa các điểm yếu đã biết, chỉ làm nếu còn thời gian; không kịp thì giữ ở hướng phát triển của Chương 6. Em xin gửi Thầy phần kết quả Chương 5, 6 ở tuần 21. Giai đoạn 2: duyệt và sửa Chương 1 đến 6, dựng file docx theo template, gửi bản thảo đầy đủ trước 13/01. Giai đoạn 3 giữ như kế hoạch: sửa theo góp ý, Turnitin, Thầy ký xác nhận 18 đến 22/01, nộp trước 23 giờ 59 ngày 23/01.");
}

// ---------- 11. Rủi ro ----------
{
  const s = contentSlide("Khó khăn, rủi ro và giải pháp", "Rủi ro lớn nhất là cách diễn giải khung sau Kế hoạch 4; thực nghiệm chính đã xong");
  const risks = [
    ["Tranh luận thu hẹp vai trò sau Kế hoạch 4", "Báo cáo trung thực, khai là phân tích bổ sung. Điểm còn lại của khung là cổng từ chối: trả lời nhầm 27,3% so với 54,5% của B2"],
    ["B4 không hơn B2 ở ca trả lời được", "Trình bày thẳng bảng từ chối và ablation; ghi điểm yếu (③, ④, từ chối nhầm 10/89) vào hạn chế và hướng B4 v2"],
    ["Sơ suất chấm trùng 976/1.220 câu", "Đã khai ở Chương 5; lệch dưới 0,015, kết luận không đổi; thêm bước kiểm tiến trình trước khi chạy"],
    ["Giám khảo chỉ là một mô hình", "Đã đo độ ổn định chấm lại (nhãn lệch 0,5%); chấm tay mẫu tập kiểm thử hoặc giám khảo thứ hai nếu còn thời gian"],
    ["Còn 5 tuần; chưa duyệt, chưa dựng docx", "Việc làm thêm có kế hoạch riêng; B4 v2 chỉ nếu kịp; mốc cứng: bản thảo 13/01, ký 18–22/01"],
    ["Dữ liệu ở một máy; DeepSeek 7,37 USD (13/12)", "Đã sao lưu ra ngoài repo ở ba mốc; đọc lại số dư và nạp thêm trước khi chạy việc làm thêm"],
  ];
  risks.forEach(([r, g], i) => {
    const col = i % 3, row = Math.floor(i / 3);
    const x = 0.6 + col * 4.1, y = 1.65 + row * 2.6;
    card(s, x, y, 3.85, 2.4, { fill: C.white });
    s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x, y, w: 3.85, h: 0.85, rectRadius: 0.1, fill: { color: i === 0 ? C.redBg : C.amberBg }, line: { color: i === 0 ? C.redBg : C.amberBg } });
    text(s, r, x + 0.15, y + 0.05, 3.55, 0.75, { size: 13.5, bold: true, color: i === 0 ? C.red : C.amber, valign: "middle" });
    text(s, g, x + 0.15, y + 0.95, 3.55, 1.4, { size: 12.5 });
  });
  s.addNotes("Rủi ro đầu tiên và lớn nhất là cách diễn giải khung sau Kế hoạch 4: tranh luận đóng góp ít hơn em kỳ vọng ở ca trả lời được. Em sẽ báo cáo trung thực, khai đây là phân tích bổ sung, và nhấn vào đóng góp còn lại là cổng từ chối. Thứ hai, B4 không hơn B2 ở ca trả lời được; em trình bày thẳng và ghi các điểm yếu vào hạn chế. Thứ ba là sơ suất chấm trùng, đã khai và đo được ảnh hưởng. Thứ tư, giám khảo chỉ là một mô hình, em đã đo độ ổn định và sẽ cân nhắc chấm tay một mẫu nếu còn thời gian. Thứ năm, còn 5 tuần, em giữ các mốc cứng. Cuối cùng, dữ liệu em đã sao lưu, và em sẽ đọc lại số dư DeepSeek trước khi chạy tiếp.");
}

// ---------- 12. Tổng kết ----------
{
  const s = contentSlide("Tổng kết và xin ý kiến", "Thực nghiệm chính đã xong và đã phân tích; còn viết kết quả bổ sung, duyệt và dựng file nộp");
  const done = [["Tập kiểm thử chạy và chấm xong", "10 cấu hình × 122 case = 1.220 câu; 0 lượt giám khảo hỏng; sao lưu 3 mốc"],
                ["Phân tích đăng ký trước", "H1 ủng hộ; H4 một phần; H2, H3 chưa đủ bằng chứng; B4 ok 0,803"],
                ["Tranh luận hay đọc rộng", "Đọc rộng giải thích ~80% lợi thế của B2 so với B1; tranh luận vẫn hơn ở từ chối"],
                ["Khoá luận", "Nháp đủ 6 chương, ~33.000 chữ; kiểm trùng với DACNTT; 358 bài kiểm thử đạt"]];
  done.forEach(([h, d], i) => {
    const col = i % 2, row = Math.floor(i / 2);
    const x = 0.9 + col * 5.9, y = 1.7 + row * 1.35;
    card(s, x, y, 5.6, 1.15);
    numberBadge(s, i + 1, x + 0.18, y + 0.33);
    text(s, h, x + 0.8, y + 0.08, 4.7, 0.42, { size: 15, bold: true, color: C.navy });
    text(s, d, x + 0.8, y + 0.48, 4.7, 0.62, { size: 12 });
  });
  s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x: 0.9, y: 4.5, w: 11.5, h: 1.25, rectRadius: 0.12, fill: { color: C.white }, line: { color: C.blue, width: 1.25, dashType: "dash" } });
  s.addText(bullets([
    "Em xin phép gửi Thầy phần kết quả thực nghiệm (Chương 5 và 6) ở tuần 21, sau khi em viết xong phần Kế hoạch 4.",
    "Em xin hẹn lịch gửi bản thảo (trước 13/01) và ký xác nhận (18–22/01); Thầy tiện nhận qua mail hay ELIT?",
  ], 13.5), { x: 1.05, y: 4.55, w: 11.2, h: 1.15, fontFace: FONT, valign: "middle", italic: true, margin: 0.05, isTextBox: true });
  text(s, "Em xin trân trọng cảm ơn Thầy đã lắng nghe.", 0.6, 5.95, 12.05, 0.7, { size: 30, bold: true, color: C.blue, align: "center", valign: "middle" });
  s.addNotes("Tóm lại, tập kiểm thử đã chạy và chấm xong; phân tích đăng ký trước cho H1 ủng hộ và H4 ủng hộ một phần, H2 và H3 chưa đủ bằng chứng. Phân tích bổ sung cho thấy phần lớn lợi thế của B2 so với B1 đến từ việc đọc rộng hơn, còn tranh luận vẫn hơn ở khả năng từ chối. Khoá luận đã có nháp đủ sáu chương. Em xin phép gửi Thầy phần kết quả Chương 5 và 6 ở tuần 21, và xin hẹn lịch gửi bản thảo cùng lịch ký xác nhận. Em xin cảm ơn Thầy đã lắng nghe.");
}

pres.writeFile({ fileName: OUT }).then(f => console.log("wrote", f));
