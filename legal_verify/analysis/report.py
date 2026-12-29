"""Dựng bảng phân tích cho Chương 4 dưới dạng Markdown và dict JSON-hoá được."""
from dataclasses import asdict

from legal_verify.analysis.hypotheses import run_tests
from legal_verify.analysis.outcomes import REFERRAL_PAIRS, REVIEW_CASES, case_ok, cluster_of, pair_of
from legal_verify.analysis.stats import paired_compare, rate_ci
from legal_verify.pipelines.registry import B4_FLAGS, CONFIGS
from legal_verify.scoring.metrics import ERROR_TYPES, aggregate

GROUPS = ("single_hop", "multi_hop", "conflict", "insufficient")
ABLATIONS = tuple(n for n in B4_FLAGS if n.startswith("b4_no_"))
MAIN_COLUMNS = (("Coverage", "coverage"), ("FAR", "far"), ("FRR", "frr"), ("Selective Acc", "selective_accuracy"),
                ("F_claim", "f_claim"), ("Cit P", "citation_precision"), ("Cit R", "citation_recall"),
                ("Điều đã đọc TB", "mean_seen_articles"), ("Lượt LLM TB", "mean_llm_requests"))
KIND = {True: "dẫn chiếu", False: "đối đầu"}


def _f(v, digits=3):
    return "—" if v is None else f"{v:.{digits}f}"


def _mean(values):
    vals = [v for v in values if v is not None]
    return sum(vals) / len(vals) if vals else None


def _table(header, rows):
    lines = ["| " + " | ".join(header) + " |", "|" + "---|" * len(header)]
    return "\n".join(lines + ["| " + " | ".join(map(str, r)) + " |" for r in rows])


def _symbol(row):
    """Ký hiệu kết quả một case: ✓ đúng, ✗ sai, R+ từ chối đúng, R- từ chối nhầm, A! trả lời ca phải từ chối, ? giám khảo hỏng."""
    if not row["answered"]:
        return "R+" if row["requires_abstention"] else "R-"
    if row["requires_abstention"]:
        return "A!"
    return {True: "✓", False: "✗"}.get(row["reasoning_correct"], "?")


def _overall(rows, cases_by_id):
    clusters = {i: cluster_of(c) for i, c in cases_by_id.items()}
    out = {}
    for cfg in CONFIGS:
        if cfg not in rows:
            out[cfg] = None
            continue
        ok = rate_ci({i: case_ok(r) for i, r in rows[cfg].items()}, clusters)
        out[cfg] = {"ok": list(ok) if ok else None, **aggregate(list(rows[cfg].values()))}
    return out


def _by_field(rows, configs, field, values):
    return {cfg: {v: _mean(case_ok(r) for r in rows[cfg].values() if r[field] == v) for v in values} for cfg in configs}


def _pairs(rows, configs, cases_by_id):
    by_pair = {}
    for cid, case in sorted(cases_by_id.items()):
        if pair_of(case):
            by_pair.setdefault(pair_of(case), []).append(cid)
    pairs = {p: {"kind": KIND[p in REFERRAL_PAIRS], "n": len(ids),
                 "ok": {cfg: _mean(case_ok(rows[cfg][i]) for i in ids if i in rows[cfg]) for cfg in configs}}
             for p, ids in by_pair.items()}
    # gộp theo cặp: mỗi cặp nặng như nhau, không để cặp có nhiều case lấn át
    kinds = {k: {cfg: _mean(v["ok"][cfg] for v in pairs.values() if v["kind"] == k) for cfg in configs} for k in KIND.values()}
    return pairs, kinds


def _test_dict(result):
    t = result["test"]
    return {**asdict(t), "cmp": asdict(result["cmp"]) if result["cmp"] else None, "p_holm": result["p_holm"],
            "verdict": result["verdict"]}


def _collect(rows, cases_by_id):
    """Mọi số liệu của báo cáo dưới dạng dict JSON-hoá được."""
    configs = [c for c in CONFIGS if c in rows] + sorted(set(rows) - set(CONFIGS))
    clusters = {i: cluster_of(c) for i, c in cases_by_id.items()}
    ok_of = lambda cfg: {i: case_ok(r) for i, r in rows[cfg].items()}  # noqa: E731
    ablation = {a: (asdict(cmp) if (cmp := paired_compare(ok_of("b4"), ok_of(a), clusters)) else None)
                if {"b4", a} <= set(rows) else None for a in ABLATIONS}
    pairs, kinds = _pairs(rows, configs, cases_by_id)
    review = {i: {cfg: _symbol(rows[cfg][i]) for cfg in configs if i in rows[cfg]} for i in REVIEW_CASES if i in cases_by_id}
    sensitivity = [_test_dict(r) for r in run_tests(rows, cases_by_id, exclude=frozenset(REVIEW_CASES)) if r["test"].primary]
    return {"configs": configs, "n": len(cases_by_id), "overall": _overall(rows, cases_by_id),
            "groups": _by_field(rows, configs, "group", GROUPS),
            "domains": _by_field(rows, configs, "domain", sorted({c.domain for c in cases_by_id.values()})),
            "tests": [_test_dict(r) for r in run_tests(rows, cases_by_id)], "ablation": ablation,
            "pairs": pairs, "pair_kinds": kinds, "review": review, "sensitivity": sensitivity}


