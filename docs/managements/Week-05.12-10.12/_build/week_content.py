"""Nội dung báo cáo tiến độ 05/12 – 10/12/2026 (docx); dùng lại hằng số và lịch tuần của bộ giữa kỳ."""
import sys
from pathlib import Path

MID = Path(__file__).resolve().parents[2] / "Mid_Term" / "_build"
sys.path.insert(0, str(MID))

from content import ADVISOR, AFTER, STUDENT, WEEKS, fmt, week_range  # noqa: E402,F401

PERIOD = "05/12 – 10/12/2026"
REPORT_DATE = "10/12/2026"  # số liệu kiểm lại từ results/locked-v1, git log và docs/thesis ngày 10/12, 19:00
CURRENT_WEEK = 19  # tuần 19 theo kế hoạch: 10/12 – 16/12

# Lịch các tuần còn lại, cập nhật 10/12: (tuần, công việc)
WEEK_PLAN = {
    19: "Chạy nốt 2 ablation của tập kiểm thử cuối (b4_no_hierarchy, b4_no_gate); xoá dòng invalid_json và chạy lại; chấm 10 cấu hình bằng DeepSeek ngoài giờ cao điểm; sao lưu results và cache",
    20: "Chạy phân tích đăng ký trước (Kế hoạch 3) trên tập kiểm thử cuối; đọc tay các case dễ tranh cãi; phân tích lỗi E1–E5; điền phần tập kiểm thử cuối của Chương 5",
    21: "Viết Chương 6 (kết luận, hướng phát triển); rà lại Chương 1–5 và hình; gửi Thầy phần kết quả thực nghiệm",
    22: "Sửa Chương 1–6; dựng file docx theo template của Khoa; hoàn thiện phần đầu (tóm tắt, abstract, danh mục)",
    23: "Gửi bản thảo đầy đủ cho GVHD góp ý (trước 13/01)",
}


def weeks():
    """Trả lịch tuần của bộ giữa kỳ đã áp WEEK_PLAN (cùng định dạng tuple với content.WEEKS)."""
    return [(n, WEEK_PLAN.get(n, plan), done, pct, milestone, confirm)
            for n, plan, done, pct, milestone, confirm in WEEKS]


# results/locked-v1-run.log và answers.jsonl, kiểm 10/12 18:46: (cấu hình, thời gian chạy, số câu, lượt LLM TB mỗi câu)
LOCKED_RUN = [
    ("B0", "09/12 14:29 – 14:37", "122/122", "1,0"),
    ("B1", "09/12 14:37 – 15:32", "122/122", "1,0"),
    ("B1+", "09/12 15:32 – 17:15", "122/122", "2,9"),
    ("B2", "09/12 17:15 – 23:06 (nghỉ 19:28 – 20:48 vì lỗi 503)", "122/122", "10,0"),
    ("B3", "09/12 23:06 – 23:53", "122/122", "2,6"),
    ("B4", "09/12 23:53 – 10/12 01:51", "122/122", "13,0"),
    ("Bỏ tranh luận ②", "10/12 01:51 – 02:42", "122/122", "3,7"),
    ("Bỏ kiểm chứng ③", "10/12 02:42 – 02:52 và 13:58 – 14:58", "122/122", "11,2"),
    ("Bỏ thứ bậc ④", "10/12 14:58 – 18:46 (từ 15:42 gần như chỉ gặp lỗi 503)", "65/122", "12,7"),
    ("Bỏ cổng ⑥", "chưa chạy", "0/122", "—"),
]

