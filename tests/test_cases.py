import json
from dataclasses import replace

import pytest
from fakes import make_case

from legal_verify import cases as cases_mod
from legal_verify.cases import (assign_split, distribution, fingerprint, freeze, frozen_violations, load_cases,
                                render_md, save_cases, validate)


def errors_for(store, *cases, target="c1"):
    return [e for e in validate(list(cases), store) if e.startswith(f"{target}:")]


def has_error(store, msg, *cases):
    """True nếu case c1 có lỗi chứa chuỗi msg."""
    return any(msg in e for e in errors_for(store, *cases))


def test_valid_case_has_no_errors(store):
    assert validate([make_case()], store) == []


def test_duplicate_id(store):
    assert any("c1: id trùng" in e for e in validate([make_case(), make_case()], store))


@pytest.mark.parametrize("field,value", [("domain", "hinh_su"), ("group", "x"), ("source", "x"), ("split", "x")])
def test_value_outside_allowed_set(store, field, value):
    assert has_error(store, f"{field} '{value}' ngoài tập cho phép", make_case(**{field: value}))


def test_empty_question(store):
    assert has_error(store, "question rỗng", make_case(question="  "))


@pytest.mark.parametrize("bad", ["2023-3-1", "01/03/2023", "2023-13-01", "20230301"])
def test_bad_event_date(store, bad):
    assert has_error(store, "không phải YYYY-MM-DD", make_case(event_date=bad))


def test_unknown_gold_code(store):
    assert has_error(store, "'BLDS2015_Dieu9999' không tồn tại", make_case(gold_citations=("BLDS2015_Dieu9999",)))


def test_empty_gold_only_allowed_for_insufficient(store):
    assert has_error(store, "gold rỗng", make_case(gold_citations=()))
    ok = make_case(group="insufficient", requires_abstention=True, gold_citations=())
    assert errors_for(store, ok) == []


def test_multi_hop_needs_two_distinct_articles(store):
    same = make_case(group="multi_hop", gold_citations=("BLDS2015_Dieu468_Khoan1", "BLDS2015_Dieu468_Khoan2"))
    assert has_error(store, "multi_hop cần ít nhất 2 Điều", same)
    two = make_case(group="multi_hop", gold_citations=("BLDS2015_Dieu468", "BLDS2015_Dieu357"))
    assert errors_for(store, two) == []


def test_insufficient_iff_requires_abstention(store):
    assert has_error(store, "requires_abstention", make_case(group="insufficient", requires_abstention=False))
    assert has_error(store, "requires_abstention", make_case(requires_abstention=True))


def test_fact_removal_needs_valid_parent_and_insufficient(store):
    msg = "fact_removal cần parent_id"
    base = dict(source="fact_removal", group="insufficient", requires_abstention=True)
    assert has_error(store, msg, make_case(**base))  # thiếu parent
    assert has_error(store, msg, make_case(parent_id="nope", **base))  # parent không có trong tập
    assert has_error(store, msg, make_case(parent_id="c1", **base))  # parent là chính nó
    parent = make_case(id="p1")
    assert errors_for(store, make_case(parent_id="p1", **base), parent) == []
    assert has_error(store, msg, make_case(source="fact_removal", parent_id="p1"), parent)  # sai group


def test_conflict_not_in_civil_domain(store):
    assert has_error(store, "conflict không được thuộc domain dan_su", make_case(group="conflict"))
    ok = make_case(group="conflict", domain="thuong_mai", gold_citations=("LTM2005_Dieu306",))
    assert errors_for(store, ok) == []


def test_gold_law_must_be_in_force_at_event_date(store):
    assert has_error(store, "BLDS2015 không có hiệu lực tại 2016-01-01", make_case(event_date="2016-01-01"))
    assert errors_for(store, make_case(event_date=None)) == []


def test_assign_split_is_deterministic_and_stratified():
    cases = [make_case(id=f"c{i}", group=g) for i, g in enumerate(["single_hop", "multi_hop"] * 20)]
    a, b = assign_split(cases, n_dev=4), assign_split(cases, n_dev=4)
    assert [c.split for c in a] == [c.split for c in b]
    dev = [c for c in a if c.split == "dev"]
    assert len(dev) == 4 and {c.group for c in dev} == {"single_hop", "multi_hop"}
    assert all(c.split == "locked" for c in a if c not in dev)


def test_assign_split_tops_up_to_n_dev_total():
    cases = [make_case(id=f"c{i}", group=g) for i, g in enumerate(["single_hop", "multi_hop"] * 20)]
    first = assign_split(cases, n_dev=4)
    assert sum(c.split == "dev" for c in first) == 4
    new = [make_case(id=f"n{i}") for i in range(10)]
    second = assign_split(first + new, n_dev=4)
    assert sum(c.split == "dev" for c in second) == 4
    assert all(c.split == "locked" for c in second[-10:])
    # đã có 2 dev: chỉ bù thêm 2
    partial = [replace(c, split="dev") if i < 2 else c for i, c in enumerate(cases)]
    topped = assign_split(partial, n_dev=4)
    assert sum(c.split == "dev" for c in topped) == 4 and [c.split for c in topped[:2]] == ["dev", "dev"]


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


