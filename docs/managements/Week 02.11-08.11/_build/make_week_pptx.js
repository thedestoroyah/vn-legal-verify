// Sinh slide báo cáo tiến độ tuần 02/11 – 08/11/2026, cùng phong cách deck giữa kỳ (Mid_Term/_build/make_pptx.js).
// Chạy: NODE_PATH=<thư mục node_modules có pptxgenjs@3.12.0> node make_week_pptx.js <out.pptx>
const path = require("path");
const pptxgen = require("pptxgenjs");

const OUT = process.argv[2] || "out.pptx";
const LOGO = path.join(__dirname, "../../Mid_Term/_build/logos.png");
const C = { navy: "2C5EAD", blue: "1591DC", sky: "C4E2F5", pale: "EAF4FC", ink: "1F2937", gray: "6B7280",
            green: "16A34A", greenBg: "DCFCE7", amber: "B45309", amberBg: "FEF3C7", red: "DC2626", redBg: "FEE2E2", white: "FFFFFF" };
const FONT = "Arial";
const FOOT = "KLTN 2026–2027 | Báo cáo tiến độ tuần 02/11 – 08/11/2026";

const pres = new pptxgen();
pres.layout = "LAYOUT_WIDE";
pres.author = "Phạm Huỳnh Quốc Đạt";
pres.title = "Báo cáo tiến độ tuần 02/11 – 08/11/2026";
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
  chip(s, "Tuần 13–14 · 30/10 – 06/11/2026", 0.95, 4.3, 3.6, C.navy, C.white, 0.36, 12);
  s.addText([
    { text: "BÁO CÁO TIẾN ĐỘ TUẦN 02/11 – 08/11/2026 — KHOÁ LUẬN TỐT NGHIỆP", options: { bold: true, color: C.navy, breakLine: true } },
    { text: "Trường Đại học Tôn Đức Thắng", options: { bold: true, color: C.navy } }, { text: " | Khoa Công nghệ Thông tin", options: { breakLine: true } },
    { text: "Sinh viên thực hiện: ", options: { bold: true, color: C.navy } }, { text: "52300098 – Phạm Huỳnh Quốc Đạt", options: { breakLine: true } },
    { text: "Giảng viên hướng dẫn: ", options: { bold: true, color: C.navy } }, { text: "PGS.TS. Lê Anh Cường" },
  ], { x: 0.95, y: 4.95, w: 7.4, h: 1.5, fontFace: FONT, fontSize: 13, color: C.ink, paraSpaceAfter: 4, margin: 0, isTextBox: true });
  const layers = [["150 case, đã đóng băng", "28 dev / 122 khoá, người học Luật đã kiểm"], ["B2, B3, B4 đã cài đặt", "Kế hoạch 2 xong Task 1–10, 305 test đạt"], ["Kết quả dev 6 cấu hình", "20 case, chưa phải kết luận"]];
  layers.forEach(([h, d], i) => {
    const x = 8.75 + i * 0.3, y = 3.0 + i * 1.05;
    s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x, y, w: 3.35, h: 0.9, rectRadius: 0.1, fill: { color: i === 2 ? C.navy : C.white },
      line: { color: C.blue, width: 1.25 }, shadow: { type: "outer", color: "9CA3AF", blur: 4, offset: 2, angle: 90, opacity: 0.35 } });
    text(s, h, x + 0.15, y + 0.08, 3.1, 0.38, { size: 14, bold: true, color: i === 2 ? C.white : C.navy });
    text(s, d, x + 0.15, y + 0.45, 3.1, 0.35, { size: 11, color: i === 2 ? C.sky : C.gray });
  });
  s.addNotes("Kính chào Thầy. Em là Phạm Huỳnh Quốc Đạt, MSSV 52300098. Hôm nay em xin báo cáo tiến độ khoá luận cho tuần 02/11 đến 08/11, tức phần việc từ sau báo cáo trước đến ngày 06/11, ứng với cuối tuần 13 và đầu tuần 14 trong kế hoạch. Tuần này có ba kết quả chính: bộ dữ liệu kiểm thử đủ 150 case và đã đóng băng; đã cài đặt xong B2, B3, B4; và lần đầu có kết quả của cả 6 cấu hình trên tập dev. Sau đó em sẽ đánh giá tiến độ, trình bày kế hoạch tiếp theo và các rủi ro.");
}

