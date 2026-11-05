"""
Mô-đun định nghĩa lớp cơ sở trừu tượng (Abstract Base Class) cho các pipeline suy luận.
Tuân thủ nguyên tắc Interface Segregation và Dependency Inversion.
"""

from abc import ABC, abstractmethod
from src.models.schemas import LegalTestCase, PipelineOutput


class BasePipeline(ABC):
    """
    Lớp cơ sở trừu tượng cho toàn bộ các kiến trúc đối chứng (B0 -> B4).
    """

    def __init__(self, name: str) -> None:
        """
        Khởi tạo pipeline với tên định danh.

        Args:
            name (str): Tên của baseline (ví dụ: 'B0_Direct_LLM', 'B1_Naive_RAG').
        """
        self.name = name

    @abstractmethod
    def run(self, test_case: LegalTestCase) -> PipelineOutput:
        """
        Thực thi quy trình xử lý một tình huống pháp lý.

        Args:
            test_case (LegalTestCase): Đối tượng chứa dữ liệu tình huống kiểm thử.

        Returns:
            PipelineOutput: Kết quả xử lý chuẩn hóa của pipeline.
        """
        pass