LOCKED_RUN_NOTES = [
    ("Khoá Gemini trả phí: ", "Google vẫn chưa gỡ lỗi thanh toán OR_BACR2_59 (ticket mở 05/12, trả lời 07/12 là đang chuyển nhóm chuyên trách). "
                              "Đến hạn 09/12, em dùng phương án đã chốt hôm 05/12: một project Google Cloud khác đã bật thanh toán (nạp 150.000 đồng). "
                              "Vẫn là model gemini-3.1-flash-lite trên cùng endpoint, nên không phải chạy lại dev và cache dùng tiếp được."),
    ("Kiểm tra trước khi chạy: ", "script preflight (viết 05/12) đạt 6/6 mục ở cả hai lần chạy: cây mã sạch, tập kiểm thử cuối còn nguyên 122 case, cấu hình .env đúng, "
                                  "khoá Gemini gọi được, giám khảo đúng phiên bản dùng trên dev, số dư DeepSeek 10,9 USD."),
    ("Lỗi 503 của Gemini: ", "lỗi quá tải phía Google (\"high demand\"), không phải lỗi khoá hay hết quota. Lần 1 (19:28 ngày 09/12) hết sau khoảng 1 giờ; "
                             "lần 2 kéo dài từ 15:42 đến 18:46 ngày 10/12, 26 lần chạy lại chỉ thêm được 5 câu nên em dừng. "
                             "Em đã thêm vòng tự chờ 300 giây và chạy lại vào script, câu đã xong được giữ nguyên."),
    ("Toàn vẹn dữ liệu: ", "9 file kết quả đọc được, không có dòng hỏng hay case trùng; chỉ B0 có 2 câu trả về JSON hỏng (sẽ chạy lại trước khi chấm, theo quy trình). "
                           "Các biến thể ablation dùng chung kết quả tranh luận với B4 ở mọi case đã chạy, đúng thiết kế. "
                           "Mã thực nghiệm không đổi suốt lần chạy; các commit giữa chừng chỉ sửa tài liệu."),
]

# Tính bằng scoring.metrics.abstention_outcome trên answers.jsonl, không cần giám khảo:
# (cấu hình, từ chối đúng /33, FAR, từ chối nhầm /89, FRR)
LOCKED_ABSTAIN = [
    ("B0", "4/33", "0,879", "2/89", "0,022"),
    ("B1", "11/33", "0,667", "9/89", "0,101"),
    ("B1+", "12/33", "0,636", "10/89", "0,112"),
    ("B2", "15/33", "0,545", "2/89", "0,022"),
    ("B3", "12/33", "0,636", "12/89", "0,135"),
    ("B4, τ = 0", "24/33", "0,273", "10/89", "0,112"),
    ("Bỏ tranh luận ②", "12/33", "0,636", "13/89", "0,146"),
    ("Bỏ kiểm chứng ③", "24/33", "0,273", "18/89", "0,202"),
]

LOCKED_NOTES = [
    ("Tập kiểm thử cuối: ", "122 case chưa từng dùng để chỉnh: 24 một bước, 32 nhiều bước, 33 xung đột luật, 33 thiếu căn cứ (phải từ chối). "
                   "Bảng chỉ dùng nhãn \"phải từ chối hay không\" của case nên tính được ngay; độ chính xác lập luận, trích dẫn và F_claim cần giám khảo nên chưa có."),
    ("B4 từ chối đúng nhiều nhất: ", "24/33 ca thiếu căn cứ (FAR 0,273), gấp đôi B1, B1+, B3 (11–12/33) và hơn B2 (15/33). "
                                     "Đổi lại B4 từ chối nhầm 10/89 ca trả lời được, trong khi B2 chỉ 2/89."),
    ("Bỏ tranh luận thì mất phần lớn tác dụng: ", "FAR trở về 0,636, bằng B1+ và B3, giống kết luận trên dev rằng tranh luận là khối đóng góp chính."),
    ("Bỏ kiểm chứng ③: ", "FAR giữ nguyên 0,273 nhưng từ chối nhầm tăng từ 10 lên 18/89. Trên dev, ③ chỉ thêm 1 case; trên tập kiểm thử cuối có thể ③ đóng góp nhiều hơn, cần chờ số liệu chấm."),
    ("Chưa kết luận: ", "B0 còn 2 câu JSON hỏng (đang tính là đã trả lời); chưa có độ chính xác nên chưa so được H1–H4. Kết luận chính thức lấy từ phân tích đăng ký trước sau khi chấm."),
]

