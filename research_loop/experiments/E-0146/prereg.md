# Preregistration — FINUP-6: KL-dosed one-step finish update of Qwen3-4B with a power-consistent decision rule (redesign of E-0145)

- Type: discriminative (pilot tier; no claim-status change). Part B, standard no-check setting. It is a mechanism screen and licenses no efficiency or frontier statement.
- Target claims: C-0259, C-0260, C-0261 (stage 1); C-0256, C-0257 (secondary); C-0262 (design); C-0258 (revised by the result); C-0101 (descriptive).
- Code change: small (the reweighting evaluator `fin_is.py` and the dosing script `fin_dose.py` are still to be written, as in E-0145; the new part is the rule in `fin_is_power.py` and `fin_analysis.py`)
- Size:
  - Unit: 16 in-sample problems (13 families), 256 new base traces (seeds 105–120), extended to 512 (seeds 105–136) if the G8′ ladder requires it. Bootstrap clustered by problem and by family; the larger SE is used.
  - Effect: design effect δ*=0.95 logits (0.75 of the stage-0 requirement 1.27); null reference δ0=0.36.
  - Noise (stored E-0145 simulation): SE(δ̂) = 0.11 (κ=0.3) and 0.18 (κ=0.6) at 256 traces; 0.08 and 0.12 at 512. MDE ≈ 2.8×SE = 0.31–0.50 at 256 and 0.22–0.34 at 512, below δ*.
  - Analytic power (normal approximation, not yet simulated): see Gates, G8′.
  - Accuracy and U have MDEs larger than their plausible effects here, so they are descriptive only.
