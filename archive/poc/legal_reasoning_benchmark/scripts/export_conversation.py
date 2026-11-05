#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
export_conversation.py
Trích xuất toàn bộ lịch sử trao đổi, nghiên cứu, phát triển mã nguồn,
phân tích thực nghiệm từ transcript sang file Markdown hoàn chỉnh.
"""

import json
import re
import os

TRANSCRIPT_PATH = "/home/thedestoroyah/.gemini/antigravity/brain/02c1c8c9-0476-4729-a669-180fb3e9549f/.system_generated/logs/transcript_full.jsonl"
OUTPUT_PATH = "/home/thedestoroyah/0. Ton_Duc_Thang_University/HK7/Graduation_Thesis/legal_reasoning_benchmark/conversation_history.md"

def load_transcript(path):
    entries = []
    with open(path, "r", encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if line:
                entries.append(json.loads(line))
    return entries

def extract_user_text(raw_content):
    m = re.search(r'<USER_REQUEST>(.*?)</USER_REQUEST>', raw_content, flags=re.DOTALL)
    if m:
        return m.group(1).strip()
    clean = re.sub(r'<[^>]+>', '', raw_content).strip()
    return clean if clean else raw_content.strip()

def build_markdown(entries):
    # Definition of the logical turns in the conversation
    turns_def = [
        {
            "id": 1,
            "u_idx": 0,
            "r_indices": [197, 239],
            "title": "Khôi phục toàn bộ mã nguồn Benchmark từ nhật ký trò chuyện và 3 tệp CSV kết quả cũ",
            "tag": "Phục hồi Mã nguồn & Gỡ lỗi",
            "note": "Khôi phục toàn bộ cấu trúc dự án từ file chat 13.000 dòng, tái tạo 5 pipeline baseline (B0 - B4), hệ thống đánh giá MultiLevelEvaluator, sửa lỗi thư viện và thiết lập môi trường ảo."
        },
        {
            "id": 2,
            "u_idx": 240,
            "r_indices": [305],
            "title": "Phân tích định lượng chuyên sâu kết quả thực nghiệm Lần 1 (Hiện tượng bùng nổ FAR, tụt dốc Precision B4)",
            "tag": "Phân tích Thực nghiệm #1",
            "note": "Bóc tách 3 file CSV của lần chạy mới: phát hiện False Abstention Rate (FAR) của B4 chạm 100%, Precision trích dẫn tụt từ 88.89% xuống 59.08%, phân tích xung đột Lex Specialis tại C5 và lỗi ngắt dòng CSV."
        },
        {
            "id": 3,
            "u_idx": 306,
            "r_indices": [369],
            "title": "Thực thi tinh chỉnh kiến trúc B4 (Decision Gate Whitelist, Safe Abstention, CSV Quoting & Sửa Evaluator)",
            "tag": "Hiệu chỉnh Kiến trúc & Kỹ thuật",
            "note": "Nâng cấp thuật toán B4: áp dụng Decision Gate Whitelist, chuẩn hóa prompt từ chối an toàn (Safe Abstention), ép bật QUOTE_ALL cho CSV, và bổ sung nhận diện ngoại lệ Lex Specialis cho Evaluator."
        },
        {
            "id": 4,
            "u_idx": 370,
            "r_indices": [393],
            "title": "Phân tích kết quả thực nghiệm Lần 2 (Bước nhảy vọt: Precision 100%, FAR 0%, kiểm chứng Safe Abstention)",
            "tag": "Phân tích Thực nghiệm #2",
            "note": "Đánh giá bước nhảy vọt: B4 đạt Precision trích dẫn 100%, FAR giảm về 0%, xử lý chuẩn xác 100% ca C5, xác nhận cơ chế Safe Abstention từ chối thành công trên các ca bẫy dữ liệu."
        },
        {
            "id": 5,
            "u_idx": 394,
            "r_indices": [395],
            "title": "Đề xuất phương pháp luận kiểm định trích dẫn điều luật và kiến trúc Evidence-Anchored NLI Judge",
            "tag": "Phương pháp luận & Thiết kế",
            "note": "Giải quyết bài toán đánh giá trích dẫn vượt ra ngoài khớp chuỗi ký tự thô: Thiết kế mô hình Thẩm định viên Pháp lý Căn cứ Bằng chứng (Grounded Legal Judge) sử dụng Natural Language Inference để triệt tiêu ảo giác của chính LLM Judge."
        },
        {
            "id": 6,
            "u_idx": 396,
            "r_indices": [418],
            "title": "Xây dựng và chạy thử nghiệm Thẩm định viên Pháp lý GroundedLegalJudge trên tập Pilot Demo",
            "tag": "Thực nghiệm Thẩm định viên (Pilot)",
            "note": "Mở rộng cơ sở tri thức corpus_extended.json (28 điều luật), xây dựng module GroundedLegalJudge và thực nghiệm thẩm định các ca điển hình C5, D2, A1, B4."
        },
        {
            "id": 7,
            "u_idx": 427,
            "r_indices": [466],
            "title": "Hợp nhất toàn bộ Pipeline Thẩm định viên Pháp lý vào run_demo.py và bộ công cụ đánh giá",
            "tag": "Hợp nhất Kiến trúc (Single Pipeline)",
            "note": "Tích hợp GroundedLegalJudge trực tiếp vào run_demo.py và MultiLevelEvaluator, xuất báo cáo chi tiết 19 cột và bảng tổng kết 10 cột, loại bỏ hoàn toàn việc chạy 2 file riêng rẽ."
        },
        {
            "id": 8,
            "u_idx": 467,
            "r_indices": [476],
            "title": "Phân tích kết quả thực nghiệm Lần 3 (Khẳng định giả thuyết giảm ảo giác nhờ Corpus mở rộng)",
            "tag": "Phân tích Thực nghiệm #3",
            "note": "Khẳng định nhận định của người dùng: Tỷ lệ ảo giác (Hallucination) giảm mạnh ở cả 5 pipeline (B0-B4) khi kho luật được mở rộng đầy đủ các điều 91, 156, 157, 360, 468."
        },
        {
            "id": 9,
            "u_idx": 477,
            "r_indices": [482],
            "title": "Phân tích hiện tượng âm tính an toàn (Safe Abstention) bị phân loại nhầm là Hallucination do Recall = 0",
            "tag": "Tối ưu Hóa Chỉ số Đánh giá",
            "note": "Chỉ ra hiện tượng artifact trong công thức phân loại lỗi: Các ca từ chối an toàn hợp lệ (D4, D5) được Judge xác nhận đúng 100% nhưng bị gán nhãn Hallucination do công thức cứng nhắc Recall=0."
        },
        {
            "id": 10,
            "u_idx": 483,
            "r_indices": [],
            "title": "Trích xuất và bàn giao toàn bộ lịch sử trao đổi thành tài liệu Markdown (.md)",
            "tag": "Tài liệu hóa & Bàn giao",
            "note": "Biên soạn, cấu trúc hóa và kết xuất toàn vẹn nhật ký nghiên cứu và thực nghiệm ra tài liệu conversation_history.md trong thư mục dự án."
        }
    ]

    doc = []
    doc.append("# NHẬT KÝ CHI TIẾT QUÁ TRÌNH PHÁT TRIỂN & THỰC NGHIỆM")
    doc.append("## Hệ thống Đánh giá Năng lực Suy luận Pháp lý (Legal Reasoning Benchmark)")
    doc.append("")
    doc.append("> **THÔNG TIN DỰ ÁN & BỐI CẢNH:**")
    doc.append("> - **Đơn vị:** Đại học Tôn Đức Thắng — Luận văn Tốt nghiệp (HK7)")
    doc.append("> - **Đề tài:** Đánh giá năng lực suy luận pháp lý, kiểm soát hiện tượng ảo giác (Hallucination) và nâng cao độ an toàn của Mô hình Ngôn ngữ Lớn (LLM) trong hệ thống Pháp luật Việt Nam.")
    doc.append("> - **Kiến trúc cốt lõi:**")
    doc.append(">   - 5 Pipeline Baseline: $B_0$ (Direct Zero-Shot), $B_1$ (Chain-of-Thought), $B_2$ (Standard RAG), $B_3$ (Self-Reflective RAG), $B_4$ (Proposed Architecture: Decision Gate, Lexical Constraint & Safe Abstention).")
    doc.append(">   - Cơ chế Đánh giá: `MultiLevelEvaluator` kết hợp `GroundedLegalJudge` (Thẩm định viên NLI neo bằng chứng pháp lý).")
    doc.append("> - **Mô hình thực nghiệm:** Gemini 2.5 Flash / Flash-Lite (`gemini-2.5-flash-lite`).")
    doc.append("> - **Thời gian thực hiện:** Tháng 09/2026 – Tháng 10/2026")
    doc.append("")
    doc.append("---")
    doc.append("")
    doc.append("## MỤC LỤC TỔNG QUAN CÁC PHIÊN LÀM VIỆC")
    doc.append("")

    for item in turns_def:
        anchor = f"turn-{item['id']}"
        doc.append(f"- **[Phiên {item['id']}: {item['title']}](#{anchor})**  ")
        doc.append(f"  *Thẻ:* `{item['tag']}` — *{item['note']}*")

    doc.append("")
    doc.append("---")
    doc.append("")

    for item in turns_def:
        anchor = f"turn-{item['id']}"
        u_entry = entries[item["u_idx"]]
        u_raw = u_entry.get("content", "")
        u_text = extract_user_text(u_raw)
        u_time = u_entry.get("created_at", "")

        doc.append(f"<a id='{anchor}'></a>")
        doc.append(f"# Phiên {item['id']}: {item['title']}")
        doc.append(f"**Phân loại:** `{item['tag']}` | **Thời gian ghi nhận:** `{u_time}`")
        doc.append("")
        doc.append("### 👤 1. Yêu cầu của Người dùng (User Request)")
        doc.append("")
        doc.append("```text")
        doc.append(u_text)
        doc.append("```")
        doc.append("")
        doc.append("### 🤖 2. Phản hồi và Phân tích của Trợ lý AI (Assistant Response)")
        doc.append("")

        if item["r_indices"]:
            for r_idx in item["r_indices"]:
                r_entry = entries[r_idx]
                r_text = r_entry.get("content", "").strip()
                doc.append(r_text)
                doc.append("")
        else:
            # Current turn (Turn 10/11)
            doc.append("Toàn bộ tiến trình làm việc, trao đổi học thuật, kết quả phân tích số liệu thực nghiệm qua các vòng lặp, cùng các giải pháp kiến trúc đã được hệ thống trích xuất và lưu trữ toàn vẹn vào tệp tin này.")
            doc.append("")

        doc.append("---")
        doc.append("")

    # Summary Section at the bottom
    doc.append("## TỔNG KẾT CÁC MỐC ĐỘT PHÁ CỦA DỰ ÁN")
    doc.append("")
    doc.append("| Giai đoạn | Hiện trạng ban đầu | Giải pháp kỹ thuật | Kết quả đạt được |")
    doc.append("| :--- | :--- | :--- | :--- |")
    doc.append("| **1. Phục hồi mã nguồn** | Mã nguồn thất lạc, chỉ còn log 13.000 dòng & 3 file CSV | Tái cấu trúc theo chuẩn OOP, dựng venv, bóc tách prompt & regex | Khôi phục 100% 5 baselines, chạy thông suốt toàn bộ pipeline |")
    doc.append("| **2. Khắc phục FAR $B_4$** | $B_4$ bị FAR bùng nổ 100%, Precision trích dẫn rớt về 59.08% | Decision Gate Whitelist, chuẩn hóa định dạng Safe Abstention | Precision đạt **100%**, FAR giảm triệt để về **0.00%** |")
    doc.append("| **3. Xử lý xung đột luật** | Ca $C_5$ (Bộ luật Dân sự vs Luật Các TCTD) bị đánh sai do Lex Specialis | Bổ sung tri thức ưu tiên luật chuyên ngành vào Evaluator | Ca $C_5$ đạt độ chính xác kết luận và trích dẫn 100% |")
    doc.append("| **4. NLI Grounded Judge** | Đánh giá trích dẫn chỉ dựa trên khớp chuỗi (String Matching) thô sơ | Xây dựng Thẩm định viên NLI neo văn bản luật (`corpus_extended.json`) | Đánh giá chính xác giá trị pháp lý nội dung trích dẫn, chống ảo giác của chính Judge |")
    doc.append("| **5. Hợp nhất Pipeline** | Phải chạy riêng `run_demo.py` và `test_judge.py` | Tích hợp Thẩm định viên vào luồng chính, xuất CSV 19 cột & tóm tắt 10 cột | Tự động hóa hoàn toàn luồng đánh giá khoa học |")
    doc.append("| **6. Giảm ảo giác Corpus** | LLM trích dẫn các điều luật ngoài tập demo bị gán lỗi vô căn cứ | Mở rộng Corpus đầy đủ (28 điều), thẩm định bằng chứng | Giảm tỷ lệ Hallucination trên diện rộng cho cả 5 mô hình |")
    doc.append("")
    doc.append("*(Tài liệu được trích xuất tự động và hoàn chỉnh từ lịch sử tương tác của hệ thống Antigravity)*")

    return "\n".join(doc)

def main():
    print(f"Đang đọc nhật ký từ: {TRANSCRIPT_PATH}...")
    entries = load_transcript(TRANSCRIPT_PATH)
    print(f"Tổng số bản ghi trong transcript: {len(entries)}")

    print("Đang tạo nội dung Markdown...")
    md_content = build_markdown(entries)

    print(f"Đang ghi nội dung vào: {OUTPUT_PATH}...")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(md_content)

    file_size_kb = os.path.getsize(OUTPUT_PATH) / 1024
    print(f"Hoàn thành xuất sắc! Đã tạo file: {OUTPUT_PATH} ({file_size_kb:.2f} KB)")

if __name__ == "__main__":
    main()

