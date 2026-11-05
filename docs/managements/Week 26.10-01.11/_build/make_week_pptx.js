// Sinh slide báo cáo tiến độ tuần 26/10 – 01/11/2026, cùng phong cách deck giữa kỳ (Mid_Term/_build/make_pptx.js).
// Chạy: NODE_PATH=<thư mục node_modules có pptxgenjs@3.12.0> node make_week_pptx.js <out.pptx>
const path = require("path");
const pptxgen = require("pptxgenjs");

const OUT = process.argv[2] || "out.pptx";
const LOGO = path.join(__dirname, "../../Mid_Term/_build/logos.png");
const C = { navy: "2C5EAD", blue: "1591DC", sky: "C4E2F5", pale: "EAF4FC", ink: "1F2937", gray: "6B7280",
            green: "16A34A", greenBg: "DCFCE7", amber: "B45309", amberBg: "FEF3C7", red: "DC2626", redBg: "FEE2E2", white: "FFFFFF" };
const FONT = "Arial";
const FOOT = "KLTN 2026–2027 | Báo cáo tiến độ tuần 26/10 – 01/11/2026";

const pres = new pptxgen();
pres.layout = "LAYOUT_WIDE";
pres.author = "Phạm Huỳnh Quốc Đạt";
pres.title = "Báo cáo tiến độ tuần 26/10 – 01/11/2026";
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
  chip(s, "Tuần 12–13 · 22/10 – 30/10/2026", 0.95, 4.3, 3.6, C.navy, C.white, 0.36, 12);
  s.addText([
    { text: "BÁO CÁO TIẾN ĐỘ TUẦN 26/10 – 01/11/2026 — KHOÁ LUẬN TỐT NGHIỆP", options: { bold: true, color: C.navy, breakLine: true } },
    { text: "Trường Đại học Tôn Đức Thắng", options: { bold: true, color: C.navy } }, { text: " | Khoa Công nghệ Thông tin", options: { breakLine: true } },
    { text: "Sinh viên thực hiện: ", options: { bold: true, color: C.navy } }, { text: "52300098 – Phạm Huỳnh Quốc Đạt", options: { breakLine: true } },
    { text: "Giảng viên hướng dẫn: ", options: { bold: true, color: C.navy } }, { text: "PGS.TS. Lê Anh Cường" },
  ], { x: 0.95, y: 4.95, w: 7.4, h: 1.5, fontFace: FONT, fontSize: 13, color: C.ink, paraSpaceAfter: 4, margin: 0, isTextBox: true });
  const layers = [["Kế hoạch 1 hoàn tất", "Chạy thử với API thật, 152 test đạt"], ["15 cặp quy định xung đột", "Chọn từ 23 ứng viên, kiểm bằng code"], ["80 / ~100 case", "Đã duyệt, rà soát pháp lý"]];
  layers.forEach(([h, d], i) => {
    const x = 8.75 + i * 0.3, y = 3.0 + i * 1.05;
    s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x, y, w: 3.35, h: 0.9, rectRadius: 0.1, fill: { color: i === 2 ? C.navy : C.white },
      line: { color: C.blue, width: 1.25 }, shadow: { type: "outer", color: "9CA3AF", blur: 4, offset: 2, angle: 90, opacity: 0.35 } });
    text(s, h, x + 0.15, y + 0.08, 3.1, 0.38, { size: 14, bold: true, color: i === 2 ? C.white : C.navy });
    text(s, d, x + 0.15, y + 0.45, 3.1, 0.35, { size: 11.5, color: i === 2 ? C.sky : C.gray });
  });
  s.addNotes("Kính chào Thầy. Em là Phạm Huỳnh Quốc Đạt, MSSV 52300098. Hôm nay em xin báo cáo tiến độ khoá luận cho tuần 26/10 đến 01/11, tức là phần việc từ sau buổi báo cáo giữa kỳ đến ngày 30/10, ứng với tuần 12 và đầu tuần 13 trong kế hoạch. Tuần này có ba kết quả chính, em đã tóm tắt ở bên phải: hoàn tất nền tảng thực nghiệm, lập xong danh sách 15 cặp quy định xung đột, và bộ dữ liệu kiểm thử đã có 80 trên khoảng 100 case, đã qua rà soát pháp lý. Sau đó em sẽ đánh giá tiến độ so với kế hoạch, trình bày kế hoạch tiếp theo và các rủi ro.");
}

