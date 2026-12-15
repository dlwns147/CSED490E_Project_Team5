# Preregistration — one instance question versus direct comparison

**In plain words**: When two formal versions of a theorem disagree on a small concrete graph, we ask the model one question about that graph using only the English theorem. We test whether this picks the intended version better than asking it to compare the two versions directly.

- Type: poc
- Target claims: C-0305
- Code change: new
- Depends on: none
- Actions: win → preregister a confirmation on new theorem families and add it to the selector; kill → drop instance questions and spend those tokens on translation or direct comparison
- Retry because: none
- Rival mechanism: the model's misreading of the English is the same when answering as when translating; the question then gains nothing over direct comparison on the same pairs, or switches toward the same wrong candidate.
- Threshold basis: a 0.05 absolute gain is the smallest taken to justify the extra enumeration step; the run must detect 0.10.
- Size: 12 development and 36 held-out theorems (unit = theorem), 8 translations each. Theorems with no eligible pair stay in the denominator with difference 0.
- Inputs: `~/SJ/POSTECH/nlp_side_ro/side/bipartite_matching/scripts/statement_lang.py`, `~/SJ/POSTECH/nlp_side_ro/side/bipartite_matching/scripts/matching_search.py`, `~/SJ/POSTECH/nlp_side_ro/side/bipartite_matching/scripts/statement_pipeline.py`, `~/SJ/POSTECH/nlp_side_ro/side/bipartite_matching/scripts/proof_plan.py`, `~/SJ/POSTECH/nlp_side_ro/side/bipartite_matching/scripts/lean_export.py`, `~/SJ/POSTECH/nlp_side_ro/side/bipartite_matching/proofs/tasks.json`
- Start from: copy the teammate's scripts (commit d5cb40a) and cite them; add the evaluator, generic audit, generic compilation and the two query prompts.
- One-item command: none
- Expected fields: per theorem: default, challenger, component, assignment, answer, both submissions, faithful, lean_ok, tokens, finish reason
- Question (one sentence): Does a localized question beat direct comparison at the same token allowance?

## Machine-readable predictions
```predictions
- claim: C-0305
  role: win
  metric: success_gain_ci_low
  group: instance_question
  direction: above
  threshold: 0.0
  why: "The question policy beats direct comparison."
  p: 0.08
- claim: C-0305
  role: win
  metric: success_gain
  group: instance_question
  direction: above
  threshold: 0.05
  why: "The gain is large enough to use."
  p: 0.18
- claim: C-0305
  role: kill
  metric: success_gain_ci_high
  group: instance_question
  direction: below
  threshold: 0.05
  why: "A worthwhile gain is excluded."
  p: 0.35
```

## Hypotheses under test & predictions
| Hypothesis | If true | If false |
|---|---|---|
| C-0305 | more net rescues than direct comparison | no net advantage, or triggers too rare |

## Design
- Model of the gain: D = e·[(rescues − regressions) of the question − (rescues − regressions) of direct comparison], where e is the fraction of theorems with an eligible pair; so |D| is bounded by e times the difference in switch outcomes.
- Default: first countermodel survivor. Challenger: first later survivor whose premise conjunction or conclusion differs from the default on a concrete assignment (2+2 exhaustive, 3+3 sampled).
- Question arm: English theorem, assignment and "do the assumptions hold?" or "does the conclusion hold?"; candidates hidden. Switch only if the answer uniquely supports the challenger.
- Rival arm (strongest simple baseline): English plus both candidates, pick one; same model, same maximum tokens, order randomized; actual tokens charged.
- Keep the default on no pair, unsupported binding or ambiguous answer.
- Also plot: default alone, and one more translation bought with the query tokens, with matched-cost mixtures.
- Controlled: Qwen3-4B, fixed sampling settings and prefix; labels offline.
- Gate: e ≥ 0.10 on development theorems (otherwise D cannot reach 0.10), and 2.80·s_D/√36 ≤ 0.10, with s_D floored at sqrt(max(changed-submission rate, 1/12)). Otherwise stop and report infeasible.
- Sanity test: a scripted correct oracle switches a planted wrong default; an abstaining oracle never switches.
- Known gap: no larger-model one-shot arm.

## Metrics
- Primary: paired difference in faithful and Lean-accepted submission rate, theorem-clustered bootstrap.
- Secondary: e, rescues, regressions, tokens, truncation, answer correctness against the reference.

## Decision rule
| Outcome | Interpretation | Claim status | Next |
|---|---|---|---|
| win rows met | localized question helps in this pilot | unchanged (pilot) | confirmation |
| kill row met | no worthwhile gain | per engine | drop |
| gate fails | triggers too rare or size too small | unchanged | report e and required n |
| otherwise | imprecise | unchanged | hold |

## Budget
- Max GPU-hours: 2
- Max wall-clock: 12 h

## Pseudocode
```
write and freeze 48 theorems; verify references
dev: sample 8; veto; find pairs; run both query arms; gate
if gate passes: held-out; audit disagreements; bootstrap
```
