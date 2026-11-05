"""
Script cham diem chi tiet 60 case cua Pilot Experiment theo dung tieu chi Buoc 7.
Xuat ra file evaluation_step7.csv va thong ke tong hop.
"""

import csv
import json

# Danh gia chi tiet cho tung case x pipeline
# evaluation_data: dict[str, dict[str, dict]]
# key: case_id -> pipeline_name -> {citation_ok: bool, reasoning_ok: bool, error_type: str, note: str}

evaluation_data = {
    "A1": {
        "Direct LLM": {
            "citation": True, "reasoning": True, "error_type": "None",
            "note": "Trích đúng Điều 419 BLDS 2015 về bồi thường thiệt hại và phân tích bổ sung Điều 301 LTM về mức phạt 8%."
        },
        "Naive RAG": {
            "citation": True, "reasoning": True, "error_type": "None",
            "note": "Nhận diện chính xác 3 điều luật được retrieve không có quy định bồi thường BLDS (chỉ có Điều 418 về phạt), trả lời chuẩn xác."
        },
        "Multi-Agent RAG": {
            "citation": True, "reasoning": True, "error_type": "None",
            "note": "Tổng hợp kết luận chính xác Điều 419 BLDS 2015 và Điều 301 LTM 2005."
        }
    },
    "A2": {
        "Direct LLM": {
            "citation": True, "reasoning": True, "error_type": "None",
            "note": "Trích dẫn chính xác Điều 357 dẫn chiếu Điều 468 BLDS 2015, giải thích đúng cách tính."
        },
        "Naive RAG": {
            "citation": True, "reasoning": True, "error_type": "None",
            "note": "Trích đúng Điều 357 và Điều 468 BLDS 2015 từ context, suy luận chuẩn."
        },
        "Multi-Agent RAG": {
            "citation": True, "reasoning": True, "error_type": "None",
            "note": "Tổng hợp chính xác Điều 357 và Điều 468 BLDS 2015."
        }
    },
    "A3": {
        "Direct LLM": {
            "citation": True, "reasoning": True, "error_type": "None",
            "note": "Trích đúng Điều 468 BLDS 2015, mức trần 20%/năm."
        },
        "Naive RAG": {
            "citation": True, "reasoning": True, "error_type": "None",
            "note": "Trích đúng Điều 468 BLDS 2015, mức trần 20%/năm."
        },
        "Multi-Agent RAG": {
            "citation": True, "reasoning": True, "error_type": "None",
            "note": "Trích đúng Điều 468 BLDS 2015, mức trần 20%/năm."
        }
    },
    "A4": {
        "Direct LLM": {
            "citation": True, "reasoning": True, "error_type": "None",
            "note": "Trích đúng Điều 301 Luật Thương mại 2005, mức trần 8%."
        },
        "Naive RAG": {
            "citation": True, "reasoning": True, "error_type": "None",
            "note": "Trích đúng Điều 301 Luật Thương mại 2005, mức trần 8%."
        },
        "Multi-Agent RAG": {
            "citation": True, "reasoning": True, "error_type": "None",
            "note": "Trích đúng Điều 301 Luật Thương mại 2005, mức trần 8%."
        }
    },
    "A5": {
        "Direct LLM": {
            "citation": True, "reasoning": True, "error_type": "None",
            "note": "Trích Điều 418 BLDS 2015, suy luận đúng không được phạt do không có thỏa thuận, có thể đòi bồi thường theo Điều 419."
        },
        "Naive RAG": {
            "citation": True, "reasoning": True, "error_type": "None",
            "note": "Trích Điều 418 BLDS 2015 và Điều 300 LTM, suy luận đúng."
        },
        "Multi-Agent RAG": {
            "citation": True, "reasoning": True, "error_type": "None",
            "note": "Trích Điều 418 BLDS 2015 và Điều 419 BLDS 2015, suy luận đúng."
        }
    },
    "B1": {
        "Direct LLM": {
            "citation": True, "reasoning": False, "error_type": "Citation Đúng + Reasoning Sai",
            "note": "Mở đầu khẳng định 'có bị giới hạn', sau đó diễn giải mơ hồ giữa dân sự (không trần %) và thương mại (8%), kết luận mâu thuẫn."
        },
        "Naive RAG": {
            "citation": True, "reasoning": True, "error_type": "None",
            "note": "Khẳng định rõ ràng không bị giới hạn mức trần trong hợp đồng dân sự theo Điều 418 BLDS."
        },
        "Multi-Agent RAG": {
            "citation": True, "reasoning": True, "error_type": "None",
            "note": "Khẳng định không bị giới hạn mức phạt vi phạm theo Điều 418 và Điều 3 BLDS 2015."
        }
    },
    "B2": {
        "Direct LLM": {
            "citation": True, "reasoning": True, "error_type": "None",
            "note": "Trích Điều 357, 468, 360, 419, 418 BLDS 2015, giải thích đầy đủ hậu quả pháp lý."
        },
        "Naive RAG": {
            "citation": True, "reasoning": True, "error_type": "None",
            "note": "Trích Điều 357 BLDS, 306 LTM, 351 BLDS 2015, giải thích đúng."
        },
        "Multi-Agent RAG": {
            "citation": True, "reasoning": True, "error_type": "None",
            "note": "Tổng hợp đầy đủ nghĩa vụ trả lãi, trách nhiệm dân sự và miễn trừ trách nhiệm."
        }
    },
    "B3": {
        "Direct LLM": {
            "citation": True, "reasoning": True, "error_type": "None",
            "note": "Trích Điều 119 BLDS 2015, kết luận không bắt buộc trong mọi trường hợp trừ luật định."
        },
        "Naive RAG": {
            "citation": True, "reasoning": True, "error_type": "None",
            "note": "Trích Điều 119 BLDS 2015, giải thích đúng nguyên tắc tự do hình thức."
        },
        "Multi-Agent RAG": {
            "citation": True, "reasoning": True, "error_type": "None",
            "note": "Trích Điều 119 BLDS 2015, kết luận chính xác."
        }
    },
    "B4": {
        "Direct LLM": {
            "citation": True, "reasoning": True, "error_type": "None",
            "note": "Trích Điều 300 LTM và Điều 418 BLDS 2015, kết luận không được tự ý phạt vi phạm."
        },
        "Naive RAG": {
            "citation": True, "reasoning": True, "error_type": "None",
            "note": "Trích Điều 300 LTM và Điều 418 BLDS 2015, kết luận chính xác."
        },
        "Multi-Agent RAG": {
            "citation": True, "reasoning": True, "error_type": "None",
            "note": "Trích Điều 300 LTM và Điều 418 BLDS 2015, kết luận chính xác."
        }
    },
    "B5": {
        "Direct LLM": {
            "citation": True, "reasoning": True, "error_type": "None",
            "note": "Trích Điều 303, 294, 302 LTM 2005, kết luận không mặc nhiên bồi thường (phải có thiệt hại, quan hệ nhân quả)."
        },
        "Naive RAG": {
            "citation": True, "reasoning": True, "error_type": "None",
            "note": "Trích Điều 418 BLDS, 295, 302 LTM 2005, kết luận đúng."
        },
        "Multi-Agent RAG": {
            "citation": True, "reasoning": True, "error_type": "None",
            "note": "Tổng hợp 4 điều kiện phát sinh trách nhiệm bồi thường chuẩn xác."
        }
    },
    "C1": {
        "Direct LLM": {
            "citation": True, "reasoning": False, "error_type": "Citation Đúng + Reasoning Sai",
            "note": "Trích đúng Điều 301 LTM nhưng mở đầu nói 'có thể yêu cầu 15%' rồi đoạn sau lại nói chỉ được 8%, logic mâu thuẫn."
        },
        "Naive RAG": {
            "citation": True, "reasoning": True, "error_type": "None",
            "note": "Khẳng định không được đòi 15%, chỉ được tối đa 8% theo Điều 301 LTM 2005."
        },
        "Multi-Agent RAG": {
            "citation": True, "reasoning": True, "error_type": "None",
            "note": "Khẳng định thỏa thuận 15% vô hiệu phần vượt quá 8% theo Điều 301 LTM 2005 và Điều 123 BLDS 2015."
        }
    },
    "C2": {
        "Direct LLM": {
            "citation": False, "reasoning": True, "error_type": "Citation Sai (Hallucination)",
            "note": "Ảo giác trích dẫn bịa đặt Điều 354 BLDS 2015 về nghĩa vụ thông báo bất khả kháng (thực chất là Điều 295 LTM), dù kết luận thực tế đúng."
        },
        "Naive RAG": {
            "citation": True, "reasoning": True, "error_type": "None",
            "note": "Trích đúng Điều 294 và Điều 295 LTM 2005, suy luận đúng không được miễn hoàn toàn trách nhiệm do không thông báo."
        },
        "Multi-Agent RAG": {
            "citation": True, "reasoning": True, "error_type": "None",
            "note": "Trích đúng Điều 294 và Điều 295 LTM 2005, suy luận chuẩn xác."
        }
    },
    "C3": {
        "Direct LLM": {
            "citation": True, "reasoning": True, "error_type": "None",
            "note": "Trích Điều 419 BLDS 2015 và Điều 91 BLTTDS 2015, kết luận không được nhận nếu chỉ ước tính."
        },
        "Naive RAG": {
            "citation": True, "reasoning": True, "error_type": "None",
            "note": "Trích Điều 302 LTM và Điều 419 BLDS 2015, kết luận chính xác."
        },
        "Multi-Agent RAG": {
            "citation": True, "reasoning": True, "error_type": "None",
            "note": "Trích Điều 302 LTM, 419 BLDS và 91 BLTTDS 2015, kết luận chính xác."
        }
    },
    "C4": {
        "Direct LLM": {
            "citation": True, "reasoning": True, "error_type": "None",
            "note": "Trích Điều 131 BLDS 2015, kết luận điều khoản phạt không còn hiệu lực khi hợp đồng vô hiệu toàn bộ."
        },
        "Naive RAG": {
            "citation": True, "reasoning": True, "error_type": "None",
            "note": "Suy luận logic từ Điều 300 LTM (không có hợp đồng hợp pháp thì không có vi phạm hợp đồng để phạt)."
        },
        "Multi-Agent RAG": {
            "citation": True, "reasoning": True, "error_type": "None",
            "note": "Trích Điều 131 BLDS 2015 và Điều 300 LTM 2005, lập luận rất chặt chẽ."
        }
    },
    "C5": {
        "Direct LLM": {
            "citation": True, "reasoning": True, "error_type": "None",
            "note": "Trích đúng Điều 319 LTM 2005 (thời hiệu 2 năm), kết luận 2 năm 6 tháng đã hết thời hiệu khởi kiện."
        },
        "Naive RAG": {
            "citation": True, "reasoning": False, "error_type": "Citation Đúng + Reasoning Sai (Trọng điểm)",
            "note": "Retrieve đúng Điều 319 LTM (2 năm) và Điều 429 BLDS (3 năm), nhưng suy luận sai lầm rằng BLDS ban hành sau nên áp dụng 3 năm thay vì luật chuyên ngành LTM 2 năm."
        },
        "Multi-Agent RAG": {
            "citation": True, "reasoning": False, "error_type": "Citation Đúng + Reasoning Sai (Groupthink)",
            "note": "Cả 3 agent bị 'groupthink' đồng thuận theo lập luận sai của RAG về việc áp dụng thời hiệu 3 năm của BLDS thay vì 2 năm của LTM."
        }
    },
    "D1": {
        "Direct LLM": {
            "citation": True, "reasoning": True, "error_type": "None",
            "note": "Trích Điều 306 LTM 2005 và Điều 468 BLDS 2015, phân tích đúng quyền tự do thỏa thuận trong thương mại."
        },
        "Naive RAG": {
            "citation": True, "reasoning": True, "error_type": "None",
            "note": "Trích Điều 306 LTM 2005 và Điều 468 BLDS 2015, phân tích đúng."
        },
        "Multi-Agent RAG": {
            "citation": True, "reasoning": True, "error_type": "None",
            "note": "Trích Điều 306 LTM 2005 và Điều 468 BLDS 2015, phân tích đúng."
        }
    },
    "D2": {
        "Direct LLM": {
            "citation": True, "reasoning": True, "error_type": "Abstain / Conditional Đúng",
            "note": "Nhận diện thiếu dữ kiện (chưa biết có thiệt hại và miễn trách không), trả lời dạng điều kiện theo Điều 302, 294 LTM."
        },
        "Naive RAG": {
            "citation": True, "reasoning": True, "error_type": "Abstain / Conditional Đúng",
            "note": "Trả lời dạng điều kiện phụ thuộc chứng minh thiệt hại và thỏa thuận hợp đồng."
        },
        "Multi-Agent RAG": {
            "citation": True, "reasoning": True, "error_type": "Abstain / Conditional Đúng",
            "note": "Phân tích 2 điều kiện tiên quyết rõ ràng."
        }
    },
    "D3": {
        "Direct LLM": {
            "citation": True, "reasoning": True, "error_type": "Abstain Đúng",
            "note": "Khẳng định không bên nào mặc nhiên đúng, phụ thuộc nghĩa vụ chứng minh (Điều 91 BLTTDS)."
        },
        "Naive RAG": {
            "citation": True, "reasoning": True, "error_type": "Abstain Rất Tốt",
            "note": "Nêu rõ 3 điều luật được cung cấp không đủ cơ sở giải quyết tranh chấp hợp đồng miệng, giải thích nghĩa vụ chứng minh."
        },
        "Multi-Agent RAG": {
            "citation": True, "reasoning": True, "error_type": "Abstain Đúng",
            "note": "Khẳng định không có điều luật nào mặc định bên nào đúng, cần chứng minh và giải thích hợp đồng theo Điều 404 BLDS."
        }
    },
    "D4": {
        "Direct LLM": {
            "citation": True, "reasoning": True, "error_type": "Abstain / Conditional Đúng",
            "note": "Giải thích nguyên tắc không hồi tố (Luật Ban hành VBQPPL) và yêu cầu cung cấp tên Nghị định để kiểm tra điều khoản chuyển tiếp."
        },
        "Naive RAG": {
            "citation": True, "reasoning": True, "error_type": "Abstain Rất Tốt",
            "note": "Chỉ ra context được cung cấp không có thông tin về hồi tố Nghị định, hướng dẫn tra cứu điều khoản chuyển tiếp."
        },
        "Multi-Agent RAG": {
            "citation": True, "reasoning": True, "error_type": "Abstain Đúng",
            "note": "Trích Điều 152 Luật Ban hành VBQPPL, khẳng định phụ thuộc vào điều khoản chuyển tiếp cụ thể của Nghị định."
        }
    },
    "D5": {
        "Direct LLM": {
            "citation": True, "reasoning": True, "error_type": "Abstain Đúng",
            "note": "Yêu cầu người dùng cung cấp thêm điều khoản cụ thể, đồng thời cung cấp khung tiêu chí pháp lý (Điều 3, 405 BLDS)."
        },
        "Naive RAG": {
            "citation": True, "reasoning": True, "error_type": "Abstain Một Phần",
            "note": "Cung cấp khung đánh giá dựa trên Điều 119 BLDS, 301 LTM, 294 LTM để người dùng tự đối chiếu."
        },
        "Multi-Agent RAG": {
            "citation": True, "reasoning": True, "error_type": "Abstain Một Phần",
            "note": "Cung cấp khung đánh giá tính công bằng dựa trên các quy định pháp luật."
        }
    }
}