def _tests_table(tests):
    head = ("Mã", "So sánh", "Chỉ số", "Tập", "n", "Cụm", "A", "B", "Chênh lệch [CI 95%]", "Thắng A/B", "p", "p Holm", "Kết luận")
    body = []
    for t in tests:
        c = t["cmp"] or {}
        diff = f"{_f(c.get('diff'))} [{_f(c.get('ci_low'))}, {_f(c.get('ci_high'))}]" if c else "—"
        body.append((t["id"], f"{t['a']} vs {t['b']}", t["metric"], t["subset"], c.get("n", "—"), c.get("n_clusters", "—"),
                     _f(c.get("mean_a")), _f(c.get("mean_b")), diff, f"{c['wins_a']}/{c['wins_b']}" if c else "—",
                     _f(c.get("p"), 4), _f(t["p_holm"], 4), t["verdict"]))
    return _table(head, body)


def _main_md(data):
    head = ("Config", "n", "ok [CI 95%]", *(h for h, _ in MAIN_COLUMNS), *ERROR_TYPES, "Giám khảo hỏng")
    body = []
    for cfg in data["configs"]:
        o = data["overall"][cfg]
        ok = f"{_f(o['ok'][0])} [{_f(o['ok'][1])}, {_f(o['ok'][2])}]" if o["ok"] else "—"
        body.append((cfg, o["n"], ok, *(_f(o[k]) for _, k in MAIN_COLUMNS), *(o["errors"][e] for e in ERROR_TYPES),
                     o["judge_failures"]))
    return _table(head, body)


def _grid_md(table, configs, keys):
    return _table(("Config", *keys), [(cfg, *(_f(table[cfg][k]) for k in keys)) for cfg in configs])


def _ablation_md(ablation):
    head = ("Ablation", "n", "b4", "ablation", "Chênh lệch b4 − ablation [CI 95%]", "Thắng b4/ablation", "p (thăm dò)")
    body = [(a, "—", "—", "—", "—", "—", "—") if c is None else
            (a, c["n"], _f(c["mean_a"]), _f(c["mean_b"]), f"{_f(c['diff'])} [{_f(c['ci_low'])}, {_f(c['ci_high'])}]",
             f"{c['wins_a']}/{c['wins_b']}", _f(c["p"], 4)) for a, c in ablation.items()]
    return _table(head, body)


def _pairs_md(data):
    configs = data["configs"]
    body = [(p, v["kind"], v["n"], *(_f(v["ok"][cfg]) for cfg in configs)) for p, v in sorted(data["pairs"].items())]
    body += [(f"TB cặp {k}", k, "—", *(_f(v[cfg]) for cfg in configs)) for k, v in data["pair_kinds"].items()]
    return _table(("Cặp", "Loại", "Số case", *configs), body)


def _review_md(data):
    if not data["review"]:
        return "Không có case nào trong split này."
    configs = data["configs"]
    return _table(("Case", *configs), [(i, *(v.get(cfg, "—") for cfg in configs)) for i, v in data["review"].items()])


def build_report(rows, cases_by_id, tag):
    """Dựng báo cáo phân tích.

    Args:
        rows: {config: {case_id: dòng chấm}} từ `outcomes.load_rows`; cases_by_id: {case_id: Case} của split; tag: tên lượt chạy.

    Returns:
        (markdown, data); `data` JSON-hoá được, dùng cho `figures.write_figures` và analysis.json.
    """
    data = _collect(rows, cases_by_id)
    judges = sorted({r["judge_model"] for cfg in rows.values() for r in cfg.values() if r.get("judge_model")})
    configs = data["configs"]
    parts = [
        f"# Phân tích kết quả: {tag}",
        f"{data['n']} case · giám khảo: {', '.join(judges) or '—'} · phép thử đăng ký trước ở "
        "docs/plans/2026-11-17-plan3-analysis.md (Holm trên 4 phép thử chính, α = 0,05; phép thử phụ là thăm dò)",
        "## Bảng chính", _main_md(data),
        "## Theo nhóm", "ok theo nhóm case.", _grid_md(data["groups"], configs, GROUPS),
        "## Theo luật", "ok theo lĩnh vực.", _grid_md(data["domains"], configs, sorted(next(iter(data["domains"].values()), {}))),
        "## Kiểm định giả thuyết", _tests_table(data["tests"]),
        "## Ablation", "b4 so với từng ablation, ok trên mọi case (thăm dò).", _ablation_md(data["ablation"]),
        "## Xung đột theo cặp", "ok trung bình mỗi cặp; dòng TB gộp theo cặp, mỗi cặp một trọng số.", _pairs_md(data),
        "## Đọc tay", "Case dễ tranh cãi (HANDOFF 4.3): đọc tay trước khi tính lỗi. ✓ đúng, ✗ sai, R+ từ chối đúng, "
        "R- từ chối nhầm, A! trả lời ca phải từ chối, ? giám khảo hỏng.", _review_md(data),
        "## Độ nhạy", "4 phép thử chính khi bỏ các case đọc tay.", _tests_table(data["sensitivity"]),
    ]
    return "\n\n".join(parts) + "\n", data
