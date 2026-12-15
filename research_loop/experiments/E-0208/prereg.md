# Preregistration — Veto-screened stopping and first-survivor voting on stored E-0177 draws

**In plain words:** We replay 111 stored theorems with 32 Qwen3-4B Lean translation draws each. A translation is dropped if a small finite counterexample refutes it. We ask whether waiting for a second matching survivor beats simply submitting the first survivor at the same token cost. We also ask whether voting among 8 survivors beats the first survivor. A hold-out check says whether wrong survivors concentrate in one weaker class. The veto is extension (i). The no-veto stopping rule on syntax-only keys is the no-check arm.

- Type: poc
- Target claims: C-0369, C-0370
- Code change: new   (new witness pass with an end-to-end deadline, plus a replay over stored draws)
- Depends on: none
- Actions: win → C-0369 PROMOTE: run the stopping rule on a fresh theorem family; C-0370 PROMOTE: drop voting after the veto and look for weakened-but-true statements. kill → C-0369 KILL: submit the first survivor and park stopping; C-0370 KILL: keep survivor voting and test the 4x4 universe.
- Retry because: none (C-0356 and C-0364 never ran. C-0355 is not retried; its fixed-8 veto-vs-plain row is excluded from all decision rows.)
- Rival mechanism: C-0369's rival is that the veto alone drives the gain, so first survivor at matched tokens is on or above the stopping rule. This predicts the stopping rule lies on or below the first-survivor frontier. C-0370's rival is that survivors are diffuse, so voting gains 5+ points over first survivor, with different theorems changing.
- Threshold basis: Picks that agree cannot differ in accuracy, so the label-free pick-disagreement rate d between two arms bounds the gap. MDE ≈ 2.80·s_D/√n with s_D ≈ √d from the paired cluster bootstrap over 31 premise-set clusters. d is measured before any grade is read. If d > 0.15 the 5-point rows are declared unreachable and the run reports imprecise. 5 points is about the smallest gain that would make a builder add a wait or a vote.
- Size: 111 theorems in 31 premise-set clusters, 200 random draw orders per theorem (reduces replay noise only, not cluster noise). Expected d is 0.05 to 0.12, so the MDE is about 6 to 9 points on accuracy. Token ratios are nearly deterministic and are decided by the sample.
- Units per arm: 111
- Inputs: E-0177/results/answer_time_classes.json (stored draws and classes); E-0177/results/audit_Y1_theorems.json (10 hand-read wrong-class theorems); E-0177/code/analyze177.py (grading and class keys). Per-draw prompt and completion token counts must be in the E-0177 outputs; if not, the run is infeasible, not falsified.
- Start from: E-0186/code/rate_run.py (witness generator; add a deadline that covers search and both validations, and invalid or timed-out witnesses keep the candidate)
- One-item command: none
- Expected fields: per-theorem per-order picks, charged tokens and survivor counts for each arm; per-candidate witness record with status ∈ {refuted, kept_timeout, kept_invalid}
- Question: After a sound negative screen, does a repeat earn its tokens, and does voting beat the first survivor?

