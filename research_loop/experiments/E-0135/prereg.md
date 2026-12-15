# Preregistration — FINUP-3 (redesign of E-0130): does a one-step label-free finish-only LoRA update of Qwen3-4B raise the finish rate on unseen MathConstruct families?

- Type: discriminative pilot (pilot tier; no claim-status change). Part B, standard no-check setting. It is a transfer screen and licenses no efficiency or frontier statement.
- Target claims: C-0101, C-0221 (tested); C-0124, C-0125 (reported descriptively only).
- Code change: small. The E-0130 code is reused. Changes: one panel model for all gates; G3 and G4 call `fin_stats.boot` (20,000 resamples, a fresh seed per replicate); G4 has 2,000 replicates; a G7 dry gate and a launcher refusal; the adapter is selected by an 80% lower bound.
- Depends on: none
- Inputs (the executor checks each at stage 0 and aborts if one is missing; `/SSD` and `nlp_data` paths must be verified executor-side; the repository and `nlp_data` files below were listed as existing when this was written):
  - `host/rloop/experiments/E-0130/results/manifest_eval.json` (98 held-out instances, 34 families, sha256 `fb5aa9e6…ea0dd2`), `probe_set.json` (16 mixed in-sample problems), `batch_one_group.jsonl`
  - `~/SJ/POSTECH/nlp_data/rloop_raw/E-0121/batch.jsonl` (200 traces: 79 finished, 121 capped, 2,950,366 response tokens)
  - `host/rloop/experiments/E-0102/results/`: `graded.jsonl`, `manifest.json`, `model_sha256_ref.txt`, `gen/` (the 512 stored attempts)
  - `host/rloop/experiments/E-0121/results/stage0.json` (isolation reference); E-0121 results and raw directories must stay byte-identical
  - `/SSD/huggingface/Qwen/Qwen3-4B` (not listable from the design session)
  - `poc/rft_rl_step2.py`, `poc/run_compute.py`, `poc/start_server.sh`
  - `host/rloop/experiments/E-0112/code/e0112_common.py` (validated reader) and `e0112_stats.py`
- Start from: `host/rloop/experiments/E-0130/code/`. Copy it to the new experiment's `code/` and change only:
  - `fin_stage0.py`: build one `PANEL` (the E-0130 `SIM.Panel` with the same fitted surrogate and family effect) and use it for δ_req, G3 and G4. Replace the fixed-weight `SIM.Boot` by calls to `fin_stats.boot` with a replicate-specific seed. Set the G4 replicates to 2,000 and the coverage threshold to 0.91. Solve δ_req with ≥ 4,000 simulated panels. G3 may simulate each dataset once and evaluate all c values on it.
  - New `fin_dry_gate.py` (G7) and a lane change: the `probe` and `eval` phases refuse to start unless `results/dry_gate.json` has `"pass": true`.
  - The probe-selection code: lower 80% bound through `fin_stats.mh_boot`.
  - Keep `fin_step.py`, `fin_gen.py`, `fin_common.py` and `e0130_lane.sh` otherwise unchanged. Root, raw and cache paths are derived from the new experiment directory.
