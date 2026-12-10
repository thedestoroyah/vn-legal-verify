// Sinh slide báo cáo tiến độ 05/12 – 10/12/2026, cùng phong cách deck giữa kỳ (Mid_Term/_build/make_pptx.js).
// Chạy: NODE_PATH=<thư mục node_modules có pptxgenjs@3.12.0> node make_week_pptx.js <out.pptx>
const path = require("path");
const pptxgen = require("pptxgenjs");

const OUT = process.argv[2] || "out.pptx";
const LOGO = path.join(__dirname, "../../Mid_Term/_build/logos.png");
const C = { navy: "2C5EAD", blue: "1591DC", sky: "C4E2F5", pale: "EAF4FC", ink: "1F2937", gray: "6B7280",
            green: "16A34A", greenBg: "DCFCE7", amber: "B45309", amberBg: "FEF3C7", red: "DC2626", redBg: "FEE2E2", white: "FFFFFF" };
const FONT = "Arial";
const FOOT = "KLTN 2026–2027 | Báo cáo tiến độ tuần 05/12 – 10/12/2026";

const pres = new pptxgen();
pres.layout = "LAYOUT_WIDE";
pres.author = "Phạm Huỳnh Quốc Đạt";
pres.title = "Báo cáo tiến độ tuần 05/12 – 10/12/2026";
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
  chip(s, "Tuần 16–19 · 21/11 – 10/12/2026", 0.95, 4.3, 3.6, C.navy, C.white, 0.36, 12);
  s.addText([
    { text: "BÁO CÁO TIẾN ĐỘ 05/12 – 10/12/2026 — KHOÁ LUẬN TỐT NGHIỆP", options: { bold: true, color: C.navy, breakLine: true } },
    { text: "Trường Đại học Tôn Đức Thắng", options: { bold: true, color: C.navy } }, { text: " | Khoa Công nghệ Thông tin", options: { breakLine: true } },
    { text: "Sinh viên thực hiện: ", options: { bold: true, color: C.navy } }, { text: "52300098 – Phạm Huỳnh Quốc Đạt", options: { breakLine: true } },
    { text: "Giảng viên hướng dẫn: ", options: { bold: true, color: C.navy } }, { text: "PGS.TS. Lê Anh Cường" },
  ], { x: 0.95, y: 4.95, w: 7.4, h: 1.5, fontFace: FONT, fontSize: 13, color: C.ink, paraSpaceAfter: 4, margin: 0, isTextBox: true });
  const layers = [["Có khoá Gemini trả phí", "từ 09/12, cùng model và endpoint"], ["Tập kiểm thử cuối 8/10 cấu hình", "1.041/1.220 câu đã chạy"], ["Chưa chấm điểm", "còn 2 ablation; Gemini lỗi 503"]];
  layers.forEach(([h, d], i) => {
    const x = 8.75 + i * 0.3, y = 3.0 + i * 1.05;
    s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x, y, w: 3.35, h: 0.9, rectRadius: 0.1, fill: { color: i === 2 ? C.navy : C.white },
      line: { color: C.blue, width: 1.25 }, shadow: { type: "outer", color: "9CA3AF", blur: 4, offset: 2, angle: 90, opacity: 0.35 } });
    text(s, h, x + 0.15, y + 0.08, 3.1, 0.38, { size: 14, bold: true, color: i === 2 ? C.white : C.navy });
    text(s, d, x + 0.15, y + 0.45, 3.1, 0.35, { size: 11, color: i === 2 ? C.sky : C.gray });
  });
  s.addNotes("Kính chào Thầy. Em là Phạm Huỳnh Quốc Đạt, MSSV 52300098. Em xin báo cáo kết quả khoá luận từ sau báo cáo trước ngày 20/11 đến hôm nay, 10/12. Từ 21/11 đến 04/12 em hoàn tất DACNTT và chờ Google gỡ lỗi thanh toán Gemini, nên công việc dồn vào ba phiên 05/12, 09/12 và 10/12. Kết quả chính: em đã có khoá Gemini trả phí và chạy được 8 trên 10 cấu hình của tập kiểm thử cuối; đã có số liệu sơ bộ về khả năng từ chối; và khoá luận đã có nháp Chương 1 đến 4, khung Chương 5 và phần đầu. Việc còn lại là 2 ablation và chấm điểm.");
}

