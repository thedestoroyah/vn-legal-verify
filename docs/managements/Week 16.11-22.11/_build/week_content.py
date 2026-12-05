"""Nội dung báo cáo tiến độ tuần 16/11 – 22/11/2026 (docx); dùng lại hằng số và lịch tuần của bộ giữa kỳ."""
import sys
from pathlib import Path

MID = Path(__file__).resolve().parents[2] / "Mid_Term" / "_build"
sys.path.insert(0, str(MID))

from content import ADVISOR, AFTER, STUDENT, WEEKS, fmt, week_range  # noqa: E402,F401

PERIOD = "16/11 – 22/11/2026"
REPORT_DATE = "20/11/2026"  # số liệu kiểm lại từ results/ và git log ngày 20/11
CURRENT_WEEK = 16  # tuần 16 theo kế hoạch: 19/11 – 25/11

# Lịch các tuần còn lại, cập nhật 20/11: (tuần, công việc cần làm mới)
WEEK_PLAN = {
    16: "Tác giả duyệt nháp Chương 2; kết thúc DACNTT (21/11); bật thanh toán Gemini, nạp DeepSeek khoảng 10 USD; viết script kiểm tra trước khi chạy tập khoá",
    17: "Chạy tập khoá một lần: 10 cấu hình × 122 case (API thường, τ = 0); bắt đầu chấm điểm ngoài giờ cao điểm",
    18: "Hoàn tất chấm điểm tập khoá; kiểm tra lỗi chấm; sao lưu results và cache; đọc tay các case dễ tranh cãi",
    19: "Chạy phân tích đăng ký trước (Kế hoạch 3) trên tập khoá; phân tích lỗi E1–E5; vẽ biểu đồ cho Chương 4",
    20: "Dự phòng: xử lý phát sinh của thực nghiệm; dàn ý Chương 1 và 3",
    21: "Dự phòng: viết Chương 3 và phần kết quả của Chương 4",
}


def weeks():
    """Trả lịch tuần của bộ giữa kỳ đã áp WEEK_PLAN (cùng định dạng tuple với content.WEEKS)."""
    return [(n, WEEK_PLAN.get(n, plan), done, pct, milestone, confirm)
            for n, plan, done, pct, milestone, confirm in WEEKS]


# Kiểm từ results/dev-v3/summary.md và b4_tau_curve.md: (cấu hình, đúng /28, coverage, FAR, FRR, selective acc, F_claim, lượt LLM TB)
DEV_RESULTS = [
    ("B0", "11", "0,929", "0,714", "0,000", "0,346", "0,723", "1,04"),
    ("B1", "16", "0,714", "0,429", "0,190", "0,600", "0,924", "1"),
    ("B1+", "15", "0,607", "0,429", "0,333", "0,647", "0,976", "3"),
    ("B2", "24", "0,857", "0,429", "0,000", "0,833", "0,990", "10"),
    ("B3", "16", "0,714", "0,429", "0,190", "0,600", "0,932", "1,9"),
    ("B4, τ = 0", "24", "0,679", "0,143", "0,143", "0,947", "0,990", "13"),
    ("B4, τ = 0,7", "22", "0,607", "0,143", "0,238", "0,941", "0,990", "13"),
]

DEV_NOTES = [
    ("Hai cấu hình dẫn đầu: ", "B2 và B4 cùng đạt 24/28. B2 không từ chối nhầm câu nào nhưng chỉ từ chối đúng 4/7 ca thiếu căn cứ; "
                              "B4 từ chối đúng 6/7 (tm_in_04 vẫn lọt) và từ chối nhầm 3/21 (cf_D5_2, cf_L8_1, tm_mh_04)."),
    ("20 case cũ: ", "sau đợt chỉnh prompt ③, phản biện, ④ và lượt sửa, B4 ở τ = 0 tăng từ 14 lên 16/20; ld_mh_06 và ds_mh_03 hết bị từ chối nhầm."),
    ("8 case mới: ", "không dùng để chỉnh nên cho biết kết quả có khớp quá mức trên 20 case cũ hay không. B2 và B4 đều đạt 8/8."),
    ("B3 vẫn gần trùng B1: ", "chỉ sửa được 1/28 câu và câu đó vẫn sai. Kết quả này khớp nhận xét của bài NLLP 2026 rằng bước sửa cải thiện rất ít."),
    ("Chi phí lượt chạy: ", "Gemini 219 lượt thật, không lỗi. Chấm 66 lượt DeepSeek hết 0,26 USD (khoảng 0,0039 USD mỗi lượt), không lỗi giám khảo, "
                           "phiên bản giám khảo không đổi nên so được với dev-v2."),
]

