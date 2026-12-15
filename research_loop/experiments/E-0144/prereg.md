# Preregistration — FINUP-4: dose-corrected, label-controlled one-step finish-only LoRA update of Qwen3-4B (redesign of E-0135)

- Type: discriminative (pilot tier; no claim-status change). Part B, standard no-check setting. It is a transfer screen and licenses no efficiency or frontier statement.
- Target claims: C-0221, C-0256, C-0257 (tested); C-0101, C-0124, C-0125 (descriptive only).
- Code change: small
- Size: Probe: 16 in-sample problems × 4 seeds per arm, 64 attempts per arm. Assumed SE of the log odds ratio is 0.35–0.5 (binomial arithmetic, replaced by the G8 simulation before any GPU job). Decision size is 0.95 logits against a null of 0, so power is 76–87% and the false-positive rate is 0.3–2%. Held-out: 98 problems in 34 families, 8+8 attempts, SD of the finish-rate difference 0.0196 (from stage-0 G3), so MDE = 2.8 × 0.0196 ≈ 0.055 against decision size 0.10 (powered). Accuracy and U MDEs (≈ 3.4 points, ≈ 3.5 U) exceed their plausible effects, so they serve only as a harm veto and as descriptive summaries.
- Depends on: none
- Inputs (all verified to exist at design time except those marked executor-side):
  - `host/rloop/experiments/E-0135/results/`: `stage0.json` (certificate_pass true, δ_req 1.271), `manifest_eval.json` (98 held-out instances, 34 families, sha256 `fb5aa9e6…ea0dd2`), `probe_set.json` (16 probe problems, first 16 of the file's `probe` list), `batch_one_group.jsonl`, `train_log.json` (for the scaling prediction)
  - `host/rloop/experiments/E-0135/code/` (all files; `fin_stage0.py`, `fin_sim.py`, `fin_stats.py` have sha256 prefixes `31cd3970…`, `cc206563…`, `f19a3f54…` and must stay byte-identical so the stage-0 certificate remains valid)
  - `host/rloop/experiments/E-0102/results/`: `graded.jsonl`, `manifest.json`, `model_sha256_ref.txt`, `gen/`
  - `host/rloop/experiments/E-0121/results/stage0.json` (isolation reference)
  - executor-side: `~/SJ/POSTECH/nlp_data/rloop_raw/E-0121/batch.jsonl` (200 traces: 79 finished, 121 capped), `/SSD/huggingface/Qwen/Qwen3-4B`
  - `poc/rft_rl_step2.py`, `poc/run_compute.py`, `poc/start_server.sh`, `host/rloop/experiments/E-0112/code/e0112_common.py` and `e0112_stats.py`
- Start from: copy `host/rloop/experiments/E-0135/code/` to the new experiment's `code/` and change only:
  - `fin_step.py`: add `RL_SHUF=1` (permute the advantages within each group with fixed seed 20261204, preserving each group's advantage multiset) and `RL_EVAL=0` (skip the post-step log-probability re-evaluation, adapters saved only). Default `RL_LR_LIST=1e-5,3e-5,1e-4,3e-4,1e-3`. Log per-token and per-trace log-ratios for the real arm.
  - `fin_dry_gate.py`: technical checks only (see G7). The log-probability direction becomes a descriptive field.
  - `fin_probe.py`: arms are `lr0.00001 … lr0.001`, `bias2.5` and (second wave) `shuf<lr>`. Apply the selection rule below.
  - the lane: arm specs `shuf<lr>` and `bias2.5`, and the same stage-0 and dry-gate refusals.
  - new `fin_probe_power.py` (G8). Stage 0 is not rerun: its certificate is reused after checking the manifest hash and the three code hashes above.
- One-item command (from the repository root; `<E>` is this experiment's directory; needs 1 GPU): `RFT_BASE=/SSD/huggingface/Qwen/Qwen3-4B RL_MAXLEN=16384 RL_LR=1e-4 python host/rloop/experiments/<E>/code/fin_step.py host/rloop/experiments/<E>/results/batch_one_group.jsonl none /tmp/fin_one`, then the same with `RL_SHUF=1 RL_EVAL=0`, then with a vLLM server registering the `lr0.0001` adapter: `python host/rloop/experiments/<E>/code/fin_gen.py host/rloop/experiments/<E>/results dry --model lr0.0001 --par 1`.
- Expected fields:
  - Training: adapter directories and `train_log.json` with per-trace A, response tokens, mask sum, terminal token, loss and log-probability before and after (real arm only), plus the per-F per-token means.
  - Generation: per row `token_ids`, `token_logprobs`, `usage`, `finish_reason`, `think_closed`, `F_pub`, `n_gen`, `model`, `config_fingerprint`.
  - `probe_power.json`: SE, false-positive and power per cell.
- Question (one sentence): Does one label-free finish-only update, chosen at the smallest probe-passing learning rate and shown to beat a label-shuffled update on fresh seeds, raise the finish rate of Qwen3-4B by at least 0.10 on 98 problems from 34 unseen families, and at what token cost and accuracy change?

## Machine-readable predictions
Fractions are used for finish_rate and accuracy (0.10 = 10 points). U = 100·acc − 0.5·ktok (prompt and generated tokens charged). Groups in metrics.json are `base` and `fin` (the selected adapter) on the 98-problem held-out panel. These rows are point-estimate shortcuts; the interval-based decision rule below governs.
```predictions
- claim: C-0221
  role: win
  metric: finish_rate
  group: fin
  vs: base
  direction: above
  threshold: 0.10
  why: "A whole-panel held-out finish-rate gain of at least 0.10 is the decision size; it is resolvable (MDE about 0.055 from stage 0) and the smallest gain at which a utility gain is plausible."
- claim: C-0221
  role: kill
  metric: finish_rate
  group: fin
  vs: base
  direction: below
  threshold: 0.03
  why: "A held-out gain below 0.03 with the probe dose reached means the one-step update does not transfer; the interval version (class N) is in the decision table."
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
  why: "Shown, not used for the verdict: whether the update lowers thousands of generated tokens per attempt."
- claim: C-0101
  metric: U
  group: fin
  vs: base
  direction: above
  threshold: 3.5
  why: "Shown, not used for the verdict: 3.5 U is the detectable utility difference; predicted dU is about +2 to +4.4 at m = 0.10, so a resolved value needs m of about 0.20."
```

## Hypotheses under test & predictions
| Hypothesis (claim id) | Predicted outcome if true | Predicted outcome if false |
|---|---|---|
| C-0256: the finish-only step carries a label-specific in-sample shift | Smallest passing lr has real-vs-base log odds ratio ≥ 0.95 (80% lower bound > 0) and real-vs-shuffled ≥ 0.5 (80% lower bound > 0) | No lr reaches 0.95, or shuffled matches real within 0.5 |
| C-0221: the shift transfers to unseen families | Held-out m ≥ 0.10, lower 95% bound > 0; held-out-to-in-sample log odds ratio ≥ 0.5 | Upper 95% bound of m < 0.10 with the probe dose reached |
| C-0257: stop bias is a minimal-KL positive control | `bias2.5` log odds ratio ≥ 0.95 (80% lower bound > 0) | Point estimate < 0.95 (probe not validated) |
| Generic perturbation (boring) | Shuffled step shifts finish as much as the real step | Real exceeds shuffled by ≥ 0.5 |
| Length artifact in the in-sample contrast (boring) | Per-token real-vs-shuffled contrast ≈ 0 | Per-token contrast of finished minus capped is larger for real than for shuffled |
| Memorisation (boring) | Probe gain large, held-out m near 0 | Held-out m ≥ 0.10 |

Model. (i) Common logit shift: f′ = expit(logit f + δ), so m = E[f′ − f]. With the family effect (σ = 1.53 logits) the panel needs δ_req ≈ 1.27 for m = 0.10; if held-out transfer is a fraction ρ of the in-sample shift, m ≈ 0.055 at ρ = 0.5. Under C-0215, ΔA ≈ 0.20·m, so ΔU is about +2 to +2.5 at m = 0.10. (ii) Exact identity: with Δ = log p′ − log p over on-policy traces, P′(F=f)/P(F=f) = E[e^Δ | F=f], and E_p[Δ] = −KL(p‖p′) ≤ 0, so no absolute log-probability gate on finished traces is valid. (iii) The sequence KL needed for a log-odds shift δ at finish rate P is ≈ ½P(1−P)δ² (0.197 nats at P = 0.4, δ = 1.27). Predicted: the pooled per-token mean log-ratio of the real step scales as lr^p with 1 ≤ p ≤ 2, giving [−0.0010, −0.0003] at lr 3e-5 and [−0.00034, −0.00003] at 1e-5. The measured sequence KL must exceed the floor in (iii) for the observed shift, otherwise the in-sample estimate is biased or buggy.

## Design
- **Manipulated variable.** The adapter: frozen base, real step (A = F − group mean) at lr ∈ {1e-5, 3e-5, 1e-4, 3e-4, 1e-3}, label-shuffled step (same lrs), and the `bias2.5` decoding arm (logit_bias +2.5 on `</think>`, no training).
- **Controlled variables.** Model sha256 equals the E-0102 reference; prompt template; temperature 0.6, top-p 0.95, top-k 20; max_tokens 16,384; thinking on; single uninterrupted requests; same vLLM build; shared fresh seeds across arms per problem.
- **Reward (label-free, no check).** F_pub = 1 if `</think>` was emitted, the finish reason is "stop", and the text after the last `</think>` has a non-empty balanced last `\boxed{}`. Gold labels are used only offline to measure accuracy.
- **Update.** 200-trace on-policy batch from E-0121 (derived from E-0102). Loss = −Σ A·Σ_t log π / 16384 on response tokens. Gradients are accumulated over the batch, then exactly one AdamW step per lr (LoRA rank 16, alpha 32, all linear layers).
- **Strongest simple baselines.** Frozen base at the same cap, decoding, panel and seeds. For the probe, `bias2.5` is the strongest simple non-trained shift, and the shuffled step is the label control. The frozen 32k policy is not measured here, so no frontier claim is made.
- **Population.** Held-out: 98 instances in 34 families disjoint from the 42 training families; resampling unit is the family. Probe problems are selected and in-sample, so they never support a population claim.
- **Selection rule (probe, seeds 101–104, 16 problems).** Compute the Mantel–Haenszel log odds ratio of each real arm against base with a family-clustered bootstrap. The selected lr is the smallest with point estimate ≥ 0.95 (= 0.75·δ_req) and 80% lower bound > 0. Then run the shuffled arm at that lr (wave 2, seeds 101–104). The selection stands only if real-vs-shuffled has point estimate ≥ 0.5 and 80% lower bound > 0. Otherwise stop.
- **Stages and stopping rules (fixed in advance).**
  - **Probe wave 1:** base, five real arms, `bias2.5` (448 attempts).
  - **Probe wave 2:** shuffled arm at the selected lr (64 attempts).
  - **E1:** base and fin on 98 problems, seeds 1–4. Stop if ΔA ≤ −0.04 or if m̂ < c, with c = 0.05 (stage-0 value).
  - **E2:** seeds 5–8, final analysis pooling seeds 1–8 with the E1 look declared.
- **Statistics.** Paired by problem, family-clustered bootstrap with 20,000 resamples (`fin_stats.boot`, seed 20261204), contrasts formed within each replicate. Reported: m, ΔA, Δktok (generated and prompt separately), ΔU, Mantel–Haenszel log odds ratio, ρ, Pareto point per arm, active-parameter tokens (equal across arms).
- **Known-answer tests and gates (thresholds fixed here).**
  - G1–G6: the E-0135 stage-0 certificate is reused after checking that the manifest sha256 and the three code hashes are identical. It is not rerun with other seeds. The scratch isolation check is repeated (E-0121 and E-0130 results and raw byte-identical).
  - G7 (technical dry gate, after training): `dry10` rows for base and `lr0.0001` have `completion_tokens == len(token_ids) == len(token_logprobs)`, recomputed F_pub equals stored, prompt tokens equal across the two models, the response model field equals the requested adapter, the config fingerprint matches, and training losses and log-probabilities are finite with mask sum equal to response tokens for 200 of 200 traces. The log-probability direction is recorded but is **not** a gate.
  - G8 (CPU, before any GPU job): simulate the probe design on the stage-0 surrogate (2,000 replicates; δ = 0 and δ = δ_req). Pass if the false-positive rate of the full selection rule (any of five lrs) is ≤ 0.10 and power at δ_req is ≥ 0.60. If it fails, use seeds 101–108 instead (about 1.5 times the probe cost) and rerun G8.
  - Positive control: `bias2.5` must reach point estimate ≥ 0.95 with 80% lower bound > 0. Otherwise the probe is not validated and the run ends as infeasible-for-purpose.

## Metrics
- **Primary (decision):** probe log odds ratios (real vs base, real vs shuffled, bias vs base) with 80% bounds; then m with its interval; held-out log odds ratio and ρ.
- **Primary (goal, descriptive below m = 0.20):** ΔA, Δktok, ΔU, Pareto point per arm. Development spend (training, probes, dry runs, both eval arms) is reported separately from deployment utility; the historical 7.7M E-0102 training-rollout tokens are shown on their own line.
- **Secondary:** per-token and per-trace in-sample log-ratios by F, sequence KL estimate and its ratio to 0.12·δ² (descriptive); finish-time CDF at 4k, 8k, 12k, 16k (fin/base ratio); finished-answer validity; a format-repair audit of 40 finished fin and 40 finished base answers; finish-reason and truncation counts.

## Decision rule (one exhaustive table; no claim-status change from a pilot)
Classes at a look: **T** (transfer resolved) = m̂ ≥ 0.10 and 95% lower bound > 0. **N** (no transfer at decision size) = 95% upper bound < 0.10. **I** (imprecise) = anything else. **Harm** = ΔA point estimate ≤ −0.04.

| Outcome | Interpretation | Claim status change | Next stage |
|---|---|---|---|
| Technical gate fails (G1–G8, G7 technical, hash, NaN, server or generation failure) | Infeasible: could not be run as designed | none | D: fix and rerun |
| `bias2.5` positive control fails | Probe not validated; infeasible-for-purpose, C-0221 untested | none | D: raise the bias or enlarge the probe |
| No real lr passes the selection rule | Executed manipulation failure: one step on 200 traces at 1e-5 to 1e-3 does not reach the dose | none | P: multi-step on-policy design with a KL-based dose |
| A real lr passes but real vs shuffled fails | Generic-perturbation reading: the shift is not label-driven | none | P: more traces or a lower-variance update; no E1 |
| E1 Harm | The finish gain is bought with accuracy | none (flag for gate) | P: reward with an anti-early-closure term |
| E1 m̂ < c, no Harm, upper bound < 0.10 | Falsified at the decision size | none (flag for gate) | P: multi-step or in-family training, or park C-0124 and C-0125 |
| E1 m̂ < c, no Harm, upper bound ≥ 0.10 | Stopped for futility but imprecise | none | A: size a follow-up from the realised spread |
| Final class N | Falsified at the decision size | none (flag for gate) | P: as above |
| Final class I | Imprecise | none | A: size the follow-up from realised spread |
| Final class T, no Harm, m < 0.20, Δktok upper bound < 0 | Transfers with measured token savings; ΔU below detectable | none | P: multi-step to raise m; bias-matched arm only if m ≥ 0.25 |
| Final class T, no Harm, Δktok not resolved below 0 | Transfers, no efficiency statement licensed | none | P: multi-step with a token endpoint |
| Final class T, no Harm, m ≥ 0.20 and ΔU > 0 resolved | Worth confirming against a measured same-panel frozen 32k arm and the bias baseline | none (pilot) | confirm tier |
| Final class T and Harm | Transfer exists but costs accuracy | none (flag for gate) | P: anti-early-closure term |
| Held-out ρ > 1 | Stronger transfer than a common logit shift; not evidence against a tilt | none | A: inspect finished lengths and validity before any mechanism claim |

## Budget
- Max GPU-hours: 12. Planned: training about 2.2 (real gradient 0.6 plus five log-probability re-evaluations 0.75; shuffled gradient 0.6; one-item 0.1; the 36 min and 9 min unit costs are my arithmetic from E-0135's 4,360 s); G7 dry gate 0.1; probe wave 1 about 1.5; wave 2 about 0.2; E1 about 3.3; E2 about 3.3; total about 10.6 at about 3.5M generated tokens per GPU-h. Stop paths: about 4.0 if the probe fails, about 7.3 if E1 stops. CPU: G8 well under 0.5 CPU-h.
- Max wall-clock: 8 hours on 2–4 gpu-server lanes or Slurm GPUs. Lanes stop servers and delete caches and optimizer states on exit, keeping adapters and `train_log.json`.

## Pseudocode
```
check inputs; copy stage0.json after manifest and code hash checks; run G8 probe-power simulation (abort or switch to 8 seeds)
train (1 GPU): fin_step.py real batch, RL_LR_LIST=1e-5,3e-5,1e-4,3e-4,1e-3 -> adapters + train_log.json (log-ratios)
               fin_step.py with RL_SHUF=1 RL_EVAL=0 -> shuffled adapters
dry gate G7 (technical only): dry10 for base and lr0.0001 -> dry_gate.json; lane refuses probe/eval unless pass
probe wave 1: fin_gen.py probe for base, five real arms, bias2.5 (16 problems x seeds 101-104)
fin_probe.py: positive control; pick smallest lr with point >= 0.95 and 80% LB > 0 against base, else STOP
probe wave 2: shuf<lr> at the selected lr; require real-vs-shuffled point >= 0.5 and 80% LB > 0, else STOP
E1: fin_gen.py eval for base and fin, seeds 1-4, 98 problems; STOP on Harm or m_hat < c
E2: seeds 5-8; final analysis seeds 1-8
grade (CPU, offline): validated reader + forked checker; format-repair audit sample
analysis: family-clustered bootstrap 20k; metrics.json groups {base, fin}; log odds ratio and rho
cleanup: stop servers, delete caches and optimizer states; keep adapters, rows and train_log.json
```
