"""Đăng ký các cấu hình và dựng pipeline theo tên."""
from legal_verify.pipelines.b0_direct import DirectPipeline

CONFIGS = {"b0": DirectPipeline}


def build_pipeline(name, llm, retriever=None, k=5):
    """Dựng pipeline theo tên cấu hình; B0 bỏ qua retriever và k.

    Raises:
        ValueError: tên cấu hình không có trong CONFIGS.
    """
    if name not in CONFIGS:
        raise ValueError(f"cấu hình '{name}' không tồn tại (có: {', '.join(sorted(CONFIGS))})")
    return CONFIGS[name](llm)  # Task 6 thêm b1, b1plus (cần retriever và k) cùng nhánh dựng tương ứng
