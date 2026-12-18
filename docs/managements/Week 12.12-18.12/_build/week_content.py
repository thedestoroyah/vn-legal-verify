"""Nội dung báo cáo tiến độ 12/12 – 18/12/2026 (docx); dùng lại hằng số và lịch tuần của bộ giữa kỳ."""
import sys
from pathlib import Path

MID = Path(__file__).resolve().parents[2] / "Mid_Term" / "_build"
sys.path.insert(0, str(MID))

from content import ADVISOR, AFTER, STUDENT, WEEKS, fmt, week_range  # noqa: E402,F401

PERIOD = "12/12 – 18/12/2026"
REPORT_DATE = "18/12/2026"  # số liệu kiểm lại từ results/locked-v1, results/locked-v1-x, git log và docs/thesis ngày 18/12; kho mã và kết quả không đổi sau 14/12 05:10
CURRENT_WEEK = 20  # 18/12 thuộc tuần 20 theo kế hoạch (17/12 – 23/12); nội dung báo cáo là kết quả của tuần 19 (10/12 – 16/12)

# Lịch các tuần còn lại, cập nhật 18/12: (tuần, công việc)
WEEK_PLAN = {
    20: "Viết kết quả Kế hoạch 4 (tách tranh luận khỏi truy xuất) vào Chương 5–6 và phần đầu; lập kế hoạch cho việc làm thêm tiếp theo (mô hình sinh thứ hai cho B1, B2, B4) để duyệt trước khi chạy",
    21: "Chạy mô hình sinh thứ hai theo kế hoạch được duyệt (B4 v2 chỉ làm nếu còn thời gian, không kịp thì giữ ở hướng phát triển); gửi Thầy phần kết quả thực nghiệm (Chương 5–6)",
    22: "Duyệt và sửa Chương 1–6 theo kết quả làm thêm; dựng file docx theo template của Khoa; điền chi phí Gemini thực tế; hoàn thiện phần đầu",
    23: "Gửi bản thảo đầy đủ cho GVHD góp ý (trước 13/01)",
}


def weeks():
    """Trả lịch tuần của bộ giữa kỳ đã áp WEEK_PLAN (cùng định dạng tuple với content.WEEKS)."""
    return [(n, WEEK_PLAN.get(n, plan), done, pct, milestone, confirm)
            for n, plan, done, pct, milestone, confirm in WEEKS]


# results/locked-v1-run.log, kiểm 18/12: (cấu hình, thời gian chạy, số câu, lượt LLM TB mỗi câu)
LOCKED_RUN = [
    ("Bỏ thứ bậc ④", "10/12 14:58 – 18:46 (65 câu, gặp lỗi 503); 11/12 00:59 – 01:37 (57 câu)", "122/122", "12,6"),
    ("Bỏ cổng ⑥", "11/12 01:37 – 02:59", "122/122", "13,0"),
    ("Cả 10 cấu hình", "09/12 14:28 – 11/12 02:59 (chạy thực khoảng 18 giờ)", "1.220/1.220", "7,1"),
]

LOCKED_RUN_NOTES = [
    ("Chạy xong 11/12 lúc 02:59: ", "tập kiểm thử (122 case chưa từng dùng để chỉnh, trước đây em gọi là tập kiểm thử cuối) có đủ 10 cấu hình, tổng 8.660 lượt gọi logic. "
                                     "Tên trong khoá luận là \"tập kiểm thử\" (122 case) và \"tập phát triển\" (28 case); báo cáo này dùng cùng tên."),
    ("Hai câu của B0 trả về rỗng: ", "không phải JSON hỏng như em ghi ở báo cáo trước. Gemini trả nội dung rỗng với finish_reason = content_filter (RECITATION), tức bộ lọc chống chép nguyên văn "
                                     "chặn khi B0, không có văn bản tham chiếu, đọc lại điều luật từ trí nhớ. Chạy lại ở temperature 0 vẫn bị chặn nên em giữ nguyên: tính là đã trả lời và sai (nhóm lỗi Khác), và nêu đúng nguyên nhân ở Chương 5."),
    ("Kiểm toàn vẹn: ", "10 file kết quả đọc được, không dòng hỏng, không case trùng; vết tranh luận của ba ablation có tranh luận (bỏ kiểm chứng, bỏ thứ bậc, bỏ cổng) trùng với B4 ở cả 122 case, "
                        "nên chênh lệch giữa B4 và chúng chỉ do khối bị tắt. Kết quả và cache được sao lưu ra ngoài repo trước khi chấm, sau khi chấm và sau Kế hoạch 4."),
]