// ---------- 2. Tổng quan tuần ----------
{
  const s = contentSlide("Tổng quan tuần", "22/10 – 30/10: hoàn tất nền tảng thực nghiệm và bắt đầu bộ dữ liệu kiểm thử chính thức");
  const stats = [["6/6", "bước chạy thử đầu-cuối đạt"], ["15", "cặp quy định xung đột đã chọn"], ["80", "case đã duyệt (mục tiêu ~100)"], ["152", "bài kiểm thử tự động đạt"]];
  stats.forEach(([n, d], i) => {
    const x = 0.6 + i * 3.06;
    card(s, x, 1.65, 2.88, 1.45, { fill: i < 3 ? C.pale : C.white });
    text(s, n, x, 1.72, 2.88, 0.75, { size: 32, bold: true, color: C.navy, align: "center", valign: "middle", margin: 0 });
    text(s, d, x, 2.48, 2.88, 0.5, { size: 13, align: "center", margin: 0 });
  });
  card(s, 0.6, 3.4, 6.9, 3.35, { fill: C.white });
  text(s, "Việc đã làm", 0.8, 3.5, 6.5, 0.42, { size: 17, bold: true, color: C.navy });
  s.addText(bullets([
    [{ text: "Kế hoạch 1: ", bold: true }, { text: "chạy thử B0, B1, B1+ với Gemini và DeepSeek thật; sửa lỗi ghi phiên bản giám khảo; hợp nhất mã nguồn" }],
    [{ text: "Cặp xung đột: ", bold: true }, { text: "23 ứng viên từ kho luật, code kiểm câu trích, chọn 15 cặp đủ hai chiều" }],
    [{ text: "Bộ test: ", bold: true }, { text: "30 một bước, 30 nhiều bước, 20 xung đột; rà soát pháp lý toàn bộ, tác giả duyệt 100%" }],
    [{ text: "Công cụ: ", bold: true }, { text: "kiểm câu trích (check_quotes), bản đọc cho người kiểm (cases md)" }],
  ], 14), { x: 0.8, y: 3.95, w: 6.55, h: 2.75, fontFace: FONT, valign: "top", margin: 0.05, isTextBox: true });
  card(s, 7.75, 3.4, 4.9, 3.35, { fill: C.greenBg, line: C.green });
  text(s, "Ý kiến của Thầy (đã nhận)", 7.95, 3.5, 4.5, 0.42, { size: 17, bold: true, color: C.green });
  s.addText(bullets([
    [{ text: "Đồng ý ", bold: true, color: C.green }, { text: "cách ánh xạ: Self-RAG/CRAG → B1+, Multi-Agent Debate → B2, CRITIC → B3" }],
    [{ text: "Chấp nhận ", bold: true, color: C.green }, { text: "kết quả trung thực khi B4 thua ở một số chiều (độ phủ, chi phí)" }],
    [{ text: "Đã cập nhật ", bold: true, color: C.green }, { text: "tài liệu thiết kế theo hai ý trên" }],
  ], 14), { x: 7.95, y: 3.95, w: 4.55, h: 2.75, fontFace: FONT, valign: "top", margin: 0.05, isTextBox: true });
  s.addNotes("Đây là tổng quan tuần. Bốn con số chính: sáu trên sáu bước chạy thử đầu-cuối đã đạt; mười lăm cặp quy định xung đột đã chọn; tám mươi case đã duyệt trên mục tiêu khoảng một trăm; và một trăm năm mươi hai bài kiểm thử tự động đều đạt. Bên trái là các việc đã làm: hoàn tất kế hoạch 1, lập danh sách cặp xung đột, soạn, rà soát pháp lý và duyệt 80 case, và viết thêm hai công cụ hỗ trợ kiểm bộ test. Bên phải là hai ý kiến của Thầy mà em đã nhận: Thầy đồng ý cách ánh xạ các bài báo vào cấu hình đối chứng, và chấp nhận kết quả trung thực khi khung đề xuất thua ở một số chiều. Em đã cập nhật tài liệu thiết kế theo hai ý này.");
}

