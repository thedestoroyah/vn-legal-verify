"""Cầu nối tới bản chép vn-legal-qa trong vendor/: thêm nó vào sys.path và re-export các hàm dùng lại (không sửa mã trong đó)."""
import contextlib
import hashlib
import os
import sys
from pathlib import Path

from legal_verify.retrieval_cache import CachedRetriever

ROOT = Path(__file__).resolve().parent.parent
# Giây chờ mỗi yêu cầu: nhà cung cấp thỉnh thoảng treo yêu cầu, mặc định 600 giây của SDK làm kẹt cả lượt chạy (khoá Gemini miễn phí nên đặt 25)
CALL_TIMEOUT = float(os.environ.get("LLM_CALL_TIMEOUT", 300))
QA_DIR = ROOT / "vendor" / "vn-legal-qa"


def ensure_qa_path():
    """Chèn QA_DIR vào đầu sys.path và trả về QA_DIR.

    Raises:
        RuntimeError: QA_DIR/src không tồn tại.
    """
    if not (QA_DIR / "src").is_dir():
        raise RuntimeError(f"không thấy vn-legal-qa tại {QA_DIR} (xem vendor/vn-legal-qa/README.md)")
    if str(QA_DIR) not in sys.path:
        sys.path.insert(0, str(QA_DIR))
    return QA_DIR


ensure_qa_path()

from eval.metrics import article_ranking, mean, recall_at  # noqa: E402
from src.generation.citations import cited_ids  # noqa: E402
from src.generation.llm import LLM, from_env, parse_json  # noqa: E402
from src.ingestion.legal_chunker import article_chunks, article_key  # noqa: E402

__all__ = ["ROOT", "QA_DIR", "ensure_qa_path", "LLM", "parse_json", "cited_ids", "article_key",
           "article_chunks", "article_ranking", "recall_at", "mean", "load_llm", "load_retriever"]


def load_llm(prefix):
    """Dựng LLM từ biến môi trường/.env của repo này.

    Args:
        prefix: "LLM" cho tác tử, "JUDGE" cho giám khảo; cache ở ROOT/.cache/<prefix thường>.

    Raises:
        RuntimeError: thiếu biến bắt buộc.
    """
    return from_env(prefix, cache_dir=ROOT / ".cache" / prefix.lower(), env_path=ROOT / ".env", timeout=CALL_TIMEOUT)


def load_retriever(variant="clause_header"):
    """Dựng bộ truy xuất của vn-legal-qa (tải mô hình ML, chậm), có nhớ kết quả xuống đĩa; chỉ gọi khi thật sự cần."""
    from src.retrieval.retriever import load_retriever as _load  # import trễ để không nạp ML khi import module
    # đường dẫn dữ liệu của vn-legal-qa là tương đối nên phải chdir
    with contextlib.chdir(QA_DIR):
        inner = _load(variant, db_path=QA_DIR / "chroma_db")
    corpus = hashlib.sha256((QA_DIR / "data/processed/chunks.jsonl").read_bytes()).hexdigest()[:12]  # đổi kho thì sang thư mục cache khác
    return CachedRetriever(inner, ROOT / ".cache" / "retrieval" / f"{variant}-{corpus}")
