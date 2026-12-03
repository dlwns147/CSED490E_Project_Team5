# T05 · Stage P (iteration 79), final: Stage-0 instrument check with the audit bound and power gate removed and one hard-cap cutoff rule

## Summary

The reviewer found three major problems in the draft. I accept all three. The draft claimed that a randomized audit gives an unconditional bound, that a variance formula can decide which efficacy designs are admitted, and that the replay instrument validates the same cutoff rule the ledger describes. None of these holds as written.

This final version makes five changes:
- Stage 0 stays descriptive.
- Only directly executed runs count as observed. Everything else is unidentified, apart from a conditional replay interval that is labelled conditional.
- The audit and the power calculation become design questions for the later full-bank review, to be settled with fresh calibration data.
- The cutoff is frozen as a hard cap, `T.CAP = τ`, and a new fixture shows that this rule differs from a completed-request rule.
- The instrument run itself is unchanged, at most 1.5 GPU-hours.

Nothing has been run. Every statement below is reasoning or documentation, and no claim status changes. I am confident the corrected design is coherent. I am not confident of any power figure, because none has been measured.

## Analysis

### 1. Answers to the reviewer's three issues

**Audit bound (issue 1): accept.**
- The reviewer is right on two points.
  - A bootstrap of an audit with zero observed violations has no resample containing a violation, so its upper percentile cannot reflect violations among unaudited cases.
  - An attempt-level final-answer mismatch rate does not bound a policy-level accuracy contrast. It also says nothing about token cost, because correctness agreement implies no cost agreement. And it does not cover a frontier chosen among several arms.
- For two policies, with direct and replayed correctness contrasts D_dir and D_rep per problem, |Δ_dir − Δ_rep| ≤ E|D_dir − D_rep| ≤ 2. This gives the right target for any future audit: complete policy outputs and costs, not attempt-level answers [INFER].
- What changes:
  - The audit-based unconditional bound is removed from the analysis, the decision table and the claim notes.
  - Until a procedure is validated, the unconditional interval is the worst-case one. Any outcome not obtained from an actual capped run counts as unidentified, with ΔA ∈ [d_dir − m, d_dir + m] ∩ [−1, 1].
  - A conditional interval, which counts only the "unresolved even under A1–A4" weight, is reported and labelled conditional.
- The full-bank design review must specify the following. This is a design option, and its coverage is not established.
  - A randomized audit of complete policy outputs and costs, with known inclusion probabilities.
  - A design-valid upper confidence bound that stays above zero when no errors are observed, such as an exact one-sided binomial bound.
  - Joint propagation of accuracy and cost uncertainty through the matched-cost frontier.
  - A split of the error budget between audit uncertainty and outcome sampling.
  - Selection repeated inside the bootstrap.

**Power gate (issue 2): accept.**
- The reviewer is right that dividing an individual paired variance by the number of seeds leaves out the between-problem variation of the policy effect.
  - Let μ_i be problem i's mean contrast and σ_i² the within-problem variance across seeds.
  - Then Var(D̄_i) = Var_i(μ_i) + E_i[σ_i²]/k.
  - Extra seeds shrink only the second term.
  - Shared randomness may shrink σ_i², but prefix agreement does not determine either term.
- My earlier figures of 3.9 and 2.1 points used speculative inputs and the wrong form, so I withdraw them. The sentence "shared samples are needed" is also withdrawn.
- Rule 11 still applies, so the principle survives, but the quantity changes:
  - Before any efficacy run, fresh calibration outcomes for the actual policy contrast give s_D̄, the standard deviation of problem-level mean differences.
  - The detectable effect is then MDE ≈ 2.80·s_D̄/√n.
  - If that exceeds the plausible 1–2 point effect, the efficacy run is a redesign, not a run.
  - Selection of the cutoff and the frontier is repeated inside the problem-clustered bootstrap.
  - Superiority and maintained accuracy keep separate criteria.
