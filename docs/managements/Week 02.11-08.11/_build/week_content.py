"""Nội dung báo cáo tiến độ tuần 02/11 – 08/11/2026 (docx); dùng lại hằng số và lịch tuần của bộ giữa kỳ."""
import sys
from pathlib import Path

MID = Path(__file__).resolve().parents[2] / "Mid_Term" / "_build"
sys.path.insert(0, str(MID))

from content import ADVISOR, AFTER, STUDENT, WEEKS, fmt, week_range  # noqa: E402,F401

PERIOD = "02/11 – 08/11/2026"
REPORT_DATE = "06/11/2026"  # số liệu cập nhật sáng 06/11
CURRENT_WEEK = 14  # tuần 14 theo kế hoạch: 05/11 – 11/11

# Lịch các tuần còn lại, điều chỉnh vì bộ test và B2–B4 đã xong sớm hơn kế hoạch: (tuần, công việc cần làm mới)
WEEK_PLAN = {
    14: "Chạy 6 cấu hình trên 28 case dev với bộ kiểm chứng đã chỉnh (dev-v3); chạy 4 biến thể ablation trên dev",
    15: "Chấm tay 50 cặp NLI + 30 câu trả lời để đo độ khớp giám khảo – người; chốt lại τ; rà soát toàn nhánh, hợp nhất Kế hoạch 2",
    16: "Hoàn thiện Chương 2; kết thúc DACNTT (21/11); bật thanh toán Gemini, nạp thêm DeepSeek",
    17: "Chạy tập khoá một lần: 10 cấu hình × 122 case (API thường); bắt đầu chấm điểm ngoài giờ cao điểm",
    18: "Hoàn tất chấm điểm tập khoá; kiểm tra lỗi chấm; đọc tay các case dễ tranh cãi",
    19: "Phân tích lỗi E1–E5 (nhóm xung đột gộp theo cặp); kiểm định thống kê; vẽ biểu đồ",
    20: "Dự phòng: xử lý phát sinh của thực nghiệm; bắt đầu viết Chương 3 (phương pháp)",
    21: "Dự phòng: viết Chương 3 và phần kết quả của Chương 4",
}


def weeks():
    """Trả lịch tuần của bộ giữa kỳ đã áp WEEK_PLAN (cùng định dạng tuple với content.WEEKS)."""
    return [(n, WEEK_PLAN.get(n, plan), done, pct, milestone, confirm)
            for n, plan, done, pct, milestone, confirm in WEEKS]


CASE_MATRIX = [  # kiểm bằng code từ data/cases/cases.jsonl ngày 06/11
    ("Bộ luật Dân sự 2015", "9", "10", "—", "10", "29"),
    ("Bộ luật Lao động 2019", "7", "10", "14", "10", "41"),
    ("Luật Doanh nghiệp 2020", "7", "10", "12", "10", "39"),
    ("Luật Thương mại 2005", "7", "10", "14", "10", "41"),
    ("Tổng", "30", "40", "40", "40", "150"),
]

SPLIT = [
    ("Tập dev", "6", "8", "7", "7", "28"),
    ("Tập khoá", "24", "32", "33", "33", "122"),
]

TEST_SET_STEPS = [
    ("Hoàn tất nhóm thiếu căn cứ (05/11): ", "22 case đầu tiên được tạo bằng cách xoá dữ kiện quyết định của case cha; qua một lượt rà soát do AI "
                                            "thực hiện (sửa 16 case), tác giả duyệt; bộ test đạt 102 case. Người học Luật kiểm và đồng ý cả 102 case."),
    ("Thêm acceptable_citations (05/11): ", "20 case có thêm danh sách Điều được phép trích nhưng không bắt buộc, chủ yếu là Điều BLDS bị gạt đi ở case "
                                           "xung đột; trường này tính vào Precision, không tính vào Recall."),
    ("Đóng băng lần 1 (05/11, 23:52): ", "82 case khoá được đóng băng trước khi tác giả xem kết quả B2–B4 trên dev."),
    ("Mở rộng lên 150 case (06/11): ", "với 18 case thiếu căn cứ trong tập khoá, sai số 95% của một tỉ lệ là khoảng ±21%; sau mở rộng còn khoảng ±14%. "
                                      "48 case mới soạn qua 5 đợt, tỉ lệ 30/40/40/40."),
    ("Cách soạn đợt mở rộng: ", "nháp do tác nhân AI ở ngữ cảnh riêng soạn, bị cấm đọc kết quả, prompt và mã pipeline; đối chiếu với kho, rà soát, sửa, "
                               "tác giả duyệt rồi mới gộp. 16 case cha, 3 cặp Điều nhiều bước và 1 cặp xung đột (T5) bị loại vì không đạt tiêu chí, lý do ghi trong notes."),
    ("Đóng băng lần 2 (06/11): ", "người học Luật kiểm xong, cả 150 case có reviewer_checked; chia lại 28 dev / 122 khoá (giữ 20 dev cũ, case con cùng tập với "
                                 "case cha); vân tay của 82 case cũ không đổi (kiểm bằng code); nhật ký ở changelog.md."),
    ("Tra văn bản sửa đổi: ", "đã tra xong các Điều LTM, LDN; LTM và BLLĐ có sửa đổi năm 2025 nên case đặt ngày trước 01/01/2025; LDN đặt ngày trước 01/07/2025."),
]

