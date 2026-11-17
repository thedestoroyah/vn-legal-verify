"""So sánh cặp giữa hai cấu hình có tính cụm: kiểm định dấu chính xác trên cụm, bootstrap theo cụm, hiệu chỉnh Holm."""
from dataclasses import dataclass

import numpy as np
from scipy.stats import binomtest

N_BOOT = 10_000
SEED = 2026
ALPHA = 0.05
COVERAGE_MARGIN = 0.10  # H4: độ phủ ca trả lời được không được giảm quá 10 điểm phần trăm (cận trên CI 95%)


@dataclass(frozen=True)
class Comparison:
    """Kết quả so sánh A với B trên các case chung; `diff` = mean_a − mean_b theo case, CI 95% bootstrap theo cụm."""
    n: int
    n_clusters: int
    mean_a: float
    mean_b: float
    diff: float
    ci_low: float
    ci_high: float
    wins_a: int
    wins_b: int
    p: float


def _by_cluster(ids, values, clusters):
    """Mảng (tổng giá trị, số case) theo cụm, thứ tự cụm sắp xếp để kết quả xác định."""
    groups = {}
    for i in ids:
        total, count = groups.get(clusters[i], (0.0, 0))
        groups[clusters[i]] = (total + values[i], count + 1)
    keys = sorted(groups)
    return np.array([groups[k][0] for k in keys]), np.array([groups[k][1] for k in keys])


def _bootstrap(sums, counts, n_boot, seed):
    """Percentile 2,5 và 97,5 của trung bình theo case khi rút lại cụm có hoàn lại."""
    rng = np.random.default_rng(seed)
    picks = rng.integers(0, len(sums), size=(n_boot, len(sums)))
    stats = sums[picks].sum(axis=1) / counts[picks].sum(axis=1)
    return float(np.percentile(stats, 2.5)), float(np.percentile(stats, 97.5))


def paired_compare(a, b, clusters, n_boot=N_BOOT, seed=SEED):
    """So sánh cặp A với B trên các case cả hai đều có giá trị.

    Args:
        a, b: {case_id: giá trị số hoặc None}; None hoặc thiếu ở một bên thì case bị loại ở cả hai bên.
        clusters: {case_id: mã cụm}; n_boot, seed: số lần và hạt giống bootstrap.

    Returns:
        Comparison, hoặc None nếu không còn case nào. p là kiểm định dấu hai phía trên các cụm có trung bình A ≠ B
        (bằng McNemar chính xác khi mỗi cụm một case), 1.0 khi không có cụm lệch.
    """
    ids = sorted(i for i in a if a[i] is not None and b.get(i) is not None)
    if not ids:
        return None
    diffs = {i: a[i] - b[i] for i in ids}
    sums, counts = _by_cluster(ids, diffs, clusters)
    cluster_diff = sums / counts
    wins_a, wins_b = int((cluster_diff > 0).sum()), int((cluster_diff < 0).sum())
    p = binomtest(wins_a, wins_a + wins_b, 0.5).pvalue if wins_a + wins_b else 1.0
    low, high = _bootstrap(sums, counts, n_boot, seed)
    mean_a, mean_b = float(np.mean([a[i] for i in ids])), float(np.mean([b[i] for i in ids]))
    return Comparison(len(ids), len(sums), mean_a, mean_b, float(sums.sum() / counts.sum()), low, high, wins_a, wins_b,
                      float(p))


def rate_ci(values, clusters, n_boot=N_BOOT, seed=SEED):
    """(trung bình, cận dưới, cận trên) của một chỉ số theo case, CI 95% bootstrap theo cụm; None nếu không có giá trị."""
    ids = sorted(i for i, v in values.items() if v is not None)
    if not ids:
        return None
    sums, counts = _by_cluster(ids, values, clusters)
    low, high = _bootstrap(sums, counts, n_boot, seed)
    return float(sums.sum() / counts.sum()), low, high


def holm(pvalues):
    """p hiệu chỉnh Holm–Bonferroni, trả theo thứ tự đầu vào."""
    m = len(pvalues)
    order = sorted(range(m), key=lambda i: pvalues[i])
    adjusted, running = [0.0] * m, 0.0
    for rank, i in enumerate(order):
        running = max(running, min(1.0, (m - rank) * pvalues[i]))
        adjusted[i] = running
    return adjusted