TAU_CURVE = [  # b4_tau_curve.md
    ("0,0", "0,679", "0,947", "0,143", "0,143", "0,857"),
    ("0,5 – 0,6", "0,643", "0,944", "0,143", "0,190", "0,821"),
    ("0,7 – 0,8", "0,607", "0,941", "0,143", "0,238", "0,786"),
    ("0,9 – 1,0", "0,571", "0,938", "0,143", "0,286", "0,750"),
]

# results/dev-v3/summary.md: (biến thể, đúng /28, coverage, FAR, FRR, so với B4)
ABLATION = [
    ("B4 đầy đủ", "24", "0,679", "0,143", "0,143", "—"),
    ("Bỏ tranh luận ②", "16", "0,714", "0,429", "0,190", "−8, trùng hàng B3"),
    ("Bỏ kiểm chứng ③", "23", "0,643", "0,143", "0,190", "−1"),
    ("Bỏ thứ bậc ④", "24", "0,679", "0,143", "0,143", "0, từng case giống B4"),
    ("Bỏ cổng ⑥", "23", "0,857", "0,429", "0,000", "−1"),
]

ABLATION_NOTES = [
    ("Tranh luận là khối đóng góp chính: ", "bỏ nó thì B4 rơi từ 24 xuống 16, đúng bằng B3."),
    ("Thứ bậc ④ không đổi case nào trên dev: ", "cần mô tả trung thực trong khoá luận, vì ảnh hưởng đến H3."),
    ("Ngưỡng F_claim không có tác dụng: ", "mọi τ > 0 chỉ chặn thêm câu trả lời đúng (ds_mh_03 F_claim 0,33, ds_sh_02 0,67, ld_mh_10 0,8), FAR giữ 0,143. "
                                          "Cổng vẫn từ chối được nhờ tác nhân phản biện, phát hiện xung đột và câu không có mệnh đề nào."),
    ("Quyết định: ", "tác giả chốt τ = 0 (thay τ = 0,7 chốt ngày 06/11 trên dev-v2); đường cong τ của dev-v3 đảo chiều so với dev-v2."),
]

AGREEMENT = [  # data/agreement/*_graded.csv
    ("50 mệnh đề (kết luận NLI của giám khảo)", "50/50", "1,00"),
    ("30 câu trả lời (đúng hoặc sai)", "26/30", "0,64"),
]

AGREEMENT_NOTES = [
    ("Mẫu chấm: ", "xuất lại từ dev-v3, phân tầng theo độ dài câu trích (33 mệnh đề supported, 17 not_enough; 21 câu trả lời đúng, 9 sai). Tác giả chấm mù, không xem nhãn giám khảo."),
    ("4 câu lệch đều là B0: ", "trả lời đúng Điều nhưng sai Khoản; giám khảo khắt khe hơn người ở cấp Khoản. Sẽ ghi vào giới hạn của khoá luận."),
    ("MIN_QUOTE_CHARS = 0: ", "mọi câu trích dưới 26 ký tự trên dev-v3 đều rỗng và đã là not_enough, nên mọi giá trị từ 1 đến 26 không đổi kết quả dev."),
]

PLAN3_TESTS = [  # results/dev-v3/analysis/analysis.md (chỉ là thử công cụ trên 28 case)
    ("H1", "B2 so với B1 trên 21 ca trả lời được", "B2 thắng 8 cụm, B1 thắng 0; p Holm 0,031", "Ủng hộ"),
    ("H2", "B3 so với B1+ về tỉ lệ câu có mệnh đề không căn cứ", "B3 và B1+ khác nhau ở 2 case; p Holm 1,0", "Chưa đủ bằng chứng"),
    ("H3", "B4 so với bỏ thứ bậc, ca xung đột (7 cụm)", "Không case nào đổi kết quả", "Chưa đủ bằng chứng"),
    ("H4", "B4 so với bỏ cổng, ca thiếu căn cứ (7 cụm)", "B4 trả lời nhầm 1/7, bỏ cổng 3/7; p Holm 1,0; độ phủ giảm 14 điểm %, quá ngưỡng 10", "Chưa đủ bằng chứng"),
]

