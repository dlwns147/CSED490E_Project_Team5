# Preregistration — Close E-0172's audit gaps: bound the repair-minus-fresh gain with Lean outcomes for discordant submissions

**In plain words.** E-0172 compared one countermodel-guided repair turn with one fresh draw after a vetoed translation and found repair worse (−4.0 points). Its audit blocked a verdict because some submissions that differ between the two arms never had a Lean result recorded. This analysis-only repair runs a bounded Lean check on those submissions, bounds what is still unresolved, and recomputes the gain. It decides whether C-0315 is killed on solid ground or stays open. No new generation is needed.

- Type: diagnostic
- Target claims: C-0315
- Code change: small
- Depends on: none
- Actions: win → if the best-case upper interval end for repair minus fresh stays below +0.07, kill C-0315 and drop countermodel feedback for this family; kill → if the bound cannot exclude +0.07 even after Lean on all discordant submissions, keep C-0315 open and request a replicate on a second wording panel.
- Retry because: the audit of E-0172 listed two repairable blockers: missing Lean outcomes for unresolved discordant submissions (for example theorem P038, wording A, replicate 3, where the fresh submission has `lean_ok: null`) and prediction figures that show superseded values and a reversed direction for the win row. Both are fixed from stored traces, with no change of method.
- Rival mechanism: hidden repair gains. If the finite-model grader wrongly marks repair's submissions unfaithful (20 are already unresolved), the true gain is higher than −0.040, possibly above +0.07. The registered claim predicts the opposite sign: anchoring on the previous misreading makes repair worse, so relabelling cannot lift the best-case upper bound to +0.07.
- Threshold basis: gain is the mean over 128 theorems of repair minus fresh success. Each of the 1,024 units (128 theorems × 2 wordings × 4 replicates) moves the mean by at most 2/1024 = 0.002 when its labels flip from fresh-only to repair-only success. Reaching +0.07 from the best-case upper end of +0.003 needs at least 34 additional favourable flips, so any missing-Lean count of 33 or fewer is already decided by arithmetic. The +0.07 margin is the E-0172 registered smallest gain worth a feedback turn.
- Size: 81 of 1,024 units have different submissions in the two arms (78 distinct submissions); 20 are unresolved by the earlier audit. The unit of analysis stays the theorem (128), with the stored paired SD of 0.088, and the MDE at 128 theorems is about 0.022.
- Inputs (all verified to exist now): `~/SJ/POSTECH/nlp/host/rloop/experiments/E-0172/results/eval_an_locked/{candidates.jsonl, per_unit.jsonl, lean_cache.json, summary.json}`, `.../results/audit_summary.json`, `.../results/reach.json`, `.../code/{an172.py, audit172.py, fix172.py, fl_prove.py, wit.py, grading.py}`, `.../code/teammate_d5cb40a/` (Lean glue, read-only copy), `.../inputs/manifest.json`.
- Start from: `E-0172/code/audit172.py` (stop returning zero when the proof cache lacks a result; call `fl_prove` instead) and `an172.py` (propagate bounds). Figures regenerate from `eval_an_locked/summary.json`.
- One-item command: none (run the audit on theorem P038, wording A, replicate 3 first and check that `lean_ok` becomes non-null).
- Expected fields: per discordant submission `{unit, arm, statement, lean_ok, lean_seconds, label_source, label}`; per bound `{gain, ci_low, ci_high}` for sound-only, unresolved-as-faithful, repair-best-case, repair-worst-case.
- Question (one sentence): After running Lean on every discordant submission that lacks a result and bounding the rest, does the upper end of the repair-minus-fresh interval stay below +0.07?

## Machine-readable predictions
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

## Hypotheses under test & predictions
| Hypothesis | Predicted outcome if true | Predicted outcome if false |
|---|---|---|
| C-0315 (repair beats a fresh draw by at least 0.07) | best-case upper interval end at least 0.07 | best-case upper end below 0.07; the gain stays negative |

## Design
- Manipulated variable: how missing and unresolved labels are counted (sound-only, unresolved as faithful, repair best case, repair worst case).
- Controlled variables: stored traces and the locked cap of 10,379 tokens; the 128-theorem paired cluster bootstrap; the grader.
- Strongest simple baseline: the fresh-draw arm at the same cap (0.345 success at 8,090 mean tokens versus repair 0.305 at 8,239).
- Model / data: stored candidates only; Lean checks on cpu.
- Seeds / independent items: 128 theorems; 81 discordant units.
- Known-answer / sanity test: the planted-0.07-gain test of `sanity172.py` must still recover its planted gain after the code change; the recomputed sound-only gain must equal −0.039 (tolerance 0.001) when the missing outcomes are set to the old cache values.

## Metrics
- Primary: repair-minus-fresh gain and its 95% interval under the four labelings; number of discordant submissions still unresolved after Lean.
- Secondary: matched-cost frontier gain with the same bounds; regenerated prediction figures with the win row above +7 points.

## Decision rule (outcome → next action)
| Outcome | Interpretation | Claim status change | Next stage |
|---|---|---|---|
| Best-case upper end below 0.07 | A feedback turn cannot be shown worthwhile; repair is no better than a fresh draw | C-0315 to refuted (after the audit endorses) | drop countermodel feedback; use the tokens on resampling |
| Best-case upper end at least 0.07 | Label uncertainty could hide a worthwhile gain | stays hypothesized | exact Lean on all 81 discordant units, then a replicate |
| Lean errors on more than 10 submissions | The bounded check was too small | no change | one retry with a larger budget |

## Budget
- Max GPU-hours: 0
- Max wall-clock: 1 h (at most 2 CPU-h)

## Pseudocode
```
for unit in discordant_units:
    for arm in (fresh, repair):
        if lean_ok is null: lean_ok = fl_prove(statement, budget)
        label = sound_label or UNRESOLVED
compute gain, cluster bootstrap CI under: sound-only, unresolved-as-faithful, repair-best, repair-worst
regenerate figures from locked metrics; win row direction above 0.07
```