// ---------- 3. Kết quả 1: Kế hoạch 1 ----------
{
  const s = contentSlide("Kết quả 1: Hoàn tất nền tảng thực nghiệm", "Chạy thử đầu-cuối với API thật trên 3 case mẫu (không dùng trong thực nghiệm)");
  const head = ["Bước kiểm tra", "Kết quả"].map(t => ({ text: t, options: { bold: true, color: C.white, fill: { color: C.navy } } }));
  const rows = [
    [{ text: "Mua API trực tiếp Google, DeepSeek" }, st("Giữ Batch API, free tier, phiên bản cố định", "adj")],
    [{ text: "Kiểm phiên bản giám khảo" }, st("Lỗi → đã sửa (alias@fingerprint)", "part")],
    [{ text: "Chạy B0, B1, B1+ trên 3 case" }, st("Đạt: 9/9 lượt không lỗi", "ok")],
    [{ text: "Chấm 4 tầng, xuất summary.md" }, st("Đạt", "ok")],
    [{ text: "Định dạng trích dẫn [BLDS2015_Dieu468]" }, st("Đạt, không cần sửa prompt", "ok")],
    [{ text: "Chạy lại lần hai" }, st("Đạt: calls = 0 (tái lập được)", "ok")],
  ];
  s.addTable([head, ...rows], { x: 0.6, y: 1.65, w: 6.9, colW: [3.3, 3.6], fontFace: FONT, fontSize: 12.5, color: C.ink, border: { type: "solid", color: "BFDBFE", pt: 0.75 }, rowH: 0.52, valign: "middle", margin: 0.06 });
  text(s, "Mã nguồn đã hợp nhất vào main · 152 bài kiểm thử tự động đạt", 0.6, 5.5, 6.9, 0.4, { size: 13, italic: true, color: C.gray });
  card(s, 7.75, 1.65, 4.9, 2.0, { fill: C.amberBg, line: C.amber });
  text(s, "Sự cố: giám khảo chỉ trả tên gọi chung", 7.9, 1.72, 4.6, 0.4, { size: 14.5, bold: true, color: C.amber });
  text(s, "DeepSeek trả \"deepseek-flash\" nên không biết khi nào máy chủ đổi mô hình. Giải pháp: ghi phiên bản dạng alias@system_fingerprint; đổi fingerprint thì chấm lại, không trộn kết quả.",
    7.9, 2.12, 4.6, 1.5, { size: 12.5 });
  card(s, 7.75, 3.85, 4.9, 2.9, { fill: C.white, line: C.navy, lineW: 1.25 });
  text(s, "Quan sát: case xung đột thời hiệu", 7.9, 3.92, 4.6, 0.4, { size: 14.5, bold: true, color: C.navy });
  card(s, 7.95, 4.4, 2.15, 1.45, { fill: C.greenBg, line: C.green });
  text(s, "B0", 7.95, 4.45, 2.15, 0.35, { size: 14, bold: true, color: C.green, align: "center" });
  text(s, "Trích LTM Điều 319 → 2 năm, hết thời hiệu (đúng)", 8.0, 4.8, 2.05, 1.0, { size: 11.5, align: "center" });
  card(s, 10.3, 4.4, 2.15, 1.45, { fill: C.redBg, line: C.red });
  text(s, "B1", 10.3, 4.45, 2.15, 0.35, { size: 14, bold: true, color: C.red, align: "center" });
  text(s, "Chỉ truy xuất BLDS → áp 3 năm, còn thời hiệu (sai)", 10.35, 4.8, 2.05, 1.0, { size: 11.5, align: "center" });
  text(s, "Đúng loại lỗi nhóm xung đột cần đo; 3 case chưa có ý nghĩa thống kê.", 7.9, 5.95, 4.6, 0.7, { size: 12, italic: true, color: C.gray });
  s.addNotes("Kết quả đầu tiên là hoàn tất kế hoạch 1. Phần còn lại của kế hoạch này là chạy thử đầu-cuối với API thật. Em chọn mua API trực tiếp ở Google và DeepSeek thay vì qua bên trung gian, để giữ được Batch API giảm 50% chi phí cho lần chạy chính, dùng được free tier khi phát triển và cố định phiên bản mô hình. Sáu bước kiểm tra đều đạt, trừ một sự cố: DeepSeek chỉ trả về tên gọi chung, nên em không biết khi nào máy chủ đổi mô hình. Em sửa để ghi kèm system fingerprint; nếu fingerprint đổi, câu trả lời được chấm lại chứ không trộn kết quả. Một quan sát đáng chú ý ở case xung đột thời hiệu: B0 trích đúng Điều 319 Luật Thương mại, còn B1 chỉ truy xuất được Bộ luật Dân sự nên kết luận sai theo thời hiệu 3 năm. Đây đúng là loại lỗi mà nhóm case xung đột cần đo, tuy với 3 case thì chưa có ý nghĩa thống kê.");
}

