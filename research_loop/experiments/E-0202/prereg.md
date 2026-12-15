# Preregistration — Does schema masking after reasoning lower formal-statement faithfulness?

**In plain words:** Qwen3-4B thinks, then writes a JSON formal statement. From the same thinking prefixes we draw it masked to the schema, or free and kept only if accepted. We compare faithful shares and replay decoding policies on accuracy and tokens. A development split decides first whether the held-out run can decide.

- Type: discriminative
- Target claims: C-0362
- Code change: new
- Depends on: none
- Actions: win → build and test a weight-corrected or rejection final-block decoder on the accuracy–tokens plane; kill → adopt masking in the translator only if the replay does not favour rejection, then close T25.
- Retry because: none (the earlier design was never queued or run; this repairs reviewer blockers I1–I4)
- Rival mechanism: meaning-neutral masking predicts Δ≈0 and flat faithful rate across weight quartiles; between-prefix selection predicts a shift that vanishes within prefixes. The within/between split separates them.
- Threshold basis: 4 points = loss that justifies paying about 2.6× redraws per accepted statement (guard pass 0.378 in E-0177). The accuracy margin is 3 points. Noise comes from the development draws, resampled by premise-set cluster.
- Size: 31 clusters (123 theorems), seeded-hash split before generation: about 8 development, about 23 held-out clusters. Gate: choose K in {16,32,48} prefixes per theorem. Run only if win rule probability ≥0.8 at true Δ=−0.06 and kill rule probability ≥0.8 at Δ=0. Otherwise return the design (infeasible).
- Units per arm: 70 held-out theorems with an accepted output in both arms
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

## Hypotheses under test & predictions
| Hypothesis | If true | If false |
|---|---|---|
| C-0362: masking after reasoning shifts meaning | Δ=−Cov(F,w)/E[w] ≤ −0.04; faithful rate rises with weight | Δ interval above −0.04; flat in weight |

## Design
- Manipulated: final-block decoding. Controlled: model, prompt, thinking sampling, T=0.6 untruncated, 1,024-token block cap, guard, grader.
- Handoff: block starts after the first `</think>`. A prefix capped before closing gets no block; it is charged and scored as failure in all policies.
- Acceptance A (both arms): delimiter reached within the cap, string in L(G), guard passes.
- Policies replayed on the same ordered draws, every prompt, prefix and block charged: M2 (≤2 masked draws per prefix); R4 (≤4 free draws per prefix); F3 (new prefix per try, one free block each, ≤3 prefixes). Zero survivors score as failures.
- Estimand: per-theorem pooled shares, cluster bootstrap, within/between split.
- Sanity: (a) toy bigram with grammar and cap: Δ equals −Cov/E[w], E_Q[1_A W]=P(A) within 1e-6. (b) Real calibration on all attempts within ±0.02. (c) References graded faithful 123/123. (d) Arm-blinded audit of the largest signed contributors among provisional positives and negatives, labelled by Claude. Every unaudited or unresolved class is uncertain and bounded both ways with one shared label per class.

## Metrics
- Primary: delta_win_bound, delta_faithful_lower95.
- Secondary: paired all-theorem accuracy and mean charged tokens per policy against matched-token mixtures.

## Decision rule
| Outcome | Interpretation | Claim change | Next |
|---|---|---|---|
| Win rule holds at both label bounds | material loss | supported | solution P |
| Kill rule holds at both bounds | non-inferior | refuted | adopt masking only if replay not worse |
| Replay favours masking or fewer tokens within 3 points | masking adoptable | none | adopt |
| Bound call flips or interval straddles | imprecise | none (HOLD) | park |
| Gate fails or calibration fails | infeasible | none | resize once |

## Budget
- Max GPU-hours: 12 (expected 8). Max wall-clock: 10 h on 4 gpu24 shards plus CPU grading.
