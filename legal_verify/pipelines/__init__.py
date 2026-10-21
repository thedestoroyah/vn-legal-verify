"""Đăng ký các cấu hình và dựng pipeline theo tên."""
from legal_verify.pipelines.b0_direct import DirectPipeline
from legal_verify.pipelines.b1_rag import NaiveRagPipeline
from legal_verify.pipelines.b1plus_reflect import SelfReflectPipeline

CONFIGS = {"b0": DirectPipeline, "b1": NaiveRagPipeline, "b1plus": SelfReflectPipeline}


def build_pipeline(name, llm, retriever=None, k=5):
    """Dựng pipeline theo tên cấu hình; B0 bỏ qua retriever và k.

    Raises:
        ValueError: tên cấu hình không có trong CONFIGS, hoặc b1/b1plus thiếu retriever.
    """
    if name not in CONFIGS:
        raise ValueError(f"cấu hình '{name}' không tồn tại (có: {', '.join(sorted(CONFIGS))})")
    if name == "b0":
        return CONFIGS[name](llm)
    if retriever is None:
        raise ValueError(f"cấu hình '{name}' cần retriever")
    return CONFIGS[name](llm, retriever, k)