// ---------- 2. Tổng quan ----------
{
  const s = contentSlide("Tổng quan kỳ báo cáo", "21/11 – 10/12: có khoá trả phí, chạy 8/10 cấu hình tập kiểm thử cuối, khoá luận có nháp Chương 1–5");
  const stats = [["8/10", "cấu hình tập kiểm thử cuối đã chạy đủ 122 case"], ["24/33", "ca thiếu căn cứ B4 từ chối đúng (B1: 11/33)"], ["~23.000", "chữ nháp khoá luận (Chương 1–5, phần đầu)"], ["353", "bài kiểm thử tự động đạt (trước: 348)"]];
  stats.forEach(([n, d], i) => {
    const x = 0.6 + i * 3.06;
    card(s, x, 1.65, 2.88, 1.45, { fill: i < 3 ? C.pale : C.white });
    text(s, n, x, 1.72, 2.88, 0.75, { size: 32, bold: true, color: C.navy, align: "center", valign: "middle", margin: 0 });
    text(s, d, x + 0.1, 2.48, 2.68, 0.5, { size: 12.5, align: "center", margin: 0 });
  });
  card(s, 0.6, 3.4, 6.9, 3.35, { fill: C.white });
  text(s, "Việc đã làm", 0.8, 3.5, 6.5, 0.42, { size: 17, bold: true, color: C.navy });
  s.addText(bullets([
    [{ text: "05/12: ", bold: true }, { text: "script kiểm tra trước khi chạy; nạp DeepSeek; nháp Chương 1, 3, 4, khung Chương 5, hình 4.1–4.2" }],
    [{ text: "09/12: ", bold: true }, { text: "khoá Gemini trả phí; tra lại tài liệu Chương 2; nháp phần đầu; bắt đầu tập kiểm thử cuối" }],
    [{ text: "09–10/12: ", bold: true }, { text: "chạy tập kiểm thử cuối, 8/10 cấu hình, khoảng 16 giờ chạy" }],
    [{ text: "Kiểm trùng ", bold: true }, { text: "với báo cáo DACNTT đã nộp Turnitin" }],
  ], 13.5), { x: 0.8, y: 3.95, w: 6.55, h: 2.75, fontFace: FONT, valign: "top", margin: 0.05, isTextBox: true });
  card(s, 7.75, 3.4, 4.9, 3.35, { fill: C.greenBg, line: C.green });
  text(s, "Quyết định của em", 7.95, 3.5, 4.5, 0.42, { size: 17, bold: true, color: C.green });
  s.addText(bullets([
    [{ text: "Khoá luận 6 chương ", bold: true, color: C.green }, { text: "như DACNTT" }],
    [{ text: "Giữ model chính, ", bold: true, color: C.green }, { text: "không đổi sang model rẻ hơn" }],
    [{ text: "Dùng project khác ", bold: true, color: C.green }, { text: "đã bật thanh toán (09/12)" }],
    [{ text: "Hai điểm review: ", bold: true, color: C.green }, { text: "giữ nguyên, khai trong khoá luận" }],
  ], 13.5), { x: 7.95, y: 3.95, w: 4.55, h: 2.75, fontFace: FONT, valign: "top", margin: 0.05, isTextBox: true });
  s.addNotes("Đây là tổng quan. Bốn con số: 8 trên 10 cấu hình của tập kiểm thử cuối đã chạy đủ 122 case; B4 từ chối đúng 24 trên 33 ca thiếu căn cứ, so với 11 của B1; khoá luận có khoảng 23 nghìn chữ nháp; và bộ kiểm thử tự động là 353 bài, đều đạt. Bên trái là các việc theo ngày. Bên phải là các quyết định: khoá luận theo cấu trúc 6 chương như DACNTT; giữ model chính vì đổi model thì phải chạy lại dev; dùng khoá của một project Google Cloud khác đã bật thanh toán, cùng model và endpoint; và giữ nguyên hai điểm review, khai trong khoá luận.");
}

