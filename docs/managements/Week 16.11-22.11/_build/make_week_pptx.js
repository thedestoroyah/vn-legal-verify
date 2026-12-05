// Sinh slide báo cáo tiến độ tuần 16/11 – 22/11/2026, cùng phong cách deck giữa kỳ (Mid_Term/_build/make_pptx.js).
// Chạy: NODE_PATH=<thư mục node_modules có pptxgenjs@3.12.0> node make_week_pptx.js <out.pptx>
const path = require("path");
const pptxgen = require("pptxgenjs");

const OUT = process.argv[2] || "out.pptx";
const LOGO = path.join(__dirname, "../../Mid_Term/_build/logos.png");
const C = { navy: "2C5EAD", blue: "1591DC", sky: "C4E2F5", pale: "EAF4FC", ink: "1F2937", gray: "6B7280",
            green: "16A34A", greenBg: "DCFCE7", amber: "B45309", amberBg: "FEF3C7", red: "DC2626", redBg: "FEE2E2", white: "FFFFFF" };
const FONT = "Arial";
const FOOT = "KLTN 2026–2027 | Báo cáo tiến độ tuần 16/11 – 22/11/2026";

const pres = new pptxgen();
pres.layout = "LAYOUT_WIDE";
pres.author = "Phạm Huỳnh Quốc Đạt";
pres.title = "Báo cáo tiến độ tuần 16/11 – 22/11/2026";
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
  chip(s, "Tuần 14–16 · 07/11 – 20/11/2026", 0.95, 4.3, 3.6, C.navy, C.white, 0.36, 12);
  s.addText([
    { text: "BÁO CÁO TIẾN ĐỘ TUẦN 16/11 – 22/11/2026 — KHOÁ LUẬN TỐT NGHIỆP", options: { bold: true, color: C.navy, breakLine: true } },
    { text: "Trường Đại học Tôn Đức Thắng", options: { bold: true, color: C.navy } }, { text: " | Khoa Công nghệ Thông tin", options: { breakLine: true } },
    { text: "Sinh viên thực hiện: ", options: { bold: true, color: C.navy } }, { text: "52300098 – Phạm Huỳnh Quốc Đạt", options: { breakLine: true } },
    { text: "Giảng viên hướng dẫn: ", options: { bold: true, color: C.navy } }, { text: "PGS.TS. Lê Anh Cường" },
  ], { x: 0.95, y: 4.95, w: 7.4, h: 1.5, fontFace: FONT, fontSize: 13, color: C.ink, paraSpaceAfter: 4, margin: 0, isTextBox: true });
  const layers = [["Kết quả dev-v3", "6 cấu hình + 4 ablation trên 28 case"], ["Chốt τ = 0", "đo độ khớp giám khảo, review cuối mã"], ["Chờ chạy tập khoá", "Google chưa cho bật thanh toán Gemini"]];
  layers.forEach(([h, d], i) => {
    const x = 8.75 + i * 0.3, y = 3.0 + i * 1.05;
    s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x, y, w: 3.35, h: 0.9, rectRadius: 0.1, fill: { color: i === 2 ? C.navy : C.white },
      line: { color: C.blue, width: 1.25 }, shadow: { type: "outer", color: "9CA3AF", blur: 4, offset: 2, angle: 90, opacity: 0.35 } });
    text(s, h, x + 0.15, y + 0.08, 3.1, 0.38, { size: 14, bold: true, color: i === 2 ? C.white : C.navy });
    text(s, d, x + 0.15, y + 0.45, 3.1, 0.35, { size: 11, color: i === 2 ? C.sky : C.gray });
  });
  s.addNotes("Kính chào Thầy. Em là Phạm Huỳnh Quốc Đạt, MSSV 52300098. Em xin báo cáo tiến độ khoá luận cho tuần 16/11 đến 22/11, tính từ sau báo cáo trước đến ngày 20/11. Từ 07/11 đến 16/11 em không có phiên làm việc nào trên thực nghiệm, nên phần lớn công việc làm trong ngày 17/11. Có bốn kết quả chính: kết quả đầy đủ của 6 cấu hình và 4 ablation trên 28 case dev; đo độ khớp giữa giám khảo và em, rồi chốt tham số; phương pháp phân tích đăng ký trước; và nháp Chương 2. Việc chưa làm được là chạy tập khoá, vì Google chưa cho em bật thanh toán Gemini.");
}