// ---------- 2. Tổng quan tuần ----------
{
  const s = contentSlide("Tổng quan tuần", "30/10 – 06/11: đủ bộ test, cài xong B2–B4, có kết quả dev; sớm hơn kế hoạch khoảng 3–4 tuần");
  const stats = [["150", "case đã duyệt, người học Luật đã kiểm"], ["122", "case khoá đã đóng băng (28 dev)"], ["6 + 4", "cấu hình và biến thể ablation"], ["305", "bài kiểm thử tự động đạt"]];
  stats.forEach(([n, d], i) => {
    const x = 0.6 + i * 3.06;
    card(s, x, 1.65, 2.88, 1.45, { fill: i < 3 ? C.pale : C.white });
    text(s, n, x, 1.72, 2.88, 0.75, { size: 32, bold: true, color: C.navy, align: "center", valign: "middle", margin: 0 });
    text(s, d, x + 0.1, 2.48, 2.68, 0.5, { size: 12.5, align: "center", margin: 0 });
  });
  card(s, 0.6, 3.4, 6.9, 3.35, { fill: C.white });
  text(s, "Việc đã làm", 0.8, 3.5, 6.5, 0.42, { size: 17, bold: true, color: C.navy });
  s.addText(bullets([
    [{ text: "Bộ test: ", bold: true }, { text: "từ 80 lên 150 case; đóng băng trước khi xem kết quả B2–B4" }],
    [{ text: "Kế hoạch 2: ", bold: true }, { text: "cài B2, B3, B4, 4 ablation, dò τ, đo độ khớp giám khảo" }],
    [{ text: "Rà soát toàn nhánh: ", bold: true }, { text: "tìm và sửa lỗi nghiêm trọng trước khi chạy thật" }],
    [{ text: "Chạy dev: ", bold: true }, { text: "6 cấu hình trên 20 case; chọn τ = 0,7" }],
    [{ text: "Phân tích ③: ", bold: true }, { text: "tìm nguyên nhân bộ kiểm chứng ít tác dụng, chỉnh trên dev" }],
  ], 13.5), { x: 0.8, y: 3.95, w: 6.55, h: 2.75, fontFace: FONT, valign: "top", margin: 0.05, isTextBox: true });
  card(s, 7.75, 3.4, 4.9, 3.35, { fill: C.greenBg, line: C.green });
  text(s, "Quyết định của tác giả", 7.95, 3.5, 4.5, 0.42, { size: 17, bold: true, color: C.green });
  s.addText(bullets([
    [{ text: "Đóng băng sớm ", bold: true, color: C.green }, { text: "tập khoá, trước khi xem kết quả" }],
    [{ text: "Mở rộng ", bold: true, color: C.green }, { text: "lên 150 case, tỉ lệ 30/40/40/40" }],
    [{ text: "Bỏ Batch API: ", bold: true, color: C.green }, { text: "chênh lệch dưới 2 USD" }],
    [{ text: "τ = 0,7 ", bold: true, color: C.green }, { text: "(xem lại khi đủ 28 case)" }],
    [{ text: "Không thêm Nghị định: ", bold: true, color: C.green }, { text: "ghi vào giới hạn" }],
  ], 13.5), { x: 7.95, y: 3.95, w: 4.55, h: 2.75, fontFace: FONT, valign: "top", margin: 0.05, isTextBox: true });
  s.addNotes("Đây là tổng quan tuần. Bốn con số chính: 150 case đã duyệt và đã được người học Luật kiểm; 122 case khoá đã đóng băng, còn 28 case dev; 6 cấu hình cộng 4 biến thể ablation đã cài đặt; và 305 bài kiểm thử tự động đều đạt. Bên trái là các việc đã làm. Bên phải là các quyết định của em trong tuần: đóng băng tập khoá trước khi xem kết quả, mở rộng bộ test lên 150 case, bỏ Batch API vì chênh lệch chi phí dưới 2 đô la, chọn tau bằng 0,7 và sẽ xem lại khi có đủ 28 case, và không bổ sung Nghị định vào kho mà ghi vào giới hạn của khoá luận.");
}

// ---------- 3. Kết quả 1: Kế hoạch 2 ----------
{
  const s = contentSlide("Kết quả 1: Cài đặt B2, B3, B4 (Kế hoạch 2)", "Mỗi task cài đặt theo TDD, review độc lập; 305 bài kiểm thử đạt");
  const head = ["Task", "Tình trạng"].map(t => ({ text: t, options: { bold: true, color: C.white, fill: { color: C.navy } } }));
  const rows = [
    [{ text: "Khối dùng chung, ghi trace" }, st("Xong", "ok")],
    [{ text: "Kiểm chứng 2 tầng ③" }, st("Xong", "ok")],
    [{ text: "Vòng sửa ⑤ và B3" }, st("Xong", "ok")],
    [{ text: "Tranh luận ② và B2" }, st("Xong", "ok")],
    [{ text: "Thứ bậc luật ④" }, st("Xong", "ok")],
    [{ text: "B4, cổng ⑥, 4 ablation" }, st("Xong", "ok")],
    [{ text: "Dò τ, đường cong độ phủ" }, st("Xong", "ok")],
    [{ text: "Đo độ khớp giám khảo – người" }, st("Xong, chờ chấm tay", "part")],
    [{ text: "Chạy dev (dev-v2, 20 case)" }, st("Xong", "ok")],
    [{ text: "Bộ chạy Batch API" }, st("Bỏ", "adj")],
  ];
  s.addTable([head, ...rows], { x: 0.6, y: 1.6, w: 6.9, colW: [4.4, 2.5], fontFace: FONT, fontSize: 12.5, color: C.ink, border: { type: "solid", color: "BFDBFE", pt: 0.75 }, rowH: 0.45, valign: "middle", margin: 0.06 });
  card(s, 7.75, 1.65, 4.9, 2.7, { fill: C.amberBg, line: C.amber });
  text(s, "Lỗi lớn: mã có ngoặc vuông", 7.9, 1.72, 4.6, 0.4, { size: 14.5, bold: true, color: C.amber });
  text(s, "Gemini trả mã [LTM2005_Dieu301], kho không nhận ra: ở B1 chỉ 4/34 mã được nhận, bỏ ngoặc thì 34/34. Tầng ③ và ④ gần như không chạy, test giả không phát hiện. Đã sửa chung cho mọi cấu hình, chạy lại B0, B1, B1+ và thêm test hồi quy.",
    7.9, 2.12, 4.6, 2.2, { size: 12.5 });
  card(s, 7.75, 4.55, 4.9, 2.2, { fill: C.white, line: C.navy, lineW: 1.25 });
  text(s, "Rà soát toàn nhánh trước khi chạy thật", 7.9, 4.62, 4.6, 0.4, { size: 14, bold: true, color: C.navy });
  s.addText(bullets([
    "Prompt phản biện dễ gây từ chối hàng loạt",
    "Bản tổng hợp thiếu câu nền so với B1",
    "Prompt truy vấn có gợi ý gần với bộ test",
  ], 12.5), { x: 7.9, y: 5.05, w: 4.6, h: 1.65, fontFace: FONT, valign: "top", margin: 0.05, isTextBox: true });
  s.addNotes("Kết quả đầu tiên là Kế hoạch 2. Em đã cài xong B2 tranh luận đa tác nhân, B3 kiểm chứng bằng công cụ, B4 đầy đủ 6 khối, 4 biến thể ablation, công cụ dò tau và công cụ đo độ khớp giữa giám khảo và người. Bộ chạy Batch API được bỏ vì chênh lệch chi phí không đáng. Trước khi chạy thật, em cho review toàn nhánh trên dữ liệu thật và tìm ra một lỗi nghiêm trọng: Gemini trả mã trích dẫn có ngoặc vuông nên kho không nhận ra, ở B1 chỉ 4 trên 34 mã được nhận, bỏ ngoặc thì đủ 34. Lỗi này làm tầng kiểm chứng và tầng thứ bậc gần như không chạy, mà test giả không phát hiện. Em đã sửa chung cho mọi cấu hình và chạy lại B0, B1, B1+. Bài học là luôn chạy thử với đầu ra thật trước khi chạy cả tập.");
}