PLAN2_TASKS = [
    ("1", "Khối dùng chung: truy vấn chuẩn, truy xuất lọc theo luật, ghi prompt và phản hồi vào trace", "Xong"),
    ("2", "Kiểm chứng 2 tầng ③: kiểm mã bằng code, NLI có câu trích, code kiểm câu trích", "Xong"),
    ("3", "Vòng sửa ⑤ và cấu hình B3 (kiểm chứng bằng công cụ, kiểu CRITIC)", "Xong"),
    ("4", "Động cơ tranh luận ② và cấu hình B2 (3 tác nhân × 2 vòng + tổng hợp)", "Xong"),
    ("5", "Kiểm thứ bậc luật ④: quy tắc cấp văn bản + truy xuất trong luật chuyên ngành", "Xong"),
    ("6", "B4 đủ 6 khối, cổng quyết định ⑥ và 4 biến thể ablation", "Xong"),
    ("7", "Dò τ và đường cong độ phủ – độ chính xác", "Xong"),
    ("8", "Sửa lỗi bảng tổng hợp khi đổi nhãn rồi đổi về", "Xong"),
    ("9", "Đo độ khớp giám khảo – người (CSV chấm mù, Cohen κ)", "Xong, chờ tác giả chấm tay"),
    ("10", "Chạy B2, B3, B4 trên dev và chọn τ (tag dev-v2, 20 case)", "Xong"),
    ("11", "Bộ chạy Gemini Batch API", "Bỏ: chênh lệch dưới 2 USD"),
]

REVIEW_FINDINGS = [
    ("Lỗi nghiêm trọng, mã có ngoặc vuông: ", "Gemini trả mã dạng [LTM2005_Dieu301], kho không nhận ra nên ở B1 chỉ 4/34 mã được nhận; bỏ ngoặc thì 34/34. Hậu quả là "
                                             "tầng ③ báo hầu hết mã không tồn tại và ④ gần như không chạy. Test giả không phát hiện vì dùng mã không ngoặc. Sửa ở bước đọc đầu ra chung "
                                             "cho mọi cấu hình, nên chạy lại cả B0, B1, B1+; đã thêm test hồi quy dùng dạng thật."),
    ("Prompt phản biện: ", "giao việc \"tìm dữ kiện còn thiếu\" trong khi chỉ một mục không rỗng là cổng từ chối, có nguy cơ B4 từ chối hàng loạt; đã viết lại để chỉ liệt kê dữ kiện quyết định."),
    ("Công bằng giữa các cấu hình: ", "bản tổng hợp thiếu câu nền \"chỉ dựa vào đoạn trích\" mà B1, B1+ có; đã bổ sung."),
    ("Rò rỉ: ", "prompt viết truy vấn liệt kê chủ đề gần trùng nhóm xung đột của bộ test; đã bỏ."),
    ("Tái lập: ", "ghi git_sha vào mỗi câu trả lời; chạy thử 3 case B4 bằng API thật trước khi chạy cả tập."),
]

