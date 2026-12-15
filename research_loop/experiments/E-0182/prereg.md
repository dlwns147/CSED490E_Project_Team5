# Preregistration — Countermodel veto versus first survivor on stored E-0177 draws

**In plain words.** The small model often repeats one wrong Lean translation of a true theorem. We replay the stored 8-draw ballots of 111 theorems. We drop draws that a candidate-only finite-model check shows to be false, and then compare plurality voting over the survivors against taking the first survivor. This tells us whether voting still pays after the veto. It uses no new model tokens.

- Type: poc
- Target claims: C-0326, C-0301
- Code change: small
- Depends on: none
- Actions: win → advance vetoed plurality into the formal-track pipeline and run the premise-conditioned witness comparison (prereg 2) only if unresolved witnesses could flip selections; kill → if first-survivor matches or beats voting, adopt first-survivor and drop voting; if the veto gain over plain voting is absent, park C-0326 and treat repeated wrong meanings as true-but-unfaithful.
- Retry because: the earlier E-0177 runs ended imprecise (cross-fitted Y 0.404 [0.275, 0.550] exact keys) and never tested a veto; the new contrast is the first-survivor rival with candidate-only witnesses on all 111 theorems.
- Rival mechanism: the survivors-are-true-strengthenings account predicts the leading wrong class is not refuted, so V(8) is unchanged by the veto; the first-survivor rule predicts voting adds nothing after the veto, so vetoed plurality minus first-survivor is at most 0.
- Threshold basis: the adoption margin is +0.05 in V(8), about the smallest difference a pipeline builder would act on. Noise is estimated from paired fit-cluster differences with MDE = 2.80·s_D/√n; the guess is s_D 0.15–0.25 per theorem, i.e. MDE about 0.04–0.07 on 111 theorems (about 0.08–0.13 on 29 clusters). If the computed MDE exceeds 0.05, the outcome is recorded as imprecise.
- Size: 111 evaluation theorems (29 premise-set clusters) times 8 ordered draws from the 32 stored. The paired difference is nonzero only where the veto fires; the 12 fit theorems size s_D before locking.
- Inputs: experiment/results/answer_time_classes.json; experiment/results/answer_time_classes_fit.json; experiment/results/per_theorem.json; experiment/results/per_unit.jsonl; experiment/results/audit_Y1_theorems.json; experiment/results/processed_fit_stored.json; experiment/code/fp/dsl.py; experiment/code/fp/process.py; experiment/code/sigclass.py
- Start from: experiment/code/sigclass.py and experiment/code/analyze177.py; add a candidate-only witness veto and the first-survivor policy.
- One-item command: python experiment/code/sigclass.py --help (the exact one-theorem flags are read from the script at run time).
- Expected fields: per theorem and policy: selected class, faithful flag, refuted flag, unresolved flag, tokens charged.
- Question (one sentence): After removing draws that a candidate-only countermodel refutes, does plurality over the survivors select the faithful translation more often than the first survivor and than plain plurality?

```predictions
- claim: C-0326
  role: win
  metric: v8_faithful_selection
  group: vetoed_plurality
  vs: first_survivor
  direction: above
  threshold: 0.05
  why: "voting adds at least 5 points of faithful selection after the same veto at matched model tokens"
  p: 0.3
- claim: C-0326
  role: win
  metric: v8_faithful_selection
  group: vetoed_plurality
  vs: plain_plurality
  direction: above
  threshold: 0.05
  why: "the veto lifts faithful selection over plain voting on all 111 theorems"
  p: 0.45
- claim: C-0326
  role: kill
  metric: v8_faithful_selection
  group: vetoed_plurality
  vs: plain_plurality
  direction: below
  threshold: 0.03
  why: "the veto gain is under 3 points, so repeated wrong meanings are not removed by refutation"
  p: 0.3
```

## Hypotheses under test & predictions
| Hypothesis | If true | If false |
|---|---|---|
| C-0326 repeated wrong meanings are false and refutable | vetoed V(8) clearly above plain V(8); most leading wrong classes refuted | vetoed V(8) equals plain V(8); survivors are true-but-unfaithful |
| Voting adds after the veto | vetoed plurality above first-survivor by 0.05 or more | first-survivor matches or beats plurality |

## Design
- Manipulated variable: selection policy (plain plurality, vetoed plurality, fixed-eight first survivor, early-stop first survivor).
- Controlled variables: the same ordered 8-draw lists per theorem, the same guard, the same veto.
- Strongest simple baseline: first survivor under the same veto, and plain plurality; matched-token mixtures reported.
- Model / data: stored Qwen3-4B draws, E-0177, no generation.
- Seeds / independent items: 111 theorems in 29 clusters; fixed ordered lists, not new seeds.
- Known-answer / sanity test: no faithful-graded class and none of the 12 fit reference statements is refuted; a planted false statement is refuted.

## Metrics
- Primary: paired V(8) differences on all 111 theorems, with cluster bootstrap.
- Secondary: refuted share of the leading wrong class on wrong-winning theorems; coverage(8); tie counts; unresolved-witness count; tokens charged (early-stop arm stops at the first survivor).

## Decision rule
| Outcome | Interpretation | Claim status change | Next stage |
|---|---|---|---|
| Both win rows met, kill not met | veto and voting both help | promote C-0326 | A, then integrate |
| Veto above plain, voting not above first survivor | the veto is the gain | C-0326 supported narrowly | A |
| Veto gain below 0.03 (kill met) | survivors are true-but-unfaithful | C-0326 refuted | P: other signals |
| CI wider than the margin | imprecise, not falsified | unchanged | prereg 2 if unresolved witnesses could flip selections |

## Budget
- Max GPU-hours: 0
- Max wall-clock: 1 CPU-hour

## Pseudocode
```
step0: verify archive; rebuild witnesses from candidate statements; adjudicate labels offline
for theorem in 111: for policy in 4: select over the same 8 ordered draws after veto
report paired V(8) differences with premise-set-cluster bootstrap
```