// ---------- 2. Tổng quan tuần ----------
{
  const s = contentSlide("Tổng quan tuần", "07/11 – 20/11: xong chỉnh và đo trên dev; tập khoá đang chờ thanh toán Gemini");
  const stats = [["24/28", "B2 và B4 trên tập dev"], ["348", "bài kiểm thử tự động đạt (trước: 305)"], ["κ 0,64", "độ khớp câu trả lời, giám khảo – tác giả"], ["τ = 0", "ngưỡng cổng đã chốt"]];
  stats.forEach(([n, d], i) => {
    const x = 0.6 + i * 3.06;
    card(s, x, 1.65, 2.88, 1.45, { fill: i < 3 ? C.pale : C.white });
    text(s, n, x, 1.72, 2.88, 0.75, { size: 32, bold: true, color: C.navy, align: "center", valign: "middle", margin: 0 });
    text(s, d, x + 0.1, 2.48, 2.68, 0.5, { size: 12.5, align: "center", margin: 0 });
  });
  card(s, 0.6, 3.4, 6.9, 3.35, { fill: C.white });
  text(s, "Việc đã làm", 0.8, 3.5, 6.5, 0.42, { size: 17, bold: true, color: C.navy });
  s.addText(bullets([
    [{ text: "Chạy dev-v3: ", bold: true }, { text: "6 cấu hình và 4 ablation trên 28 case" }],
    [{ text: "Chấm tay: ", bold: true }, { text: "50 mệnh đề và 30 câu trả lời, đo độ khớp giám khảo" }],
    [{ text: "Kế hoạch 3: ", bold: true }, { text: "phân tích đăng ký trước, đã cài mã" }],
    [{ text: "Review cuối mã: ", bold: true }, { text: "sửa các lỗi trước tập khoá, viết quy trình chạy" }],
    [{ text: "Chương 2: ", bold: true }, { text: "nháp khoảng 7.600 chữ, chờ duyệt" }],
  ], 13.5), { x: 0.8, y: 3.95, w: 6.55, h: 2.75, fontFace: FONT, valign: "top", margin: 0.05, isTextBox: true });
  card(s, 7.75, 3.4, 4.9, 3.35, { fill: C.greenBg, line: C.green });
  text(s, "Quyết định của tác giả", 7.95, 3.5, 4.5, 0.42, { size: 17, bold: true, color: C.green });
  s.addText(bullets([
    [{ text: "τ = 0 ", bold: true, color: C.green }, { text: "thay cho τ = 0,7" }],
    [{ text: "MIN_QUOTE_CHARS = 0 ", bold: true, color: C.green }, { text: "sau khi chấm tay" }],
    [{ text: "Duyệt Kế hoạch 3 ", bold: true, color: C.green }, { text: "làm bản đăng ký trước" }],
    [{ text: "Hợp nhất ", bold: true, color: C.green }, { text: "Kế hoạch 2 và 3 vào main ở máy" }],
  ], 13.5), { x: 7.95, y: 3.95, w: 4.55, h: 2.75, fontFace: FONT, valign: "top", margin: 0.05, isTextBox: true });
  s.addNotes("Đây là tổng quan. Bốn con số: B2 và B4 cùng đạt 24 trên 28 case dev; bộ kiểm thử tự động tăng từ 305 lên 348 và đều đạt; độ khớp giữa em và giám khảo trên 30 câu trả lời là 26 trên 30, hệ số kappa 0,64; và em chốt ngưỡng tau bằng 0. Bên trái là các việc đã làm. Bên phải là các quyết định của em: tau bằng 0 thay cho 0,7, ngưỡng độ dài câu trích bằng 0, duyệt kế hoạch phân tích đăng ký trước, và hợp nhất hai nhánh vào main ở máy. Em chưa push, em sẽ tự kiểm rồi push.");
}

