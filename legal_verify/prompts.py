"""Câu mở đầu system prompt của từng bước; mỗi bước một câu duy nhất để test giả nhận ra bước qua câu này."""
from legal_verify.qa_bridge import LAWS

ROLES = {
    "author": "Bạn là người soạn tình huống kiểm thử pháp luật Việt Nam.",
}

ROLES["answer"] = "Bạn là trợ lý pháp lý giải quyết tình huống pháp luật Việt Nam."
ROLES["reflect"] = "Bạn là người tự rà soát bản nháp trả lời pháp lý dựa trên các đoạn trích luật đã truy xuất."
ROLES["revise"] = "Bạn là trợ lý pháp lý sửa lại bản nháp trả lời sau khi đã tự rà soát."
ROLES["fix"] = "Bạn là trợ lý pháp lý sửa bản nháp theo danh sách lỗi đã kiểm chứng."
FIX_RULES = (
    "Nhãn not_enough nghĩa là chưa tìm thấy câu nguyên văn trong Điều đã trích xác nhận mệnh đề; "
    "khi đó hãy sửa mệnh đề cho khớp văn bản hoặc trích đúng Điều. Chỉ từ chối khi thật sự thiếu căn cứ hoặc dữ kiện. "
    "Mệnh đề trung gian chưa có câu nguyên văn xác nhận không phải là lý do để từ chối: hãy bỏ mệnh đề đó hoặc viết lại "
    "bám câu chữ của Điều và dữ kiện, giữ kết luận nếu nó vẫn suy ra được từ các mệnh đề còn lại."
)

# Bảng mã luật và luật chung dưới đây dùng NGUYÊN VĂN cho mọi cấu hình (B0..B4) để so sánh công bằng.
_STATUTES = (
    "Các văn bản được phép trích dẫn (mã: tên):\n"
    "- BLDS2015: Bộ luật Dân sự 2015\n"
    "- LDN2020: Luật Doanh nghiệp 2020\n"
    "- LTM2005: Luật Thương mại 2005\n"
    "- BLLD2019: Bộ luật Lao động 2019\n"
)


def law_table(laws):
    """Bảng mã văn bản được phép trích: bốn luật hiện hành, rồi mỗi nghị định, thông tư (có `parent_law`) trong `laws` một dòng."""
    return _STATUTES + "".join(f"- {code}: {law['document']}\n" for code, law in laws.items() if "parent_law" in law)


LAW_TABLE = law_table(LAWS)

# Ví dụ ở đây chỉ minh hoạ định dạng, không lấy từ bất kỳ case benchmark nào.
CITATION_RULES = (
    "1. Chỉ trích dẫn bằng mã nằm trong ngoặc vuông, dạng [<MÃ_LUẬT>_Dieu<số>] hoặc "
    "[<MÃ_LUẬT>_Dieu<số>_Khoan<số>]; mã viết ngoài ngoặc vuông hoặc ghi 'Điều ... Luật ...' trong văn xuôi không được tính là trích dẫn.\n"
    "2. Mỗi nhận định pháp lý phải đi kèm mã trích dẫn của căn cứ tương ứng.\n"
)

# Nằm trong khoá cache của B0/B1/B1+ đã chạy: không được đổi một byte nào (có test băm sha256).
BASE_RULES = (
    "\n" + LAW_TABLE + "\n"
    "Quy tắc:\n" + CITATION_RULES +
    "3. Nếu thiếu căn cứ pháp lý hoặc thiếu dữ kiện để kết luận, hãy từ chối bằng abstain=true và nêu lý do trong abstain_reason; "
    "không đoán.\n"
    "4. Chỉ trả về một đối tượng JSON, không kèm giải thích, đúng schema:\n"
    '{"claims": [{"text": str, "citations": [mã]}], "conclusion": str, "abstain": bool, "abstain_reason": str}\n'
)

