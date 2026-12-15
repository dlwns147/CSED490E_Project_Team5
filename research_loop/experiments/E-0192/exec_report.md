# E-0192 execution report: shared difficulty and restart recovery (archival, CPU only, 0 GPU-h) — fix round 1

E-0192 fitted a two-level time-to-completion model (shared lognormal problem difficulty x within-problem piecewise hazard) on E-0163's archived seed pairs (E-0163 = paired Part P proof baseline suite: gpt-oss-120b high effort, seed 0 at a 96k cap, seed 1 live at 32k) over 140 development problems, tested its recovery forecast on 140 held-out problems, and replayed the restart policy ("cut at 24k; if no completed proof, buy one 32k draw") at matched cost. The development size gate failed for both primary comparisons, so per the prereg only justified upper bounds are decision results: the matched gain upper bound is -3.7 pp under the strict judge (UCB below +3), and the suppression upper bound is +39.4 pp (not below 0). The lower-bound mechanism rows are null (imprecise) and kept as descriptive results. A blind LLM audit of the 93 changed-submission proofs agreed with the strict judge on 78% (kappa 0.47); under its labels the gain upper bound is +1.1 pp, but resolving every judge/reviewer disagreement against the baseline moves it to +4.6 pp, past +3.

## Fix round 1 (audit_feedback.md)

**1. Size gate enforced in the decision artifacts.** `results/size_gate.json` (written before held-out scoring) has `separation_resolvable: false` (predicted separation 10.5 pp < MDE 10.9) and `three_point_resolvable: false` (3 < MDE 10.6). `code/e0192.py` now builds metrics with `gate_metrics()`: the decision rows `suppression_lcb_pp`, `forecast_skill_lcb` and `matched_acceptance_gain_lcb_pp` are written as null (not measured: imprecise, no verdict); the upper-bound rows `suppression_ucb_pp` (+39.4) and `matched_acceptance_gain_ucb_pp` (-3.7) stay. The lower-bound mechanism estimates are kept under clearly labelled descriptive names (`descriptive_suppression_pp` 27.0, `descriptive_suppression_lcb_pp` 14.7, `descriptive_forecast_skill` 0.061, `descriptive_forecast_skill_lcb` 0.019, `descriptive_matched_acceptance_gain_pp` -11.0, `descriptive_matched_acceptance_gain_lcb_pp` -18.2) and in `summary.json` -> `gate_enforcement`. They are descriptive only and support no win. The held-out stage was rerun under the same name `heldout` (20261205-141721_f47d83, rc 0); all numbers are identical to round 0 (deterministic seeds).

**2. Blind audit of changed submissions, specifications and references (LLM reviewer, not human).**
- *What is changed.* Only on held-out problems whose first draw missed the 24k cut (74) does the restart submit a different proof (the live second draw, gen1) from the uninterrupted baseline (the first draw, gen0); elsewhere both submit the same gen0 proof, so its label cancels. Packet = every completed gen0 (73) and gen1 (20) proof of those problems: 93 distinct texts, 73 problems (`code/make_blind_packet.py`, job blind_packet).
- *Blinding.* Proofs shuffled with neutral ids (P001...), problems renumbered (Q001...), no arm, seed, length, judge verdict or hypothesis; keys written to `nlp_data/rloop_raw/E-0192/blind_keys.json` (mode 600) and copied to `results/blind/keys.json` only after all labels existed. Six fresh Claude general-purpose subagent sessions (no conversation context) each read only one packet part and graded with the E-0163 strict rubric (VALID only at 7/7 with no substantive gap); a seventh fresh session audited the 73 problem statements. Prompts: `results/blind/prompt.txt`, `spec_prompt.txt`; outputs: `labels_part1-6.json`, `spec_labels.json`; session ids and replies: `reviewer_sessions.json`. **The reviewer is an LLM (same model family as the executor), not a qualified human.**
- *Agreement with the strict judge* (`results/blind/blind_audit.json`, 87 proofs graded by both; 6 judge grade failures excluded): 68/87 = 78.2%, Cohen kappa 0.47. Judge valid 32, reviewer valid 15, both 14; judge-valid/reviewer-invalid 18 (15 gen0, 3 gen1), judge-invalid/reviewer-valid 1 (gen0). The reviewer is stricter than the judge.
- *Specifications and references.* 67/73 statements SPEC_OK; 6 flagged (4 answer-only phrasings: irish_2021_4, aime_2025_9, brumo_2025_29, aime_2025_30; IMOSL_2020_30 includes the official answer; BMOSL_2016_3 ambiguous quantifier); 0 need an external reference. The E-0163 pool has no reference solutions; judge and reviewer both grade reference-free.
- *Matched gain (restart minus the single-attempt hull at equal mean cost; held-out 140; 2000-draw problem bootstrap with hull refit; "UCB" = max of the simultaneous bound with c = 2.32 and the marginal 97.5% point):*