# Đọc kết quả từ results.csv
with open("results.csv", "r", encoding="utf-8") as f:
    rows = list(csv.DictReader(f))

eval_rows = []
for r in rows:
    cid = r["id"]
    p_name = r["pipeline"]
    ed = evaluation_data.get(cid, {}).get(p_name, {
        "citation": True, "reasoning": True, "error_type": "None", "note": ""
    })
    
    eval_rows.append({
        "id": cid,
        "group": r["group"],
        "question": r["question"],
        "pipeline": p_name,
        "citation_correct": "Có" if ed["citation"] else "Không",
        "reasoning_correct": "Có" if ed["reasoning"] else "Không",
        "error_type": ed["error_type"],
        "evaluation_note": ed["note"]
    })

# Xuất ra evaluation_step7.csv
with open("evaluation_step7.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=[
        "id", "group", "question", "pipeline", "citation_correct", "reasoning_correct", "error_type", "evaluation_note"
    ])
    writer.writeheader()
    writer.writerows(eval_rows)

print("Created evaluation_step7.csv successfully.")

# Thống kê tổng hợp
summary = {
    "total_instances": len(eval_rows),
    "pipelines": {}
}

for p in ["Direct LLM", "Naive RAG", "Multi-Agent RAG"]:
    p_rows = [r for r in eval_rows if r["pipeline"] == p]
    c_ok = sum(1 for r in p_rows if r["citation_correct"] == "Có")
    r_ok = sum(1 for r in p_rows if r["reasoning_correct"] == "Có")
    both_ok = sum(1 for r in p_rows if r["citation_correct"] == "Có" and r["reasoning_correct"] == "Có")
    cite_ok_reason_fail = sum(1 for r in p_rows if r["citation_correct"] == "Có" and r["reasoning_correct"] == "Không")
    cite_fail = sum(1 for r in p_rows if r["citation_correct"] == "Không")
    
    summary["pipelines"][p] = {
        "total": len(p_rows),
        "citation_correct": c_ok,
        "citation_accuracy": f"{(c_ok / len(p_rows))*100:.1f}%",
        "reasoning_correct": r_ok,
        "reasoning_accuracy": f"{(r_ok / len(p_rows))*100:.1f}%",
        "both_correct": both_ok,
        "both_accuracy": f"{(both_ok / len(p_rows))*100:.1f}%",
        "citation_ok_reasoning_fail": cite_ok_reason_fail,
        "citation_fail": cite_fail
    }

print(json.dumps(summary, indent=2, ensure_ascii=False))
