"""Đăng ký các cấu hình và dựng pipeline theo tên."""
from functools import partial

from legal_verify.pipelines.b0_direct import DirectPipeline
from legal_verify.pipelines.b1_rag import NaiveRagPipeline
from legal_verify.pipelines.b1_wide import WideRagPipeline
from legal_verify.pipelines.b1plus_reflect import SelfReflectPipeline
from legal_verify.pipelines.b2_debate import DebatePipeline
from legal_verify.pipelines.b3_tools import ToolVerifyPipeline
from legal_verify.pipelines.b4_framework import FrameworkPipeline
from legal_verify.pipelines.b4_v2 import CrossCriticPipeline, LeanFrameworkPipeline

# B4 và 4 biến thể ablation dùng chung một lớp, chỉ khác cờ tắt/bật khối
B4_FLAGS = {"b4": {}, "b4_no_debate": {"debate": False}, "b4_no_verify": {"verify": False},
            "b4_no_hierarchy": {"hierarchy": False}, "b4_no_gate": {"gate": False},
            "b4_xn": {"confirm": True}}  # Kế hoạch 8: cổng xác nhận trước khi từ chối, ngoài 10 cấu hình đăng ký trước
CONFIGS = {"b0": DirectPipeline, "b1": NaiveRagPipeline, "b1plus": SelfReflectPipeline, "b2": DebatePipeline,
           "b1_wide": WideRagPipeline,  # Kế hoạch 4: thực nghiệm bổ sung, không thuộc 10 cấu hình đăng ký trước
           "b4_v2": LeanFrameworkPipeline, "b4_v2x": CrossCriticPipeline,  # Kế hoạch 7: bản rút gọn của B4
           "b3": ToolVerifyPipeline,
           **{n: partial(FrameworkPipeline, name=n, **flags) for n, flags in B4_FLAGS.items()}}
LEAN_CONFIGS = frozenset({"b4_v2", "b4_v2x"})  # nhận được câu trả lời b1_wide đã lưu qua `drafts`
NEEDS_STORE = frozenset({"b3", *B4_FLAGS})  # cấu hình cần ArticleStore để kiểm chứng bằng công cụ


def build_pipeline(name, llm, retriever=None, k=5, store=None, tau=0.0, drafts=None):
    """Dựng pipeline theo tên cấu hình; B0 bỏ qua retriever và k. `tau` là ngưỡng cổng ⑥ của B4, các cấu hình khác bỏ qua.
    `drafts` ({case_id: Answer} của b1_wide) chỉ dùng cho LEAN_CONFIGS; có thì không cần retriever.

    Raises:
        ValueError: tên cấu hình không có trong CONFIGS, thiếu retriever, hoặc cấu hình thuộc NEEDS_STORE thiếu store.
    """
    if name not in CONFIGS:
        raise ValueError(f"cấu hình '{name}' không tồn tại (có: {', '.join(sorted(CONFIGS))})")
    if name == "b0":
        return CONFIGS[name](llm)
    if name in LEAN_CONFIGS and drafts is not None:
        return CONFIGS[name](llm, retriever, k, drafts=drafts)
    if retriever is None:
        raise ValueError(f"cấu hình '{name}' cần retriever")
    if name in NEEDS_STORE:
        if store is None:
            raise ValueError(f"cấu hình '{name}' cần store (ArticleStore)")
        return CONFIGS[name](llm, retriever, store, k, **({"tau": tau} if name in B4_FLAGS else {}))
    return CONFIGS[name](llm, retriever, k)
