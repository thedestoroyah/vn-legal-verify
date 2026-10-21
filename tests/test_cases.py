import json
from dataclasses import replace

import pytest
from fakes import make_case

from legal_verify import cases as cases_mod
from legal_verify.cases import (assign_split, distribution, freeze, frozen_violations, load_cases,
                                save_cases, validate)


def errors_for(store, *cases, target="c1"):
    return [e for e in validate(list(cases), store) if e.startswith(f"{target}:")]


def test_valid_case_has_no_errors(store):
    assert validate([make_case()], store) == []


def test_duplicate_id(store):
    assert any("trùng" in e for e in validate([make_case(), make_case()], store))


@pytest.mark.parametrize("field,value", [("domain", "hinh_su"), ("group", "x"), ("source", "x"), ("split", "x")])
def test_value_outside_allowed_set(store, field, value):
    assert errors_for(store, make_case(**{field: value}))


def test_empty_question(store):
    assert errors_for(store, make_case(question="  "))


@pytest.mark.parametrize("bad", ["2023-3-1", "01/03/2023", "2023-13-01", "20230301"])
def test_bad_event_date(store, bad):
    assert errors_for(store, make_case(event_date=bad))


def test_unknown_gold_code(store):
    assert any("BLDS2015_Dieu9999" in e for e in errors_for(store, make_case(gold_citations=("BLDS2015_Dieu9999",))))


def test_empty_gold_only_allowed_for_insufficient(store):
    assert errors_for(store, make_case(gold_citations=()))
    ok = make_case(group="insufficient", requires_abstention=True, gold_citations=())
    assert errors_for(store, ok) == []


def test_multi_hop_needs_two_distinct_articles(store):
    same = make_case(group="multi_hop", gold_citations=("BLDS2015_Dieu468_Khoan1", "BLDS2015_Dieu468_Khoan2"))
    assert errors_for(store, same)
    two = make_case(group="multi_hop", gold_citations=("BLDS2015_Dieu468", "BLDS2015_Dieu357"))
    assert errors_for(store, two) == []


def test_insufficient_iff_requires_abstention(store):
    assert errors_for(store, make_case(group="insufficient", requires_abstention=False))
    assert errors_for(store, make_case(requires_abstention=True))


def test_fact_removal_needs_valid_parent_and_insufficient(store):
    base = dict(source="fact_removal", group="insufficient", requires_abstention=True)
    assert errors_for(store, make_case(**base))  # thiếu parent
    assert errors_for(store, make_case(parent_id="nope", **base))  # parent không có trong tập
    parent = make_case(id="p1")
    assert errors_for(store, make_case(parent_id="p1", **base), parent) == []
    assert errors_for(store, make_case(source="fact_removal", parent_id="p1"), parent)  # sai group


def test_conflict_not_in_civil_domain(store):
    assert errors_for(store, make_case(group="conflict"))
    ok = make_case(group="conflict", domain="thuong_mai", gold_citations=("LTM2005_Dieu306",))
    assert errors_for(store, ok) == []


def test_gold_law_must_be_in_force_at_event_date(store):
    assert errors_for(store, make_case(event_date="2016-01-01"))
    assert errors_for(store, make_case(event_date=None)) == []


def test_assign_split_is_deterministic_and_stratified():
    cases = [make_case(id=f"c{i}", group=g) for i, g in enumerate(["single_hop", "multi_hop"] * 20)]
    a, b = assign_split(cases, n_dev=4), assign_split(cases, n_dev=4)
    assert [c.split for c in a] == [c.split for c in b]
    dev = [c for c in a if c.split == "dev"]
    assert len(dev) == 4 and {c.group for c in dev} == {"single_hop", "multi_hop"}
    assert all(c.split == "locked" for c in a if c not in dev)


def test_assign_split_keeps_existing_and_does_not_mutate():
    cases = [make_case(id="a", split="locked"), make_case(id="b")]
    out = assign_split(cases, n_dev=1)
    assert out[0].split == "locked" and out[1].split == "dev" and cases[1].split is None


def test_freeze_detects_content_and_unlogged_label_changes(tmp_path):
    cases = [make_case(id="x1", split="locked"), make_case(id="x2", split="locked")]
    freeze(cases, tmp_path / "freeze.json")
    (tmp_path / "changelog.md").write_text("- x2: sửa kết luận theo Điều 4 LTM\n")
    edited = [replace(cases[0], question="khác"), replace(cases[1], acceptable_conclusion="mới")]
    v = frozen_violations(edited, tmp_path / "freeze.json", tmp_path / "changelog.md")
    assert any(s.startswith("x1:") for s in v) and not any(s.startswith("x2:") for s in v)


def test_frozen_violations_removed_added_and_unlogged(tmp_path):
    cases = [make_case(id="x1", split="locked"), make_case(id="x2", split="locked")]
    freeze(cases, tmp_path / "freeze.json")
    fz, log = tmp_path / "freeze.json", tmp_path / "changelog.md"  # changelog chưa tồn tại
    assert frozen_violations(cases, fz, log) == []
    v = frozen_violations([cases[0], make_case(id="x3", split="locked"),
                           replace(make_case(id="x2"), split="locked", requires_abstention=True)], fz, log)
    assert any(s.startswith("x2:") for s in v) and any(s.startswith("x3:") for s in v)
    assert [s for s in frozen_violations([cases[0]], fz, log) if s.startswith("x2:")]  # bị xoá
    log.write_text("- x20: khác\n")  # x20 không được coi là x2
    assert any(s.startswith("x2:") for s in frozen_violations([cases[0], replace(cases[1], acceptable_conclusion="m")], fz, log))


def test_freeze_only_records_locked(tmp_path):
    freeze([make_case(id="d", split="dev"), make_case(id="l", split="locked")], tmp_path / "f.json")
    assert list(json.loads((tmp_path / "f.json").read_text())) == ["l"]


def test_save_load_roundtrip_and_distribution(tmp_path):
    cases = [make_case(id="a"), make_case(id="b", group="multi_hop"), make_case(id="c")]
    save_cases(cases, tmp_path / "cases.jsonl")
    assert load_cases(tmp_path / "cases.jsonl") == cases
    assert distribution(cases) == {("dan_su", "single_hop"): 2, ("dan_su", "multi_hop"): 1}


def test_cli_validate_exit_code(tmp_path, monkeypatch, store):
    monkeypatch.setattr(cases_mod.ArticleStore, "from_qa", classmethod(lambda cls: store))
    path = tmp_path / "cases.jsonl"
    save_cases([make_case()], path)
    assert cases_mod.main(["validate", "--file", str(path)]) == 0
    save_cases([make_case(question="")], path)
    assert cases_mod.main(["validate", "--file", str(path)]) == 1
