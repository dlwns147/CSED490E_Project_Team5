# E-0147 hand-off after the engine restart (nothing rerun)

The previous attempt had finished: its completed results were copied back from experiments/E-0147/attempts/attempt-1/results to experiments/E-0147/results (symlinks to nlp_data/rloop_raw/E-0147 kept; no job rerun, no GPU-h added, total 16.268 from results/jobs.jsonl). results/smoke_check.json was written by `precheck --smoke` on the existing metrics.json and per_unit.jsonl (pass true, no issues); the sanity runs themselves (G1, split check, known-answer test, smoke step) were done earlier through the job command (results/g1.json, results/jobs.jsonl). Precheck passes. The full report with all numbers is the fix-round report below, unchanged.

# E-0147 report (fix round 1, unchanged)

Fixed from the stored attempts, no new GPU generation. After charging the continuation input of the forced-close arms (all tokens charged, as the prereg says) the registered rule no longer picks a forced-close point: forced close at 8k costs 17.1k and at 12k 22.6k tokens per calibration attempt against the trained policy's 14.8k + 0.5k limit, so the chosen frozen point is the default T0.6 decoding (calibration accuracy 0.239, ahead of T0.3 0.206). The kill row is still met (ub95 0.95 < 3.0), the win rows are not. Sanity tests rerun through the job command passed; precheck prints only its standing smoke_passed reminder.

## 1. Token ledger (results/logs/ledger_old_vs_new.txt; analysis.json, choice.json)
Ledger now: tokens = input of every request + all generated tokens. A forced-close attempt pays the first request (prompt in, K tokens out) plus the continuation request, which re-sends prompt + first K tokens + the 3 closing tokens as input; the 3 inserted tokens are input, not output. Trained and default attempts are single requests (unchanged).
| | old (prefix not charged) | new (all tokens charged) |
|---|---|---|
| calibration ktok trained / T0.6 / T0.3 / forced 8k / forced 12k | 14.80 / 14.78 / 14.84 / 9.64 / 12.82 | 14.80 / 14.78 / 14.84 / 17.12 / 22.59 (limit 15.30) |
| calibration accuracy trained / T0.6 / T0.3 / forced 8k / forced 12k | 0.217 / 0.239 / 0.206 / 0.244 / 0.256 | 0.222 / 0.239 / 0.206 / 0.244 / 0.256 |
| chosen frozen point (registered rule) | forced close at 12k | default T0.6 |
| evaluation accuracy [95%] / ktok trained | 0.0637 / 15.68 | 0.0637 [0.010, 0.125] / 15.68 |
| evaluation chosen point | forced-12k 0.0708 / 13.53 | T0.6 0.0684 [0.003, 0.142] / 15.79 [15.16, 16.31] |
| evaluation forced 8k / forced 12k | 0.0613 / 10.01; 0.0708 / 13.53 | 0.0613 / 18.18; 0.0708 / 24.63 |
| u_excess trained - chosen [95%] | -1.78 [-3.24, -0.45] (vs forced 12k) | -0.41 [-2.17, +0.95] (vs T0.6) |
| win rows (u_excess > 3.0; lb95 > 0) / kill row (ub95 < 3.0) | not met / met | not met / met |
| trained - frontier | -0.005 (frontier of chosen + default) | undefined: trained (15.68k) is cheaper than every baseline point |
Whether the verdict changes: the chosen frozen point changes (forced 12k -> T0.6); the kill/win verdict does not (kill met, win not met), but it now rests on a different comparison.
Stated plainly: charging the re-sent prefix flips the sign of the difference against the forced-close arms. Trained minus forced 12k is -1.78 [-3.24, -0.45] without the prefix and +3.77 [+1.86, +5.42] with it (forced 8k: -2.60 [-4.37, -1.17] without, +1.48 [-0.27, +2.87] with). Under the registered rule forced close is no longer a candidate, because it is not within the trained policy's token cost on calibration.
Accuracy-tokens view (53 problems x 8 seeds, 19 families, one training seed; analysis.json "accuracy_tokens"): trained 6.4% at 15.68k; default 6.8% at 15.79k; forced 8k 6.1% at 18.18k; forced 12k 7.1% at 24.63k. Trained vs the chosen default: accuracy -0.5 points [-2.3, +0.9], tokens -0.12k [-0.23, -0.02]; wins only for lambda > 4.08 U per ktok. Trained vs forced 8k: accuracy +0.2 points [-1.7, +1.7], tokens -2.50k [-3.00, -2.07], wins for every lambda >= 0 (accuracy not distinguishable); vs forced 12k: accuracy -0.7 [-2.3, +0.7], tokens -8.95k [-9.63, -8.16], wins for lambda > 0.08. Clues: finish rate F_pub trained 0.19, default 0.17, forced 0.95 / 0.94 (inserted close); think-close 0.21 / 0.20 / 1.00 / 1.00; cap hits 0.81 / 0.83 / 0.05 / 0.06; closed-attempt precision 0.30 / 0.35 / 0.06 / 0.07; mean token logprob -0.205 / -0.200 / -0.218 / -0.211; forced share 0.97 (8k) and 0.89 (12k). Sensitivities (u_excess trained - chosen): (seeds 1-4 -1.88 [-5.11, +0.08], seeds 5-8 +1.05 [-1.84, +3.93]); grading by any boxed answer: identical to primary. Realized G1: SE 0.79 U, 2.80 x SE = 2.23 U (limit 4.4; the 3.0 threshold is resolved).

