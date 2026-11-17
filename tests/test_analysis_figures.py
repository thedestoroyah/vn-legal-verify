from legal_verify.analysis.figures import write_figures

NAMES = ("fig_overall.png", "fig_groups.png", "fig_coverage.png", "fig_ablation.png")


def small_data():
    overall = {cfg: {"ok": [0.6, 0.4, 0.8], "coverage": 0.7, "selective_accuracy": 0.8}
               for cfg in ("b1", "b2", "b4", "b4_no_debate")}
    groups = {cfg: {"single_hop": 0.5, "multi_hop": None, "conflict": 0.7, "insufficient": 1.0} for cfg in overall}
    cmp = {"diff": 0.1, "ci_low": -0.05, "ci_high": 0.2}
    return {"configs": list(overall), "overall": {**overall, "b4_no_gate": None}, "groups": groups,
            "ablation": {"b4_no_debate": cmp, "b4_no_gate": None}}


def test_write_figures_creates_four_pngs(tmp_path):
    paths = write_figures(small_data(), None, tmp_path)
    assert [p.name for p in paths] == list(NAMES)
    assert all(p.exists() and p.stat().st_size > 0 and p.read_bytes()[:4] == b"\x89PNG" for p in paths)


def test_figures_draw_tau_curve_and_skip_missing(tmp_path):
    curve = [{"tau": 0.0, "coverage": 0.7, "selective_accuracy": 0.9}, {"tau": 0.7, "coverage": 0.6, "selective_accuracy": 0.95}]
    data = small_data()
    data["overall"]["b2"] = None
    data["configs"] = [c for c in data["configs"] if c != "b2"]
    assert len(write_figures(data, curve, tmp_path)) == 4


def test_coverage_points_merge_identical_configs():
    from legal_verify.analysis.figures import _points
    data = {"configs": ["b1", "b3", "b4", "b4_no_debate", "b9"],
            "overall": {"b1": {"coverage": 0.7, "selective_accuracy": 0.6}, "b3": {"coverage": 0.7, "selective_accuracy": 0.6},
                        "b4": {"coverage": 0.68, "selective_accuracy": 0.95},
                        "b4_no_debate": {"coverage": 0.7, "selective_accuracy": 0.6}, "b9": None}}
    assert _points(data) == [(0.68, 0.95, "b4", True), (0.7, 0.6, "b1, b3, b4_no_debate", False)]