- Depends on: none
- Inputs (existence of the first group was verified by E-0145's G8 run reading `gen/base`; the others were listed in the E-0145 prereg; the executor re-checks all at pre-flight):
  - `~/SJ/POSTECH/nlp_data/rloop_raw/E-0144/batch.jsonl` (200 training traces: 79 finished, 121 capped)
  - `.../E-0144/adapters/` (`lr1e-05`, `lr3e-05`, `lr0.0001`, `shuf1e-05`, `shuf3e-05`, `shuf0.0001`, `train_log.json`)
  - `.../E-0144/gen/base/` (64 base rows: 16 problems × seeds 101–104, with `token_ids`, `token_logprobs`, `prompt_token_ids_local`), `.../E-0144/gen/bias2.5/`
  - `host/rloop/experiments/E-0145/code/` (the E-0144 code plus `fin_is_power.py`) and `host/rloop/experiments/E-0145/results/` (`is_power.json`, `probe_set.json`, `stage0.json`, `manifest_eval.json`)
  - Executor-side: `/SSD/huggingface/Qwen/Qwen3-4B` and the E-0102 manifest that `fin_gen.py` reads for probe problem texts
- Start from: copy `host/rloop/experiments/E-0145/code/` into this experiment's `code/`.
  - `fin_is_power.py`: replace the win line with the rule below, add four eligible arms sharing the same traces, the generic-perturbation cell, and a rung ladder; see G8′.
  - `fin_step.py` → `fin_dose.py`: save per-trace gradients and set the scale by a secant on the 64 existing base traces.
  - `fin_gen.py`: unchanged, used for new base traces.
  - The three stage-0 files stay byte-identical (hashes `31cd3970…`, `cc206563…`, `f19a3f54…`).
- One-item command (repository root, 1 GPU, after `fin_is.py` is written): `RFT_BASE=/SSD/huggingface/Qwen/Qwen3-4B python host/rloop/experiments/<E>/code/fin_is.py --adapter ~/SJ/POSTECH/nlp_data/rloop_raw/E-0144/adapters/lr1e-05 --rows ~/SJ/POSTECH/nlp_data/rloop_raw/E-0144/gen/base --ids croatian-2023-5__g4 --seeds 101 --out /tmp/is_one`; the CPU gate runs alone first: `python host/rloop/experiments/<E>/code/fin_is_power.py`
- Expected fields: per trace `log_w`, `n_tokens`, tokens outside the base support, `F_pub`, `think_closed`, finish reason; per arm `delta_hat`, `se`, `delta_lb80`, `delta_ub95`, `kl_fresh`, `ess`, `eta`, E′[accuracy], E′[generated tokens]; `is_gates.json` (K1–K5, G8′ with the rung used).
- Question (one sentence): On 256 (or 512) fresh base traces of the 16 probe problems, does some one-step update from the 200 finish-reward traces with fresh-trace KL at most 0.6 nats raise the finish log-odds by a certified amount of at least 0.55 logits more than its label-shuffled twin, or does every such update stay below 0.75?

## Machine-readable predictions
`eligible_real` = the real arms named below (Adam-sign at lr 1e-5, 3e-5, 1e-4 as existing adapters, plain-gradient at κ̂≈0.3 and 0.6) whose fresh-trace KL is at most 0.6 nats and whose ESS is at least 40; at most four arms are eligible. Each metric is the maximum over these arms.
```predictions
- claim: C-0259
  role: win
  metric: delta_lb80_max
  group: eligible_real
  direction: above
  threshold: 0.55
  why: "Some real update within 0.6 nats of the base policy has an 80% lower bound on its finish log-odds shift of at least 0.55, so a single step from 200 traces is not noise-limited at that size."
- claim: C-0259
  role: kill
  metric: delta_ub95_max
  group: eligible_real
  direction: below
  threshold: 0.75
  why: "Every eligible real update has a 95% upper bound on its finish shift below 0.75 logits (against the design effect 0.95): the one-step finish update is noise-limited at this size and C-0260 is supported."
- claim: C-0256
  metric: delta_real_minus_shuffled
  group: eligible_real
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
| Hypothesis (claim id) | Predicted outcome if true | Predicted outcome if false |
|---|---|---|
| C-0259 dose-limited (the step can reach a useful shift; the dose was the issue) | Some eligible real arm has δ̂ − 0.8416·SE ≥ 0.55 and real − shuffled ≥ 0.5 | Every eligible arm has δ̂ + 1.645·SE < 0.75 |
| C-0260 noise-limited (rival) | η ≤ 0.05; δ̂ ≈ 0.36 at κ=0.3 and ≈ 0.5 at κ=0.6, growing as √κ | Some arm's lower bound is ≥ 0.55 |
| C-0261 in-sample KL inflated | κ_fresh(lr 1e-5) < 0.5, against 1.58 in-sample | κ_fresh ≥ 1.2 |
| Generic perturbation (boring) | The shuffled and random-sign twins shift as much as the real arm | Real exceeds shuffled by ≥ 0.5 |
| Estimator bias (boring) | K1–K5 or G8′ fail: infeasible, not a null | All gates pass |
| Selection (boring) | The 16 problems were chosen for mixed outcomes; gains never support a population claim | Not testable here |

Model. Importance identity: with w = q′(τ)/q(τ) over the sampling distributions (temperature 0.6, top-k 20, top-p 0.95) of the updated and base policies, P′(F=1) = E_q[w·1{F=1}] and κ = E_q[−log w]. Floor: κ ≥ ½·P(1−P)·δ², which is 0.111 nats at P=0.375 and δ=0.95. Efficiency: η = P(1−P)·δ²/(2κ). Prediction that can fail: under C-0260 the eligible arms have η ≤ 0.05, i.e. δ̂ ≤ 0.36 at κ=0.3; under C-0259 some arm has δ̂ ≥ 0.55 + 0.84·SE.

## Design
- **Manipulated variable.** The direction and size of the one-step update from the 200-trace gradient.
  - Existing Adam-sign adapters at lr 1e-5, 3e-5, 1e-4, each with its shuffled twin (lr 3e-4 and 1e-3 are dropped).
  - New plain-gradient direction (−t·g/‖g‖ on the B matrices) at κ̂≈0.3 and 0.6, real and shuffled.
  - Random-sign null: the Adam arm's per-entry magnitudes with random signs, 2 draws at κ≈0.3.
  - Stop-bias curve: bias b ∈ {1, 2.5, 4, 6} on `</think>`, no training.
- **Controlled variables.** Model hash equal to the E-0102 reference; prompt template, thinking on; sampling and cap as E-0144; seeds 105+ disjoint from the training batch and from calibration seeds 101–104; HF forward in float32 logits, no adapter merging.
- **Reward (label-free, no check).** F_pub as in E-0144 (normal stop with a closed thinking block). Gold labels are used only offline, for the accuracy summary.
- **Dose calibration.** A secant on κ̂ on the 64 existing base traces (seeds 101–104). Evaluation uses only the new traces, so dose and outcome use disjoint traces.
- **Strongest simple baselines.**
  - The frozen base at the same cap.
  - The shuffled and random-sign twins at matched κ̂.
  - The zero-training stop-bias arm at matched κ̂, scored by the same reweighting.
- **Statistics.** Per-problem self-normalised weights; the estimator is the Mantel–Haenszel pooled log odds ratio. SE is the larger of the trace-level and family-level bootstrap. An arm needs ESS ≥ 40, otherwise it is imprecise, never a null.
- **Rule.** W (win class), N (kill class) and I (imprecise) are defined in the decision table. All thresholds are fixed here, and the ladder below is the only permitted change.
- **Known-answer tests and gates.**
  - **K1 identity.** A zero-update adapter gives |log w| < 1e-3 on 20 traces.
  - **K2 planted tilt (CPU).** Reweighting the stored traces by exp(0.95F) per problem recovers δ=0.95. A second plant at 0.36 must be classified as not-W.
  - **K3 numerics.** Over 40 base traces, mean |HF − vLLM| per-token log-probability < 0.02 nats, and < 0.5% of sampled tokens fall outside the HF base support.
  - **K3b adapter numerics.** On 20 stored traces of the lr 1e-4 adapter, mean |HF − vLLM| ≤ 1.5× the base value + 0.005.
  - **K4 end to end.** Choose the smallest b with an IS-predicted `think_closed` shift ≥ 0.15 and ESS ≥ 40. Generate 64 attempts with bias b. Predicted and generated `think_closed`, F_pub and mean tokens agree within 2 combined SEs.
  - **K5 null.** Both random-sign draws have |δ̂| ≤ 2 SE.
  - **G8′ power (CPU, before any GPU job).** Simulate the full rule with 4 eligible arms sharing the F draw and with independent log-normal weight noise at the calibrated variance, 2000 replicates per cell, at κ ∈ {0.3, 0.6}. Pass iff all four hold:
    1. P(W | δ=0.95) ≥ 0.8;
    2. P(any arm W | all four arms at δ=0.36) ≤ 0.05;
    3. P(N | η=0.02) ≥ 0.7;
    4. P(W | real and shuffled both shifted by 0.95) ≤ 0.05.
  - **G8′ ladder (fixed in advance, no other tuning).** Rung 1: cutoff 0.55 with 256 traces. Rung 2: cutoff 0.55 with 512. Rung 3: cutoff 0.65 with 512. Run the first rung that passes; if none passes, the run is infeasible and the design returns to D with more problems.
- **Stages.** Stage 1a: new base traces, K1–K3b, then the existing-adapter arms. Stage 1b: gradient with per-trace storage, secant, new arms, K4, K5. Stage 2 (held-out problems) is not part of this experiment and is preregistered separately if the outcome is W.

## Metrics
- Primary: δ̂, SE, 80% lower and 95% upper bounds, κ̂ (fresh), η̂, ESS per arm; real − shuffled; the maximum of the lower and upper bounds over eligible arms.
- Secondary (descriptive, selected problems, never a population claim):
  - E′[accuracy], E′[generated tokens], and U = 100·acc − 0.5·ktok against base, with prompt and generated tokens charged.
  - Finish reasons and truncation counts of the reweighted traces.
  - Split-half cosine of the per-trace gradient halves.
  - η of the stop-bias arms.

## Decision rule (outcome → next action)
W (win): some eligible real arm has ESS ≥ 40, δ̂ − 0.8416·SE ≥ 0.55, real − shuffled ≥ 0.5 with an 80% lower bound above 0. N (kill): no W, and every eligible real arm has ESS ≥ 40 and δ̂ + 1.645·SE < 0.75. I: anything else.

| Outcome | Interpretation | Claim status change | Next stage |
|---|---|---|---|
| Any of K1–K3b, K5 or G8′ fails | Infeasible: the estimator or its power cannot be trusted | none | D: fix numerics or enlarge the problem set |
| K4 fails but K1–K3b pass | Sampler-path mismatch; reweighted predictions untrusted | none | D: fix the sampler replica |
| W and shuffled matches real | Generic-perturbation reading | none | P: lower-variance update |
| W with label specificity | A finish shift of at least 0.55 logits is reachable within 0.6 nats | flag C-0259 supported (shift ≥ 0.55) at the gate | P: stage-2 held-out transfer prereg, then A |
| N | Noise-limited at one step and 200 traces | flag C-0259 refuted, C-0260 supported at the gate | P: size a multi-step or larger-batch design from η̂, or park the C-0124/C-0125 line |
| I at 256 traces | Imprecise | none | A: extend to 512 traces |
| I at 512 traces | A modest shift between 0.55 and 0.75 cannot be separated | none | P: size the next step from the measured η̂ |
| κ_fresh(lr 1e-5) < 0.5 | In-sample KL inflated | flag C-0261 supported, C-0258 revised | all future doses set on fresh traces |
| κ_fresh(lr 1e-5) ≥ 1.2 | In-sample KL is a fair dose measure | flag C-0261 refuted | none |

## Budget
- Max GPU-hours: 9.5. Stage 1 at 256 traces is about 5.3: base generation 1.1, gradient pass 0.6, calibration 0.5, up to 12 adapter reweighting passes about 2.4, base logits and bias curve 0.2, K4 generation 0.3, gates 0.2. The 512-trace rung adds about 3.5 (generation 1.1, reweighting 2.4). The CPU gate G8′ takes minutes and 0 GPU-hours.
- Max wall-clock: 8 hours on 2 gpu-server lanes. Lanes delete caches and per-trace gradients (about 26 GB) on exit, keeping adapters, rows and logs.

## Pseudocode
```
check inputs and stage-0 hashes
run K2 (planted 0.95 and 0.36) and G8' (CPU) over the ladder; abort as infeasible if no rung passes; fix n from the first passing rung
gen base seeds 105-120 (or 105-136) on the 16 probe problems (fin_gen.py)
K1, K3, K3b on stored rows; base forward once -> cached log q (also bias curves)
1a: for adapter in existing (lr1e-5, 3e-5, 1e-4, shuffled twins): forward -> log w -> delta, SE, kappa, ESS
1b: fin_dose.py: per-trace grads -> plain-gradient and random-sign directions, secant on seeds 101-104
    -> adapters at kappa 0.3/0.6 (real, shuffled) -> forward; K5; K4: bias b by prediction vs generated
fin_analysis.py: classes W / N / I, metrics.json (delta_lb80_max, delta_ub95_max), grade base traces offline for E'[acc], E'[tokens]
cleanup: stop servers, delete caches and per-trace gradients
```