// ---------- 4. Kết quả 2: Cặp xung đột ----------
{
  const s = contentSlide("Kết quả 2: Danh sách cặp quy định xung đột", "AI đề xuất từ kho luật → code kiểm nguyên văn → tác giả chọn → người học Luật kiểm");
  const steps = [["3 nguồn", "Dẫn chiếu BLDS, chủ đề hay vênh, cặp đã biết"], ["23 ứng viên", "Kèm nguyên văn hai Điều và lý do xung đột"],
                 ["Code kiểm", "40 mã Điều, 43 câu trích: 0 lỗi"], ["Tác giả chọn", "15 cặp, đủ hai chiều"], ["Người học Luật", "Kiểm cùng lượt kiểm case"]];
  steps.forEach(([h, d], i) => {
    const x = 0.6 + i * 2.45;
    card(s, x, 1.6, 2.15, 1.35, { fill: i === 3 ? C.navy : C.pale, line: i === 4 ? C.amber : C.blue, dash: i === 4 ? "dash" : "solid" });
    text(s, h, x + 0.05, 1.65, 2.05, 0.42, { size: 15, bold: true, color: i === 3 ? C.white : (i === 4 ? C.amber : C.navy), align: "center" });
    text(s, d, x + 0.08, 2.07, 2.0, 0.85, { size: 11.5, color: i === 3 ? C.sky : C.ink, align: "center" });
    if (i < 4) arrow(s, x + 2.17, 2.27, x + 2.43, 2.27);
  });
  const laws = [
    ["Luật Thương mại (5)", [["Thời hiệu 2 năm (Đ319 ↔ Đ429)", "R"], ["Phạt vi phạm ≤ 8% (Đ301 ↔ Đ418)", "R"], ["Vừa phạt vừa bồi thường (Đ307)", "R"], ["Lãi chậm thanh toán (Đ306 ↔ Đ357)", "R"], ["Đặt cọc → BLDS Đ328", "B"]]],
    ["Bộ luật Lao động (6)", [["Thời hiệu 1 năm (Đ190 ↔ Đ429)", "R"], ["Bồi thường ≤ 3 tháng lương (Đ129)", "R"], ["Hình thức hợp đồng (Đ14 ↔ Đ119)", "R"], ["NLĐ đơn phương nghỉ (Đ35 ↔ Đ428)", "R"], ["Cấm buộc đặt cọc (Đ17 ↔ Đ328)", "R"], ["Thiệt hại cho bên thứ ba → Đ597", "B"]]],
    ["Luật Doanh nghiệp (4)", [["Chuyển nhượng vốn góp (Đ52)", "R"], ["Cổ phần sáng lập 3 năm (Đ120)", "R"], ["Hợp đồng trước ĐKDN → Đ370", "B"], ["Uỷ quyền dự họp → Đ140", "B"]]],
  ];
  laws.forEach(([h, items], i) => {
    const x = 0.6 + i * 4.1;
    card(s, x, 3.2, 3.85, 3.55, { fill: C.white });
    text(s, h, x + 0.15, 3.27, 3.6, 0.42, { size: 15, bold: true, color: C.navy });
    items.forEach(([t, k], j) => {
      const y = 3.75 + j * 0.49;
      chip(s, k === "R" ? "Riêng" : "Về BLDS", x + 0.15, y + 0.05, 0.95, k === "R" ? C.sky : C.navy, k === "R" ? C.navy : C.white, 0.3, 10);
      text(s, t, x + 1.15, y, 2.65, 0.42, { size: 11.5, valign: "middle" });
    });
  });
  s.addNotes("Kết quả thứ hai là danh sách cặp quy định xung đột. Vì em chưa học Luật, em điều chỉnh quy trình: AI đề xuất ứng viên từ kho luật, em chọn, và người học Luật sẽ kiểm. Ứng viên lấy từ ba nguồn: các Điều của luật chuyên ngành có dẫn chiếu Bộ luật Dân sự, các chủ đề hay vênh nhau như thời hiệu, phạt vi phạm, bồi thường, và các cặp đã biết trong đề cương. Có 23 ứng viên, mỗi ứng viên kèm nguyên văn hai Điều; code đối chiếu 43 câu trích với kho luật, không có lỗi nào. Em chọn 15 cặp: Luật Thương mại 5, Bộ luật Lao động 6, Luật Doanh nghiệp 4. Mỗi luật có cả hai chiều: chiều Riêng là luật chuyên ngành có quy định riêng nên được ưu tiên, chiều Về BLDS là luật chuyên ngành không quy định nên phải quay về Bộ luật Dân sự, ví dụ đặt cọc trong mua bán hàng hoá.");
}

