# E-0111 exec report — bounded parser-feedback replay for ONE (P03 MathConstruct, self-test-prompted OWN-EF)

E-0111 replayed, with no model calls, the stored P03 gpt-oss-120b MathConstruct OWN-EF attempts (276 instances x seeds 161-165 = 1,380 attempts). It compared each attempt's stored result after the benchmark-parser format feedback (ONE_EF) with the same attempt stopped at its first submission (ONE_FIRST). The feedback adds +1.39 points on the identifiable subset [95% CI +0.29, +2.99], and the bounds over all attempts are [+1.01, +1.74] points. Both known-answer tests and the baseline reproduction passed.


## Audit round 0 repairs
1. **Common grader for both arms.** The feedback arm's stored labels came from P03's grading run. They are now replaced by a regrade of every retained final answer (`final`, all 1,380 attempts) with the same frozen grader used for the first-submission arm: `Problem.parse_and_check`, in a forked child with the problem's timeout, as in `poc/e0102_grade.py`. All 1,380 regrades agree with the stored labels, with 0 disagreements and 0 unrecoverable objects (`run.json` → `EF_regrade_vs_stored`). Attempts without feedback now take their first-submission value from the same regrade.
   Every number is unchanged:
   - identifiable-subset gain +1.39 points [+0.29, +2.99];
   - full-population bounds +1.01 to +1.74 points;
   - ONE 79.86% (K = 5) and 79.80% (K = 4).
   The decision row stays "imprecise".
2. **Figure.** `figures/ef_vs_first.png` now has two panels:
   - left: the identifiable subset, with both arms on the same attempts;
   - right: all attempts, the feedback arm against the band of first-submission bounds.
   The caption and axis say "common grader". The earlier figure compared full-population feedback accuracy with identifiable-subset first-submission accuracy; it is replaced.

## Question
For ONE only, how many accuracy points does the reference-derived parser feedback add on P03 rows, with unidentifiable attempts bounded?

## What ran
- Data: P03 rows `results/x44/p03v2/mcong_s{161..165}.jsonl`, copied from gpu-server into `results/raw/` (SHA256SUMS there). These are fresh gpt-oss-120b samples with reasoning effort medium, under the `tir_submit_fmt` OWN-EF harness with FMT_TRIES = 2.
- Triggered attempt: `fmt[0].error` is not null, meaning the harness's `Problem.parse` rejected the first submission and returned the parser message. There were 96 of 1,380 (7.0%).
- ONE_FIRST:
  - Untriggered attempts: equal to ONE_EF, by construction and checked.
  - Triggered attempts: `\boxed{fmt[0].s}` is regraded with the identical benchmark grader (`Problem.parse_and_check` on the `instances_g.jsonl` instances from `poc/run_compute.py`). It is also re-parsed with `Problem.parse` to verify that it scores zero.
- Unresolved attempts: the first submission is stored as a 300-character prefix (10 attempts), or the replay boundary is ambiguous, meaning the re-parse succeeds or the grader raises (0 attempts). Each unresolved attempt contributes a difference in [y_EF - 1, y_EF].
- CI and MDE: paired bootstrap clustered by source problem (95 clusters), B = 20000.
- Commands, all run from the rloop root through the job command on Slurm CPU (`srun -p cpu-max16,... -q nogpu`):
  - `code/replay.py kat`
  - `code/replay.py run` (bfcl venv, `POC_DATA=.../nlp_data`)
  - `code/metrics_fig.py` (geo venv, because bfcl has no matplotlib)
- Logs are in `results/logs_txt/`.

## Checks
- KAT 1: a synthetic panel with planted pi_u = 0.05 and rho = 0.5 gives 2.54 points (target 2.5 ± 0.3). PASS (`results/kat.json`).
- KAT 2: on all 1,284 no-feedback attempts, EF = FIRST. PASS (`results/run.json`).
- Reproduction of the P03 ONE baseline from the stored rows:
  - K = 4: 79.80% (P03 README: 79.8).
  - K = 5: 79.86%.
  - `a_norm` is re-derived from `final` for 1,372 of 1,380 rows. The 8 mismatches are consistent with `final` being cut to its last 4,000 characters; correctness was taken from the stored `correct`.
- All 86 identified first submissions score 0 under the grader, and every one raises a parse error on re-parse.
  - Logged errors: 56 "Expected a primitive int/float..." (for example a symbolic `a` or `sqrt`) and 39 "Could not match the list depth".
- Of the 96 triggered attempts:
  - 66 identified attempts resubmitted: 19 correct, 47 wrong.
  - 20 identified attempts stopped without resubmitting: all wrong.
  - 10 prefix attempts: 5 correct, 5 wrong.

## Results (seeds 161-165, 276 instances, accuracy in %; source `results/run.json`, key K5)
| quantity | observed | prediction |
|---|---|---|
| ONE_EF (all 1,380 attempts) | 79.86 [73.6, 85.8] | – |
| ONE_FIRST, bounds over unresolved | [78.12, 78.84] | – |
| EF − FIRST, lower / upper bound | +1.01 [−0.22, +2.68] / +1.74 [+0.58, +3.37] | win: > +1.5; kill: < +1.0 |
| EF − FIRST, identifiable subset (1,370 attempts; 86 triggered and identified) | **+1.39 [+0.29, +2.99]**, SE 0.71 | win: > +1.5; kill: < +1.0 |
| MDE = 2.80·SE | 1.98 points (below the 2.4 plausibility cap, so the run is not forced to descriptive-only) | – |
| identifiable fraction of triggered | 86 / 96 = 89.6% (≥ 50%) | – |
| mean generated tokens: all attempts / triggered attempts (EF) | 5,191 / 9,574 | – |

- K = 4 (seeds 161-164) gives the same picture: bounds [+1.09, +1.72].
- Per-seed identifiable-subset accuracy: `results/metrics.json`.
- Decision-rule cell, applied mechanically: lower limit 1.01 < 1.5 and upper limit 1.74 ≥ 1.0, so the outcome is "otherwise: imprecise". Claim statuses do not change.

## Deviations
1. "Execution boundary ambiguous" is operationalised as: the replayed parse does not raise although the harness logged an error, or the grader raises (0 cases). The 20 attempts that stopped after feedback count as identified, because their first submission is complete.
2. The bounds use the full range [y_EF − 1, y_EF] per unresolved attempt.
3. MDE was computed in the same pass as the estimate, from the bootstrap of the identifiable-subset difference. It was not computed in a separate pre-label step, because the stored labels were already in the rows.
4. `metrics.json` gives one value per seed on the identifiable subset, which is the prereg's point-estimate population.
5. ONE_FIRST tokens cannot be measured: the tokens up to the first submission are not stored. Only EF tokens are reported.
6. The figure script ran in the geo venv, because bfcl has no matplotlib.