# results/dev-v3 (đã báo cáo 20/11) đặt cạnh số sơ bộ tập kiểm thử cuối: (cấu hình, dev đúng /28, dev FAR, tập kiểm thử cuối FAR, tập kiểm thử cuối FRR)
DEV_VS_LOCKED = [
    ("B0", "11", "0,714", "0,879", "0,022"),
    ("B1", "16", "0,429", "0,667", "0,101"),
    ("B1+", "15", "0,429", "0,636", "0,112"),
    ("B2", "24", "0,429", "0,545", "0,022"),
    ("B3", "16", "0,429", "0,636", "0,135"),
    ("B4, τ = 0", "24", "0,143", "0,273", "0,112"),
]

THESIS_POINTS = [
    ("Cấu trúc 6 chương như báo cáo DACNTT: ", "tổng quan đề tài; tổng quan tài liệu; cơ sở lý thuyết; phân tích và thiết kế khung; thực nghiệm và đánh giá; kết luận. "
                                              "Hướng dẫn trình bày của trường cho phép số chương linh hoạt."),
    ("Nháp đã có: ", "Chương 1 (khoảng 3.000 chữ), Chương 2 (4.600), Chương 3 (3.400, có mục kiểm định thống kê), Chương 4 (6.400, 4 bảng), "
                     "khung Chương 5 (3.700; phần bộ dữ liệu, phương pháp, độ tin cậy bộ chấm, kết quả dev đã viết, phần tập kiểm thử cuối để trống), "
                     "phần đầu (lời cảm ơn, cam đoan, tóm tắt, abstract, danh mục; khoảng 2.000 chữ). Tổng khoảng 23.000 chữ nháp."),
    ("Hình: ", "hình 4.1 (kiến trúc khung thực nghiệm) và 4.2 (luồng sáu khối của B4) vẽ bằng draw.io, theo phong cách sơ đồ của báo cáo DACNTT."),
    ("Tài liệu tham khảo: ", "danh mục chung theo APA, chia văn bản quy phạm pháp luật và tài liệu. Em đã tra lại trên trang nhà xuất bản, ACL Anthology, NeurIPS Proceedings và Crossref "
                             "toàn bộ thông tin thư mục và số liệu trích của Chương 2; tất cả khớp, thêm DOI; sửa một chỗ chênh lệch của CRAG ghi nhầm phần trăm thành điểm phần trăm."),
    ("Kiểm trùng với báo cáo DACNTT (đã nộp Turnitin 27/11): ", "viết script so chuỗi 8 từ. Chương 1 trùng 3,7% (chủ yếu tên chương và tiêu đề mục do dùng cùng khung), "
                                                               "Chương 2–5 dưới 0,5%, phần đầu tự viết 2,6% (phần cam đoan theo mẫu bắt buộc của trường)."),
]

DECISIONS = [
    "Khoá luận theo cấu trúc 6 chương như báo cáo DACNTT; hình vẽ bằng draw.io theo phong cách sơ đồ DACNTT.",
    "Không đổi model chính sang model rẻ hơn: chênh lệch chi phí chỉ khoảng 1 USD, còn đổi model thì phải chạy lại toàn bộ dev.",
    "Nếu đến 09/12 Google chưa gỡ lỗi thanh toán thì dùng khoá của project Google Cloud khác đã bật thanh toán, giữ nguyên model và endpoint (đã thực hiện 09/12).",
    "Giữ nguyên hai điểm review để lại (cổng ⑥ không chặn câu còn lỗi trích dẫn chưa sửa; E4 không xét chiều xung đột) và khai trong khoá luận.",
    "Ghi đề tài chỉ kiểm chứng độc lập \"một phần\": tra Điều độc lập với luồng sinh câu trả lời, nhưng phán xét NLI vẫn do Gemini.",
    "Năm của bài hội nghị ghi theo năm đăng (Self-RAG, CRITIC, tranh luận đa tác nhân: 2024), thống nhất với báo cáo DACNTT.",
]

