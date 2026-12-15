# Preregistration — Strength-order selector versus proof-filtered plurality

**In plain words:** A model writes many formal versions of an English theorem, and Lean-checked search proves some of them. We test whether preferring the logically stronger proved versions picks the intended meaning more often than a plain vote among the same proved versions.

- Type: poc
- Target claims: C-0302
- Code change: new
- Depends on: none
- Actions: win → run a confirm-tier test on new theorems with the stronger published selector as an added baseline; kill → keep proof-filtered plurality and stop work on strength ordering
- Retry because: none
- Rival mechanism: wrong readings are mostly incomparable with the faithful one, or are true generalizations. The order then changes no pick (difference near 0) or prefers unfaithful classes (difference below 0).
- Threshold basis: 0.10 means one more theorem in ten gets the intended statement, taken as the smallest gain worth the Lean comparison work (a judgement). With an assumed s_D of 0.45 and n = 80 the MDE is about 0.14, so smaller gains will be imprecise.
- Size: 80 evaluation theorems (independent units) plus 12 calibration theorems excluded from evaluation; 32 draws per theorem. Run the evaluation only if (a) at least 92 theorems pass admission, and (b) 2.80·s_D/√80 from calibration is no larger than the calibration headroom h. h is the share of theorems where the control picks an unfaithful class while a faithful proved class exists that the order could select. Otherwise report infeasible (a) or underpowered (b), with no verdict. If calibration shows s_D = 0, treat it as underpowered.
- Inputs: `~/SJ/POSTECH/nlp_side_ro/side/bipartite_matching/`, `host/rloop/context/teammate_formal_pipeline.md`
- Start from: copy the teammate's guard, bounded search, certificate check and Lean export (commit d5cb40a) into the experiment folder and cite them; never edit the source. Class assignment and the strength order are new code. The proposer could not list this directory, so check readability first.
- One-item command: none
- Expected fields: none
- Question (one sentence): Does component-wise strength ordering add faithful selections beyond proof filtering?

## Machine-readable predictions
```predictions
- claim: C-0302
  role: win
  metric: faithful_selection_rate
  group: strength_order
  vs: proved_plurality
  direction: above
  threshold: 0.10
  why: "The order adds a decision-relevant number of faithful picks."
  p: 0.12
- claim: C-0302
  role: win
  metric: paired_diff_ci_low
  group: strength_order
  direction: above
  threshold: 0.0
  why: "The gain is resolved across theorems."
  p: 0.12
- claim: C-0302
  role: kill
  metric: paired_diff_ci_high
  group: strength_order
  direction: below
  threshold: 0.10
  why: "A useful gain is excluded."
  p: 0.6
```

## Hypotheses under test & predictions
| Hypothesis | If true | If false |
|---|---|---|
| C-0302 | rescues exceed harms by at least 0.10 of theorems | few picks change, or harms offset rescues |

## Design
- Manipulated variable: the selection rule.
- Controlled variables: identical candidate pool, class assignments, proof results and proof budget. Ties go to the earliest draw in both arms. A theorem with no proved candidate scores 0 in both.
- Strongest simple baseline: proof-filtered plurality. Also report unfiltered plurality, the first attempt, and, if it can be reproduced, the symbolic plus back-translation selector of arXiv:2410.20936 with its tokens charged. A missing row is stated as a gap, and no frontier win is claimed without it.
- Model / data: Qwen3-4B (HF weights; the teammate used a quantized build), T 0.6, top-p 0.95, top-k 20, 2048 output tokens. Theorems: teammate lemmas plus new matching-domain statements. References are written and audited before generation.
- Classes: small-instance truth tables separate candidates. Equal signatures merge only with Lean equivalence; otherwise they stay unresolved and separate.
- Faithfulness: offline audit against the English and the reference, blind to which arm picked the class. Audit all disagreements and 10 sampled agreements. Report results with unresolved labels counted both ways; if the verdict flips, report imprecise.
- Seeds / independent items: see Size.
- Known-answer / sanity test: on planted triples (faithful, stronger hypotheses, weaker conclusion) the order must keep only the faithful one; two incomparable statements must both survive.

## Metrics
- Primary: paired difference in faithful-selection rate, theorem bootstrap, 10,000 resamples.
- Secondary: rescues, harms, h, unresolved comparisons, input and output tokens per theorem, CPU time for search and Lean, finish reasons, truncation, failure kinds.

## Decision rule
| Outcome | Interpretation | Claim status change | Next stage |
|---|---|---|---|
| both win rows met | promising selector | none (pilot) | P: confirm design |
| kill row met | useful gain excluded | refuted only if the audit passes | A |
| neither | imprecise | none | A |
| admission or power gate fails | infeasible or underpowered | none | D |

## Budget
- Max GPU-hours: 3
- Max wall-clock: 36 h

## Pseudocode
```
admit theorems (reference audited and proved by bounded search); stop if < 92
sample 32 per theorem; guard; search; Lean audit
classify; certify component implications; apply both selectors
calibration 12 -> s_D, h -> gate
evaluate 80; audit labels; bootstrap
```