// ---------- 4. Kết quả 2: Bộ test ----------
{
  const s = contentSlide("Kết quả 2: Bộ dữ liệu kiểm thử — 150 case", "Tác giả và người học Luật đã duyệt cả 150; đóng băng ngày 06/11, sớm hơn mốc 30/11");
  const labels = ["BLDS", "BLLĐ", "LDN", "LTM"];
  s.addChart(pres.charts.BAR, [
    { name: "Một bước", labels, values: [9, 7, 7, 7] },
    { name: "Nhiều bước", labels, values: [10, 10, 10, 10] },
    { name: "Xung đột", labels, values: [0, 14, 12, 14] },
    { name: "Thiếu căn cứ", labels, values: [10, 10, 10, 10] },
  ], {
    x: 0.6, y: 1.6, w: 6.6, h: 4.5, barDir: "bar", barGrouping: "stacked", chartColors: [C.navy, C.blue, "7CC4EE", "6B7280"],
    showValue: true, dataLabelFormatCode: "0;-0;;", dataLabelFontSize: 11, dataLabelColor: C.white, dataLabelFontFace: FONT, showLegend: true, legendPos: "b",
    legendFontFace: FONT, legendFontSize: 12, catAxisLabelFontFace: FONT, valAxisLabelFontFace: FONT, catAxisLabelFontSize: 13,
    valAxisLabelFontSize: 10, valAxisMinVal: 0, valAxisMaxVal: 45, valGridLine: { color: "E5E7EB", size: 0.5 }, catGridLine: { style: "none" },
    showTitle: true, title: "Số case theo luật và nhóm", titleFontSize: 13, titleColor: C.navy, titleFontFace: FONT,
  });
  text(s, "Tập dev 28 case, tập khoá 122 case; case con luôn cùng tập với case cha.", 0.6, 6.2, 6.6, 0.4, { size: 12, italic: true, color: C.gray });
  const tiles = [["30", "một bước"], ["40", "nhiều bước"], ["40", "xung đột (22 cặp)"], ["40", "thiếu căn cứ"]];
  tiles.forEach(([n, d], i) => {
    const x = 7.5 + (i % 2) * 2.6, y = 1.6 + Math.floor(i / 2) * 1.15;
    card(s, x, y, 2.45, 1.02, { fill: C.greenBg, line: C.green });
    text(s, n, x, y + 0.03, 2.45, 0.55, { size: 24, bold: true, color: C.green, align: "center", valign: "middle", margin: 0 });
    text(s, d, x, y + 0.58, 2.45, 0.38, { size: 13, align: "center", margin: 0 });
  });
  card(s, 7.5, 3.98, 5.15, 2.77, { fill: C.white, line: C.navy, lineW: 1.25 });
  text(s, "Vì sao mở rộng và bảo đảm khách quan", 7.65, 4.03, 4.9, 0.4, { size: 14, bold: true, color: C.navy });
  s.addText(bullets([
    "Sai số 95% của tỉ lệ ở nhóm thiếu căn cứ: ±21% → ±14%",
    "Nháp do tác nhân AI ở ngữ cảnh riêng soạn, bị cấm đọc kết quả và prompt",
    "Đóng băng lần 1 trước khi xem kết quả B2–B4; vân tay 82 case cũ không đổi",
    "Người học Luật kiểm sau cùng; case không đạt ghi lý do loại",
  ], 12), { x: 7.65, y: 4.42, w: 4.9, h: 2.3, fontFace: FONT, valign: "top", margin: 0.05, isTextBox: true });
  s.addNotes("Kết quả thứ hai là bộ dữ liệu kiểm thử, hiện đủ 150 case: 30 một bước, 40 nhiều bước, 40 xung đột trên 22 cặp quy định và 40 thiếu căn cứ. Em và người học Luật đã duyệt cả 150. Em mở rộng từ 102 lên 150 case vì với 18 case thiếu căn cứ trong tập khoá, sai số 95 phần trăm của một tỉ lệ khoảng cộng trừ 21 phần trăm, quá lớn để so sánh; sau mở rộng còn khoảng cộng trừ 14. Để giữ khách quan, nháp case mới do một tác nhân AI ở ngữ cảnh riêng soạn và bị cấm đọc kết quả cũng như prompt. Tập khoá được đóng băng lần đầu trước khi em xem kết quả B2 đến B4, và khi đóng băng lại, em kiểm bằng code rằng vân tay của 82 case cũ không đổi.");
}

