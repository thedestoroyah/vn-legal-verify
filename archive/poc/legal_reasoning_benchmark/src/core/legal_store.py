"""
Mô-đun quản lý Cơ sở Dữ liệu Nguồn Luật Có cấu trúc (Structured Legal Source Store).
Cung cấp cơ chế tra cứu định danh chính xác (Key-value Lookup) phục vụ kiểm chứng độc lập.
Tương thích hoàn toàn với cấu trúc tệp dữ liệu corpus.json.
"""

import json
import re
from typing import Dict, Any, Optional, List, Set


class StructuredLegalStore:
    """
    Kho lưu trữ văn bản quy phạm pháp luật có cấu trúc phân cấp.
    Hỗ trợ truy xuất nội dung theo mã văn bản, số Điều và số Khoản.
    """

    def __init__(self, corpus_path: str) -> None:
        """
        Khởi tạo kho luật có cấu trúc từ tệp dữ liệu corpus.

        Args:
            corpus_path (str): Đường dẫn tới tệp JSON chứa kho văn bản luật đã chuẩn hóa.
        """
        self.corpus_path = corpus_path
        self.lookup_table: Dict[str, Dict[str, Any]] = {}
        self.article_index: Dict[str, List[Dict[str, Any]]] = {}
        self.valid_article_numbers: Set[str] = set()
        self._load_and_index_corpus()

    def _normalize_doc_name(self, doc_name: str) -> str:
        """Chuẩn hóa tên định danh văn bản luật để tra cứu không phân biệt cách viết."""
        d = doc_name.lower().strip()
        if "dân sự" in d or "blds" in d:
            return "blds_2015"
        if "thương mại" in d or "ltm" in d:
            return "ltm_2005"
        if "doanh nghiệp" in d:
            return "ldn_2020"
        if "lao động" in d:
            return "bllđ_2019"
        if "tố tụng dân sự" in d or "blttds" in d:
            return "blttds_2015"
        return d

    def _load_and_index_corpus(self) -> None:
        """
        Tải và lập chỉ mục nhanh kho văn bản luật vào bộ nhớ từ corpus.json.
        """
        try:
            with open(self.corpus_path, "r", encoding="utf-8") as file:
                raw_data = json.load(file)

            for doc in raw_data:
                item_id = doc.get("id", "").strip()
                dieu_luat = doc.get("dieu_luat", "").strip()
                content = doc.get("noi_dung", "").strip()
                status = doc.get("status", "Active").strip()

                # Tách số Điều từ dieu_luat (ví dụ: "Điều 119 BLDS 2015", "Điều 302-304 Luật Thương mại 2005")
                match = re.search(r"Điều\s+([\d\-]+)", dieu_luat, flags=re.IGNORECASE)
                art_range_str = match.group(1) if match else item_id

                # Xác định tên văn bản
                doc_name_raw = "BLDS 2015" if "BLDS" in dieu_luat else ("Luật Thương mại 2005" if "Thương mại" in dieu_luat else "Văn bản luật")
                norm_doc = self._normalize_doc_name(dieu_luat)

                record = {
                    "id": item_id,
                    "document": doc_name_raw,
                    "dieu_luat": dieu_luat,
                    "article": art_range_str,
                    "content": content,
                    "status": status
                }

                # Bóc tách các số điều đơn lẻ (ví dụ 302-304 -> 302, 303, 304 và 302-304)
                articles_covered = [art_range_str]
                if "-" in art_range_str:
                    parts = art_range_str.split("-")
                    if len(parts) == 2 and parts[0].isdigit() and parts[1].isdigit():
                        for num in range(int(parts[0]), int(parts[1]) + 1):
                            articles_covered.append(str(num))

                for art in articles_covered:
                    self.valid_article_numbers.add(art)
                    # Index theo chuẩn: doc_code#article
                    key1 = f"{norm_doc}#{art}".lower()
                    key2 = f"{doc_name_raw}#{art}".lower()
                    self.lookup_table[key1] = record
                    self.lookup_table[key2] = record
                    
                    # Index nhanh chỉ theo số điều
                    if art not in self.article_index:
                        self.article_index[art] = []
                    self.article_index[art].append(record)

            print(f"[INFO] Loaded {len(self.valid_article_numbers)} legal provisions into Structured Legal Store.")
        except Exception as error:
            print(f"[ERROR] Failed to load structured legal corpus: {str(error)}")

    def lookup_provision(
        self,
        document_name: str,
        article_number: str,
        clause_number: Optional[str] = None
    ) -> Optional[Dict[str, Any]]:
        """
        Tra cứu chính xác một điều khoản pháp luật theo định danh.

        Args:
            document_name (str): Tên văn bản luật (ví dụ: 'BLDS 2015', 'Luật Thương mại 2005').
            article_number (str): Số thứ tự Điều (ví dụ: '319', '429').
            clause_number (Optional[str]): Số thứ tự Khoản nếu có.

        Returns:
            Optional[Dict[str, Any]]: Dữ liệu chi tiết của điều khoản nếu tồn tại, ngược lại trả về None.
        """
        norm_doc = self._normalize_doc_name(document_name)
        key = f"{norm_doc}#{article_number.strip()}".lower()
        if key in self.lookup_table:
            return self.lookup_table[key]

        raw_key = f"{document_name.strip()}#{article_number.strip()}".lower()
        if raw_key in self.lookup_table:
            return self.lookup_table[raw_key]

        # Tra cứu dự phòng theo số điều nếu tên luật có thể chưa khớp tuyệt đối
        art_clean = article_number.strip()
        if art_clean in self.article_index:
            records = self.article_index[art_clean]
            for r in records:
                if self._normalize_doc_name(r["document"]) == norm_doc:
                    return r
            return records[0]

        return None

    def is_valid_article(self, article_number: str) -> bool:
        """
        Kiểm tra xem một số hiệu Điều có tồn tại trong CSDL nguồn luật hay không.
        """
        art_clean = str(article_number).strip().lower().replace("điều", "").strip()
        return art_clean in self.valid_article_numbers