PLAN3_POINTS = [
    ("Đăng ký trước: ", "mỗi giả thuyết H1–H4 một phép thử chính, chốt và được tác giả duyệt trước khi chạy tập khoá. Sửa phép thử sau khi thấy kết quả tập khoá thì phải khai trong khoá luận."),
    ("Cách kiểm định: ", "kiểm định dấu chính xác theo cụm (case cùng cặp xung đột, case cha và con là một cụm), khoảng tin cậy bootstrap theo cụm, hiệu chỉnh Holm, α = 0,05; "
                        "phân tích độ nhạy khi bỏ 9 case dễ tranh cãi."),
    ("Cài đặt: ", "legal_verify/analysis/ (6 task, TDD); một lệnh ghi bảng Markdown, JSON và 4 biểu đồ cho Chương 4. Review độc lập tìm ra 1 lỗi quan trọng: "
                  "cấu hình chấm thiếu case không lộ trong bảng; đã sửa."),
    ("Số liệu ở bảng dưới ", "chỉ để thử công cụ trên 28 case dev, không phải kết luận của khoá luận."),
]

REVIEW_FINDINGS = [
    ("Nhãn lỗi E2 sai: ", "khi giám khảo ghi \"facts\" vào danh sách trích dẫn, 10/18 nhãn E2 trên dev-v3 là giả. Sau khi sửa, E2 còn: B0 4, B1 1, B1+ 0, B2 0, B3 1, B4 0."),
    ("B1+ mất bản nháp: ", "lượt sửa trả JSON hỏng thì B1+ mất bản nháp, trong khi B3 và B4 giữ lại; làm lệch phép so H2. Chưa xảy ra trên dev."),
    ("Chấm lại, import vòng, τ: ", "câu chấm hỏng và case trùng trước đây không bị xử lý; import vòng giữa các module; lệnh chạy tập khoá nay bắt buộc truyền --tau tường minh cho B4."),
    ("Kết quả review: ", "không có lỗi nghiêm trọng; không rò rỉ dữ liệu tập khoá vào prompt; chốt chặn tập khoá hoạt động; mỗi ablation tắt đúng một khối. "
                         "Test tăng từ 305 lên 348, đều đạt."),
    ("Quy trình chạy tập khoá: ", "đã viết trong README, gồm chạy tuần tự để ablation dùng chung kết quả tranh luận với B4, kiểm bằng lệnh so trace.debate, xoá dòng invalid_json rồi chạy lại trước khi chấm."),
]

CHAPTER2_POINTS = [
    ("Nháp Chương 2 (17/11): ", "khoảng 7.600 chữ theo template và quy định trình bày của Khoa, trích dẫn APA: ảo giác pháp lý, RAG, kiểm chứng mệnh đề và trích dẫn, giới hạn của tự sửa, "
                                "năm công trình nền, quan hệ luật chung – luật chuyên ngành, từ chối có chọn lọc, giám khảo LLM và hệ số κ."),
    ("Trạng thái: ", "chờ tác giả duyệt. Thông tin thư mục (số trang, số tập) của một số tài liệu viết theo trí nhớ nên phải soát lại trước khi dùng."),
]

DECISIONS = [
    "Chốt τ = 0 (thay τ = 0,7), vì mọi τ > 0 trên dev-v3 chỉ chặn câu trả lời đúng; tập khoá chạy B4 với --tau 0.",
    "Chốt MIN_QUOTE_CHARS = 0, sau khi chấm tay 50 mệnh đề và 30 câu trả lời.",
    "Duyệt Kế hoạch 3 (phân tích đăng ký trước) làm bản đăng ký trước của khoá luận.",
    "Cho thực thi review cuối toàn bộ mã trước tập khoá, rồi hợp nhất Kế hoạch 2 và Kế hoạch 3 vào nhánh main ở máy (chưa push).",
    "Chưa quyết, chờ tác giả: hai điểm review để lại (cổng ⑥ không chặn câu còn lỗi trích dẫn chưa sửa; E4 không xét chiều); nơi chạy tập khoá nếu Google không cho bật thanh toán.",
]