// ---------- 3. Kết quả 1: dev-v3 ----------
{
  const s = contentSlide("Kết quả 1: 6 cấu hình trên tập dev (dev-v3)", "28 case (21 trả lời được, 7 thiếu căn cứ); số liệu trên dev, chưa phải kết luận");
  const head = ["Cấu hình", "Đúng /28", "Coverage", "FAR", "FRR", "Sel. Acc", "F_claim", "Lượt LLM"].map(t => ({ text: t, options: { bold: true, color: C.white, fill: { color: C.navy }, align: "center" } }));
  const data = [
    ["B0", "11", "0,929", "0,714", "0,000", "0,346", "0,723", "1,04"], ["B1", "16", "0,714", "0,429", "0,190", "0,600", "0,924", "1"],
    ["B1+", "15", "0,607", "0,429", "0,333", "0,647", "0,976", "3"], ["B2", "24", "0,857", "0,429", "0,000", "0,833", "0,990", "10"],
    ["B3", "16", "0,714", "0,429", "0,190", "0,600", "0,932", "1,9"], ["B4, τ = 0", "24", "0,679", "0,143", "0,143", "0,947", "0,990", "13"],
    ["B4, τ = 0,7", "22", "0,607", "0,143", "0,238", "0,941", "0,990", "13"],
  ];
  const best = (r, j) => (j === 1 && (r[0] === "B2" || r[0] === "B4, τ = 0")) || (j === 3 && r[0].startsWith("B4"));
  const rows = data.map(r => r.map((t, j) => {
    const o = { align: j ? "center" : "left", bold: j === 0 || best(r, j) };
    if (best(r, j)) { o.color = C.green; o.fill = { color: C.greenBg }; }
    return { text: t, options: o };
  }));
  s.addTable([head, ...rows], { x: 0.6, y: 1.6, w: 8.3, colW: [1.55, 0.95, 1.05, 0.8, 0.8, 1.0, 1.1, 1.05], fontFace: FONT, fontSize: 12.5, color: C.ink, border: { type: "solid", color: "BFDBFE", pt: 0.75 }, rowH: 0.42, valign: "middle", margin: 0.05 });
  card(s, 0.6, 5.3, 8.3, 1.45, { fill: C.white, line: C.navy, lineW: 1.25 });
  text(s, "So với dev-v2 trên 20 case cũ", 0.75, 5.35, 7.9, 0.36, { size: 13.5, bold: true, color: C.navy });
  text(s, "B4 ở τ = 0 tăng từ 14 lên 16/20: ld_mh_06 và ds_mh_03 hết bị từ chối nhầm. 8 case mới (không dùng để chỉnh): B2 và B4 đều 8/8.",
    0.75, 5.7, 7.9, 1.0, { size: 12.5 });
  card(s, 9.1, 1.6, 3.55, 5.15, { fill: C.white });
  text(s, "Nhận xét trung thực", 9.25, 1.68, 3.3, 0.4, { size: 15, bold: true, color: C.navy });
  s.addText(bullets([
    [{ text: "B2 và B4 dẫn đầu ", bold: true, color: C.green }, { text: "(24/28)" }],
    [{ text: "B4 từ chối đúng 6/7, ", bold: true, color: C.green }, { text: "nhầm 3/21; B2 đúng 4/7, nhầm 0/21" }],
    [{ text: "B3 vẫn gần trùng B1: ", bold: true, color: C.red }, { text: "sửa 1/28 câu và câu đó vẫn sai" }],
    [{ text: "B0 bịa mã ", bold: true, color: C.red }, { text: "ở 5 case; cấu hình có RAG không bịa" }],
  ], 12.5), { x: 9.2, y: 2.1, w: 3.38, h: 4.55, fontFace: FONT, valign: "top", margin: 0.05, isTextBox: true });
  s.addNotes("Kết quả thứ nhất là dev-v3: 6 cấu hình trên 28 case dev, gồm 21 case trả lời được và 7 case thiếu căn cứ. Cột Đúng tính cả trả lời đúng và từ chối đúng. B2 và B4 ở tau bằng 0 cùng đạt 24 trên 28, B1 và B3 đạt 16, B1 cộng 15, B0 chỉ 11. Hai cấu hình đứng đầu mạnh ở hai chỗ khác nhau: B4 từ chối đúng 6 trên 7 case thiếu căn cứ nhưng từ chối nhầm 3 trên 21 case trả lời được, còn B2 không từ chối nhầm nhưng chỉ từ chối đúng 4 trên 7. So với dev-v2 trên 20 case cũ, B4 tăng từ 14 lên 16. Trên 8 case mới, không dùng để chỉnh, B2 và B4 đều đúng 8 trên 8. B3 vẫn gần trùng B1, chỉ sửa được một câu và câu đó vẫn sai, khớp với nhận xét của bài NLLP 2026. Đây là số liệu trên tập dev, em không dùng làm kết luận.");
}

// ---------- 4. Kết quả 2: ablation ----------
{
  const s = contentSlide("Kết quả 2: ablation và ngưỡng τ", "Bỏ từng khối của B4 trên 28 case dev: tranh luận đóng góp chính, ngưỡng τ không tác dụng");
  const labels = ["B4 đầy đủ", "Bỏ tranh luận ②", "Bỏ kiểm chứng ③", "Bỏ thứ bậc ④", "Bỏ cổng ⑥"];
  s.addChart(pres.charts.BAR, [{ name: "Đúng /28", labels, values: [24, 16, 23, 24, 23] }], {
    x: 0.6, y: 1.6, w: 6.8, h: 4.3, barDir: "col", chartColors: [C.navy], showValue: true, dataLabelFontSize: 13, dataLabelColor: C.ink, dataLabelFontFace: FONT,
    showLegend: false, catAxisLabelFontFace: FONT, valAxisLabelFontFace: FONT, catAxisLabelFontSize: 11, valAxisLabelFontSize: 10, valAxisMinVal: 0, valAxisMaxVal: 28,
    valGridLine: { color: "E5E7EB", size: 0.5 }, catGridLine: { style: "none" }, showTitle: true, title: "Số case đúng /28", titleFontSize: 13, titleColor: C.navy, titleFontFace: FONT,
  });
  text(s, "Bỏ tranh luận thì kết quả bằng đúng B3 (16/28). Thứ bậc ④ không đổi case nào.", 0.6, 6.0, 6.8, 0.7, { size: 12.5, italic: true, color: C.gray });
  card(s, 7.65, 1.6, 5.0, 2.55, { fill: C.amberBg, line: C.amber });
  text(s, "Đường cong τ đảo chiều", 7.8, 1.67, 4.7, 0.4, { size: 14.5, bold: true, color: C.amber });
  text(s, "Mọi τ > 0 chỉ chặn thêm câu trả lời đúng (ds_mh_03 có F_claim 0,33, ds_sh_02 0,67, ld_mh_10 0,8); FAR vẫn 0,143. Overall giảm từ 0,857 (τ = 0) xuống 0,750 (τ ≥ 0,9). Cổng từ chối được nhờ phản biện, xung đột và câu không có mệnh đề.",
    7.8, 2.07, 4.7, 2.05, { size: 12.5 });
  card(s, 7.65, 4.35, 5.0, 2.4, { fill: C.white, line: C.navy, lineW: 1.25 });
  text(s, "Với khoá luận", 7.8, 4.42, 4.7, 0.4, { size: 14, bold: true, color: C.navy });
  s.addText(bullets([
    "Chốt τ = 0; tập khoá chạy B4 với --tau 0",
    "Khối ③ và ⑥ mỗi khối thêm 1 case; ④ thêm 0",
    "Mô tả trung thực, ảnh hưởng đến H2 và H3",
  ], 12.5), { x: 7.8, y: 4.83, w: 4.7, h: 1.9, fontFace: FONT, valign: "top", margin: 0.05, isTextBox: true });
  s.addNotes("Kết quả thứ hai là ablation, tức bỏ từng khối của B4. Bỏ tranh luận thì B4 rơi từ 24 xuống 16, đúng bằng B3, nên tranh luận là khối đóng góp chính. Bỏ kiểm chứng hoặc bỏ cổng mỗi khối làm mất một case. Bỏ thứ bậc luật không đổi case nào, từng case giống hệt B4. Về ngưỡng tau, đường cong đảo chiều so với dev-v2: mọi tau lớn hơn 0 chỉ chặn thêm câu trả lời đúng, còn tỉ lệ trả lời nhầm giữ 0,143. Vì vậy em chốt tau bằng 0. Cổng vẫn từ chối được nhờ tác nhân phản biện, phát hiện xung đột và câu không có mệnh đề nào. Em sẽ mô tả trung thực trong khoá luận rằng khối kiểm chứng, thứ bậc và ngưỡng chưa cho thấy tác dụng rõ trên dev.");
}

