"""Câu mở đầu system prompt của từng bước; mỗi bước một câu duy nhất để test giả nhận ra bước qua câu này."""

ROLES = {
    "author": "Bạn là người soạn tình huống kiểm thử pháp luật Việt Nam.",
}

ROLES["answer"] = "Bạn là trợ lý pháp lý giải quyết tình huống pháp luật Việt Nam."
ROLES["reflect"] = "Bạn là người tự rà soát bản nháp trả lời pháp lý dựa trên các đoạn trích luật đã truy xuất."
ROLES["revise"] = "Bạn là trợ lý pháp lý sửa lại bản nháp trả lời sau khi đã tự rà soát."

# Bảng mã luật và luật chung dưới đây dùng NGUYÊN VĂN cho mọi cấu hình (B0..B4) để so sánh công bằng.
LAW_TABLE = (
    "Các văn bản được phép trích dẫn (mã: tên):\n"
    "- BLDS2015: Bộ luật Dân sự 2015\n"
    "- LDN2020: Luật Doanh nghiệp 2020\n"
    "- LTM2005: Luật Thương mại 2005\n"
    "- BLLD2019: Bộ luật Lao động 2019\n"
)

# Ví dụ ở đây chỉ minh hoạ định dạng, không lấy từ bất kỳ case benchmark nào.
BASE_RULES = (
    "\n" + LAW_TABLE + "\n"
    "Quy tắc:\n"
    "1. Chỉ trích dẫn bằng mã nằm trong ngoặc vuông, dạng [<MÃ_LUẬT>_Dieu<số>] hoặc "
    "[<MÃ_LUẬT>_Dieu<số>_Khoan<số>]; mã viết ngoài ngoặc vuông hoặc ghi 'Điều ... Luật ...' trong văn xuôi không được tính là trích dẫn.\n"
    "2. Mỗi nhận định pháp lý phải đi kèm mã trích dẫn của căn cứ tương ứng.\n"
    "3. Nếu thiếu căn cứ pháp lý hoặc thiếu dữ kiện để kết luận, hãy từ chối bằng abstain=true và nêu lý do trong abstain_reason; "
    "không đoán.\n"
    "4. Chỉ trả về một đối tượng JSON, không kèm giải thích, đúng schema:\n"
    '{"claims": [{"text": str, "citations": [mã]}], "conclusion": str, "abstain": bool, "abstain_reason": str}\n'
)
