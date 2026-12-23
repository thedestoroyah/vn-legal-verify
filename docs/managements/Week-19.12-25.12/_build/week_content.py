"""Nội dung báo cáo tiến độ 19/12 – 25/12/2026 (docx); dùng lại hằng số và lịch tuần của bộ giữa kỳ."""
import sys
from pathlib import Path

MID = Path(__file__).resolve().parents[2] / "Mid_Term" / "_build"
sys.path.insert(0, str(MID))

from content import AFTER, WEEKS, week_range  # noqa: E402,F401

CURRENT_WEEK = 21  # 25/12 thuộc tuần 21 (24/12 – 30/12); nội dung là kết quả tuần 20 (17/12 – 23/12), số liệu đến 23/12

# Lịch các tuần còn lại, cập nhật 23/12: (tuần, công việc)
WEEK_PLAN = {
    21: "Viết kết quả thí nghiệm k = 11 và lần chấm lại vào khoá luận (mục 5.4, 5.9, 5.10, Chương 6); đọc lại toàn bộ bản thảo; gửi Thầy Chương 5–6",
    22: "Sửa Chương 1–6 theo góp ý; kiểm file docx bằng Word; chấm tay 30 câu của tập kiểm thử nếu kịp; chuẩn bị source_code và readme.txt; làm slide bảo vệ",
    23: "Gửi bản thảo đầy đủ cho GVHD góp ý (trước 13/01)",
}


def weeks():
    """Trả lịch tuần của bộ giữa kỳ đã áp WEEK_PLAN (cùng định dạng tuple với content.WEEKS)."""
    return [(n, WEEK_PLAN.get(n, plan), done, pct, milestone, confirm)
            for n, plan, done, pct, milestone, confirm in WEEKS]


TERMS = ("Cách gọi trong báo cáo này theo khoá luận: \"tình huống\" (trước là case), \"tỉ lệ xử lý đúng\" (trước là ok: trả lời đúng hoặc từ chối đúng), "
         "\"thiếu dữ kiện\" (trước là thiếu căn cứ), \"B1 đọc rộng\" (trước là b1_wide: RAG một lượt đọc đúng tập đoạn trích mà ba tác nhân của B2 truy xuất).")

M2_SETUP = [
    ("Câu hỏi: ", "các kết luận chính có phụ thuộc vào Gemini không? Em chạy lại B1, B1 đọc rộng, B2 và B4 trên 122 tình huống của tập kiểm thử bằng gpt-oss-120b (mô hình trọng số mở của OpenAI, gọi qua DeepInfra). "
                  "Prompt, bộ truy xuất, k, τ và tập tình huống giữ nguyên. Bốn phép so sánh M1–M4 và cách đọc được chốt trước khi chạy."),
    ("Chạy: ", "21:23 ngày 21/12 đến 14:21 ngày 22/12, đủ 122/122 câu ở cả bốn cấu hình, không câu nào hỏng định dạng. Chi phí khoảng 0,34 USD."),
    ("Chấm: ", "chiều tối 22/12 bằng DeepSeek, không lượt nào lỗi, tốn 1,92 USD. Nhà cung cấp đã cập nhật mô hình giám khảo trong khoảng 14/12–21/12 và không cho chọn lại bản cũ. "
               "Bốn cấu hình này cùng chấm bằng bản mới nên so với nhau được."),
]

# results/locked-m2/model2.md: (mã, so sánh, giá trị; chênh lệch [CI 95%], cụm A/B, p Holm, kết luận, trên Gemini)
M2_TESTS = [
    ("M1", "B2 với B1, trả lời được", "0,584 và 0,506; +0,079 [−0,048; 0,202]", "19/13", "0,754", "Chưa lặp lại", "+0,247"),
    ("M2", "B2 với B1 đọc rộng, trả lời được", "0,584 và 0,618; −0,034 [−0,129; 0,054]", "7/10", "0,754", "Không đạt", "+0,045"),
    ("M3", "B1 đọc rộng với B1, trả lời được", "0,618 và 0,506; +0,112 [−0,011; 0,233]", "21/11", "0,331", "Chưa lặp lại", "+0,202"),
    ("M4", "B4 với B2, tỉ lệ trả lời khi thiếu dữ kiện", "0,424 và 0,727; −0,303 [−0,455; −0,152]", "0/10", "0,008", "Đạt", "−0,273"),
]

