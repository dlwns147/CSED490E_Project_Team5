# Preregistration — Do wrong translation meanings concentrate on one class? (original wording only, cross-fitted)

**In plain words.** We sample many English-to-Lean translations of each theorem with Qwen3-4B using the original wording only, and sort them into meaning classes against the stored reference. We test whether one wrong meaning is as common as the faithful one, using half of the draws to choose the wrong class and the other half to measure it. This tells a pipeline builder whether majority voting over equivalent meanings can work for this model, or whether wrong answers repeat so reliably that voting cannot fix them.

- Type: discriminative
- Target claims: C-0316 (wrong-meaning mass concentrates on one class), C-0320 (rival: wrong-meaning mass is diffuse); informs the parked C-0318 and C-0319
- Code change: small
- Depends on: none
- Actions: win → ask the reviewer for `retry_ok` on C-0318, then run only the paraphrase arm with these original draws as the within-wording reference; kill → record that majority voting over meaning classes is adequate for Qwen3-4B on this pool, park C-0318 and C-0319 and the scaffold idea, and move T20 to selection cost at matched tokens
- Retry because: E-0174 stopped at its gate G0 on 4 eligible fit theorems (2.80×SE = 0.416 / 0.332 > 0.20) and generated nothing; the repair is that the gate is now a pre-declared count of eligible clusters on the real 111-theorem set, and the question asked is the prerequisite one (C-0316), which needs only original-wording draws
- Rival mechanism: C-0320 says wrong draws are spread over at least 5 effective classes, so the cross-fitted rate Y is at most 0.25 and the vote success V(m) keeps climbing, V(32) − V(8) ≥ +0.15 among eligible theorems. C-0316 says the opposite on the same theorems: Y ≥ 0.75 and V(32) − V(8) ≤ +0.05.
- Threshold basis: for a proportion over n_c clusters the detectable effect is MDE ≈ 2.80·s/√n_c with s ≤ 0.5. G0 therefore needs n_c ≥ 22 for MDE ≤ 0.30, which is half the distance between the 0.25 and 0.75 rival predictions plus a margin. At n_c = 22 and true Y = 0.75, SE ≈ 0.092 and the 95% lower bound ≈ 0.57, above 0.5. A true Y of 0.65 or less will not be decided and is reported as imprecise. The 0.70 kill margin is the original falsifier in C-0316.
- Size: unit = theorem, resampled by its premise-set cluster (31 clusters among the 111 eval theorems). Eligible theorems have ≥1 faithful guard-passed draw in half A. The number of eligible clusters is unknown until stage 1 and is gated by G0 (≥ 22). Planned 32 draws per theorem at stage 1 (16 per half) and 64 at stage 2 (32 per half). The 12 fit theorems are reported descriptively and kept out of the confirmatory set.
- Inputs: `/tmp/fl_rxzpvuey/experiment/inputs/manifest.json` (123 theorems, 111 eval, 12 fit, reference statements; exists), `/tmp/fl_rxzpvuey/experiment/inputs/admission.json` (exists), `/tmp/fl_rxzpvuey/experiment/code/gen.py`, `/tmp/fl_rxzpvuey/experiment/code/gen_e0167.py`, `/tmp/fl_rxzpvuey/experiment/code/fp/` (process.py, dsl.py, prover.py, leanrun.py, vllmclient.py), `/tmp/fl_rxzpvuey/experiment/code/analyze169.py` (boot), `/tmp/fl_rxzpvuey/experiment/code/teammate/` (guard, statement model, matching search), `~/SJ/POSTECH/nlp/poc/slurm/job.sh`. The old prereg listed `/tmp/fl_doazbvep/experiment/inputs/manifest.json`, which no longer exists; it is not used. Stored E-0169 draws are not available in this bundle and are not needed.
- Start from: `experiment/code/gen.py` (original draws only, no `--para`) plus `experiment/code/fp/process.py` with a flag that skips the Lean step; new analysis script for Y, V(m), N_eff and the planted-count test.
- One-item command: `python experiment/code/gen.py experiment/inputs/manifest.json /tmp/x.jsonl 0 4 --only P-C9-two_wd` then `python experiment/code/fp/process.py <pool.json> /tmp/x.out.json <raw.jsonl.gz> --no-lean` (the `--no-lean` flag is the small code change)
- Expected fields: per draw `theorem_id`, `draw_idx`, `half` (A/B), `guard_pass`, `class_key`, `class_key_merged`, `faithful`, `completion_tokens`, `finish_reason`, `truncated`; per theorem `eligible`, `w_A`, `Y`, `V_m` for m in {4, 8, 16, 32 (, 64)}, `N_eff`
- Question (one sentence): Among Qwen3-4B translations of the same theorem in the original wording, is one wrong meaning class at least as common as the faithful one on most theorems that have a faithful draw?

```predictions
- claim: C-0316
  role: win
  metric: Y_ci_low_keys_asis
  group: cross_fit
  direction: above
  threshold: 0.5
  why: "Lower end of the cluster-bootstrap 95% interval for the cross-fitted rate Y, with class keys as-is, is above 0.5, so wrong mass concentrates on the same class at least as often as the faithful class."
  p: 0.3
- claim: C-0316
  role: win
  metric: Y_ci_low_keys_merged
  group: cross_fit
  direction: above
  threshold: 0.5
  why: "The same lower bound survives merging unresolved equivalent classes, so the result is not an artifact of class-key fragmentation."
  p: 0.25
- claim: C-0316
  role: kill
  metric: Y_ci_high_keys_asis
  group: cross_fit
  direction: below
  threshold: 0.5
  why: "Upper end of the interval for Y is below 0.5, so wrong mass is not concentrated on a recurring class at the rate the hypothesis needs."
  p: 0.2
- claim: C-0316
  role: kill
  metric: V32_plurality_ci_low
  group: vote
  direction: above
  threshold: 0.7
  why: "The faithful class is the strict plurality in the 16-draw half B on more than 70% of eligible theorems with the whole interval above 0.7, which is the falsifier stated in C-0316."
  p: 0.08
```

