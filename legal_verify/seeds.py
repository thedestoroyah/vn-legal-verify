"""Nhập câu gốc ALQAC và Zalo cho bốn luật.

Chạy: python -m legal_verify.seeds --alqac ../ALQAC --out data/seeds/seeds.jsonl
"""
import argparse
import json
import re
import sys
import unicodedata
from collections import Counter
from dataclasses import asdict, dataclass
from pathlib import Path

from legal_verify.qa_bridge import QA_DIR, article_key
from legal_verify.store import ArticleStore

LAW_ALIASES = {"Bộ luật dân sự": "BLDS2015", "91/2015/QH13": "BLDS2015", "45/2019/QH14": "BLLD2019"}
ALQAC_YEARS = ("2023", "2024", "2025")
ALQAC_FILES = ("train.json", "public_test_GOLD.json", "private_test_GOLD.json")
MCQ_TYPE = "Trắc nghiệm"


@dataclass(frozen=True)
class Seed:
    """Câu hỏi gốc đã gán Điều luật chi phối (nhãn người)."""
    seed_id: str
    origin: str
    question: str
    answer: str
    question_type: str
    gold_citations: tuple[str, ...]


def _norm(text):
    """Chuẩn hóa văn bản để khử trùng: NFC, chữ thường, gộp khoảng trắng."""
    return re.sub(r"\s+", " ", unicodedata.normalize("NFC", text)).strip().lower()


def _gold(raw_articles, store):
    """Mã Điều (khử trùng, giữ thứ tự) nếu MỌI điều đều thuộc luật trong LAW_ALIASES và tồn tại; ngược lại ().

    Args:
        raw_articles: danh sách {"law_id", "article_id"} của ALQAC.
    """
    codes = []
    for art in raw_articles:
        law = LAW_ALIASES.get(art.get("law_id"))
        code = f"{law}_Dieu{art.get('article_id')}"
        if law is None or not store.exists(code):
            return ()
        if code not in codes:
            codes.append(code)
    return tuple(codes)


def _alqac_files(alqac_dir):
    """Các (origin, đường dẫn) tồn tại, theo thứ tự 2022 rồi 2023-2025."""
    files = [("alqac2022", alqac_dir / "additional_data/ALQAC_2022_training_data/question.json")]
    files += [(f"alqac{year}", alqac_dir / f"ALQAC_{year}" / name) for year in ALQAC_YEARS for name in ALQAC_FILES]
    return [(origin, path) for origin, path in files if path.is_file()]


def alqac_seeds(alqac_dir: Path, store) -> list[Seed]:
    """Đọc các file ALQAC có đáp án, bỏ trắc nghiệm, chỉ giữ câu mà mọi Điều thuộc bốn luật và có trong kho.

    Args:
        alqac_dir: thư mục ALQAC (chứa ALQAC_20xx/ và additional_data/); file nào thiếu thì bỏ qua.
        store: ArticleStore để kiểm tra mã Điều.

    Returns:
        Danh sách Seed, khử trùng theo văn bản câu hỏi (bản gặp trước được giữ).
    """
    seen, seeds = set(), []
    for origin, path in _alqac_files(alqac_dir):
        for item in json.loads(path.read_text(encoding="utf-8")):
            qtype = item.get("question_type", "")
            gold = _gold(item.get("relevant_articles") or [], store)
            key = _norm(item["text"])
            if qtype == MCQ_TYPE or not gold or key in seen:
                continue
            seen.add(key)
            seeds.append(Seed(f"{origin}:{item.get('question_id', item.get('id'))}", origin, item["text"],
                              str(item.get("answer", "")), qtype, gold))
    return seeds


def zalo_seeds(qa_cases_path: Path, store) -> list[Seed]:
    """Lấy các case `source == "zalo"` của vn-legal-qa; gold là mã Điều (article_key) của gold_citations.

    Case có mã không tồn tại trong kho bị bỏ, giống ALQAC.
    """
    seeds = []
    for case in json.loads(qa_cases_path.read_text(encoding="utf-8")):
        if case.get("source") != "zalo":
            continue
        gold = tuple(dict.fromkeys(article_key(c) for c in case["gold_citations"]))
        if gold and all(store.exists(c) for c in gold):
            seeds.append(Seed(f"zalo:{case['id']}", "zalo", case["question"], case["reference_answer"], "", gold))
    return seeds


def main(argv=None):
    """CLI: ghi seeds.jsonl và in số câu theo luật."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--alqac", type=Path, required=True)
    parser.add_argument("--zalo", type=Path, default=QA_DIR / "eval/test_cases.json")
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args(argv)
    if not _alqac_files(args.alqac):
        print(f"cảnh báo: không thấy file ALQAC nào trong {args.alqac}", file=sys.stderr)
        raise SystemExit(1)
    store = ArticleStore.from_qa()
    seeds = alqac_seeds(args.alqac, store) + zalo_seeds(args.zalo, store)
    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text("".join(json.dumps(asdict(s), ensure_ascii=False) + "\n" for s in seeds), encoding="utf-8")
    counts = Counter(law for s in seeds for law in {c.split("_")[0] for c in s.gold_citations})
    for law, n in sorted(counts.items()):
        print(f"{law}: {n}")
    print(f"tổng: {len(seeds)} câu -> {args.out}")


if __name__ == "__main__":
    main()
