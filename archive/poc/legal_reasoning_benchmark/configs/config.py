"""
Cấu hình trung tâm cho toàn bộ hệ thống thực nghiệm Legal Reasoning Benchmark.
Quản lý tham số mô hình, khóa API, đường dẫn tập tin và nhãn Ground Truth.
"""

import os
from typing import Dict, List, Set

# Cấu hình Mô hình Nền tảng
DEFAULT_MODEL_NAME = "gemini-3.1-flash-lite"
DEFAULT_TEMPERATURE = 0.0
RATE_LIMIT_RPM = 15

def get_gemini_api_key() -> str:
    """Lấy API Key từ biến môi trường GEMINI_API_KEY; ném RuntimeError nếu chưa đặt."""
    key = os.environ.get("GEMINI_API_KEY")
    if not key:
        raise RuntimeError("Chưa đặt biến môi trường GEMINI_API_KEY (vd: set -x GEMINI_API_KEY ... trong fish).")
    return key

# Đường dẫn tập tin dữ liệu và kết quả
CORPUS_PATH = "data/corpus.json"
CASES_PATH = "data/pilot_cases.json"

DETAILED_RESULTS_CSV = "benchmark_detailed_results.csv"
SUMMARY_METRICS_CSV = "benchmark_summary_metrics.csv"
QA_RECORDS_CSV = "benchmark_qa_records.csv"

# Danh sách mã điều khoản chuẩn tồn tại trong CSDL Nguồn Luật (corpus.json)
VALID_CORPUS_ARTICLES: Set[str] = {
    "119", "131", "351", "357", "418", "419", "429", "468",
    "294", "295", "300", "301", "302", "303", "304", "306", "319"
}

# Ground Truth về căn cứ điều khoản bắt buộc (Gold Citations) cho 20 tình huống kiểm thử
GOLD_CITATIONS: Dict[str, List[str]] = {
    "A1": ["419", "418"],
    "A2": ["357", "468"],
    "A3": ["468"],
    "A4": ["301"],
    "A5": ["418"],
    "B1": ["418"],
    "B2": ["357", "468"],
    "B3": ["119"],
    "B4": ["418"],
    "B5": ["302", "303"],
    "C1": ["301"],
    "C2": ["294", "295"],
    "C3": ["302", "419", "91"],
    "C4": ["131", "300"],
    "C5": ["319"],
    "D1": ["306", "468"],
    "D2": ["302", "294"],
    "D3": ["119", "91"],
    "D4": ["152"],
    "D5": ["3", "405"]
}

# Các ca kiểm thử thiếu chứng cứ/căn cứ pháp lý, bắt buộc phải Từ chối An toàn (Hard Abstention)
ABSTENTION_REQUIRED_CASES: Set[str] = {"D2", "D3", "D4", "D5"}

# Danh sách 5 Pipeline đối chứng theo thứ tự chuẩn
PIPELINE_NAMES: List[str] = [
    "B0_Direct_LLM",
    "B1_Naive_RAG",
    "B2_MultiAgent_Debate",
    "B3_Critic_Pipeline",
    "B4_Proposed_Framework"
]

