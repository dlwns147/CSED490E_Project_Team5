# E-0202 exec report: does schema masking after reasoning lower formal-statement faithfulness?

**Outcome: infeasible at the registered size (development gate failed). The held-out run was not made.** Qwen3-4B thought freely. From each thinking prefix we drew 2 blocks masked to the schema_v2 grammar and 4 free blocks. This ran on the 34 development theorems (8 premise-set clusters × 48 prefixes; 1,628 closed prefixes, 3,256 masked and 6,512 free blocks). The registered gate needs two powers of at least 0.8 for some K in {16, 32, 48}: the win rule at a true Δ of −0.06, and the kill rule at Δ = 0. The kill-rule power was 0.565 / 0.67 / 0.76, so no K passes. Sanity tests (a), (b) and (c) passed; test (d) does not apply because there are no held-out labels. GPU use was 3.07 GPU-h measured, against a cap of 12.

## Question
When a Qwen3-4B thinking prefix is fixed, is the faithful share among accepted statements at least 4 points lower when the final JSON block is masked to the schema than under exact rejection sampling (free block, kept only if accepted)? This is C-0362.

## What ran (all code in `code/`, inputs copied read-only from E-0177 / E-0169)
- **Split** (`results/split.json`): a seeded-hash split of the 31 premise-set clusters of the E-0169 manifest, fixed before generation. The 8 clusters with the smallest sha256("E-0202|split|cluster") are development (34 theorems). The other 23 clusters (89 theorems) are held-out.
- **Thinking** (`gen202.py`, vLLM 0.22.0 offline engine): the E-0177 prompt, copied unchanged (gen_e0167.py and the teammate files at d5cb40a). Sampling is T 0.6, top_p 0.95, top_k 20, stopped at the first `</think>`, with a cap of 8,192 thinking tokens. On dev, 1,628 of 1,632 prefixes closed. The mean thinking length was 2,353 tokens and the mean prompt was 1,237 tokens.
- **Blocks:** each block starts token-exactly after `</think>` (prompt ids + thinking ids). All blocks use T 0.6, untruncated (top_p 1, top_k off), with a 1,024-token cap.
  - **Masked:** vLLM structured outputs with the xgrammar backend (xgrammar 0.2.1). The grammar is the EBNF of the teammate's `schema_v2.json` (any whitespace, strict), with optional leading and trailing whitespace.
  - **Free:** the same sampler without a grammar.
  - Seeds are sha256(tid, prefix, arm, order).
- **Scoring** (`score202.py`, HF transformers 4.57.6 + xgrammar, teacher forcing on the stored token ids). For each position t:
  - p_T = softmax(logits/0.6);
  - the xgrammar mask (same EBNF; the same TokenizerInfo construction as the vLLM backend; stop token 151645);
  - log Z_t = log of the allowed p_T mass, and W = ∏ Z_t;
  - free blocks: in_LG (every token accepted and the matcher terminates) and the exit token;
  - boundary clues (the lowest-Z positions with their top tokens).
- **Grading** (`proc202.py` → copied `fp/process.py`, unchanged):
  - steps: teammate guard → canonical class key → finite-model equivalence → bounded search → Lean (Lean 4.15 + Mathlib).
  - Faithful = logically equivalent to the reference (methods exact / Lean / model-projection+proof).
  - Unfaithful = no equivalent alignment, or the statement was disproved.
  - Both arms go through the same grader. Accepted = closed by end-of-turn within the cap, in L(G), and the guard passes.
- **Analysis** (`analyze202.py`):
  - per-theorem pooled shares, cluster bootstrap (4,000 replicates);
  - label bounds (lower / upper / min / max);
  - within/between split, importance-weight checks, weight quartiles;
  - policy replay (M1, M2, R1, R4, F3) and matched-token mixtures;
  - the registered gate (400 simulations × 400 inner bootstraps).
- **Commands** (from `host/rloop`; the job command is `python -m rloop ... job --exp E-0202`):
  - `--profile gpu24 [--smoke|--detach] --name {smoke2|dev_i} -- bash experiments/E-0202/code/lane202.sh <name> --split dev --K 48 --shard i/4`
  - `--profile cpu --name dev_gate -- bash experiments/E-0202/code/cpu202.sh gate dev 48 dev_0 dev_1 dev_2 dev_3`
  - `gate_resize202.py` for the resize table.
- **Raw outputs:** `~/SJ/POSTECH/nlp_data/rloop_raw/E-0202/` holds the thinking ids, block ids and text, and the score rows. There is no symlink.
- **Per-block table:** `results/dev/draws.jsonl` has all expected fields.