// ---------- 5. Kết quả 3: Bộ test ----------
{
  const s = contentSlide("Kết quả 3: Bộ dữ liệu kiểm thử — 80 / ~100 case", "Đã đủ nhóm một bước, nhiều bước và xung đột; còn nhóm thiếu căn cứ");
  const labels = ["BLDS", "BLLĐ", "LDN", "LTM"];
  s.addChart(pres.charts.BAR, [
    { name: "Một bước", labels, values: [9, 7, 7, 7] },
    { name: "Nhiều bước", labels, values: [9, 7, 7, 7] },
    { name: "Xung đột", labels, values: [0, 7, 6, 7] },
    { name: "Còn thiếu", labels, values: [7, 5, 5, 5] },
  ], {
    x: 0.6, y: 1.6, w: 6.6, h: 4.3, barDir: "bar", barGrouping: "stacked", chartColors: [C.navy, C.blue, "7CC4EE", "E5E7EB"],
    showValue: true, dataLabelFormatCode: "0;-0;;", dataLabelFontSize: 11, dataLabelColor: C.white, dataLabelFontFace: FONT, showLegend: true, legendPos: "b",
    legendFontFace: FONT, legendFontSize: 12, catAxisLabelFontFace: FONT, valAxisLabelFontFace: FONT, catAxisLabelFontSize: 13,
    valAxisLabelFontSize: 10, valAxisMinVal: 0, valAxisMaxVal: 26, valGridLine: { color: "E5E7EB", size: 0.5 }, catGridLine: { style: "none" },
    showTitle: true, title: "Số case theo luật và nhóm (mục tiêu 25–26 mỗi luật)", titleFontSize: 13, titleColor: C.navy, titleFontFace: FONT,
  });
  text(s, "Ô xám = case còn phải soạn (nhóm thiếu căn cứ).", 0.6, 6.0, 6.6, 0.4, { size: 12, italic: true, color: C.gray });
  const tiles = [["30/30", "một bước"], ["30/30", "nhiều bước"], ["20/20", "xung đột"], ["0/22", "thiếu căn cứ"]];
  tiles.forEach(([n, d], i) => {
    const x = 7.5 + (i % 2) * 2.6, y = 1.6 + Math.floor(i / 2) * 1.3;
    const ok = !n.startsWith("0/");
    card(s, x, y, 2.45, 1.15, { fill: ok ? C.greenBg : C.amberBg, line: ok ? C.green : C.amber });
    text(s, n, x, y + 0.05, 2.45, 0.6, { size: 24, bold: true, color: ok ? C.green : C.amber, align: "center", valign: "middle", margin: 0 });
    text(s, d, x, y + 0.65, 2.45, 0.4, { size: 13, align: "center", margin: 0 });
  });
  card(s, 7.5, 4.3, 5.15, 2.45, { fill: C.white, line: C.navy, lineW: 1.25 });
  text(s, "Mỗi case gồm", 7.65, 4.37, 4.9, 0.4, { size: 14.5, bold: true, color: C.navy });
  s.addText(bullets([
    "Tình huống 2–4 dữ kiện, có ngày xảy ra, không nêu số Điều",
    "Căn cứ bắt buộc (luật, Điều) và kết luận chấp nhận được",
    "Ghi chú nguồn gốc: câu gốc, cách chọn, điểm cần người học Luật kiểm",
  ], 12.5), { x: 7.65, y: 4.8, w: 4.9, h: 1.9, fontFace: FONT, valign: "top", margin: 0.05, isTextBox: true });
  s.addNotes("Kết quả thứ ba là bộ dữ liệu kiểm thử, hiện có 80 case trên mục tiêu khoảng 100. Biểu đồ chia theo luật và nhóm: Bộ luật Dân sự có 9 case một bước và 9 case nhiều bước; ba luật chuyên ngành mỗi luật có 7 case một bước, 7 case nhiều bước và 6 đến 7 case xung đột. Phần màu xám là phần còn phải soạn. Như vậy ba nhóm một bước, nhiều bước và xung đột đã đủ; chỉ còn 22 case thiếu căn cứ. Mỗi case là một tình huống có ngày xảy ra, không nêu số Điều trong đề, kèm căn cứ bắt buộc, kết luận chấp nhận được, và ghi chú nguồn gốc để truy vết, trong đó đánh dấu các điểm cần người học Luật kiểm.");
}

// ---------- 6. Tính khách quan ----------
{
  const s = contentSlide("Bảo đảm tính khách quan của bộ test", "Tránh lặp lại lỗi của bản demo: bộ test do AI sinh và đã dùng để chỉnh prompt");
  const items = [
    ["Rút ngẫu nhiên có seed", "Câu gốc ALQAC/Zalo rút bằng seed 2026, lấy theo thứ tự rút → tái lập được, không chọn tay"],
    ["Quy tắc bỏ rõ ràng", "Chỉ bỏ câu hỏi định nghĩa và câu trùng Điều đã dùng; mọi câu bị bỏ đều ghi lý do"],
    ["Nhiều bước theo dẫn chiếu", "Ghép cặp Điều từ dẫn chiếu chéo có sẵn trong luật (\"Điều X của Bộ luật này\")"],
    ["Mô hình khác họ soạn nháp", "Claude soạn; không dùng Gemini (mô hình được kiểm thử) hay DeepSeek (giám khảo)"],
    ["Rà soát pháp lý + duyệt", "80 case qua rà soát pháp lý độc lập, 39 case được bổ sung dữ kiện; tác giả duyệt lại 100%"],
    ["Kiểm văn bản sửa đổi", "6 Điều LDN sửa năm 2025 → đặt ngày trước 01/07/2025; số liệu Nghị định ghi sẵn"],
  ];
  items.forEach(([h, d], i) => {
    const col = i % 3, row = Math.floor(i / 3);
    const x = 0.6 + col * 4.1, y = 1.65 + row * 2.6;
    card(s, x, y, 3.85, 2.4, { fill: C.white });
    s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x, y, w: 3.85, h: 0.85, rectRadius: 0.1, fill: { color: C.pale }, line: { color: C.pale } });
    numberBadge(s, i + 1, x + 0.15, y + 0.18, 0.48);
    text(s, h, x + 0.75, y + 0.05, 3.0, 0.75, { size: 14.5, bold: true, color: C.navy, valign: "middle" });
    text(s, d, x + 0.15, y + 0.95, 3.55, 1.4, { size: 13.5 });
  });
  s.addNotes("Một điểm em đặc biệt chú ý là tính khách quan của bộ test, vì bản demo trước đây bị lỗi bộ test do AI sinh lại dùng để chỉnh prompt. Em áp dụng sáu biện pháp. Một, câu gốc được rút ngẫu nhiên bằng seed cố định và lấy theo thứ tự rút, nên ai chạy lại cũng ra cùng danh sách. Hai, chỉ bỏ câu theo quy tắc rõ ràng và ghi lý do. Ba, case nhiều bước ghép theo dẫn chiếu chéo có sẵn trong luật, không do em tự chọn. Bốn, nháp do một mô hình khác họ soạn, không dùng mô hình đang được kiểm thử, để tránh mô hình tự viết đề cho mình. Năm, toàn bộ 80 case đã qua một lượt rà soát pháp lý độc lập; 39 case được bổ sung dữ kiện để kết luận chắc chắn hơn, sau đó em duyệt lại toàn bộ. Sáu, em tra văn bản sửa đổi của từng Điều; sáu Điều của Luật Doanh nghiệp bị sửa năm 2025 nên case đặt ngày trước ngày sửa đổi có hiệu lực.");
}

