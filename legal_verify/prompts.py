"""Câu mở đầu system prompt của từng bước; mỗi bước một câu duy nhất để test giả nhận ra bước qua câu này."""

ROLES = {
    "author": "Bạn là người soạn tình huống kiểm thử pháp luật Việt Nam.",
}

ROLES["answer"] = "Bạn là trợ lý pháp lý giải quyết tình huống pháp luật Việt Nam."
ROLES["reflect"] = "Bạn là người tự rà soát bản nháp trả lời pháp lý dựa trên các đoạn trích luật đã truy xuất."
ROLES["revise"] = "Bạn là trợ lý pháp lý sửa lại bản nháp trả lời sau khi đã tự rà soát."
ROLES["fix"] = "Bạn là trợ lý pháp lý sửa bản nháp theo danh sách lỗi đã kiểm chứng."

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

# Giám khảo chấm mù: prompt không nêu cấu hình nào sinh ra câu trả lời.
ROLES["judge_claims"] = "Bạn là giám khảo kiểm chứng từng mệnh đề của một câu trả lời pháp lý dựa trên văn bản luật được cung cấp."
ROLES["judge_reasoning"] = "Bạn là giám khảo chấm lập luận pháp lý của một câu trả lời so với kết luận chấp nhận được."

JUDGE_CLAIMS_RULES = (
    "\nNhiệm vụ: tách câu trả lời thành các mệnh đề pháp lý nguyên tử (giữ thứ tự), rồi với mỗi mệnh đề cho nhãn:\n"
    '- "supported": mệnh đề được văn bản luật hoặc dữ kiện của tình huống xác nhận;\n'
    '- "contradicted": văn bản luật hoặc dữ kiện mâu thuẫn với mệnh đề;\n'
    '- "not_enough": không đủ căn cứ để xác nhận hay bác bỏ.\n'
    "Mỗi mệnh đề phải kèm quote: câu TRÍCH NGUYÊN VĂN, không diễn đạt lại, từ đúng một nguồn, và source là mã của Điều "
    '(đúng mã ghi ở đầu mỗi văn bản) chứa câu đó, hoặc "facts" nếu câu lấy từ dữ kiện tình huống. '
    "Không bịa câu trích; không có câu trích nguyên văn thì dùng not_enough với quote rỗng.\n"
    "Chỉ trả về một đối tượng JSON, đúng schema:\n"
    '{"claims": [{"text": str, "citations": [mã], "label": str, "quote": str, "source": str}]}\n'
)

JUDGE_REASONING_RULES = (
    "\nNhiệm vụ: xét câu trả lời có đi đến kết luận phù hợp với kết luận chấp nhận được và lập luận trên đúng các Điều luật "
    "căn cứ được cung cấp hay không (không phạt khác biệt về cách diễn đạt).\n"
    "Chỉ trả về một đối tượng JSON, đúng schema:\n"
    '{"correct": bool, "reason": str}\n'
)

# Bộ kiểm chứng của B3/B4 (tách khỏi giám khảo chấm điểm, spec §7).
ROLES["verify"] = "Bạn là người kiểm chứng từng mệnh đề của bản nháp dựa trên văn bản luật và dữ kiện."

VERIFY_RULES = (
    "\nNhiệm vụ: với từng mệnh đề đánh số của bản nháp, cho nhãn:\n"
    '- "supported": văn bản luật hoặc dữ kiện xác nhận mệnh đề;\n'
    '- "contradicted": văn bản luật hoặc dữ kiện mâu thuẫn với mệnh đề;\n'
    '- "not_enough": không đủ căn cứ để xác nhận hay bác bỏ.\n'
    "Mỗi mệnh đề phải kèm quote: câu TRÍCH NGUYÊN VĂN, không diễn đạt lại, từ đúng một nguồn, và source là mã của Điều "
    '(đúng mã ghi ở đầu mỗi văn bản) chứa câu đó, hoặc "facts" nếu câu lấy từ dữ kiện tình huống. '
    "Không bịa câu trích; không có câu trích nguyên văn thì dùng not_enough với quote rỗng.\n"
    "Chỉ trả về một đối tượng JSON, đúng schema (index là số thứ tự của mệnh đề, bắt đầu từ 0):\n"
    '{"claims": [{"index": int, "label": str, "quote": str, "source": str}]}\n'
)