- Stage 0 reports prefix agreement and reach probabilities descriptively and claims nothing about full-bank power.

**Cutoff semantics (issue 3): accept.**
- C-0144 and C-0146 are written at completed-request boundaries, but the instrument's oracle sets `T.CAP = τ`.
- In `poc/tir_submit.py`, the cap changes the next request's `max_tokens` (line 110). A response that ends with `finish_reason == "length"` exits before tool execution (lines 112–116). A hard cap can therefore suppress a submission that a completed-request rule would execute.
- I adopt hard-cap semantics:
  - It is what the unmodified solver executes, so replay and the direct oracle are the same policy.
  - It is implementable at deployment time as a `max_tokens` limit.
- C-0144 and C-0146 are updated accordingly, with status unchanged.
- A new fixture (KA6) has a tool submission occur beyond the hard cap and shows that the two rules produce different answers and charged tokens.

### 2. The three outcome classes (unchanged from the draft)

- **Directly observed.** The outcome comes from an actual run of the unmodified solver at that cap.
- **Conditionally replayable.** The outcome is determined by complete logs under assumptions A1–A4. These cover cap-independent transitions up to divergence, a complete event log, matching terminal-token and usage semantics, and the prefix property of same-seed responses. Replay contrasts are labelled conditional.
- **Unresolved even under A1–A4.** A lost response may span the cutoff.

### 3. Serving mode

