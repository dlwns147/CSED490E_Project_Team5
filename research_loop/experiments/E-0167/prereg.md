# Preregistration — premise-witness priority versus first countermodel survivor

**In plain words**: A model writes several formal versions of an English graph theorem. We discard versions refuted by a tiny example, then test whether preferring versions in which every assumption matters picks the intended theorem more often than taking the first remaining one.

- Type: poc
- Target claims: C-0306
- Code change: new
- Depends on: none
- Actions: win → preregister a confirmation on new theorem families with gpt-oss one-shot baselines; kill → use the countermodel veto alone and drop premise-witness ranking
- Retry because: none
- Rival mechanism: countermodel rejection captures all the gain; premise witnesses then change no outcomes, or lose faithful candidates with redundant premises as often as they rescue.
- Threshold basis: the method costs no model tokens, so a 0.05 gain in submission rate is taken as the smallest worth keeping; the run must detect 0.10, and the interval decides.
- Size: 12 development and 36 held-out theorems (unit = theorem, pairwise non-isomorphic), 16 samples each. Noise is unknown; it is estimated on development theorems before any held-out generation.
- Inputs: `~/SJ/POSTECH/nlp_side_ro/side/bipartite_matching/scripts/statement_lang.py`, `~/SJ/POSTECH/nlp_side_ro/side/bipartite_matching/scripts/matching_search.py`, `~/SJ/POSTECH/nlp_side_ro/side/bipartite_matching/scripts/statement_pipeline.py`, `~/SJ/POSTECH/nlp_side_ro/side/bipartite_matching/scripts/proof_plan.py`, `~/SJ/POSTECH/nlp_side_ro/side/bipartite_matching/scripts/lean_export.py`, `~/SJ/POSTECH/nlp_side_ro/side/bipartite_matching/proofs/tasks.json`, `~/SJ/POSTECH/nlp_side_ro/side/bipartite_matching/experiments/konig_preservation_replication_v1/evidence`
- Start from: copy the teammate's scripts (commit d5cb40a), cite them, never edit the source; add a finite evaluator, a generic reference-isomorphism audit and generic compilation.
- One-item command: none
- Expected fields: per theorem and prefix: both submissions, faithful, lean_ok, input and output tokens, finish reason, truncation
- Question (one sentence): Does premise-witness priority beat first-survivor selection on identical samples?

## Machine-readable predictions
```predictions
- claim: C-0306
  role: win
  metric: success_gain_ci_low
  group: premise_priority
  direction: above
  threshold: 0.0
  why: "The paired gain over first-survivor selection is positive."
  p: 0.12
- claim: C-0306
  role: win
  metric: success_gain
  group: premise_priority
  direction: above
  threshold: 0.05
  why: "The gain is large enough to keep the ranking step."
  p: 0.2
- claim: C-0306
  role: kill
  metric: success_gain_ci_high
  group: premise_priority
  direction: below
  threshold: 0.05
  why: "A worthwhile gain is excluded."
  p: 0.4
```

## Hypotheses under test & predictions
| Hypothesis | If true | If false |
|---|---|---|
| C-0306 | rescues exceed regressions | no changed outcomes, or regressions offset rescues |

## Design
- Manipulated variable: selection rule (first survivor versus premise-witness priority with the same fallback). If nothing survives, both submit nothing.
- Veto: a witnessed countermodel only; exhaustive at 2+2 vertices plus 200,000 seeded assignments at 3+3.
- Controlled: Qwen3-4B thinking mode (8,192 output cap, temperature 0.6, top_p 0.95), same ordered samples, prompt gives the symbol names used in the English. Prefix length 8 is primary; 1, 4 and 16 are secondary.
- Strongest simple baseline: first survivor. Also plot one-shot, first structure-valid sample and matched-cost mixtures on faithful Lean-verified rate versus total tokens.
- Theorems: written and frozen before generation; each reference must pass search and Lean. Labels stay offline. Audit every policy disagreement against the English and the reference.
- Gate: on development theorems compute s_D (floor: sqrt(max(changed-submission rate, 1/12))). Run held-out only if 2.80·s_D/√36 ≤ 0.10. Otherwise report infeasible at this size.
- Sanity test: a planted false statement is vetoed; every reference survives; a planted pair differing only in premise witnesses switches the selection. Archived Kőnig candidates are fixtures only.
- Secondary: capped stop at the first fully witnessed survivor versus buying all 8, with the same fallback.
- Known gap: no larger-model one-shot arm.

## Metrics
- Primary: paired difference in faithful and Lean-accepted submission rate, theorem-clustered bootstrap.
- Secondary: tokens, truncation, failure kinds, CPU search and Lean time.

## Decision rule
| Outcome | Interpretation | Claim status | Next |
|---|---|---|---|
| win rows met | priority helps in this pilot | unchanged (pilot) | confirmation |
| kill row met | no worthwhile gain | per engine | veto only |
| gate fails | infeasible at this size | unchanged | report required n |
| otherwise | imprecise | unchanged | hold |

## Budget
- Max GPU-hours: 2
- Max wall-clock: 12 h (Lean on Slurm CPU)

## Pseudocode
```
write and freeze 48 theorems; verify references
dev: sample 16 each; veto; select both ways; compute s_D
if gate passes: repeat on 36 held-out; audit; bootstrap
```