# (cấu hình; xử lý đúng toàn tập, trả lời khi thiếu dữ kiện, từ chối nhầm) × (Gemini, gpt-oss)
M2_BOTH = [
    ("B1", "0,557", "66,7%", "9/89", "0,451", "69,7%", "6/89"),
    ("B1 đọc rộng", "0,680", "75,8%", "1/89", "0,533", "69,7%", "2/89"),
    ("B2", "0,770", "54,5%", "2/89", "0,500", "72,7%", "0/89"),
    ("B4", "0,803", "27,3%", "10/89", "0,566", "42,4%", "12/89"),
]

M2_NOTES = [
    ("Phần từ chối lặp lại được (M4 đạt): ", "khi thiếu dữ kiện, B4 trả lời 42,4% số tình huống, B2 trả lời 72,7%. Trên Gemini hai tỉ lệ này là 27,3% và 54,5%."),
    ("Cái giá là độ phủ: ", "B4 từ chối nhầm 12/89 tình huống trả lời được trên gpt-oss-120b và 10/89 trên Gemini; B2 là 0/89 và 2/89."),
    ("Lợi ích của tranh luận ở tình huống trả lời được chưa lặp lại (M1, M3): ", "chênh lệch cùng chiều với Gemini nhưng nhỏ hơn và khoảng tin cậy chứa 0. Theo quy tắc đã chốt, em ghi là chưa lặp lại được, không coi kết quả trên Gemini là sai."),
    ("Xét cả 122 tình huống, B4 chưa hơn B2 có ý nghĩa thống kê: ", "+0,033 trên Gemini (p = 0,455) và +0,066 trên gpt-oss-120b (p = 0,096). Hai phép này tính thêm, ngoài phần chốt trước."),
]

K_SETUP = ("B1 đọc rộng khác B1 ở cả số đoạn lẫn cách tìm (ba truy vấn của ba tác nhân). Để tách hai yếu tố, em chạy thêm B1 với k = 11, xấp xỉ số đoạn của B1 đọc rộng, trên Gemini. "
           "Hai phép so sánh K1, K2 và cách đọc được chốt trước. Chạy và chấm xong rạng sáng 23/12, không câu nào hỏng; phần chấm (gồm cả lần chấm lại ở mục sau) tốn 2,07 USD.")

# results/locked-v1-k11/k11.md
K_TESTS = [
    ("K1", "B1 k = 11 với B1 k = 5 (tăng số đoạn)", "0,719 và 0,640; +0,079 [0,000; 0,165]", "11/4", "0,186", "Không đạt"),
    ("K2", "B1 đọc rộng với B1 k = 11 (đổi cách tìm)", "0,831 và 0,719; +0,112 [0,000; 0,222]", "16/7", "0,186", "Không đạt"),
]
K_RETRIEVAL = [
    ("Một truy vấn, k = 5", "5,0", "3,6", "0,678", "22/33", "9/89"),
    ("Một truy vấn, k = 11", "11,0", "8,0", "0,773", "22/33", "6/89"),
    ("B1 đọc rộng (ba truy vấn)", "10,7", "7,9", "0,912", "25/33", "1/89"),
]
K_NOTES = [
    ("Chưa tách được hai yếu tố: ", "cả hai chênh lệch đều dương nhưng chưa có ý nghĩa thống kê. Khoá luận giữ cách viết trung tính về nguồn của mức tăng."),
    ("Dự đoán của em sai một phần: ", "em ghi trước là K2 sẽ đạt, dựa trên tập phát triển (tăng k không thêm được Điều căn cứ nào). Trên tập kiểm thử, tăng k nâng tỉ lệ Điều căn cứ có trong prompt từ 0,678 lên 0,773, nên đoạn cuối mục 5.9 phải viết lại."),
    ("Chưa đưa vào khoá luận: ", "kết quả này mới có ngày 23/12, em sẽ viết vào Chương 5 và 6 ở tuần 21."),
]

