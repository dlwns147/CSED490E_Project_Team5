# Preregistration — T05 Stage 0 (rev. 79, final): hard-cap truncation replay and real-server prefix agreement (dry run)

- Type: diagnostic (pilot tier; Part A; standard no-check setting; instrument validation only. Success means "replay code validated on a mock under hard-cap semantics; real-server prefix agreement measured under two serving modes". It does not mean real-server equivalence, does not establish full-bank power, and does not admit the full bank.)
- Target claims: C-0160 (conditional replay); instrument for C-0146, C-0144, C-0145, C-0117, C-0118, C-0113, C-0114. No claim status can change.
- Question: does truncation replay of the unmodified `tir_submit.solve` reproduce direct hard-capped runs (`T.CAP = τ`) on a prefix-consistent mock? Does it place every (attempt, cutoff) pair into the right one of three classes? Is every transport attempt inventoried with its usage known or bounded? How often does a same-seed direct 8k run on the real gpt-oss-120b server equal the 38k run's prefix, under default and under batch-invariant serving?
- Execution: Claude implements and runs. Codex reviews the artifacts and never measures.

## Hypotheses under test & predictions
| Hypothesis | Predicted outcome if true | Predicted outcome if false |
|---|---|---|
| I1 (C-0160, mock only): replay equals a direct hard-capped run on conditionally replayable fixtures | 100% full-state equality (answer, submitted flag, finish reason, used tokens, calls, unsubmitted-message count, charged requests) at every τ ∈ {8, 12, 16, 24, 38}k | any mismatch |
| I1b: three-way classification | lost-crossing fixtures are "unresolved even under A1–A4"; complete-log fixtures are "conditionally replayable", never "directly observed"; actual capped runs are "directly observed"; the unconditional interval treats everything not directly observed as unidentified | any misclassification |
| I1c: cutoff semantics | on the beyond-cap-submission fixture (KA6) the hard-cap rule and a completed-request rule give different answers or charged tokens, and replay and the direct oracle both follow the hard-cap rule | the two rules coincide on the fixture (fixture invalid) or replay follows a different rule than the oracle |
| I2: transport inventory | every HTTP attempt, including client-library retries, is logged beneath the retry layer; client version and effective max_retries are recorded; 0 missing | a transport attempt missing from the log |
| I2b: usage | each transport attempt has usage known or bounded by [0, its max_tokens]; returned token-id counts match usage; transport retries are kept distinct from whole-solver retries | any unbounded or mismatched attempt |
| I2c: event persistence | prompt ids, tool inputs and solver-visible outputs, submissions, restarts, and return or exception events are written before cleanup and truncation | any event needed for replay missing |
| I2d: text reconstruction | `/detokenize(token_ids)` equals the server `text` on 100% of logged responses | any mismatch |
| I3: logprobs | top-5 logprobs present for ≥ 99.9% of generated tokens | below 99.9%, so DeepConf-6 is infeasible in the full bank |
| I4: policy arithmetic | fixtures pass for CAP-ONE(τ), termination-triggered RESTART with fallback, and C-0146's capped restart with its fallback order | any fixture fails |
| I5: cost | projected full-bank cost ≤ 14 GPU-hours from measured throughput, upper usage bounds and measured retries; the direct-run share needed for any audit is a reported input, not fixed here | > 14 GPU-hours |
| I6: exact cutoff | the server's finish reason for a stop or call token at exactly max_tokens is measured | not measurable; both conventions carried as sensitivity fixtures |
| I7 (descriptive, default vLLM): prefix agreement | the fraction of 15 problems (seed 141) whose direct-8k token stream equals the 38k stream truncated at 8k, plus the distribution of first-divergence token index, is reported | always reported; no equivalence asserted |
| I8 (descriptive, batch-invariant vLLM at tensor-parallel size 1, only if supported): prefix agreement | same statistic as I7, plus throughput relative to default serving | unsupported: recorded as infeasible |

No effect is estimated, so no MDE is computed now. The efficacy contrast (C-0146 against identical-fallback RESTART and the frontier) is a separate later experiment. Before it is admitted, the executing agent obtains fresh direct calibration outcomes for that contrast, estimates s_D̄ (the standard deviation of problem-level mean differences) and MDE ≈ 2.80·s_D̄/√n, and repeats cutoff and frontier selection inside the problem-clustered bootstrap. If the calibrated MDE exceeds the plausible 1–2 point effect, that run is a redesign and is not run. Stage 0 outputs do not decide admission.

