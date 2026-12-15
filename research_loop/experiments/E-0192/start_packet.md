# Start packet — E-0192 (engine-written; read this first)

Open a file only for what you need next (grep, or Read with offset / limit at the lines below); do not read whole logs (tail / grep them).

## Prereg, operative lines

- Type: discriminative
- Target claims: C-0346
- Code change: new
- Depends on: none
- Actions: win → retire marginal-only restart forecasts for this pool; kill → discard the shared-difficulty account and review whether the matched-cost result warrants revisiting the graveyard conditions.
- Retry because: none. This estimates an archived recovery contrast without re-opening the parked online policy.
- Rival mechanism: Independent attempt hazards after problem-family adjustment predict no additional loss of accepted recovery among first-attempt misses.
- Threshold basis: Three percentage points is the PI’s smallest worthwhile restart gain. Zero incremental recovery suppression separates the shared-difficulty model from the independence rival.
- Size: 140 development and 140 held-out problems, one archived seed pair per problem. Before held-out scoring, bootstrap development problems for the paired spread of each primary contrast and report MDE ≈ 2.80·s_D/√140. If the predicted separation or three-point effect is below the corresponding MDE, limit inference to justified upper bounds and leave unresolved comparisons imprecise.
- Inputs: E-0163/results/raw_merged, E-0163/results/manifest.json, E-0163/results/per_unit.jsonl, E-0163/results/summary.json, E-0163/results/dry_replay.json, E-0163/code/e0163.py, E-0163/code/analyze.py
- Start from: none.
- One-item command: none.
- Expected fields: Problem and split, attempt completion times or censoring, finish and grader states, phase and provenance, both leg charges, predicted and observed recovery, and matched baseline.
```predictions
- claim: C-0346
  role: win
  metric: suppression_lcb_pp
  group: restart
  direction: above
  threshold: 0
  why: "Recovery among misses is below the independence forecast."
  p: 0.45
- claim: C-0346
  role: win
  metric: forecast_skill_lcb
  group: restart
  direction: above
  threshold: 0
  why: "Shared difficulty improves held-out recovery forecasts under the Brier loss."
  p: 0.35
- claim: C-0346
  role: win
  metric: matched_acceptance_gain_ucb_pp
  group: restart
  direction: below
  threshold: 3
  why: "The archival contrast excludes the PI's target."
  p: 0.55
- claim: C-0346
  role: kill
  metric: matched_acceptance_gain_lcb_pp
  group: restart
  direction: above
  threshold: 3
  why: "The archival contrast exceeds the claimed limit."
  p: 0.10
- claim: C-0346
  role: kill
  metric: suppression_ucb_pp
  group: restart
  direction: below
  threshold: 0
  why: "Recovery moves opposite to the shared-difficulty prediction."
  p: 0.10
```