// ---------- 5. Kết quả 3: Kết quả dev ----------
{
  const s = contentSlide("Kết quả 3: 6 cấu hình trên tập dev", "Tag dev-v2, 20 case (16 trả lời được, 4 thiếu căn cứ); số liệu để chỉnh, chưa phải kết luận");
  const head = ["Cấu hình", "Đúng /16", "Từ chối đúng /4", "Tổng /20", "Từ chối nhầm", "F_claim", "E1", "Lượt LLM"].map(t => ({ text: t, options: { bold: true, color: C.white, fill: { color: C.navy }, align: "center" } }));
  const data = [
    ["B0", "7", "0", "7", "0", "0,741", "4", "1,05"], ["B1", "10", "2", "12", "2", "0,935", "0", "1"], ["B1+", "9", "2", "11", "4", "0,972", "0", "3"],
    ["B2", "15", "1", "16", "0", "0,975", "0", "10"], ["B3", "10", "2", "12", "2", "0,935", "0", "1,8"],
    ["B4, τ = 0", "11", "3", "14", "4", "0,988", "0", "13"], ["B4, τ = 0,7", "11", "4", "15", "4", "0,988", "0", "13"],
  ];
  const mark = { 1: "B2", 2: "B4, τ = 0,7", 3: "B2", 4: "B2" };
  const rows = data.map(r => r.map((t, j) => {
    const best = mark[j] === r[0];
    const bad = j === 6 && t === "4";
    const o = { align: j ? "center" : "left", bold: j === 0 || best };
    if (best) { o.color = C.green; o.fill = { color: C.greenBg }; }
    if (bad) { o.color = C.red; o.fill = { color: C.redBg }; o.bold = true; }
    return { text: t, options: o };
  }));
  s.addTable([head, ...rows], { x: 0.6, y: 1.6, w: 8.1, colW: [1.5, 0.85, 1.15, 0.85, 1.05, 0.95, 0.65, 1.1], fontFace: FONT, fontSize: 12.5, color: C.ink, border: { type: "solid", color: "BFDBFE", pt: 0.75 }, rowH: 0.42, valign: "middle", margin: 0.05 });
  card(s, 0.6, 5.3, 8.1, 1.45, { fill: C.white, line: C.navy, lineW: 1.25 });
  text(s, "Đường cong τ của B4", 0.75, 5.35, 7.8, 0.36, { size: 13.5, bold: true, color: C.navy });
  text(s, "τ từ 0 đến 0,6: coverage 0,65, selective accuracy 0,846, FAR 0,25.\nτ từ 0,7 đến 1,0: coverage 0,60, selective accuracy 0,917, FAR 0. Đường cong chỉ đổi ở một case nên τ ít tín hiệu.",
    0.75, 5.7, 7.8, 1.0, { size: 12.5 });
  card(s, 8.95, 1.6, 3.7, 5.15, { fill: C.white });
  text(s, "Nhận xét trung thực", 9.1, 1.68, 3.4, 0.4, { size: 15, bold: true, color: C.navy });
  s.addText(bullets([
    [{ text: "B2 cao nhất ", bold: true, color: C.green }, { text: "(16/20), B4 xếp sau (15/20)" }],
    [{ text: "B4 dẫn từ chối đúng ", bold: true, color: C.green }, { text: "(4/4) nhưng từ chối nhầm 4/16" }],
    [{ text: "B3 trùng hệt B1: ", bold: true, color: C.red }, { text: "kiểm chứng không yêu cầu sửa case nào" }],
    [{ text: "B0 bịa mã ", bold: true, color: C.red }, { text: "ở 4 case; cấu hình có RAG không bịa" }],
  ], 13), { x: 9.05, y: 2.1, w: 3.5, h: 4.55, fontFace: FONT, valign: "top", margin: 0.05, isTextBox: true });
  s.addNotes("Kết quả thứ ba là lần đầu có số liệu của cả 6 cấu hình trên tập dev, 20 case, trong đó 16 case trả lời được và 4 case thiếu căn cứ. Em nhấn mạnh đây là số liệu để chỉnh, chưa phải kết luận. B2 đạt điểm cao nhất, 16 trên 20. B4 ở tau bằng 0,7 xếp sau, 15 trên 20. B4 dẫn đầu ở việc từ chối đúng, cả 4 trên 4 case thiếu căn cứ, nhưng từ chối nhầm 4 trên 16 case trả lời được, còn B2 không từ chối nhầm nhưng chỉ từ chối đúng 1 trên 4. B3 cho kết quả trùng hệt B1 vì bộ kiểm chứng không yêu cầu sửa case nào, đây là vấn đề em phân tích ở slide sau. B0 bịa mã trích dẫn ở 4 case, còn mọi cấu hình có truy xuất không bịa mã nào. Đường cong tau chỉ đổi ở một case, nên giá trị 0,7 ít tín hiệu.");
}