// ---------- 7. Tiến độ ----------
{
  const s = contentSlide("Đánh giá tiến độ so với kế hoạch của Khoa", "Tuần 13/25 (đã qua khoảng 48% thời gian); mốc đóng băng 30/11 và hạn nộp 23/01/2027 giữ nguyên");
  const t0 = Date.UTC(2026, 7, 6), t1 = Date.UTC(2027, 2, 6), X0 = 0.9, X1 = 12.4;
  const px = (y, m, d) => X0 + (Date.UTC(y, m - 1, d) - t0) / (t1 - t0) * (X1 - X0);
  const yAxis = 2.75;
  s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x: X0, y: yAxis - 0.09, w: X1 - X0, h: 0.18, rectRadius: 0.09, fill: { color: "E5E7EB" }, line: { color: "E5E7EB" } });
  s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x: X0, y: yAxis - 0.09, w: px(2026, 10, 30) - X0, h: 0.18, rectRadius: 0.09, fill: { color: C.blue }, line: { color: C.blue } });
  const marks = [
    [2026, 8, 6, "06/08\nBắt đầu", true], [2026, 9, 23, "16–30/09\nGiữa kỳ", true], [2026, 10, 30, "30/10\nHôm nay", true],
    [2026, 11, 30, "30/11\nĐóng băng bộ test", false], [2027, 1, 23, "13–23/01\nNộp cuối kỳ", false], [2027, 2, 17, "15–20/02\nPhản biện", false], [2027, 3, 3, "01–06/03\nBảo vệ", false],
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
    [{ text: "11 (15–21/10)" }, { text: "Nền tảng thực nghiệm" }, st("Chạy thử API xong 29/10", "part")],
    [{ text: "12 (22–28/10)" }, { text: "Chạy thử API; cặp xung đột; câu gốc" }, st("Xong 29/10 (trễ 1 ngày)", "part")],
    [{ text: "13 (29/10–04/11)" }, { text: "~30 case một bước; Chương 2" }, st("30/30 case; Chương 2 chưa", "adj")],
    [{ text: "14 (05–11/11)" }, { text: "~30 nhiều bước, ~20 xung đột" }, st("Xong sớm: 20/20, 30/30", "ok")],
  ];
  s.addTable([head, ...rows], { x: 0.6, y: 3.85, w: 8.1, colW: [1.9, 3.3, 2.9], fontFace: FONT, fontSize: 12.5, color: C.ink, border: { type: "solid", color: "BFDBFE", pt: 0.75 }, rowH: 0.5, valign: "middle", margin: 0.06 });
  card(s, 8.95, 3.85, 3.7, 2.9, { fill: C.white, line: C.navy, lineW: 1.25 });
  text(s, "Tự đánh giá", 9.1, 3.95, 3.4, 0.4, { size: 15, bold: true, color: C.navy });
  s.addText(bullets([
    [{ text: "Vượt: ", bold: true, color: C.green }, { text: "bộ test 80/102, đã rà soát pháp lý" }],
    [{ text: "Chậm: ", bold: true, color: C.amber }, { text: "Chương 2; nhóm thiếu căn cứ; chưa chốt người học Luật" }],
    [{ text: "Bù: ", bold: true, color: C.blue }, { text: "tuần 14: thiếu căn cứ và Chương 2" }],
  ], 12.5), { x: 9.05, y: 4.38, w: 3.5, h: 2.3, fontFace: FONT, valign: "top", margin: 0.05, isTextBox: true });
  s.addNotes("Về tiến độ so với kế hoạch của Khoa: hôm nay là tuần 13 trên 25 tuần, đã qua khoảng 48% thời gian thực hiện. Các mốc phía sau không đổi: đóng băng bộ test trước 30/11, nộp cuối kỳ từ 13 đến 23/01, phản biện giữa tháng 2 và bảo vệ đầu tháng 3. Đối chiếu với kế hoạch tuần: phần chạy thử API của tuần 11 và các việc của tuần 12 em hoàn tất vào ngày 29/10, trễ một ngày. Tuần 13 đã đủ 30 case một bước, nhưng Chương 2 chưa viết. Ngược lại, em làm sớm toàn bộ 20 case xung đột và 30 case nhiều bước của tuần 14, và đã rà soát pháp lý toàn bộ 80 case. Em tự đánh giá bộ test đang đi nhanh hơn kế hoạch, còn chậm ở Chương 2, nhóm thiếu căn cứ và việc chốt người học Luật. Cách bù là tuần 14 tập trung vào nhóm thiếu căn cứ và Chương 2.");
}

