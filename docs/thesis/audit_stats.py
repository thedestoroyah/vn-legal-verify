"""Tính lại các số được thêm vào khoá luận sau đợt rà soát 22/12 (Chương 5, 6), từ kết quả đã lưu.

Chạy (từ vn-legal-verify/): PYTHONPATH=. $PY docs/thesis/audit_stats.py
Chỉ đọc results/ và data/cases/; mọi phép so sánh ở đây là hậu kiểm, p chưa hiệu chỉnh.
"""
import json
import sys
from collections import Counter
from pathlib import Path

from legal_verify.analysis.outcomes import METRICS, case_ok, claim_problem, cluster_of, load_rows, pair_of
from legal_verify.analysis.stats import paired_compare
from legal_verify.cases import load_cases
from legal_verify.prompts import ROLES
from legal_verify.qa_bridge import article_key
from legal_verify.scoring.judge import normalize
from legal_verify.store import ArticleStore

MAIN = ("b0", "b1", "b1plus", "b2", "b3", "b4", "b4_no_debate", "b4_no_verify", "b4_no_hierarchy", "b4_no_gate")
SECOND = ("b1", "b1_wide", "b2", "b4")
# Ca thiếu dữ kiện có thể bị phản biện "đề không nhắc thì theo quy tắc chung" (rà nhãn 22/12)
CONTESTABLE = {"ds_in_02", "ds_in_03", "ds_in_07", "ds_in_08", "tm_in_02", "ld_in_02", "ld_in_05", "ld_in_07",
               "ld_in_08", "dn_in_02", "dn_in_03"}
RESULTS = Path("results")


def read_jsonl(path):
    """Đọc file jsonl thành list dict, bỏ dòng trống."""
    return [json.loads(line) for line in open(path, encoding="utf-8") if line.strip()]


def answers(tag, config):
    """Câu trả lời kèm trace của một cấu hình: {case_id: dòng}."""
    return {r["case_id"]: r for r in read_jsonl(RESULTS / tag / config / "answers.jsonl")}


def compare(rows_a, rows_b, metric, ids, clusters):
    """So sánh cặp A với B trên tập case `ids`, trả về chuỗi để in (trung bình, hiệu, CI 95%, cụm, p)."""
    fn = METRICS[metric] if isinstance(metric, str) else metric
    r = paired_compare({i: fn(rows_a[i]) for i in ids}, {i: fn(rows_b[i]) for i in ids}, clusters)
    return (f"n={r.n} {r.mean_a:.3f} vs {r.mean_b:.3f}, {r.diff:+.3f} [{r.ci_low:.3f}; {r.ci_high:.3f}], "
            f"cụm {r.wins_a}/{r.wins_b}, p={r.p:.4f}")


def role_calls(answer, role):
    """Các lượt gọi trong trace có prompt hệ thống bắt đầu bằng câu vai trò `role`."""
    return [c for c in answer["trace"].get("calls", []) if c["messages"][0]["content"].startswith(ROLES[role])]


def section_overall(rows, wide, sets, clusters):
    """So B4 với các cấu hình khác trên cả tập, và tỉ trọng nhóm thiếu dữ kiện làm B4 hoà B2."""
    print("## ok toàn tập")
    for name, other in (("B2", rows["b2"]), ("B4 bỏ cổng", rows["b4_no_gate"]), ("B1 dùng đoạn trích của B2", wide), ("B1", rows["b1"])):
        print(f"Gemini B4 vs {name}:", compare(rows["b4"], other, "ok", sets["all"], clusters))
    print("Gemini B2 vs B1 dùng đoạn trích của B2:", compare(rows["b2"], wide, "ok", sets["all"], clusters))

    def rate(r, ids):
        return sum(case_ok(r[i]) for i in ids) / len(ids)
    gain_no = rate(rows["b4"], sets["no"]) - rate(rows["b2"], sets["no"])
    loss_yes = rate(rows["b2"], sets["yes"]) - rate(rows["b4"], sets["yes"])
    print(f"Tỉ trọng thiếu dữ kiện để B4 = B2: {loss_yes / (loss_yes + gain_no):.3f}")
    for c in ("b2", "b4"):
        wrong = sum(1 for i in sets["all"] if rows[c][i]["answered"] and not case_ok(rows[c][i]))
        print(f"{c}: trả lời sai {wrong}/122")