// ---------- 5. Kết quả 3: độ khớp giám khảo ----------
{
  const s = contentSlide("Kết quả 3: độ khớp giám khảo – người", "Tác giả chấm mù 50 mệnh đề và 30 câu trả lời: khớp ở mệnh đề, lệch ở cấp Khoản");
  const tiles = [["50/50", "mệnh đề khớp, κ = 1,00", C.green, C.greenBg], ["26/30", "câu trả lời khớp, κ = 0,64", C.amber, C.amberBg]];
  tiles.forEach(([n, d, col, bg], i) => {
    const x = 0.6 + i * 3.4;
    card(s, x, 1.65, 3.2, 1.6, { fill: bg, line: col });
    text(s, n, x, 1.72, 3.2, 0.85, { size: 36, bold: true, color: col, align: "center", valign: "middle", margin: 0 });
    text(s, d, x + 0.1, 2.6, 3.0, 0.5, { size: 13, align: "center", margin: 0 });
  });
  card(s, 0.6, 3.5, 6.6, 3.25, { fill: C.white });
  text(s, "Đọc kết quả", 0.8, 3.58, 6.2, 0.4, { size: 15, bold: true, color: C.navy });
  s.addText(bullets([
    "4 câu lệch đều là B0: trả lời đúng Điều nhưng sai Khoản; giám khảo khắt khe hơn người ở cấp Khoản",
    "Mẫu phân tầng theo độ dài câu trích: 33 mệnh đề supported, 17 not_enough; 21 câu đúng, 9 câu sai",
    "Mọi câu trích dưới 26 ký tự trên dev-v3 đều rỗng, nên MIN_QUOTE_CHARS từ 1 đến 26 không đổi kết quả",
  ], 12.5), { x: 0.8, y: 4.0, w: 6.3, h: 2.7, fontFace: FONT, valign: "top", margin: 0.05, isTextBox: true });
  card(s, 7.45, 1.65, 5.2, 5.1, { fill: C.white, line: C.navy, lineW: 1.25 });
  text(s, "Đã chốt", 7.6, 1.72, 4.9, 0.4, { size: 15, bold: true, color: C.navy });
  s.addText(bullets([
    [{ text: "MIN_QUOTE_CHARS = 0", bold: true }],
    [{ text: "τ = 0 ", bold: true }, { text: "(spec §5⑥, §7); không cần chạy lại dev" }],
    [{ text: "Giới hạn ghi vào khoá luận: ", bold: true }, { text: "giám khảo nghiêm hơn người ở cấp Khoản" }],
    [{ text: "Đọc tay ", bold: true }, { text: "các case dễ tranh cãi trước khi tính lỗi, kèm phân tích độ nhạy" }],
  ], 13), { x: 7.6, y: 2.15, w: 4.9, h: 4.5, fontFace: FONT, valign: "top", margin: 0.05, isTextBox: true });
  s.addNotes("Kết quả thứ ba là độ khớp giữa em và giám khảo DeepSeek. Em chấm mù 50 mệnh đề và 30 câu trả lời. Ở mệnh đề, hai bên đồng ý 50 trên 50. Ở câu trả lời, đồng ý 26 trên 30, kappa 0,64. Cả 4 câu lệch đều của B0: câu trả lời đúng Điều nhưng sai Khoản, và giám khảo khắt khe hơn em ở cấp Khoản. Em ghi điều này vào giới hạn của khoá luận, và sẽ đọc tay các case dễ tranh cãi trước khi tính lỗi. Về ngưỡng độ dài câu trích, mọi câu trích dưới 26 ký tự trên dev-v3 đều rỗng và đã bị coi là chưa đủ căn cứ, nên mọi giá trị từ 1 đến 26 cho cùng kết quả. Em chốt bằng 0.");
}