PLAN_CHECK = [  # (tuần, kế hoạch, thực tế, đánh giá)
    ("14 (05–11/11)", "Chạy 6 cấu hình trên 28 case dev (dev-v3); chạy 4 ablation", "Không có phiên làm việc 07–16/11; xong cả hai ngày 17/11", "Trễ khoảng 6 ngày"),
    ("15 (12–18/11)", "Chấm tay 50 + 30; chốt τ; rà soát toàn nhánh; hợp nhất Kế hoạch 2", "Xong ngày 17/11, thêm Kế hoạch 3 và nháp Chương 2", "Đúng tiến độ"),
    ("16 (19–25/11)", "Chương 2; kết thúc DACNTT; bật thanh toán Gemini; nạp DeepSeek", "Chương 2 đã có nháp, chờ duyệt; thanh toán Gemini bị chặn, chưa nạp DeepSeek", "Đang làm, có vướng"),
    ("17 (26/11–02/12)", "Chạy tập khoá 10 cấu hình × 122 case", "Chưa đến; phụ thuộc thanh toán Gemini và số dư DeepSeek", "Có rủi ro"),
    ("18–19 (03–16/12)", "Chấm điểm; phân tích lỗi, kiểm định, biểu đồ", "Mã phân tích đã cài và thử trên dev-v3", "Chuẩn bị sớm"),
]

RISKS = [
    ("Chưa bật được thanh toán Gemini: lỗi OR_BACR2_59, thử nhiều lần nên Google đang rà soát tài khoản (đã xác minh danh tính ở Google Payments, chờ khoảng 48 giờ). Tập khoá không được chạy qua free tier",
     "Không thử bật lại trong lúc chờ. Nếu vẫn bị từ chối: thử thẻ tín dụng hoặc ngân hàng khác, mở ticket hỗ trợ. Đường cuối là đổi nơi gọi API (ví dụ OpenRouter), việc này đổi điều khoản dữ liệu và cần xác định có tính là đổi model hay không; tác giả sẽ quyết. Lịch tuần 17 chưa trễ, nhưng mỗi ngày chờ làm hẹp phần dự phòng của tháng 12."),
    ("Kết quả dev cho thấy ③ và ngưỡng cổng gần như không có tác dụng, ④ không đổi case nào: rủi ro với H2, H3",
     "Phân tích đã đăng ký trước, phép thử không đổi theo kết quả. Nếu tập khoá vẫn cho kết quả đó thì báo cáo trung thực: hạn chế chủ yếu là model tự kiểm đầu ra của chính nó, khớp nhận xét của bài NLLP 2026."),
    ("Giám khảo khắt khe hơn người ở cấp Khoản (độ khớp câu trả lời 26/30, κ = 0,64)",
     "Ghi vào giới hạn; đọc tay các case dễ tranh cãi trước khi tính lỗi; báo cáo kết quả kèm phân tích độ nhạy khi bỏ 9 case dễ tranh cãi."),
    ("Số dư DeepSeek 0,93 USD, tập khoá cần khoảng 1.300–1.500 lượt chấm (4,6–9,2 USD theo đơn giá đo 0,0039 USD mỗi lượt)",
     "Nạp khoảng 10 USD trước khi chấm tập khoá; không chấm trong giờ cao điểm (giá gấp đôi, 08–11 và 13–17 giờ Việt Nam, thứ Hai đến thứ Sáu)."),
    ("Thời gian chạy dài: Gemini khoảng 2.700 lượt, khoảng 7,5 giờ; chấm khoảng 13 giờ",
     "Chạy tuần tự, chạy nối tiếp được khi dừng; dành tuần 17–18 cho việc này."),
    ("Kết quả và cache chỉ nằm trên một máy; tập khoá chỉ chạy được một lần",
     "Làm đúng quy trình trong README; chạy script kiểm tra trước (khoá trả phí gọi được, freeze còn nguyên, cây mã sạch, ước tính chi phí); sao lưu results và .cache ngay sau khi chạy."),
    ("Tập dev chỉ có 28 case, khoảng tin cậy rộng (B4 0,857, CI 95% 0,680–1,000)",
     "Không dùng kết quả dev làm kết luận; số liệu quyết định lấy từ tập khoá 122 case."),
    ("Kho là bản gốc, chưa hợp nhất sửa đổi, không có Nghị định (giới hạn đã khoanh vùng)",
     "Case đặt ngày trước ngày sửa đổi có hiệu lực; số liệu cần thiết ghi trong dữ kiện. Ghi vào giới hạn của khoá luận."),
    ("Làm song song DACNTT đến 21/11/2026; xác nhận cuối kỳ của GVHD trong 18–22/01/2027",
     "Sau 21/11 dồn thời gian cho KLTN; gửi bản thảo sớm, hẹn lịch ký từ đầu tháng 1."),
]

ASKS = [
    "Em xin hẹn lịch gửi bản thảo đầy đủ và lịch ký xác nhận (18–22/01/2027) từ đầu tháng 1/2027; Thầy tiện nhận bản thảo qua mail hay ELIT?",
]
