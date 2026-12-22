"""Vẽ 4 biểu đồ PNG cho Chương 5 từ dict của `report.build_report` (bản in, nền sáng, không tương tác)."""
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
from matplotlib.ticker import FuncFormatter  # noqa: E402

# Bảng màu tham chiếu của skill dataviz (đã chạy validate_palette.js, 6 ô đạt); màu theo cấu hình, không theo thứ hạng
SERIES = {"b0": "#2a78d6", "b1": "#eb6834", "b1plus": "#1baf7a", "b2": "#eda100", "b3": "#e87ba4", "b4": "#008300"}
MAIN = tuple(SERIES)
SURFACE, INK, INK_2, MUTED, GRID, AXIS = "#fcfcfb", "#0b0b0b", "#52514e", "#898781", "#e1e0d9", "#c3c2b7"
BAR = "#2a78d6"
BASELINE_COLOR, B4_COLOR = "#2a78d6", "#008300"
GROUP_LABEL = {"single_hop": "Một bước", "multi_hop": "Nhiều bước", "conflict": "Xung đột", "insufficient": "Thiếu dữ kiện"}
DPI = 200
# Tên cấu hình như trong bảng của khoá luận
LABEL = {"b0": "B0", "b1": "B1", "b1plus": "B1+", "b2": "B2", "b3": "B3", "b4": "B4", "b4_no_debate": "B4 bỏ tranh luận",
         "b4_no_verify": "B4 bỏ kiểm chứng", "b4_no_hierarchy": "B4 bỏ thứ bậc", "b4_no_gate": "B4 bỏ cổng"}
# Vị trí nhãn (dx, dy theo point, căn lề) ở biểu đồ độ phủ, đặt tay cho các điểm sát nhau của tập kiểm thử
POINT_OFFSET = {"b4": (7, -10, "left"), "b4_no_hierarchy": (7, 3, "left"), "b4_no_debate": (-7, 3, "right"),
                "b3": (-3, -13, "right"), "b1plus": (6, 4, "left"), "b1": (6, -9, "left"), "b2": (6, -9, "left"),
                "b0": (-7, 3, "right"), "b4_no_verify": (-2, -14, "left")}


def _label(config):
    return LABEL.get(config, config)


def _comma(value, spec=".2f"):
    """Số thập phân dấu phẩy như trong bài."""
    return format(value, spec).replace(".", ",").replace("-", "−")


def _axes(figsize):
    fig, ax = plt.subplots(figsize=figsize, facecolor=SURFACE)
    ax.set_facecolor(SURFACE)
    for side in ("top", "right"):
        ax.spines[side].set_visible(False)
    for side in ("left", "bottom"):
        ax.spines[side].set_color(AXIS)
    ax.tick_params(colors=INK_2, labelsize=9)
    ax.grid(color=GRID, linewidth=0.6)
    ax.set_axisbelow(True)
    for axis in (ax.xaxis, ax.yaxis):
        axis.set_major_formatter(FuncFormatter(lambda v, _: _comma(v, ".2f").removesuffix("0")))
    return fig, ax


def _save(fig, path):
    fig.tight_layout()
    fig.savefig(path, dpi=DPI, facecolor=SURFACE)
    plt.close(fig)
    return path


def _overall(data, path):
    configs = [c for c in data["configs"] if data["overall"].get(c) and data["overall"][c]["ok"]]
    fig, ax = _axes((7, 0.45 * len(configs) + 1.2))
    ax.grid(axis="y", visible=False)
    for y, cfg in enumerate(configs):
        mean, low, high = data["overall"][cfg]["ok"]
        ax.barh(y, mean, color=BAR, height=0.6, edgecolor=SURFACE, linewidth=2)
        ax.errorbar(mean, y, xerr=[[mean - low], [high - mean]], color=INK_2, capsize=3, linewidth=1)
        ax.text(high + 0.02, y, _comma(mean, ".3f"), va="center", fontsize=8, color=INK)
    ax.set_yticks(range(len(configs)), [_label(c) for c in configs])
    ax.invert_yaxis()
    ax.set_xlim(0, 1.12)
    ax.set_xlabel("Tỉ lệ xử lý đúng", color=INK_2, fontsize=9)
    return _save(fig, path)