```predictions
setting: no_check
tier: pilot
kind: instrument_validation
model: gpt-oss-120b (reasoning medium, S0 prompt, unmodified tir_submit.solve, tensor-parallel size 1)
real_dry_run: {euler: 10, mathconstruct: 5, seeds: [141, 142, 143], cap_k: 38, direct_cap_8k_seed: 141, batch_invariant_pair_seed: 141}
I1_state_equality_rate_conditionally_replayable: 1.0
I1b_misclassified_fixtures: 0
I1c_cutoff_rule_fixture_distinguishes: true
I2_missing_transport_attempts: 0
I2b_unbounded_usage_attempts: 0
I2c_missing_replay_events: 0
I2d_detokenize_match_rate: 1.0
I3_logprob_coverage_min: 0.999
I4_fixtures_pass: all
I5_projected_full_bank_gpu_h_max: 14
I7_prefix_agreement_default: report_only
I8_prefix_agreement_batch_invariant: report_only
claim_promotion: none
```

## Design
- **Manipulated variables:**
  - (1) How a cap-τ outcome is obtained: truncation replay of a 38k log, or a direct run of the unmodified `solve()` with `T.CAP = τ`.
  - (2) Serving mode for the I8 pair: default vLLM, or `VLLM_BATCH_INVARIANT=1` at tensor-parallel size 1.
- **Cutoff rule (frozen):** hard cap. The next request's `max_tokens` is limited to the remaining budget, and a response ending in `finish_reason == "length"` exits before tool execution, as the solver does at present.
- **Controlled variables:**
  - `solve()` and `main()` are unchanged, with the commit hash frozen.
  - The openai client version and effective max_retries are frozen and recorded. Retries are kept, not disabled.
  - The only instrumentation is a passive logger beneath the retry layer plus event persistence before cleanup. It adds `logprobs=5`, which does not change sampling.
  - S0 prompt; temperature 1.0 and top-p 0.95; 3 reminder messages; 200-call limit; 64k context; the same grader and normalizer.
  - Seed schedule: `seed·1000 + crc32(id) % 997` per attempt, plus `calls` per request.
- **Three-way classification and intervals:** as in Analysis §2. Unconditional interval: ΔA ∈ [d_dir − m, d_dir + m] ∩ [−1, 1], with m the normalised weight not directly observed. Conditional interval: only the "unresolved even under A1–A4" weight, labelled conditional. Both are identification intervals, not confidence intervals. No audit-based bound is used.
- **Strongest simple baseline:** the direct run of the unmodified `solve()` at cap τ. It is the exact oracle on the mock and the directly observed outcome on the real server.
- **Model / data:** the first 10 Euler problems and the first 5 MathConstruct source problems in SHA-256 order of `T05-79|<id>`. Seeds 141–143 are checked to be unused in `results/` and are not bank seeds.
- **Seeds:** 3 real seeds; 3 mock RNG seeds for the synthetic fixtures.
- **Known-answer / sanity tests (deterministic, CPU):**
  - **KA1 (I1).** A prefix-consistent mock over 100 synthetic attempts × 5 cutoffs. Edge cases:
    - a call token as the last token of a cut response;
    - more than 200 calls;
    - a stop or call token exactly at τ under both server conventions;
    - used tokens in [τ − 15, τ) at the loop top;
    - conflicting finish_reason and stop_reason;
    - more than 3 unsubmitted reminders;
    - a non-final rejected submission followed by a final one;
    - context exhaustion;
    - a terminal submission with no further request;
    - an exception after tool execution;
    - exceptions before and after τ.
  - **KA1b (I1b).** Four fixtures: a lost response crossing τ → unresolved; a response lost entirely before τ → conditionally replayable; a complete log → conditionally replayable; an actual capped run → directly observed.
  - **KA2 (I4).** Hand-computed policy outcomes on 12 synthetic attempt pairs.
  - **KA3 (I2, I2b).** A transport failure followed by a successful retry keeps both attempts in the inventory, each with its own usage bound. A lost response gets a [0, max_tokens] bound.
  - **KA4 (identification).** A synthetic bank with planted d_true, conditional-unresolved weight 0.02 and total non-directly-observed weight 0.07: the conditional interval half-width is 0.02, the unconditional is 0.07, both contain d_true and are clipped to [−1, 1].
  - **KA5 (I7/I8 metric).** Two synthetic streams that first diverge at index 500 return "disagree, first divergence at 500"; identical streams return "agree".
  - **KA6 (I1c).** A synthetic attempt whose tool submission would occur inside a request that crosses τ. The hard-cap rule suppresses the submission (length-stop before tool execution) and a completed-request rule executes it. The two give different answers and charged tokens, and replay and the direct oracle agree with the hard-cap rule.