SCORING_NOTES = [
    ("Chấm điểm: ", "22:25 ngày 12/12 đến 02:40 ngày 13/12, ngoài giờ cao điểm của DeepSeek. Cả 10 cấu hình, không có lượt chấm hỏng, mọi dòng cùng một phiên bản giám khảo. "
                    "Chi phí chấm 5,53 USD (số dư 12,9 → 7,37 USD)."),
    ("Sơ suất vận hành: ", "hai tiến trình chấm giống nhau (hai cửa sổ làm việc cùng mở) chạy song song và cùng ghi vào một file, nên 976/1.220 câu có hai dòng chấm. "
                           "Em giữ dòng ghi sau, đúng quy tắc có sẵn của bộ chấm; dùng dòng đầu thì các chỉ số lệch dưới 0,015 và không kết luận nào đổi. "
                           "Em đã khai trong Chương 5 và thêm bước kiểm tra tiến trình đang chạy trước khi chạy hay chấm."),
    ("Điều rút ra từ sự cố: ", "trong 639 cặp chấm đôi của câu đã trả lời ở ca trả lời được, nhãn đúng/sai của suy luận chỉ lệch 3 cặp (0,5%), còn F_claim lệch 119 cặp (18,6%). "
                               "Đây là số đo độ ổn định của giám khảo khi chấm lại: nhãn suy luận gần như không đổi, nhãn từng mệnh đề dao động nhiều hơn."),
]

# results/locked-v1/analysis/analysis.md: (cấu hình, ok [CI 95%], FAR, FRR, F_claim, lượt LLM TB)
LOCKED_RESULTS = [
    ("B0 Direct", "0,295 [0,208; 0,385]", "0,879", "0,022", "0,609", "1,0"),
    ("B1 RAG", "0,557 [0,471; 0,642]", "0,667", "0,101", "0,894", "1,0"),
    ("B1+ tự phản tỉnh", "0,590 [0,508; 0,675]", "0,636", "0,112", "0,919", "2,9"),
    ("B2 tranh luận", "0,770 [0,699; 0,841]", "0,545", "0,022", "0,918", "10,0"),
    ("B3 kiểm chứng bằng công cụ", "0,574 [0,488; 0,658]", "0,636", "0,135", "0,938", "2,6"),
    ("B4 (τ = 0)", "0,803 [0,736; 0,867]", "0,273", "0,112", "0,944", "13,0"),
    ("Bỏ tranh luận ②", "0,574 [0,488; 0,658]", "0,636", "0,146", "0,939", "3,7"),
    ("Bỏ kiểm chứng ③", "0,746 [0,661; 0,828]", "0,273", "0,202", "0,925", "11,2"),
    ("Bỏ thứ bậc ④", "0,811 [0,744; 0,874]", "0,273", "0,112", "0,950", "12,6"),
    ("Bỏ cổng ⑥", "0,779 [0,712; 0,846]", "0,515", "0,034", "0,941", "13,0"),
]

# Bốn phép thử chính, Holm trên 4 p, α = 0,05: (mã, so sánh, chênh lệch [CI 95%], p Holm, kết luận)
HYPOTHESES = [
    ("H1", "B2 hơn B1 (ca trả lời được, n = 89)", "0,888 so với 0,640; +0,247 [0,130; 0,366]", "0,0013", "Ủng hộ"),
    ("H2", "B3 giảm mệnh đề có vấn đề so với B1+ (n = 76)", "0,276 so với 0,263; +0,013 [−0,054; 0,081]", "1,0", "Chưa đủ bằng chứng"),
    ("H3", "B4 hơn bỏ thứ bậc ④ ở nhóm xung đột (n = 33)", "0,818 so với 0,848; −0,030 [−0,097; 0,000]", "1,0", "Chưa đủ bằng chứng"),
    ("H4", "B4 trả lời ít hơn bỏ cổng ⑥ ở ca thiếu căn cứ (n = 33)", "0,273 so với 0,515; −0,242 [−0,394; −0,091]", "0,023", "Ủng hộ một phần"),
]