# Câu nền của mọi lượt có đoạn trích (B1, B1+, B2-B4), nối sau BASE_RULES; đổi câu này là đổi khoá cache của B1, B1+.
EXCERPTS_ONLY = "Chỉ dựa vào các đoạn trích luật được cung cấp."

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
    "Phân biệt hai loại mệnh đề:\n"
    "- Mệnh đề nêu quy định: supported khi văn bản luật nói đúng như vậy.\n"
    "- Mệnh đề áp dụng luật vào tình huống và mục Kết luận: supported chỉ khi dữ kiện thỏa mãn mọi điều kiện áp dụng của quy định được viện dẫn "
    "(kể cả chủ thể và loại quan hệ thuộc phạm vi của văn bản đó), số liệu và ngày tính đúng từ dữ kiện, và kết luận suy ra được từ các căn cứ đã nêu. "
    "Việc văn bản luật có câu giống mệnh đề chưa đủ để gán supported. Kết luận phụ thuộc điều kiện mà dữ kiện không nêu thì not_enough; "
    "dữ kiện hoặc văn bản luật trái với kết luận thì contradicted. Với các mệnh đề này, quote là câu quy định được áp dụng hoặc câu dữ kiện quyết định.\n"
    "Mỗi mệnh đề phải kèm quote: câu TRÍCH NGUYÊN VĂN, không diễn đạt lại, từ đúng một nguồn, và source là mã của Điều "
    '(đúng mã ghi ở đầu mỗi văn bản) chứa câu đó, hoặc "facts" nếu câu lấy từ dữ kiện tình huống. '
    "Không bịa câu trích; không có câu trích nguyên văn thì dùng not_enough với quote rỗng.\n"
    "Chỉ trả về một đối tượng JSON, đúng schema (index là số thứ tự của mệnh đề, bắt đầu từ 0):\n"
    '{"claims": [{"index": int, "label": str, "quote": str, "source": str}]}\n'
)

# B2: tranh luận nhiều tác nhân (spec §5 ②). Câu vai trò không được là tiền tố của nhau.
ROLES["query"] = "Bạn là người viết truy vấn tìm kiếm văn bản luật cho một góc nhìn pháp lý."
ROLES["agent_general"] = "Bạn là luật sư nhìn tình huống từ Bộ luật Dân sự (luật chung)."
ROLES["agent_special"] = "Bạn là luật sư nhìn tình huống từ luật chuyên ngành (Thương mại, Lao động, Doanh nghiệp)."
ROLES["agent_critic"] = "Bạn là người phản biện, xét kết luận nào đứng vững trước dữ kiện của tình huống và các đoạn trích luật."
ROLES["synthesize"] = "Bạn là người tổng hợp các lập luận thành một câu trả lời pháp lý cuối cùng."

# Góc nhìn của từng tác nhân, nối sau ROLES["query"] để ba truy vấn khác nhau (lượt này chưa có chunk).
QUERY_PERSPECTIVES = {
    "general": " Góc nhìn: quy định chung của Bộ luật Dân sự áp dụng cho tình huống.",
    "special": " Góc nhìn: quy định riêng của luật chuyên ngành áp dụng cho tình huống.",
    "critic": " Góc nhìn: các quy định có thể làm đổi kết luận, ngoại lệ, điều kiện áp dụng hoặc dữ kiện cần để kết luận.",
}

QUERY_RULES = (
    "\nViết một truy vấn tìm kiếm ngắn (một câu) cho tình huống dưới đây theo góc nhìn trên.\n"
    'Chỉ trả về một đối tượng JSON, đúng schema:\n{"query": str}\n'
)

_AGENT_BASE = (
    "\n" + LAW_TABLE + "\n"
    "Quy tắc:\n" + CITATION_RULES +
    "3. " + EXCERPTS_ONLY + " Về dữ kiện, chỉ dùng dữ kiện của tình huống.\n"
)

AGENT_RULES = (
    _AGENT_BASE +
    "4. Chỉ trả về một đối tượng JSON, đúng schema:\n"
    '{"claims": [{"text": str, "citations": [mã]}], "conclusion": str}\n'
)