// ---------- 3. Chạy tập kiểm thử cuối ----------
{
  const s = contentSlide("Chạy tập kiểm thử cuối (locked-v1)", "10 cấu hình × 122 case chưa từng dùng để chỉnh; đã xong 8, còn 2 ablation");
  const head = ["Cấu hình", "Thời gian chạy", "Số câu", "LLM/câu"].map(t => ({ text: t, options: { bold: true, color: C.white, fill: { color: C.navy }, align: "center" } }));
  const data = [
    ["B0", "09/12 14:29 – 14:37", "122/122", "1,0"], ["B1", "09/12 14:37 – 15:32", "122/122", "1,0"], ["B1+", "09/12 15:32 – 17:15", "122/122", "2,9"],
    ["B2", "09/12 17:15 – 23:06 (nghỉ vì 503)", "122/122", "10,0"], ["B3", "09/12 23:06 – 23:53", "122/122", "2,6"], ["B4", "09/12 23:53 – 10/12 01:51", "122/122", "13,0"],
    ["Bỏ tranh luận ②", "10/12 01:51 – 02:42", "122/122", "3,7"], ["Bỏ kiểm chứng ③", "10/12 02:42 – 14:58", "122/122", "11,2"],
    ["Bỏ thứ bậc ④", "10/12 14:58 – 18:46", "65/122", "12,7"], ["Bỏ cổng ⑥", "chưa chạy", "0/122", "—"],
  ];
  const rows = data.map(r => r.map((t, j) => {
    const o = { align: j >= 2 ? "center" : "left", bold: j === 0 };
    if (j === 2 && t !== "122/122") { o.color = C.amber; o.fill = { color: C.amberBg }; o.bold = true; }
    return { text: t, options: o };
  }));
  s.addTable([head, ...rows], { x: 0.6, y: 1.6, w: 7.6, colW: [2.1, 3.4, 1.1, 1.0], fontFace: FONT, fontSize: 12, color: C.ink, border: { type: "solid", color: "BFDBFE", pt: 0.75 }, rowH: 0.42, valign: "middle", margin: 0.05 });
  card(s, 8.45, 1.6, 4.2, 2.45, { fill: C.redBg, line: C.red });
  text(s, "Gemini quá tải (lỗi 503)", 8.6, 1.67, 3.9, 0.4, { size: 14.5, bold: true, color: C.red });
  text(s, "Lỗi phía Google, không phải khoá hay quota. 09/12: hết sau ~1 giờ. 10/12: 15:42–18:46, chạy lại 26 lần chỉ thêm 5 câu nên em dừng. Script tự chờ và chạy lại, câu đã xong được giữ.",
    8.6, 2.07, 3.9, 1.95, { size: 12 });
  card(s, 8.45, 4.25, 4.2, 2.5, { fill: C.white, line: C.navy, lineW: 1.25 });
  text(s, "Kiểm tra", 8.6, 4.32, 3.9, 0.4, { size: 14.5, bold: true, color: C.navy });
  s.addText(bullets([
    "Preflight đạt 6/6 trước mỗi lần chạy",
    "Không dòng hỏng, không case trùng",
    "Ablation dùng chung tranh luận với B4",
    "Mã không đổi suốt lần chạy",
  ], 12), { x: 8.6, y: 4.72, w: 3.95, h: 2.0, fontFace: FONT, valign: "top", margin: 0.05, isTextBox: true });
  s.addNotes("Tập kiểm thử cuối gồm 122 case chưa từng dùng để chỉnh, chạy 10 cấu hình tuần tự để các ablation dùng chung kết quả tranh luận với B4. Google vẫn chưa gỡ lỗi thanh toán, nên ngày 09/12 em dùng khoá của một project Google Cloud khác đã bật thanh toán, vẫn cùng model và endpoint nên không phải chạy lại dev. Từ chiều 09/12 đến chiều nay đã xong 8 cấu hình, mỗi cấu hình 122 câu; B4 nặng nhất với 13 lượt gọi mỗi câu. Hai lần Gemini báo quá tải, lỗi 503 phía Google. Lần chiều nay kéo dài 3 giờ, chạy lại 26 lần chỉ thêm 5 câu nên em dừng. Script đã có vòng tự chờ và chạy lại, câu đã xong không mất. Còn 57 câu của bản bỏ thứ bậc và 122 câu của bản bỏ cổng, khoảng 1,5 đến 2 giờ nếu không lỗi. Em kiểm toàn vẹn dữ liệu: không dòng hỏng, không case trùng, mã không đổi suốt lần chạy.");
}