def section_rejudged(rows):
    """Độ dao động của giám khảo: chỉ xét cặp dòng chấm có nội dung khác nhau, tức chắc chắn là hai lượt gọi."""
    reason, claim = Counter(), Counter()
    first = {}
    for config in MAIN:
        for r in read_jsonl(RESULTS / "locked-v1" / config / "scores.jsonl"):
            key = (config, r["case_id"])
            if key not in first:
                first[key] = r
                continue
            old = first[key]
            if r["requires_abstention"] or not r["answered"] or r["reasoning_correct"] is None or r["error"]:
                continue
            if old["reasoning_reason"] != r["reasoning_reason"]:
                reason[old["reasoning_correct"] != r["reasoning_correct"]] += 1
            if old["claims"] != r["claims"]:
                claim[old["f_claim"] != r["f_claim"]] += 1
    print("\n## Chấm lại thật")
    print(f"suy luận đổi nhãn {reason[True]}/{sum(reason.values())}; F_claim đổi {claim[True]}/{sum(claim.values())}")
    return {c: {i: first[(c, i)] for i in rows[c]} for c in MAIN}


def section_hypotheses(rows, first_rows, sets, clusters, dev_pairs, cases):
    """Độ nhạy của bốn phép thử chính."""
    print("\n## Độ nhạy")
    print("H2, dòng chấm đầu:", compare(first_rows["b3"], first_rows["b1plus"], "claim_problem", sets["yes"], clusters))
    keep = sets["no"] - CONTESTABLE
    print("H4 bỏ 11 ca:", compare(rows["b4"], rows["b4_no_gate"], "answered", keep, clusters))
    print("H4.a bỏ 11 ca:", compare(rows["b4"], rows["b2"], "answered", keep, clusters))
    shared = {i for i in sets["yes"] if pair_of(cases[i]) in dev_pairs}
    print(f"Cặp xung đột có ở cả hai tập: {sorted(dev_pairs & {pair_of(cases[i]) for i in sets['yes']})}, {len(shared)} ca")
    print("H1 bỏ các ca này:", compare(rows["b2"], rows["b1"], "ok", sets["yes"] - shared, clusters))
    conflict = {i for i in sets["yes"] if cases[i].group == "conflict"} - shared
    print("H3 bỏ các ca này:", compare(rows["b4"], rows["b4_no_hierarchy"], "ok", conflict, clusters))

    # H2.b nếu mã trích cấp Điểm không bị tính là E1
    def no_point_level(r):
        if r["error_type"] == "E1" and not r["requires_abstention"]:
            return None if r["f_claim"] is None else float(r["f_claim"] < 1)
        return claim_problem(r)
    print("H2.b:", compare(rows["b4"], rows["b4_no_verify"], "claim_problem", sets["yes"], clusters))
    print("H2.b không tính E1:", compare(rows["b4"], rows["b4_no_verify"], no_point_level, sets["yes"], clusters))


def section_critic(rows, ans, sets, title):
    """Phản biện báo thiếu dữ kiện so với kết quả từ chối của B4 và B2."""
    print(f"\n## Phản biện và từ chối ({title})")
    table = Counter()
    for i, a in ans["b4"].items():
        reported = bool(a["trace"]["debate"]["round2"]["critic"]["missing_facts"])
        if a["abstained"]:
            table[("đúng" if i in sets["no"] else "nhầm", "phản biện báo" if reported else "không báo",
                   "mô hình tự từ chối" if a["trace"]["gate"]["model_abstained"] else "cổng chặn")] += 1
    print("B4 từ chối:", dict(table))
    in_prompt = Counter()
    for a in ans["b2"].values():
        facts = a["trace"]["debate"]["round2"]["critic"]["missing_facts"]
        if facts:
            prompt = role_calls(a, "synthesize")[0]["messages"][1]["content"]
            in_prompt[all(json.dumps(f, ensure_ascii=False)[1:-1] in prompt for f in facts)] += 1
    print("B2: danh sách thiếu nằm trong prompt tổng hợp:", dict(in_prompt))
    right = [i for i in sets["no"] if ans["b2"][i]["abstained"]]
    early = sum(bool(ans["b2"][i]["trace"]["debate"]["round1"]["critic"]["missing_facts"]) for i in right)
    print(f"B2 từ chối đúng {len(right)}, phản biện đã báo từ vòng 1: {early}")