```predictions
- claim: C-0369
  role: win
  metric: tokens_stop_veto
  group: stop_veto
  vs: fixed8_veto_plurality
  relative: true
  direction: below
  threshold: -0.25
  why: "stopping uses at least 25% fewer charged tokens than fixed-8 vetoed plurality"
  p: 0.8
- claim: C-0369
  role: win
  metric: acc_diff_vs_fixed8_ci_low
  group: stop_veto
  direction: above
  threshold: -0.05
  why: "accuracy is non-inferior to fixed-8 vetoed plurality within 5 points (3 points is unreachable at 111 theorems)"
  p: 0.55
- claim: C-0369
  role: win
  metric: acc_diff_vs_first_survivor_matched_ci_low
  group: stop_veto
  direction: above
  threshold: 0.0
  why: "the stopping rule lies above the first-survivor frontier at matched mean tokens"
  p: 0.25
- claim: C-0369
  role: kill
  metric: acc_diff_vs_first_survivor_matched_ci_high
  group: stop_veto
  direction: below
  threshold: 0.05
  why: "a gain of 5 points over first survivor is excluded, so a repeat does not earn its tokens"
  p: 0.3
- claim: C-0370
  role: win
  metric: acc_diff_vote8_vs_first_ci_high
  group: vote8_veto
  direction: below
  threshold: 0.05
  why: "survivor voting does not beat the first survivor by 5 points"
  p: 0.45
- claim: C-0370
  role: win
  metric: tokens_first_survivor
  group: first_survivor
  vs: fixed8_veto_plurality
  relative: true
  direction: below
  threshold: -0.5
  why: "submitting the first survivor uses at most half the charged tokens"
  p: 0.7
- claim: C-0370
  role: kill
  metric: acc_diff_vote8_vs_first_ci_low
  group: vote8_veto
  direction: above
  threshold: 0.03
  why: "voting clearly pays, so survivors are diffuse"
  p: 0.25
```

## Hypotheses under test & predictions
| Hypothesis | If true | If false |
|---|---|---|
| C-0369 stopping above first-survivor frontier | repeat-2 picks the faithful class more often than first survivor at equal tokens | on or below the frontier |
| C-0370 survivors concentrate | voting gain < 5 points, matches model prediction on held-out clusters | gain ≥ 3 points, diffuse wrong survivors |

## Design
- Manipulated: stopping rule (repeat-2 cap 8, first survivor with caps 1..8, fixed-8 vetoed plurality, plain plurality k=1..32, repeat-2 without veto on syntax-only keys).
- Controlled: same shared-prefix draw orders; same tie rule (earliest exact member of the winning class); no-submission is its own outcome; tokens charged through the actual stop including refuted draws; checker CPU time reported separately.
- Strongest simple baseline: capped first survivor under the same veto, plus matched-token mixtures of the plain plurality frontier.
- Data: stored E-0177 draws, 0 GPU-hours, no new model calls.
- Known-answer test: (a) a single-class stream stops at draw 2 with tokens = 2 × mean draw tokens exactly; (b) at least 8 of the 10 hand-read premise-unlinked wrong classes in audit_Y1_theorems.json are refuted by the witness pass; (c) smoke test of valid, invalid and timed-out witness outcomes on 2 theorems before the full pass.
- Order of work: freeze witnesses and picks (hash) before grades are joined. Grades are then joined, and decision-changing picks are audited blind to arm, with unresolved grades bounded.

## Metrics
- Primary: the rows above. Secondary: survival rate per draw, stopping-time distribution, model-predicted vs observed voting gain on held-out clusters (fit on half the clusters), implication direction on changed picks.

## Decision rule
| Outcome | Interpretation | Status change | Next |
|---|---|---|---|
| all C-0369 win rows met | stopping earns its tokens after the veto | C-0369 PROMOTE | fresh-family test |
| C-0369 kill row met | repeat does not earn tokens | C-0369 KILL | submit first survivor |
| CI wider than the margin or d > 0.15 | imprecise | HOLD | redesign size |
| witness pass invalid or draw tokens missing | infeasible | none | repair inputs |
| C-0370 win rows met | voting adds little; first survivor suffices | PROMOTE | weakening audit |
| C-0370 kill row met | survivors diffuse; voting pays | KILL | keep voting; test 4x4 |

## Budget
- Max GPU-hours: 0. Max wall-clock: about 4 CPU-hours.

## Pseudocode
```
witness[c] = frozen_search(c, seed=hash(c), deadline=5s incl. both validations)
for theorem, order in orders(200): run each arm over the draw prefix; record pick, tokens
hash(witness, picks) -> join grades -> cluster bootstrap over 31 clusters
```