// ---------- 4. Kết quả sơ bộ: từ chối ----------
{
  const s = contentSlide("Kết quả sơ bộ: khả năng từ chối", "Tính từ nhãn của case bằng hàm của bộ chấm, chưa cần giám khảo; chưa phải kết luận");
  const labels = ["B0", "B1", "B1+", "B2", "B3", "B4", "Bỏ ②", "Bỏ ③"];
  s.addChart(pres.charts.BAR, [
    { name: "Từ chối đúng /33 ca thiếu căn cứ", labels, values: [4, 11, 12, 15, 12, 24, 12, 24] },
    { name: "Từ chối nhầm /89 ca trả lời được", labels, values: [2, 9, 10, 2, 12, 10, 13, 18] },
  ], {
    x: 0.6, y: 1.6, w: 7.6, h: 4.6, barDir: "col", barGrouping: "clustered", chartColors: [C.navy, C.amber], showValue: true, dataLabelFontSize: 11, dataLabelColor: C.ink, dataLabelFontFace: FONT,
    showLegend: true, legendPos: "b", legendFontFace: FONT, legendFontSize: 11, catAxisLabelFontFace: FONT, valAxisLabelFontFace: FONT, catAxisLabelFontSize: 12, valAxisLabelFontSize: 10,
    valAxisMinVal: 0, valAxisMaxVal: 33, valGridLine: { color: "E5E7EB", size: 0.5 }, catGridLine: { style: "none" },
  });
  text(s, "122 case: 24 một bước, 32 nhiều bước, 33 xung đột luật, 33 thiếu căn cứ (phải từ chối).", 0.6, 6.25, 7.6, 0.5, { size: 12, italic: true, color: C.gray });
  card(s, 8.45, 1.6, 4.2, 3.05, { fill: C.white, line: C.navy, lineW: 1.25 });
  text(s, "Đọc kết quả", 8.6, 1.67, 3.9, 0.4, { size: 14.5, bold: true, color: C.navy });
  s.addText(bullets([
    [{ text: "B4 từ chối đúng 24/33 ", bold: true, color: C.green }, { text: "(FAR 0,273), gấp đôi B1, B1+, B3" }],
    [{ text: "Đổi lại ", bold: true, color: C.amber }, { text: "từ chối nhầm 10/89; B2 chỉ 2/89" }],
    [{ text: "Bỏ tranh luận: ", bold: true }, { text: "FAR về 0,636, bằng B1+ và B3" }],
    [{ text: "Bỏ kiểm chứng: ", bold: true }, { text: "FAR giữ, từ chối nhầm 10 → 18" }],
  ], 12), { x: 8.6, y: 2.07, w: 3.95, h: 2.55, fontFace: FONT, valign: "top", margin: 0.05, isTextBox: true });
  card(s, 8.45, 4.85, 4.2, 1.9, { fill: C.amberBg, line: C.amber });
  text(s, "Chưa có", 8.6, 4.9, 3.9, 0.38, { size: 14, bold: true, color: C.amber });
  text(s, "Độ chính xác lập luận, trích dẫn, F_claim (cần giám khảo); kiểm định H1–H4. B0 còn 2 câu JSON hỏng sẽ chạy lại trước khi chấm.",
    8.6, 5.28, 3.9, 1.45, { size: 12 });
  s.addNotes("Đây là kết quả sơ bộ trên tập kiểm thử cuối. Phần từ chối chỉ cần biết case có phải từ chối hay không, nên em tính được ngay bằng đúng hàm của bộ chấm. Cột xanh là số ca thiếu căn cứ được từ chối đúng, trên 33. Cột cam là số ca trả lời được nhưng bị từ chối nhầm, trên 89. B4 từ chối đúng 24 trên 33, tức tỉ lệ trả lời nhầm 0,273, gấp đôi B1, B1 cộng và B3. Đổi lại B4 từ chối nhầm 10 trên 89, trong khi B2 chỉ 2. Bỏ tranh luận thì B4 trở về mức của B1 cộng và B3, giống kết luận trên dev rằng tranh luận là khối đóng góp chính. Bỏ kiểm chứng thì từ chối đúng giữ nguyên nhưng từ chối nhầm tăng từ 10 lên 18. Độ chính xác lập luận và trích dẫn cần giám khảo nên em chưa có, và em chưa kết luận gì về giả thuyết.");
}

// ---------- 5. So với dev ----------
{
  const s = contentSlide("So với kết quả dev-v3", "Xu hướng giữ nguyên trên tập kiểm thử cuối: B4 trả lời nhầm ít nhất, B0 nhiều nhất");
  const head = ["Cấu hình", "Dev: đúng /28", "Dev: FAR", "Cuối: FAR", "Cuối: FRR"].map(t => ({ text: t, options: { bold: true, color: C.white, fill: { color: C.navy }, align: "center" } }));
  const data = [["B0", "11", "0,714", "0,879", "0,022"], ["B1", "16", "0,429", "0,667", "0,101"], ["B1+", "15", "0,429", "0,636", "0,112"],
                ["B2", "24", "0,429", "0,545", "0,022"], ["B3", "16", "0,429", "0,636", "0,135"], ["B4, τ = 0", "24", "0,143", "0,273", "0,112"]];
  const rows = data.map(r => r.map((t, j) => {
    const o = { align: j ? "center" : "left", bold: j === 0 };
    if (r[0].startsWith("B4") && (j === 2 || j === 3)) { o.color = C.green; o.fill = { color: C.greenBg }; o.bold = true; }
    return { text: t, options: o };
  }));
  s.addTable([head, ...rows], { x: 0.6, y: 1.6, w: 7.6, colW: [1.8, 1.5, 1.4, 1.45, 1.45], fontFace: FONT, fontSize: 13, color: C.ink, border: { type: "solid", color: "BFDBFE", pt: 0.75 }, rowH: 0.5, valign: "middle", margin: 0.06 });
  text(s, "FAR: tỉ lệ trả lời ở ca thiếu căn cứ. FRR: tỉ lệ từ chối ở ca trả lời được. Cả hai càng thấp càng tốt.", 0.6, 5.2, 7.6, 0.5, { size: 12, italic: true, color: C.gray });
  card(s, 8.45, 1.6, 4.2, 5.15, { fill: C.white, line: C.navy, lineW: 1.25 });
  text(s, "Nhận xét", 8.6, 1.67, 3.9, 0.4, { size: 15, bold: true, color: C.navy });
  s.addText(bullets([
    "B4 có FAR thấp nhất, B0 cao nhất ở cả hai tập",
    "Trên dev, B1, B1+, B2, B3 cùng FAR 0,429; trên tập kiểm thử cuối B2 tách ra (0,545)",
    "FAR tập kiểm thử cuối cao hơn dev ở mọi cấu hình: 33 ca thiếu căn cứ, đa dạng hơn 7 ca của dev",
    "Dev đo trên 28 case nên khoảng tin cậy rộng; kết luận lấy từ tập kiểm thử cuối",
  ], 12.5), { x: 8.6, y: 2.1, w: 3.95, h: 4.6, fontFace: FONT, valign: "top", margin: 0.05, isTextBox: true });
  s.addNotes("Em đặt số liệu sơ bộ của tập kiểm thử cuối cạnh kết quả dev-v3 đã báo cáo ngày 20/11. Ở cả hai tập, B4 có tỉ lệ trả lời nhầm thấp nhất và B0 cao nhất. Trên dev, B1, B1 cộng, B2 và B3 có cùng tỉ lệ 0,429; trên tập kiểm thử cuối, B2 tách ra với 0,545. Tỉ lệ trên tập kiểm thử cuối cao hơn dev ở mọi cấu hình, vì tập kiểm thử cuối có 33 ca thiếu căn cứ, nhiều và đa dạng hơn 7 ca của dev. Kết luận của khoá luận sẽ lấy từ tập kiểm thử cuối, sau khi chấm và chạy phân tích đã đăng ký trước.");
}