| Labels on the 93 changed proofs | Restart valid | Matched baseline | Gain (pp) | UCB (pp) | UCB > +3? |
|---|---|---|---|---|---|
| strict judge (registered decision labels) | 46.4% | 57.4% | -11.0 | -3.9 (registered with dev refits: -3.7) | no |
| LLM reviewer | 44.3% | 47.9% | -3.6 | +1.1 | no |
| adverse: each disagreement resolved for the restart (gen1 valid if either grader says valid; gen0 valid only if both do) | 46.4% | 47.1% | -0.7 | +4.6 | **yes** |
| adverse plus judge grade failures and the 6 spec-issue problems resolved for the restart | 49.3% | 45.0% | +4.3 | +10.3 | **yes** |
| ceiling, not plausible (all 20 completed second draws valid, all changed first draws invalid) | 55.0% | 40.7% | +14.3 | +20.9 | yes |

  Plainly: under the strict judge and under the blind LLM reviewer the upper bound stays below +3; the most adverse plausible label changes (taking, proof by proof, whichever of the two graders favours the restart) move the upper bound past +3 (to +4.6 pp, and to +10.3 pp if grade failures and flagged statements are also resolved against the baseline). These are sensitivity results (`metrics.json`: `sensitivity_gain_ucb_pp_*`, `blind_judge_agreement`); the registered decision row stays on the strict-judge labels.

## Question
Does shared problem difficulty explain the weak accepted-proof recovery of a fresh draw after a 24k cutoff miss? And does the replayed restart stay below a 3-pp gain over uninterrupted generation at equal mean charged tokens?

## What was run

**Data.** All data comes from E-0163 and was only read, never written:
- per-problem records from `nlp_data/rloop_raw/E-0163/units` and `payload`;
- strict-judge labels on each completed proof (E-0114 judge; grader failures count as not accepted, as in E-0163).

The two legs:
- **Leg 1** is a replay of seed 0 (gen0, 96k cap): the first 24k tokens of that trajectory.
- **Leg 2** is the live seed-1 attempt at 32k (gen1).

The assembly reproduces E-0163's single-cap and seed-1 accuracies and costs exactly (`results/tests.json` test 4).

**Split.** 140/140, stratified by competition family, seed 192, frozen in `results/split.json` before fitting. Families with fewer than 10 problems are pooled as "other", giving 11 families.

**Model.**
- **Hazard.** z_i·exp(β_family)·h0(t), with h0 piecewise constant on the token bins 0/8/16/24/32/48/64/96k. z_i is lognormal with mean 1 and spread σ. It is fitted by maximum likelihood on both legs (gen0 censored at 96k, gen1 at 32k), using 40-node Gauss–Hermite quadrature.
- **Acceptance.** P(strict accepted | completed) is pooled per attempt and per length bin (attempt 1: ≤16, 16–24, 24–32, 32–48, >48k; attempt 2: ≤16, 16–24, 24–32k).
- **Rival.** The same model refitted with σ = 0.

