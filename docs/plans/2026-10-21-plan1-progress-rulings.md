# SDD ledger — plan: /home/thedestoroyah/0. Ton_Duc_Thang_University/HK7/Graduation_Thesis/docs/plans/2026-10-21-plan1-foundation-benchmark-scoring.md

Spec: /home/thedestoroyah/0. Ton_Duc_Thang_University/HK7/Graduation_Thesis/docs/specs/2026-10-21-kltn-framework-design.md
Repo: Graduation_Thesis/vn-legal-verify, branch plan1-foundation, base 81dab76 (empty initial commit on main)

## Preflight scan

| Pair / task | Produces vs consumes | Finding |
|---|---|---|
| T1→T2 | ArticleStore.exists/in_force → validate | consistent |
| T1→T9/T10 | conftest `store` fixture (BLDS468 K1/K2, BLDS357, LTM306; laws BLDS2015, LTM2005, BLLD2012) → judge tests use LTM306, BLDS468 text | consistent; fixture must contain quote "không được vượt quá 20%/năm" |
| T2↔T4 | tests/fakes.py: T2 tests use make_case, plan says T4 creates fakes.py | CONFLICT → Ruling R2 |
| T2→T4 | Case fields; draft dict lists vs tuples | consistent (load_cases converts lists→tuples) |
| T4→T5..T10 | ScriptedClient/make_llm/ROLES | consistent |
| T5→T6..T10 | Answer, render, case_prompt, parse_final, CONFIGS | consistent |
| T7 | RAISE_RATE_LIMIT fake must construct openai.RateLimitError | implementer detail |
| T8↔T9 | classify_error consumes verdicts before ClaimVerdict exists; needs existence without store | Ruling R3 |
| T8↔T10 | aggregate consumes scores.jsonl rows; field names | consistent; abstained/None semantics → Ruling R4 |
| T11 | needs real API keys in .env | Ruling R5 |
| T12 | edits file outside repo, not in git | Ruling R6 |
| each task self-consistency | tests vs interfaces checked T1–T12 | no other contradictions |

## Rulings

- R1 Ruling: setup did `git init` + empty initial commit on `main`, work on branch `plan1-foundation`; Task 1 skips its git-init step — fresh repo, nothing on main to protect — cost if wrong: none (branch can be renamed).
- R2 Ruling: Task 2 creates `tests/fakes.py` with `make_case`; Task 4 extends it with ScriptedClient/make_llm/FakeRetriever/chunk/RAISE_RATE_LIMIT — T2 tests need make_case first — cost if wrong: trivial move.
- R3 Ruling: `classify_error` reads verdicts duck-typed (`.citations`, `.label`); E2 check runs after E1 returned early, so all cited ids exist there; E2 = some verdict citing an article (via article_key) ∉ gold articles with label != "supported" — no store needed — cost if wrong: E2 miscount, fixable in scorer only.
- R4 Ruling: in `aggregate`, an answerable row counts correct iff answered and reasoning_correct is True; abstained answerable rows count wrong for reasoning_accuracy; answered rows with reasoning_correct None (judge failure) are excluded from reasoning denominators and counted in `judge_failures` (aggregate owns this count) — cost if wrong: summary numbers shift, recomputable from scores.jsonl.
- R5 Ruling: execute T1–T10, then T12, then T11 last; T11 needs the author's API keys — controller will not copy keys from the DACNTT .env (security-sensitive), it asks the user to create `.env` — cost if wrong: T11 delayed until user responds.
- R6 Ruling: T12 edits `Graduation_Thesis/Đề cương KLTN.md` directly (user approved plan incl. this); review by reading the file, no git package; .docx untouched — cost if wrong: user reverts text edits.

