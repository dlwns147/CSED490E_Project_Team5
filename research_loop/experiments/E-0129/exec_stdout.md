# E-0129 EVALFULL: execution report

E-0129 re-grades the 510 stored attempts of the E-0107 Euler bank (170 problems x seeds 151-153) with a lossless exponent comparator, audits both members of all 98 original discordant pairs, recomputes the frozen E-0123 endpoints on corrected labels, and scans the delivered tool output for printed gold-equal numbers without using gold in the extraction. All six known-answer tests passed before any wrong attempt was read. One label was wrong (pe776 seed 151, `9.627509725002e+33`); correcting it moves no endpoint across a registered threshold, and no wrong attempt printed a gold-equal number (3 attempts stay unresolved because tool-output events are missing from the log). CPU only, 0 GPU-h, no generation. Single census of a fixed bank (no seeds to replicate; at most 170 independent problems).

## Question
Which recorded E-0107 labels are wrong, how far do the frozen E-0123 endpoints move on corrected labels, and how often does a wrong attempt print a gold-equal number that a gold-free extraction would see?

## What ran (all through `rloop job --gpus 0` with `srun`, CPU partition, job names `nlp_evalfull_*`)
- `code/evalfull.py ... onecheck` (pe776 only), then `... run`: sanity tests 1-6, stage 1 regrade, candidate scan, member table, recorded endpoints.
- `code/unres_view.py` + `code/unres_adjudicate.py`: Claude's single reading of the unresolved list (after the automatic pass).
- `code/evalfull_post.py`: census classes, corrected labels, pairs, endpoints, H and unresolved reasons, h_bank, secondary results, `metrics.json`. Run twice (before and after the unresolved adjudication; same job name, both rc=0).
- `code/evalfull_fig.py`: 2 figures. Reused: E-0115 `grader()`, `capped_restart`; E-0117 delivery boundary and tokenizer idea; E-0123 pair construction, weighting, tie rule 0.5, 10,000-resample problem-clustered bootstrap (seed 0), conf values read from E-0123 `rows.jsonl`.
- Failed jobs superseded by a same-name rerun: `evalfull_one` (decimal overflow in rounding, fixed with a guard), `evalfull_fig` (matplotlib only in the geo venv; rerun with it).

## Frozen choices made at execution (before any wrong attempt was read)
- Lossless comparator: recorded grader first; else `e+NN`->`eNN` and `E`->`e` and grade again; no rounding, no tolerance change.
- Candidate grammar: integers, decimals, scientific `e/E/e+NN/e-NN`, `,` and `_` separators removed (merged and split readings both kept); tokens touching the delivery-cut marker are not candidates; all tries, init cells excluded.
- Hit: integer gold -> exact string via the project grader; decimal gold -> candidate rounded HALF_UP to the statement's stated decimals or significant digits (table `PREC`, read by Claude from the 21 non-integer statements), then the project grader; scientific gold -> mantissa decimals stated, exponent without `+`.
- Unresolved reasons: `delivery_missing_or_truncated` = fewer logged tool cells than the attempt's `n_codes`, or a delivery-cut cell; `unparsable` = spaced digit groups or `x10^k` notation flagged by a frozen detector; `precision_undeterminable` never occurred (all 21 statements fix the precision).
- Endpoint interpretation: status of the E-0123 prediction rows (r_stage win lo>0.70 / kill hi<0.60; r_conf_prefix win lo>0.60 and kill-row lo>0.5; r_calls win lo>0.5) and, for r_conf_term (no registered row), the position of its adjusted interval against 0.5.

## Results (all numbers from files under `results/`)
| Quantity | Predicted | Observed | File |
|---|---|---|---|
| Lossless regrade: flips to correct / to wrong (510 attempts) | >=1 (pe776 s151) / 0 | 1 (pe776 s151) / 0 | stage1.json |
| ONE accuracy recorded -> corrected | 50.98% (260/510) | 50.98% -> 51.18% (261/510) | sanity.json, secondary.json |
| pe964 s152 `0.0000000000e+00` vs gold `4.7126135532e-29` | listed | wrong under both graders (value differs) | stage1.json |
| Cross-bank (older stored Euler files) | 28 rows (prereg) | 39 scientific-form rows in 36 files (18 plus-signed); 10 flip to correct, 0 to wrong | stage1.json |
| Census: members audited (36 submitted + 62 landmark pairs) | classes none/grader/gold/specification/unresolved | 99 members: 98 none, 1 grader (pe776 s151, in 2 submitted and 2 landmark pair memberships); 0 gold, 0 specification, 0 unresolved | census_members.json, stage2.json |
| Pairs after correction (submitted / landmark) | - | 36 -> 34 pairs, 20 -> 19 problems / 62 -> 60 pairs, 31 -> 30 problems | stage2.json |
| Endpoints whose registered interpretation changes | expected 1-2 flips, no change | 0 of 4 families | stage2.json |
| r_stage (submitted) recorded -> corrected | - | 0.846 -> 0.833 | stage2.json |
| r_calls (submitted) | - | 0.438 -> 0.434 | stage2.json |
| r_conf_term (submitted / landmark) | - | 0.650 -> 0.658 / 0.726 -> 0.733 | stage2.json |
| r_conf_prefix (landmark) | recorded 0.419 | 0.419 -> 0.433 | stage2.json |
| RESTART - ONE utility (U_gen) recorded -> corrected, 170 problems, 3 seeds | - | +1.004 -> +1.004, 95% CI [-0.246, +2.361] both | secondary.json |
| h_bank_lower / h_bank_upper | upper < 0.02 expected | 0.000 / 0.0059 (3 unresolved of 510) | stage3.json |
| Resolved printed-gold hits on wrong attempts (corrected labels) | 0 expected | 0 (the one hit before correction is pe776 s151, now a correct label) | stage3.json |
| Conditional Clopper-Pearson one-sided 95% upper bound on problem-level Z | 0.0175 at zero events | 0.0175 (resolved), 0.0450 (counting the 3 unresolved) | stage3.json |
| Oracle ceiling (either-direction rounding, gold-dependent) | - | 0.000 | stage3.json |
| Positive control: gold detected on correct attempts | - | integer 218/222, decimal 33/33, scientific 6/6 | stage3.json |
| Wrong attempts with >=1 parsed candidate | - | 247 of 249 | stage3.json |

