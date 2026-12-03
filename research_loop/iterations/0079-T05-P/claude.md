I've finished the review and am writing the iteration-79 answer for thread T05. Last round's design was rejected for three reasons. This revision fixes all three and makes one structural change.

# T05 · Stage P (iteration 79): replay check revised to Codex's three classes, plus a measured route to unconditional bounds

## Summary

I read the iteration-77 gate rejection in `iterations/0077-T05-P/review_final.md` and the ledger. I also checked the solver source (`poc/tir_submit.py`) and verified the relevant papers. The rejection had three points:

1. **Major.** Complete logs were counted as "reconstructable" even though the real server's prefix behaviour is unestablished.
2. **Major.** The claim ID collided with another thread's claim. That is already fixed: the claim is recorded as C-0160, and C-0154 keeps the parser observation.
3. **Minor.** The "worst-case" token figure left out retries.

I accept all three and adopt Codex's three-way outcome classification word for word.

I add one structural change. The thread's efficacy questions (C-0144, C-0146) are only powered if the policy contrasts share random numbers across arms. Two things can supply that: replay of long logs, or same-seed direct capped runs on a server that does not depend on batch composition. So the instrument check now measures what decides whether the full bank can make *unconditional* claims:

- the real-server prefix agreement rate under default vLLM;
- the same rate under vLLM's documented batch-invariant mode.

The full-bank plan adds a randomized audit of replay against direct runs, which turns the conditional replay into an unconditional bound. Nothing has been run yet. Every statement below is reasoning or documentation, and no claim status changes. The targets C-0113 and C-0114 (hazard diagnostics) have nothing new.

## Analysis

### 1. Response to the iteration-77 gate

| Issue (restated) | Decision | Change |
|---|---|---|
| Complete logs do not identify the capped policy, because real-server prefix consistency (assumption A4) is unestablished. The interval for missing responses therefore does not bound total uncertainty. | accept | Each (attempt, cutoff τ) outcome is classed as **directly observed** (from an actual capped run), **conditionally replayable** (determined by logs under assumptions A1–A4) or **unresolved even under A1–A4**. Replay contrasts are labelled conditional. The unconditional identification interval counts every assumption-dependent outcome as unidentified: ΔA ∈ [d_known − m, d_known + m] ∩ [−1, 1]. Here m is the normalised weight where either policy's outcome is not directly observed, and d_known is the contrast on the rest. Efficacy needs direct capped evidence whenever these unconditional bounds cannot decide. |
| The new claim ID collided with C-0154 (reference-shaped parsing in the E-0102 reward screen). | already fixed | The claim was recorded as C-0160 (`knowledge/INDEX.md` line 152). C-0154 is untouched. No new replay claim is added in this iteration. |
| "Under 1.9M tokens worst case" ignored whole-solver retries in `main()` and client transport retries. | accept | The figure is relabelled the **nominal no-retry allocation**. The GPU-hour ceiling is enforced across all GPUs, retries, probes and in-flight requests. Incomplete cases are kept and reported as incomplete instrument validation. Feasibility projections use upper usage bounds. |

### 2. Why replay or common random numbers matter: a variance model

A two-arm policy contrast on Euler looks like: restart at τ = 16k versus at 38k (C-0144), or the cross-fitted cutoff versus termination-triggered RESTART (C-0146). Let D_ij = Y_ij(τ) − Y_ij(38k) for problem i and seed j.

**Paired outcomes (same trajectory up to divergence).** D_ij ≠ 0 only if attempt 1 is still running and unsubmitted at τ, with probability π_τ, *and* the two continuations then differ in correctness, with conditional probability q_τ. So Var(D) ≤ π_τ·q_τ. This gives [INFER]:

  MDE_paired ≈ 2.80 · √(π_τ q_τ / k) / √n

This ignores within-problem correlation across seeds, which can only raise it.

**Independent-seed direct runs.** Var(D) ≈ E[2p_i(1 − p_i)], where p_i is problem i's solve rate. Plugging in E[p(1−p)] ≈ 0.1 with k = 6 seeds and n = 170 gives MDE ≈ 2.80·√(0.2/6)/√170 ≈ **3.9 accuracy points** [SPEC]. That 0.1 is a guess consistent with the unaudited E-0100 run (C-0143: one attempt 50.7% on fresh Euler seeds 21–26) and Euler's many near-0 and near-1 problems, not a measured value.