## Progress
Task 1: complete (commits 81dab76..f1c6586, review clean)
Task 1: minor (deferred): README.md sets relative PY (warning) — fix in Task 11 README edit
Task 1: minor (deferred): store.in_force raises KeyError on unknown law_id — Task 2 must only call in_force for law ids of existing gold ids
Task 1: minor (deferred): article_text returns article text for nonexistent Khoản id (exists=False) — spec-consistent
Task 1: minor (deferred): ensure_qa_path RuntimeError branch untested; read_jsonl imported directly from vn-legal-qa in store.py
Task 2: review approved; controller confirmed 2 real gaps vs spec §6 → fix loop
Task 2: Ruling R7: assign_split must target n_dev TOTAL dev cases (count existing dev, assign only the shortfall; rest → locked), because spec §6 fixes dev=20 and re-running split after adding cases would otherwise grow dev — cost if wrong: small code change
Task 2: Ruling R8: CLI `freeze` refuses to overwrite an existing freeze.json unless `--force` (exit 2), because re-freezing silently erases frozen_violations and defeats spec §2 anti-goal — cost if wrong: author must pass --force once
Task 2: minor (deferred): per-rule tests assert only non-empty errors, law_ids guard untested, self-parent fact_removal passes, load_cases errors lack line numbers, save_cases not atomic
Task 2: fix round 1/5 (4 addressed, 0 open — dev cap, freeze guard, substring asserts, self-parent; commits 2e14784..90c2b4d)
Task 2: minor (deferred): freeze refusal message on stdout not stderr; split CLI has no --n-dev flag
Task 2: complete (commits f1c6586..90c2b4d, review clean)
Task 3: fix round 1/5 (2 addressed, 0 open — dedup test sensitivity, empty ALQAC dir exit 1; commits 5c20b63..30f07c8)
Task 3: minor (deferred): Zalo seeds not deduped against ALQAC; bare KeyError on malformed records; CLI test monkeypatches ArticleStore.from_qa
Task 3: complete (commits 90c2b4d..30f07c8, review clean) — real run 418 seeds: BLDS 318, BLLD 80, LDN 21, LTM 0
Task 4: complete (commits 30f07c8..14827da, review clean)
Task 4: minor (deferred): draft_case doesn't type-check LLM JSON (facts as string splits into chars); missing gold article → TypeError; --ids duplicates; one bad seed aborts batch (resumable)
Task 5: complete (commits 14827da..4829dba, review clean)
Task 5: minor (deferred): leak test only checks "Dieu468" (use id regex); ROLES uniqueness test weak; empty citation strings kept; import order in test
Task 5: Ruling R9: BASE_RULES keeps placeholder-only citation format ([<MÃ_LUẬT>_Dieu<số>]); Task 11 smoke must check that real answers contain bracketed ids; if they don't, a neutral concrete example not tied to any case (e.g. [BLDS2015_Dieu1]) may be added — cost if wrong: lower citation recall for all configs equally until fixed
Task 6: fix round 1/5 (4 addressed, 0 open — unhashable irrelevant, claim index bounds, unknown id test, shadowing; commits a90c78d..39fee9f)
Task 6: minor (deferred): "Chỉ dựa vào các đoạn trích…" sentence and context+case_prompt assembly duplicated in b1_rag/b1plus_reflect; trace keeps ids not full prompts (prompts recoverable from LLM cache)
Task 6: complete (commits 4829dba..39fee9f, review clean)
Task 7: review approved; controller confirmed truncated-last-line resume as real gap (Review Focus 1: author will Ctrl+C runs; Task 10 reuses the pattern) → fix loop
Task 7: Ruling R10: on resume, an undecodable final line of answers.jsonl is treated as not done and the file is truncated to the last complete line before appending; any undecodable non-final line raises (real corruption) — cost if wrong: one case re-run
Task 7: minor (deferred): APIError includes deterministic 400s (hint could say check manually); resuming with changed --k mixes answers (doc note); results/ tracked in git (kept: results are thesis evidence)
Task 7: fix round 1/5 (3 addressed, 0 open — done_ids truncation recovery, locked/success CLI tests, hint+docs; commits bc4456f..7b8d56d)
Task 7: minor (deferred): authoring.py CLI resume parse is naive (crash on truncated drafts.jsonl line) — could reuse run.done_ids
Task 7: complete (commits 39fee9f..7b8d56d, review clean)
Task 8: review Needs fixes (2 Important, one plan-mandated)
Task 8: Ruling R11: retrieval_recall/precision averaged over ALL rows (None skipped), not only answered — Tầng 1 measures the retriever before generation; filtering by abstention biases it — cost if wrong: recompute from scores.jsonl
Task 8: Ruling R12 (overrides plan text "0.0 nếu gold rỗng"): citation precision/recall and f_claim averaged over answered ANSWERABLE rows only (requires_abstention rows excluded from Tầng 2; their failure is counted by FAR/E5); citation_scores returns recall None when gold empty — avoids double-penalising E5 inside Tầng 2 — cost if wrong: recompute from scores.jsonl
Task 8: Ruling R13: judge_failures stays = rows with truthy judge_error (counts claim-judge and reasoning-judge failures); exclusion stays keyed on reasoning_correct None — Task 10 sets reasoning_correct None only on reasoning-judge failure — cost if wrong: count mismatch visible in summary
Task 8: fix round 1/5 (5 addressed, 0 open — retrieval over all rows, Tầng 2 over answered answerable, selective test, k<=0, docstrings; commits 52551d3..9e44295)
Task 8: minor (deferred): no direct test of classify_error with recall None; judge_failures vs exclusion predicate (R13)
Task 8: complete (commits 7b8d56d..9e44295, review clean)
Task 9: complete (commits 9e44295..7c6ca78, review clean)
Task 9: Ruling R14: trivially short evidence quotes (e.g. "20", "Câu hỏi") currently pass the substring check; deferred to Plan 2 where judge–human agreement (50 hand-labelled pairs) calibrates a minimum quote length — cost if wrong: F_claim inflated equally for all configs until then
Task 9: minor (deferred): blindness test's "B0 not in text" is vacuous; judge.py lacks type hints
Task 10: review approved; controller confirmed 3 load-bearing gaps → fix loop
Task 10: Ruling R16: answer.error rows get f_claim=0.0 (not None) — Review Focus 2 says error answers count as answered and wrong; None would reward configs that emit broken JSON — cost if wrong: recompute
Task 10: Ruling R17: model_version is pinged at the START of each scoring run and stored as `judge_model` in every row; summary.json gets `judge_models` (sorted distinct) and stderr warns if more than one — spec §3 requires the real judge version in every log and one version for all scoring — cost if wrong: one extra key
Task 10: Ruling R18: scorer reads answers.jsonl read-only (an undecodable last line is skipped with a warning, never truncated) — runner owns its file; truncating could cut a line being written — cost if wrong: none
Task 10: fix round 1/5 (7 addressed, 0 open — f_claim 0 for error rows, judge_model per row + judge_models, read-only answers, header test, dash, early exit, main split; commits 6c35143..0d8ab1e)
Task 10: minor (deferred): rows without judge_model excluded from judge_models; store loaded before ping
Task 10: complete (commits 7c6ca78..0d8ab1e, review clean)
Task 12: fix round 1/5 (trim NLLP claims to spec, TODO markers, mục 3/5 wording) ; fix round 2/5 (matrix row stray cell) — round 2 verified by controller mechanical check: all matrix rows 9 pipes (8 cells)
Task 12: complete (file edited outside git; backup at workspace de-cuong-before-task12.md; diff task-12-fix.diff)
Task 12: minor (deferred): mục 5 sentence reads stiffly after minimal edit; NLLP author names TODO; mục 10 "100 (tối đa 150)" vs schedule wording
Task 11: part A complete (commit e30e5e5: examples.jsonl valid, retriever loads offline, README Chạy thử); part B (Steps 2–5, real API) waits for author's .env per R5
Final review: With fixes — I-1..I-5 + k recording dispatched as one fix wave (see final-findings.md)
Final fix wave: commit 0de0890 (I-1..I-5, M-k), scoped re-review: all addressed, 148 passed
Final: parked — revert-after-label-fix: done-check uses "any row matches fingerprint" but summary uses latest row, so reverting labels A→B→A keeps row B — Ruling: real but narrow (requires reverting a logged label fix); fix in Plan 2 by filtering rows to current fingerprint before latest-row dedup; until then, after any label revert delete that case's rows from scores.jsonl — cost if wrong: one case scored against stale labels
Final: minor (deferred): cache path sanitising allows "."/".."/empty version; write_summary_md KeyError on pre-change summary.json for configs without answers this run; summary.json doesn't record scored k; rows for case_ids removed from answers still counted
Task 11: part B pending author .env — workspace kept until smoke run done