J_NOTES = [
    ("Đổi giám khảo không đổi kết luận đã kiểm: ", "em chấm lại câu trả lời Gemini của B1, B1 đọc rộng, B2 và B4 bằng phiên bản giám khảo mới. Nhãn suy luận đổi ở 9/334 lượt chấm. B2 vẫn hơn B1 0,247 (trên 89 tình huống trả lời được), B4 vẫn hơn B1 0,246 (trên cả 122)."),
    ("Phần chưa kiểm: ", "H2 và H3 cần chấm lại thêm các cấu hình khác nên chưa làm. H4 và M4 chỉ đếm câu trả lời và câu từ chối, không dùng giám khảo."),
]

# (nội dung, báo cáo 18/12 ghi, số hoặc cách nói đúng)
CORRECTIONS = [
    ("Độ ổn định của giám khảo khi chấm lại", "Nhãn suy luận lệch 0,5% (3/639 cặp), F_claim lệch 18,6% (119/639)",
     "4,2% (3/72) và 39,7% (119/300), là cận trên. Hai tiến trình chấm dùng chung cache nên nhiều cặp chỉ là một lượt chấm đọc lại; phải bỏ các cặp đó"),
    ("Vòng sửa của B3", "Chạy ở 27/122 câu, sửa đúng 1 câu",
     "Chạy ở 31/122 câu; so với B1, 2 câu chuyển từ sai thành đúng. 20 trong 31 câu bật sửa chỉ do mã bác câu trích hoặc mã trích dẫn đến cấp Điểm"),
    ("Vì sao B2 hơn B1", "Khoảng 80% là nhờ đọc gấp đôi số Điều",
     "Phần lớn đến từ tập đoạn trích mà ba tác nhân tự truy xuất; chưa tách được phần do số đoạn và phần do cách tìm"),
    ("Thứ hạng của B4", "Slide ghi B4 có tỉ lệ xử lý đúng cao nhất (0,803)",
     "B4 bỏ thứ bậc đạt 0,811. B4 cao hơn B2 (0,770) nhưng chưa có ý nghĩa thống kê"),
    ("Khối thứ bậc (H3)", "Khối gần như không đổi kết quả",
     "Khối chỉ gọi mô hình ở 9/33 tình huống xung đột, nên phép thử còn yếu; kết luận là chưa đủ bằng chứng"),
]

THESIS_POINTS = [
    ("Sửa cả 6 chương và phần đầu: ", "số liệu được tính lại từ kết quả gốc, các câu kết luận rộng hơn phép đo được viết lại. Bản hiện tại khoảng 37.700 chữ (18/12: khoảng 33.000), phần tăng chủ yếu ở Chương 5."),
    ("Chương 5: ", "thêm mục 5.9 (tách tranh luận khỏi truy xuất) và 5.10 (mô hình sinh thứ hai); viết lại phần nguyên nhân của H2, H3, H4 theo vết chạy."),
    ("Chương 6: ", "viết lại quanh đóng góp chính là giảm trả lời khi thiếu dữ kiện, đổi bằng một phần độ phủ. B4 v2 chuyển thành hướng phát triển đầu tiên."),
    ("Đã dựng file docx theo template của Khoa: ", "107 trang, trong đó thân bài khoảng 85 trang kể cả bảng và hình. Em chưa kiểm file này bằng Microsoft Word."),
    ("Đã điền các chỗ còn trống: ", "chi phí Gemini khoảng 82.000 đồng (chưa tính lần chạy k = 11) và lời cảm ơn."),
    ("Kiểm trùng chuỗi 8 từ với báo cáo DACNTT: ", "Chương 1 3,4%, các chương còn lại từ 0,1% đến 1,7%; phần đầu 9,5% do lời cam đoan theo mẫu của Khoa."),
    ("Chuẩn bị bảo vệ: ", "có nháp 29 câu hỏi đáp và dàn ý 13 slide chính."),
    ("Mã nguồn: ", "376 bài kiểm thử tự động đạt (18/12: 358)."),
]

LABEL_NOTES = [
    ("Hỏi lại 14 tình huống dễ tranh cãi: ", "theo phiếu trả lời của người học Luật, cả 11 tình huống thiếu dữ kiện được hỏi đều chưa đủ dữ kiện để kết luận, khớp với nhãn."),
    ("Hai chỗ có ý kiến khác nhãn: ", "cặp L8 (Điều 600 Bộ luật Dân sự là căn cứ trực tiếp hơn Điều 597) và cặp tình huống hội chợ ở tập phát triển (cần xét khoản 3 Điều 134 Luật Thương mại). "
                                   "Nhãn giữ nguyên vì bộ dữ liệu đã đóng băng; khoá luận nêu rõ ở mục 5.11.4. Nếu nhận Điều 600, bốn kết luận chính không đổi."),
]

