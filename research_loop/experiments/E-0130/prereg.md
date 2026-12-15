# Preregistration — FINUP-2: does a one-step label-free finish-only LoRA update of Qwen3-4B raise the finish rate on unseen MathConstruct families?

- Type: discriminative pilot (pilot tier; no claim-status change from the outcome). Part B, standard no-check setting. It is a transfer screen and licenses no efficiency or frontier statement.
- Target claims: C-0101, C-0221 (tested); C-0124, C-0125 (not decided here; reported descriptively)
- Code change: small (E-0121 code reused; new lr grid; new analysis for m and the Mantel-Haenszel log odds ratio; the residual R and the bias arm are removed; experiment-root and raw-root parameterization; configuration fingerprints; launcher gate)
- Depends on: none
- Inputs (the executor checks every one at stage 0 and aborts if any is missing; the `/SSD` and `nlp_data` paths are outside the design session's listable area and must be verified executor-side; the repository files below existed when this was written):
  - `host/rloop/experiments/E-0121/results/manifest_eval.json` (98 held-out instances, 34 families), `probe_set.json` (16 mixed in-sample problems), `batch_one_group.jsonl` (one-group training batch), `stage0.json`
  - `~/SJ/POSTECH/nlp_data/rloop_raw/E-0121/batch.jsonl` (200-trace training batch, 79 finished + 121 capped, 2.95M response tokens)
  - `host/rloop/experiments/E-0102/results/`: `graded.jsonl`, `manifest.json`, `model_sha256_ref.txt`, and the stored attempts behind `gen/` (the 512 rows E-0121 stage 0 read)
  - `/SSD/huggingface/Qwen/Qwen3-4B`
  - `poc/rft_rl_step2.py`, `poc/run_compute.py`, `poc/start_server.sh`
  - `host/rloop/experiments/E-0112/code/e0112_common.py` (validated reader, forked checker) and `e0112_stats.py` (family-clustered bootstrap)
- Start from: `host/rloop/experiments/E-0121/code/`.
  - `fin_step.py` (one accumulated AdamW step, writes `lr<lr>/` adapters and `train_log.json`; change only `RL_LR_LIST`).
  - `fin_gen.py` (phases dry/probe/eval; drop the `bias` arm; add the configuration fingerprint to every row and refuse any existing row whose fingerprint differs).
  - `e0121_lane.sh` (modes `train` and `gen <phase,arm[,seeds]>`; `--max-loras 4` holds the four adapters; replace the fixed `E=`, `RAW=` and cache paths by variables derived from the new experiment directory, give each lane its own cache, and refuse to start unless `results/stage0.json` has `"certificate_pass": true`).
  - `fin_common.py` (replace the fixed `RAW = .../rloop_raw/E-0121` by a variable from the experiment root).
  - `fin_stats.py` (replace the R estimator by the paired whole-panel contrast and the Mantel-Haenszel log odds ratio).
  - `fin_stage0.py` (add the exact-tilt surrogate predictions and the staged-procedure simulation below).
- One-item command (from the repository root, `<E>` = this experiment's directory; the first, training-side check needs 1 GPU):
  `RFT_BASE=/SSD/huggingface/Qwen/Qwen3-4B RL_MAXLEN=16384 RL_LR=1e-4 python host/rloop/experiments/<E>/code/fin_step.py host/rloop/experiments/<E>/results/batch_one_group.jsonl none /tmp/fin_one`
  then, with a vLLM server that has the adapter registered as `lr0.0001`: `python host/rloop/experiments/<E>/code/fin_gen.py host/rloop/experiments/<E>/results dry --model lr0.0001 --par 1`, followed by a ten-row dry generation before the full probe.
- Expected fields: training: adapter directories and `train_log.json` with per-trace advantage, response-token count, loss, mask sum, terminal token and log-probability before and after, for each lr. Generation: per row `token_ids`, `token_logprobs`, `usage`, `finish_reason`, `think_closed`, `F_pub`, `n_gen`, `model`, `config_fingerprint`.
- Question (one sentence): Does one label-free finish-only update, selected on 16 in-sample problems, raise the finish rate of Qwen3-4B by at least 0.10 on 98 problems from 34 families it never saw, and at what token cost and accuracy change?

## Machine-readable predictions
Fractions are used for finish_rate and accuracy (0.10 = 10 points). U is in utility points (100·acc − 0.5·ktok, prompt and generated tokens charged). Groups in metrics.json are `base` and `fin` (the selected adapter) on the 98-problem held-out panel. These rows are point-estimate shortcuts for the engine. The interval-based classes (resolved no-transfer, imprecise) and the harm veto are defined in the decision table below, which governs.
```predictions
- claim: C-0221
  role: win
  metric: finish_rate
  group: fin
  vs: base
  direction: above
  threshold: 0.10
  why: "A whole-panel finish-rate gain of at least 0.10 on unseen families is the decision size: it is resolvable (planning MDE about 0.06 to 0.08) and is the smallest gain at which any utility gain is plausible."
- claim: C-0221
  role: kill
  metric: finish_rate
  group: fin
  vs: base
  direction: below
  threshold: 0.03
  why: "A held-out finish gain below 0.03 with the in-sample requirement met means the one-step update does not transfer, which stops the one-step line; the interval-based version of this stop is in the decision table."
- claim: C-0221
  role: kill
  metric: accuracy
  group: fin
  vs: base
  direction: below
  threshold: -0.04
  why: "An accuracy loss of about the detectable size (4 points) vetoes a finish-only reward whatever its token saving; preservation of accuracy is not powered, so no accuracy win row exists."
- claim: C-0101
  metric: ktok
  group: fin
  vs: base
  direction: below
  threshold: 0.0
  why: "Shown, not used for the verdict: whether the update lowers generated thousands of tokens per attempt; any efficiency statement requires this to be below zero with an interval excluding zero."
- claim: C-0101
  metric: U
  group: fin
  vs: base
  direction: above
  threshold: 3.5
  why: "Shown, not used for the verdict: 3.5 is the detectable utility difference; the exact-tilt prediction computed in stage 0 is the comparison, and the row is meaningful only if the finish gain reaches 0.20."
```

## Hypotheses under test & predictions
| Hypothesis (claim id) | Predicted outcome if true | Predicted outcome if false |
|---|---|---|
| C-0221: the finish-only update is generic and transfers | Held-out finish gain m ≥ 0.10 with lower 95% bound > 0; held-out-to-in-sample log odds ratio ≥ 0.5 | Upper 95% bound of m below 0.10 with the in-sample requirement met |
| Too weak (boring) | No lr reaches the in-sample requirement on the fresh probe | At least one lr does |
| Memorisation (boring) | In-sample gain large, held-out m near 0 | Held-out m ≥ 0.10 |
| Format repair (boring) | Box rate and finish rate rise, valid answers per finisher do not | Valid answers per attempt rise as well |
| C-0124 tilt / C-0125 stop bias | Not decided here (finish-time CDF ratios differ by at most about 7%) | — |

## Design
- **Manipulated variable.** The adapter: base (frozen) versus fin, the adapter from the smallest lr in {1e-4, 3e-4, 1e-3, 3e-3} whose in-sample Mantel–Haenszel log odds ratio on fresh frozen-versus-updated probe attempts is at least δ_req (computed in stage 0 from the exact-tilt surrogate so that the predicted held-out m equals 0.10 at ρ = 1; expected to correspond to an in-sample finish gain of about 0.2).
- **Controlled variables.** Model hash (sha256 equals the E-0102 reference), prompt template, temperature 0.6, top-p 0.95, top-k 20, max_tokens 16,384, thinking on, single uninterrupted requests, same vLLM build. Active parameters per token are identical across arms (4B dense). Seeds are fresh and shared across arms for the same problem (1–4 at E1, then 5–8 at E2; probe seeds 101–104).
- **Reward (label-free, no check).** F_pub = 1 if `</think>` was emitted, the finish reason is "stop", and the text after the last `</think>` has a non-empty balanced last `\boxed{}`. No reference solution, parser or checker is used for training.
- **Update.** The 200-trace on-policy batch from E-0102. Advantage A = F − group mean. Loss = −Σ A·Σ_t log π / 16384, response tokens only. Gradients accumulated over the batch, then exactly one AdamW step per lr (LoRA rank 16, alpha 32, all linear layers).
- **Strongest simple baseline.** The frozen base at the same cap and decoding, on the same panel and seeds (compute- and tuning-matched). It is a screen against the frozen same-cap model. The frozen uninterrupted-32k policy is not measured here, so no frontier claim is made and any confirmation needs a measured same-panel 32k arm.
- **Population.** All instances in families disjoint from E-0102's 42 training families and excluding confirmation bucket 0: 98 instances in 34 families, frozen before any generation (manifest sha256 `fb5aa9e6…ea0dd2`). The unit of resampling is the family. The probe problems were selected, so the probe never supports a population claim.
- **Exact-tilt predictions (stage 0, written to `stage0.json` before any GPU job).** Using the E-0102 surrogate with the beta-binomial and zero-inflated fits, stage 0 reports δ_req, the in-sample gain equivalent G_sel, and the predicted m, ΔA, Δktok and ΔU at ρ ∈ {0.5, 1}. After the run, the formulas are recomputed from the measured held-out base arm and compared with observed values (descriptive).
- **Sizing from the decision.** The decision is stop versus continue to multi-step training. The smallest effect that changes it is a held-out finish gain of 0.10. The staged certificate above (erroneous stop at m = 0.10 ≤ 0.10; "transfers" at m = 0.10 ≥ 0.75; "transfers" at m = 0 ≤ 0.05; MDE at 8+8 under τ = 0.5·δ̄ ≤ 0.09) must pass or the design is redesigned and nothing runs. The accuracy and utility MDEs (about 3.4 points and 3.5 U) exceed their plausible effects below m = 0.20, so they carry no decision below m = 0.20 and act only as a harm veto.
- **Stages and stopping rules (fixed in advance).**
  - **Probe.** 16 problems × 4 fresh seeds, for base and each lr (320 attempts). Select the smallest lr that meets δ_req. If none does, record an executed manipulation failure and stop.
  - **E1.** Base and fin, seeds 1–4, all 98 problems (about 3.3 GPU-h). Stop if ΔA ≤ −0.04 (harm veto) or if m̂ < c, with c = 0.05 unless the stage-0 simulation moves it within [0.04, 0.07]. Otherwise continue.
  - **E2.** Seeds 5–8 for both arms (about 3.3 GPU-h). The final analysis pools seeds 1–8 with the E1 look declared. The harm veto applies again.
- **Statistics.** Paired by problem, family-clustered bootstrap with 20,000 resamples (E-0112 `e0112_stats.py`), contrasts formed within each replicate. Reported: m, ΔA, Δktok (generated and prompt separately), ΔU, the Mantel–Haenszel log odds ratio and ρ, and a Pareto point per arm.
- **Known-answer tests and certificate (CPU, before any GPU job).**
  - G1. All inputs exist (executor-side, including `/SSD` and `nlp_data`).
  - G2. Exact-tilt surrogate predictions computed, and δ_req and G_sel fixed.
  - G3. The staged-procedure simulation passes the certificate above.
  - G4. Planted tilt (m = +0.10, resampled to the 98-instance family structure at 4+4 and 8+8): the mean estimate over 200 replicates lies within ±0.01 of the planted value, and the 95% interval covers the planted value in at least 93% of replicates. Null with arm labels shuffled within problems, 200 replicates: 0 is covered in at least 93%. Token accounting: for every row `usage.completion_tokens` equals `len(token_ids)`, and prompt tokens are identical across arms for one problem. Loss-mask integrity (response-only mask, full prompt kept, terminal token included) on the training batch, 200/200 in E-0121, re-run.
  - G5. Descriptive: planted tilt versus hazard-scaling simulation at m = 0.10 with 98 problems × 8 attempts. Report the CDF-ratio profile difference and its intervals. There is no gate on this.
  - G6. Isolation: a dry run into a scratch root leaves E-0121's results and raw directories byte-identical (file list, sizes and hashes); a row with a mismatched configuration fingerprint is refused; the launcher refuses to start without `certificate_pass: true`.
  - GPU-side checks before the probe: the checkpoint sha256 equals the E-0102 reference; after the step, the summed log-probability of F = 1 training traces rises and that of F = 0 traces falls for each retained lr.

## Metrics
- **Primary (decision):** m, the whole-panel finish rate of fin minus base, with its interval; the in-sample Mantel–Haenszel log odds ratio per lr; the held-out log odds ratio and ρ.
- **Primary (goal, descriptive below m = 0.20):** ΔA, Δktok, ΔU, a Pareto point per arm, and active-parameter tokens (equal across arms). Deployment utility is reported separately from total development spend (all lr probes, dry runs and evaluation generation for both arms), and the historical 7.7M E-0102 training-rollout tokens are shown on their own line. The break-even number of attempts is computed against development spend.
- **Secondary:**
  - the unconditional finish-time CDF at 4k, 8k, 12k and 16k (fin/base ratio, descriptive);
  - held-out f_x, p_x and g_x from the base arm, compared with the surrogate;
  - finished-answer validity from the validated reader and checker (offline only);
  - a format-repair audit of 40 finished fin and 40 finished base answers, graded by the executor and not by Codex;
  - junk-box categories (empty, one token, unparsable);
  - finish-reason and truncation counts.

## Decision rule (one exhaustive table; no claim-status change from a pilot)
Class definitions at a look: **T** (transfer resolved) = m̂ ≥ 0.10 and 95% lower bound > 0. **N** (no transfer at decision size) = 95% upper bound < 0.10. **I** (imprecise) = anything else. **Harm** = ΔA point estimate ≤ −0.04.

| Outcome | Interpretation | Claim status change | Next stage |
|---|---|---|---|
| Technical gate fails (CPU certificate, checkpoint hash, loss mask, NaN loss, server or generation failure, fingerprint or isolation test) | Infeasible: could not be run as designed | none | D: fix and rerun; nothing about C-0221 learned |
| Probe runs, no lr reaches δ_req | Executed manipulation failure: one step at these learning rates does not reach the required in-sample shift; C-0221 untested | none | D: multi-step on-policy design (5–10 steps, fresh rollouts) |
| E1 Harm | The finish gain is bought with accuracy; the premature-answering reading is favoured | none for the pilot; flag for gate | P: reward with a term against early closure |
| E1 m̂ < c (no Harm) and upper bound < 0.10 | Falsified at the decision size: the one-step update does not transfer | none (pilot; flag for gate) | P: multi-step or in-family training, or park C-0124 and C-0125 |
| E1 m̂ < c (no Harm) and upper bound ≥ 0.10 | Stopped for futility but imprecise | none | A: size a follow-up from the realised spread |
| E1 continues; final class N | Falsified at the decision size | none (flag for gate) | P: as above |
| Final class I | Imprecise | none | A: size the follow-up from realised spread |
| Final class T, no Harm, m < 0.20, Δktok upper bound < 0 | Transfers with measured token savings; ΔU below detectable | none | P: multi-step to raise m; matched-bias arm only if m ≥ 0.25 |
| Final class T, no Harm, Δktok not resolved below 0 | Transfers, but no efficiency statement is licensed (finishing more often does not guarantee shorter responses) | none | P: multi-step with a token endpoint |
| Final class T, no Harm, m ≥ 0.20 and ΔU > 0 resolved | Worth confirming against a measured same-panel frozen 32k arm | none (pilot) | confirm tier |
| Final class T and Harm | Transfer exists but costs accuracy | none; flag for gate | P: reward with an anti-early-closure term |
| Held-out ρ > 1 | Stronger transfer than a common logit shift; not evidence against a tilt | none | A: inspect finished lengths and validity before any mechanism claim |

## Budget
- Max GPU-hours: 10. Planned: training with four lrs and log-probability checks about 0.8; dry runs about 0.1; in-sample probe about 1.4; E1 about 3.3; E2 about 3.3; total about 8.9, at E-0102's rate of about 3.5M generated tokens per GPU-h. Stop paths: about 2.3 GPU-h if the probe fails, about 5.6 GPU-h if E1 stops. These are my arithmetic. Stage 0 recomputes them.
- Max wall-clock: 8 hours on 2–4 gpu-server lanes or Slurm GPUs. Lanes stop servers and delete caches and optimizer states on exit (E-0121 lane pattern), each with its own cache.

## Pseudocode
```
stage0 (CPU): check inputs; load frozen manifest_eval.json; recompute per-problem finish rates, precisions and token gaps from the 512 stored E-0102 rows;
              fit beta-binomial and zero-inflated surrogates; compute delta_req, G_sel, exact-tilt predictions (m, dA, dktok, dU);
              run G3 (staged simulation), G4, G5, G6; write certificate_pass; abort if any gate fails
train  (1 GPU): one-item command, then fin_step.py on batch.jsonl with RL_LR_LIST=1e-4,3e-4,1e-3,3e-3 -> adapters lr0.0001, lr0.0003, lr0.001, lr0.003;
                check sha256, loss mask, log-prob direction per lr
probe  (1-2 GPU): fin_gen.py probe for base and each lr (16 problems x seeds 101-104); in-sample Mantel-Haenszel log odds ratio per lr;
                  select the smallest lr with log odds ratio >= delta_req, else STOP (manipulation failure)
E1 (lanes): fin_gen.py eval --model base and --model <lr>, seeds 1-4, on the 98 held-out problems; paired m, dA, dktok, dU; STOP on Harm or m_hat < c
E2 (lanes): seeds 5-8 for both arms; final analysis on seeds 1-8
grade (CPU, offline only): validated reader + forked checker; format-repair audit sample
analysis: family-clustered bootstrap 20k; metrics.json groups {base, fin}; held-out MH log odds ratio and rho; held-out f_x, p_x, g_x vs surrogate
cleanup: stop servers, delete caches and optimizer states; keep adapters, rows and train_log.json
```
