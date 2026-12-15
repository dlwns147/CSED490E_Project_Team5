# Preregistration — FINUP-5: KL-dosed one-step finish update of Qwen3-4B, measured by exact importance reweighting (redesign of E-0144)

- Type: discriminative (pilot tier; no claim-status change). Part B, standard no-check setting. It is a mechanism screen and licenses no efficiency or frontier statement.
- Target claims: C-0259, C-0260, C-0261 (stage 1); C-0256, C-0257 (stage 1, secondary); C-0221 (stage 2 only); C-0258 (revised by the result); C-0101 (descriptive).
- Code change: new (the reweighting evaluator `fin_is.py`, the dosing script `fin_dose.py` and the power simulation `fin_is_power.py`; the rest is small edits)
- Size:
  - Unit of analysis: 16 in-sample problems (13 families), 256 new base traces (seeds 105–120), problem- and family-clustered bootstrap.
  - Effect: decision size δ=0.95 logits (0.75 of the stage-0 requirement 1.27).
  - Noise (analytic, assuming log-weights Gaussian with mean −κ and variance 2κ): SE(δ̂) ≈ 0.15 at κ=0.3 and ≈ 0.25 at κ=0.6, so MDE(δ) ≈ 2.8×SE = 0.42–0.70 logits, below the decision size.
  - The realised values replace these in gate G8 before any decision. If G8 fails, extend to 512 traces; if it still fails, the run is infeasible.
  - Stage 2 (conditional): 98 held-out problems in 34 families × 8 seeds, SD(m̂) ≈ 0.03 (stage-0 generation SD 0.0195 inflated by the weight spread), MDE ≈ 0.085 against decision size 0.10.
  - Accuracy and U MDEs exceed their plausible effects, so they are descriptive.
- Depends on: none
- Inputs (verified to exist now, except the executor-side items):
  - `~/SJ/POSTECH/nlp_data/rloop_raw/E-0144/batch.jsonl` (200 training traces: 79 finished, 121 capped)
  - `.../E-0144/adapters/` (`lr1e-05`, `lr3e-05`, `lr0.0001`, `lr0.0003`, `lr0.001`, `shuf1e-05`, `shuf3e-05`, `shuf0.0001`, `shuf0.0003`, `shuf0.001`, `train_log.json`)
  - `.../E-0144/gen/base/` (64 base rows, 16 problems × seeds 101–104, with `token_ids`, `token_logprobs`, `prompt_token_ids_local`), `.../E-0144/gen/lr0.0001/` (adapter rows), `.../E-0144/gen/bias2.5/`
  - `host/rloop/experiments/E-0144/code/` (`fin_common.py`, `fin_step.py`, `fin_gen.py`, `fin_stats.py`, `fin_grade.py`, `fin_stage0.py`, `fin_sim.py`) and `.../E-0144/results/` (`stage0.json`, `manifest_eval.json`, `probe_set.json`, `probe.json`, `train_log.json`)
  - Executor-side: `/SSD/huggingface/Qwen/Qwen3-4B` and the E-0102 manifest that `fin_gen.py` reads for probe problem texts (both used unchanged by E-0144)
- Start from: copy `host/rloop/experiments/E-0144/code/` into this experiment's `code/`.
  - `fin_step.py` → `fin_dose.py`: save per-trace gradients (real advantages, fixed-seed shuffles and halves are then linear combinations), build the Adam-sign, plain-gradient and random-sign directions, and set the scale by a secant on the 64 existing base traces.
  - `fin_gen.py`: unchanged, used for new base traces (`--model base --seeds 105-120`) and the bias control.
  - The three stage-0 files must stay byte-identical (hashes `31cd3970…`, `cc206563…`, `f19a3f54…`); `fin_stats.boot` is reused.
