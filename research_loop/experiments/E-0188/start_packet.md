# Start packet — E-0188 (engine-written; read this first)

Open a file only for what you need next (grep, or Read with offset / limit at the lines below); do not read whole logs (tail / grep them).

## Prereg, operative lines

- Type: diagnostic
- Target claims: C-0315
- Code change: small
- Depends on: none
- Actions: win → if the best-case upper interval end for repair minus fresh stays below +0.07, kill C-0315 and drop countermodel feedback for this family; kill → if the bound cannot exclude +0.07 even after Lean on all discordant submissions, keep C-0315 open and request a replicate on a second wording panel.
- Retry because: the audit of E-0172 listed two repairable blockers: missing Lean outcomes for unresolved discordant submissions (for example theorem P038, wording A, replicate 3, where the fresh submission has `lean_ok: null`) and prediction figures that show superseded values and a reversed direction for the win row. Both are fixed from stored traces, with no change of method.
- Rival mechanism: hidden repair gains. If the finite-model grader wrongly marks repair's submissions unfaithful (20 are already unresolved), the true gain is higher than −0.040, possibly above +0.07. The registered claim predicts the opposite sign: anchoring on the previous misreading makes repair worse, so relabelling cannot lift the best-case upper bound to +0.07.
- Threshold basis: gain is the mean over 128 theorems of repair minus fresh success. Each of the 1,024 units (128 theorems × 2 wordings × 4 replicates) moves the mean by at most 2/1024 = 0.002 when its labels flip from fresh-only to repair-only success. Reaching +0.07 from the best-case upper end of +0.003 needs at least 34 additional favourable flips, so any missing-Lean count of 33 or fewer is already decided by arithmetic. The +0.07 margin is the E-0172 registered smallest gain worth a feedback turn.
- Size: 81 of 1,024 units have different submissions in the two arms (78 distinct submissions); 20 are unresolved by the earlier audit. The unit of analysis stays the theorem (128), with the stored paired SD of 0.088, and the MDE at 128 theorems is about 0.022.
- Start from: `E-0172/code/audit172.py` (stop returning zero when the proof cache lacks a result; call `fl_prove` instead) and `an172.py` (propagate bounds). Figures regenerate from `eval_an_locked/summary.json`.
- One-item command: none (run the audit on theorem P038, wording A, replicate 3 first and check that `lean_ok` becomes non-null).
- Expected fields: per discordant submission `{unit, arm, statement, lean_ok, lean_seconds, label_source, label}`; per bound `{gain, ci_low, ci_high}` for sound-only, unresolved-as-faithful, repair-best-case, repair-worst-case.
```predictions
- claim: C-0315
  metric: gain_ci_high_repair_best_case
  group: repair
  direction: below
  threshold: 0.07
  why: "Even with every unresolved or missing label counted in repair's favour, a worthwhile +0.07 gain is excluded."
  p: 0.85
- claim: C-0315
  metric: n_missing_lean_outcomes_after_run
  group: repair
  direction: below
  threshold: 0.5
  why: "Every discordant submission without a result gets a Lean result or is explicitly carried as unresolved."
  p: 0.9
```