def _groups(data, path):
    configs = [c for c in MAIN if c in data["configs"] and c in data["groups"]]
    groups = list(GROUP_LABEL)
    width = 0.8 / max(len(configs), 1)
    fig, ax = _axes((8, 3.8))
    ax.grid(axis="x", visible=False)
    for k, cfg in enumerate(configs):
        xs = [g + (k - (len(configs) - 1) / 2) * width for g in range(len(groups))]
        ys = [data["groups"][cfg].get(g) for g in groups]
        ax.bar([x for x, y in zip(xs, ys) if y is not None], [y for y in ys if y is not None], width,
               color=SERIES[cfg], edgecolor=SURFACE, linewidth=2, label=_label(cfg))
    ax.set_xticks(range(len(groups)), [GROUP_LABEL[g] for g in groups])
    ax.set_ylim(0, 1.05)
    ax.set_ylabel("Tỉ lệ xử lý đúng", color=INK_2, fontsize=9)
    ax.legend(frameon=False, ncol=len(configs), fontsize=8, loc="upper center", bbox_to_anchor=(0.5, 1.12),
              labelcolor=INK_2)
    return _save(fig, path)


def _points(data):
    """Các điểm (coverage, selective_accuracy, nhãn, toàn họ B4) đã gộp cấu hình trùng toạ độ, sắp theo toạ độ."""
    merged = {}
    for cfg in data["configs"]:
        o = data["overall"].get(cfg)
        if o and o.get("coverage") is not None and o.get("selective_accuracy") is not None:
            merged.setdefault((round(o["coverage"], 6), round(o["selective_accuracy"], 6)), []).append(cfg)
    return [(x, y, ", ".join(names), all(n.startswith("b4") for n in names)) for (x, y), names in sorted(merged.items())]


def _coverage(data, tau_curve, path):
    fig, ax = _axes((6, 4.5))
    for x, y, label, is_b4 in _points(data):
        ax.scatter(x, y, s=40, color=B4_COLOR if is_b4 else BASELINE_COLOR, edgecolor=SURFACE, linewidth=1, zorder=3)
        names = label.split(", ")
        dx, dy, align = POINT_OFFSET.get(names[0], (6, 4, "left"))
        ax.annotate(", ".join(map(_label, names)), (x, y), xytext=(dx, dy), textcoords="offset points", ha=align,
                    fontsize=9, color=INK)
    if tau_curve:
        pts = sorted(tau_curve, key=lambda r: r["tau"])
        ax.plot([r["coverage"] for r in pts], [r["selective_accuracy"] for r in pts], color=B4_COLOR, linewidth=2,
                linestyle="--", label="B4 theo τ", zorder=2)
        ax.legend(frameon=False, fontsize=8, labelcolor=INK_2, loc="lower left")
    ax.set_xlabel("Độ phủ (tỉ lệ đã trả lời)", color=INK_2, fontsize=9)
    ax.set_ylabel("Selective Accuracy (tỉ lệ đúng trên số đã trả lời)", color=INK_2, fontsize=9)
    ax.text(0.99, 0.01, "xanh dương: cấu hình đối chứng · xanh lá: B4 và các biến thể", transform=ax.transAxes, ha="right",
            va="bottom", fontsize=7, color=MUTED)
    return _save(fig, path)


def _ablation(data, path):
    items = [(a, c) for a, c in data["ablation"].items() if c]
    fig, ax = _axes((7, 0.55 * max(len(items), 1) + 1.2))
    ax.grid(axis="y", visible=False)
    ax.axvline(0, color=AXIS, linewidth=1)
    for y, (name, c) in enumerate(items):
        ax.barh(y, c["diff"], color=BAR, height=0.5, edgecolor=SURFACE, linewidth=2)
        ax.errorbar(c["diff"], y, xerr=[[c["diff"] - c["ci_low"]], [c["ci_high"] - c["diff"]]], color=INK_2, capsize=3,
                    linewidth=1)
        ax.text(c["ci_high"] + 0.01, y, _comma(c["diff"], "+.3f"), va="center", fontsize=8, color=INK)
    ax.set_yticks(range(len(items)), [_label(n).removeprefix("B4 ").capitalize() for n, _ in items])
    ax.invert_yaxis()
    ax.set_xlabel("Chênh lệch tỉ lệ xử lý đúng, B4 trừ biến thể", color=INK_2, fontsize=9)
    return _save(fig, path)


def write_figures(data, tau_curve, out_dir):
    """Ghi fig_overall, fig_groups, fig_coverage, fig_ablation (PNG, 200 dpi) vào out_dir.

    Args:
        data: dict của `report.build_report`; cấu hình có giá trị None bị bỏ qua.
        tau_curve: các dòng {tau, coverage, selective_accuracy} của B4 (từ `tau.curve_rows`), None nếu chưa dò τ.
        out_dir: thư mục đích (tạo nếu chưa có).

    Returns:
        list Path theo thứ tự trên.
    """
    out = Path(out_dir)
    out.mkdir(parents=True, exist_ok=True)
    return [_overall(data, out / "fig_overall.png"), _groups(data, out / "fig_groups.png"),
            _coverage(data, tau_curve, out / "fig_coverage.png"), _ablation(data, out / "fig_ablation.png")]
