"""
Mô-đun quản lý việc truy xuất văn bản pháp luật dựa trên tìm kiếm tương đồng TF-IDF và Cosine Similarity.
Tương thích hoàn toàn với cấu trúc tệp dữ liệu corpus.json.
"""

import json
from typing import List, Dict, Any
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


class SimpleHybridRetriever:
    """
    Bộ truy xuất tài liệu kết hợp TF-IDF và trích xuất ngữ cảnh pháp luật.
    Được chuẩn hóa cho quy trình thực nghiệm đối chứng.
    """

    def __init__(self, corpus_path: str, top_k: int = 3) -> None:
        """
        Khởi tạo bộ truy xuất văn bản.

        Args:
            corpus_path (str): Đường dẫn tới tệp JSON chứa dữ liệu corpus văn bản luật.
            top_k (int): Số lượng đoạn văn bản tối đa cần truy xuất cho mỗi truy vấn.
        """
        self.top_k = top_k
        self.documents: List[Dict[str, Any]] = []
        self.corpus_texts: List[str] = []
        self.vectorizer = TfidfVectorizer()
        self._initialize_corpus(corpus_path)

    def _initialize_corpus(self, corpus_path: str) -> None:
        """
        Đọc và xây dựng ma trận trọng số TF-IDF cho tập văn bản luật từ corpus.json.
        """
        try:
            with open(corpus_path, "r", encoding="utf-8") as file:
                self.documents = json.load(file)

            for doc in self.documents:
                dieu_luat = doc.get("dieu_luat", "").strip()
                noi_dung = doc.get("noi_dung", "").strip()
                doc_text = f"{dieu_luat}: {noi_dung}" if dieu_luat else noi_dung
                self.corpus_texts.append(doc_text)

            if self.corpus_texts:
                self.tfidf_matrix = self.vectorizer.fit_transform(self.corpus_texts)
            print(f"[INFO] Hybrid Retriever initialized with {len(self.documents)} documents.")
        except Exception as error:
            print(f"[ERROR] Retriever initialization failed: {str(error)}")

    def retrieve(self, query: str) -> List[str]:
        """
        Truy xuất danh sách các đoạn văn bản luật có liên quan nhất với câu hỏi.

        Args:
            query (str): Câu hỏi pháp lý của người dùng.

        Returns:
            List[str]: Danh sách các đoạn văn bản luật được trích xuất tương ứng.
        """
        if not self.corpus_texts:
            return []

        query_vector = self.vectorizer.transform([query])
        similarity_scores = cosine_similarity(query_vector, self.tfidf_matrix).flatten()
        top_indices = similarity_scores.argsort()[-self.top_k:][::-1]

        results = []
        for idx in top_indices:
            results.append(self.corpus_texts[idx])
        return results

    def retrieve_titles(self, query: str) -> List[str]:
        """
        Truy xuất danh sách tiêu đề ngắn gọn (dieu_luat) của các văn bản phù hợp nhất.
        """
        if not self.documents:
            return []

        query_vector = self.vectorizer.transform([query])
        similarity_scores = cosine_similarity(query_vector, self.tfidf_matrix).flatten()
        top_indices = similarity_scores.argsort()[-self.top_k:][::-1]

        return [self.documents[idx].get("dieu_luat", "") for idx in top_indices]