// ---------- 6. Phân tích ③ ----------
{
  const s = contentSlide("Phát hiện: bộ kiểm chứng ③ còn yếu", "Phát lại bước kiểm chứng trên 16 câu của B3 (6 sai, 10 đúng), không gọi lại toàn pipeline");
  const head = ["Biến thể", "Bắt được câu sai", "Báo nhầm câu đúng"].map(t => ({ text: t, options: { bold: true, color: C.white, fill: { color: C.navy }, align: "center" } }));
  const rows = [
    [{ text: "Prompt cũ, thêm kết luận" }, { text: "1/6", options: { align: "center" } }, { text: "3/10", options: { align: "center" } }],
    [{ text: "Prompt mới, thêm kết luận" }, { text: "1/6", options: { align: "center" } }, { text: "1/10", options: { align: "center" } }],
    [{ text: "Prompt mới, không thêm kết luận (đã chọn)", options: { bold: true, color: C.green, fill: { color: C.greenBg } } }, { text: "1/6", options: { align: "center", bold: true, color: C.green, fill: { color: C.greenBg } } }, { text: "0/10", options: { align: "center", bold: true, color: C.green, fill: { color: C.greenBg } } }],
  ];
  s.addTable([head, ...rows], { x: 0.6, y: 1.6, w: 7.2, colW: [4.0, 1.6, 1.6], fontFace: FONT, fontSize: 12.5, color: C.ink, border: { type: "solid", color: "BFDBFE", pt: 0.75 }, rowH: 0.48, valign: "middle", margin: 0.06 });
  card(s, 0.6, 3.75, 3.5, 1.45, { fill: C.redBg, line: C.red });
  text(s, "Gemini", 0.6, 3.8, 3.5, 0.36, { size: 14, bold: true, color: C.red, align: "center" });
  text(s, "Dùng prompt tách mệnh đề của giám khảo: bắt 1/4 câu sai", 0.7, 4.17, 3.3, 0.95, { size: 12.5, align: "center" });
  card(s, 4.3, 3.75, 3.5, 1.45, { fill: C.greenBg, line: C.green });
  text(s, "DeepSeek", 4.3, 3.8, 3.5, 0.36, { size: 14, bold: true, color: C.green, align: "center" });
  text(s, "Cùng prompt đó: bắt 3/4 câu sai (nhãn đúng/sai cũng do DeepSeek chấm)", 4.4, 4.17, 3.3, 0.95, { size: 12.5, align: "center" });
  text(s, "→ Hạn chế chủ yếu do model tự kiểm đầu ra của chính nó, không phải do câu chữ prompt.", 0.6, 5.3, 7.2, 0.6, { size: 13.5, bold: true, color: C.navy, valign: "middle" });
  text(s, "Mệnh đề được kiểm phần lớn là câu chép lại luật nên đúng thật; lỗi nằm ở phần áp dụng vào tình huống. Số liệu rất ít case, chỉ để định hướng.", 0.6, 5.9, 7.2, 0.85, { size: 12.5, italic: true, color: C.gray });
  card(s, 8.05, 1.6, 4.6, 5.15, { fill: C.white, line: C.navy, lineW: 1.25 });
  text(s, "Đã chỉnh trên dev (chưa chạy chính thức)", 8.2, 1.67, 4.3, 0.4, { size: 14, bold: true, color: C.navy });
  s.addText(bullets([
    "Prompt ③ phân biệt mệnh đề nêu quy định và mệnh đề áp dụng",
    "Phản biện chỉ nêu sự việc, không nêu quy định pháp luật",
    "④ không báo xung đột khi Điều không áp dụng được hoặc dẫn chiếu sang BLDS",
  ], 12.5), { x: 8.2, y: 2.08, w: 4.3, h: 2.15, fontFace: FONT, valign: "top", margin: 0.05, isTextBox: true });
  text(s, "Chạy thử 8 case, chưa chấm", 8.2, 4.2, 4.3, 0.36, { size: 13, bold: true, color: C.amber });
  s.addText(bullets([
    "ld_mh_06 hết từ chối nhầm; ds_mh_03 trả lời nhưng F_claim 0,33",
    "cf_D5_2, cf_L8_1 vẫn bị phản biện chặn",
    "tm_in_04 tụt: F_claim 0,67 → 1,0, ở τ = 0,7 không còn bị chặn (từ chối đúng 4/4 → 3/4)",
  ], 12), { x: 8.2, y: 4.55, w: 4.3, h: 2.15, fontFace: FONT, valign: "top", margin: 0.05, isTextBox: true });
  s.addNotes("Vì B3 trùng hệt B1, em phát lại riêng bước kiểm chứng trên 16 câu của B3, gồm 6 câu sai và 10 câu đúng. Em phát hiện các mệnh đề được kiểm phần lớn là câu chép lại luật nên đúng thật, còn lỗi nằm ở phần áp dụng vào tình huống. Nhưng đưa thêm kết luận vào bước kiểm chứng cũng không bắt được thêm câu sai nào, mà còn báo nhầm nhiều hơn. Em thử dùng prompt tách mệnh đề của giám khảo trên Gemini thì chỉ bắt 1 trên 4 câu sai, còn DeepSeek với cùng prompt bắt 3 trên 4, tuy nhãn đúng sai cũng do DeepSeek chấm nên so sánh này không độc lập hẳn. Vì vậy em nhận định hạn chế chủ yếu là do model tự kiểm đầu ra của chính nó. Em quyết định giữ Gemini, dùng prompt mới không báo nhầm, và không dùng DeepSeek cho bước này vì đó là model giám khảo. Em cũng sửa một đợt các nguyên nhân khiến B4 từ chối nhầm; chạy thử trên 8 case cho thấy mới khắc phục được một phần, đồng thời case tm_in_04 không còn bị chặn ở tau 0,7, nên riêng 8 case này kết quả B4 chưa tăng. Kết quả chính thức sẽ có sau lượt chạy 28 case.");
}

