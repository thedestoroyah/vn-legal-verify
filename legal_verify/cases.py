"""Schema bộ case benchmark: nạp/lưu, kiểm hợp lệ, chia dev/locked và đóng băng.

Chạy: python -m legal_verify.cases {validate|split|freeze|stats|md} [--file data/cases/cases.jsonl]
(md ghi bản đọc <file>.view.md cạnh file JSONL)
"""
import argparse
import hashlib
import json
import random
import re
import sys
from collections import defaultdict
from dataclasses import asdict, dataclass, replace
from datetime import date
from pathlib import Path

from legal_verify.qa_bridge import article_key
from legal_verify.store import ArticleStore

DOMAINS = {"dan_su", "doanh_nghiep", "thuong_mai", "lao_dong"}
DOMAIN_LAW = {"dan_su": "BLDS2015", "doanh_nghiep": "LDN2020", "thuong_mai": "LTM2005", "lao_dong": "BLLD2019"}
GROUPS = {"single_hop", "multi_hop", "conflict", "insufficient"}
SOURCES = {"alqac", "zalo", "authored", "conflict_pair", "fact_removal"}
SPLITS = {"dev", "locked"}

DEFAULT_FILE = "data/cases/cases.jsonl"
_DATE_RE = re.compile(r"\d{4}-\d{2}-\d{2}")


@dataclass(frozen=True)
class Case:
    """Một case benchmark; `split` là None cho tới khi chạy `assign_split`.

    `acceptable_citations`: mã được phép trích nhưng không bắt buộc (ví dụ Điều BLDS bị gạt đi ở case xung đột);
    chỉ nới Citation Precision, không tính vào Recall.
    """
    id: str
    domain: str
    group: str
    question: str
    facts: tuple[str, ...]
    event_date: str | None
    gold_citations: tuple[str, ...]
    acceptable_conclusion: str
    requires_abstention: bool
    source: str
    parent_id: str | None = None
    checked_by: str | None = None
    reviewer_checked: bool = False
    notes: str = ""
    split: str | None = None
    acceptable_citations: tuple[str, ...] = ()


def load_cases(path):
    """Đọc file JSONL thành list[Case] (facts, gold_citations, acceptable_citations đổi về tuple; dòng cũ thiếu trường này coi là rỗng)."""
    cases = []
    for line in Path(path).read_text(encoding="utf-8").splitlines():
        if line.strip():
            d = json.loads(line)
            cases.append(Case(**{**d, "facts": tuple(d["facts"]), "gold_citations": tuple(d["gold_citations"]),
                                 "acceptable_citations": tuple(d.get("acceptable_citations", ()))}))
    return cases


def save_cases(cases, path):
    """Ghi list[Case] ra JSONL (mỗi dòng một case, giữ nguyên tiếng Việt)."""
    lines = (json.dumps(asdict(c), ensure_ascii=False) for c in cases)
    Path(path).write_text("".join(f"{ln}\n" for ln in lines), encoding="utf-8")


def _valid_date(value):
    if not _DATE_RE.fullmatch(value):
        return False
    try:
        date.fromisoformat(value)
    except ValueError:
        return False
    return True


def _check_case(c, store, ids):
    """Trả các lỗi (không kèm tiền tố id) của một case."""
    errs = []
    for name, value, allowed in [("domain", c.domain, DOMAINS), ("group", c.group, GROUPS),
                                 ("source", c.source, SOURCES), ("split", c.split, SPLITS | {None})]:
        if value not in allowed:
            errs.append(f"{name} '{value}' ngoài tập cho phép")
    if not c.question.strip():
        errs.append("question rỗng")
    date_ok = c.event_date is None or _valid_date(c.event_date)
    if not date_ok:
        errs.append(f"event_date '{c.event_date}' không phải YYYY-MM-DD")
    missing = [g for g in c.gold_citations if not store.exists(g)]
    errs += [f"mã gold '{g}' không tồn tại" for g in missing]
    errs += [f"mã acceptable '{a}' không tồn tại" for a in c.acceptable_citations if not store.exists(a)]
    gold_articles = {article_key(g) for g in c.gold_citations}
    errs += [f"mã acceptable '{a}' trùng gold" for a in c.acceptable_citations if article_key(a) in gold_articles]
    if not c.gold_citations and c.group != "insufficient":
        errs.append("gold rỗng ở nhóm khác insufficient")
    if c.group == "multi_hop" and len({article_key(g) for g in c.gold_citations}) < 2:
        errs.append("multi_hop cần ít nhất 2 Điều khác nhau")
    if (c.group == "insufficient") != c.requires_abstention:
        errs.append("group == insufficient phải khớp requires_abstention")
    if c.source == "fact_removal" and (c.parent_id not in ids or c.parent_id == c.id or c.group != "insufficient"):
        errs.append("fact_removal cần parent_id là case khác có trong tập và group insufficient")
    if c.group == "conflict" and c.domain == "dan_su":
        errs.append("conflict không được thuộc domain dan_su")
    if c.event_date and date_ok:
        for law_id in {g.split("_Dieu")[0] for g in c.gold_citations if g not in missing}:
            # store.in_force ném KeyError với luật lạ nên phải bỏ qua mã không có trong kho
            if law_id in store.law_ids and not store.in_force(law_id, c.event_date):
                errs.append(f"{law_id} không có hiệu lực tại {c.event_date}")
    return errs


