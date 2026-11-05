"""Đăng ký các cấu hình và dựng pipeline theo tên."""
from legal_verify.pipelines.b0_direct import DirectPipeline
from legal_verify.pipelines.b1_rag import NaiveRagPipeline
from legal_verify.pipelines.b1plus_reflect import SelfReflectPipeline
from legal_verify.pipelines.b2_debate import DebatePipeline
from legal_verify.pipelines.b3_tools import ToolVerifyPipeline

CONFIGS = {"b0": DirectPipeline, "b1": NaiveRagPipeline, "b1plus": SelfReflectPipeline, "b2": DebatePipeline, "b3": ToolVerifyPipeline}
NEEDS_STORE = frozenset({"b3"})  # cấu hình cần ArticleStore để kiểm chứng bằng công cụ


def build_pipeline(name, llm, retriever=None, k=5, store=None, tau=0.0):
    """Dựng pipeline theo tên cấu hình; B0 bỏ qua retriever và k. `tau` dành cho B4 (Task 6), chưa dùng.

    Raises:
        ValueError: tên cấu hình không có trong CONFIGS, thiếu retriever, hoặc cấu hình thuộc NEEDS_STORE thiếu store.
    """
    if name not in CONFIGS:
        raise ValueError(f"cấu hình '{name}' không tồn tại (có: {', '.join(sorted(CONFIGS))})")
    if name == "b0":
        return CONFIGS[name](llm)
    if retriever is None:
        raise ValueError(f"cấu hình '{name}' cần retriever")
    if name in NEEDS_STORE:
        if store is None:
            raise ValueError(f"cấu hình '{name}' cần store (ArticleStore)")
        return CONFIGS[name](llm, retriever, store, k)
    return CONFIGS[name](llm, retriever, k)