def section_judge_bugs(rows, sets, clusters, cases):
    """Hai lỗi của bộ chấm mệnh đề: Điều không được gửi khi mã đến cấp Điểm; câu trích gộp hai dữ kiện bị bác vì "- "."""
    print("\n## Lỗi của bộ chấm mệnh đề")
    store = ArticleStore.from_qa()

    def hidden(answer):
        # cùng điều kiện gửi Điều của scoring.judge._articles_block: mã phải tồn tại nguyên dạng trong kho
        cited = {c for k in answer["claims"] for c in k["citations"]}
        sent = {article_key(c) for c in cited if store.exists(c)}
        return any(article_key(c) not in sent and store.article_text(c) is not None for c in cited)

    def joined_quote(r, claim):
        facts = " ".join(cases[r["case_id"]].facts)
        return claim["source"] == "facts" and not claim["quote_ok"] and bool(normalize(claim["quote"])) \
            and normalize(claim["quote"]) in normalize(facts)

    def f_fixed(r):
        good = sum(c["label"] == "supported" or joined_quote(r, c) for c in r["claims"])
        return good / len(r["claims"]) if r["claims"] else None

    def problem_fixed(r):
        old = claim_problem(r)
        return old if old is None or r["error_type"] in ("E1", "E2") else float(f_fixed(r) < 1)
    for c in ("b0", "b1", "b1plus", "b2", "b3", "b4", "b4_no_verify"):
        rs = [r for i, r in rows[c].items() if i in sets["yes"] and r["answered"] and r["claims"]]
        ans = answers("locked-v1", c)
        hid = [r for r in rs if hidden(ans[r["case_id"]])]
        seen = [r for r in rs if r not in hid]
        mean = sum(r["f_claim"] for r in rs) / len(rs)
        print(f"{c}: F_claim {mean:.3f}; giấu Điều {len(hid)} câu, bỏ các câu này {sum(r['f_claim'] for r in seen) / len(seen):.3f}; "
              f"sửa câu trích gộp {sum(f_fixed(r) for r in rs) / len(rs):.3f}")
    print("H2, sửa câu trích gộp:", compare(rows["b3"], rows["b1plus"], problem_fixed, sets["yes"], clusters))
    print("H2.b, sửa câu trích gộp:", compare(rows["b4"], rows["b4_no_verify"], problem_fixed, sets["yes"], clusters))
    differ = [i for i in sets["yes"] if claim_problem(rows["b4"][i]) is not None and claim_problem(rows["b4_no_verify"][i]) is not None
              and claim_problem(rows["b4"][i]) != claim_problem(rows["b4_no_verify"][i])]
    print("H2.b: tình huống lệch", [(i, rows["b4_no_verify"][i]["error_type"]) for i in differ])


def section_blocks(rows, ans, sets, cases):
    """Bước sửa của B3, khối thứ bậc, và Điều căn cứ có trong prompt."""
    print("\n## Bước sửa của B3 (đếm lượt gọi vai sửa)")
    revised = [i for i, a in ans["b3"].items() if role_calls(a, "fix")]
    kinds = Counter((bool(case_ok(rows["b1"][i])), bool(case_ok(rows["b3"][i])), ans["b3"][i]["abstained"]) for i in revised)
    print(len(revised), "câu; (B1 đúng, B3 đúng, B3 từ chối):", dict(kinds))
    self_reported = sum(any(c.get("label") != "supported" for c in role_calls(ans["b3"][i], "verify")[0]["reply"]["claims"])
                        for i in revised)
    print("mô hình tự báo mệnh đề có vấn đề ở vòng kiểm đầu:", self_reported)
    ran = {i for i in sets["yes"] if cases[i].group == "conflict" and role_calls(ans["b4"][i], "hierarchy")}
    print("Khối thứ bậc gọi mô hình ở", len(ran), "/33 ca xung đột")
    skipped = [i for i in sets["yes"] if cases[i].group == "conflict" and i not in ran]
    print("bỏ qua vì xếp nhầm dân sự:", sorted(i for i in skipped if ans["b4"][i]["trace"]["analysis"]["relation"] == "dan_su"))
    wrong = [i for i in sets["yes"] if cases[i].group == "conflict" and not case_ok(rows["b4_no_hierarchy"][i])]
    print("B4 bỏ thứ bậc sai ở nhóm xung đột (ca, có trả lời):", [(i, rows["b4_no_hierarchy"][i]["answered"]) for i in sorted(wrong)])
    lost = [i for i in sets["yes"] if cases[i].group == "conflict" and case_ok(rows["b2"][i]) and not case_ok(rows["b4"][i])]
    print("B2 đúng, B4 sai ở nhóm xung đột (ca, B4 trả lời, B4 bỏ cổng đúng):",
          [(i, rows["b4"][i]["answered"], bool(case_ok(rows["b4_no_gate"][i]))) for i in sorted(lost)])
    print("\n## Tỉ lệ Điều căn cứ có trong prompt (ca trả lời được)")
    for c, a in ans.items():
        cover = []
        for i in sets["yes"]:
            gold = {article_key(g) for g in cases[i].gold_citations}
            cover.append(len(gold & {article_key(s) for s in a[i]["seen_articles"]}) / len(gold))
        print(f"{c}: {sum(cover) / len(cover):.3f}")