// ---------- 6. Viết khoá luận ----------
{
  const s = contentSlide("Viết khoá luận", "Cấu trúc 6 chương như báo cáo DACNTT; đã có nháp Chương 1–4, khung Chương 5 và phần đầu");
  const chapters = [
    ["1", "Tổng quan đề tài", "~3.000 chữ", "ok"], ["2", "Tổng quan tài liệu", "~4.600 chữ, đã tra lại nguồn", "ok"], ["3", "Cơ sở lý thuyết", "~3.400 chữ, có kiểm định thống kê", "ok"],
    ["4", "Phân tích và thiết kế khung", "~6.400 chữ, 4 bảng, hình 4.1–4.2", "ok"], ["5", "Thực nghiệm và đánh giá", "khung ~3.700 chữ; chờ số liệu tập kiểm thử cuối", "part"], ["6", "Kết luận", "chưa viết", "bad"],
  ];
  chapters.forEach(([n, h, d, kind], i) => {
    const col = i % 2, row = Math.floor(i / 2);
    const x = 0.6 + col * 3.85, y = 1.65 + row * 1.12;
    card(s, x, y, 3.65, 0.98, { fill: STATUS[kind][1], line: STATUS[kind][0] });
    numberBadge(s, n, x + 0.15, y + 0.25, 0.48, STATUS[kind][0]);
    text(s, h, x + 0.75, y + 0.06, 2.85, 0.4, { size: 13.5, bold: true, color: C.navy });
    text(s, d, x + 0.75, y + 0.46, 2.85, 0.48, { size: 11.5 });
  });
  card(s, 8.45, 1.65, 4.2, 2.5, { fill: C.pale });
  text(s, "Phần đầu và tài liệu", 8.6, 1.72, 3.9, 0.4, { size: 14.5, bold: true, color: C.navy });
  s.addText(bullets([
    "Cảm ơn, cam đoan, tóm tắt, abstract, danh mục (~2.000 chữ)",
    "Danh mục APA; thông tin thư mục và số liệu Chương 2 đã tra lại, thêm DOI",
  ], 12), { x: 8.6, y: 2.12, w: 3.95, h: 2.0, fontFace: FONT, valign: "top", margin: 0.05, isTextBox: true });
  card(s, 8.45, 4.35, 4.2, 2.4, { fill: C.amberBg, line: C.amber });
  text(s, "Kiểm trùng với DACNTT", 8.6, 4.42, 3.9, 0.4, { size: 14.5, bold: true, color: C.amber });
  text(s, "DACNTT đã nộp Turnitin 27/11. Script so chuỗi 8 từ: Chương 1 trùng 3,7% (tên chương, tiêu đề mục), Chương 2–5 dưới 0,5%, phần đầu tự viết 2,6%.",
    8.6, 4.82, 3.9, 1.9, { size: 12 });
  s.addNotes("Về khoá luận, em theo cấu trúc 6 chương như báo cáo DACNTT, hướng dẫn của trường cho phép số chương linh hoạt. Chương 1 đến 4 đã có nháp, Chương 4 có hai hình vẽ bằng draw.io. Chương 5 đã có khung, gồm bộ dữ liệu, phương pháp, độ tin cậy bộ chấm và kết quả dev; phần tập kiểm thử cuối chờ số liệu chấm. Chương 6 chưa viết. Phần đầu gồm lời cảm ơn, cam đoan, tóm tắt, abstract và danh mục đã có nháp. Em đã tra lại toàn bộ thông tin thư mục và số liệu trích của Chương 2 trên trang gốc. Vì DACNTT đã nộp Turnitin, em viết script so chuỗi 8 từ: Chương 1 trùng 3,7 phần trăm, chủ yếu do tên chương; các chương còn lại dưới 0,5 phần trăm.");
}