HYPOTHESIS_NOTES = [
    ("H1 ủng hộ: ", "B2 hơn B1 ở 25 cụm, thua ở 5. Thăm dò: bỏ tranh luận khỏi B4 làm ok giảm 0,230 (29/5 cụm), là khối đóng góp lớn nhất."),
    ("H2 chưa đủ bằng chứng: ", "kiểm chứng bằng công cụ của B3 không giảm được mệnh đề có vấn đề so với B1+. Vòng sửa của B3 chạy ở 27/122 câu và sửa đúng 1 câu."),
    ("H3 chưa đủ bằng chứng: ", "khối thứ bậc ④ gần như không đổi kết quả (−0,008). B4 còn thua B2 ở nhóm xung đột (0,818 so với 0,939) vì 5/6 case sai là từ chối nhầm; thăm dò, p = 0,125."),
    ("H4 ủng hộ một phần: ", "cổng ⑥ giảm tỉ lệ trả lời ở ca thiếu căn cứ từ 51,5% xuống 27,3%. Điều kiện giữ độ phủ không đạt: ở ca trả lời được B4 đạt 0,888 so với 0,966 khi bỏ cổng (cận trên CI 0,138 > 0,10 đã đặt trước)."),
    ("B4 so với B2: ", "tổng thể B4 0,803, B2 0,770 (ok trên cả 122 case). Ở ca trả lời được, B4 0,831 thấp hơn B2 0,888 (1/6 cụm, p = 0,125, thăm dò). Ưu thế của B4 nằm gần hết ở nhóm thiếu căn cứ (0,727 so với 0,455)."),
    ("Độ vững: ", "em đọc tay 9 case dễ tranh cãi và 10 case B2 sai, không case nào cần sửa nhãn hay điểm; bỏ 9 case dễ tranh cãi khỏi phép thử thì H1–H4 giữ nguyên kết luận."),
]

# Ablation: ok trên cả 122 case, B4 − cấu hình bỏ khối (thăm dò)
ABLATION = [
    ("Bỏ tranh luận ②", "0,574", "+0,230 [0,136; 0,325]", "29/5"),
    ("Bỏ kiểm chứng ③", "0,746", "+0,057 [0,000; 0,121]", "7/2"),
    ("Bỏ thứ bậc ④", "0,811", "−0,008 [−0,025; 0,000]", "0/1"),
    ("Bỏ cổng ⑥", "0,779", "+0,025 [−0,034; 0,081]", "8/5"),
]

# results/locked-v1-x/extra.md: Kế hoạch 4, ok trên ca trả lời được, Holm trên 2 p
EXTRA = [
    ("X1", "B2 so với b1_wide (đóng góp riêng của tranh luận)", "0,888 so với 0,843; +0,045 [0,011; 0,091]", "4/0", "0,125", "Không đạt"),
    ("X2", "b1_wide so với B1 (đóng góp của đọc rộng)", "0,843 so với 0,640; +0,202 [0,092; 0,310]", "22/5", "0,003", "Đạt"),
]

# ok theo nhóm case (analysis.md; b1_wide ở results/locked-v1-x): (cấu hình, một bước, nhiều bước, xung đột, thiếu căn cứ, toàn tập)
EXTRA_GROUPS = [
    ("B1", "0,792", "0,594", "0,576", "0,333", "0,557"),
    ("b1_wide", "0,958", "0,719", "0,879", "0,242", "0,680"),
    ("B2", "0,958", "0,781", "0,939", "0,455", "0,770"),
    ("B4", "1,000", "0,719", "0,818", "0,727", "0,803"),
]