// ---------- 8. Kế hoạch ----------
{
  const s = contentSlide("Kế hoạch từ nay đến 23/01/2027", "Giữ ba giai đoạn như giữa kỳ; tuần 14–15 điều chỉnh theo tiến độ thực tế");
  const phases = [
    ["Giai đoạn 1", "đến 30/11/2026", "Bộ test và nền tảng", [
      "✓ Chạy thử với API thật", "✓ 15 cặp quy định xung đột", "◐ Bộ test: 80/~100 case",
      "Tuần 14: thiếu căn cứ + Chương 2", "Tuần 15: chia dev/khoá, chạy B0/B1/B1+",
      "Tuần 16: người học Luật kiểm; Kế hoạch 2", "★ Đóng băng tập khoá trước 30/11"]],
    ["Giai đoạn 2", "01/12 – 31/12/2026", "Khung đề xuất và thực nghiệm", [
      "Cài B2 (tranh luận), B3 (kiểm chứng công cụ)", "Cài B4 đủ 6 khối; chỉnh trên tập dev",
      "Đo độ khớp giám khảo – người", "Chạy tập khoá 6 cấu hình + 4 ablation (Batch API)", "Phân tích lỗi E1–E5, thống kê"]],
    ["Giai đoạn 3", "01/01 – 23/01/2027", "Viết và nộp", [
      "Chương 1–3 (31/12 – 06/01)", "Chương 4–5, gửi Thầy góp ý (trước 13/01)",
      "Turnitin, đóng gói source_code + readme", "Thầy ký xác nhận (18–22/01)", "★ Nộp trước 23:59 ngày 23/01/2027"]],
  ];
  phases.forEach(([p, d, h, items], i) => {
    const x = 0.6 + i * 4.1;
    card(s, x, 1.65, 3.85, 5.1, { fill: C.white });
    s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x, y: 1.65, w: 3.85, h: 1.15, rectRadius: 0.1, fill: { color: i === 0 ? C.navy : C.sky }, line: { color: i === 0 ? C.navy : C.sky } });
    text(s, p + " · " + d, x + 0.15, 1.72, 3.6, 0.4, { size: 13, bold: true, color: i === 0 ? C.sky : C.blue });
    text(s, h, x + 0.15, 2.1, 3.6, 0.6, { size: 17, bold: true, color: i === 0 ? C.white : C.navy, valign: "middle" });
    const runs = items.map(t => t.startsWith("★") ? [{ text: t, bold: true, color: C.navy }]
      : t.startsWith("✓") ? [{ text: t, color: C.green, bold: true }] : t.startsWith("◐") ? [{ text: t, color: C.amber, bold: true }] : t);
    s.addText(bullets(runs, i === 0 ? 13 : 14), { x: x + 0.12, y: 2.95, w: 3.6, h: 3.7, fontFace: FONT, valign: "top", margin: 0.05, isTextBox: true });
  });
  s.addNotes("Kế hoạch từ nay đến hạn nộp vẫn giữ ba giai đoạn như lúc giữa kỳ. Giai đoạn 1 đang diễn ra: em đã xong chạy thử với API thật và danh sách cặp xung đột, bộ test đang ở 80 trên khoảng 100 case. Tuần 14 em soạn nhóm thiếu căn cứ và viết Chương 2. Tuần 15 kiểm hợp lệ, chia tập dev và tập khoá, chạy B0, B1, B1+ trên tập dev. Tuần 16 nhờ người học Luật kiểm và viết kế hoạch 2, rồi đóng băng tập khoá trước 30/11. Giai đoạn 2 trong tháng 12 là cài B2, B3, B4 và chạy thực nghiệm chính. Giai đoạn 3 trong tháng 1 là viết, xin Thầy góp ý, kiểm tra Turnitin và nộp trước 23 giờ 59 ngày 23/01/2027.");
}

