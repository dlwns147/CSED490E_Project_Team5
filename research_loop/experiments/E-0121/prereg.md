# Preregistration — FINUP: one accumulated finish-only label-free LoRA step of Qwen3-4B vs frozen model and a matched logit-bias policy

- Type: discriminative pilot (pilot tier; no claim-status change from the outcome)
- Target claims: C-0124, C-0125 (also informs C-0127 and C-0101)
- Code change: small (a copy of poc/rft_rl_step2.py changed to one accumulated step with a response-only mask and a new reward; a copy of E-0102's generator with a new manifest, `--model {base|fin|bias}` and a logit-bias option; new analysis reusing e0112_stats.py)
- Depends on: none
- Inputs (to be listed and checked at stage 0, abort if any is missing):
  - `~/SJ/POSTECH/nlp/host/rloop/experiments/E-0102/results/gen/` (stored token ids, prompts, text of 512 attempts), `graded.jsonl`, `manifest.json`, `model_sha256_ref.txt`
  - `/SSD/huggingface/Qwen/Qwen3-4B`
  - `poc/rft_rl_step2.py`, `poc/run_compute.py`, `poc/start_server.sh`
  - `host/rloop/experiments/E-0112/code/e0112_common.py` (validated reader, forked checker) and `e0112_stats.py` (family-clustered bootstrap)
- Start from: `poc/rft_rl_step2.py` copied to `code/fin_step.py`: base Qwen3-4B bf16, F_pub reward, advantage A = F − group mean (no std division), loss = −Σ_i A_i Σ_t log π / 16384 with the loss on response tokens only, gradients accumulated over the whole batch, then exactly one optimizer step. LoRA rank 16, alpha 32, all linear layers. `E-0102/code/e0102_gen.py` copied to `code/fin_gen.py`, vLLM with `--enable-lora`, and a per-request `logit_bias` on token 151668 (`</think>`) for the BIAS arm.
- One-item command: `RFT_BASE=/SSD/huggingface/Qwen/Qwen3-4B RL_MAXLEN=16384 RL_LR=1e-4 python host/rloop/experiments/<E>/code/fin_step.py host/rloop/experiments/<E>/results/batch_one_group.jsonl none /tmp/fin_one`, then `python host/rloop/experiments/<E>/code/fin_gen.py host/rloop/experiments/<E>/results dry --model fin --par 1`
- Expected fields: training: adapter dir, `train_log.json` (per-trace advantage, response-token count, loss, mask check, summed log-probability change for F=1 and F=0 traces). Generation: per row `token_ids`, `token_logprobs`, `usage`, `finish_reason`, `think_closed`, `F_pub`, `n_gen`, `model`.
- Question: Compared with the frozen model and with a frozen model that has a matched `</think>` logit bias, does one label-free finish-only on-policy step improve utility on unseen families, and does it keep the frozen conditional precision of finished attempts (trajectory tilt) or lose it?

## Machine-readable predictions
```predictions
- claim: C-0124
  role: win
  metric: U
  group: fin
  vs: base
  direction: above
  threshold: 3.5
  why: "A finish-only update that moves mass at base precision gains about +5 U at a finish-rate change of 0.10; +3.5 is the computed minimum detectable effect, so crossing it is a resolvable utility gain over the frozen model."
- claim: C-0124
  role: win
  metric: U
  group: fin
  vs: bias
  direction: above
  threshold: 3.5
  why: "To count as more than a stop bias, the update must beat the matched-finish-rate logit-bias policy on utility by the minimum detectable effect."
- claim: C-0124
  role: win
  metric: dm
  group: fin
  direction: above
  threshold: -0.15
  why: "The residual D/m must lie inside +/-0.15 (lower side) for newly finishing attempts to keep the frozen finished precision."
- claim: C-0124
  role: win
  metric: dm
  group: fin
  direction: below
  threshold: 0.15
  why: "Upper side of the same two-sided tilt prediction; a resolved residual above +0.15 is classed as another mechanism, not as support."
- claim: C-0124
  role: kill
  metric: dm
  group: fin
  direction: below
  threshold: -0.30
  why: "A residual resolved below -0.30 rejects the idealized trajectory-tilt model; it does not by itself establish premature answering."
- claim: C-0124
  role: kill
  metric: accuracy
  group: fin
  vs: base
  direction: below
  threshold: -0.02
  why: "A label-free efficiency reward that costs more than 2 accuracy points on unseen families is dead whatever its token saving."
- claim: C-0125
  metric: U
  group: fin
  vs: bias
  direction: below
  threshold: 3.5
  why: "Shown, not used for the verdict: fin not beating the matched logit-bias policy by the minimum detectable effect is what a scalar stop bias predicts."
- claim: C-0101
  metric: ktok
  group: fin
  vs: base
  direction: below
  threshold: 0.0
  why: "Shown: whether the update reduces generated tokens per attempt on unseen families."
```

## Hypotheses under test & predictions
| Hypothesis (claim id) | Predicted outcome if true | Predicted outcome if false |
|---|---|---|
| C-0124: trajectory tilt | \|R\| ≤ 0.15; conditional finished length within ±10%; ΔU ≥ 3.5 vs base; accuracy change ≥ −2 points | R resolved below −0.30, or accuracy change < −2 points |
| C-0125 / C-0127: scalar stop bias | fin and BIAS at matched finish rate differ by less than the MDE in accuracy and U | fin beats BIAS on U by ≥ 3.5 |
| Format repair (boring) | finish rate and box rate rise, adjudicated validity of finished answers does not | adjudicated validity rises |
| No transfer (boring) | in-sample finish rate rises ≥ 0.15, held-out m < 0.07 | held-out m ≥ 0.10 |

## Design
- **Arms.** base = frozen Qwen3-4B. fin = base + one adapter. bias = base + constant offset b on the logit of `</think>`. All use temperature 0.6, top-p 0.95, top-k 20, max_tokens 16,384, E-0102 prompt template, thinking on, single uninterrupted requests, same vLLM build and model hash. Prompt and generated tokens are both charged; active-parameter tokens are identical across arms.
- **Reward (label-free, no check).** F_pub = 1 if `</think>` was emitted, finish_reason is "stop", and the text after the last `</think>` has a non-empty balanced last `\boxed{}`; else 0. No reference solution, benchmark parser or checker.
- **Update.** The batch is the 512 stored E-0102 attempts (on-policy for the frozen model). Only groups with mixed F_pub carry gradient (about 20 problems). One optimizer step on the accumulated gradient. The learning rate is chosen from {5e-5, 1e-4, 2e-4} using only the in-sample probe.
- **Stage-0 integrity checks (CPU, abort on failure).** (i) The loss mask covers response tokens only, the full prompt is kept and the terminal token is included, verified on one group. (ii) The checkpoint hash equals the E-0102 reference. (iii) After the step, the summed log-probability of F=1 training traces rises and that of F=0 traces falls.
- **In-sample probe.** 16 training problems with mixed F_pub, 4 fresh attempts per problem for base and for each learning rate (80 × 16 = about 256 attempts). Pick the smallest learning rate whose in-sample finish rate exceeds base by ≥ 0.15; if none does, record "infeasible: update too weak" and do not run the evaluation. The in-sample probe shows the manipulation works but says nothing about transfer.
- **BIAS calibration.** On the same 16 training problems and 4 development families not in the eval panel, choose b from a grid so that the finish rate matches fin's in-sample finish rate (±0.03). b is fixed before any eval generation. About 1.0 GPU-h.
- **Evaluation population (frozen before generation).** All instances in families disjoint from E-0102's 42 training families, excluding confirmation bucket 0: bucket 1 (53 instances, 19 families) plus instances of 15 development families without an E-0102 instance (about 44 instances). Expected n ≈ 97 problems in 34 families.
- **Attempts.** base 12 per problem (seeds 1–4 define eligibility E = problems with ≥ 1 F_pub finisher; seeds 5–12 estimate frozen rates and accuracy); fin 8 per problem; bias 8 per problem. Whole-panel contrasts use base seeds 5–12 versus fin and bias seeds 1–8.
- **Primary endpoint.** Whole-panel paired ΔA, Δktok and ΔU: fin − base, then fin − bias.
- **Mechanism residual (secondary).** R = D/m on E with finish-change weights. Any undefined p_x (no finisher in the estimation seeds) is bounded in [0,1] and propagated through the signed finish changes as an interval; problems are never dropped or pooled. If the interval does not separate the registered alternatives (|R| ≤ 0.15 versus R ≤ −0.30), the mechanism result is reported as imprecise. Also reported: finished-length distribution shift (conditional mean, quartiles), newly finished mass by length, junk-box categories (empty, one token, unparsable), and last-1k-token entropy per failure kind.
- **Format-repair audit.** A random sample of 40 finished fin answers and 40 finished base answers on the eval panel is adjudicated offline with the validated reader and checker and a read of the trace, so a gain in box rate is not credited as a gain in mathematics. Offline use only; the checker is not used at answer time.
- **Strongest simple baselines.** base (frozen 16k, compute-matched) and bias (training-free stop-bias analogue, finish-rate-matched). The uninterrupted 32k cap is not measured here; conclusions are restricted to versus-base and versus-bias, with no frontier-superiority claim.
- **Sizing, from the decision.** The decision is whether fin is worth confirming: ΔU ≥ 3.5 against both rivals. Planning noise: E-0102 per-seed accuracy SD 1.8 points over 64 problems; per-problem paired SD about 0.072 within problems, plus assumed effect-heterogeneity SD 0.08, so s_D ≈ 0.11. MDE ≈ 2.80 × 0.11/√97 ≈ 3.1 points; with family design effect 1.2, about 3.4 points. MDE(ΔU) ≈ 3.5. The residual's design-specific MDE (with bounds) is computed by the family-clustered bootstrap on the planted data below before the eval is funded. The eval runs only if MDE(ΔU) ≤ 4.0 and the residual MDE separates the two registered alternatives; otherwise redesign and do not run.
- **Statistics.** Paired, family-clustered bootstrap, 20,000 resamples (e0112_stats.py); ratios formed within each replicate.
- **Known-answer tests (CPU, before any GPU job).** (a) Planted tilt: replace 15% of capped attempts by resampled finished attempts of the same problem; R must fall in [−0.10, +0.10] with the interval covering 0. (b) Planted precision loss: convert 15% of capped attempts to finished with correctness Bernoulli(0.03); R must fall in [−0.57, −0.37]. (c) Planted undefined precisions: delete finishers in 10% of eligible problems; the bounded interval must still contain the true R. (d) The token echo and usage reconciliation from E-0112 apply to all arms.

## Metrics
- **Primary (goal):** ΔA, Δktok (generated and prompt, separately), ΔU for fin − base and fin − bias; a Pareto point per arm.
- **Primary (diagnostic):** residual R with its bounded interval; finished-length shift.
- **Secondary:** junk-box categories, format-repair audit validity, finish-reason and truncation counts, entropy and loop score per failure kind.

## Decision rule (outcome → next action; no claim-status change from a pilot)
| Outcome | Interpretation | Claim status change | Next stage |
|---|---|---|---|
| Probe: no learning rate reaches in-sample Δfinish ≥ 0.15 | Infeasible: one step too weak | none | D: multi-step on-policy design |
| Held-out m < 0.10 or interval includes 0 | Failed manipulation or unresolved transfer (no cause is claimed) | none | P: in-family eval or multi-step |
| ΔU ≥ 3.5 vs base and vs bias, ΔA ≥ −2, \|R\| ≤ 0.15, length shift ≤ 10%, audit validity not lower | Tilt-consistent and better than a stop bias: worth confirming | none (pilot) | confirm tier; 32k comparison only if its feasibility condition is met |
| ΔU ≥ 3.5 vs base but fin − bias within the MDE | The gain is reproduced by a training-free stop bias | none | P: C-0127; reward must add something a bias cannot |
| R resolved below −0.30, or ΔA < −2 | Tilt model rejected; finishers lose precision | none for pilot; flag for the gate | P: a reward with a term against early closure |
| R resolved above +0.15 | Another mechanism (better finishing at higher precision) | none | A, then investigate |
| Intervals straddle thresholds | Imprecise | none | A, size from realised spread |

## Budget
- **Max GPU-hours:** 16. Planned about 14, at E-0102's rate of about 3.5M generated tokens per GPU-hour: training step 0.3; probe 1.1; BIAS calibration 1.0; eval 97 × 28 attempts × about 14.5k tokens ≈ 39M tokens, 11.3. Hypothesis and falsifiers are stated above. The median-forcing arm of the draft is dropped.
- **Max wall-clock:** 10 hours on 4–8 gpu-server lanes or Slurm GPUs; lanes stop servers and remove caches on exit (E-0112 pattern).

## Pseudocode
```
stage0 (CPU): freeze eval manifest; F_pub on 512 stored rows; integrity checks (i)-(iii); known-answer tests (a)-(d); abort on failure
train (1 GPU): fin_step.py: one accumulated step per lr in {5e-5,1e-4,2e-4} -> adapters
probe (1 GPU): 16 mixed-F_pub problems x 4 seeds for base and each adapter; choose smallest lr with dFinish >= 0.15 else STOP
calibrate:     choose logit offset b so bias finish rate matches fin in-sample (+/-0.03) on dev problems
gate:          recompute MDE(dU) and residual MDE with bounds; STOP if MDE(dU) > 4.0 or alternatives not separable
eval (lanes):  base seeds 1-12, fin seeds 1-8, bias seeds 1-8 on eval manifest, 16,384 cap, single requests, full logging
grade (CPU):   validated reader + forked checker, offline only; format-repair audit sample
analysis:      E from base seeds 1-4; f_x, p_x, acc from base seeds 5-12; m, D, R with bounds on E; dA, dktok, dU for fin-base and fin-bias; bootstrap 20k; metrics.json groups {base, fin, bias}
cleanup:       stop servers, delete caches and optimizer states; keep adapters and rows
```