EXTRA_NOTES = [
    ("Câu hỏi: ", "B2 và B4 hơn B1 nhờ tranh luận hay nhờ đọc gấp đôi số Điều (7,8 so với 3,6)? Em thêm cấu hình b1_wide: RAG một lượt, prompt của B1, nhưng được cấp đúng tập đoạn trích mà ba tác nhân của B2 đã truy xuất. "
                  "Kế hoạch được duyệt trước khi chạy (14/12 02:13), cách đọc kết quả chốt trước. Đây là phân tích bổ sung chạy sau khi đã thấy kết quả tập kiểm thử, ngoài đăng ký trước, và khoá luận sẽ khai riêng."),
    ("Chạy: ", "cả 122 câu đọc đúng tập Điều của B2, 0 câu hỏng, 122 lượt Gemini thật; chấm 176 lượt, không lỗi, một tiến trình. Trên tập phát triển (28 case) chỉ để kiểm công cụ, không chỉnh gì."),
    ("Đọc rộng giúp rõ (X2): ", "b1_wide hơn B1 +0,202 (22/5 cụm). Khoảng 80% mức B2 hơn B1 ở ca trả lời được đến từ việc đọc gấp đôi số Điều."),
    ("Không phát hiện đóng góp riêng của tranh luận (X1): ", "B2 hơn b1_wide +0,045, p Holm 0,125; theo quy tắc đã chốt (chênh lệch dưới 0,05) là không đạt. Khoảng tin cậy của hiệu này không chứa 0 nhưng kiểm định dấu chỉ có 4 cụm lệch."),
    ("Ở ca thiếu căn cứ, tranh luận vẫn hơn: ", "0,455 so với 0,242 của b1_wide; FAR của b1_wide 0,758, cao hơn cả B1 (0,667). Đọc rộng không giúp từ chối."),
    ("Hệ quả: ", "H1 vẫn ủng hộ nhưng diễn giải đổi: phần lớn do truy xuất. Chương 5–6 phải viết lại phần này. Hạn chế: b1_wide dùng prompt B1, còn bước tổng hợp của B2 dùng câu vai \"tổng hợp\", nên X1 gộp cả khác biệt đó."),
]

THESIS_POINTS = [
    ("Đủ nháp 6 chương, phần đầu và tài liệu tham khảo: ", "khoảng 33.000 chữ (Chương 1 3.100, Chương 2 4.600, Chương 3 3.400, Chương 4 6.500, Chương 5 10.400, Chương 6 2.000, phần đầu 2.400, tài liệu tham khảo 800). Trước đó là khoảng 23.000 chữ."),
    ("Chương 5 đã điền kết quả tập kiểm thử (13/12): ", "Bảng 5.6–5.16 và Hình 5.1–5.5; khai sự cố chấm trùng, nguyên nhân hai câu RECITATION của B0, và các quyết định về cách tính."),
    ("Chương 6 nháp (14/12): ", "kết quả theo 5 mục tiêu, trả lời bốn câu hỏi nghiên cứu, hạn chế, bảy hướng phát triển."),
    ("Phần đầu: ", "thêm câu kết quả ở tóm tắt và abstract, cập nhật danh mục hình và bảng; thống nhất tên \"tập kiểm thử\", \"tập phát triển\"; sửa câu hỏi nghiên cứu RQ2 cho khớp cách cài đặt (mỗi tác nhân tự truy xuất)."),
    ("Kiểm trùng 8 từ với báo cáo DACNTT (đã nộp Turnitin): ", "Chương 5 trùng 0,1%, Chương 6 1,9%, Chương 1 3,6% (tiêu đề chương và mục do dùng cùng khung), phần đầu 10,9% (toàn bộ ở lời cam đoan theo mẫu bắt buộc của Khoa)."),
    ("Chưa làm: ", "viết kết quả Kế hoạch 4 vào Chương 5–6 và phần đầu; duyệt lại Chương 1–6; dựng file docx. Còn hai chỗ chờ em điền thông tin (chi phí Gemini thực tế, tên người học Luật ở lời cảm ơn)."),
    ("Mã nguồn: ", "358 bài kiểm thử tự động đạt (trước 353); Kế hoạch 4 thêm cấu hình b1_wide và mô-đun phân tích bổ sung, mười cấu hình cũ không đổi hành vi."),
]

DECISIONS = [
    "Giữ nguyên hai câu RECITATION của B0 (11/12): không chạy lại, tính là đã trả lời và sai, nêu đúng nguyên nhân ở Chương 5.",
    "Giữ dòng chấm ghi sau ở 976 câu chấm đôi và khai trong Chương 5 (phương án giữ nguyên, không chấm lại).",
    "Dùng tên \"tập kiểm thử\" (122 case) và \"tập phát triển\" (28 case) trong khoá luận.",
    "Làm thêm thực nghiệm bổ sung khi khoá luận xong sớm, khai riêng, không thay số đăng ký trước; việc đầu tiên là tách tranh luận khỏi truy xuất (Kế hoạch 4, duyệt 14/12).",
    "Dời việc duyệt Chương 1–6 và dựng docx sang sau các việc làm thêm, vì làm thêm thì phải viết lại và duyệt lại; vẫn giữ B4 v2 trong kế hoạch, chỉ bỏ nếu không kịp thời gian.",
]