// ---------- 7. Tiến độ ----------
{
  const s = contentSlide("Đánh giá tiến độ so với kế hoạch của Khoa", "Tuần 14/25 (đã qua khoảng 52% thời gian); sớm khoảng 3–4 tuần; hạn nộp giữ nguyên");
  const t0 = Date.UTC(2026, 7, 6), t1 = Date.UTC(2027, 2, 6), X0 = 0.9, X1 = 12.4;
  const px = (y, m, d) => X0 + (Date.UTC(y, m - 1, d) - t0) / (t1 - t0) * (X1 - X0);
  const yAxis = 2.75;
  s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x: X0, y: yAxis - 0.09, w: X1 - X0, h: 0.18, rectRadius: 0.09, fill: { color: "E5E7EB" }, line: { color: "E5E7EB" } });
  s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x: X0, y: yAxis - 0.09, w: px(2026, 11, 6) - X0, h: 0.18, rectRadius: 0.09, fill: { color: C.blue }, line: { color: C.blue } });
  const marks = [
    [2026, 8, 6, "06/08\nBắt đầu", true], [2026, 9, 23, "16–30/09\nGiữa kỳ", true], [2026, 11, 6, "06/11\nHôm nay, đã đóng băng", true],
    [2026, 11, 26, "26/11\nChạy tập khoá", false], [2027, 1, 23, "13–23/01\nNộp cuối kỳ", false], [2027, 2, 17, "15–20/02\nPhản biện", false], [2027, 3, 3, "01–06/03\nBảo vệ", false],
  ];
  marks.forEach(([y, m, d, label, past], i) => {
    const x = px(y, m, d);
    const today = label.includes("Hôm nay");
    s.addShape(pres.shapes.OVAL, { x: x - 0.14, y: yAxis - 0.14, w: 0.28, h: 0.28, fill: { color: today ? C.red : (past ? C.navy : C.white) }, line: { color: today ? C.red : C.navy, width: 2 } });
    const up = i % 2 === 0;
    s.addText(label, { x: x - 0.9, y: up ? yAxis - 0.95 : yAxis + 0.22, w: 1.8, h: 0.7, fontFace: FONT, fontSize: 11.5, bold: today, color: today ? C.red : C.ink, align: "center", valign: up ? "bottom" : "top", margin: 0, isTextBox: true });
  });
  const head = ["Tuần", "Kế hoạch", "Thực tế"].map(t => ({ text: t, options: { bold: true, color: C.white, fill: { color: C.navy } } }));
  const rows = [
    [{ text: "13 (29/10–04/11)" }, { text: "~30 case một bước; Chương 2" }, st("30/30; Chương 2 dời", "part")],
    [{ text: "14 (05–11/11)" }, { text: "Thiếu căn cứ; Chương 2; người học Luật" }, st("Xong; Chương 2 mới nháp", "ok")],
    [{ text: "15 (12–18/11)" }, { text: "Chia tập; chạy B0, B1, B1+" }, st("Xong sớm 05–06/11", "ok")],
    [{ text: "16–17" }, { text: "Người học Luật kiểm; đóng băng" }, st("Xong sớm 06/11", "ok")],
    [{ text: "17–19" }, { text: "Cài B2, B3, B4; chỉnh trên dev" }, st("Đã cài, đang chỉnh", "adj")],
  ];
  s.addTable([head, ...rows], { x: 0.6, y: 3.75, w: 8.1, colW: [1.8, 3.5, 2.8], fontFace: FONT, fontSize: 12, color: C.ink, border: { type: "solid", color: "BFDBFE", pt: 0.75 }, rowH: 0.47, valign: "middle", margin: 0.06 });
  card(s, 8.95, 3.75, 3.7, 3.0, { fill: C.white, line: C.navy, lineW: 1.25 });
  text(s, "Tự đánh giá", 9.1, 3.82, 3.4, 0.4, { size: 15, bold: true, color: C.navy });
  s.addText(bullets([
    [{ text: "Vượt: ", bold: true, color: C.green }, { text: "bộ test đóng băng, B2–B4 đã cài" }],
    [{ text: "Còn mở: ", bold: true, color: C.amber }, { text: "③ yếu, B4 từ chối nhầm; chạy 28 case, ablation; chấm tay" }],
    [{ text: "Điều chỉnh: ", bold: true, color: C.blue }, { text: "chạy tập khoá từ cuối tháng 11" }],
  ], 12.5), { x: 9.05, y: 4.22, w: 3.5, h: 2.5, fontFace: FONT, valign: "top", margin: 0.05, isTextBox: true });
  s.addNotes("Về tiến độ so với kế hoạch của Khoa: hôm nay là tuần 14 trên 25 tuần, đã qua khoảng 52 phần trăm thời gian. Các mốc của Khoa không đổi. Theo kế hoạch cũ, đóng băng tập khoá là trước 30/11, còn B2, B3, B4 là việc của tháng 12. Thực tế bộ test đã đóng băng ngày 06/11, và B2 đến B4 đã cài xong và chạy trên dev, sớm khoảng 3 đến 4 tuần. Phần còn mở là bộ kiểm chứng còn yếu, B4 từ chối nhầm nhiều, chưa chạy đủ 28 case và 4 ablation trên dev, em chưa chấm tay để đo độ khớp giám khảo, và Chương 2 mới là bản nháp. Em điều chỉnh: dùng thời gian dư để chỉnh và đo trên dev, rồi đưa lần chạy tập khoá lên cuối tháng 11.");
}