# Một missing_facts không rỗng là đủ để cổng ⑥ từ chối, nên critic chỉ được nêu dữ kiện quyết định (spec §5⑥).
CRITIC_RULES = (
    _AGENT_BASE +
    "4. missing_facts chỉ liệt kê dữ kiện quyết định, tức là dữ kiện đồng thời: (a) tình huống không nêu; "
    "(b) không suy ra được từ quy định mặc định của luật có trong các đoạn trích; "
    "(c) nếu nhận giá trị khác thì kết luận đổi theo chính các đoạn trích đó. "
    "Các đoạn trích không có quy định về điểm đó thì là thiếu căn cứ pháp lý, không phải thiếu dữ kiện, nên không liệt kê. "
    "Mỗi mục phải là một sự việc cụ thể của tình huống (ai, làm gì, khi nào, bao nhiêu), không phải tên hay nội dung của một quy định pháp luật. "
    "Chỉ liệt kê dữ kiện mà chính quy định chi phối câu hỏi đòi hỏi; không liệt kê để loại trừ những khả năng ngoại lệ mà dữ kiện không gợi ra. "
    "Không liệt kê chi tiết phụ hoặc điều chỉ nên biết thêm. Tình huống đã đủ để kết luận thì trả missing_facts là [].\n"
    "5. Chỉ trả về một đối tượng JSON, đúng schema:\n"
    '{"claims": [{"text": str, "citations": [mã]}], "conclusion": str, "missing_facts": [str]}\n'
)

ROUND2_TASK = (
    "Nhiệm vụ vòng này: đọc lập luận của các tác nhân khác, rồi giữ hoặc sửa lập trường của mình; "
    "nếu sửa thì nêu rõ chỗ thay đổi trong nội dung lập trường, không thêm trường ngoài schema. "
    "Mã do tác nhân khác trích chưa chắc nằm trong các đoạn trích của bạn."
)

# b4_xn: lượt kiểm riêng trước khi từ chối, nối sau ROLES["answer"]. Thứ tự trường là thứ tự sinh, nên mô hình phải đối chiếu điều kiện
# trước khi kết luận. Đã dùng để thử trên tập kiểm thử (30/12): không được đổi một byte nào (có test băm sha256).
CONFIRM_RULES = (
    "\n" + LAW_TABLE + "\n"
    "Quy tắc:\n" + CITATION_RULES +
    "3. " + EXCERPTS_ONLY + " Không tự thêm sự việc mà tình huống không nêu.\n"
    "4. Trước khi kết luận, điền `rule` (quy định trực tiếp quyết định câu hỏi) và `needs`: từng dữ kiện mà quy định đó cần để trả lời câu hỏi. "
    "Với mỗi mục, `case_says` chép câu tương ứng trong tình huống; tình huống không cho biết hoặc chỉ nhắc chung chung "
    "(không có ngày, con số, nội dung thỏa thuận, quan hệ cụ thể) thì ghi \"không nêu\".\n"
    "5. `flip`: với mục \"không nêu\", ghi kết luận nếu dữ kiện đó thỏa và nếu không thỏa. "
    "Hai kết luận khác nhau thì phải từ chối: abstain=true, abstain_reason nêu dữ kiện còn thiếu. "
    "Ngoại lệ mà tình huống không hề nhắc tới (như thỏa thuận khác) thì không tính là thiếu, áp dụng quy tắc chung.\n"
    "6. Chỉ trả về một đối tượng JSON, điền đúng thứ tự trường:\n"
    '{"rule": str, "needs": [{"need": str, "case_says": str}], "flip": str, "abstain": bool, "abstain_reason": str, '
    '"claims": [{"text": str, "citations": [mã]}], "conclusion": str}\n'
)

# B4 ④: kiểm thứ bậc luật. Chỉ nêu quy tắc cấp văn bản, không nêu cặp Điều cụ thể nào.
ROLES["hierarchy"] = "Bạn là người kiểm tra thứ bậc áp dụng giữa luật chung và luật chuyên ngành."

