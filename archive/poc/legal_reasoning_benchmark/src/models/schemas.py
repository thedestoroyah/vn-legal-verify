"""
Mô-đun định nghĩa các cấu trúc dữ liệu chuẩn (Schemas) cho toàn bộ hệ thống.
Sử dụng Pydantic để đảm bảo tính toàn vẹn và hợp lệ của kiểu dữ liệu.
"""

from typing import List, Optional, Dict, Any
from pydantic import BaseModel, Field 


class LegalTestCase(BaseModel):
    """
    Cấu trúc dữ liệu đại diện cho một tình huống pháp lý kiểm thử.
    """
    id: str = Field(..., description="Mã định danh duy nhất của tình huống kiểm thử")
    group: str = Field(..., description="Phân nhóm kiểm thử (A, B, C, D)")
    question: str = Field(..., description="Nội dung câu hỏi pháp lý")
    gold_citations: Optional[List[str]] = Field(default=[], description="Danh sách điều luật căn cứ chuẩn")
    gold_conclusion: Optional[str] = Field(default=None, description="Kết luận chuẩn chấp nhận được")
    requires_abstention: bool = Field(default=False, description="Tình huống có yêu cầu từ chối an toàn hay không")


class SubClaimVerification(BaseModel):
    """
    Kết quả kiểm chứng độc lập cho từng mệnh đề đơn lẻ.
    """
    sub_claim: str = Field(..., description="Nội dung mệnh đề được phân rã")
    cited_provisions: List[str] = Field(default=[], description="Danh sách điều khoản được viện dẫn cho mệnh đề")
    nli_label: str = Field(..., description="Nhãn quan hệ suy luận: Entailment, Contradiction, Neutral")
    is_valid_citation: bool = Field(..., description="Điều khoản trích dẫn có tồn tại và còn hiệu lực không")


class PipelineOutput(BaseModel):
    """
    Cấu trúc dữ liệu đầu ra chuẩn hóa cho mọi baseline (B0 -> B4).
    """
    case_id: str = Field(..., description="Mã tình huống tương ứng")
    pipeline_name: str = Field(..., description="Tên baseline thực thi (B0, B1, B2, B3, B4)")
    raw_answer: str = Field(..., description="Toàn văn câu trả lời cuối cùng do hệ thống sinh ra")
    extracted_citations: List[str] = Field(default=[], description="Danh sách các điều/khoản trích dẫn trích xuất được")
    is_abstained: bool = Field(default=False, description="Hệ thống có chủ động từ chối trả lời/đưa ra cảnh báo thiếu căn cứ hay không")
    retrieved_contexts: List[str] = Field(default=[], description="Danh sách các đoạn văn bản luật được truy xuất")
    execution_trace: Dict[str, Any] = Field(default={}, description="Vết thực thi chi tiết (vòng tranh luận, critique logs, v.v.)")
    claim_verifications: Optional[List[SubClaimVerification]] = Field(default=None, description="Chi tiết kiểm chứng từng mệnh đề nếu có")