// ---------- 7. Tiến độ ----------
{
  const s = contentSlide("Đánh giá tiến độ so với kế hoạch của Khoa", "Tuần 19/25 (đã qua khoảng 75% thời gian); thực nghiệm trễ ~2 tuần, phần viết sớm hơn lịch");
  const t0 = Date.UTC(2026, 7, 6), t1 = Date.UTC(2027, 2, 6), X0 = 0.9, X1 = 12.4;
  const px = (y, m, d) => X0 + (Date.UTC(y, m - 1, d) - t0) / (t1 - t0) * (X1 - X0);
  const yAxis = 2.75;
  s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x: X0, y: yAxis - 0.09, w: X1 - X0, h: 0.18, rectRadius: 0.09, fill: { color: "E5E7EB" }, line: { color: "E5E7EB" } });
  s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x: X0, y: yAxis - 0.09, w: px(2026, 12, 10) - X0, h: 0.18, rectRadius: 0.09, fill: { color: C.blue }, line: { color: C.blue } });
  const marks = [
    [2026, 8, 6, "06/08\nBắt đầu", true], [2026, 9, 23, "16–30/09\nGiữa kỳ", true], [2026, 12, 10, "10/12\nHôm nay", true],
    [2026, 12, 20, "17–23/12\nPhân tích", false], [2027, 1, 23, "13–23/01\nNộp cuối kỳ", false], [2027, 2, 17, "15–20/02\nPhản biện", false], [2027, 3, 3, "01–06/03\nBảo vệ", false],
  ];
  marks.forEach(([y, m, d, label, past], i) => {
    const x = px(y, m, d);
    const today = label.includes("Hôm nay");
    s.addShape(pres.shapes.OVAL, { x: x - 0.14, y: yAxis - 0.14, w: 0.28, h: 0.28, fill: { color: today ? C.red : (past ? C.navy : C.white) }, line: { color: today ? C.red : C.navy, width: 2 } });
    const up = i % 2 === 0;
    s.addText(label, { x: x - 0.9, y: up ? yAxis - 0.95 : yAxis + 0.22, w: 1.8, h: 0.7, fontFace: FONT, fontSize: 11.5, bold: today, color: today ? C.red : C.ink, align: "center", valign: up ? "bottom" : "top", margin: 0, isTextBox: true });
  });
  const head = ["Tuần", "Kế hoạch (20/11)", "Thực tế"].map(t => ({ text: t, options: { bold: true, color: C.white, fill: { color: C.navy } } }));
  const rows = [
    [{ text: "16 (19–25/11)" }, { text: "DACNTT; thanh toán Gemini; nạp DeepSeek" }, st("DACNTT xong; Gemini bị chặn", "part")],
    [{ text: "17 (26/11–02/12)" }, { text: "Chạy tập kiểm thử cuối 10 × 122" }, st("Chưa có khoá trả phí", "bad")],
    [{ text: "18 (03–09/12)" }, { text: "Chấm điểm; sao lưu" }, st("Có khoá 09/12; viết Chương 1–5", "adj")],
    [{ text: "19 (10–16/12)" }, { text: "Phân tích, lỗi E1–E5" }, st("Tập kiểm thử cuối 8/10; lỗi 503", "part")],
  ];
  s.addTable([head, ...rows], { x: 0.6, y: 3.75, w: 8.1, colW: [1.8, 3.4, 2.9], fontFace: FONT, fontSize: 12, color: C.ink, border: { type: "solid", color: "BFDBFE", pt: 0.75 }, rowH: 0.52, valign: "middle", margin: 0.06 });
  card(s, 8.95, 3.75, 3.7, 3.0, { fill: C.white, line: C.navy, lineW: 1.25 });
  text(s, "Tự đánh giá", 9.1, 3.82, 3.4, 0.4, { size: 15, bold: true, color: C.navy });
  s.addText(bullets([
    [{ text: "Xong: ", bold: true, color: C.green }, { text: "khoá trả phí; 8/10 cấu hình; nháp Chương 1–5" }],
    [{ text: "Còn mở: ", bold: true, color: C.amber }, { text: "2 ablation, chấm, phân tích" }],
    [{ text: "Điều chỉnh: ", bold: true, color: C.blue }, { text: "dùng dự phòng tuần 20–21; hạn nộp giữ nguyên" }],
  ], 12.5), { x: 9.05, y: 4.22, w: 3.5, h: 2.5, fontFace: FONT, valign: "top", margin: 0.05, isTextBox: true });
  s.addNotes("Về tiến độ, hôm nay là tuần 19 trên 25, đã qua khoảng 75 phần trăm thời gian, các mốc của Khoa không đổi. Em nói thẳng về lịch: tập kiểm thử cuối đặt ở tuần 17 nhưng em chỉ có khoá trả phí từ 09/12, nên thực nghiệm trễ khoảng 2 tuần. Ngược lại, phần viết đi sớm: lịch đặt việc viết từ 31/12, em đã có nháp Chương 1 đến 4 và khung Chương 5. Em dời chấm điểm sang tuần 19 và phân tích sang tuần 20, dùng phần dự phòng của tuần 20 và 21. Hạn nộp 23/01 giữ nguyên.");
}