PLAN_CHECK = [  # (tuần, kế hoạch cập nhật 20/11, thực tế, đánh giá)
    ("16 (19–25/11)", "Kết thúc DACNTT; bật thanh toán Gemini; nạp DeepSeek; script kiểm tra trước khi chạy",
     "DACNTT xong (nộp 27/11); thanh toán Gemini bị chặn; nạp DeepSeek và viết script ngày 05/12", "Trễ khoảng 10 ngày"),
    ("17 (26/11–02/12)", "Chạy tập kiểm thử cuối 10 cấu hình × 122 case", "Chưa chạy được vì chưa có khoá trả phí; không có phiên làm việc", "Trễ"),
    ("18 (03–09/12)", "Hoàn tất chấm; sao lưu; đọc tay case dễ tranh cãi",
     "Có khoá trả phí 09/12, bắt đầu chạy tập kiểm thử cuối; viết Chương 1, 3, 4, khung Chương 5, phần đầu", "Thực nghiệm trễ khoảng 2 tuần; phần viết sớm"),
    ("19 (10–16/12)", "Phân tích đăng ký trước, lỗi E1–E5, biểu đồ", "Tập kiểm thử cuối 8/10 cấu hình (1.041/1.220 câu); dừng vì lỗi 503 của Gemini", "Đang làm"),
]

RISKS = [
    ("Gemini quá tải (lỗi 503) làm tập kiểm thử cuối dừng nhiều giờ; còn 57 câu của bỏ thứ bậc ④ và 122 câu của bỏ cổng ⑥",
     "Lỗi tạm thời của Google, không đổi model hay khoá. Script tự chờ và chạy lại, giữ câu đã xong. Chạy vào buổi tối và ban đêm (đêm 09–10/12 không gặp lỗi). Phần còn lại khoảng 1,5–2 giờ nếu không lỗi."),
    ("Chưa chấm tập kiểm thử cuối nên chưa có độ chính xác và chưa kiểm định được H1–H4",
     "Chấm ngay sau khi đủ 10 cấu hình, ngoài giờ cao điểm của DeepSeek (khoảng 13 giờ, chạy nối tiếp được). Số dư 10,9 USD đủ cho ước tính 7,1 USD; nếu đơn giá ở cận trên thì nạp thêm khoảng 1 USD."),
    ("Kết quả và cache chỉ nằm trên một máy, chưa sao lưu; tập kiểm thử cuối chỉ chạy một lần",
     "Sao lưu results và .cache ra ngoài repo ngay sau khi chạy xong, trước khi chấm."),
    ("Kết quả tập kiểm thử cuối có thể không ủng hộ H2, H3 (trên dev, ③ và ④ gần như không có tác dụng)",
     "Phép thử đã đăng ký trước, không đổi theo kết quả. Báo cáo trung thực, kể cả khi kết quả ngược kỳ vọng."),
    ("Khoá luận kế thừa DACNTT nên dễ trùng với báo cáo DACNTT đã nộp Turnitin",
     "Viết mới, chỉ theo khung chương; tóm tắt và trích dẫn phần kế thừa; chạy kiểm trùng trước khi giao mỗi chương."),
    ("Thời gian còn khoảng 6 tuần; GVHD xác nhận trong 18–22/01/2027",
     "Phần lớn khoá luận đã có nháp. Gửi Thầy phần kết quả ở tuần 21 và bản thảo đầy đủ trước 13/01."),
]

ASKS = [
    "Em xin phép gửi Thầy bảng kết quả chấm đầy đủ của tập kiểm thử cuối ngay khi chấm xong (dự kiến tuần 19–20), trước khi viết phần kết quả của Chương 5.",
    "Em xin hẹn lịch gửi bản thảo đầy đủ (trước 13/01/2027) và lịch ký xác nhận (18–22/01/2027); Thầy tiện nhận bản thảo qua mail hay ELIT?",
]
