status: abandoned      # PI 12-15 02:3x: eval not launched (user: analyze why spec-first fails); dev result + read_spec analysis; see knowledge/outcomes.jsonl

# Report {id}
<!-- Created at the start of the executor call and updated at every milestone; the PI reads only this page. -->

## Milestones
- [x] code written (code/h/gen267.py, code/lane267.sh, code/analyze_e0267.py, code/launch.sh, code/finalize.sh, code/split267.py, code/examples_spec.py)
- [x] sanity test (results/probes/p1_sanity.md: all PASS; Qwen MAMO/OptiBench dev replay 342 rows, 0 mismatches)
- [x] smoke through the production scorer, re-run after the launch_1 fixes (code hash fecdff6d362d8cab; results/smoke/{smoke.md,manifest.md,smoke_checks.md,reference_rows.jsonl,per_unit.jsonl,metrics.json,verdict_record.json}); score.py shows values for all 4 win/kill rows, 1 problem (`ran_on`, accepted)
- [ ] full run launched (run ids in jobs.jsonl)
- [ ] done (results/per_unit.jsonl complete; `python scripts/score.py` output saved as verdict.json)

## Against published work
<!-- PI, at close, from the audit's `published` lines: published vs our value, difference and tolerance,
reproduction status; for settings that cannot be compared, the difference and the claim still open -->

