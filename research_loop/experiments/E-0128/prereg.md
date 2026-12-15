# Preregistration — OWNADJ: blind adjudication of the strict judge on our own completed proofs (E-NEW-D; id assigned by the queue)

- Type: diagnostic (pilot tier; instrument check; no policy is compared)
- Part: P, standard no-check setting. The judge and the labeller are offline measurement instruments and are never part of a method.
- Target claims: C-0217 (judge self-preference on own proofs), C-0111 (own-generator complement to the length test), C-0110 (grading artifacts, parked)
- Code change: small (new script `code/ownadj.py` with subcommands `dump` and `score`; no judge call)
- Depends on: E-0127 (done) — the corpus false-accept rate f and false-reject rate g it measures set the predicted PPV. If E-0127 yields no usable f and g, the run uses the fixed fallback f = 0.12, g = 0.15 and says so.
- Inputs:
  - `host/rloop/experiments/E-0114/results/bank.jsonl` (180 rows; fields `cat`, `T`, `final`, `finish`; the 73 rows with `cat` = COMPLETED hold the proof text; exists).
  - `host/rloop/experiments/E-0114/results/judge.jsonl` (73 stored strict-judge readings with `pid`, `j`, `verdict`, `score`; exists).
  - `host/rloop/experiments/E-0114/results/sanity_set.json` (40 human-labelled OPC proofs; exists) and `sanity.json` (the judge's rows on them; exists).
  - `host/rloop/experiments/E-0127/results/metrics.json` (built by the dependency).
  - The nlp_data OPC files were not listable from this session; this design does not read them directly.
- Start from: none for labelling; `E-0114/code/pscreen.py` (`strict` prompt text) supplies the rubric wording.
- One-item command: `python host/rloop/experiments/E-NEW-D/code/ownadj.py dump --n 1 --out /tmp/oa1` (writes one blinded proof file and a separate key file; no GPU needed).
- Expected fields: blinded item `item_id`, `problem`, `proof_text`; key file `item_id`, `pid`, `j`, `judge_verdict`, `judge_score`, `n_chars`, `z_log_len` (within-problem).
- Question (one sentence): Is the strict judge's positive predictive value on our own completed proofs within 0.14 of what corpus error rates predict, or does it fall materially below?

## Machine-readable predictions
Diagnostic of an instrument, so no win or kill role.
```predictions
- claim: C-0217
  metric: own_ppv_lb90
  group: strict_judge_own
  direction: above
  threshold: 0.80
  why: "A one-sided 90 percent lower bound of at least 0.80 on the judge's precision for its accepted own proofs means self-preference is not material at this size; below it the judge overstates our own accuracy."
- claim: C-0111
  metric: labeller_balanced_accuracy
  group: claude_labeller_on_sanity40
  direction: above
  threshold: 0.80
  why: "The labeller must reach 0.80 balanced accuracy on the 40 human-labelled proofs (the judge reached 0.875), or its labels cannot adjudicate."
```

## Hypotheses under test & predictions
| Hypothesis (claim id) | Predicted outcome if true | Predicted outcome if false |
|---|---|---|
| C-0217 judge is more lenient on its own family's proofs | Adjudicated PPV on the 44 accepted proofs has lower bound below 0.80 (point estimate near or below 0.79) | Lower bound at least 0.80, point estimate near 0.93 |
| Trivial rival: the labeller is stricter than the rubric | PPV low but the labeller's false-reject rate on the 40-proof set is high | PPV low with labeller agreement near the judge's on the 40 proofs |

## Design
- **Decision informed.** Whether judge-labelled contrasts between proof arms (E-0124, E-0125) can be read as they are, or whether every proof-accuracy claim needs an adjudicated sample of our own proofs first.
- **Smallest effect.** A PPV shortfall of 0.14 (0.93 predicted against 0.79). One point of PPV on about 60% accepted proofs is about 0.6 recorded-accuracy points, so a 0.14 shortfall is about 8 points of recorded accuracy, the size of the effect we hope to measure.
- **Noise.** Standard error of PPV with 44 accepted proofs at 0.93 is about 0.04, inflated by about 1.3 for clustering over 30 problems to about 0.05, so the minimum detectable shortfall is about 0.14. The false-reject rate over 29 rejected proofs is much noisier (reported, not decided on). Smaller shortfalls are not excluded.
- **Manipulated variable.** None; observational audit.
- **Controlled variables.** Rubric text (the strict 7/7 prompt wording); proof text is the final channel only; random order; the labeller sees no judge verdict, score, arm, token count or length.
- **Strongest simple baseline.** The prediction from corpus error rates (a specified formula, not a tuned model); and the judge's own agreement with human labels on the 40 sanity proofs (0.875 balanced accuracy).
- **Population and limits.** The 73 completed attempts of E-0114's high-effort arm over 30 problems. Completion selects against long attempts, so the result covers completed attempts only and licenses no population claim and no arm contrast (rule 16).
- **Known-answer / sanity tests.**
  1. **Labeller (CPU).** Claude labels the 40 sanity-set proofs blind; balanced accuracy at least 0.80, otherwise the run is infeasible for adjudication (not falsified).
  2. **Join (CPU).** Every one of the 73 completed bank rows matches exactly one stored judge reading by (`pid`, `j`); otherwise stop.
  3. **Planted PPV (CPU).** Planting PPVs of 0.93 and 0.75 in the 44 accepted items recovers the right side of 0.80 in at least 0.85 of 300 problem-clustered replications; otherwise the sample is too small for the decision and the run is imprecise by design, not run.
  4. **Blinding (code).** Labels are written and hashed before the key file is opened; the script refuses `score` otherwise.

## Metrics
- **Primary:** PPV = (adjudicated valid among judge-accepted) / 44 with a problem-clustered bootstrap one-sided 90% lower bound.
- **Secondary:** adjudicated false-reject rate among the 29 rejected; PPV by within-problem length half (descriptive only, n too small to test); agreement between labeller and judge on the 73 proofs; the labeller's rate of "cannot decide" labels.

## Decision rule (outcome → next action)
| Outcome | Interpretation | Claim status change | Next stage |
|---|---|---|---|
| Labeller below 0.80 on the sanity set, or join or planted-PPV test fails | Infeasible or underpowered (not falsified) | none | D: another adjudication route (a human sample, or a ProofBench / ProofGrader subset) |
| PPV lower bound at least 0.80 | No material self-preference at this size; smaller bias not excluded | note on C-0217 (no status change at pilot tier) | A: proof contrasts read judge labels with the 30-proof audit sample reported |
| PPV lower bound below 0.80 and point estimate below 0.79 | Judge overstates accuracy on own proofs | note on C-0217; C-0110 revived for review | P: adjudicated labels required before any proof-method gain is credited |
| Otherwise (interval straddles) | Imprecise | none | A: enlarge with E-0124 and E-0125 proofs |

## Budget
- **Max GPU-hours:** 0 (no GPU job).
- **Max wall-clock:** 3 h; Claude reads about 113 proofs (73 own plus 40 sanity) at roughly 5–6 thousand tokens each, about 0.7 million tokens in total.
- **Cost accounting:** labelling tokens are measurement cost and are never charged to a policy's utility.

## Pseudocode
```
cpu:   run planted-PPV test 3 and join test 2; stop with INFEASIBLE on failure
dump:  write blinded items (random order, shared rubric text) for the 40 sanity proofs and the 73 completed bank proofs; write the key file separately
label: Claude labels the 40 sanity items, then the 73 items, without opening the key; save labels.json and its sha256
test:  sanity balanced accuracy >= 0.80, else stop (INFEASIBLE)
score: open the key; join to the stored verdicts; compute PPV (44 accepted), false-reject (29 rejected), clustered bootstrap; read f and g from E-0127 metrics.json (fallback 0.12 / 0.15) and form the predicted PPV; write metrics.json with every predicted key
```