**Forecast.** For a held-out miss in family f:

  p = E[S(24k|z)·V2(32k|z)] / E[S(24k|z)]

**Contrasts on the held-out misses** (all in `results/summary.json`):
- suppression = mean(p_indep − y) × 100;
- forecast skill = mean[(p_indep − y)² − (p_shared − y)²];
- predicted suppression = mean(p_indep − p_shared) × 100.

**Restart replay.**
- If gen0 finished within 24k, submit it. Charge: input + T0.
- Otherwise buy gen1 and submit it if it finished. Charge: both inputs + 24,000 + T1.

**Baseline.** The upper hull of the E-0163 single-attempt caps (16k/32k/48k/96k, held-out problems only), using E-0163's matched_baseline rule (best anchor or two-anchor mixture at the restart's mean cost), refitted in every draw.

**Intervals.** 2000 paired problem-bootstrap draws: development problems are resampled and both models refitted, then held-out problems are resampled and the cost is rematched. Simultaneous 95% bounds use max-|t| over the three primary contrasts (c = 2.32). Marginal percentile intervals are also given.

**Size gate** (`results/size_gate.json`, written 04:35Z before the held-out stage ran). The development bootstrap with refits gives s_D, and MDE = 2.80·s_D/√140:

| Contrast | MDE |
|---|---|
| suppression | 10.9 pp |
| forecast skill | 0.033 |
| matched gain | 10.6 pp |

The predicted separation on development was 10.5 pp (95% interval [5.8, 13.7]). That is below its MDE, so the gate records "not resolvable". The 3-pp target is also below its MDE (10.6 pp), so the gate records "not resolvable" for it too. Per the prereg, inference is limited to justified upper bounds.

## Commands (from the repository root; job_command = `python -m rloop --root ... job --exp E-0192`)
- `job --profile cpu --name tests -- ~/venvs/bfcl/bin/python experiments/E-0192/code/e0192.py tests experiments/E-0192/results`
- `job --smoke --profile cpu --name smoke -- ... e0192.py smoke ... --draws 40`
  - Runs on development problems only, with an internal 70/70 split. Outputs are in `results/smoke/`.
  - The first attempt was rc 1 (restart cost above the anchor range; fixed below) and was rerun under the same name.
- `precheck --exp E-0192 --smoke` → OK.
- `job --profile cpu --name dev_fit -- ... e0192.py dev ... --draws 2000`
- `job --profile cpu --name heldout -- ... e0192.py heldout ... --draws 2000`
- `job --profile cpu --name figure -- ~/venvs/geo/bin/python ... e0192.py figure ...`
- `job --profile cpu --name miss_breakdown -- ... code/miss_breakdown.py results`

- Fix round 1: `job --profile cpu --name tests|smoke|heldout` (reruns on the gated code), `job --profile cpu --name blind_packet -- ... code/make_blind_packet.py results <keydir> 6`, blind grading by 7 fresh subagent sessions (prompts and outputs in results/blind/), `job --profile cpu --name blind_audit -- ... code/blind_audit.py results <keyfile>` (first attempt rc 1, key-map bug, rerun under the same name rc 0), `precheck --exp E-0192 --report experiments/E-0192/exec_report.md` -> OK.

Environment: Slurm CPU profile (8 CPUs); numpy and scipy in the bfcl venv; matplotlib in the geo venv. GPU-hours: 0.

## Fitted parameters (development, 140 problems; `results/dev_fit.json`, 95% bootstrap intervals with refits)

**Frailty.**
- σ = 1.28 [0.91, 1.54]. No draw was unconverged or hit a bound.
- Likelihood-ratio statistic for σ against σ = 0: 41.5.

**Baseline hazard h0** (per 1k tokens):

| Bin | h0 | 95% interval |
|---|---|---|
| 0–8k | 0.035 | [0.014, 0.067] |
| 8–16k | 0.19 | [0.08, 0.39] |
| 16–24k | 0.45 | [0.17, 0.99] |
| 24–32k | 0.56 | [0.19, 1.58] |
| 32–48k | 0.90 | [0.29, 2.77] |
| 48–64k | 1.87 | [0.56, 5.86] |
| 64–96k | 7.7 | [2.5, 25.4] |