// ---------- 8. Kế hoạch ----------
{
  const s = contentSlide("Kế hoạch từ nay đến 23/01/2027", "Chạy nốt và chấm tập kiểm thử cuối trong tuần 19, phân tích tuần 20, rồi hoàn thiện khoá luận");
  const phases = [
    ["Giai đoạn 1", "10/12 – 23/12/2026", "Hoàn tất thực nghiệm", [
      "✓ Tập kiểm thử cuối 8/10 cấu hình",
      "Tuần 19: chạy nốt 2 ablation; chạy lại 2 câu JSON hỏng; chấm 10 cấu hình ngoài giờ cao điểm; sao lưu",
      "★ Tuần 20: phân tích đăng ký trước, lỗi E1–E5, biểu đồ"]],
    ["Giai đoạn 2", "24/12/2026 – 06/01/2027", "Hoàn thiện khoá luận", [
      "Tuần 21: phần kết quả Chương 5; viết Chương 6; gửi Thầy kết quả", "Tuần 22: sửa Chương 1–6; dựng docx theo template; phần đầu"]],
    ["Giai đoạn 3", "07/01 – 23/01/2027", "Góp ý và nộp", [
      "Gửi bản thảo đầy đủ (trước 13/01)", "Sửa theo góp ý; Turnitin; đóng gói source_code + readme",
      "Thầy ký xác nhận (18–22/01)", "★ Nộp trước 23:59 ngày 23/01/2027"]],
  ];
  phases.forEach(([p, d, h, items], i) => {
    const x = 0.6 + i * 4.1;
    card(s, x, 1.65, 3.85, 5.1, { fill: C.white });
    s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x, y: 1.65, w: 3.85, h: 1.15, rectRadius: 0.1, fill: { color: i === 0 ? C.navy : C.sky }, line: { color: i === 0 ? C.navy : C.sky } });
    text(s, p + " · " + d, x + 0.15, 1.72, 3.6, 0.4, { size: 12.5, bold: true, color: i === 0 ? C.sky : C.blue });
    text(s, h, x + 0.15, 2.1, 3.6, 0.6, { size: 17, bold: true, color: i === 0 ? C.white : C.navy, valign: "middle" });
    const runs = items.map(t => t.startsWith("★") ? [{ text: t, bold: true, color: C.navy }]
      : t.startsWith("✓") ? [{ text: t, color: C.green, bold: true }] : t);
    s.addText(bullets(runs, 13), { x: x + 0.12, y: 2.95, w: 3.6, h: 3.7, fontFace: FONT, valign: "top", margin: 0.05, isTextBox: true });
  });
  s.addNotes("Kế hoạch chia ba giai đoạn. Giai đoạn 1 là hoàn tất thực nghiệm: tuần này em chạy nốt 2 ablation, chạy lại 2 câu trả về JSON hỏng của B0, chấm cả 10 cấu hình bằng DeepSeek ngoài giờ cao điểm và sao lưu kết quả; tuần sau chạy phân tích đã đăng ký trước, phân tích lỗi và vẽ biểu đồ. Giai đoạn 2 là hoàn thiện khoá luận: điền phần kết quả vào Chương 5, viết Chương 6, gửi Thầy phần kết quả, rồi sửa các chương và dựng file theo template của Khoa. Giai đoạn 3 giữ như kế hoạch: gửi bản thảo trước 13/01, sửa theo góp ý, kiểm tra Turnitin, Thầy ký xác nhận và nộp trước 23 giờ 59 ngày 23/01/2027.");
}