def section_citation(rows, title, configs, sets):
    """Trích đủ Điều mà suy luận sai; trích thiếu mà suy luận đúng."""
    print(f"\n## Trích đủ Điều mà bị chấm sai suy luận ({title})")
    for c in configs:
        t = Counter((rows[c][i]["citation"]["recall"] == 1, rows[c][i]["reasoning_correct"]) for i in sets["yes"]
                    if rows[c][i]["answered"] and rows[c][i]["citation"])
        full, part = t[(True, True)] + t[(True, False)], t[(False, True)] + t[(False, False)]
        print(f"{c}: đủ {t[(True, False)]}/{full} sai ({t[(True, False)] / full:.0%}); thiếu {t[(False, True)]}/{part} đúng "
              f"({t[(False, True)] / part:.0%})")


def section_gold_in_prompt(rows, ans, title, sets, cases):
    """Câu hỏi chính: mọi Điều bắt buộc đã có trong prompt và mô hình có trả lời, bao nhiêu câu bị chấm sai suy luận."""
    print(f"\n## Đủ Điều căn cứ trong prompt mà bị chấm sai ({title})")
    for c in ("b1", "b1_wide", "b2", "b4"):
        given = [i for i in sets["yes"] if rows[c][i]["answered"]
                 and {article_key(g) for g in cases[i].gold_citations} <= {article_key(s) for s in ans[c][i]["seen_articles"]}]
        wrong = sum(not rows[c][i]["reasoning_correct"] for i in given)
        print(f"{c}: {wrong}/{len(given)} ({wrong / len(given):.0%})")


def section_model(tag, title, sets, clusters, cases):
    """Mọi số tính thêm của một mô hình sinh khác (mục 5.10, Phụ lục A): B4 trên cả tập, độ phủ, từ chối, trích dẫn, Điều trong prompt."""
    rows, ans = load_rows(RESULTS / tag, SECOND, cases), {c: answers(tag, c) for c in SECOND}
    if any(len(r) != len(cases) for r in rows.values()):
        sys.exit(f"{tag}: thiếu dòng chấm, không đủ 122 case ở mọi cấu hình")
    print(f"\n# Mô hình {title} ({tag})")
    for name in ("b2", "b1_wide", "b1"):
        print(f"B4 vs {name}, cả tập:", compare(rows["b4"], rows[name], "ok", sets["all"], clusters))
    print("B4 vs B2, trả lời được:", compare(rows["b4"], rows["b2"], "ok", sets["yes"], clusters))
    print("độ phủ B2 vs B4, trả lời được:", compare(rows["b2"], rows["b4"], "answered", sets["yes"], clusters))
    print("B4 vs B2, thiếu dữ kiện, bỏ 11 ca:", compare(rows["b4"], rows["b2"], "answered", sets["no"] - CONTESTABLE, clusters))
    same = {i for i in sets["all"] if ans["b4"][i]["trace"]["debate"] == ans["b2"][i]["trace"]["debate"]}
    print(f"B4 trùng tranh luận B2 {len(same)}/122; B4 vs B2, thiếu dữ kiện, chỉ trên ca trùng:",
          compare(rows["b4"], rows["b2"], "answered", sets["no"] & same, clusters))
    more = [i for i in sets["no"] if ans["b4"][i]["abstained"] and not ans["b2"][i]["abstained"]]
    by_critic = sum(bool(ans["b4"][i]["trace"]["gate"]["missing_facts"]) and not ans["b4"][i]["trace"]["gate"]["model_abstained"] for i in more)
    wrong = {c: sum(ans[c][i]["abstained"] for i in sets["yes"]) for c in SECOND}
    print(f"B4 từ chối thêm đúng {len(more)}, do cổng dùng danh sách phản biện {by_critic}; từ chối nhầm: {wrong}")
    print("câu lỗi:", {c: sum(bool(x["error"]) for x in ans[c].values()) for c in SECOND},
          "; đọc ra rỗng:", {c: sum(not x["claims"] and not x["conclusion"] and not x["abstained"] for x in ans[c].values()) for c in SECOND})
    section_critic(rows, ans, sets, title)
    section_citation(rows, title, SECOND, sets)
    section_gold_in_prompt(rows, ans, title, sets, cases)