This is the reference-family scale (putnam). The family log hazard ratios range from −3.89 (RMM) to +0.20 (irish); all are in `dev_fit.json`.

**Acceptance given completion, attempt 2:**

| Completion length | Accepted | Rate | 95% interval |
|---|---|---|---|
| ≤16k | 36/38 | 0.95 | [0.86, 1.00] |
| 16–24k | 19/23 | 0.83 | [0.65, 0.96] |
| 24–32k | 9/15 | 0.60 | [0.33, 0.86] |

**Acceptance given completion, attempt 1:**

| Completion length | Accepted | Rate |
|---|---|---|
| ≤16k | 35/39 | 0.90 |
| 16–24k | 16/22 | 0.73 |
| 24–32k | 6/14 | 0.43 |
| 32–48k | 12/21 | 0.57 |
| >48k | 7/43 | 0.16 |

## Results (held-out 140 problems, one archived seed pair each; `results/summary.json`, `results/metrics.json`)

**Recovery among the 74 held-out misses:**

| Quantity | Value | 95% interval |
|---|---|---|
| Observed recovery | 10.8% | [4.3, 18.0] |
| Shared-difficulty forecast | 26.4% | [20.7, 34.5] |
| Independence forecast | 37.8% | [30.2, 45.8] |
| Predicted suppression | 11.4 pp | [6.7, 14.7] |

Second-leg states among the misses (`results/miss_breakdown.json`): 54 truncated at 32k, 8 valid, 10 invalid, 2 grade failures.

**Prereg rows** (round-0 values; after fix round 1 the three lower-bound rows are null in metrics.json because the size gate failed, and their values are descriptive only):

| Metric (prereg row) | Predicted | Observed point | Simultaneous 95% bound | Marginal 95% |
|---|---|---|---|---|
| suppression_lcb_pp (win, > 0) | > 0 | 27.0 pp | LCB 14.7 | [17.1, 37.5] |
| forecast_skill_lcb (win, > 0) | > 0 | 0.061 (Brier 0.129 shared vs 0.190 independence) | LCB 0.019 | [0.028, 0.099] |
| matched_acceptance_gain_ucb_pp (win, < 3) | < 3 | −11.0 pp | UCB −3.7 | [−17.1, −4.8] |
| matched_acceptance_gain_lcb_pp (kill, > 3) | not > 3 | −11.0 pp | LCB −18.2 | — |
| suppression_ucb_pp (kill, < 0) | not < 0 | 27.0 pp | UCB 39.4 | — |

**Accuracy and tokens on held-out** (strict-judge valid, mean charged tokens in + out):

| Arm | Valid | Tokens |
|---|---|---|
| Restart | 46.4% [38.6, 55.0] | 34,156 [30,572, 37,509] |
| Matched baseline (13% 48k + 87% 96k) | 57.4% | 34,156 |
| Single 16k | 32.9% | 13,866 |
| Single 32k | 45.0% | 22,431 |
| Single 48k | 54.3% | 28,161 |
| Single 96k | 57.9% | 35,069 |

Further detail on the restart and the comparisons:
- **Restart output and compute.** 33,880 output tokens; active-parameter tokens 1.74e14.
- **Restart submissions.** The second leg was bought on 52.9% of problems. Of the 140 problems, 66 submitted the first leg, 20 submitted the second leg and 54 had no submission; 4 were grader failures.
- **Restart vs single 96k.** −11.4 pp [−17.1, −5.7] at −913 tokens [−3,300, +1,311].
- **Checks (reported separately; they are not baselines).** Refinement: 46.4% at 30.1k tokens. Best-of-two + verifier: 50.0% at 47.8k tokens.