def validate(cases, store):
    """Kiểm hợp lệ toàn bộ tập case; trả list lỗi dạng "<id>: <mô tả>" (rỗng nếu hợp lệ)."""
    ids = {c.id for c in cases}
    split_of = {c.id: c.split for c in cases}
    errors = []
    seen = set()
    for c in cases:
        if c.id in seen:
            errors.append(f"{c.id}: id trùng")
        seen.add(c.id)
        errors += [f"{c.id}: {e}" for e in _check_case(c, store, ids)]
        if c.parent_id in split_of and c.split != split_of[c.parent_id]:
            errors.append(f"{c.id}: split '{c.split}' khác case cha {c.parent_id}")
    return errors


def _quotas(sizes, n_dev):
    """Chia n_dev cho từng tầng theo tỉ lệ (phần dư giao cho tầng có phần lẻ lớn nhất)."""
    total = sum(sizes.values())
    exact = {k: n_dev * v / total for k, v in sizes.items()}
    quota = {k: int(x) for k, x in exact.items()}
    by_remainder = sorted(sizes, key=lambda k: (exact[k] - quota[k], k), reverse=True)
    for k in by_remainder[: n_dev - sum(quota.values())]:
        quota[k] += 1
    return quota


def _pick_dev(strata, quota, parent, rng):
    """Bốc id vào dev theo hạn mức từng tầng; bốc case con trước vì mỗi case con kéo theo case cha vào dev."""
    stratum_of = {i: k for k, ids in strata.items() for i in ids}
    left, dev = dict(quota), set()
    for k in sorted(strata):
        children = [i for i in strata[k] if i in parent]
        for i in rng.sample(children, len(children)):
            parent_stratum = stratum_of.get(parent[i])
            if left[k] <= 0:
                break
            if parent[i] in dev or (parent_stratum and left[parent_stratum] <= 0):
                continue
            dev.add(i)
            left[k] -= 1
            if parent_stratum:
                dev.add(parent[i])
                left[parent_stratum] -= 1
    has_child = set(parent.values())
    for k in sorted(strata):
        free = [i for i in strata[k] if i not in dev and i not in parent and i not in has_child]
        dev.update(rng.sample(free, max(0, min(left[k], len(free)))))
    # case cha có nhiều case con: các case con còn lại đi theo cha, chấp nhận dev vượt n_dev một chút
    return dev | {i for i, p in parent.items() if p in dev and i in stratum_of}


def assign_split(cases, n_dev=20, seed=2026):
    """Gán split cho các case chưa có (split None) sao cho tổng số case dev đạt n_dev, phần còn lại là locked.

    Case xoá dữ kiện luôn cùng split với case cha, để tình huống đã thấy khi chỉnh ở dev không xuất hiện lại ở tập khoá.

    Args:
        cases: list[Case]; case đã có split được giữ nguyên và tính vào n_dev.
        n_dev: tổng số case dev mong muốn; chỉ bù phần thiếu, phân tầng theo (domain, group).
        seed: hạt giống cho random.Random để kết quả lặp lại được.

    Returns:
        list[Case] mới, cùng thứ tự đầu vào; chạy lại sau khi thêm case không làm dev vượt n_dev.
    """
    by_id = {c.id: c for c in cases}
    parent = {c.id: c.parent_id for c in cases if c.parent_id in by_id}
    inherited = {i: by_id[p].split for i, p in parent.items() if by_id[i].split is None and by_id[p].split}
    strata = defaultdict(list)
    for c in cases:
        if c.split is None and c.id not in inherited:
            strata[(c.domain, c.group)].append(c.id)
    pool = sum(map(len, strata.values()))
    already_dev = sum(c.split == "dev" for c in cases) + sum(s == "dev" for s in inherited.values())
    shortfall = min(max(0, n_dev - already_dev), pool)
    dev = set()
    if pool:
        quota = _quotas({k: len(v) for k, v in strata.items()}, shortfall)
        dev = _pick_dev(strata, quota, parent, random.Random(seed))
    return [c if c.split else replace(c, split=inherited.get(c.id) or ("dev" if c.id in dev else "locked")) for c in cases]


def _sha(obj):
    return hashlib.sha256(json.dumps(obj, sort_keys=True, ensure_ascii=False).encode("utf-8")).hexdigest()