// ---------- 8. Kế hoạch ----------
{
  const s = contentSlide("Kế hoạch từ nay đến 23/01/2027", "Giữ ba giai đoạn như giữa kỳ; tuần 14–21 điều chỉnh vì đã xong sớm");
  const phases = [
    ["Giai đoạn 1", "đến 02/12/2026", "Chốt trên dev, chạy tập khoá", [
      "✓ Bộ test 150 case, đã đóng băng", "✓ Cài B2, B3, B4, 4 ablation",
      "Tuần 14: 6 cấu hình trên 28 case dev; 4 ablation", "Tuần 15: chấm tay; chốt τ; hợp nhất Kế hoạch 2",
      "Tuần 16: hoàn thiện Chương 2; bật thanh toán, nạp DeepSeek", "★ Tuần 17: chạy tập khoá 10 cấu hình × 122 case"]],
    ["Giai đoạn 2", "03/12 – 30/12/2026", "Phân tích kết quả", [
      "Tuần 18: hoàn tất chấm điểm tập khoá", "Tuần 19: phân tích lỗi E1–E5, thống kê, biểu đồ",
      "Tuần 20–21: dự phòng; viết Chương 3 và phần kết quả Chương 4"]],
    ["Giai đoạn 3", "31/12/2026 – 23/01/2027", "Viết và nộp", [
      "Chương 1–3 (31/12 – 06/01)", "Chương 4–5, gửi Thầy góp ý (trước 13/01)",
      "Turnitin, đóng gói source_code + readme", "Thầy ký xác nhận (18–22/01)", "★ Nộp trước 23:59 ngày 23/01/2027"]],
  ];
  phases.forEach(([p, d, h, items], i) => {
    const x = 0.6 + i * 4.1;
    card(s, x, 1.65, 3.85, 5.1, { fill: C.white });
    s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x, y: 1.65, w: 3.85, h: 1.15, rectRadius: 0.1, fill: { color: i === 0 ? C.navy : C.sky }, line: { color: i === 0 ? C.navy : C.sky } });
    text(s, p + " · " + d, x + 0.15, 1.72, 3.6, 0.4, { size: 12.5, bold: true, color: i === 0 ? C.sky : C.blue });
    text(s, h, x + 0.15, 2.1, 3.6, 0.6, { size: 17, bold: true, color: i === 0 ? C.white : C.navy, valign: "middle" });
    const runs = items.map(t => t.startsWith("★") ? [{ text: t, bold: true, color: C.navy }]
      : t.startsWith("✓") ? [{ text: t, color: C.green, bold: true }] : t);
    s.addText(bullets(runs, i === 0 ? 13 : 14), { x: x + 0.12, y: 2.95, w: 3.6, h: 3.7, fontFace: FONT, valign: "top", margin: 0.05, isTextBox: true });
  });
  s.addNotes("Kế hoạch từ nay đến hạn nộp vẫn chia ba giai đoạn, nhưng các tuần 14 đến 21 được điều chỉnh vì phần đầu đã xong sớm. Giai đoạn 1: tuần 14 chạy 6 cấu hình trên đủ 28 case dev và 4 ablation; tuần 15 em chấm tay để đo độ khớp giám khảo, chốt tau, rà soát và hợp nhất Kế hoạch 2; tuần 16 hoàn thiện Chương 2, bật thanh toán Gemini và nạp thêm DeepSeek; tuần 17 chạy tập khoá một lần, 10 cấu hình trên 122 case. Giai đoạn 2 trong tháng 12: hoàn tất chấm điểm, phân tích lỗi E1 đến E5, kiểm định thống kê, và có hai tuần dự phòng. Giai đoạn 3 giữ nguyên: viết các chương, xin Thầy góp ý, kiểm tra Turnitin và nộp trước 23 giờ 59 ngày 23/01/2027.");
}