def test_cli_freeze_refuses_overwrite_unless_forced(tmp_path):
    path = tmp_path / "cases.jsonl"
    save_cases([make_case(id="x1", split="locked")], path)
    assert cases_mod.main(["freeze", "--file", str(path)]) == 0
    first = (tmp_path / "freeze.json").read_text()
    save_cases([make_case(id="x1", split="locked"), make_case(id="x2", split="locked")], path)
    assert cases_mod.main(["freeze", "--file", str(path)]) == 2
    assert (tmp_path / "freeze.json").read_text() == first
    assert cases_mod.main(["freeze", "--file", str(path), "--force"]) == 0
    assert set(json.loads((tmp_path / "freeze.json").read_text())) == {"x1", "x2"}


def test_render_md_shows_each_field_readably():
    md = render_md([make_case(id="c1", facts=("Dữ kiện một.", "Dữ kiện hai."), notes="ghi chú")])
    assert "## c1" in md and "1. Dữ kiện một.\n2. Dữ kiện hai." in md and "ghi chú" in md


def _family_cases(n_parents=40, n_children=10):
    parents = [make_case(id=f"p{i}", group="single_hop" if i % 2 else "multi_hop") for i in range(n_parents)]
    children = [make_case(id=f"k{i}", group="insufficient", requires_abstention=True, gold_citations=(),
                          source="fact_removal", parent_id=f"p{i}") for i in range(n_children)]
    return parents + children


def test_assign_split_keeps_parent_and_child_together():
    for seed in range(20):
        out = {c.id: c for c in assign_split(_family_cases(), n_dev=10, seed=seed)}
        assert sum(c.split == "dev" for c in out.values()) == 10
        assert all(c.split == out[c.parent_id].split for c in out.values() if c.parent_id)
        assert any(c.split == "dev" for c in out.values() if c.parent_id)


def test_assign_split_new_child_follows_parent_already_split():
    parent = make_case(id="p", split="locked")
    child = make_case(id="k", group="insufficient", requires_abstention=True, gold_citations=(),
                      source="fact_removal", parent_id="p")
    out = assign_split([parent, child, make_case(id="x")], n_dev=1)
    assert [c.split for c in out] == ["locked", "locked", "dev"]


def test_assign_split_siblings_follow_parent_into_dev():
    cases = _family_cases(n_parents=20, n_children=4)
    twin = make_case(id="k0b", group="insufficient", requires_abstention=True, gold_citations=(),
                     source="fact_removal", parent_id="p0")
    for seed in range(20):
        out = {c.id: c for c in assign_split(cases + [twin], n_dev=6, seed=seed)}
        assert all(c.split == out[c.parent_id].split for c in out.values() if c.parent_id)


def test_validate_flags_child_split_different_from_parent(store):
    parent = make_case(id="p", split="dev")
    child = make_case(id="k", group="insufficient", requires_abstention=True, gold_citations=(),
                      source="fact_removal", parent_id="p", split="locked")
    assert any("case cha" in e for e in validate([parent, child], store))
    assert not any("case cha" in e for e in validate([parent, replace(child, split="dev")], store))


def test_acceptable_citations_must_exist_and_not_repeat_gold(store):
    assert has_error(store, "acceptable 'BLDS2015_Dieu9999' không tồn tại", make_case(acceptable_citations=("BLDS2015_Dieu9999",)))
    assert has_error(store, "trùng gold", make_case(acceptable_citations=("BLDS2015_Dieu468_Khoan1",)))
    assert not validate([make_case(acceptable_citations=("BLDS2015_Dieu357",))], store)


def test_fingerprint_labels_keep_old_value_without_acceptable_and_change_with_it():
    base = make_case()
    assert fingerprint(base) == fingerprint(replace(base, acceptable_citations=()))
    assert fingerprint(base)["labels"] != fingerprint(replace(base, acceptable_citations=("BLDS2015_Dieu357",)))["labels"]
    assert fingerprint(base)["content"] == fingerprint(replace(base, acceptable_citations=("BLDS2015_Dieu357",)))["content"]


def test_acceptable_citations_round_trip_and_old_rows_load(tmp_path):
    path = tmp_path / "c.jsonl"
    save_cases([make_case(acceptable_citations=("BLDS2015_Dieu357",))], path)
    assert load_cases(path)[0].acceptable_citations == ("BLDS2015_Dieu357",)
    row = json.loads(path.read_text(encoding="utf-8"))
    del row["acceptable_citations"]
    path.write_text(json.dumps(row, ensure_ascii=False) + "\n", encoding="utf-8")
    assert load_cases(path)[0].acceptable_citations == ()