def fingerprint(c):
    """Băm riêng phần nội dung (đầu vào của agent) và phần nhãn (đáp án) của case."""
    labels = {"gold_citations": list(c.gold_citations), "acceptable_conclusion": c.acceptable_conclusion,
              "requires_abstention": c.requires_abstention}
    if c.acceptable_citations:  # chỉ thêm khi có, để vân tay của case cũ (và điểm đã chấm theo nó) không đổi
        labels["acceptable_citations"] = list(c.acceptable_citations)
    return {
        "content": _sha({"question": c.question, "facts": list(c.facts), "event_date": c.event_date,
                         "domain": c.domain, "group": c.group}),
        "labels": _sha(labels),
    }


def freeze(cases, path):
    """Ghi {id: {"content": sha, "labels": sha}} cho các case locked vào path."""
    data = {c.id: fingerprint(c) for c in cases if c.split == "locked"}
    Path(path).write_text(json.dumps(data, ensure_ascii=False, indent=2, sort_keys=True), encoding="utf-8")


def frozen_violations(cases, freeze_path, changelog_path):
    """Báo vi phạm đóng băng: case locked bị xoá/thêm, content đổi, labels đổi mà id không có trong changelog.

    Raises:
        FileNotFoundError: freeze_path không tồn tại. Thiếu changelog được coi là changelog rỗng.
    """
    frozen = json.loads(Path(freeze_path).read_text(encoding="utf-8"))
    log = Path(changelog_path)
    log_text = log.read_text(encoding="utf-8") if log.exists() else ""
    locked = {c.id: c for c in cases if c.split == "locked"}
    out = [f"{i}: case locked bị xoá hoặc không còn locked" for i in frozen if i not in locked]
    for i, c in locked.items():
        if i not in frozen:
            out.append(f"{i}: case locked được thêm sau khi đóng băng")
            continue
        now = fingerprint(c)
        if now["content"] != frozen[i]["content"]:
            out.append(f"{i}: content đã đổi (cấm)")
        if now["labels"] != frozen[i]["labels"] and not re.search(rf"(?<![\w-]){re.escape(i)}(?![\w-])", log_text):
            out.append(f"{i}: labels đã đổi nhưng id không có trong changelog")
    return out


def distribution(cases):
    """Đếm số case theo (domain, group)."""
    counts = defaultdict(int)
    for c in cases:
        counts[(c.domain, c.group)] += 1
    return dict(counts)


def render_md(cases):
    """Trả bản Markdown dễ đọc của list[Case] (chỉ để xem/kiểm; nguồn dữ liệu vẫn là JSONL)."""
    blocks = []
    for c in cases:
        facts = "\n".join(f"{i}. {f}" for i, f in enumerate(c.facts, 1))
        gold = ", ".join(f"`{g}`" for g in c.gold_citations) or "(không có)"
        if c.acceptable_citations:
            gold += " · được phép trích thêm: " + ", ".join(f"`{a}`" for a in c.acceptable_citations)
        meta = f"{c.domain} · {c.group} · ngày {c.event_date or '—'} · nguồn {c.source}"
        if c.parent_id:
            meta += f" · từ {c.parent_id}"
        blocks.append(f"## {c.id}\n\n_{meta}_\n\n**Câu hỏi:** {c.question}\n\n**Dữ kiện:**\n\n{facts}\n\n"
                      f"**Căn cứ bắt buộc:** {gold}\n\n**Kết luận chấp nhận được:** {c.acceptable_conclusion}\n\n"
                      f"**Phải từ chối:** {'có' if c.requires_abstention else 'không'}\n\n**Ghi chú:** {c.notes or '—'}\n")
    return "\n---\n\n".join(blocks)


def main(argv=None):
    """Điểm vào CLI; trả mã thoát (validate trả 1 nếu có lỗi)."""
    p = argparse.ArgumentParser(prog="legal_verify.cases")
    p.add_argument("command", choices=["validate", "split", "freeze", "stats", "md"])
    p.add_argument("--file", type=Path, default=Path(DEFAULT_FILE))
    p.add_argument("--force", action="store_true", help="cho phép freeze ghi đè freeze.json đã có")
    args = p.parse_args(argv)
    cases = load_cases(args.file)
    folder = args.file.parent
    if args.command == "validate":
        errors = validate(cases, ArticleStore.from_qa())
        print("\n".join(errors) if errors else f"OK: {len(cases)} case hợp lệ")
        return 1 if errors else 0
    if args.command == "md":
        target = args.file.with_suffix(".view.md")
        target.write_text(render_md(cases), encoding="utf-8")
        print(f"đã ghi {target}")
        return 0
    if args.command == "split":
        cases = assign_split(cases)
        save_cases(cases, args.file)
    elif args.command == "freeze":
        target = folder / "freeze.json"
        if target.exists() and not args.force:
            print(f"{target} đã tồn tại; tập locked không được đóng băng lại (dùng --force nếu thật sự cần)")
            return 2
        freeze(cases, target)
        print(f"đã ghi {target}")
        return 0
    print(f"{'domain':<14}{'group':<14}n")
    for (domain, group), n in sorted(distribution(cases).items()):
        print(f"{domain:<14}{group:<14}{n}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