// ---------- 6. Kế hoạch 3 ----------
{
  const s = contentSlide("Phân tích đăng ký trước", "Kế hoạch 3 chốt mỗi giả thuyết một phép thử trước khi chạy tập khoá; bảng là thử công cụ trên dev");
  const head = ["Mã", "Phép thử chính", "Thử trên dev-v3", "Kết luận"].map(t => ({ text: t, options: { bold: true, color: C.white, fill: { color: C.navy } } }));
  const rows = [
    ["H1", "B2 so với B1, 21 ca trả lời được", "B2 thắng 8 cụm, B1 thắng 0; p Holm 0,031", st("Ủng hộ", "ok")],
    ["H2", "B3 so với B1+, mệnh đề không căn cứ", "Khác nhau 2 case; p Holm 1,0", st("Chưa đủ", "part")],
    ["H3", "B4 so với bỏ thứ bậc, ca xung đột", "Không case nào đổi kết quả", st("Chưa đủ", "part")],
    ["H4", "B4 so với bỏ cổng, ca thiếu căn cứ", "Nhầm 1/7 so với 3/7; độ phủ giảm 14 điểm %", st("Chưa đủ", "part")],
  ].map(r => r.map((t, j) => typeof t === "string" ? { text: t, options: { bold: j === 0 } } : t));
  s.addTable([head, ...rows], { x: 0.6, y: 1.6, w: 12.05, colW: [0.8, 4.2, 5.35, 1.7], fontFace: FONT, fontSize: 12.5, color: C.ink, border: { type: "solid", color: "BFDBFE", pt: 0.75 }, rowH: 0.55, valign: "middle", margin: 0.06 });
  card(s, 0.6, 4.6, 5.9, 2.15, { fill: C.white, line: C.navy, lineW: 1.25 });
  text(s, "Cách kiểm định", 0.75, 4.65, 5.6, 0.4, { size: 14, bold: true, color: C.navy });
  s.addText(bullets([
    "Kiểm định dấu chính xác theo cụm; khoảng tin cậy bootstrap theo cụm",
    "Hiệu chỉnh Holm, α = 0,05; độ nhạy khi bỏ 9 case dễ tranh cãi",
    "Nhóm xung đột gộp theo cặp, tách đối đầu và dẫn chiếu",
  ], 12.5), { x: 0.75, y: 5.05, w: 5.6, h: 1.65, fontFace: FONT, valign: "top", margin: 0.05, isTextBox: true });
  card(s, 6.75, 4.6, 5.9, 2.15, { fill: C.amberBg, line: C.amber });
  text(s, "Lưu ý", 6.9, 4.65, 5.6, 0.4, { size: 14, bold: true, color: C.amber });
  text(s, "Đây là thử công cụ trên 28 case, không phải kết luận. Sửa phép thử sau khi thấy kết quả tập khoá thì phải khai trong khoá luận. Review độc lập đã bắt 1 lỗi: cấu hình chấm thiếu case không lộ trong bảng.",
    6.9, 5.05, 5.6, 1.65, { size: 12.5 });
  s.addNotes("Để tránh chọn phép thử theo kết quả, em viết kế hoạch phân tích và cài mã trước khi chạy tập khoá. Mỗi giả thuyết từ H1 đến H4 có một phép thử chính. H1 so B2 với B1 trên các ca trả lời được. H2 so B3 với B1 cộng về mệnh đề không căn cứ. H3 so B4 với bản bỏ thứ bậc trên ca xung đột. H4 so B4 với bản bỏ cổng trên ca thiếu căn cứ, kèm điều kiện độ phủ không giảm quá 10 điểm phần trăm. Phương pháp là kiểm định dấu chính xác theo cụm, khoảng tin cậy bootstrap, hiệu chỉnh Holm. Em chạy thử trên dev-v3 chỉ để thử công cụ: H1 ủng hộ, ba giả thuyết còn lại chưa đủ bằng chứng với 28 case. Nếu sau này sửa phép thử sau khi thấy kết quả tập khoá, em sẽ khai trong khoá luận.");
}