- One-item command (from the repository root; `<E>` is this experiment's directory; 1 GPU): `RFT_BASE=/SSD/huggingface/Qwen/Qwen3-4B python host/rloop/experiments/<E>/code/fin_is.py --adapter ~/SJ/POSTECH/nlp_data/rloop_raw/E-0144/adapters/lr1e-05 --rows ~/SJ/POSTECH/nlp_data/rloop_raw/E-0144/gen/base --ids croatian-2023-5__g4 --seeds 101 --out /tmp/is_one`
- Expected fields: per trace `log_w`, per-token log-ratio sum, `n_tokens`, number of tokens outside the base support, `F_pub`, `think_closed`; per arm `delta_logodds`, `kl_fresh`, `ess`, `eta`, E′[accuracy], E′[generated tokens]; `is_gates.json` (K1–K5, G8).
- Question (one sentence): On 256 fresh base traces of the 16 probe problems, does any one-step update from the 200 finish-reward traces with fresh-trace KL at most 0.6 nats raise the finish log-odds by at least 0.95 more than its label-shuffled twin, or is every such update below that size (noise-limited)?

## Machine-readable predictions
Each metric holds one pooled number per group. `real_k_le_0.6` = every real arm (Adam-sign at lr 1e-5/3e-5/1e-4 as existing adapters, plus plain-gradient and conditional Adam-targeted arms) with fresh-trace KL at most 0.6 nats; the metric is the maximum over those arms.
```predictions
- claim: C-0259
  role: win
  metric: delta_logodds_max
  group: real_k_le_0.6
  direction: above
  threshold: 0.95
  why: "A real update at most 0.6 nats from the base policy shifts the finish log-odds by at least the decision size, so finish-only updating is dose-limited, not noise-limited."
- claim: C-0260
  role: kill
  metric: delta_ub95_max
  group: real_k_le_0.6
  direction: below
  threshold: 0.95
  why: "Every real arm at most 0.6 nats from base has a 95% upper bound on its finish shift below the decision size: the 200-trace one-step finish update is noise-limited, and C-0259 fails as worded."
- claim: C-0256
  metric: delta_real_minus_shuffled
  group: real_k_le_0.6
  direction: above
  threshold: 0.5
  why: "Shown, not used for the verdict: the label-driven part of the shift must exceed its shuffled twin at matched KL by at least 0.5 logits."
- claim: C-0261
  metric: kl_fresh
  group: adam_lr1e-05
  direction: below
  threshold: 0.5
  why: "Shown, not used for the verdict: below 0.5 nats on fresh traces (against 1.58 in-sample) means the in-sample KL was inflated."
- claim: C-0257
  metric: eta
  group: bias
  direction: above
  threshold: 0.35
  why: "Shown, not used for the verdict: stop bias counts as the minimal-KL finish shift only if its efficiency reaches the optimal-tilt level."
```

## Hypotheses under test & predictions
| Hypothesis | Predicted outcome if true | Predicted outcome if false |
|---|---|---|
| C-0259 dose-limited | Some real arm with κ̂ ≤ 0.6 has δ̂ ≥ 0.95 (80% lower bound > 0) and real − shuffled ≥ 0.5 | All such arms have 95% upper bound of δ < 0.95 |
| C-0260 noise-limited (rival) | Both directions: η ≤ 0.05, δ̂ ≤ 0.36 at κ=0.3, ≈ 0.5 at κ=0.6, shrinking as √κ | Some arm has δ̂ ≥ 0.95 |
| C-0261 in-sample KL inflated | κ_fresh(lr 1e-5 adapter) < 0.5 against 1.58 in-sample | κ_fresh ≥ 1.2 |
| Generic perturbation (boring) | Shuffled and random-sign twins shift as much as the real arm | Real exceeds shuffled by ≥ 0.5 |
| Estimator bias (boring) | The null, numerics or end-to-end gates fail: the run is infeasible, not a null | All gates K1–K5 pass |
| Selection (boring) | The 16 problems were chosen for mixed outcomes, so gains here never support a population claim | Stage 2 held-out transfer decides |

Model. Importance identity: with w = q′(τ)/q(τ) over the sampling distributions (temperature 0.6, top-k 20, top-p 0.95) of the updated and base policies, P′(F=1)=E_q[w·1{F=1}] and κ=E_q[−log w] (KL(p‖p′)). Floor: κ ≥ ½P(1−P)δ² (0.111 nats at P=0.375, δ=0.95). Efficiency: η = P(1−P)δ²/(2κ). The log-odds shift δ̂ is the MH-pooled log odds ratio between the reweighted pseudo-counts n_j·P′_j and the empirical n_j·P_j.

## Design
- **Manipulated variable.**
  - Direction and size of the one-step update from the 200-trace gradient.
  - Existing Adam-sign adapters: lr 1e-5, 3e-5, 1e-4 and their shuffled twins; lr 3e-4 and 1e-3 are reported with ESS only.
  - New plain-gradient direction (−t·g/‖g‖ on the B matrices) at κ̂ ≈ 0.3 and 0.6, real and shuffled.
  - Conditional Adam-targeted arm at κ̂ ≈ 0.3 by the quadratic law lr = 1e-5·√(0.3/κ_fresh) if the lr-1e-5 adapter has κ_fresh > 0.6.
  - Random-sign null: the Adam arm's per-entry magnitudes with random signs, 2 draws at κ ≈ 0.3.
  - Stop-bias curve: bias b ∈ {1, 2.5, 4, 6} on `</think>`, no training.
- **Controlled variables.** Model hash equal to the E-0102 reference; prompt template, thinking on; sampling and cap as E-0144; seeds 105–120 disjoint from the training batch and from calibration seeds 101–104; HF forward in float32 logits, no adapter merging.
- **Reward (label-free, no check).** F_pub as E-0144. Gold labels only offline, for the accuracy summary.
- **Dose calibration.** On the 64 existing base traces (seeds 101–104), a secant on κ̂; evaluation uses only the 256 new traces, so dose and outcome use disjoint traces.
- **Strongest simple baselines.**
  - Frozen base at the same cap.
  - The shuffled twin and the random-sign twin at matched κ̂ (tuning-matched).
  - The zero-training stop-bias arm at matched κ̂, scored by the same reweighting.
- **Statistics.** Per-problem self-normalised weights; unnormalised estimate as sensitivity; bootstrap by family (13 clusters) with `fin_stats.boot`, plus a trace-level bootstrap; the larger SE decides. An arm needs ESS ≥ 40 of 256, otherwise it is read as imprecise, never as a null.
- **Known-answer tests and gates (thresholds fixed here).**
  - **K1 identity.** A zero-update adapter gives |log w| < 1e-3 on 20 traces and the reweighted rate equals the empirical rate.
  - **K2 planted tilt (CPU).** Reweighting stored traces by w = e^{0.95F}/mean recovers δ = 0.95 within its bootstrap interval.
  - **K3 numerics.** Over 40 base traces, mean |HF − vLLM| per-token raw log-probability < 0.02 nats, and < 0.5% of sampled tokens fall outside the HF base support.
  - **K3b adapter numerics.** On 20 stored traces of the lr 1e-4 adapter, mean |HF − vLLM| ≤ 1.5× the base value + 0.005.
  - **K4 end to end.** Choose the smallest b with an IS-predicted `think_closed` shift ≥ 0.15 and ESS ≥ 40. Generate 64 attempts (16 problems, seeds 101–104) with bias b. Predicted and generated `think_closed`, F_pub and mean tokens agree within 2 combined SEs.
  - **K5 null.** Both random-sign draws have |δ̂| ≤ 2 SE.
  - **G8 power (CPU).** Simulate the full rule from the 64-trace F structure with log-normal weights at the calibrated variance. Pass if P(win-class | δ=0.95) ≥ 0.8, P(kill-class | η=0.02) ≥ 0.7 and P(win-class | δ ≤ 0.36) ≤ 0.05.
  - **Stage-0 reuse.** Manifest hash fb5aa9e6… and the three code hashes unchanged.
- **Stages.** Stage 1a: new base traces, K1–K3b, then the existing-adapter arms. Stage 1b: gradient with per-trace storage, secant, new arms, K4, K5, G8. Stage 2 runs only on a stage-1 win: generate base on the 98 held-out problems (seeds 1–8), reweight the selected real and shuffled adapters (family-clustered), plus a generation check of the selected adapter on the 16 probe problems (8 seeds) against the reweighted prediction.

## Metrics
- Primary: δ̂, κ̂ (fresh), η̂, ESS per arm; real − shuffled; the maximum and its 95% upper bound over arms at κ̂ ≤ 0.6.
- Secondary (descriptive):
  - E′[accuracy], E′[generated tokens], prompt plus generated ktok and U = 100·acc − 0.5·ktok against base (in-sample selected problems; never a population claim).
  - Split-half cosine of the stored per-trace gradient halves.
  - η of the stop-bias arms.
  - Stage 2: held-out m, ρ = held-out/in-sample log-odds ratio, ΔA, ΔU.

## Decision rule (outcome → next action)
Win class W: some real arm with κ̂ ≤ 0.6, ESS ≥ 40, δ̂ ≥ 0.95 with one-sided 80% lower bound > 0, and real − shuffled ≥ 0.5 with 80% lower bound > 0. Kill class N: every real arm with κ̂ ≤ 0.6 and ESS ≥ 40 has 95% upper bound of δ < 0.95. Imprecise class I: anything else.

| Outcome | Interpretation | Claim status change | Next stage |
|---|---|---|---|
| Any of K1–K3b, K5 or G8 fails | Infeasible: the estimator or its power cannot be trusted | none | D: fix numerics (fp32 adapter path) or enlarge |
| K4 fails but K1–K3b pass | Sampler-path mismatch; reweighted predictions untrusted | none | D: fix the sampler replica |
| Stage 1 W, shuffled matches real | Generic-perturbation reading | none | P: lower-variance update |
| Stage 1 W with label specificity | Dose-limited; C-0259 supported pending gate | flag for gate | Stage 2, then A |
| Stage 1 N | Noise-limited at one step and 200 traces | flag C-0259 refuted, C-0260 supported at the gate | P: size a batch or multi-step design from η̂ (about 3,500 traces if η is 0.02) or park C-0124/C-0125 |
| Stage 1 I | Imprecise | none | A: extend to 512 traces |
| κ_fresh(lr 1e-5) < 0.5 | In-sample KL inflated | flag C-0261 supported, C-0258 revised | all future doses set on fresh traces |
| κ_fresh(lr 1e-5) ≥ 1.2 | In-sample KL a fair dose measure | flag C-0261 refuted | none |
| Stage 2 class T (m̂ ≥ 0.10, lower 95% bound > 0), ΔA > −0.04 | Transfers | none (pilot) | P: confirm against frozen 32k and bias baseline |
| Stage 2 class N (upper bound < 0.10) | Falsified at decision size | flag C-0221 | P: park |

## Budget
- Max GPU-hours: 14. Planned stage 1 about 5.7: base generation 1.1, gradient pass 0.6, calibration 0.5, up to 14 adapter reweighting passes about 2.8, base logits and bias curve 0.2, K4 generation 0.3, gates 0.2. Contingency +1.1 for 512 traces. Stage 2 about 5.7 (conditional): held-out base generation 3.3, two reweighting passes 1.2, base pass 0.6, generation check 0.6.
- Max wall-clock: 8 hours on 2 gpu-server lanes. Lanes delete caches and per-trace gradients (about 26 GB) on exit, keeping adapters, rows and logs.

## Pseudocode
```
check inputs and stage-0 hashes; run K2 and G8 (CPU); abort or extend if G8 fails
gen base seeds 105-120 on the 16 probe problems -> 256 new traces (fin_gen.py)
K1, K3, K3b on stored rows; base forward once -> cached log q (also bias curves)
1a: for adapter in existing (lr1e-5, 3e-5, 1e-4, shuffled twins): forward -> log w -> delta, kappa, ESS
1b: fin_dose.py: per-trace grads -> plain-gradient and random-sign directions, secant on seeds 101-104
    -> adapters at kappa 0.3/0.6 (real, shuffled) -> forward -> delta, kappa, ESS; K5
    K4: bias b by prediction, generate 64 attempts, compare with reweighted prediction
fin_is_analysis.py: classes W / N / I, metrics.json, grade base traces offline for E'[acc], E'[tokens]
if W: stage 2 (held-out base seeds 1-8, reweight selected real + shuffled, generation check)
cleanup: stop servers, delete caches and per-trace gradients
```
