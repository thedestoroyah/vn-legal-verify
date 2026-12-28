"""Chọn kho luật bằng biến môi trường LEGAL_CORPUS; prompt và bộ lọc của tác nhân theo kho (Kế hoạch 8)."""
import hashlib
import json
import os
import subprocess
import sys

import pytest

from legal_verify import prompts, qa_bridge
from legal_verify.debate import _law_filter

CHUNK = {"law_id": "NDDKDN2021", "document": "Nghị định 01/2021/NĐ-CP", "article": "Điều 66", "article_title": "Tạm ngừng kinh doanh",
         "clause": None, "chunk_id": "NDDKDN2021_Dieu66", "content": "Mỗi lần thông báo không quá một năm.",
         "effective_date": "2021-01-04", "expiry_date": "2025-07-01"}
LAW = {"document": CHUNK["document"], "effective_date": "2021-01-04", "expiry_date": "2025-07-01", "parent_law": "LDN2020"}
DEFAULT_ID = "e4dcf92b8a36"


def _write_corpus(folder):
    """Kho nhỏ nhất: một văn bản, một đoạn, cùng bố cục với vendor/vn-legal-qa."""
    for name, text in (("raw/laws.json", json.dumps({"NDDKDN2021": LAW})), ("processed/chunks.jsonl", json.dumps(CHUNK) + "\n")):
        path = folder / "data" / name
        path.parent.mkdir(parents=True)
        path.write_text(text, encoding="utf-8")


def test_default_corpus_is_the_vendored_copy():
    assert qa_bridge.CORPUS_DIR == qa_bridge.QA_DIR.resolve() and qa_bridge.corpus_id() == DEFAULT_ID
    assert set(qa_bridge.LAWS) == {"BLDS2015", "BLLD2012", "BLLD2019", "LDN2020", "LTM2005"}


def test_read_laws_rejects_a_folder_that_is_not_a_corpus(tmp_path):
    with pytest.raises(RuntimeError, match="LEGAL_CORPUS"):
        qa_bridge.read_laws(tmp_path)


def test_legal_corpus_env_switches_store_and_corpus_id(tmp_path):
    _write_corpus(tmp_path)
    code = ("import json; from legal_verify import qa_bridge; from legal_verify.store import ArticleStore; s = ArticleStore.from_qa(); "
            "print(json.dumps([sorted(s.law_ids), s.in_force('NDDKDN2021', '2025-06-30'), s.in_force('NDDKDN2021', '2025-07-01'), qa_bridge.corpus_id()]))")
    # tiến trình con, vì kho được chốt lúc import
    done = subprocess.run([sys.executable, "-c", code], env={**os.environ, "LEGAL_CORPUS": str(tmp_path)}, cwd=qa_bridge.ROOT,
                          capture_output=True, text=True, check=True)
    laws, before_expiry, after_expiry, corpus = json.loads(done.stdout)
    assert laws == ["NDDKDN2021"] and before_expiry is True and after_expiry is False
    assert len(corpus) == 12 and corpus != DEFAULT_ID


def test_legal_corpus_env_with_wrong_folder_fails_at_import(tmp_path):
    done = subprocess.run([sys.executable, "-c", "import legal_verify.qa_bridge"], env={**os.environ, "LEGAL_CORPUS": str(tmp_path / "nham")},
                          cwd=qa_bridge.ROOT, capture_output=True, text=True)
    assert done.returncode != 0 and "LEGAL_CORPUS" in done.stderr


SUB = {**qa_bridge.LAWS, "NDKM2018": {"document": "Nghị định 81/2018/NĐ-CP về hoạt động xúc tiến thương mại", "parent_law": "LTM2005"},
       "NDBD2021": {"document": "Nghị định 21/2021/NĐ-CP về bảo đảm thực hiện nghĩa vụ", "parent_law": "BLDS2015"}}
# Nằm trong khoá cache của mọi lần chạy đã báo: kho mặc định không được đổi một byte nào
FROZEN = {"BASE_RULES": "f7754f964aad391192d5ba0b21ce51114485dda647efecf0ca6090046f6adab9",
          "AGENT_RULES": "fb59486e97620b6d11162dd71a8e8040218275e9f0a01c1b6044f5116dc8fa1e",
          "CRITIC_RULES": "191806a378957d4d3c3859cba4794de635b8398c2be486ae51062c1bb7a22319",
          "HIERARCHY_RULES": "22dd3e413f91810b0d4f1a6f7c2030cd8448ab541e8d271be9ab0ff49c8b80d3"}


def test_default_corpus_prompts_are_byte_identical():
    assert {n: hashlib.sha256(getattr(prompts, n).encode()).hexdigest() for n in FROZEN} == FROZEN


def test_law_table_lists_sub_laws_after_the_statutes():
    assert prompts.law_table(SUB) == prompts.LAW_TABLE + (
        "- NDKM2018: Nghị định 81/2018/NĐ-CP về hoạt động xúc tiến thương mại\n"
        "- NDBD2021: Nghị định 21/2021/NĐ-CP về bảo đảm thực hiện nghĩa vụ\n")


def test_agents_read_the_sub_laws_of_their_own_statutes(monkeypatch):
    assert _law_filter("general", None) == {"BLDS2015"}
    monkeypatch.setattr(qa_bridge, "LAWS", SUB)
    assert _law_filter("general", None) == {"BLDS2015", "NDBD2021"}
    assert _law_filter("special", {"relation": "thuong_mai"}) == {"LTM2005", "NDKM2018"}
    assert _law_filter("special", None) == {"LTM2005", "LDN2020", "BLLD2019", "NDKM2018"}
    assert _law_filter("critic", None) is None
