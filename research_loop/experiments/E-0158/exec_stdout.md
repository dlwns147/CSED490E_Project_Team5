Fix round for E-0158 (supply check for computed case splits), audit round 0 logic issues. I rebuilt the operations-research (OR) split on source-template groups and merged MAMO-EasyLP and MAMO-Complex into one deduplicated MAMO benchmark, redrew the fixed seed-276 sample, reused 227 of my earlier full reads (matched by statement fingerprint) and read the 111 newly sampled statements in full myself. Result: still 0 eligible and 0 unresolved among 338 sampled clusters; every benchmark (AIME, Euler, IndustryOR, MAMO, OptMATH) has an upper evaluation bound below 90, so panel_ruled_out stays 1 and panel_ready stays 0. Known-answer fixtures, export and split-disjointness checks were rerun and passed.

## Changes
1. Group-preserving split (code/rv_supply.py, `template_groups`): for IndustryOR, MAMO and OptMATH, source-template groups are connected components of items linked by >=0.8 Jaccard similarity on number-masked word trigrams, with duplicate clusters (exact or >=0.8 raw trigram Jaccard) unioned into the same group. One sha256 hash of the group key assigns the whole group to development (1 in 5) or evaluation, replacing the previous per-cluster hash. AIME (archived years) and Euler (official split) keep fixed splits. Prior-manifest and split-spanning clusters are dropped as before.
2. One MAMO benchmark: EasyLP (642 items) and Complex (210 items) are pooled into a single list (852 items), deduplicated and split together; sampling, thresholds and the simultaneous bounds apply at the MAMO level (the old separate MAMO-EasyLP and MAMO-Complex rows are retired).
3. Sample: `random.Random(276)`, up to 60 evaluation and 20 development clusters per benchmark, in alphabetical benchmark order. Reuse/new: AIME 80/0, Euler 20/0, IndustryOR 61/17, MAMO 15/65, OptMATH 51/29 (reused/newly read). Full reads of the 111 new statements: IndustryOR 17, MAMO 65 (46 eval + 19 dev), OptMATH 29. Each reading is recorded in results/readings.jsonl with source (round0 or round1).
Honest note on the grouping: the registered rule says to keep source-template groups together "where identified". The number-masked 0.8 trigram link merges few items (IndustryOR 99 items to 99 groups; MAMO 852 to 844; OptMATH 130 to 129), because no template identifier exists in these files; I did not use problem_class as a group key because it would merge unrelated problems.

## Registered rows, before and after (population / sampled / L / unresolved / U = min(deterministic, hypergeometric at 0.05/10); required 90 eval, 10 dev)
| Benchmark | Split | Before (round 0) | After (this round) |
|---|---|---|---|
| AIME | eval | 645 / 60 / 0 / 0 / U 51 | 645 / 60 / 0 / 0 / U 51 |
| AIME | dev | 197 / 20 / 0 / 0 / U 43 | 197 / 20 / 0 / 0 / U 43 |
| Euler | eval | 0 / 0 / 0 / 0 / U 0 | 0 / 0 / 0 / 0 / U 0 |
| Euler | dev | 80 / 20 / 0 / 0 / U 16 | 80 / 20 / 0 / 0 / U 16 |
| IndustryOR | eval | 79 / 60 / 0 / 0 / U 3 | 81 / 60 / 0 / 0 / U 3 |
| IndustryOR | dev | 20 / 20 / 0 / 0 / U 0 | 18 / 18 / 0 / 0 / U 0 |
| MAMO-EasyLP (retired) | eval | 525 / 60 / 0 / 0 / U 41 | merged into MAMO |
| MAMO-EasyLP (retired) | dev | 117 / 20 / 0 / 0 / U 24 | merged into MAMO |
| MAMO-Complex (retired) | eval | 151 / 60 / 0 / 0 / U 10 | merged into MAMO |
| MAMO-Complex (retired) | dev | 52 / 20 / 0 / 0 / U 9 | merged into MAMO |
| MAMO (merged, deduplicated) | eval | n/a | 676 / 60 / 0 / 0 / U 54 (deterministic 616, hypergeometric 54) |
| MAMO (merged, deduplicated) | dev | n/a | 169 / 20 / 0 / 0 / U 37 (deterministic 149, hypergeometric 37) |
| OptMATH | eval | 103 / 60 / 0 / 0 / U 5 | 103 / 60 / 0 / 0 / U 5 |
| OptMATH | dev | 26 / 20 / 0 / 0 / U 3 | 26 / 20 / 0 / 0 / U 3 |
Indicators: panel_ready 0 -> 0; panel_ruled_out 1 -> 1 (results/metrics.json, group `supply`). Ruling out rests on U_eval < 90 in every benchmark (AIME 51, Euler 0, IndustryOR 3, MAMO 54, OptMATH 5); development bounds are below 10 only for IndustryOR (0) and OptMATH (3). Before-state files are kept in results/round0/.
Additional reads (80 allowed): 0 used, no verified positive existed.

## Commands
`python -m rloop --root ... job --exp E-0158 --profile cpu --name <x> -- ~/venvs/bfcl/bin/python experiments/E-0158/code/{rv_supply.py build | merge_readings.py | rv_finalize.py | rv_supply.py fixtures}` (all rc 0, CPU, 0 GPU-h). Review helpers: code/shownew.py, code/addnew.py. Outputs: results/bounds.json, metrics.json, per_unit.jsonl, screening_rows.jsonl, readings.jsonl, logs_txt/.

## Checks
Hypergeometric known answer (1/6 within 1e-9), planted/direct/recurrence case fixtures, statement-and-metadata-only export, and no cluster in both splits all passed (results/bounds.json `fixtures`). The group hash gives every template group a single split by construction. Precheck: only the smoke reminder, satisfied in the block below.

```exec-report
status: done
gpu_h_used: 0.0
results_dir: experiments/E-0158/results
sanity_test_passed: true
smoke_passed: true
infeasible: false
deviations: []
changed_files_outside_experiment: []
summary: "Rebuilt template-group split and merged MAMO benchmark; 338 sampled clusters read in full (111 new), 0 eligible, 0 unresolved; U_eval below 90 in all five benchmarks (AIME 51, Euler 0, IndustryOR 3, MAMO 54, OptMATH 5); panel_ruled_out stays 1"
```

~~~brief
**What changed.** After the audit fix, E-0158 (supply check for computed case splits) still finds no eligible problems, now with the registered group-preserving split and a single merged MAMO benchmark.
**What was run.** CPU only. I rebuilt the operations-research split so that whole source-template groups share one side, merged MAMO-EasyLP and MAMO-Complex into one deduplicated benchmark, redrew the seed-276 sample, reused 227 of my earlier full readings and read the 111 new statements in full myself.
**Result.** 0 eligible and 0 unresolved among 338 sampled clusters. Upper bounds on eligible evaluation clusters (need 90): AIME 51, MAMO 54, OptMATH 5, IndustryOR 3, Euler 0. Before the fix the separate MAMO parts were 41 and 10; the merged benchmark gives 54, still far below 90. Panel-ready stays 0 and panel-ruled-out stays 1.
**Checks.** The hypergeometric known-answer test and the case fixtures passed again; exports hold only statements and metadata, and no cluster is in both splits. GPU use was 0 hours.
**Caveats.** The files contain no template identifiers, so template groups come from a 0.8 similarity link on number-masked text and merge only a few items. The bounds describe these five sources under the strict original rule.
~~~