// ---------- 9. Rủi ro ----------
{
  const s = contentSlide("Khó khăn, rủi ro và giải pháp", "Rủi ro trước mắt là Gemini quá tải; thanh toán Gemini đã giải quyết bằng phương án dự phòng");
  const risks = [
    ["Gemini quá tải (lỗi 503)", "Lỗi tạm thời của Google; không đổi model hay khoá. Script tự chạy lại, giữ câu đã xong; chạy buổi tối và ban đêm. Còn ~1,5–2 giờ"],
    ["Chưa chấm, chưa có độ chính xác", "Chấm ngay khi đủ 10 cấu hình, ngoài giờ cao điểm (~13 giờ). DeepSeek 10,9 USD, đủ cho ước tính 7,1 USD"],
    ["Dữ liệu ở một máy, chưa sao lưu", "Sao lưu results và cache ra ngoài repo ngay khi chạy xong, trước khi chấm"],
    ["Tập kiểm thử cuối có thể không ủng hộ H2, H3", "Phép thử đã đăng ký trước, không đổi theo kết quả; báo cáo trung thực"],
    ["Trùng với báo cáo DACNTT", "Viết mới, trích dẫn phần kế thừa; kiểm trùng trước khi giao mỗi chương"],
    ["Còn khoảng 6 tuần", "Phần lớn đã có nháp; gửi Thầy kết quả ở tuần 21, bản thảo trước 13/01"],
  ];
  risks.forEach(([r, g], i) => {
    const col = i % 3, row = Math.floor(i / 3);
    const x = 0.6 + col * 4.1, y = 1.65 + row * 2.6;
    card(s, x, y, 3.85, 2.4, { fill: C.white });
    s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x, y, w: 3.85, h: 0.85, rectRadius: 0.1, fill: { color: i === 0 ? C.redBg : C.amberBg }, line: { color: i === 0 ? C.redBg : C.amberBg } });
    text(s, r, x + 0.15, y + 0.05, 3.55, 0.75, { size: 13.5, bold: true, color: i === 0 ? C.red : C.amber, valign: "middle" });
    text(s, g, x + 0.15, y + 0.95, 3.55, 1.4, { size: 12.5 });
  });
  s.addNotes("Rủi ro trước mắt là Gemini quá tải. Đây là lỗi tạm thời của Google nên em không đổi model hay khoá; script tự chạy lại, và em sẽ chạy vào buổi tối vì đêm qua không gặp lỗi. Thứ hai là chưa chấm nên chưa có độ chính xác; em sẽ chấm ngay khi đủ 10 cấu hình, ngoài giờ cao điểm của DeepSeek, số dư hiện tại đủ cho ước tính. Thứ ba là dữ liệu chỉ nằm trên một máy, em sẽ sao lưu trước khi chấm. Thứ tư là tập kiểm thử cuối có thể không ủng hộ giả thuyết H2, H3; phép thử đã đăng ký trước nên em sẽ báo cáo đúng kết quả. Thứ năm là trùng với báo cáo DACNTT, em kiểm trùng trước khi giao mỗi chương. Cuối cùng là thời gian còn khoảng 6 tuần.");
}

// ---------- 10. Tổng kết ----------
{
  const s = contentSlide("Tổng kết và xin ý kiến", "Tập kiểm thử cuối gần xong, kết quả sơ bộ nhất quán với dev; tuần này chấm điểm");
  const done = [["Khoá Gemini trả phí", "Từ 09/12, cùng model và endpoint; không phải chạy lại dev"],
                ["Tập kiểm thử cuối 8/10 cấu hình", "1.041/1.220 câu; còn 2 ablation, dừng vì Gemini quá tải"],
                ["Kết quả sơ bộ", "B4 từ chối đúng 24/33 ca thiếu căn cứ (B1: 11/33); tranh luận vẫn là khối chính"],
                ["Khoá luận", "Nháp Chương 1–4, khung Chương 5, phần đầu; kiểm trùng với DACNTT"]];
  done.forEach(([h, d], i) => {
    const col = i % 2, row = Math.floor(i / 2);
    const x = 0.9 + col * 5.9, y = 1.7 + row * 1.35;
    card(s, x, y, 5.6, 1.15);
    numberBadge(s, i + 1, x + 0.18, y + 0.33);
    text(s, h, x + 0.8, y + 0.08, 4.7, 0.42, { size: 15, bold: true, color: C.navy });
    text(s, d, x + 0.8, y + 0.48, 4.7, 0.62, { size: 12.5 });
  });
  s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x: 0.9, y: 4.5, w: 11.5, h: 1.25, rectRadius: 0.12, fill: { color: C.white }, line: { color: C.blue, width: 1.25, dashType: "dash" } });
  s.addText(bullets([
    "Em xin phép gửi Thầy bảng kết quả chấm đầy đủ của tập kiểm thử cuối ngay khi chấm xong (dự kiến tuần 19–20).",
    "Em xin hẹn lịch gửi bản thảo (trước 13/01) và ký xác nhận (18–22/01); Thầy tiện nhận qua mail hay ELIT?",
  ], 13.5), { x: 1.05, y: 4.55, w: 11.2, h: 1.15, fontFace: FONT, valign: "middle", italic: true, margin: 0.05, isTextBox: true });
  text(s, "Em xin trân trọng cảm ơn Thầy đã lắng nghe.", 0.6, 5.95, 12.05, 0.7, { size: 30, bold: true, color: C.blue, align: "center", valign: "middle" });
  s.addNotes("Tóm lại, em đã có khoá Gemini trả phí và chạy được 8 trên 10 cấu hình của tập kiểm thử cuối. Kết quả sơ bộ về khả năng từ chối nhất quán với dev: B4 từ chối đúng 24 trên 33 ca thiếu căn cứ, và tranh luận vẫn là khối đóng góp chính. Khoá luận đã có nháp Chương 1 đến 4, khung Chương 5 và phần đầu. Tuần này em chạy nốt 2 ablation và chấm điểm. Em xin phép gửi Thầy bảng kết quả chấm đầy đủ ngay khi xong, và xin hẹn lịch gửi bản thảo cùng lịch ký xác nhận. Em xin cảm ơn Thầy đã lắng nghe.");
}

pres.writeFile({ fileName: OUT }).then(f => console.log("wrote", f));