## Checks
| check | result | file |
|---|---|---|
| (a) toy bigram + grammar + cap, exact enumeration (5 random LMs) | E_Q[1_A W] = P(A) and Δ = −Cov_Q(F,W\|A)/E_Q[W\|A], max errors 1.7e-18 and 6.8e-17; the Monte Carlo pass through the analysis estimators is within 0.01 | results/sanity_a.json |
| (b) real calibration, all dev attempts | E_Q[1_A W] 0.4190 vs P(A) from free blocks 0.4174; diff +0.0016 [+0.0001, +0.0035], within ±0.02 | results/dev/summary.json |
| (c) references graded faithful | 123/123 (exact; Lean OK 123) | results/sanity_c_proc.json |
| (d) arm-blinded audit | not run: there is no held-out data. Dev had 0 uncertain classes (every accepted class resolved: exact 2,147, Lean 242, model-projection+proof 193, no alignment 1,481, disproved 1,094 blocks) | results/dev/summary.json |
| masked tokens inside L(G) | 3,256/3,256 accepted by the local matcher (no mask violation) | dev scores |
| engine agreement | per-block sum of sampled-token log-probabilities, HF minus vLLM: median +0.0002 nats, 5–95% range [−0.13, +0.12] (6,512 free blocks) | results/dev/divergence.json |
| smoke | 1 theorem × 2 prefixes (P-C12-proj_eq_img); all fields present; `precheck --smoke` OK | results/smoke2/, smoke_check |

## Gate (registered; results/dev/gate.json)
Noise came from the development draws, resampled by premise-set cluster (23 held-out clusters, prefixes resampled to K, shifted to the target Δ). The development point Δ, under the lower labelling, is −0.078.

| K | P(win rule) at Δ = −0.06 | P(kill rule) at Δ = 0 | mean eligible theorems | passes |
|---|---|---|---|---|
| 16 | 0.823 | 0.565 | 84.8 | no |
| 32 | 0.915 | 0.670 | 90.9 | no |
| 48 | 0.918 | 0.760 | 93.3 | no |

**Exact fix (results/dev/gate_resize.json, same simulation):**
- The kill-rule power reaches 0.8 only with at least 31 held-out clusters:
  - at K = 32: win 0.94, kill 0.81;
  - at K = 48: win 0.95, kill 0.87;
  - at 40 clusters and K = 32: 0.96 / 0.90.
- The current pool has 31 clusters, and 8 of them are spent on development. So the fix is to add at least 8 new premise-set clusters (about 30 or more theorems, e.g. from the E-0171 128-theorem matching pool or CombiBench) to the held-out set. Then run the held-out arm at K = 48 (about 6 to 7 GPU-h on gpu24 at the measured dev rate of 2.80 GPU-h per 34 theorems × 48 prefixes).
- Lowering K does not help: the noise is mostly between theorems and clusters.

## Development results (descriptive only; the prereg decides on held-out data, which was not generated)
| quantity (dev, 34 theorems, mean over theorems, 95% cluster CI) | masked | free |
|---|---|---|
| block closed within cap | 1.000 | 1.000 |
| block in L(G) | 1.000 | 0.479 [0.328, 0.650] |
| guard passes (= accepted) | 0.749 [0.615, 0.883] | 0.417 [0.254, 0.602] |
| faithful among accepted | 0.363 [0.218, 0.540] | 0.452 [0.298, 0.641] |
| faithful and accepted per block | 0.299 [0.160, 0.480] | 0.246 [0.110, 0.424] |
| mean block tokens | 236.2 | 225.8 |

- **Δ:** masked minus exact faithful share was −0.078 [−0.117, −0.040] over 33 eligible theorems. All four label bounds are identical because there were no uncertain classes.
  - The importance-weight estimate from masked blocks alone, −Cov(F,W)/E[W], gives −0.076 [−0.116, −0.038].
- **Within/between split:**
  - On prefixes where both arms had an accepted block, the within-prefix part is −0.0015 and the between-prefix part is −0.0016.
  - The rest of Δ comes from the 935 of 1,628 prefixes where no free block was accepted. Masked blocks there were accepted 1,067 times and faithful 171 times (0.16).
  - On prefixes where a free block was accepted, the masked blocks were faithful 806/1,372 (0.59).
  - In 676 of the 679 pairs where both draw-0 blocks passed the guard, the masked and free draw-0 blocks had the same class.
- **Weight quartiles** (accepted masked blocks, pooled):

  | quartile of log W | 1 | 2 | 3 | 4 |
  |---|---|---|---|---|
  | blocks | 610 | 613 | 736 | 480 |
  | faithful share | 0.059 | 0.321 | 0.624 | 0.594 |

  Centred within theorem, the shares are 0.10 / 0.48 / 0.52 / 0.50. For 44% of accepted masked blocks, W < 0.5.
- **Where masked and free diverge (logit clues at the schema boundary)** (results/dev/divergence.json):
  - The mask bit hard, with min log Z below −0.1, in 1,710 of 3,256 masked blocks; the median min log Z there was −43.
  - The top pattern was the model wanting `goal` (p ≈ 1.0) right after an assumption written as `{"predicate": "matching", "edges": "S"` with the required `matching` field missing. The mask forced `"matching": …` (458 cases), which writes matching(X,X)-type statements.
  - Next most common:
    - `"},` → `",` (395);
    - `predicate` → `relation` (176);
    - `edges` → `left` (168);
    - `set` → `image` (114);
    - `[` → `{` for a list-valued goal (68).
  - Free blocks leave L(G) at the same places. The rejected token had a median p_T of 1.0, and the median allowed mass there was log Z = −35.