// ---------- 7. Review cuối và Chương 2 ----------
{
  const s = contentSlide("Review cuối mã và nháp Chương 2", "Sẵn sàng cho tập khoá về phía mã; Chương 2 chờ tác giả duyệt");
  card(s, 0.6, 1.65, 6.9, 5.1, { fill: C.white });
  text(s, "Review độc lập toàn bộ mã: không lỗi nghiêm trọng", 0.8, 1.72, 6.5, 0.4, { size: 14.5, bold: true, color: C.navy });
  s.addText(bullets([
    [{ text: "E2 giả: ", bold: true }, { text: "10/18 nhãn E2 trên dev-v3 do giám khảo ghi \"facts\" vào trích dẫn; đã sửa" }],
    [{ text: "B1+ mất bản nháp ", bold: true }, { text: "khi lượt sửa trả JSON hỏng, làm lệch phép so H2; đã sửa" }],
    [{ text: "Chấm lại, case trùng, import vòng: ", bold: true }, { text: "đã sửa, có test" }],
    [{ text: "--tau bắt buộc ", bold: true }, { text: "khi chạy tập khoá với B4" }],
    [{ text: "Không rò rỉ ", bold: true }, { text: "dữ liệu tập khoá vào prompt; mỗi ablation tắt đúng một khối" }],
    [{ text: "Quy trình chạy tập khoá ", bold: true }, { text: "viết trong README; test 305 → 348" }],
  ], 14), { x: 0.8, y: 2.15, w: 6.5, h: 4.55, fontFace: FONT, valign: "top", margin: 0.05, isTextBox: true });
  card(s, 7.75, 1.65, 4.9, 3.0, { fill: C.pale });
  text(s, "Nháp Chương 2 (17/11)", 7.9, 1.72, 4.6, 0.4, { size: 14.5, bold: true, color: C.navy });
  s.addText(bullets([
    "Khoảng 7.600 chữ, theo template và quy định của Khoa, trích dẫn APA",
    "Ảo giác pháp lý, RAG, kiểm chứng, giới hạn của tự sửa, năm công trình nền",
    "Giám khảo LLM và hệ số κ",
  ], 13.5), { x: 7.9, y: 2.15, w: 4.6, h: 2.45, fontFace: FONT, valign: "top", margin: 0.05, isTextBox: true });
  card(s, 7.75, 4.85, 4.9, 1.9, { fill: C.amberBg, line: C.amber });
  text(s, "Chờ tác giả", 7.9, 4.9, 4.6, 0.38, { size: 14, bold: true, color: C.amber });
  text(s, "Duyệt nội dung; soát thông tin thư mục viết theo trí nhớ (số trang, số tập) của một số tài liệu.", 7.9, 5.3, 4.6, 1.4, { size: 13.5 });
  s.addNotes("Trước khi chạy tập khoá, em cho một tác nhân AI độc lập review toàn bộ mã. Kết quả: không có lỗi nghiêm trọng, không rò rỉ dữ liệu tập khoá vào prompt, và mỗi ablation tắt đúng một khối. Có một số lỗi nhỏ đã sửa kèm test: nhãn lỗi E2 bị gán sai ở 10 trên 18 trường hợp, B1 cộng mất bản nháp khi lượt sửa trả về JSON hỏng, câu chấm hỏng không được chấm lại, và lệnh chạy tập khoá nay bắt buộc truyền tau. Em cũng viết quy trình chạy tập khoá vào README. Bộ kiểm thử tăng từ 305 lên 348. Về khoá luận, em đã có nháp Chương 2 khoảng 7.600 chữ theo template của Khoa. Em chưa duyệt, và còn phải soát thông tin thư mục của một số tài liệu em viết theo trí nhớ.");
}

