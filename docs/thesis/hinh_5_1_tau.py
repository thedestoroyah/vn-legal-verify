"""Vẽ Hình 5.1: độ phủ, Selective Accuracy và tỉ lệ xử lý đúng của B4 theo ngưỡng τ trên tập phát triển.

Chạy (từ vn-legal-verify/, cần matplotlib, ví dụ venv của vn-legal-qa):
    PYTHONPATH=. $PY docs/thesis/hinh_5_1_tau.py [results/dev-v3/b4_tau_curve.md] [docs/thesis/figures/hinh_5_1_tau.png]
"""
import sys
from pathlib import Path

from legal_verify.analysis.figures import INK, INK_2, MUTED, _axes, _save

# ba màu đầu của bảng màu đã validate (validate_palette.js: đạt; xanh lá tương phản thấp nên có nhãn ở cuối đường)
LINES = [("overall", "Tỉ lệ xử lý đúng", "#2a78d6", "o"),
         ("coverage", "Độ phủ", "#eb6834", "s"),
         ("selective_accuracy", "Selective Accuracy", "#1baf7a", "^")]
CHOSEN_TAU = 0.0


def read_curve(path):
    """Đọc bảng Markdown của `tau derive` thành list dict số thực, sắp theo τ.

    Raises:
        ValueError: bảng thiếu cột `tau` hoặc một cột trong LINES.
    """
    rows = [line.strip().strip("|").split("|") for line in Path(path).read_text(encoding="utf-8").splitlines()
            if line.startswith("|")]
    header = [h.strip() for h in rows[0]]
    missing = {"tau", *(key for key, *_ in LINES)} - set(header)
    if missing:
        raise ValueError(f"{path}: thiếu cột {sorted(missing)}")
    data = [dict(zip(header, (float(v) for v in r))) for r in rows[2:]]
    return sorted(data, key=lambda r: r["tau"])


def draw(curve, out):
    """Vẽ ba đường theo τ, đánh dấu τ đã chọn; trả đường dẫn PNG."""
    fig, ax = _axes((6, 4))
    taus = [r["tau"] for r in curve]
    for key, label, color, marker in LINES:
        ys = [r[key] for r in curve]
        ax.plot(taus, ys, color=color, linewidth=2, marker=marker, markersize=6, label=label, zorder=3)
        ax.annotate(f"{label} {ys[-1]:.3f}".replace(".", ","), (taus[-1], ys[-1]), xytext=(6, 0),
                    textcoords="offset points", va="center", fontsize=8, color=INK)
    ax.axvline(CHOSEN_TAU, color=MUTED, linewidth=1, linestyle="--", zorder=1)
    ax.annotate("τ = 0 (đã chọn)", (CHOSEN_TAU, 0.52), xytext=(5, 0), textcoords="offset points",
                fontsize=8, color=INK_2)
    ax.set_xlim(-0.03, 1.32)
    ax.set_ylim(0.5, 1.0)
    ax.set_xticks(taus)
    ax.set_xticklabels([f"{t:g}".replace(".", ",") for t in taus])
    ax.set_xlabel("Ngưỡng τ của F_claim", color=INK_2, fontsize=9)
    ax.set_ylabel("Tỉ lệ (28 tình huống)", color=INK_2, fontsize=9)
    ax.legend(frameon=False, fontsize=8, labelcolor=INK_2, loc="lower left", bbox_to_anchor=(0.02, 0.08))
    return _save(fig, out)


if __name__ == "__main__":
    src = sys.argv[1] if len(sys.argv) > 1 else "results/dev-v3/b4_tau_curve.md"
    dst = sys.argv[2] if len(sys.argv) > 2 else "docs/thesis/figures/hinh_5_1_tau.png"
    print(draw(read_curve(src), dst))