PLAN_CHECK = [  # (tuần, kế hoạch, thực tế, đánh giá)
    ("17 (26/11–02/12)", "Chạy tập kiểm thử 10 cấu hình × 122 case (lịch 20/11)",
     "Chạy 09/12 – 11/12, xong 10/10 lúc 02:59 ngày 11/12 (chờ khoá Gemini trả phí)", "Xong, trễ khoảng 2 tuần"),
    ("18 (03–09/12)", "Chấm điểm; sao lưu; đọc tay case dễ tranh cãi",
     "Chấm 12–13/12, sao lưu 3 mốc; đọc tay 9 case dễ tranh cãi và 10 case B2 sai (13/12)", "Xong, trễ khoảng 1 tuần"),
    ("19 (10–16/12)", "Chạy nốt 2 ablation; chấm 10 cấu hình; sao lưu",
     "Ablation xong 11/12; chấm xong 13/12; JSON rỗng của B0 xác định là RECITATION", "Xong"),
    ("20 (17–23/12)", "Phân tích đăng ký trước; lỗi E1–E5; phần kết quả Chương 5",
     "Phân tích tối 13/12; Chương 5 đủ kết quả 13/12; làm thêm Kế hoạch 4 (14/12)", "Làm trước 1 tuần"),
    ("21 (24–30/12)", "Chương 6; rà Chương 1–5; gửi Thầy kết quả",
     "Chương 6 nháp 14/12; chưa rà lại Chương 1–5, chưa gửi Thầy", "Làm trước một phần"),
    ("22 (31/12–06/01)", "Sửa Chương 1–6; dựng docx; phần đầu",
     "Phần đầu đã có nội dung và kết quả; chưa dựng docx", "Làm trước một phần"),
]

RISKS = [
    ("Kế hoạch 4 thu hẹp vai trò của tranh luận ở ca trả lời được; Chương 5–6 phải viết lại phần diễn giải H1 và câu hỏi nghiên cứu chính",
     "Báo cáo trung thực, khai là phân tích bổ sung ngoài đăng ký trước. Điểm còn lại của khung là cổng từ chối: B4 trả lời nhầm 27,3% ca thiếu căn cứ, B2 54,5%."),
    ("B4 không hơn B2 ở ca trả lời được; khối ③ đóng góp ít, khối ④ không đóng góp. Hội đồng có thể hỏi khung hơn tranh luận đa tác nhân ở đâu",
     "Trình bày thẳng bảng từ chối và ablation; ghi điểm yếu đã biết (③ model tự kiểm, ④ không tác dụng, từ chối nhầm 10/89) vào hạn chế và hướng B4 v2."),
    ("Sơ suất chấm trùng làm 976/1.220 câu có hai dòng chấm",
     "Đã khai trong Chương 5, đo được ảnh hưởng (lệch dưới 0,015, kết luận không đổi); đã thêm bước kiểm tiến trình trước khi chạy hay chấm."),
    ("Giám khảo chỉ là một mô hình; độ khớp người – máy mới đo trên tập phát triển (κ 0,64 ở câu trả lời)",
     "Đã đo độ ổn định khi chấm lại trên tập kiểm thử (nhãn suy luận lệch 0,5%). Chấm tay một mẫu tập kiểm thử hoặc dùng giám khảo thứ hai là việc làm thêm nếu còn thời gian."),
    ("Còn 5 tuần đến hạn nộp 23/01/2027 mà chưa duyệt Chương 1–6 và chưa dựng docx; việc làm thêm có thể kéo trễ việc viết",
     "Mỗi việc làm thêm có kế hoạch riêng, duyệt trước khi chạy; B4 v2 chỉ làm nếu còn thời gian. Mốc cứng: bản thảo đầy đủ trước 13/01, Thầy ký 18–22/01."),
    ("Kết quả và cache chỉ nằm trên một máy; số dư DeepSeek 7,37 USD (13/12), chưa đọc lại sau lượt chấm của Kế hoạch 4",
     "Đã sao lưu ra ngoài repo ở ba mốc. Đọc lại số dư và nạp thêm trước khi chạy việc làm thêm."),
]

ASKS = [
    "Em xin phép gửi Thầy phần kết quả thực nghiệm (Chương 5 và 6) ở tuần 21, sau khi em viết xong phần Kế hoạch 4 vào đó.",
    "Em xin hẹn lịch gửi bản thảo đầy đủ (trước 13/01/2027) và lịch ký xác nhận (18–22/01/2027); Thầy tiện nhận bản thảo qua mail hay ELIT?",
]