**Paired, same plug-in inputs.** With π_16k ≈ 0.2 and q ≈ 0.3 (both speculative), MDE ≈ 2.80·√(0.06/6)/√170 ≈ **2.1 points** [SPEC].

The plausible effect is 1–2 points (from C-0146's own falsifier). So under rule 11, independent-seed contrasts are underpowered and must not be run. Paired contrasts are borderline powered.

The consequence is that the design question is not only "is replay code correct". It is **"can we obtain common random numbers whose validity we can check?"** There are two routes:

- **(a) Truncation replay.** Valid conditionally on A1–A4.
- **(b) Same-seed direct capped runs.** Directly observed, so no replay assumption is needed. They inherit common random numbers only to the extent that the server reproduces the same tokens for the same prompt and seed regardless of batch composition.

Route (b) is the unconditional one, and its precision depends on the same prefix-agreement rate (I7) as A4. That makes I7 the **power-determining** quantity, not just a side description.

### 3. Batch invariance can make prefix agreement a property of the setup

vLLM documents a beta "batch invariance" mode (`VLLM_BATCH_INVARIANT=1`), described as giving deterministic outputs independent of batch size and request order, possibly at reduced throughput. Supported hardware varies by version ([vLLM docs](https://docs.vllm.ai/en/stable/features/batch_invariance/)). This is documentation, not a paper.

Recent work notes that batch-invariant kernels remove only batch-size variance, and that tensor parallelism remains a separate source of nondeterminism [FACT:arXiv:2511.17826]. gpt-oss-120b can be served at tensor-parallel size 1 on one 80 GB GPU, which sidesteps that issue. This is unverified for our gpu-server container; the cheapest check is the server's startup log.

If batch-invariant mode yields 100% prefix agreement on the dry run, A4 becomes the intended property of the serving setup rather than an assumption [INFER]. It is still not proven for every cutoff, seed and load, as Codex rightly noted. That gap is closed by item 4, not by a bigger dry run.

### 4. Turning conditional replay into an unconditional bound (full-bank principle, not preregistered here)

In the full bank, a **random audit sample** of (attempt, τ) pairs, drawn with known inclusion probability ρ (for example 10%) before generation, gets a direct same-seed capped run. Each audited pair records whether replay and the direct run disagree in final outcome.

Let v_U be the one-sided 95% upper bound on the replay-violation rate. It is estimated with Horvitz–Thompson weights and a problem-clustered bootstrap. Then the **unconditional** identification weight is:

  m_unc = m_unresolved + v_U · (weight of conditionally replayed outcomes)

This includes A1–A4 failures, as Codex's counter-proposal requires, but at a measured rather than worst-case rate [INFER]. Audited pairs themselves count as directly observed. The audit's cost is ρ times the direct-run cost. The design is frozen at the full-bank design review; it is stated here so the reviewer can judge whether the Stage-0 measurements (I7, I8) are the right ones to feed it.

### 5. Targets

- **C-0117 (mixtures of baseline arms explain any frontier gain).** The capped single-attempt arms that can bind the frontier now carry the three-way classification. Frontier inference counts as unconditional only with m_unc from item 4, or with direct capped arms. Status stays hypothesized.
- **C-0113 (within-problem submission hazard declines).** Nothing new. The risk sets come from the event log, and the reading stays descriptive.
- **C-0114 (problem heterogeneity explains the pooled decline).** Nothing new. Slope sign and practical negligibility are reported separately.
- **C-0144, C-0145, C-0146 (late submissions vs restart; early stops make the cutoff irrelevant; cross-fitted cutoff restart).** The headline contrasts are defined on directly observed or audit-bounded outcomes. Stage 0 previews only the reach probability π_τ per cutoff and the termination causes, descriptively.
- **C-0118 (grading or accounting artifacts).** The per-transport-attempt ledger supplies the accounting term. Otherwise unchanged.

### 6. Closest prior work (verified this session)

- **short-m@k.** Run k chains in parallel, stop when the first m finish, and vote. It stays a panel arm. [FACT:arXiv:2505.17813]
- **Online DeepConf.** Stop traces whose windowed confidence falls below a threshold set from warm-up traces. It stays a panel arm, adapted to six traces. [FACT:arXiv:2508.15260]

Neither paper addresses obtaining paired cutoff contrasts from one trajectory. That is measurement infrastructure, not a claimed contribution. The contribution under test is C-0146's matched-cost comparison.

## Open questions

- **Does the replay code reproduce direct capped runs on a prefix-consistent mock?** Unknown. The CPU mock test answers it in minutes.
- **What fraction of same-seed direct 8k runs match the 38k prefix on the real server, under default vLLM and under batch-invariant mode?** Unknown. Stage 0 measures it (I7, I8) on 15 problems. It is descriptive and does not establish A4.
- **What are π_τ (reach probability) and q_τ (outcome-change rate)?** π_τ gets a rough preview at n = 45 attempts. q_τ needs the full bank's audit sample.
- **Is batch-invariant mode supported by the installed vLLM on our GPUs?** Unknown. The cheapest check is the version string and the startup log, at zero cost.

## Ranked shortlist

1. **Stage-0 instrument check, revision 79 (≤ 1.5 GPU-hours, enforced across retries).** It is the thread's only blocker, and it now measures the quantity that sets full-bank power.
2. **Full-bank design review.** It freezes the three-way classification, the audit sample ρ and its violation bound, the estimators, and DeepConf-6.
3. **C-0146 against identical-fallback RESTART and the frontier (C-0117).** This is the efficacy question, run only if the projected MDE is ≤ 2 points.
4. **Hazard diagnostics (C-0113, C-0114, C-0152, C-0153).** Descriptive, at no extra cost.

## Knowledge updates

```claims-jsonl
{"op":"update","id":"C-0160","notes":"Iteration 79: every (attempt, cutoff) outcome is classed as directly observed, conditionally replayable under assumptions A1-A4, or unresolved even under them; replay contrasts are labelled conditional, and an unconditional identification interval counts all assumption-dependent outcomes as unidentified unless a randomized direct-run audit bounds the replay-violation rate. Stage 0 measures real-server prefix agreement under default and batch-invariant vLLM serving, descriptively only."}
{"op":"update","id":"C-0117","notes":"Iteration 79: capped single-attempt arms that can bind the frontier carry the three-way classification (directly observed, conditionally replayable, unresolved); frontier inference is unconditional only with direct capped arms or with a randomized direct-run audit whose upper violation bound is added to the unidentified weight."}
{"op":"update","id":"C-0146","notes":"Iteration 79: power depends on common random numbers between arms; with independent seeds the plug-in MDE is about 3.9 accuracy points at 170 problems and 6 seeds (speculative inputs), above the plausible 1-2 point effect, so the efficacy contrast is admitted only if paired outcomes (replay with a direct-run audit, or same-seed direct runs under batch-invariant serving) give a projected MDE of at most 2 points."}
```

```refs-jsonl
{"id":"arXiv:2505.17813","title":"Don't Overthink it. Preferring Shorter Thinking Chains for Improved LLM Reasoning"}
{"id":"arXiv:2508.15260","title":"Deep Think with Confidence"}
{"id":"arXiv:2511.17826","title":"Deterministic Inference across Tensor Parallel Sizes That Eliminates Training-Inference Mismatch"}
```

```matrix-csv
arXiv:2511.17826,"Deterministic Inference across Tensor Parallel Sizes That Eliminates Training-Inference Mismatch","LLM inference serving determinism","batch-invariant kernels remove batch-size variance; tensor parallelism is a remaining source","kernel-level nondeterminism from reduction order","system method and measurements","tensor-parallel all-reduce order not controlled by batch invariance alone","motivates serving gpt-oss-120b at tensor-parallel size 1 in batch-invariant mode so same-seed capped runs share random numbers with long runs"
```

```concept
flowchart LR
  P[15 dry-run problems] --> S[unmodified solve, cap 38k]
  W["transport-level logger: every HTTP attempt, ids, tool and submission events"] --> S
  S --> L[event log]
  L --> C{"three classes (changed)"}
  C -->|conditionally replayable| T["truncate(log, tau)"]
  C -->|unresolved| U[unidentified weight]
  D["direct same-seed run at 8k (directly observed)"] --> K[prefix agreement I7]
  B["batch-invariant server (changed)"] --> K2[prefix agreement I8]
  M[prefix-consistent mock] --> F[mock differential test I1]
  T --> F
```

~~~prereg
# Preregistration — T05 Stage 0 (rev. 79): three-class truncation replay and real-server prefix agreement (dry run)

- Type: diagnostic (pilot tier; Part A; standard no-check setting; instrument validation only. Success means "replay code validated on a mock; real-server prefix agreement measured under two serving modes; full-bank power projectable". It does not mean real-server equivalence and does not admit the full bank.)
- Target claims: C-0160 (conditional replay); instrument for C-0146, C-0144, C-0145, C-0117, C-0118, C-0113, C-0114. No claim status can change.
- Question: does truncation replay of the unmodified `tir_submit.solve` reproduce direct capped runs on a prefix-consistent mock? Does it place every (attempt, cutoff) pair into the right one of three classes? Is every transport attempt inventoried with its usage known or bounded? And how often does a same-seed direct 8k run on the real gpt-oss-120b server equal the 38k run's prefix, under default and under batch-invariant serving?
- Execution: Claude implements and runs. Codex reviews the artifacts and never measures.

## Hypotheses under test & predictions
| Hypothesis | Predicted outcome if true | Predicted outcome if false |
|---|---|---|
| I1 (C-0160, mock only): replay equals a direct capped run on conditionally replayable fixtures | 100% full-state equality (answer, submitted flag, finish reason, used tokens, calls, unsubmitted-message count, charged requests) at every τ ∈ {8, 12, 16, 24, 38}k | any mismatch |
| I1b: three-way classification | lost-crossing fixtures are "unresolved even under A1–A4"; complete-log fixtures are "conditionally replayable", never "directly observed"; actual capped runs are "directly observed"; the unconditional interval uses m = weight not directly observed | any misclassification, or conditional outcomes counted as identified in the unconditional interval |
| I2: transport inventory | every HTTP attempt, including client-library retries, is logged beneath the retry layer; the client version and effective max_retries are recorded; 0 missing | a transport attempt missing from the log |
| I2b: usage | each transport attempt has usage known or bounded by [0, its max_tokens]; returned token-id counts match usage; transport retries are kept distinct from whole-solver retries | any unbounded or mismatched attempt |
| I2c: event persistence | prompt ids, tool inputs and solver-visible outputs, submissions, restarts, and return or exception events are written before cleanup and truncation | any event needed for replay missing |
| I2d: text reconstruction | `/detokenize(token_ids)` equals the server `text` on 100% of logged responses | any mismatch |
| I3: logprobs | top-5 logprobs present for ≥ 99.9% of generated tokens | below 99.9%, so DeepConf-6 is infeasible in the full bank |
| I4: policy arithmetic | fixtures pass for CAP-ONE(τ), termination-triggered RESTART with fallback, and C-0146's restart at τ with its fallback order | any fixture fails |
| I5: cost | projected full-bank cost ≤ 14 GPU-hours from measured throughput, upper usage bounds, measured retries and the planned audit fraction ρ = 0.10 | > 14 GPU-hours |
| I6: exact cutoff | the server's finish reason for a stop or call token at exactly max_tokens is measured | not measurable; both conventions carried as sensitivity fixtures |
| I7 (descriptive, default vLLM): prefix agreement | the fraction of 15 problems (seed 141) whose direct-8k token stream equals the 38k stream truncated at 8k, plus the distribution of the first-divergence token index, is reported | always reported; no equivalence asserted |
| I8 (descriptive, batch-invariant vLLM at tensor-parallel size 1, only if the installed version supports it): prefix agreement | the same statistic as I7, plus measured throughput relative to default serving | unsupported: recorded as infeasible, and the full bank uses replay with a randomized direct-run audit |

No effect is estimated, so no MDE is computed now. The full bank's MDE is projected from the variance model MDE ≈ 2.80·√(π_τ q_τ / k)/√n, using the Stage-0 reach preview π_τ and a prior range q ∈ [0.2, 0.5]. The efficacy contrast is admitted only if the projected MDE is ≤ 2 accuracy points; otherwise the efficacy run is a D-stage redesign, not a run.

```predictions
setting: no_check
tier: pilot
kind: instrument_validation
model: gpt-oss-120b (reasoning medium, S0 prompt, unmodified tir_submit.solve, tensor-parallel size 1)
real_dry_run: {euler: 10, mathconstruct: 5, seeds: [141, 142, 143], cap_k: 38, direct_cap_8k_seed: 141, batch_invariant_pair_seed: 141}
I1_state_equality_rate_conditionally_replayable: 1.0
I1b_misclassified_fixtures: 0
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
- **Controlled variables:**
  - `solve()` and `main()` are unchanged, with the commit hash frozen.
  - The openai client version and effective max_retries are frozen and recorded. Retries are kept, not disabled.
  - The only instrumentation is a passive logger beneath the retry layer plus event persistence before cleanup. It adds `logprobs=5`, which does not change sampling.
  - S0 prompt; temperature 1.0 and top-p 0.95; 3 reminder messages; 200-call limit; 64k context; the same grader and normalizer.
  - Seed schedule: `seed·1000 + crc32(id) % 997` per attempt, plus `calls` per request.
- **Three-way classification:** as in Analysis §1. The unconditional interval is ΔA ∈ [d_known − m, d_known + m] ∩ [−1, 1], with m the normalised weight not directly observed. The conditional interval uses only the "unresolved even under A1–A4" weight and is labelled conditional. Both are identification intervals, not confidence intervals.
- **Strongest simple baseline:** the direct run of the unmodified `solve()` at cap τ. It is the exact oracle on the mock and the directly observed outcome on the real server.
- **Model / data:** the first 10 Euler problems and the first 5 MathConstruct source problems in SHA-256 order of `T05-79|<id>`. Seeds 141–143 are checked to be unused in `results/` and are not bank seeds.
- **Seeds:** 3 real seeds; 3 mock RNG seeds for the synthetic fixtures.
- **Known-answer / sanity tests (deterministic, CPU):**
  - **KA1 (I1).** A prefix-consistent mock over 100 synthetic attempts × 5 cutoffs. Edge cases:
    - a call token as the last token of a cut response;
    - more than 200 calls;
    - a stop or call token exactly at τ under both server conventions;
    - used tokens ∈ [τ − 15, τ) at the loop top;
    - conflicting finish_reason and stop_reason;
    - more than 3 unsubmitted reminders;
    - a non-final rejected submission followed by a final one;
    - context exhaustion;
    - a terminal submission with no further request;
    - an exception after tool execution;
    - exceptions before and after τ.
  - **KA1b (I1b).** Four fixtures, one per class plus a boundary case: a lost response crossing τ → unresolved; a response lost entirely before τ → conditionally replayable; a complete log → conditionally replayable; an actual capped run → directly observed.
  - **KA2 (I4).** Hand-computed policy outcomes on 12 synthetic attempt pairs.
  - **KA3 (I2, I2b).** A transport failure followed by a successful retry keeps both attempts in the inventory, each with its own usage bound. A lost response gets a [0, max_tokens] bound.
  - **KA4 (identification).** On a synthetic bank with planted values (d_true, m_cond = 0.05, m_unres = 0.02), the conditional interval uses 0.02 and the unconditional interval uses 0.07. Both contain d_true and are clipped to [−1, 1].
  - **KA5 (I7/I8 metric).** Two synthetic token streams that first diverge at index 500 return "disagree, first divergence at 500"; identical streams return "agree".

## Metrics
- **Primary:** pass or fail of I1–I6, each reported separately with failing cases listed. The I7 and I8 agreement rates are reported with the first-divergence distribution.
- **Secondary (descriptive, no inference at n = 15):**
  - counts per class at each τ;
  - transport-retry frequency;
  - per-attempt accuracy; generated, prefill and tool tokens; active-parameter tokens (5.1B × generated tokens);
  - U = 100·acc − 0.5·ktok, with bounded tokens shown as an interval;
  - termination-cause table by 2,000-token bin;
  - reach preview π_τ per cutoff and family;
  - throughput in each serving mode;
  - the projected full-bank MDE over q ∈ [0.2, 0.5].

## Decision rule (outcome → next action)
| Outcome | Interpretation | Claim status change | Next stage |
|---|---|---|---|
| I1–I6 pass, I8 agreement 15/15, projected MDE ≤ 2 points | Replay code validated under A1–A4. Batch-invariant serving makes same-seed direct runs a checkable source of common random numbers. | none | A, then D: full bank under batch-invariant serving, with a randomized direct-run audit (ρ = 0.10) giving an unconditional bound |
| I1–I6 pass, I8 below 15/15 or infeasible, I7 any value | Replay is valid only conditionally; prefix agreement on the real server is not guaranteed | none | D: full bank with replay plus the randomized direct-run audit; contrasts decided only if the unconditional interval (with the violation bound) decides them |
| Projected MDE > 2 points under every route | The efficacy contrast would be underpowered | none | D: redesign (Euler only with more seeds, or a coarser cutoff grid {16k, 38k}); do not run |
| I1 or I1b fails | Replay code or classification is wrong (infeasible as designed) | none | D: repair and rerun the CPU fixtures only |
| I2, I2b or I2c fails | Inventory or event state is incomplete | none | D: repair the logger, rerun Stage 0 |
| I2d fails | Text must come from server-side detokenization | none | switch to `/detokenize`, re-test |
| I3 fails | DeepConf-6 is infeasible | none | full bank without DeepConf-6, reported infeasible |
| I4 fails | Policy code is wrong | none | fix, rerun fixtures |
| I5 fails | The full bank is too expensive | none | D: Euler only or 4 seeds, MDE recomputed |
| GPU-hour ceiling reached before completion | Incomplete instrument validation | none | report completed parts and keep incomplete cases; D decides |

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
        truncate + 3-class classifier; policy fixtures; order sha256('T05-79|id'); seeds 141-143 (check unused)
CPU:  KA1, KA1b, KA2, KA3, KA4, KA5
GPU (default vLLM, tensor-parallel 1): I6 probe; I3 check
      for p in 10 Euler + 5 MathConstruct: for s in 141..143: solve(CAP=38k) via loggers
      for p: solve(CAP=8k, seed 141) via loggers            # directly observed
      I2/I2b/I2c/I2d; I7 = agree(direct8k, trunc(38k, 8k)) + first-divergence index
if vllm supports batch invariance (record version):
      restart server with VLLM_BATCH_INVARIANT=1, tensor-parallel 1
      for p: solve(CAP=38k, s=141); solve(CAP=8k, s=141); I8 = agree(...); throughput ratio
else: I8 = infeasible
descriptive: class counts, termination table, reach preview, projected MDE over q in [0.2, 0.5], I5 projection
enforce aggregate 1.5 GPU-h ceiling throughout; write artifacts; release GPUs; clean temp files; Codex pre-flight
```
~~~

```response
- issue: "The replay classification treats complete logs as reconstructable while real-server prefix and transition assumptions remain unestablished, so the missing-response interval does not bound total uncertainty in capped-policy accuracy."
  decision: accept
  reason: "Outcomes are now classed as directly observed, conditionally replayable, or unresolved even under the assumptions. Replay contrasts are labelled conditional, and the unconditional interval counts every outcome that is not directly observed, unless a randomized direct-run audit in the full bank bounds the replay-violation rate."
- issue: "The proposed C-0154 replay claim collides with the existing C-0154 observation about reference-shaped parsing in the E-0102 reward screen."
  decision: accept
  reason: "Already resolved in the ledger: the replay claim is C-0160 and C-0154 keeps the parser observation; this iteration adds no new replay claim and refers only to C-0160."
- issue: "The stated worst-case generated-token budget excludes whole-solver retries and transport retries that the design preserves."
  decision: accept
  reason: "The figure is relabelled the nominal no-retry allocation; the 1.5 GPU-hour ceiling is enforced in aggregate including retries, probes and in-flight requests; incomplete cases are retained, and projections use upper usage bounds."
```

~~~brief
**What changed.** The restart experiment's instrument check now uses the reviewer's three-way split of outcomes (observed directly, replayable only under assumptions, unresolved). It also measures whether a deterministic server setting can supply the paired samples that make the later comparison statistically powerful.

**Question.** Can logs of the existing solver, cut at a smaller token limit, stand in for runs at that limit? And can the real server reproduce the same tokens for the same seed, so the policies being compared share their randomness?

**Result.**
- Results replayed from logs count as conditional. Only actual capped runs count as observed, and bounds without assumptions treat everything else as unknown.
- A rough calculation (speculative inputs) puts the smallest detectable accuracy difference at about 3.9 points if each policy gets its own random samples, but about 2 points if they share samples. The expected effect is 1 to 2 points, so shared samples are needed.
- The check compares direct 8,000-token runs with the first 8,000 tokens of the long runs, under vLLM's default mode and its batch-invariant mode (a setting that makes outputs independent of how requests are batched).

**Why we think so.** Reasoning from the solver code and the vLLM documentation. Nothing has been run yet.

**What would prove it wrong.** A mock mismatch, a misclassified outcome, a request missing from the cost inventory, or a projected detectable difference above 2 points.

**Disagreements.** None open. The reviewer has not seen this revision.

**Next.** Instrument check: 15 problems, at most 1.5 GPU-hours. Then the full-experiment design review (about 12 to 14 GPU-hours).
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

The method candidate is C-0146: restart at a cutoff chosen by cross-fitting across problem folds, with a fixed answer fallback. It is compared with:
- capped single attempts;
- the existing restart rule with the same fallback;
- Progressive-Hint Prompting;
- short-1@2;
- a six-trace DeepConf adaptation;
- ASC-2;
- a provenance-gated second attempt.

A rough power calculation (reasoning only) says a 1–2 point effect is detectable only if the compared policies share their random samples.

The instrument idea C-0160 (reasoning only) is conditional replay: cut fully logged 38,000-token attempts at smaller limits. Outcomes are split three ways: observed directly, replayable only under stated assumptions, and unresolved. Conditional results are labelled as such. Unconditional conclusions need direct capped runs or a randomized audit of replay against direct runs.

The next check also measures whether the real server, in its default or batch-invariant mode, reproduces the same tokens for the same seed.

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

Part A also dropped exact-prefix branching, further stored-row recomputation and the chunked solver. C-0132 (restart beats continuing over a fixed window) is parked. Threads T01, T02 and T04 were stopped for missing metadata.
## Open questions and next step
- **Part A.** We don't know yet:
  - whether the replay code is correct (a CPU mock test answers it);
  - how often the real server reproduces the same tokens at a smaller limit;
  - whether batch-invariant serving fixes that;
  - how often first attempts reach each cutoff.

  Next: the instrument check (15 problems, at most 1.5 GPU-hours). Then the full-bank design review (about 12–14 GPU-hours), admitted only if the projected smallest detectable difference is at most 2 accuracy points.
- **Parts B and P** continue in their own threads on fresh generation.

Infeasible, falsified and imprecise outcomes are kept apart throughout.
~~~

```threads
threads:
  - problem: C-0100
    key_hypothesis: C-0145
    key_solution: C-0146
    why: "Whether failed first attempts stop early (C-0145) decides if a cutoff restart (C-0146) can matter, and the instrument check shows whether paired samples can make that comparison powerful enough."
```

## Vote

All three gate objections are accepted. The claim-ID collision was already fixed in the ledger. The one structural addition is measuring real-server prefix agreement under batch-invariant serving, because that agreement sets the full bank's power and gives a route to unconditional bounds. The ticket stays a pilot-tier instrument check (≤ 1.5 GPU-hours) with no claim changes. If the gate admits it, A analyses its results next.

T05 has now been through several design rejections over a ≤ 1.5 GPU-hour instrument run. I flag that for the PI without blocking.

```vote
next: A
focus: [C-0160, C-0146, C-0145, C-0144, C-0117, C-0118, C-0113, C-0114]
reason: "Analyse the at most 1.5 GPU-hour instrument check, which tests replay code for the Euler/MathConstruct restart experiment on a fake server and measures whether the real server repeats the same tokens for the same seed, before designing the 12-14 GPU-hour test of C-0146 (cross-fitted cutoff restart)."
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
escalate_reason: "Thread T05 (Part A restart frontier) has had its 1-1.5 GPU-hour instrument check rejected at the design gate several times in a row; if this revision, which adopts every reviewer counter-proposal, is rejected again, please decide whether a pilot-tier instrument check may run after the quick pre-flight, as the pilot tier intends."
review_request: true
```

Sources:
- [Don't Overthink it. Preferring Shorter Thinking Chains for Improved LLM Reasoning (arXiv:2505.17813)](https://arxiv.org/abs/2505.17813)
- [Deep Think with Confidence (arXiv:2508.15260)](https://arxiv.org/abs/2508.15260)
- [Deterministic Inference across Tensor Parallel Sizes That Eliminates Training-Inference Mismatch (arXiv:2511.17826)](https://arxiv.org/pdf/2511.17826)
- [vLLM docs: batch invariance](https://docs.vllm.ai/en/stable/features/batch_invariance/)