vLLM documents a beta batch-invariant mode (`VLLM_BATCH_INVARIANT=1`) that gives outputs independent of batch size and request order. The current documentation lists gpt-oss-120b among tested models, though compatibility with the installed version is unverified [vLLM docs](https://docs.vllm.ai/en/stable/features/batch_invariance/). A related paper notes that batch-invariant kernels remove only batch-size variance and that tensor parallelism is a separate source of nondeterminism [FACT:arXiv:2511.17826]. The model fits on one 80 GB GPU, so tensor-parallel size 1 is intended; the startup log is the zero-cost check. Documentation is not evidence of policy-level power. Stage 0 only measures prefix agreement under both modes, descriptively.

### 4. Targets

- **C-0117 (baseline mixtures explain any frontier gain).** Arms that can bind the frontier carry the three-way classification. Frontier inference is unconditional only for directly executed arms. Status stays hypothesized.
- **C-0113 (within-problem submission hazard declines) and C-0114 (problem heterogeneity explains the pooled decline).** Nothing new. The reading stays descriptive, with separate sign and equivalence criteria.
- **C-0144, C-0145, C-0146.** These now use hard-cap semantics. Stage 0 previews only reach probabilities and termination causes.
- **C-0118 (grading or accounting artifacts).** The per-transport-attempt ledger supplies the accounting term. Otherwise unchanged.

### 5. Closest prior work (verified this session)

- short-m@k runs k chains in parallel, stops when the first m finish, and votes [FACT:arXiv:2505.17813]. It stays a panel arm.
- Online DeepConf stops traces whose windowed confidence falls below a warm-up threshold [FACT:arXiv:2508.15260]. It stays a panel arm, adapted to six traces.
- Neither paper addresses replay coverage or paired cutoff contrasts. The replay machinery is measurement infrastructure, not a contribution.

## Open questions

- **Does replay reproduce direct hard-capped runs on a prefix-consistent mock?** Unknown. The CPU mock test answers it in minutes.
- **How often does a same-seed direct 8k run match the 38k prefix on the real server, under default and batch-invariant vLLM?** Unknown. Stage 0 measures it on 15 problems, descriptively.
- **What is s_D̄ for the actual policy contrast?** Unknown. It needs fresh direct calibration runs at the full-bank design review.
- **Does the installed vLLM support batch invariance on our GPUs?** Unknown. The cheapest check is the version string and startup log, at zero cost.

## Ranked shortlist

1. **Stage-0 instrument check, revision 79 (≤ 1.5 GPU-hours, enforced across retries).** It is the thread's only blocker and is purely descriptive.
2. **Full-bank design review.** It freezes the hard-cap rule, the three classes, the estimators and DeepConf-6, and specifies the complete-policy audit and the calibrated MDE.
3. **C-0146 against identical-fallback RESTART and the frontier (C-0117).** The efficacy run happens only if the calibrated MDE is ≤ 2 points.
4. **Hazard diagnostics (C-0113, C-0114).** Descriptive and free.

## Knowledge updates

```claims-jsonl
{"op":"update","id":"C-0144","statement":"On Euler with gpt-oss-120b in the standard no-check setting, answers produced by a first attempt that is still running after 16,000 generated tokens are correct less often than a fresh second attempt yields a correct answer including its fallback, so a two-attempt restart in which the first attempt is hard-capped at 16,000 tokens (the request's max_tokens is limited to the remaining budget and a length-terminated response is not executed) has higher accuracy and lower fully charged tokens than the same policy at the 38,000-token cap.","predictions":["On a fresh fully logged Euler bank in which the 16,000- and 38,000-token policies are obtained from directly executed hard-capped runs, or from truncation replay labelled conditional, the paired problem-clustered 95% interval for accuracy at the 16,000-token cap minus accuracy at 38,000 lies above zero and the interval for the token difference lies below zero, each reported separately."],"notes":"Iteration 79: cutoff semantics frozen as a hard cap (T.CAP equal to the cutoff, the solver's existing length-stop behavior retained), replacing the completed-request-boundary wording, because the instrument and the unmodified solver execute the hard cap; a fixture where a submission would occur beyond the cap distinguishes the two rules. Status unchanged."}
{"op":"update","id":"C-0146","statement":"On Euler and MathConstruct with gpt-oss-120b in the standard no-check setting, a two-attempt policy that hard-caps the first attempt at a cutoff chosen by cross-fitting over problem folds from 8,000 to 38,000 generated tokens, or restarts immediately after an unsubmitted termination, and answers with attempt 2's submission, else attempt 2's last non-empty answer, else attempt 1's last non-empty answer, reaches higher accuracy at no more fully charged tokens than termination-triggered RESTART with the identical fallback and lies above the matched-cost mixture frontier of the frozen measured panel, while its increment over capped ONE at the same cutoff is reported as the value of buying the second attempt in accuracy, tokens and utility.","predictions":["On a fresh fully logged bank with hard-cap semantics, with cutoff and frontier selection repeated inside a problem-clustered paired bootstrap, the held-out accuracy difference against identical-fallback RESTART has a 95% lower bound above zero with a token-difference upper bound at or below zero, and the frontier gap has a 95% lower bound above zero, in each family separately; the efficacy run is admitted only if the minimum detectable effect calibrated from fresh direct outcomes for this contrast is at most 2 accuracy points."],"notes":"Iteration 79: cutoff semantics frozen as a hard cap (replacing completed-request boundaries). Outcomes are classed as directly observed, conditionally replayable under assumptions A1-A4, or unresolved; unconditional conclusions use only directly executed policies or worst-case unidentified weight until a randomized audit of complete policy outputs and costs, with a design-valid bound that is nonzero at zero observed errors, is specified and validated at the full-bank design review. Power is decided by a fresh calibration of the problem-level contrast standard deviation, not by the earlier illustrative formula. Status unchanged."}
{"op":"update","id":"C-0160","notes":"Iteration 79: replay of capped runs uses hard-cap semantics (T.CAP equal to the cutoff, the solver's length-stop retained). Each attempt and cutoff outcome is classed directly observed (actual capped run), conditionally replayable under assumptions A1-A4, or unresolved even under them; replay contrasts are labelled conditional, and the unconditional interval treats every outcome that is not directly observed as unidentified. No audit-based bound is claimed. Stage 0 measures real-server prefix agreement under default and batch-invariant serving descriptively and establishes neither equivalence nor power."}
{"op":"update","id":"C-0117","notes":"Iteration 79: capped single-attempt arms that can bind the frontier carry the three-way classification; frontier inference is unconditional only for directly executed arms, and replay-based arms are conditional until an audit of complete policy outputs and costs with a design-valid bound is validated."}
```

```refs-jsonl
{"id":"arXiv:2505.17813","title":"Don't Overthink it. Preferring Shorter Thinking Chains for Improved LLM Reasoning"}
{"id":"arXiv:2508.15260","title":"Deep Think with Confidence"}
{"id":"arXiv:2511.17826","title":"Deterministic Inference across Tensor Parallel Sizes That Eliminates Training-Inference Mismatch"}
```

```matrix-csv
arXiv:2511.17826,"Deterministic Inference across Tensor Parallel Sizes That Eliminates Training-Inference Mismatch","LLM inference serving determinism","batch-invariant kernels remove batch-size variance; tensor parallelism is a remaining source","kernel-level nondeterminism from reduction order","system method and measurements","tensor-parallel all-reduce order not controlled by batch invariance alone","motivates serving gpt-oss-120b at tensor-parallel size 1 in batch-invariant mode and measuring same-seed prefix agreement descriptively"
```

```concept
flowchart LR
  P[15 dry-run problems] --> S[unmodified solve, cap 38k]
  W["transport-level logger: every HTTP attempt"] --> S
  S --> L[event log]
  L --> C{"three classes"}
  C -->|conditionally replayable| T["truncate(log, tau), hard-cap rule (changed)"]
  C -->|unresolved| U[unidentified weight]
  D["direct same-seed run, T.CAP = 8k (directly observed)"] --> K[prefix agreement I7]
  B[batch-invariant server] --> K2[prefix agreement I8]
  M[prefix-consistent mock] --> F[mock differential test I1]
  T --> F
```

~~~prereg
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
~~~

```response
- issue: "The randomized replay audit is described as supplying an unconditional bound, but a bootstrap of an audit with zero observed violations cannot bound unseen violations, and an attempt-level mismatch rate does not bound complete-policy accuracy contrasts, token costs or a selected frontier."
  decision: accept
  reason: "Correct on both counts: the audit-based bound is removed from the analysis, decision table and claim notes; Stage 0 stays descriptive, the unconditional interval treats everything not directly executed as unidentified, and the full-bank review must specify an audit of complete policy outputs and costs with known inclusion probabilities and a design-valid bound that is nonzero at zero observed errors."
- issue: "The power gate divides individual paired variance by the seed count and omits between-problem effect variation, and speculative prefix-coupling inputs should not admit or exclude efficacy designs."
  decision: accept
  reason: "Var(mean contrast) = Var of problem-level means + within-problem variance / k, so extra seeds cannot remove the first term; the 3.9 and 2.1 point figures and the formula-based admission branches are withdrawn, and admission now depends on a fresh direct calibration of the problem-level contrast standard deviation with selection repeated inside the clustered bootstrap."
- issue: "The ledger defines cutoffs at completed-request boundaries while the instrument's oracle sets T.CAP, which can stop a response before its tool submission executes, changing the policy being validated."
  decision: accept
  reason: "I verified in the solver that the cap limits the next request's max_tokens and a length-terminated response exits before tool execution; hard-cap semantics are frozen, C-0144 and C-0146 statements and predictions are rewritten with status unchanged, and fixture KA6 shows the two rules differ."
```

~~~brief
**What changed.** The instrument check for the Euler/MathConstruct restart experiment is now purely descriptive. The unsupported audit bound and the power formula are dropped, and the cutoff rule is fixed as a hard token cap.

**Question.** Can logs of the existing solver, cut at a smaller token limit, stand in for runs at that limit? And how often does the real server reproduce the same tokens for the same seed?

**Result.**
- Only actual capped runs count as observed. Replayed outcomes are reported as conditional, and bounds without assumptions treat everything else as unknown.
- The earlier rough claim that shared random samples are needed is withdrawn. Whether the later comparison can detect a 1 to 2 point effect will be decided from fresh calibration runs, not from a formula.
- The two restart claims are rewritten to say the first attempt is hard-capped. A test case shows this rule differs from stopping at request boundaries.
- The check compares direct 8,000-token runs with the first 8,000 tokens of long runs, in default and batch-invariant serving.

**Why we think so.** Reasoning from the solver code and the vLLM documentation. Nothing has been run.

**What would prove it wrong.** A mock mismatch, a misclassified outcome, a missing request in the cost inventory, or a test case where the two cutoff rules coincide.

**Disagreements.** None open. The reviewer's three objections were all accepted.

**Next.** Instrument check: 15 problems, at most 1.5 GPU-hours. Then the full-experiment design review (about 12 to 14 GPU-hours), admitted only if calibrated detectable difference is at most 2 accuracy points.
~~~

~~~research-md
# Efficient mathematics without answer-time checks — research overview
## Problem
We look for methods that keep or raise accuracy on mathematical computation and proofs while lowering cost. The project has three parts:
- **Part A:** inference-time answering.
- **Part B:** reinforcement-learning training.
- **Part P:** hard natural-language proofs.

In the standard setting nothing checks an answer at answer time: no external verifier, no self-written test, no model judging. Accuracy is measured offline. Results are reported as accuracy, fully charged tokens, active-parameter tokens and the secondary utility U = 100·accuracy − 0.5·thousands of tokens, always next to measured baselines.
## What is established
- **C-0042 (stored hindsight opportunity).** The audited experiment E-0035 shows large hindsight headroom over fixed baselines on Euler, word problems and MathConstruct. This is an opportunity, not an implementable policy.
- **C-0054 (shorter attempt tends to be correct).** In the audited E-0040 on MathConstruct, the shorter of two disagreeing gpt-oss-120b attempts was correct 66.1% of the time, against 50% by chance.
- **C-0058 (token-gated keep-the-shorter selection).** It met its efficiency criterion on MathConstruct in the audited E-0047, and falls back to a single attempt on Euler and word problems.
- **C-0031.** On corrected word-problem grading, hint prompting showed no utility advantage over agreement sampling (audited E-0026).
- **C-0002.** The stored Lean baseline proved 17 of 120 G1 statements and 0 of 116 G2 statements.
- **Verified papers:**
  - short-m@k, which stops once the first m of k parallel chains finish and votes;
  - Deep Think with Confidence, which stops low-confidence traces.
## Current hypotheses
**Part A (thread T05; C-0100, restart policies on the accuracy–cost frontier).** The unaudited fresh run E-0100 (C-0143) recorded:
- one attempt: 50.7% at 10.5 thousand tokens;
- the existing restart rule: 53.3% at 14.3 thousand tokens;
- ASC-2 (stop when two answers agree, otherwise buy a third): 54.1% at 27.1 thousand tokens.

Failed-run costs were not charged in that run.

The method candidate is C-0146: a first attempt hard-capped at a cutoff chosen by cross-fitting across problem folds, then a restart with a fixed answer fallback. It is compared with:
- capped single attempts;
- the existing restart rule with the same fallback;
- Progressive-Hint Prompting;
- short-1@2;
- a six-trace DeepConf adaptation;
- ASC-2;
- a provenance-gated second attempt.

Whether a 1–2 point effect is detectable is unknown. It will be decided by a fresh calibration of the paired contrast before any efficacy run, not by a formula.

The instrument idea C-0160 (reasoning only) is conditional replay: cut fully logged 38,000-token attempts at smaller token limits. Outcomes are split three ways: observed directly, replayable only under stated assumptions, and unresolved. Conditional results are labelled as such. Unconditional conclusions need directly executed policies until an audit of complete policy outputs and costs is specified and validated.

The next check also measures whether the real server, in default or batch-invariant mode, reproduces the same tokens for the same seed.

Other live hypotheses, all reasoning only:
- C-0144: late Euler answers are less accurate than restarting;
- C-0145: failed attempts stop early, so the cutoff barely matters;
- C-0113 and C-0114: a within-problem decline of the submission rate, versus pooling problems of different difficulty;
- C-0152 and C-0153: descriptive diagnostics;
- C-0117 and C-0118: mixtures of baseline arms at matched cost, or grading and accounting errors, explain any gain.

**Part B (thread T06; C-0101, label-free training of Qwen3-4B on MathConstruct).** The untrained screen E-0102 is running. Hypotheses C-0124 to C-0129 and C-0155 to C-0159 are reasoning only.

**Part P (thread T07; C-0102, proof generation without checks).** The lead candidate is C-0138, a restart at a cutoff chosen on half the problems, against C-0140 (lower reasoning effort) and C-0141 (a gpt-oss-20b-first cascade). No proof from our own generator has been graded yet.
## Tried and dropped
The graveyard holds:
- Euler reduction menus and longer runtimes;
- operator or witness interventions and constraint compilation on MathConstruct;
- unidentifiable zero-inflated failure models;
- hint-adoption mixtures and provenance-gated hints;
- proof-refutation gates, donor-lemma recombination, single-hole repair and numerical-root hints;
- the infeasible Lean resource ladder.

Part A also dropped exact-prefix branching, further stored-row recomputation and the chunked solver. C-0132 (restart beats continuing over a fixed window) is parked. Threads T01, T02 and T04 were stopped for missing metadata. In this iteration, the claim that a randomized replay audit gives an unconditional bound, and the formula-based power gate, were withdrawn as unsupported.
## Open questions and next step
- **Part A.** We don't know yet:
  - whether the replay code is correct under hard-cap semantics (a CPU mock test answers it);
  - how often the real server reproduces the same tokens at a smaller limit;
  - whether batch-invariant serving fixes that;
  - how often first attempts reach each cutoff;
  - the spread of problem-level policy differences, which sets the detectable effect.

  Next: the instrument check (15 problems, at most 1.5 GPU-hours). Then the full-bank design review (about 12–14 GPU-hours), admitted only if the calibrated smallest detectable difference is at most 2 accuracy points.
- **Parts B and P** continue in their own threads on fresh generation.

Infeasible, falsified and imprecise outcomes are kept apart throughout.
~~~

```threads
threads:
  - problem: C-0100
    key_hypothesis: C-0145
    key_solution: C-0146
    why: "Whether failed first attempts stop early (C-0145) decides if a cutoff restart (C-0146) can matter, and the instrument check is the one blocker before that comparison can be designed."
```

## Vote

All three objections were accepted and the design is narrowed accordingly. The instrument run is a pilot-tier check of at most 1.5 GPU-hours with no claim changes. If the gate admits it, A analyses its results next. This thread has now had several design rejections over a small instrument run. I flag that to the PI without blocking.

```vote
next: A
focus: [C-0160, C-0146, C-0145, C-0144, C-0117, C-0118, C-0113, C-0114]
reason: "Analyse the at most 1.5 GPU-hour instrument check, which tests replay code under a hard token cap on a mock server and measures whether the real server repeats the same tokens for the same seed, before designing the 12-14 GPU-hour test of C-0146 (cross-fitted cutoff restart)."
est_cost_gpu_h: 1.5
unresolved_fatal: []
kill: []
park: []
kill_direction: false
exploration_exception: false
calibration_passed: null
split: []
priority: high
escalate: true
escalate_reason: "Thread T05 (Part A restart frontier) has had its 1-1.5 GPU-hour instrument check rejected at the design gate several times; this revision accepts all three reviewer objections, so if it is rejected again please decide whether a pilot-tier instrument check may run after a quick pre-flight, as the pilot tier intends."
```