# Kiểm từ results/dev-v2/*/scores.jsonl: (cấu hình, đúng/16, từ chối đúng/4, tổng/20, từ chối nhầm, Cit P, Cit R, F_claim, E1, lượt LLM TB)
DEV_RESULTS = [
    ("B0", "7", "0", "7", "0", "0,646", "0,656", "0,741", "4", "1,05"),
    ("B1", "10", "2", "12", "2", "0,893", "0,821", "0,935", "0", "1"),
    ("B1+", "9", "2", "11", "4", "0,875", "0,833", "0,972", "0", "3"),
    ("B2", "15", "1", "16", "0", "0,771", "0,812", "0,975", "0", "10"),
    ("B3", "10", "2", "12", "2", "0,893", "0,821", "0,935", "0", "1,8"),
    ("B4, τ = 0", "11", "3", "14", "4", "0,806", "0,875", "0,988", "0", "13"),
    ("B4, τ = 0,7", "11", "4", "15", "4", "0,806", "0,875", "0,988", "0", "13"),
]

TAU_CURVE = [
    ("0 – 0,6", "0,650", "0,846", "0,250", "0,250", "0,700"),
    ("0,7 – 1,0", "0,600", "0,917", "0,000", "0,250", "0,750"),
]

DEV_NOTES = [
    ("Xếp hạng: ", "B2 điểm cao nhất (16/20), B4 ở τ = 0,7 xếp sau (15/20). B4 dẫn ở từ chối đúng (4/4) nhưng từ chối nhầm 4/16 case trả lời được; "
                  "B2 không từ chối nhầm nhưng chỉ từ chối đúng 1/4."),
    ("Bịa trích dẫn: ", "B0 bịa mã ở 4 case; mọi cấu hình có RAG không bịa mã nào."),
    ("B3 trùng hệt B1: ", "bộ kiểm chứng không yêu cầu sửa case nào; trong B4, F_claim nội bộ gần như luôn 1,0 nên τ ít tác dụng (đường cong chỉ đổi ở một case)."),
    ("Giới hạn: ", "chỉ 20 case, chưa phải kết luận; đây là số liệu để chỉnh trên dev, không dùng làm kết quả của khoá luận."),
]

REPLAY = [  # phát lại bước kiểm chứng trên 16 câu B3 đã trả lời (6 sai, 10 đúng); results/verify-replay-2026-11-06
    ("Prompt cũ, thêm kết luận vào NLI", "1/6", "3/10"),
    ("Prompt mới, thêm kết luận vào NLI", "1/6", "1/10"),
    ("Prompt mới, không thêm kết luận (đã chọn)", "1/6", "0/10"),
]

SMOKE_V3 = [
    ("ld_mh_06", "Từ chối nhầm", "Đã trả lời"),
    ("ds_mh_03", "Từ chối nhầm", "Đã trả lời, nhưng F_claim 0,33 nên ở τ = 0,7 vẫn bị chặn"),
    ("cf_D5_2", "Từ chối nhầm", "④ hết báo xung đột, nhưng phản biện báo thiếu dữ kiện khác nên vẫn từ chối"),
    ("cf_L8_1", "Từ chối nhầm", "Chưa khắc phục: phản biện vẫn liệt kê quy định pháp luật"),
    ("ds_in_01, ld_in_01, dn_in_05", "Từ chối đúng", "Vẫn từ chối đúng"),
    ("tm_in_04", "Từ chối đúng ở τ = 0,7 (F_claim 0,67)", "Tụt: F_claim 1,0, phản biện không báo thiếu nên không còn bị chặn ở τ = 0,7"),
]

DECISIONS = [
    "Đóng băng tập khoá ngay, trước khi xem kết quả B2–B4 trên dev.",
    "Chọn τ = 0,7 theo quy tắc overall cao nhất, hoà lấy τ nhỏ hơn; sẽ xem lại khi có kết quả 28 case.",
    "Bỏ Batch API: tập khoá chạy bằng API thường trên tài khoản bật thanh toán (ước tính phần Gemini dưới 2 USD; free tier bị Google dùng nội dung để cải thiện sản phẩm).",
    "Mở rộng bộ test lên 150 case, tỉ lệ 30/40/40/40; chọn thêm 7 cặp xung đột, sau đó bỏ T5 vì không có đáp án chắc và bù một case.",
    "Không bổ sung Nghị định, Thông tư vào kho; ghi vào giới hạn của khoá luận.",
    "Giữ Gemini cho bộ kiểm chứng ③, chỉnh prompt và khai trung thực giới hạn; không dùng DeepSeek cho ③ vì đó là model giám khảo.",
]

