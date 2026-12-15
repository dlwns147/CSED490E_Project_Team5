# Preregistration — PGRADE: does the strict offline proof judge's false-accept rate depend on proof length? (E-NEW-C; id assigned by the queue)

- Type: diagnostic (pilot tier; instrument check; no claim status changes)
- Part: P, evaluation first (rule 14). The judge here is the offline measurement instrument; no policy uses it.
- Target claims: C-0111 (length-dependent grader error), C-0110 (grading and accounting artifacts)
- Code change: small (reuses E-0114's strict judge, parser (repaired as in PFORCE) and sanity-set code; new: the sampling step and a clustered logistic regression)
- Depends on: none
- Inputs:
  - `nlp_data/proof/opc/sel_items.json` (human-labelled OPC proofs; exists) and `nlp_data/proof/opc/opc.jsonl` (fields `problem_id`, `solution`, `score`, `uncertain`, `model_id`; exists).
  - `host/rloop/experiments/E-0114/results/manifest.json` and `sanity_set.json` (to exclude their problems; exist) and `heldout_pool.json` (the 560 problems stay untouched).
  - `host/rloop/experiments/E-0114/code/pscreen.py` (`judge_one`, `strict`).
  - A gpt-oss-120b server as in PFORCE (not visible from this host).
- Start from: `pscreen.py` (functions `judge_one`, `strict`, the sanity-set sampler); copy to `code/pgrade.py`.
- One-item command: `python host/rloop/experiments/E-NEW-C/code/pgrade.py one --n 1 --out /tmp/one.json` (new subcommand `one`: samples one labelled OPC proof outside the manifest and the pool, judges it, and prints it with its length and human label).
- Expected fields: `pid`, `model_id`, `human_label` (valid or invalid), `n_chars`, `z_log_len` (within-problem), `judge_score`, `judge_verdict`, `accept`.
- Question (one sentence): Among human-invalid OPC proofs, does the strict judge's accept probability rise or fall with a proof's length within its problem, and by how much per standard deviation of log length?

## Machine-readable predictions
Diagnostic of an instrument, so no win or kill role. The threshold 0.5 logit per SD is the size at which length-shifting generation-side methods (which shorten proofs by about 1 SD) would gain about 4 points of spurious recorded accuracy (f' = β·f·(1−f) ≈ 0.5·0.13 = 0.064 per SD times about 60% invalid proofs).
```predictions
- claim: C-0111
  metric: fa_slope_logit_per_sd
  group: strict_judge
  direction: above
  threshold: 0.5
  why: "A false-accept slope of at least 0.5 logit per SD of within-problem log length is large enough to create about 4 points of spurious recorded accuracy for a method that shortens proofs by 1 SD (the effect size the project cares about is 2 U)."
- claim: C-0111
  metric: fa_slope_ci_halfwidth
  group: strict_judge
  direction: below
  threshold: 0.45
  why: "The 90 percent interval half-width of the slope must be below 0.45 logit per SD for the test to rule a slope of 0.5 in or out; above it the result is imprecise."
- claim: C-0110
  metric: judge_accuracy_vs_human_label
  group: strict_judge
  direction: above
  threshold: 0.80
  why: "Overall agreement of the strict judge with the human labels on this larger set should stay near the 0.875 balanced accuracy seen on 40 proofs."
```

## Hypotheses under test & predictions
| Hypothesis (claim id) | Predicted outcome if true | Predicted outcome if false |
|---|---|---|
| C-0111 judge false accepts depend on length | Absolute slope of at least 0.5 logit per SD among human-invalid proofs | Absolute slope below 0.5 with the interval excluding 0.5 |
| C-0110 grading artifact possible | Judge accuracy falls for proofs of one style (short or long) | Same accuracy across strata |

## Design
- **Manipulated variable.** None; observational regression of the judge's accept decision on within-problem standardized log proof length (character count of `solution`), clustered by problem.
- **Controlled variables.** Judge, prompt, decoding and parser exactly as in E-0114's repaired instrument; one reading per proof (a seeded third also gets reading 2).
- **Population.** Human-labelled OPC proofs (valid or invalid by human majority; `uncertain` proofs excluded) from problems outside the 40-problem manifest, the 40-proof sanity set and the 560-problem held-out pool, with at least 3 labelled proofs per problem. Sample up to 450 proofs, balanced by label, drawn at random within problem strata. If fewer than 200 human-invalid proofs exist, the run is infeasible (MDE above 0.58), not falsified.
- **Sizing (decision-driven).**
  - **Decision.** Whether proof results from methods that change proof length can be read from judge labels alone, or need audit-corrected or length-matched grading.
  - **Smallest effect.** A slope of 0.5 logit per SD.
  - **Noise.** With 270 human-invalid proofs, SE of the slope is 1/√(270·0.16)=0.152, inflated by about 1.14 for clustering to 0.17; MDE = 2.80·0.17 ≈ 0.48. The design is powered for a slope of 0.5 and for no smaller one: a smaller slope is not excluded.
  - **Not covered.** OPC proofs come from other models, so the result does not transfer exactly to gpt-oss-120b proofs; the sensitivity slope among human-valid proofs is also reported.
- **Known-answer / sanity tests.**
  1. **Regression recovery (CPU).** A synthetic population with planted slopes of 0, 0.5 and −0.5 recovers each within ±0.2 in at least 0.85 of 300 replications at n = 270 invalid proofs.
  2. **Sampler (CPU).** The sampled set has no overlap with the manifest, sanity set or held-out pool, and per-problem counts are as stated.
  3. **Judge sanity (GPU).** Strict balanced accuracy at least 0.75 on the 40 labelled proofs.
  4. **Feasibility stop (CPU).** The projected cost above the ceiling terminates the run before issuing requests.

## Metrics
- **Primary:** the logit slope of judge acceptance on within-problem standardized log length among human-invalid proofs (problem-clustered, with its 90% interval).
- **Secondary:** the same slope among human-valid proofs (sensitivity); acceptance rates by length tertile; overall judge accuracy and balanced accuracy; reading-2 agreement; ungraded fraction.

## Decision rule (outcome → next action)
| Outcome | Interpretation | Claim status change | Next stage |
|---|---|---|---|
| Fewer than 200 human-invalid proofs, or test 1 or 2 fails | Infeasible (not falsified) | none | D: another labelled source (ProofBench or ProofGrader) |
| Slope at or above 0.5 in absolute value | Length-dependent false accepts are material | note on C-0111; the proof pilots add audit-corrected or length-matched labels | P: redesign grading for length-shifting methods |
| Slope interval excludes 0.5 | Material slope excluded; a smaller slope is not excluded | none | P: continue with judge labels plus the blind audit |
| Interval half-width above 0.45 | Imprecise | none | P: more labelled proofs or another source |
| Judge accuracy below 0.80 | Instrument weaker than the 40-proof check suggested | note on C-0110 | D: improve the instrument before any policy contrast |

## Budget
- **Max GPU-hours:** 1.0 hard ceiling, including image load and server start-up. Planned about 0.7 (start-up 0.15; judging 450 proofs at about 1.9k tokens each, about 0.85M tokens, at about 2M tokens per GPU-hour).
- **Max wall-clock:** 3 h. At 0.85 GPU-h the judge stops issuing and cancels in-flight requests.

## Pseudocode
```
cpu:   load sel_items.json and opc.jsonl; exclude manifest, sanity set and held-out pool; drop uncertain; require >= 3 labelled proofs per problem
       sample up to 450 balanced by label; compute within-problem z of log character length; planted-slope test 1; sampler test 2; feasibility-stop test 4
gpu:   start server; sanity (stop if < 0.75); project cost; exit INFEASIBLE if over ceiling
judge: reading 1 on every sampled proof (streamed, deadline cancels); reading 2 on a seeded third
stats: clustered logistic regression of accept on z among human-invalid proofs (and, as sensitivity, among human-valid proofs);
       tertile acceptance rates; overall accuracy; write metrics.json with every predicted key; cleanup
```