- **Policy replay** (dev; accuracy = accepted and faithful; tokens = prompt + thinking per prefix used + every block; mean over theorems of the average over 48 prefix-order rotations):

  | policy | accuracy | tokens |
  |---|---|---|
  | M1 (1 masked block) | 0.298 [0.159, 0.478] | 3,826 |
  | M2 (≤2 masked blocks) | 0.299 | 3,898 |
  | R1 (1 free block) | 0.246 | 3,815 |
  | R4 (≤4 free blocks) | 0.248 | 4,240 |
  | F3 (≤3 prefixes, 1 free block each) | 0.358 | 7,885 |

  - M1 minus the matched-token mixture of R1 and R4: +0.053 [+0.041, +0.062].
  - M2 minus the matched-token mixture: +0.053 [+0.041, +0.063].
  - Reference point for the stronger model: gpt-oss-20b one-shot 0.711 [0.670, 0.752] at 2.55k tokens (E-0171). That was on a different set of 128 unseen theorems and was graded faithful AND Lean-verified, so it is not paired with these numbers.

## Registered rows
`results/metrics.json` has null for delta_win_bound and delta_faithful_lower95, and `per_unit.jsonl` is empty. Both are not measured: the held-out run was not made because the gate failed. The development Δ above is not a registered estimate.

## Deviations
1. **Masked block sampler.** The prereg says "HF + xgrammar for the block"; the masked block was sampled with vLLM structured outputs (xgrammar backend), as the PI brief asks, and HF + xgrammar was used for teacher-forced Z_t scoring. Sanity (b) passes (diff +0.0016), so the weights match the sampler.
2. **GPU profile.** All GPU jobs ran on gpu24 (RTX 3090), not gpu-server. gpu-server GPU 7 was taken and the RTXPro6000 queue was pending; the first smoke submission on `gpu` was cancelled while still pending.
3. **Smoke theorem.** It was P-C12-proj_eq_img. The first smoke, on P-C9-two_wd, worked but had no theorem accepted in both arms, so the precheck rows could not be evaluated. Both are kept in results/smoke and results/smoke2.
4. **Gate simulation.**
   - It uses the lower labelling (all labellings coincide on dev).
   - The resampled held-out sets average about 93 theorems vs 89 real; this is slightly optimistic for the gate.
5. **Policy definitions.**
   - M2 and R4 use a single prefix.
   - A capped prefix counts as a charged failure.
   - F3 moves on to the next prefix in rotation.
6. **Thinking cap.** The 8,192-token cap applies to thinking alone (E-0177's cap was 8,192 for thinking + block).
7. **Equivalence grading** used Lean (the process.py default), not the finite-model-only mode of E-0177.

```exec-report
status: failed
gpu_h_used: 3.07
results_dir: experiments/E-0202/results
sanity_test_passed: true
smoke_passed: true
infeasible: true
deviations:
  - {what: "masked block sampled by vLLM structured outputs (xgrammar 0.2.1) instead of an HF+xgrammar decoder; HF+xgrammar used only for teacher-forced Z_t scoring", registered: "HF + xgrammar block decoder", ran: "vLLM 0.22.0 guided decoding + HF 4.57.6 scoring; calibration diff +0.0016", affects_decision: false}
  - {what: "GPU profile", registered: "4 gpu24 shards", ran: "gpu24 (RTX3090) for every GPU job; one cancelled pending submission on gpu", affects_decision: false}
  - {what: "smoke theorem", registered: "1 theorem x 2 prefixes", ran: "P-C9-two_wd (no eligible theorem) then P-C12-proj_eq_img", affects_decision: false}
  - {what: "held-out run, audit (d), delta_win_bound and delta_faithful_lower95 not produced", registered: "held-out run if the gate passes", ran: "gate failed (kill power 0.565/0.67/0.76 < 0.8), stopped as registered", affects_decision: false}
  - {what: "gate simulation labelling and size", registered: "noise from dev draws resampled by cluster", ran: "lower labelling (no uncertain classes on dev); resampled held-out ~93 theorems vs 89", affects_decision: false}
changed_files_outside_experiment: []
summary: "Gate failed at the registered size: kill-rule power at Delta=0 is 0.565/0.67/0.76 for K=16/32/48 (need 0.8); fix = at least 31 held-out clusters (add at least 8 new premise-set clusters), K=48 gives win 0.95 / kill 0.87. Dev only (34 theorems): masking raises acceptance from 0.42 to 0.75 but the faithful share among accepted is 0.36 vs 0.45 (Delta -0.078 [-0.117,-0.040]); M1 is +5.3 points over matched-token free mixtures."
```