## Metrics
- **Primary:** pass or fail of I1–I6, each reported separately with failing cases listed. The I7 and I8 agreement rates are reported with the first-divergence distribution.
- **Secondary (descriptive, no inference at n = 15):**
  - counts per class at each τ;
  - transport-retry frequency;
  - per-attempt accuracy; generated, prefill and tool tokens; active-parameter tokens (5.1B × generated tokens);
  - U = 100·acc − 0.5·ktok, with bounded tokens shown as an interval;
  - termination-cause table by 2,000-token bin;
  - reach probability per cutoff and family (fraction of first attempts still running and unsubmitted at τ);
  - throughput in each serving mode.

## Decision rule (outcome → next action)
| Outcome | Interpretation | Claim status change | Next stage |
|---|---|---|---|
| I1–I6 pass, I8 15/15 | Replay code is validated on the mock under hard-cap semantics, and batch-invariant serving agrees on 15 problems (descriptive only). Equivalence on the real server is not established. | none | A, then D: full-bank design with calibration of s_D̄, directly executed arms for unconditional claims, and a specified complete-policy audit |
| I1–I6 pass, I8 below 15/15 or infeasible | Replay is valid only conditionally. Same-seed direct runs cannot be assumed to share random numbers. | none | D: full bank built on directly executed policies; replay arms stay conditional |
| I1 or I1b or I1c fails | Replay code, classification or cutoff rule is wrong (infeasible as designed) | none | D: repair and rerun the CPU fixtures only |
| I2, I2b or I2c fails | Inventory or event state is incomplete | none | D: repair the logger, rerun Stage 0 |
| I2d fails | Text must come from server-side detokenization | none | switch to `/detokenize`, re-test |
| I3 fails | DeepConf-6 is infeasible | none | full bank without DeepConf-6, reported infeasible |
| I4 fails | Policy code is wrong | none | fix, rerun fixtures |
| I5 fails | The full bank is too expensive | none | D: Euler only or 4 seeds |
| GPU-hour ceiling reached before completion | Incomplete instrument validation (imprecise, not falsified) | none | report completed parts and keep incomplete cases; D decides |

## Budget
- **Max GPU-hours: 1.5**, enforced in aggregate across all allocated GPUs, transport and whole-solver retries, probes and in-flight requests.
- **Nominal no-retry allocation:** default mode is 15 × 3 × 38k + 15 × 8k ≈ 1.83M generated tokens; the I8 pair is 15 × (38k + 8k) ≈ 0.69M. This is not a worst-case bound.
- **Order of work:** CPU fixtures, then the I6/I3 probes, then the default-mode real run, then I8. When the ceiling is reached, work stops in that order.
- **Max wall-clock:** 3 hours.
- **On reaching either ceiling:** stop, save artifacts and incomplete cases, release GPUs, and remove sandboxes and temporary files on gpu-server.

## Pseudocode
```text
freeze: solve()/main() commit hash; openai client version + max_retries; transport logger
        (per HTTP attempt: id, try, seed, max_tokens, prompt ids, body, response|exception,
         server request id, usage, top-5 logprobs); event persister before cleanup;
        truncate + 3-class classifier; hard-cap cutoff rule; policy fixtures;
        order sha256('T05-79|id'); seeds 141-143 (check unused)
CPU:  KA1, KA1b, KA2, KA3, KA4, KA5, KA6
GPU (default vLLM, tensor-parallel 1): I6 probe; I3 check
      for p in 10 Euler + 5 MathConstruct: for s in 141..143: solve(CAP=38k) via loggers
      for p: solve(CAP=8k, seed 141) via loggers            # directly observed
      I2/I2b/I2c/I2d; I7 = agree(direct8k, trunc(38k, 8k)) + first-divergence index
if vllm supports batch invariance (record version):
      restart server with VLLM_BATCH_INVARIANT=1, tensor-parallel 1
      for p: solve(CAP=38k, s=141); solve(CAP=8k, s=141); I8 = agree(...); throughput ratio
else: I8 = infeasible
descriptive: class counts, termination table, reach probability, I5 projection
enforce aggregate 1.5 GPU-h ceiling throughout; write artifacts; release GPUs; clean temp files; Codex pre-flight
```