Sanity tests (sanity.json): T1 comparator 20/20 rewritten accepted, 20/20 last-digit-changed rejected; T2 planted gold recovery 20/20 in each of 6 formats; T3 20 rounding-boundary fixtures reproduce their fixed verdicts; T4 shuffled-gold rate 0.00033 (< 0.005); T5 ONE = 260/510 = 50.98%, lossless regrade changes only pe776 s151; T6 recorded endpoints reproduce E-0123 to 1e-9 (r_conf_prefix landmark 0.419). The recorded RESTART and ONE U_gen reproduce E-0115 exactly.

Unresolved list (`unresolved_adjudication.json`): 32 attempts were flagged by the automatic pass (25 `unparsable`, 7 delivery). Claude read them once: the 25 `unparsable` flags were space-separated numeric tables (no `x10^k` notation, gold digits absent) -> no hit; 4 delivery-cut cells have no gold in the delivered head or tail and none straddling the cut -> no hit; 3 attempts (pe500 s151, pe943 s152, pe960 s152) have 1, 1 and 13 tool cells missing from the event log and stay unresolved.

## Deviations
- Cross-bank row count is 39 (my rule: answer string fully scientific-form) versus the prereg's 28; flips are reported with my rule.
- The census labels were assigned by Claude from a table of submitted answer, gold, stated format and regrade: every recorded-correct member's boxed string is character-identical to the gold, every recorded-wrong member's boxed value differs from the gold (or is not a number) and the gold digits do not occur in its final message. No per-member free-text reading beyond this table; the `none` reasons are templated.
- `unparsable` detector (frozen) turned out to flag whitespace tables; resolved by the single adjudication pass as the prereg allows.
- Test 1 "20 correct submissions" is synthetic: only 3 problems have scientific gold, so the 20 are the sci golds in e+NN/E+NN/E forms and 3 wrappings.

## Reproduce
From `host/rloop`: `rloop job --exp E-0129 --gpus 0 --name <n> -- srun -J nlp_<n> -p cpu-max16,cpu-max10,cpu-max24 -q nogpu --gres=none -c 4 --mem=8G ~/venvs/bfcl/bin/python code/<script> <E-0107 results> <E-0129 results> [mode]` in the order evalfull.py run, unres_adjudicate.py, evalfull_post.py, evalfull_fig.py (geo venv). `POC_DATA=~/SJ/POSTECH/nlp_data`.


```exec-report
status: done
gpu_h_used: 0.0
results_dir: experiments/E-0129/results
sanity_test_passed: true
infeasible: false
deviations:
  - "cross-bank exponent-form rows counted as 39 in 36 files (prereg said 28 in 23 files); 10 flip to correct, 0 to wrong"
  - "sanity test 1 uses 20 synthetic rewrites of the three scientific golds (only 3 such problems exist)"
  - "frozen unparsable detector flagged space-separated numeric tables; settled in the single unresolved-list adjudication"
changed_files_outside_experiment: []
summary: "pe776 seed 151 is the only wrong label (flips to correct); 0 of 4 endpoint families change interpretation; h_bank 0.000 to 0.0059 (0 resolved printed-gold hits, 3 unresolved)"
```

~~~brief
**What changed.** E-0129 (lossless regrade and printed-gold scan on the E-0107 Euler bank) found exactly one wrong label out of 510 and no wrong attempt that printed the gold answer.
**What was run.** CPU-only re-analysis of the 510 stored attempts: a lossless exponent regrade, a two-sided audit of both members of all 98 discordant pairs (36 submitted, 62 landmark), recomputation of the E-0123 pair endpoints on corrected labels, and a gold-free scan of delivered tool output for printed numbers that equal the gold answer.
**Result.** One label flips to correct (pe776 seed 151, written with a plus sign in the exponent), none flips to wrong; ONE accuracy goes from 50.98% to 51.18%. The audit found 99 members, 98 with correct labels and 1 grader error; 0 gold or specification errors. After correction 2 pairs leave each pair set; the five registered endpoints move by at most 0.014 (for example r_conf_prefix 0.419 to 0.433) and none changes its registered reading. Printed-gold rate on wrong attempts: lower end 0.000, upper end 0.0059 (3 unresolved of 510), against the predicted upper end below 0.02 and the 0.05 target for the lower end. The RESTART minus ONE utility difference stays +1.00 with interval -0.25 to +2.36.
**Checks.** All six known-answer tests passed before any wrong attempt was read; recorded accuracy 260 of 510 and E-0123 and E-0115 numbers reproduced exactly. Deviations: the older stored Euler files hold 39 exponent-form rows by my count (prereg said 28), 10 of which flip to correct.
**Caveats.** One bank of 170 problems with 3 dependent seeds, so this describes this bank only. Three attempts stay unresolved because tool-output events are missing from the log. The census labels were assigned from a table of answer, gold and format, not a per-attempt free reading.
~~~