DECISIONS = [
    "Phát biểu đóng góp chính là giảm trả lời khi thiếu dữ kiện, đổi bằng một phần độ phủ, vì đây là phần lặp lại trên cả hai mô hình.",
    "Không làm B4 v2 trong khoá luận này, đưa vào hướng phát triển.",
    "Đổi tên nhóm \"thiếu căn cứ\" thành \"thiếu dữ kiện\" cho đúng nội dung của nhóm.",
    "Chạy thêm B1 với k = 11 và chấm lại Gemini bằng giám khảo mới, để kiểm hai điểm còn hở của Chương 5.",
]

PLAN_CHECK = [  # (tuần, kế hoạch cập nhật 18/12, thực tế đến 23/12, đánh giá)
    ("20 (17–23/12)", "Viết kết quả tách tranh luận khỏi truy xuất vào Chương 5–6, phần đầu; lập kế hoạch chạy mô hình sinh thứ hai",
     "Viết xong 21/12; kế hoạch duyệt 21/12", "Xong"),
    ("21 (24–30/12)", "Chạy mô hình sinh thứ hai; gửi Thầy Chương 5–6",
     "Chạy, chấm, phân tích xong 22/12 và đã viết vào mục 5.10; làm thêm B1 k = 11 (23/12). Chưa gửi Thầy", "Làm trước phần lớn"),
    ("22 (31/12–06/01)", "Duyệt, sửa Chương 1–6; dựng docx; điền chi phí Gemini; phần đầu",
     "Đã sửa một lượt cả 6 chương; docx dựng được 107 trang; chi phí và phần đầu đã điền. Còn đọc duyệt toàn văn", "Làm trước một phần"),
    ("23 (07–13/01)", "Gửi bản thảo đầy đủ (trước 13/01)", "Chưa đến hạn", "Giữ lịch"),
]

RISKS = [
    ("Lợi ích của tranh luận (H1) chưa lặp lại trên mô hình thứ hai. Hội đồng có thể hỏi kết quả có tổng quát không",
     "Nêu thẳng trong Chương 5, 6 và tóm tắt. Đóng góp chính đặt ở phần từ chối, là phần lặp lại trên cả hai mô hình."),
    ("B4 từ chối nhầm 10/89 (Gemini) và 12/89 (gpt-oss-120b) tình huống trả lời được",
     "Trình bày kèm mọi kết quả về từ chối, không chỉ nêu mặt được. Hướng sửa cổng quyết định ghi ở mục 6.3."),
    ("H4 nhạy với nhãn nhóm thiếu dữ kiện: bỏ 11 tình huống dễ tranh cãi thì p = 0,063",
     "Đã khai trong mục 5.4. Người học Luật được hỏi lại đồng ý với nhãn của cả 11 tình huống; phép thử chính vẫn tính trên đủ 33."),
    ("Giám khảo đổi phiên bản giữa hai đợt chấm; chưa đo độ khớp với người trên tập kiểm thử",
     "Đã chấm lại bốn cấu hình Gemini, kết luận đã kiểm không đổi. Đã chuẩn bị phiếu chấm mù 30 câu của tập kiểm thử, chấm ở tuần 22 nếu kịp."),
    ("Kết quả k = 11 đến muộn, đoạn cuối mục 5.9 của bản hiện tại không còn đúng",
     "Sửa ở tuần 21, trước khi gửi Thầy Chương 5–6."),
    ("Còn khoảng 4 tuần đến hạn nộp; bản thảo chưa được đọc duyệt toàn văn",
     "Không mở thêm thí nghiệm mới. Mốc giữ nguyên: bản thảo đầy đủ trước 13/01, ký xác nhận 18–22/01, nộp trước 23:59 ngày 23/01."),
]

ASKS = [
    "Em xin gửi Thầy Chương 5 và 6 trong tuần 21 (24–30/12). Em mong Thầy góp ý trước hết về cách phát biểu đóng góp chính ở mục 6.1.",
    "Em xin hẹn lịch gửi bản thảo đầy đủ (trước 13/01/2027) và lịch ký xác nhận (18–22/01/2027).",
]