// ---------- 8. Tiến độ ----------
{
  const s = contentSlide("Đánh giá tiến độ so với kế hoạch của Khoa", "Tuần 16/25 (đã qua khoảng 60% thời gian); việc tuần 14 trễ khoảng 6 ngày, tuần 15 đúng hạn");
  const t0 = Date.UTC(2026, 7, 6), t1 = Date.UTC(2027, 2, 6), X0 = 0.9, X1 = 12.4;
  const px = (y, m, d) => X0 + (Date.UTC(y, m - 1, d) - t0) / (t1 - t0) * (X1 - X0);
  const yAxis = 2.75;
  s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x: X0, y: yAxis - 0.09, w: X1 - X0, h: 0.18, rectRadius: 0.09, fill: { color: "E5E7EB" }, line: { color: "E5E7EB" } });
  s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x: X0, y: yAxis - 0.09, w: px(2026, 11, 20) - X0, h: 0.18, rectRadius: 0.09, fill: { color: C.blue }, line: { color: C.blue } });
  const marks = [
    [2026, 8, 6, "06/08\nBắt đầu", true], [2026, 9, 23, "16–30/09\nGiữa kỳ", true], [2026, 11, 20, "20/11\nHôm nay", true],
    [2026, 11, 29, "26/11–02/12\nChạy tập khoá", false], [2027, 1, 23, "13–23/01\nNộp cuối kỳ", false], [2027, 2, 17, "15–20/02\nPhản biện", false], [2027, 3, 3, "01–06/03\nBảo vệ", false],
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
    [{ text: "14 (05–11/11)" }, { text: "Chạy dev-v3; 4 ablation" }, st("Xong 17/11, trễ ~6 ngày", "part")],
    [{ text: "15 (12–18/11)" }, { text: "Chấm tay; chốt τ; rà soát; hợp nhất" }, st("Xong 17/11, thêm Kế hoạch 3", "ok")],
    [{ text: "16 (19–25/11)" }, { text: "Chương 2; thanh toán Gemini; nạp DeepSeek" }, st("Có nháp; thanh toán bị chặn", "adj")],
    [{ text: "17 (26/11–02/12)" }, { text: "Chạy tập khoá 10 × 122" }, st("Chưa đến, có rủi ro", "bad")],
  ];
  s.addTable([head, ...rows], { x: 0.6, y: 3.75, w: 8.1, colW: [1.8, 3.4, 2.9], fontFace: FONT, fontSize: 12, color: C.ink, border: { type: "solid", color: "BFDBFE", pt: 0.75 }, rowH: 0.52, valign: "middle", margin: 0.06 });
  card(s, 8.95, 3.75, 3.7, 3.0, { fill: C.white, line: C.navy, lineW: 1.25 });
  text(s, "Tự đánh giá", 9.1, 3.82, 3.4, 0.4, { size: 15, bold: true, color: C.navy });
  s.addText(bullets([
    [{ text: "Xong: ", bold: true, color: C.green }, { text: "mã, bộ chấm, phân tích, đo dev" }],
    [{ text: "Còn mở: ", bold: true, color: C.amber }, { text: "tập khoá chờ thanh toán; duyệt Chương 2" }],
    [{ text: "Điều chỉnh: ", bold: true, color: C.blue }, { text: "giữ lịch; dùng tuần 20–21 nếu trễ" }],
  ], 12.5), { x: 9.05, y: 4.22, w: 3.5, h: 2.5, fontFace: FONT, valign: "top", margin: 0.05, isTextBox: true });
  s.addNotes("Về tiến độ, hôm nay là tuần 16 trên 25 tuần, đã qua khoảng 60 phần trăm thời gian, các mốc của Khoa không đổi. Em nói thẳng về lịch: từ 07/11 đến 16/11 em không làm trên thực nghiệm, nên việc của tuần 14 là chạy dev-v3 và ablation trễ khoảng 6 ngày, xong ngày 17/11. Cũng trong ngày đó em làm hết việc của tuần 15 là chấm tay, chốt tau, rà soát và hợp nhất, cộng thêm kế hoạch phân tích. Tuần 16 em đã có nháp Chương 2 nhưng thanh toán Gemini bị chặn. Tuần 17 chạy tập khoá chưa trễ, nhưng phụ thuộc vào việc này. Em giữ lịch, và nếu trễ thì dùng phần dự phòng của tuần 20 và 21.");
}

// ---------- 9. Kế hoạch ----------
{
  const s = contentSlide("Kế hoạch từ nay đến 23/01/2027", "Giữ ba giai đoạn; trọng tâm là chạy tập khoá một lần ở tuần 17");
  const phases = [
    ["Giai đoạn 1", "đến 02/12/2026", "Chạy tập khoá", [
      "✓ Dev-v3, 4 ablation, chấm tay, chốt τ", "✓ Kế hoạch 3, review cuối mã",
      "Tuần 16: duyệt Chương 2; bật thanh toán Gemini; nạp DeepSeek; script kiểm tra trước chạy",
      "★ Tuần 17: tập khoá 10 cấu hình × 122 case"]],
    ["Giai đoạn 2", "03/12 – 30/12/2026", "Chấm và phân tích", [
      "Tuần 18: hoàn tất chấm; sao lưu results và cache; đọc tay case dễ tranh cãi", "Tuần 19: phân tích đăng ký trước, lỗi E1–E5, biểu đồ",
      "Tuần 20–21: dự phòng; dàn ý Chương 1, 3"]],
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
    s.addText(bullets(runs, 13), { x: x + 0.12, y: 2.95, w: 3.6, h: 3.7, fontFace: FONT, valign: "top", margin: 0.05, isTextBox: true });
  });
  s.addNotes("Kế hoạch vẫn chia ba giai đoạn. Giai đoạn 1: phần chỉnh và đo trên dev đã xong. Tuần 16 em cần bật thanh toán Gemini, nạp thêm khoảng 10 đô la cho DeepSeek, và viết script kiểm tra trước khi chạy, ví dụ khoá trả phí gọi được, tập khoá còn nguyên, cây mã sạch. Tuần 17 chạy tập khoá một lần, 10 cấu hình trên 122 case. Giai đoạn 2: tuần 18 hoàn tất chấm điểm và sao lưu kết quả, tuần 19 chạy phân tích đã đăng ký trước, tuần 20 và 21 dự phòng. Giai đoạn 3 giữ nguyên: viết các chương, xin Thầy góp ý, kiểm tra Turnitin và nộp trước 23 giờ 59 ngày 23/01/2027.");
}