## Calls
2026-12-15 · exec_2 (fix round 1, launch_1.md): fixed all 7 issues (runtime stage records + validation, MDE certification without the n_dev rule, strict per-call usage, join / seed / manifest checks, reference rows, decision cases through finalize.sh + score.py, CHEAP/THINK-only frontier), recomputed the power table from the existing dev rows, re-ran the smoke on gs07 GPUs 4-7 · files: experiments/E-0267/{code/{analyze_e0267.py,lane267.sh,finalize.sh,start_lanes.sh,smoke_checks.py},results/probes/{power_mde.json,power_spec_seed1.md,power_spec_seed1_units.jsonl,dev_analysis/*},results/smoke/*,jobs.jsonl,report.md}; outside experiments: nlp_data/rloop_raw/E-0267/smoke (raw smoke rows, overwritten); nothing else.
2026-12-15 · exec_1 (smoke): reworked launch into 4 lanes (code/start_lanes.sh; launch.sh is a thin wrapper), q8b split over GPUs 5/6, run_meta copied by finalize.sh, analyzer MDE gate n_dev<20 + provenance notes + smoke split, smoke ids, smoke_checks.py; ran the smoke on gs07 GPUs 4-7 (q8b attempts 1-2 OOM, 3 ok), finalize, score.py, sanity · files: experiments/E-0267/{code/{launch.sh,start_lanes.sh,finalize.sh,lane267.sh,analyze_e0267.py,make_smoke_ids.py,smoke_checks.py},results/{split.json (added smoke ids),ids_smoke,smoke/*},jobs.jsonl,report.md}; outside experiments: nlp_data/rloop_raw/E-0267/smoke (raw smoke rows); nothing else.
2026-12-15 · probe p1 (power_spec_seed1): built the wrapper + analyzer + launch/finalize, sanity test, dev generation on gs07 GPUs 4-6 (3 lanes), power table · files: experiments/E-0267/{code/*, results/{split.json,ids_dev,ids_eval,probes/*}, jobs.jsonl, report.md}; outside experiments: nlp_data/rloop_raw/E-0267/p1_dev (raw rows); gs07 /SSD/sj_nlp/e267 created and deleted. Result: results/probes/p1.md

## Breakdown and outputs
<!-- score.py per-level table (every Breakdown factor); failure types counted in the outputs; 2-3 quoted examples per
arm (a win, a loss) with their signals -->

## Smoke summary (code hash fecdff6d362d8cab; details results/smoke/smoke.md)
- Lanes E-0267-smoke-{q4b,q8b-a,q8b-b,goss} (second launch): EXIT 0; 30 units x 6 arms scored, 0 missing, 15 cells valid, 0 failing runtime stage records (35 stage records, serving logs kept); sanity 48 PASS (342/342 replay rows exact).
- Issue 1 runtime: per-stage records validated (host gs07, GPUs 4-7, vllm 0.22.0, pinned model config / weights sha); provenance in verdict_record.json derived from them (q8b max_model_len 24576; q4b, goss 40960).
- Issue 2 MDE: n_dev < 20 rule removed; power table recomputed from the dev rows (no generation): 30 of 30 comparisons certified, MDE values unchanged; MDE < 5 pp: q8b|logior|SPEC+FACT-1 2.58 pp (n_dev 18), goss|mamo|SPEC 4.19, goss|mamo|SPEC+FACT-1 2.86. Chord-change share is reported, not gated (no registered threshold).
- Issue 3 cost: per-call usage, no zero defaults, billable retry or missing usage => INVALID. Issue 4 joins: duplicates, seed (field and formula), gold, extra ids, id-manifest equality (launch / lanes / analysis) => INVALID; manifests copied to results/smoke/manifest/.
- Issue 5: results/smoke/reference_rows.jsonl (one scored row per arm and model with usage and loaded config); SPEC+FACT-1 labelled LOCAL FACT VARIANT in verdict_record.json arm_variants and here: its checked facts come from the vendored module_index.json.gz and the gs07 sandbox venv, not the E-0258 container that produced the stored CHEAP+FACT-1 rows.
- Issue 6: 22 decision cases run through code/finalize.sh and scripts/score.py (9 fixture cases: WIN at exactly +5.0 pp with lower bound > 0, 4.95 pp -> HOLD, +5 pp with lower bound <= 0 -> HOLD, KILL, HOLD, ESTIMATE ONLY for MDE >= 5 pp and for an uncertified MDE, WIN with a certified MDE from 18 dev IDs, INVALID; 13 real-row corruption cases INVALID): all expected = actual (results/smoke/smoke_checks.md section 5, case folders results/smoke/cases/).
- Issue 7: CHEAP/THINK-only frontier with abstention at both candidate budgets in verdict_record.json (cand[..].single_generation) and cells.md; checked against the arm means and a linear program.
- Smoke is not a result: 2 ids per cell. Fixture cases use synthetic units (bypassing file loading only; the decision / output / score.py path is production).

## Deviations from the prereg
- Launch plan: four lanes on gs07 GPUs 4-7 (q8b split by task over GPUs 5/6), as the brief asked; the prereg's cap (16 GPU-h, 4 h) unchanged; expected wall ~1 h.
- q8b serving: max-model-len 24576, gpu-memory-utilization 0.85 (probe p1 used 32768 / 0.90; 0.90 and 0.88 hit OOM at warmup with two q8b servers started together). Sampling, prompts, caps unchanged; longest in+out of any q8b call seen is 11,863 tokens. The verdict's provenance now reports the served value from the runtime records.
- SPEC+FACT-1 FACT environment differs from E-0258's container (local FACT variant, above); prereg locked, not changed.
<!-- each: what, registered, ran, does it change what the win / kill rows compare -->

## Audit findings
<!-- - Audit N finding k: rerun | corrected estimate <old -> new> | scope narrowed <how> | caveat | rejected — why -->

## Problems / what a fix round needs
- score.py `ran_on` problem (accepted by the PI): final score.py output will show that one problem line; the analyzer's verdict_record.json is the verdict of record.
- Billable retries on fresh calls make that comparison INVALID by design (failed attempts leave no usage row); expect none, count in the final run's verdict_record missing / retry_usage.
- The development power table's old caveats text (hand-written) was overwritten by the regenerated power_spec_seed1.md; values are unchanged.

## Cleanup
Deleted: gs07 /SSD/sj_nlp/e267/out/smoke and smoke logs (copied first: raw rows nlp_data/rloop_raw/E-0267/smoke, lane and serving logs in results/smoke/run_meta), results/smoke/attempt1_logs (superseded, cited nothing), __pycache__ under code/, scratchpad files. Left on purpose: gs07 /SSD/sj_nlp/e267 (code, ids, goss CHEAP rows; small; start_lanes.sh re-ships), results/smoke/* (cited), nlp_data/rloop_raw/E-0267/smoke (source of smoke_checks). No process of ours is running (GPUs 4-7 idle).
