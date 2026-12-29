"""Đóng gói mã nguồn để nộp vào thư mục source_code/: mã, test, dữ liệu, kết quả thô; không có khoá API, bản nháp và ghi chú nội bộ.

Chạy từ gốc repo: python docs/nop_bai/dong_goi.py <đường dẫn source_code chưa tồn tại> --chroma <chroma_db.zip>
Chỉ lấy file đã commit. Thêm tag kết quả mới vào khoá luận thì thêm vào RESULT_TAGS.
"""
import argparse
import json
import re
import shutil
import subprocess
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
KEEP = ("legal_verify/", "tests/", "vendor/vn-legal-qa/src/", "vendor/vn-legal-qa/eval/", "vendor/vn-legal-qa/data/", "vendor/vn-legal-qa/README.md",
        "docs/thesis/locked_stats.py", "docs/thesis/audit_stats.py", "docs/thesis/gate_stats.py", "docs/thesis/coverage_by_k.py", "docs/thesis/hinh_5_1_tau.py",
        "data/cases/cases.jsonl", "data/cases/examples.jsonl", "data/cases/freeze.json",
        "data/agreement/claims_dat_graded.csv", "data/agreement/answers_dat_graded.csv", "data/agreement/locked/answers.csv",
        "pytest.ini", "requirements.txt", ".env.example")
RESULT_TAGS = ("dev-v3", "dev-x", "locked-v1", "locked-v1-x", "locked-v1-k11", "locked-v1-j2", "locked-m2", "locked-q4", "locked-q4-sua", "cong-hai-nguon")
SECRET = re.compile(r"AIza[0-9A-Za-z_-]{30,}|\bsk-[0-9A-Za-z]{20,}")


def git(*args):
    """Đầu ra của một lệnh git chạy ở gốc repo; tên file ngăn bằng ký tự NUL nên không bị thoát dấu tiếng Việt."""
    return subprocess.run(["git", *args], cwd=ROOT, capture_output=True, text=True, check=True).stdout


def without_notes(text):
    """Nội dung cases.jsonl với trường `notes` để rỗng (ghi chú soạn thảo nội bộ; mã băm đóng băng không gồm trường này)."""
    rows = [json.loads(line) for line in text.splitlines() if line.strip()]
    return "".join(json.dumps({**r, "notes": ""}, ensure_ascii=False) + "\n" for r in rows)


def pack_results(target):
    """Nén answers, scores và bảng tổng hợp của RESULT_TAGS; trả số file."""
    files = [p for tag in RESULT_TAGS for p in sorted((ROOT / "results" / tag).rglob("*")) if p.suffix in {".jsonl", ".json", ".md"}]
    missing = [tag for tag in RESULT_TAGS if not (ROOT / "results" / tag).is_dir()]
    if missing:
        sys.exit(f"thiếu kết quả: {missing}")
    with zipfile.ZipFile(target, "w", zipfile.ZIP_DEFLATED, compresslevel=9) as z:
        for p in files:
            z.write(p, p.relative_to(ROOT))
    return len(files)


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("target", type=Path)
    ap.add_argument("--chroma", type=Path, required=True, help="chroma_db.zip nộp kèm dự án CNTT")
    args = ap.parse_args()
    if args.target.exists():
        sys.exit(f"{args.target} đã tồn tại, không ghi đè")
    if dirty := git("status", "--porcelain", "--untracked-files=no", "--", *KEEP):
        sys.exit(f"còn thay đổi chưa commit:\n{dirty}")
    files = [f for f in git("ls-files", "-z").split("\0") if f.startswith(KEEP)]
    for f in files:
        out = args.target / f
        out.parent.mkdir(parents=True, exist_ok=True)
        if f == "data/cases/cases.jsonl":
            out.write_text(without_notes((ROOT / f).read_text(encoding="utf-8")), encoding="utf-8")
        else:
            shutil.copy2(ROOT / f, out)
    shutil.copy2(Path(__file__).with_name("readme.txt"), args.target)
    shutil.copy2(args.chroma, args.target / "chroma_db.zip")
    leaked = [str(p) for p in args.target.rglob("*") if p.is_file() and p.suffix != ".zip" and SECRET.search(p.read_text(encoding="utf-8", errors="ignore"))]
    if leaked or (args.target / ".env").exists():
        sys.exit(f"DỪNG, có chuỗi giống khoá API trong: {leaked}")
    print(f"{len(files)} file mã và dữ liệu, {pack_results(args.target / 'results.zip')} file kết quả")


if __name__ == "__main__":
    main()
