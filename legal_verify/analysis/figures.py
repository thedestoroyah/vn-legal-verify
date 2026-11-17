"""Vẽ 4 biểu đồ PNG cho Chương 4 từ dict của `report.build_report` (bản in, nền sáng, không tương tác)."""
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

# Bảng màu tham chiếu của skill dataviz (đã chạy validate_palette.js, 6 ô đạt); màu theo cấu hình, không theo thứ hạng
SERIES = {"b0": "#2a78d6", "b1": "#eb6834", "b1plus": "#1baf7a", "b2": "#eda100", "b3": "#e87ba4", "b4": "#008300"}
MAIN = tuple(SERIES)
SURFACE, INK, INK_2, MUTED, GRID, AXIS = "#fcfcfb", "#0b0b0b", "#52514e", "#898781", "#e1e0d9", "#c3c2b7"
BAR = "#2a78d6"
BASELINE_COLOR, B4_COLOR = "#2a78d6", "#008300"
GROUP_LABEL = {"single_hop": "Một bước", "multi_hop": "Nhiều bước", "conflict": "Xung đột", "insufficient": "Thiếu căn cứ"}
DPI = 200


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
        ax.text(high + 0.02, y, f"{mean:.2f}", va="center", fontsize=8, color=INK)
    ax.set_yticks(range(len(configs)), configs)
    ax.invert_yaxis()
    ax.set_xlim(0, 1.12)
    ax.set_xlabel("Tỉ lệ case đúng (thanh: khoảng tin cậy 95%, bootstrap theo cụm)", color=INK_2, fontsize=9)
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
               color=SERIES[cfg], edgecolor=SURFACE, linewidth=2, label=cfg)
    ax.set_xticks(range(len(groups)), [GROUP_LABEL[g] for g in groups])
    ax.set_ylim(0, 1.05)
    ax.set_ylabel("Tỉ lệ case đúng", color=INK_2, fontsize=9)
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
    placed = []
    for x, y, label, is_b4 in _points(data):
        ax.scatter(x, y, s=40, color=B4_COLOR if is_b4 else BASELINE_COLOR, edgecolor=SURFACE, linewidth=2, zorder=3)
        # nhãn của điểm sát điểm đã ghi nhãn thì đặt xuống dưới để không đè chữ
        crowded = any(abs(x - px) < 0.08 and abs(y - py) < 0.03 for px, py in placed)
        ax.annotate(label, (x, y), xytext=(5, -11 if crowded else 4), textcoords="offset points", fontsize=8, color=INK)
        placed.append((x, y))
    if tau_curve:
        pts = sorted(tau_curve, key=lambda r: r["tau"])
        ax.plot([r["coverage"] for r in pts], [r["selective_accuracy"] for r in pts], color=B4_COLOR, linewidth=2,
                linestyle="--", label="b4 theo τ", zorder=2)
        ax.legend(frameon=False, fontsize=8, labelcolor=INK_2, loc="lower left")
    ax.set_xlabel("Coverage (tỉ lệ đã trả lời)", color=INK_2, fontsize=9)
    ax.set_ylabel("Selective Accuracy (đúng trên số đã trả lời)", color=INK_2, fontsize=9)
    ax.text(0.99, 0.01, "xanh dương: cấu hình nền · xanh lá: B4 và ablation", transform=ax.transAxes, ha="right",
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
        ax.text(c["ci_high"] + 0.01, y, f"{c['diff']:+.2f}", va="center", fontsize=8, color=INK)
    ax.set_yticks(range(len(items)), [n for n, _ in items])
    ax.invert_yaxis()
    ax.set_xlabel("Chênh lệch tỉ lệ đúng, b4 − ablation (thanh: CI 95%)", color=INK_2, fontsize=9)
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