// ---------- 9. Rủi ro ----------
{
  const s = contentSlide("Khó khăn, rủi ro và giải pháp", "Rủi ro chính nằm ở thẩm định pháp lý của bộ test");
  const risks = [
    ["Tác giả chưa học Luật", "AI đề xuất, code kiểm câu trích; tác giả duyệt từng case; người học Luật kiểm mẫu"],
    ["Chưa chốt người học Luật kiểm", "Liên hệ trong tuần 14, gửi bản đọc .view.md; nếu thiếu người, xin Thầy hỗ trợ"],
    ["Kho luật là bản gốc", "Tra từng Điều đã dùng; Điều đã sửa thì đặt ngày trước ngày sửa đổi có hiệu lực"],
    ["Kho chưa có Nghị định", "Ghi sẵn số liệu (lương tối thiểu vùng, lương cơ sở) vào dữ kiện hoặc chỉ hỏi căn cứ"],
    ["Thiên vị khi soạn và chấm", "Mô hình được kiểm thử không soạn đề; giám khảo khác họ, mù cấu hình, ghi fingerprint"],
    ["Chương 2 bị dời", "Viết trong tuần 14, song song với nhóm thiếu căn cứ"],
  ];
  risks.forEach(([r, g], i) => {
    const col = i % 3, row = Math.floor(i / 3);
    const x = 0.6 + col * 4.1, y = 1.65 + row * 2.6;
    card(s, x, y, 3.85, 2.4, { fill: C.white });
    s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x, y, w: 3.85, h: 0.95, rectRadius: 0.1, fill: { color: C.amberBg }, line: { color: C.amberBg } });
    text(s, r, x + 0.15, y + 0.05, 3.55, 0.85, { size: 14.5, bold: true, color: C.amber, valign: "middle" });
    text(s, g, x + 0.15, y + 1.05, 3.55, 1.3, { size: 14 });
  });
  s.addNotes("Em xác định sáu rủi ro chính cho giai đoạn này. Thứ nhất, em chưa học Luật, nên quy trình là AI đề xuất, code kiểm câu trích, em duyệt từng case và người học Luật kiểm mẫu. Thứ hai, em chưa chốt được người học Luật; em sẽ liên hệ trong tuần 14 và gửi bản đọc dễ xem, nếu thiếu người em xin Thầy hỗ trợ. Thứ ba, kho luật là bản gốc, nên em tra từng Điều đã dùng và đặt ngày xảy ra trước ngày sửa đổi có hiệu lực. Thứ tư, kho chưa có Nghị định, nên số liệu như lương tối thiểu vùng được ghi sẵn trong dữ kiện. Thứ năm là thiên vị khi soạn và chấm: mô hình được kiểm thử không soạn đề, giám khảo khác họ và không biết cấu hình. Cuối cùng, Chương 2 bị dời, em sẽ viết trong tuần 14.");
}

// ---------- 10. Tổng kết ----------
{
  const s = contentSlide("Tổng kết và xin ý kiến", "Nền tảng hoàn tất, bộ test đạt 80/~100 case, trọng tâm tuần tới là hoàn thiện bộ test và Chương 2");
  const done = [["Nền tảng thực nghiệm", "Chạy thử API thật đạt 6/6 bước; sửa ghi phiên bản giám khảo; 152 test"],
                ["Cặp quy định xung đột", "15 cặp từ 23 ứng viên, đủ hai chiều cho cả 3 luật chuyên ngành"],
                ["Bộ dữ liệu kiểm thử", "80 case đã duyệt, rà soát pháp lý: 30 một bước, 30 nhiều bước, 20 xung đột"],
                ["Tuần tới", "22 case thiếu căn cứ, Chương 2; chốt người học Luật"]];
  done.forEach(([h, d], i) => {
    const col = i % 2, row = Math.floor(i / 2);
    const x = 0.9 + col * 5.9, y = 1.7 + row * 1.35;
    card(s, x, y, 5.6, 1.15);
    numberBadge(s, i + 1, x + 0.18, y + 0.33);
    text(s, h, x + 0.8, y + 0.08, 4.7, 0.42, { size: 15, bold: true, color: C.navy });
    text(s, d, x + 0.8, y + 0.48, 4.7, 0.62, { size: 12.5 });
  });
  s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x: 0.9, y: 4.55, w: 11.5, h: 1.1, rectRadius: 0.12, fill: { color: C.white }, line: { color: C.blue, width: 1.25, dashType: "dash" } });
  text(s, "Em xin ý kiến Thầy: (1) Thầy có thể giới thiệu người học Luật để kiểm mẫu 20–30 case không; (2) quy trình \"AI đề xuất và soạn nháp – tác giả duyệt – người học Luật kiểm\" có chấp nhận được không, cần ghi gì thêm trong báo cáo.",
    1.05, 4.6, 11.2, 1.0, { size: 14, color: C.ink, valign: "middle", italic: true });
  text(s, "Em xin trân trọng cảm ơn Thầy đã lắng nghe.", 0.6, 5.95, 12.05, 0.7, { size: 30, bold: true, color: C.blue, align: "center", valign: "middle" });
  s.addNotes("Tóm lại, tuần này em đã hoàn tất nền tảng thực nghiệm, lập xong 15 cặp quy định xung đột và đưa bộ test lên 80 case đã duyệt và đã qua rà soát pháp lý. Tuần tới em soạn 22 case thiếu căn cứ, viết Chương 2 và chốt người học Luật. Em xin hai ý kiến của Thầy: thứ nhất, Thầy có thể giới thiệu người học Luật để kiểm độc lập một mẫu 20 đến 30 case không; thứ hai, quy trình AI đề xuất và soạn nháp, em duyệt, người học Luật kiểm có chấp nhận được không, và em cần ghi thêm gì trong báo cáo cho minh bạch. Em xin cảm ơn Thầy đã lắng nghe.");
}

pres.writeFile({ fileName: OUT }).then(f => console.log("wrote", f));