_HIERARCHY_TASK = (
    "\nQuy tắc thứ bậc áp dụng:\n"
    "- BLDS2015 (Bộ luật Dân sự) là luật chung; LTM2005, LDN2020, BLLD2019 là luật chuyên ngành.\n"
    "- Khi luật chuyên ngành có quy định riêng về cùng vấn đề thì áp dụng luật chuyên ngành, không áp dụng BLDS.\n"
    "- Khi luật chuyên ngành im lặng về vấn đề đó thì áp dụng BLDS.\n"
    "Nhiệm vụ: mỗi mệnh đề đánh số của bản nháp dưới đây trích BLDS và có kèm các đoạn luật chuyên ngành đã truy xuất cho riêng nó. "
    "Chỉ báo xung đột khi một đoạn luật chuyên ngành của CHÍNH mệnh đề đó có quy định riêng về cùng vấn đề, "
    "khiến mệnh đề dựa trên BLDS không còn đúng; special_citation phải là mã nằm trong các đoạn của mệnh đề đó.\n"
    "Không báo xung đột khi đoạn luật chuyên ngành không áp dụng cho chủ thể hoặc sự việc trong tình huống, không nói về đúng điểm mà mệnh đề nêu, "
    "hoặc dẫn chiếu sang pháp luật dân sự về điểm đó (khi đó BLDS được áp dụng, luật chuyên ngành không đặt quy tắc khác).\n"
)
# Chỉ thêm khi kho có nghị định, thông tư (Kế hoạch 8)
SUB_LAW_HIERARCHY = (
    "Kho này có thêm nghị định, thông tư (mã bắt đầu bằng ND hoặc TT), mỗi văn bản quy định chi tiết một luật. "
    "Mệnh đề trích luật nào thì các đoạn kèm theo có thể là đoạn của nghị định, thông tư hướng dẫn luật đó; xét chúng như đoạn luật chuyên ngành. "
    "Báo xung đột khi luật giao Chính phủ hoặc Bộ quy định, hoặc luật chỉ nêu chung, "
    "mà đoạn nghị định, thông tư quy định cụ thể về đúng điểm đó khiến mệnh đề không còn đúng. "
    "Nghị định, thông tư trái với luật thì áp dụng luật, không báo xung đột.\n"
)
_HIERARCHY_SCHEMA = (
    "Chỉ trả về một đối tượng JSON, đúng schema (claim_index bắt đầu từ 0):\n"
    '{"conflicts": [{"claim_index": int, "special_citation": str, "reason": str}]}\n'
)


def hierarchy_rules(laws):
    """Quy tắc của khối ④; `laws` có nghị định, thông tư (`parent_law`) thì thêm đoạn SUB_LAW_HIERARCHY."""
    return _HIERARCHY_TASK + (SUB_LAW_HIERARCHY if any("parent_law" in law for law in laws.values()) else "") + _HIERARCHY_SCHEMA


HIERARCHY_RULES = hierarchy_rules(LAWS)

# B4 ①: phân tích tình huống trước khi giải quyết (chỉ `relation` được dùng ở các bước sau).
ROLES["analyze"] = "Bạn là người phân tích tình huống pháp lý trước khi giải quyết."

ANALYZE_RULES = (
    "\nNhiệm vụ: đọc tình huống và xác định:\n"
    "- facts: các dữ kiện pháp lý chính (mỗi dữ kiện một câu ngắn);\n"
    "- relation: quan hệ pháp luật chủ đạo, một trong dan_su (dân sự), thuong_mai (thương mại), "
    "lao_dong (lao động), doanh_nghiep (doanh nghiệp);\n"
    "- event_date: ngày xảy ra sự việc dạng YYYY-MM-DD, hoặc null nếu không rõ.\n"
    "Chỉ trả về một đối tượng JSON, đúng schema:\n"
    '{"facts": [str], "relation": "dan_su|thuong_mai|lao_dong|doanh_nghiep", "event_date": str|null}\n'
)