## Hypotheses under test & predictions
| Hypothesis (claim id) | Predicted outcome if true | Predicted outcome if false |
|---|---|---|
| C-0316 concentrated wrong mass | Y ≥ 0.75, V(m) plateaus: V(32) − V(8) ≤ +0.05 | Y ≤ 0.25 or V(32) − V(8) ≥ +0.15 |
| C-0320 diffuse wrong mass (rival) | Y ≤ 0.25, N_eff ≥ 5 on the median theorem, V(m) keeps climbing | Y ≥ 0.75 |

## Design
- Manipulated variable: none. This is a measurement of the class-mass distribution; the draw count rises from 32 to 64 per theorem only if G0 fails at stage 1.
- Controlled variables: model (Qwen3-4B thinking mode), decoder (T 0.6, top_p 0.95, top_k 20, 8192 output cap, as E-0167), prompt, guard, original English wording only, class-key and reference-match code as in E-0169, and a fixed half assignment per draw by hash of (theorem id, draw index).
- Estimands:
  - Y_i = share of class w_A in half B ≥ faithful share in half B, with w_A the most common wrong class in half A (ties broken by lexicographic class key). Defined only on eligible theorems where F or w_A appears in B; a real tie counts 0.5.
  - V_i(m) = faithful class is the strict plurality among guard-passed draws in a random m-subset (no pick or tie counts as failure). Reported on the eligible set and on all 111 theorems.
  - N_eff from unbiased within-theorem pair collisions.
- Stopping rule: after stage 1 (32 draws) compute G0 = number of clusters with at least one eligible theorem. If G0 ≥ 22, analyse stage 1. If not, run stage 2 (draws 32–63) if projected cost fits the cap and recompute G0 on all 64 draws; if G0 still < 22 report **imprecise** with descriptive numbers only. The decision to continue depends only on the eligible-cluster count, never on Y or V.
- Strongest simple baseline (for the trade-off plane): plain proof-free majority vote over guard-passed meaning classes at matched draws, V(m) at m ∈ {4, 8, 16, 32}, tokens = m × mean completion tokens per draw (every draw charged, truncated ones included).
- Model / data: Qwen3-4B, 111 eval theorems (31 premise-set clusters), fit 12 descriptive.
- Known-answer / sanity test: (a) the reference statement of each fit theorem, rendered as a draw, must classify faithful and its class key must match the reference key (all 12 must pass). (b) Planted class-count populations: 2,000 synthetic theorems with concentrated wrong mass (π_1 ≥ π_F) and with diffuse wrong mass (5 equal wrong classes, π_F > W/5); the analysis recovers Y ≥ 0.85 for the first and ≤ 0.15 for the second, tolerance 0.05 (written to the precision of a 16-draw half).
- Smoke before scaling (new analysis code): 1 theorem × 4 draws through generation, guard, class key, label, half split, Y and V; check the known-answer test and the per-unit output before the full run.

## Metrics
- Primary (diagnostic): Y fraction with premise-set-cluster bootstrap (10,000 resamples, reusing `boot` from `analyze169.py`) under both class-key treatments; V(m) curve and V(32) − V(8).
- Secondary: guard-pass rate; truncation rate and finish reasons; mean completion tokens per draw; N_eff per theorem; V over all 111 theorems with no pick counted as failure; the Y and V numbers on the 12 fit theorems separately.
- Hand audit (rule 14): before any mechanism statement, read 10 theorems on which Y and V disagree with the plurality of the reference class, checking the class labels and the guard.

## Decision rule (outcome → next action)
| Outcome | Interpretation | Claim status change | Next stage |
|---|---|---|---|
| Both win rows met, no kill row | Wrong meanings repeat; plain voting is limited by mode collapse | C-0316 toward supported after audit; C-0320 toward refuted | P: ask `retry_ok` for C-0318, paraphrase arm only |
| Y interval upper end < 0.5 | Wrong mass not concentrated at the needed rate | C-0316 refuted pending audit | A, then drop decorrelation line |
| V32 lower end > 0.7 | Faithful class already wins the vote | C-0316 killed; C-0320 favoured | A, then selection-cost work |
| Y interval contains 0.5, no kill met | Imprecise | none | Stop; no enlargement without a new reason |
| G0 < 22 after 64 draws | Imprecise (ran, too few eligible clusters) | none | Park the idea and escalate to the PI |
| Smoke or known-answer test fails | Infeasible (could not run as designed) | none | Repair once |

## Budget
- Max GPU-hours: 10. Stage 1 cap 5, stage 2 cap 5. The cost per draw is unmeasured; the smoke records it before scaling. Run on small-model Slurm cards (gpu24 profile) in independent shards submitted together.
- Max wall-clock: one day.

## Pseudocode
```
smoke: 1 theorem x 4 draws; known-answer (reference classifies faithful for 12 fit theorems; planted Y recovery)
stage 1: draws 0..31 per eval theorem, sharded, guard -> class key (as-is and merged) -> reference label (no Lean)
  assign half A/B by hash(theorem, draw); G0 = #clusters with an eligible theorem
  if G0 < 22 and cost fits: stage 2 draws 32..63; recompute G0; if still < 22: report imprecise
for each eligible theorem: w_A from A; Y from B; V(m) for m in {4,8,16,32,(64)}; N_eff
cluster bootstrap Y and V; both class-key treatments; fit split reported separately
report accuracy-tokens plane for V(m) and traces (tokens, truncation, finish reasons)
```