// ---------- 10. Rủi ro ----------
{
  const s = contentSlide("Khó khăn, rủi ro và giải pháp", "Rủi ro lớn nhất hiện nay là thanh toán Gemini, vì nó chặn lần chạy tập khoá");
  const risks = [
    ["Chưa bật được thanh toán Gemini", "Lỗi OR_BACR2_59; Google rà soát tài khoản, chờ ~48 giờ. Không thử lại; nếu vẫn lỗi: thẻ khác, ticket, cuối cùng đổi nơi gọi API (tác giả quyết)"],
    ["③, ngưỡng cổng và ④ ít tác dụng trên dev", "Phép thử đã đăng ký trước, không đổi theo kết quả; nếu tập khoá cũng vậy thì báo cáo trung thực, khớp bài NLLP 2026"],
    ["Giám khảo khắt khe hơn người ở cấp Khoản", "Ghi vào giới hạn (κ = 0,64); đọc tay case dễ tranh cãi; phân tích độ nhạy"],
    ["DeepSeek còn 0,93 USD", "Tập khoá cần ~1.300–1.500 lượt chấm (4,6–9,2 USD); nạp ~10 USD; chấm ngoài giờ cao điểm"],
    ["Tập khoá chỉ chạy một lần, dữ liệu ở một máy", "Làm đúng README; script kiểm tra trước chạy; sao lưu results và cache ngay sau khi chạy"],
    ["Xác nhận cuối kỳ 18–22/01", "Gửi bản thảo sớm, hẹn lịch với Thầy từ đầu tháng 1"],
  ];
  risks.forEach(([r, g], i) => {
    const col = i % 3, row = Math.floor(i / 3);
    const x = 0.6 + col * 4.1, y = 1.65 + row * 2.6;
    card(s, x, y, 3.85, 2.4, { fill: C.white });
    s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x, y, w: 3.85, h: 0.85, rectRadius: 0.1, fill: { color: i === 0 ? C.redBg : C.amberBg }, line: { color: i === 0 ? C.redBg : C.amberBg } });
    text(s, r, x + 0.15, y + 0.05, 3.55, 0.75, { size: 13.5, bold: true, color: i === 0 ? C.red : C.amber, valign: "middle" });
    text(s, g, x + 0.15, y + 0.95, 3.55, 1.4, { size: 12.5 });
  });
  s.addNotes("Rủi ro lớn nhất bây giờ là thanh toán Gemini. Project báo lỗi khi bật thanh toán, em thử nhiều lần nên Google đang rà soát tài khoản, em đã xác minh danh tính và đang chờ khoảng 48 giờ. Em không thử lại trong lúc chờ. Nếu vẫn bị từ chối, em sẽ thử thẻ hoặc ngân hàng khác và mở ticket hỗ trợ; đường cuối là đổi nơi gọi API, việc này phải cân nhắc điều khoản dữ liệu và em sẽ tự quyết. Tập khoá không chạy qua gói miễn phí được. Rủi ro thứ hai là khối kiểm chứng, ngưỡng cổng và thứ bậc ít tác dụng trên dev; phép thử đã đăng ký trước nên em sẽ báo cáo đúng kết quả tập khoá. Thứ ba là giám khảo khắt khe hơn em ở cấp Khoản. Thứ tư là số dư DeepSeek, em sẽ nạp khoảng 10 đô la. Thứ năm là tập khoá chỉ chạy một lần và dữ liệu nằm ở một máy, nên em sẽ sao lưu ngay sau khi chạy. Cuối cùng là lịch ký xác nhận của Thầy.");
}

// ---------- 11. Tổng kết ----------
{
  const s = contentSlide("Tổng kết và xin ý kiến", "Dev đã xong, mã và phân tích đã sẵn sàng; tuần tới cần bật thanh toán để chạy tập khoá");
  const done = [["Kết quả dev-v3", "B2 và B4 đạt 24/28; tranh luận là khối đóng góp chính; τ = 0"],
                ["Độ tin cậy bộ chấm", "Khớp 50/50 ở mệnh đề, 26/30 ở câu trả lời (κ 0,64)"],
                ["Phân tích đăng ký trước", "Kế hoạch 3 đã duyệt và cài; review cuối mã; 348 test đạt"],
                ["Tuần tới", "Duyệt Chương 2; bật thanh toán Gemini; nạp DeepSeek; chuẩn bị chạy tập khoá"]];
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
  s.addNotes("Em đã chạy xong dev-v3: B2 và B4 cùng đạt 24 trên 28, tranh luận là khối đóng góp chính, và em chốt tau bằng 0. Em đã đo độ khớp giám khảo, viết kế hoạch phân tích đăng ký trước, review lại toàn bộ mã trước tập khoá, và có nháp Chương 2. Việc chưa làm được là chạy tập khoá, vì Google chưa cho bật thanh toán Gemini. Tuần tới em duyệt Chương 2, xử lý thanh toán, nạp DeepSeek và chuẩn bị chạy. Em xin hẹn với Thầy lịch gửi bản thảo đầy đủ và lịch ký xác nhận từ đầu tháng 1 năm 2027, và xin hỏi Thầy tiện nhận bản thảo qua mail hay ELIT. Em xin cảm ơn Thầy đã lắng nghe.");
}

pres.writeFile({ fileName: OUT }).then(f => console.log("wrote", f));