**Strict judge's measured error.** On the 40-proof human-labelled fixture (E-0163 `sanity_judge.json`), the judge accepted 17/20 valid proofs and 3/20 invalid ones. Corrected for these rates (Rogan–Gladen), the matched gain is −8.3 pp. Its marginal interval is [−18.7, +4.9] when the error rates are also drawn from Beta posteriors.

Figure: `results/figures/restart_recovery.png`.

## Deviations
1. **Matched baseline above the measured cost range.** When the restart costs more than the costliest anchor (single 96k), the baseline is the best anchor costing at most that much (free disposal, no extrapolation). The gain is then an upper bound. The registered rule was "measured hull at equal mean cost, no extrapolation"; the E-0163 code returns undefined there.
   - At the point estimate the restart lies inside the range (34.2k < 35.1k), so this does not apply there.
   - It applies in 22.3% of bootstrap draws.
   - affects_decision false.
2. **Blind validity sensitivity.** No human labels exist for the changed submissions. The judge-error correction above replaces a blind relabel, and no audit of specifications or references was done. affects_decision false.
3. **Unregistered specification choices**, fixed before fitting:
   - family pooling below 10 problems into "other";
   - hazard and acceptance bin edges;
   - grader failures counted as not accepted (E-0163 rule);
   - Bootstrap: 2000 draws, max-|t| simultaneous bounds. Not a change to the registered design.

   affects_decision false.
4. **Smoke data source.** The smoke ran on development problems only (internal 70/70 split), not on 1–2 units, so that held-out problems stayed unscored until after the size gate. affects_decision false.

```exec-report
status: done
gpu_h_used: 0.0
results_dir: experiments/E-0192/results
sanity_test_passed: true
smoke_passed: true
infeasible: false
deviations:
  - {what: "matched baseline when the restart costs more than the costliest anchor (22.3% of draws; not at the point estimate)", registered: "measured hull at equal mean cost, no extrapolation", ran: "best anchor at lower cost (free disposal); gain is then an upper bound", affects_decision: false}
  - {what: "blind changed-submission, specification and reference audit by an LLM reviewer", registered: "blind validity sensitivity on changed submissions; audit specifications and references", ran: "fresh blinded Claude sessions graded the 93 changed proofs and 73 statements (not a human reviewer); agreement 78.2%, kappa 0.47; gain UCB +1.1 pp under its labels, +4.6 pp under the most adverse plausible disagreement resolution; decision rows stay on strict-judge labels", affects_decision: false}
  - {what: "size gate failed: lower-bound decision rows suppression_lcb_pp, forecast_skill_lcb, matched_acceptance_gain_lcb_pp reported as null (imprecise); values kept as descriptive_* metrics", registered: "limit inference to justified upper bounds if below MDE", ran: "as registered", affects_decision: false}
  - {what: "specification choices not in the prereg", registered: "family-adjusted piecewise hazard, pooled attempt/length-bin acceptance", ran: "families <10 problems pooled as other (11 families); hazard bins 0/8/16/24/32/48/64/96k; grader failures counted as not accepted", affects_decision: false}
  - {what: "smoke size", registered: "1-2 units", ran: "development problems only, internal 70/70 split, 40 draws (held-out unscored until after the size gate)", affects_decision: false}
  - {what: "one truncated jobs.jsonl row (smoke 20261205-140556, cut by a /home1 read-only event); row text kept in results/logs_txt/jobs_jsonl_truncated_row_140556_smoke.txt and the smoke rerun under the same name", registered: "-", ran: "-", affects_decision: false}
changed_files_outside_experiment: []
summary: "Gate enforced: lower-bound rows null; decision upper bounds suppression_ucb +39.4 pp, matched gain UCB -3.7 pp (strict judge). Blind LLM audit of 93 changed proofs: 78.2% agreement (kappa 0.47); gain UCB +1.1 pp under its labels, +4.6 pp (past +3) under the most adverse plausible disagreement resolution. 0 GPU-h."
expect_jobs: []
finalize_command: ""
expect_artifacts: []
```