## 2. Grader audit (results/logs/grader_audit.md, grade_change.txt, grader_audit_pack.txt, per_attempt.jsonl)
Rule applied identically to every arm: answer = text after the last </think>, graded whatever the finish reason (capped attempts whose answer is present are no longer rejected); no-answer attempts score 0; boxed answers in unfinished thinking were also parsed as a sensitivity. Grade changes from dropping the finish-reason filter: trained eval 0, default 0, forced 8k 0, forced 12k 0 (capped-with-answer attempts: 9 / 14 / 21 / 27, none correct: the answer region was cut off before a closed boxed answer); calibration: trained +1 (dutch-2024-2__g6 seed 103), all other calibration arms 0; no correct -> wrong. Boxed answers from unclosed thinking: 0 additional correct in every arm. Checker category and detail kept per attempt (per_attempt.jsonl) and per unit (per_unit.jsonl metric checker_failures with details). Hand audit of 55 stratified full responses against the benchmark statements, references and an independent re-parse found no wrong verdict and no specification problem that changes a verdict; limits are written in grader_audit.md. The validated reader remains unavailable.

## 3. Figure
results/figures/acc_tokens.png regenerated from the corrected metrics: four points (trained, default T0.6 = chosen, forced 8,192, forced 12,288) with correct labels and all-token costs; figures.yaml has the corrected reading guide (the 5.7k-token saving claim is gone).

## Failed rows
Rows with rc != 0 from this round: analysis3 (KeyError in my metrics block) and fig3 (yaml module missing); both redone by later jobs and covered by correction rows (failure_map.txt item 10).

## Deviations
- original answer reader only; ledger and grading rule now as registered; accuracy of the trained policy on calibration changed 0.217 -> 0.222 (one capped attempt) without changing the choice; GPU-h 16.27 vs cap 16 unchanged (no GPU work this round). affects_decision: false for the deviations, but the chosen frozen point itself changed (see above).

```exec-report
status: done
gpu_h_used: 16.27
results_dir: experiments/E-0147/results
sanity_test_passed: true
smoke_passed: true
infeasible: false
deviations:
  - {what: "answer reader", registered: "not specified (validated reader implied by E-0144 tooling)", ran: "original reader only; validated reader has no manifest entries for these problems", affects_decision: false}
  - {what: "GPU-h cap", registered: "16", ran: "16.27 measured (earlier rounds; no GPU work in this fix round)", affects_decision: false}
changed_files_outside_experiment: []
summary: "ledger fixed (prefix charged): chosen frozen point is now T0.6 not forced-12k; u_excess -0.41 [-2.17, +0.95] (was -1.78 [-3.24, -0.45]); kill row met, win not met; capped-with-answer grading changes 0 eval grades; sign vs forced-close arms flips to trained better (+3.77 vs forced 12k) when the prefix is charged"
```

~~~brief
**What changed.** With every token charged, including the re-sent prefix of the forced-close arms, the calibration rule no longer picks forced close: the chosen frozen point is the default decoding (temperature 0.6), and the trained policy (6.4% accuracy at 15.7k tokens) is statistically level with it (6.8% at 15.8k tokens).
**What was run.** No new generation. The token ledger, the baseline choice, the paired metrics and the accuracy-tokens comparison were recomputed from the stored attempts; every arm was regraded with one rule (capped attempts with an answer are graded); 55 full responses were audited by hand against the benchmark references; the figure was rebuilt.
**Result.** Trained minus default: accuracy -0.5 points [-2.3, +0.9], tokens -0.12k [-0.23, -0.02], utility difference -0.41 [-2.17, +0.95] against a predicted gain of 3.0 (kill row met, win rows not met; before: -1.78 [-3.24, -0.45] against forced close at 12k). Forced close costs 18.2k (8k) and 24.6k (12k) tokens once the prefix is charged; against them the trained policy is cheaper at similar accuracy, and charging the prefix flips the sign of the difference (forced 12k: -1.78 without, +3.77 with).
**Checks.** Sanity tests and the known-answer test passed through the job command; the finish-reason filter changed 0 evaluation grades (1 calibration grade); the hand audit found no wrong verdict.
**Caveats.** One training seed; accuracy is only about 6-7%; the validated answer reader is unavailable; the forced-close comparison is no longer registered-rule eligible, so the comparison against it is descriptive.
~~~
