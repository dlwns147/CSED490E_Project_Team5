# Start packet — E-0202 (engine-written; read this first)

Open a file only for what you need next (grep, or Read with offset / limit at the lines below); do not read whole logs (tail / grep them).

## Prereg, operative lines

- Type: discriminative
- Target claims: C-0362
- Code change: new
- Depends on: none
- Actions: win → build and test a weight-corrected or rejection final-block decoder on the accuracy–tokens plane; kill → adopt masking in the translator only if the replay does not favour rejection, then close T25.
- Retry because: none (the earlier design was never queued or run; this repairs reviewer blockers I1–I4)
- Rival mechanism: meaning-neutral masking predicts Δ≈0 and flat faithful rate across weight quartiles; between-prefix selection predicts a shift that vanishes within prefixes. The within/between split separates them.
- Threshold basis: 4 points = loss that justifies paying about 2.6× redraws per accepted statement (guard pass 0.378 in E-0177). The accuracy margin is 3 points. Noise comes from the development draws, resampled by premise-set cluster.
- Size: 31 clusters (123 theorems), seeded-hash split before generation: about 8 development, about 23 held-out clusters. Gate: choose K in {16,32,48} prefixes per theorem. Run only if win rule probability ≥0.8 at true Δ=−0.06 and kill rule probability ≥0.8 at Δ=0. Otherwise return the design (infeasible).
- Inputs: `E-0169/inputs/manifest.json`; `E-0177/code/gen.py`; `E-0177/code/gen_e0167.py`; `E-0177/code/fp/process.py`; `E-0177/code/fp/dsl.py`; `E-0177/code/teammate/statements/schema_v2.json`; Qwen3-4B under `/SSD/huggingface`
- Start from: `E-0177/code/gen.py` for prompt and thinking sampling (vLLM). New `block.py` (HF + xgrammar) for the block.
- One-item command: none (smoke: 1 theorem × 2 prefixes, checking fields and sanity tests a–c)
- Expected fields: tid, cluster, split, prefix_id, arm, order, tokens_think, tokens_block, finish, in_LG, guard_ok, accepted, sumlogZ, class, faithful, label_status
```predictions
- claim: C-0362
  role: win
  metric: delta_win_bound
  group: masked
  direction: below
  threshold: 0.0
  why: "max(point+0.04, upper95) of masked minus exact faithful share, at the worse label bound, is below 0: loss of at least 4 points with an interval excluding zero."
  p: 0.25
- claim: C-0362
  role: kill
  metric: delta_faithful_lower95
  group: masked
  direction: above
  threshold: -0.04
  why: "A 4-point loss is excluded under every label bound, so masking after reasoning is non-inferior at the margin."
  p: 0.4
```