- One-item command (from the repository root; `<E>` is this experiment's directory; needs 1 GPU): `RFT_BASE=/SSD/huggingface/Qwen/Qwen3-4B RL_MAXLEN=16384 RL_LR=1e-4 python host/rloop/experiments/<E>/code/fin_step.py host/rloop/experiments/<E>/results/batch_one_group.jsonl none /tmp/fin_one`. Then, with a vLLM server that has the adapter registered as `lr0.0001`: `python host/rloop/experiments/<E>/code/fin_gen.py host/rloop/experiments/<E>/results dry --model lr0.0001 --par 1`.
- Expected fields:
  - Training: adapter directories and `train_log.json` with per-trace advantage, response-token count, loss, mask sum, terminal token, and log-probability before and after, for each lr.
  - Generation: per row `token_ids`, `token_logprobs`, `usage`, `finish_reason`, `think_closed`, `F_pub`, `n_gen`, `model`, `config_fingerprint`.
  - Stage 0: `stage0.json` with `certificate_pass`, `delta_req`, the coverage per cell, and the no-clustering control coverage.
- Question (one sentence): Does one label-free finish-only update, selected on 16 in-sample problems, raise the finish rate of Qwen3-4B by at least 0.10 on 98 problems from 34 families it never saw, and at what token cost and accuracy change?

## Machine-readable predictions
Fractions are used for finish_rate and accuracy (0.10 = 10 points). U is in utility points (100·acc − 0.5·ktok; prompt and generated tokens charged). Groups in metrics.json are `base` and `fin` (the selected adapter) on the 98-problem held-out panel. These rows are point-estimate shortcuts for the engine. The interval-based classes (T, N, I) and the harm veto are defined in the decision rule below, which governs.
```predictions
- claim: C-0221
  role: win
  metric: finish_rate
  group: fin
  vs: base
  direction: above
  threshold: 0.10
  why: "A whole-panel finish-rate gain of at least 0.10 on unseen families is the decision size; it is resolvable (MDE about 0.055 from the stage-0 simulation) and is the smallest gain at which a utility gain is plausible."
- claim: C-0221
  role: kill
  metric: finish_rate
  group: fin
  vs: base
  direction: below
  threshold: 0.03
  why: "A held-out gain below 0.03 with the in-sample dose reached means the one-step update does not transfer; the interval-based version (class N) is in the decision table."
- claim: C-0221
  role: kill
  metric: accuracy
  group: fin
  vs: base
  direction: below
  threshold: -0.04
  why: "An accuracy loss of about the detectable size (4 points) vetoes a finish-only reward whatever its token saving; preservation of accuracy is not powered, so there is no accuracy win row."
- claim: C-0101
  metric: ktok
  group: fin
  vs: base
  direction: below
  threshold: 0.0
  why: "Shown, not used for the verdict: whether the update lowers thousands of generated tokens per attempt; an efficiency statement needs this below zero with an interval excluding zero."
- claim: C-0101
  metric: U
  group: fin
  vs: base
  direction: above
  threshold: 3.5
  why: "Shown, not used for the verdict: 3.5 U is the detectable utility difference; predicted ΔU is about +2 to +4.4 at m = 0.10 to 0.117, so a resolved value needs m of about 0.20."
```

## Hypotheses under test & predictions
| Hypothesis (claim id) | Predicted outcome if true | Predicted outcome if false |
|---|---|---|
| C-0221: the finish-only update is generic and transfers | Held-out m ≥ 0.10 with lower 95% bound > 0; held-out-to-in-sample log odds ratio ≥ 0.5 | Upper 95% bound of m < 0.10 with the in-sample dose reached |
| Too weak (boring) | No lr reaches the in-sample dose on the fresh probe | At least one lr does |
| Memorisation (boring) | In-sample gain large, held-out m near 0 | Held-out m ≥ 0.10 |
| Format repair (boring) | Box rate and finish rate rise, valid answers per finisher do not | Valid answers per attempt rise as well |
| C-0124 tilt vs C-0125 stop bias | Not decided here; the finish-time CDF ratio gap at 8k is about 23% (1.41 vs 1.73) with per-run SD about 0.25 (C-0226) | — |

Model: the update is a common logit shift δ of each problem's finish probability, f' = expit(logit f + δ), so m = E[f' − f] over the panel. With the family random effect (σ = 1.53 logits) the panel needs δ_req ≈ 1.27 for m = 0.10. If held-out transfer is a fraction ρ of the in-sample shift, m ≈ 0.055 at ρ = 0.5. Under C-0215 the accuracy change is ΔA ≈ 0.20·m, so ΔU is about +2 to +2.5 at m = 0.10 (+4.4 under the common-shift weighting). A held-out m with upper bound below 0.10 contradicts the claim.

## Design
- **Manipulated variable.** The adapter: frozen base versus fin. fin is the adapter from the smallest lr in {1e-4, 3e-4, 1e-3, 3e-3} whose one-sided 80% family-bootstrap lower bound of the in-sample Mantel–Haenszel log odds ratio on 16 problems × 4 fresh seeds (101–104) is ≥ δ_req. This replaces the E-0130 point-estimate rule.
- **Controlled variables.** Model sha256 equals the E-0102 reference; prompt template; temperature 0.6, top-p 0.95, top-k 20; max_tokens 16,384; thinking on; single uninterrupted requests; same vLLM build; shared fresh seeds across arms per problem (1–4 at E1, 5–8 at E2).
- **Reward (label-free, no check).** F_pub = 1 if `</think>` was emitted, the finish reason is "stop", and the text after the last `</think>` has a non-empty balanced last `\boxed{}`. No reference solution, parser or checker is used in training. Gold labels are used only offline to measure accuracy.
- **Update.** The 200-trace on-policy batch from E-0102. Advantage A = F − group mean. Loss = −Σ A·Σ_t log π / 16384 on response tokens. Gradients are accumulated over the batch, then exactly one AdamW step per lr (LoRA rank 16, alpha 32, all linear layers).
- **Strongest simple baseline.** The frozen base at the same cap, decoding, panel and seeds. It is a screen against the same-cap frozen model. The frozen 32k policy is not measured here, so no frontier claim is made; any confirmation needs a measured same-panel 32k arm.
- **Population.** 98 instances in 34 families disjoint from the 42 training families, frozen before generation. The resampling unit is the family. The probe problems are selected, so they never support a population claim.
- **Seeds / independent items.** 8 attempts per arm per problem on 98 problems in 34 families (E1 uses seeds 1–4, E2 adds 5–8). Decision size 0.10; stage-0 MDE = 2.8 × 0.0196 ≈ 0.055 (SD of m̂ at 8+8 from G3). Accuracy and utility MDEs (about 3.4 points and 3.5 U) are above their plausible effects, so they serve only as a harm veto and as descriptive summaries.
- **Stages and stopping rules (fixed in advance).**
  - **Probe.** 16 problems × 4 seeds for base and each lr (320 attempts). Select by the 80% lower bound; if none qualifies, stop as an executed manipulation failure.
  - **E1.** Base and fin, seeds 1–4, all 98 problems (about 3.3 GPU-h). Stop if ΔA ≤ −0.04 or if m̂ < c, with c = 0.05 unless the stage-0 simulation moves it within [0.04, 0.07]. Otherwise continue.
  - **E2.** Seeds 5–8 for both arms (about 3.3 GPU-h). The final analysis pools seeds 1–8 with the E1 look declared; the harm veto applies again.
- **Statistics.** Paired by problem, family-clustered bootstrap with 20,000 resamples (`fin_stats.boot`; seed 20261204 for the one real dataset), contrasts formed within each replicate. Reported: m, ΔA, Δktok (generated and prompt separately), ΔU, the Mantel–Haenszel log odds ratio, ρ, and a Pareto point per arm.
- **Known-answer tests and certificate (CPU, before any GPU job; thresholds fixed here).**
  - G1. All inputs exist and match the manifest sha256 and the 200-trace batch counts (unchanged).
  - G2. One `PANEL` (the E-0130 surrogate fits plus the family effect, ICC clamped at 0.5) feeds every gate. δ_req is solved so that the population m at a common shift is 0.10, using ≥ 4,000 simulated panels. The in-sample gain equivalent is recomputed at the new δ_req. The prediction table (m, ΔA, Δktok, ΔU at ρ ∈ {0.5, 1}) is reported under both weightings (common-shift and capped-share-weighted, C-0215). Sensitivity with ICC = 0.25 is descriptive.
  - G3. Staged certificate, 1,500 replicates, using `fin_stats.boot` with B = 20,000 and a fresh seed per replicate. It passes if the erroneous stop at m = 0.10 is ≤ 0.10, "transfers" at m = 0.10 is ≥ 0.75, "transfers" at m = 0 is ≤ 0.05, and the MDE at 8+8 is ≤ 0.09. "Transfers" means the final-look lower 95% bound of m is > 0 and the first look did not stop.
  - G4. Planted tilt (m = 0.10, resampled to the 98-instance family structure at 4+4 and 8+8) and a shuffled-label null, 2,000 replicates each, with the analysis bootstrap as in G3. Pass if the mean error is within ±0.01 of 0.10 and the coverage is ≥ 0.91 in each of the four cells. Token accounting (`usage.completion_tokens` equals `len(token_ids)`; prompt tokens constant per problem) and loss-mask integrity (200/200) are unchanged. A descriptive control reports the coverage of a problem-level bootstrap that ignores families (not a gate).
  - G5. Descriptive: tilt versus hazard-scaling finish-time CDF ratios (8k: 1.41 vs 1.73 in E-0130).
  - G6. Isolation: a scratch dry run leaves the E-0121 and E-0130 results and raw directories byte-identical; a mismatched fingerprint is refused; the launcher refuses without `certificate_pass: true`.
  - G7 (GPU dry gate, after training and before the probe). Run `dry10` for base and `lr0.0001`. Pass if all 20 rows have `completion_tokens == len(token_ids) == len(token_logprobs)`, `F_pub` recomputed from the text equals the stored value, prompt tokens are equal for each problem across the two models, the response `model` field equals the requested adapter name, and each row's config fingerprint matches. Also, after the step, the summed log-probability of F = 1 training traces rises and that of F = 0 traces falls for each retained lr. Results go to `results/dry_gate.json`. The probe and eval phases refuse to start unless it has `"pass": true`.
  - Stage 0 is run once with fixed seeds. It is not rerun with other seeds to pass a gate.
  - A correct design is expected to pass G4 with probability about 0.999; every other gate has a margin of many SE.

## Metrics
- **Primary (decision):** m with its interval; the in-sample log odds ratio and its 80% lower bound per lr; the held-out log odds ratio and ρ.
- **Primary (goal, descriptive below m = 0.20):** ΔA, Δktok, ΔU, a Pareto point per arm, active-parameter tokens (equal across arms). Deployment utility is reported separately from development spend (all probes, dry runs and evaluation generation for both arms); the historical 7.7M E-0102 training-rollout tokens are shown on their own line.
- **Secondary:**
  - the unconditional finish-time CDF at 4k, 8k, 12k and 16k (fin/base ratio);
  - held-out f_x, p_x, g_x from the base arm, compared with the surrogate;
  - finished-answer validity from the validated reader (offline);
  - a format-repair audit of 40 finished fin and 40 finished base answers, graded by the executor;
  - junk-box categories and finish-reason and truncation counts.

## Decision rule (one exhaustive table; no claim-status change from a pilot)
Classes at a look: **T** (transfer resolved) = m̂ ≥ 0.10 and 95% lower bound > 0. **N** (no transfer at decision size) = 95% upper bound < 0.10. **I** (imprecise) = anything else. **Harm** = ΔA point estimate ≤ −0.04.

| Outcome | Interpretation | Claim status change | Next stage |
|---|---|---|---|
| Technical gate fails (stage-0 gate G1–G6, dry gate G7, checkpoint hash, loss mask, NaN loss, server or generation failure) | Infeasible: could not be run as designed | none | D: fix and rerun; nothing about C-0221 learned |
| Probe runs, no lr has an 80% lower bound ≥ δ_req | Executed manipulation failure: one step at these learning rates does not reach the required dose; C-0221 untested | none | D: multi-step on-policy design (5–10 steps, fresh rollouts) |
| E1 Harm | The finish gain is bought with accuracy; the premature-answering reading is favoured | none (flag for gate) | P: reward with a term against early closure |
| E1 m̂ < c (no Harm) and upper bound < 0.10 | Falsified at the decision size: the one-step update does not transfer | none (flag for gate) | P: multi-step or in-family training, or park C-0124 and C-0125 |
| E1 m̂ < c (no Harm) and upper bound ≥ 0.10 | Stopped for futility but imprecise | none | A: size a follow-up from the realised spread |
| E1 continues; final class N | Falsified at the decision size | none (flag for gate) | P: as above |
| Final class I | Imprecise | none | A: size the follow-up from realised spread |
| Final class T, no Harm, m < 0.20, Δktok upper bound < 0 | Transfers with measured token savings; ΔU below detectable | none | P: multi-step to raise m; matched-bias arm only if m ≥ 0.25 |
| Final class T, no Harm, Δktok not resolved below 0 | Transfers, but no efficiency statement is licensed | none | P: multi-step with a token endpoint |
| Final class T, no Harm, m ≥ 0.20 and ΔU > 0 resolved | Worth confirming against a measured same-panel frozen 32k arm | none (pilot) | confirm tier |
| Final class T and Harm | Transfer exists but costs accuracy | none (flag for gate) | P: reward with an anti-early-closure term |
| Held-out ρ > 1 | Stronger transfer than a common logit shift; not evidence against a tilt | none | A: inspect finished lengths and validity before any mechanism claim |

## Budget
- Max GPU-hours: 10. Planned: training with four lrs and log-probability checks about 0.8; G7 dry gate about 0.2; in-sample probe about 1.4; E1 about 3.3; E2 about 3.3; total about 9.0, at about 3.5M generated tokens per GPU-h (E-0102's rate). Stop paths: about 2.4 GPU-h if the probe fails, about 5.7 GPU-h if E1 stops. These are my arithmetic. Stage-0 CPU: about 0.5 CPU-h (Slurm CPU, sharded if needed).
- Max wall-clock: 8 hours on 2–4 gpu-server lanes or Slurm GPUs. Lanes stop servers and delete caches and optimizer states on exit, each with its own cache.

## Pseudocode
```
stage0 (CPU): check inputs; fit surrogates; build one PANEL (family effect included); solve delta_req on PANEL;
              G3 staged simulation and G4 coverage with fin_stats.boot (B=20000, replicate-specific seed);
              G5 descriptive; G6 isolation; write certificate_pass; abort if any gate fails (no reroll)
train  (1 GPU): one-item command; fin_step.py on batch.jsonl with RL_LR_LIST=1e-4,3e-4,1e-3,3e-3; check sha256, loss mask, log-prob direction per lr
dry gate (G7): fin_gen.py dry10 for base and lr0.0001; fin_dry_gate.py -> results/dry_gate.json; lane refuses probe/eval unless pass
probe  (1-2 GPU): fin_gen.py probe for base and each lr (16 problems x seeds 101-104);
                  select smallest lr whose 80% lower bound of the MH log odds ratio >= delta_req, else STOP (manipulation failure)
E1 (lanes): fin_gen.py eval for base and fin, seeds 1-4, 98 problems; paired m, dA, dktok, dU; STOP on Harm or m_hat < c
E2 (lanes): seeds 5-8 for both arms; final analysis on seeds 1-8
grade (CPU, offline): validated reader + forked checker; format-repair audit sample
analysis: family-clustered bootstrap 20k; metrics.json groups {base, fin}; held-out MH log odds ratio and rho; held-out f_x, p_x, g_x vs surrogate
cleanup: stop servers, delete caches and optimizer states; keep adapters, rows and train_log.json
```
