# Preregistration — MAMO ComplexLP answer-key swap on identical outputs

**In plain words:** We sample each of two models 128 times on every original MAMO ComplexLP problem and score the identical outputs under the original and the independently corrected answer keys. If the base model's pass@64 lead over the RL model shrinks by 30% or more, flawed keys inflated the gap. If not, they did not, at least for this correction set.

- Type: discriminative
- Target claims: C-0360, C-0361
- Code change: new
- Depends on: none
- Actions: win → build a key-robust pass@k estimator and re-read the base-versus-RL gap on other benchmarks; kill → close the key-inflation explanation for this pair and park C-0341.
- Retry because: the prior design was never run; it was rejected before queueing for an inconsistent unit count, a 32-sample pass@64 estimate and invalid artifact bounds. All three are repaired.
- Rival mechanism: corrections move both models in proportion, so C ≤ 0. The key hypothesis predicts a gain concentrated on problems where the RL model is confidently wrong and the base model sometimes matches the wrong key.
- Threshold basis: the 30% threshold is the smallest shrinkage that would change how a reader interprets published base-versus-RL gaps. The noise comes from the paired, problem-clustered s_C measured at the 64-sample look.
- Size: 211 problems × 2 models × 128 samples. Continue to 128 only if the MDE (2.80·s_C/√211) is at most 0.3·D_old(64) at the 64-sample look. The expected noise per problem is unknown until that look, so I'm not asserting a pass.
- Units per arm: 211
- Inputs: ~/SJ/POSTECH/nlp_data/MAMO/MAMO_ComplexLP.json (original 211 problems); ~/SJ/POSTECH/nlp_data/sirl_fixed/MAMO_ComplexLP_fixed.jsonl (corrected release, no index field); /SSD/huggingface (Qwen/Qwen2.5-7B and hkust-nlp/Qwen-2.5-7B-SimpleRL-Zoo, existence not checked from here; the smoke test pins revision hashes and fails if absent)
- Start from: none
- One-item command: none
- Expected fields: per attempt, `problem_id`, `model`, `seed`, `finish_reason`, `tokens`, `parsed`, `hit_old`, `hit_corr`, `unresolved`
- Question: Does rescoring identical outputs on the corrected key shrink the base-minus-RLVR pass@64 gap by at least 30%?

## Machine-readable predictions
```predictions
- claim: C-0360
  role: win
  metric: C_lo95
  group: key_swap
  direction: above
  threshold: 0.0
  why: "The 95% lower bound of C = 0.70*D_old(64) - D_corr(64) is above zero, so the correction removed at least 30% of an established gap, under the robust reader bounds."
  p: 0.25
- claim: C-0360
  role: kill
  metric: C_hi95
  group: key_swap
  direction: below
  threshold: 0.0
  why: "The upper bound is below zero with a crossover established, so 30% shrinkage is ruled out for this correction set and checkpoint pair."
  p: 0.35
- claim: C-0361
  metric: robust_C_lo
  group: key_swap
  direction: below
  threshold: 0.0
  why: "If the reader-bound interval spans zero the effect is reader-sensitive and C-0361 stays unresolved."
  p: 0.4
```

## Hypotheses under test & predictions
| Hypothesis | If true | If false |
|---|---|---|
| C-0360 key inflation | C > 0 with robust bounds, concentrated on non-TSP and mismatched-key problems | C ≤ 0, proportional movement |
| C-0361 reader or truncation | robust interval spans 0 and an audit finds a scoring error | robust interval excludes 0 |

## Design
- Manipulated: the answer key (original vs corrected); models fixed per arm.
- Controlled: prompt, seed schedule, sampling settings, retry policy and answer reader, all frozen before scoring. Truncated completions are kept and every request is charged.
- Baseline: the original-key gap D_old(64).
- Split: the 64-sample look is futility-only, with no claim verdict. It stops the run if no crossover is established or the MDE is too large.
- Sanity test: plant a synthetic key change on a known problem subset and check that C moves by the planted amount, to a tolerance of 0.01.

## Metrics
- Primary: C and its problem-clustered paired bootstrap interval. Report accuracy and tokens per model.
- Secondary: TSP vs non-TSP split; bounds C_lo and C_hi over jointly admissible outcomes; disagreement audit on a sample.

## Decision rule
| Outcome | Interpretation | Status change | Next |
|---|---|---|---|
| Crossover plus C_lo95 > 0 | key inflation, scoring effect only | C-0360 proposed supported at the reviewer gate | held-out answer-odds test for sharpening |
| Crossover plus C_hi95 < 0 | rules out 30% shrinkage for this pair | C-0360 refuted for this pair | park C-0341 |
| No crossover, or an interval spanning 0 | imprecise or unresolved | none | stop; no extra samples |

## Budget
- Max GPU-hours: 6
- Max wall-clock: 8 h