PLAN_CHECK = [  # (tuần, kế hoạch, thực tế, đánh giá)
    ("13 (29/10–04/11)", "~30 case một bước; viết Chương 2", "30/30 case xong; Chương 2 dời sang tuần 14", "Chốt 50%"),
    ("14 (05–11/11)", "Thiếu căn cứ; tra sửa đổi LTM; Chương 2; chốt người học Luật", "Xong 05–06/11; Chương 2 mới là bản nháp", "Đúng tiến độ"),
    ("15 (12–18/11)", "Kiểm hợp lệ; chia tập; chạy B0, B1, B1+ trên dev", "Xong 05/11; chia lại 28/122 ngày 06/11", "Vượt 1 tuần"),
    ("16–17 (19/11–02/12)", "Người học Luật kiểm; Kế hoạch 2; đóng băng trước 30/11", "Xong 05–06/11", "Vượt 2–3 tuần"),
    ("17–19 (26/11–16/12)", "Cài B2, B3, B4; chỉnh trên dev", "Đã cài xong và chạy dev; đang chỉnh", "Vượt 3–4 tuần"),
]

RISKS = [
    ("Bộ kiểm chứng ③ yếu trên dev: phát lại 16 câu của B3 chỉ bắt được 1/6 câu sai",
     "Đã chỉnh prompt và sửa nguyên nhân từ chối nhầm trên dev; đo lại trên 28 case. Nếu không cải thiện thì báo cáo trung thực, phù hợp với nhận xét của bài NLLP 2026 rằng bước sửa cải thiện rất ít."),
    ("B4 từ chối nhầm 4/16 case trả lời được, độ phủ thấp",
     "Chạy thử sau khi chỉnh mới khắc phục được một phần và có một case thiếu căn cứ tụt; 8 case dev mới dùng để kiểm tra có khớp quá mức trên dev hay không; chỉnh một đợt, không chỉnh lặp lại."),
    ("Lỗi chỉ lộ trên dữ liệu thật (ví dụ mã có ngoặc vuông)",
     "Luôn chạy thử với đầu ra thật trước khi chạy cả tập; thêm test hồi quy dùng dạng thật."),
    ("Quota free tier: khoá chính chạm trần 500 lượt/ngày ngày 06/11",
     "Mọi lượt gọi được cache và chạy tiếp được; dùng khoá dự phòng cho dev; tập khoá chạy bằng tài khoản trả phí."),
    ("Chi phí giám khảo DeepSeek: số dư hiện tại không đủ cho tập khoá (ước tính 4,6–9,2 USD, đơn giá suy từ chênh lệch số dư)",
     "Nạp thêm trước khi chạy tập khoá; ghi số dư trước và sau lượt chấm dev-v3 để tính lại đơn giá; không chấm trong giờ cao điểm."),
    ("Thời gian chấm tập khoá dài (khoảng 31 giây mỗi lượt, ước tính 10–15 giờ)",
     "Chấm ngoài giờ cao điểm của DeepSeek (giá gấp đôi trong khung 08–11 và 13–17 giờ Việt Nam, thứ Hai đến thứ Sáu); bộ chấm chạy nối tiếp được khi dừng."),
    ("Nguồn case cha cho nhóm thiếu căn cứ gần cạn",
     "Bộ test đã đóng băng nên ít khả năng cần thêm; nếu phải thay thì xoá một dữ kiện khác của case cha đã dùng."),
    ("Kho là bản gốc, chưa hợp nhất sửa đổi, không có Nghị định (giới hạn đã khoanh vùng)",
     "Case đặt ngày trước ngày sửa đổi có hiệu lực; bộ test không phụ thuộc văn bản dưới luật, số liệu cần thiết ghi trong dữ kiện (chỉ 2/102 case nhắc Nghị định). Ghi vào giới hạn của khoá luận."),
    ("Làm song song DACNTT đến 21/11/2026",
     "Hạ tầng dùng chung; việc còn lại của tháng 11 ở KLTN chủ yếu là chạy dev và chấm tay."),
    ("Xác nhận cuối kỳ của GVHD trong 18–22/01/2027",
     "Gửi bản thảo sớm, hẹn lịch từ đầu tháng 1."),
]

ASKS = [
    "Em xin hẹn lịch gửi bản thảo đầy đủ và lịch ký xác nhận (18–22/01/2027) từ đầu tháng 1/2027; Thầy tiện nhận bản thảo qua mail hay ELIT?",
]