// ---------- 9. Rủi ro ----------
{
  const s = contentSlide("Khó khăn, rủi ro và giải pháp", "Rủi ro chính chuyển từ bộ test sang hiệu quả của khung đề xuất");
  const risks = [
    ["Bộ kiểm chứng ③ yếu", "Chỉnh prompt, đo lại trên 28 case; không cải thiện thì báo cáo trung thực, phù hợp bài NLLP 2026"],
    ["B4 từ chối nhầm 4/16 case", "Chỉnh một đợt: mới khắc phục một phần và có một case tụt; dùng 8 case dev mới kiểm tra khớp quá mức"],
    ["Lỗi chỉ lộ trên dữ liệu thật", "Chạy thử với đầu ra thật trước khi chạy cả tập; test hồi quy dùng dạng thật"],
    ["Quota, chi phí và thời gian chấm", "Gemini có cache, khoá dự phòng; DeepSeek phải nạp thêm trước tập khoá (ước tính 5–9 USD); chấm ngoài giờ cao điểm, 10–15 giờ"],
    ["Kho chưa hợp nhất, không có Nghị định", "Giới hạn đã khoanh vùng: case đặt ngày trước sửa đổi, số liệu ghi trong dữ kiện; ghi vào khoá luận"],
    ["Xác nhận cuối kỳ 18–22/01", "Gửi bản thảo sớm, hẹn lịch với Thầy từ đầu tháng 1"],
  ];
  risks.forEach(([r, g], i) => {
    const col = i % 3, row = Math.floor(i / 3);
    const x = 0.6 + col * 4.1, y = 1.65 + row * 2.6;
    card(s, x, y, 3.85, 2.4, { fill: C.white });
    s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x, y, w: 3.85, h: 0.95, rectRadius: 0.1, fill: { color: C.amberBg }, line: { color: C.amberBg } });
    text(s, r, x + 0.15, y + 0.05, 3.55, 0.85, { size: 14.5, bold: true, color: C.amber, valign: "middle" });
    text(s, g, x + 0.15, y + 1.05, 3.55, 1.3, { size: 13.5 });
  });
  s.addNotes("Rủi ro chính giờ đã chuyển từ bộ test sang hiệu quả của khung đề xuất. Thứ nhất, bộ kiểm chứng còn yếu; em chỉnh prompt và đo lại trên 28 case, nếu không cải thiện thì báo cáo trung thực, phù hợp với nhận xét của bài NLLP 2026 rằng bước sửa cải thiện rất ít. Thứ hai, B4 từ chối nhầm nhiều; em chỉnh một đợt, mới khắc phục được một phần và có một case tụt, nên em dùng 8 case dev mới để kiểm tra có khớp quá mức không. Thứ ba, có những lỗi chỉ lộ trên dữ liệu thật, nên em luôn chạy thử trước. Thứ tư, quota, chi phí và thời gian chấm: khoá Gemini chính đã chạm trần 500 lượt mỗi ngày, nhưng mọi lượt gọi đều được cache; số dư DeepSeek chưa đủ cho tập khoá nên em sẽ nạp thêm, ước tính 5 đến 9 đô la; chấm ước tính 10 đến 15 giờ, chạy ngoài giờ cao điểm. Thứ năm, kho chưa hợp nhất sửa đổi và không có Nghị định, đây là giới hạn đã khoanh vùng và sẽ ghi vào khoá luận. Cuối cùng là lịch xác nhận cuối kỳ, em sẽ gửi bản thảo sớm.");
}

// ---------- 10. Tổng kết ----------
{
  const s = contentSlide("Tổng kết và xin ý kiến", "Bộ test đã đóng băng, B2–B4 đã cài; trọng tâm tuần tới là chạy đủ dev và đo độ khớp giám khảo");
  const done = [["Bộ dữ liệu kiểm thử", "150 case đã duyệt, người học Luật đã kiểm, 122 case khoá đã đóng băng"],
                ["Kế hoạch 2", "B2, B3, B4, 4 ablation, dò τ, đo độ khớp; 305 test đạt"],
                ["Kết quả dev", "B2 16/20, B4 15/20; bộ kiểm chứng ③ yếu, đã phân tích và chỉnh"],
                ["Tuần tới", "Chạy 6 cấu hình trên 28 case, 4 ablation; chấm tay; chốt lại τ"]];
  done.forEach(([h, d], i) => {
    const col = i % 2, row = Math.floor(i / 2);
    const x = 0.9 + col * 5.9, y = 1.7 + row * 1.35;
    card(s, x, y, 5.6, 1.15);
    numberBadge(s, i + 1, x + 0.18, y + 0.33);
    text(s, h, x + 0.8, y + 0.08, 4.7, 0.42, { size: 15, bold: true, color: C.navy });
    text(s, d, x + 0.8, y + 0.48, 4.7, 0.62, { size: 12.5 });
  });
  s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x: 0.9, y: 4.55, w: 11.5, h: 1.1, rectRadius: 0.12, fill: { color: C.white }, line: { color: C.blue, width: 1.25, dashType: "dash" } });
  text(s, "Em xin hẹn lịch gửi bản thảo đầy đủ và lịch ký xác nhận (18–22/01/2027) từ đầu tháng 1/2027; Thầy tiện nhận bản thảo qua mail hay ELIT?",
    1.05, 4.6, 11.2, 1.0, { size: 14, color: C.ink, valign: "middle", italic: true });
  text(s, "Em xin trân trọng cảm ơn Thầy đã lắng nghe.", 0.6, 5.95, 12.05, 0.7, { size: 30, bold: true, color: C.blue, align: "center", valign: "middle" });
  s.addNotes("Tóm lại, tuần này bộ test đã đủ 150 case và đóng băng, B2 đến B4 đã cài xong, và em đã có kết quả dev đầu tiên, trong đó B2 đạt 16 trên 20, B4 đạt 15 trên 20. Bộ kiểm chứng còn yếu, em đã phân tích nguyên nhân và chỉnh trên dev. Tuần tới em chạy 6 cấu hình trên đủ 28 case và 4 ablation, chấm tay để đo độ khớp giám khảo và chốt lại tau. Em xin hẹn với Thầy lịch gửi bản thảo đầy đủ và lịch ký xác nhận từ đầu tháng 1 năm 2027, và xin hỏi Thầy tiện nhận bản thảo qua mail hay ELIT. Em xin cảm ơn Thầy đã lắng nghe.");
}

pres.writeFile({ fileName: OUT }).then(f => console.log("wrote", f));
