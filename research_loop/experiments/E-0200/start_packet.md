# Start packet — E-0200 (engine-written; read this first)

Open a file only for what you need next (grep, or Read with offset / limit at the lines below); do not read whole logs (tail / grep them).

## Prereg, operative lines

- Type: discriminative
- Target claims: C-0360, C-0361
- Code change: new
- Depends on: none
- Actions: win → build a key-robust pass@k estimator and re-read the base-versus-RL gap on other benchmarks; kill → close the key-inflation explanation for this pair and park C-0341.
- Retry because: the prior design was never run; it was rejected before queueing for an inconsistent unit count, a 32-sample pass@64 estimate and invalid artifact bounds. All three are repaired.
- Rival mechanism: corrections move both models in proportion, so C ≤ 0. The key hypothesis predicts a gain concentrated on problems where the RL model is confidently wrong and the base model sometimes matches the wrong key.
- Threshold basis: the 30% threshold is the smallest shrinkage that would change how a reader interprets published base-versus-RL gaps. The noise comes from the paired, problem-clustered s_C measured at the 64-sample look.
- Size: 211 problems × 2 models × 128 samples. Continue to 128 only if the MDE (2.80·s_C/√211) is at most 0.3·D_old(64) at the 64-sample look. The expected noise per problem is unknown until that look, so I'm not asserting a pass.
- Inputs: ~/SJ/POSTECH/nlp_data/MAMO/MAMO_ComplexLP.json (original 211 problems); ~/SJ/POSTECH/nlp_data/sirl_fixed/MAMO_ComplexLP_fixed.jsonl (corrected release, no index field); /SSD/huggingface (Qwen/Qwen2.5-7B and hkust-nlp/Qwen-2.5-7B-SimpleRL-Zoo, existence not checked from here; the smoke test pins revision hashes and fails if absent)
- Start from: none
- One-item command: none
- Expected fields: per attempt, `problem_id`, `model`, `seed`, `finish_reason`, `tokens`, `parsed`, `hit_old`, `hit_corr`, `unresolved`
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