def section_l8(rows, wide, sets, clusters):
    """Độ nhạy khi nhận Điều 600 BLDS ở `cf_L8_2` (người học Luật đề nghị 12/2026): câu kết luận đúng, chỉ dẫn Điều 600 thành đúng."""
    case_id = "cf_L8_2"

    def accept(by_id):
        return {**by_id, case_id: {**by_id[case_id], "reasoning_correct": True}}
    b2, no_gate = accept(rows["b2"]), accept(rows["b4_no_gate"])
    conflict = {i for i in sets["yes"] if rows["b2"][i]["group"] == "conflict"}
    print("## Nhận Điều 600 ở cf_L8_2")
    for name, a, b, ids in (("H1 B2 vs B1", b2, rows["b1"], sets["yes"]), ("B2 vs B1 dùng đoạn trích của B2", b2, wide, sets["yes"]),
                            ("B2 vs B1 dùng đoạn trích của B2 (nhận cả hai)", b2, accept(wide), sets["yes"]),
                            ("H1.c B4 vs B2", rows["b4"], b2, sets["yes"]), ("H3.a B4 vs B2", rows["b4"], b2, conflict),
                            ("B4 vs B2 cả tập", rows["b4"], b2, sets["all"]), ("B4 vs bỏ cổng cả tập", rows["b4"], no_gate, sets["all"])):
        print(f"{name}:", compare(a, b, "ok", ids, clusters))


def main():
    cases_all = {c.id: c for c in load_cases("data/cases/cases.jsonl")}
    cases = {i: c for i, c in cases_all.items() if c.split == "locked"}
    dev_pairs = {pair_of(c) for c in cases_all.values() if c.split != "locked" and c.group == "conflict"}
    clusters = {i: cluster_of(c) for i, c in cases.items()}
    sets = {"all": set(cases), "yes": {i for i, c in cases.items() if not c.requires_abstention},
            "no": {i for i, c in cases.items() if c.requires_abstention}}
    rows = load_rows(RESULTS / "locked-v1", MAIN, cases)
    wide = load_rows(RESULTS / "locked-v1-x", ("b1_wide",), cases)["b1_wide"]
    if any(len(r) != len(cases) for r in [*rows.values(), wide]):
        sys.exit("Thiếu dòng chấm: không đủ 122 case ở mọi cấu hình")
    ans = {c: answers("locked-v1", c) for c in ("b1", "b2", "b3", "b4", "b4_no_debate")}

    section_overall(rows, wide, sets, clusters)
    first_rows = section_rejudged(rows)
    section_hypotheses(rows, first_rows, sets, clusters, dev_pairs, cases)
    section_critic(rows, ans, sets, "Gemini")
    section_judge_bugs(rows, sets, clusters, cases)
    section_blocks(rows, ans, sets, cases)
    section_citation({**rows, "b1_wide": wide}, "Gemini", ("b0", "b1", "b1plus", "b1_wide", "b2", "b3", "b4"), sets)
    section_citation(load_rows(RESULTS / "locked-v1-j2", SECOND, cases), "Gemini, giám khảo mới", SECOND, sets)
    section_gold_in_prompt({**rows, "b1_wide": wide}, {**ans, "b1_wide": answers("locked-v1-x", "b1_wide")}, "Gemini", sets, cases)
    section_l8(rows, wide, sets, clusters)
    print(f"\nGemini: B4 trùng tranh luận B2 {sum(ans['b4'][i]['trace']['debate'] == ans['b2'][i]['trace']['debate'] for i in cases)}/122")
    section_model("locked-m2", "gpt-oss", sets, clusters, cases)
    section_model("locked-q4", "Qwen", sets, clusters, cases)


if __name__ == "__main__":
    main()
