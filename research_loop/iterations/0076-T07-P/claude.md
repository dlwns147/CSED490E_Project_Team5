# Iteration 76 · Stage P · Thread T07 (Part P: no-check proof generation) — PSCREEN-PREP v4

## Summary

This round repairs the preparation ticket for thread T07. Thread T07 covers Part P: no-check generation methods for hard natural-language proofs. The gate rejected PSCREEN-PREP v3 at iteration 71 for one major reason and three minor ones.

- **Major.** The ticket's 1.5 GPU-hour limit could not be enforced. I checked the reviewer's claim in the code and it holds:
  - `host/rloop/rloop/jobs.py:51-52` writes the job-ledger row only after the subprocess exits.
  - `host/rloop/tools/gpu-server_job.sh:8` hard-codes `gpus 0, gpu_h 0`.
  - So no live GPU-hour total exists for a running job [OBS:host/rloop/rloop/jobs.py] [OBS:host/rloop/tools/gpu-server_job.sh].
- **Minor.** The other three issues were:
  - a sample-size formula used outside its valid range;
  - a cancellation cost measured at 8k tokens and extrapolated to other cutoffs;
  - a discrimination table that wrongly called one hypothesis the only one predicting falling validity.

I accept all four. PSCREEN-PREP v4 adds an independent live budget watchdog that is tested on a synthetic clock before any GPU is used, and applies the three textual fixes. Nothing else changes, no claims are added, and nothing has been measured. I am fairly confident the ticket is now executable. Confidence in every scientific claim is unchanged, which means reasoning only.

## Analysis

### Response to the iteration-71 review

**1. The budget guard cannot work from `jobs.jsonl` (major): accept.**

v4 adds `host/proof/budget_guard.py`. It runs as a separate process from the generator, so a hung generation loop cannot stop it. It tracks every GPU allocation ℓ (a vLLM server process group on g_ℓ gpu-server GPUs). Each allocation is counted from the launch command, model loading included, until `nvidia-smi` shows no process from that group on its GPUs.

The live total is B(t) = B_completed + Σ_{ℓ active} g_ℓ·(t − t_ℓ,start)/3600, where each allocation id is counted once [INFER].

- **Phase allowances, in GPU-hours:**

  | Phase | Allowance (GPU-h) |
  |---|---|
  | Grader controls (G0) | 0.15 |
  | Generation | 0.85 |
  | Forks | 0.07 |
  | Live cancels | 0.03 |
  | Judging | 0.35 |
  | Shutdown reserve | 0.05 |

  The allowances sum to 1.50. Unused allowance carries forward to the next phase, never backward.
- **Soft stop.** When the phase total plus the projected drain cost (active GPUs × 90 s) reaches the phase allowance, the guard writes a stop file. The generator checks that file before every request and stops issuing new requests. In-flight streams are cancelled.
- **Hard stop.** At 1.45 GPU-hours in total, the guard sends SIGTERM to every active process group, then SIGKILL after 60 s. The 0.05 GPU-hour reserve covers this.
- **Usable partial data.** Generation runs problem by problem, in manifest order. If generation is stopped, the attempts of the in-flight problem are labelled BUDGET_CENSORED and that problem is dropped from replay. Finished problems stay usable. The report states the number of complete problems.
- **Reconciliation.** The guard writes one `jobs.jsonl` row per allocation (`name: gpu-alloc:<id>`) with its measured `gpu_h`. The wrapper's own rows carry 0 GPU-hours, so summing all rows does not double count. Test 0 checks that the sum of allocation rows equals the final B(t) within 10⁻⁶ GPU-hours and that each allocation id appears exactly once.
- **Synthetic-clock demonstration (new test 0, CPU, run before any GPU job).** The guard runs with an injected clock and mock process handles in six scenarios:
  - a single allocation that crosses both stop levels;
  - two overlapping allocations, the 120b and 20b servers;
  - a crashed allocation followed by a retry allocation;
  - a guard restart in the middle of the run, which must resume from the live file without double counting;
  - a process that ignores SIGTERM, which must receive SIGKILL;
  - a phase that finishes under its allowance, whose remainder must carry forward.

  The test passes if every stop fires within one clock tick of its computed time, the simulated B never exceeds 1.50 in any scenario, and every ledger reconciles.

**2. Non-inferiority sample size computed for non-positive distances (minor): accept.** n_req = (2.80·κ·s_D/D)² is reported only when D > 0. When D = Δ_A^plan + m ≤ 0, the report says "no finite sample-size target under this planning alternative" [INFER]. That outcome is kept separate from "variance unresolved", which means zero discordant problems.

**3. Cancellation overrun extrapolated beyond where it was measured (minor): accept.**
- The line formerly called "deployed cost" is renamed "8k-overrun sensitivity".
- Replay cost is the primary cost line.
- No claim about deployment cost is made from PREP.
- A main screen that makes deployment-cost claims must measure cancellation overrun under the selected cutoff and the selected concurrency.

**4. The discrimination table overstated which hypothesis predicts falling validity (minor): accept.**
- C-0120 (late-finishing proofs are less often valid) predicts the negative within-problem late-minus-early validity contrast directly.
- C-0106 (local errors accumulate at a constant per-step hazard) can produce the same marginal contrast, because late completions tend to be longer proofs with more necessary inference steps and so more chances for an error [INFER].
- Adjusting for proof length stays descriptive, because tokens are not a validated count of inference steps. PREP adds no annotation work.

### Hypotheses and solutions (unchanged; restated so this section stands alone)

**Problem C-0102.** Can a generation-side method raise the number of valid natural-language proofs per charged token without any check at answer time? Accuracy is measured offline only.

**Competing explanations of how proof validity relates to length** (all reasoning only):

| Hypothesis | Yield p·F(b)/M(b) vs cutoff b | Validity among completions vs completion time, within problem | Pooled association vanishes within problem | Grader false-accept varies with length |
|---|---|---|---|---|
| C-0104: censoring only (validity independent of completion time) | may vary | flat | yes | no |
| C-0107: long thinking wastes tokens (yield version) | peaks below 48k | not predicted | not predicted | no |
| C-0120: late completions less valid | not predicted | falls (direct prediction) | no | no |
| C-0106: constant per-step error hazard | not predicted | can fall through step exposure of longer proofs | no | no |
| C-0108: difficulty composition | not predicted | flat | yes | no |
| C-0110 / C-0111: grading or accounting artifact | not predicted | apparent fall that vanishes after audit | not predicted | yes |

In this table:
- p is the per-problem rate of valid completed proofs;
- F(b) is the fraction of attempts that complete by cutoff b;
- M(b) is the mean charged tokens at cutoff b.

The measurement with the most discriminating power per GPU-hour is still the within-problem late-minus-early validity contrast among natural completions, with an audit subsample. The C-0106 and C-0120 separation needs length adjustment on top of it. That measurement belongs to the main screen. PREP reports it descriptively and does not discriminate [INFER].

**Solutions under test:**

- **C-0138 (lead): restart at a development-selected cutoff.** Run fresh attempts one after another, stop each at b tokens, submit the first completed proof, and give up after K attempts.
  - Under independent attempts, the utility is U_i = N_i·u_i(b), with N_i = Σ_{j<K}(1−F_i(b))^j and u_i(b) = 100·G_i(b) − 0.5·M_i(b)/1000 [INFER].
  - Strongest simple baselines: the development-selected fixed cap, and the matched-cost mixture of caps.
  - Trivial explanations that could fake a gain: capping alone; lower effort alone (C-0140); a grader that favours short proofs (C-0111).
  - Closest work: short-1@k selects the first chain to finish thinking and describes sequential execution [FACT:arXiv:2505.17813]. Our delta is narrowed to a fixed development-selected cutoff with submit-first-completed, evaluated on full-proof validity.
- **C-0139: force the proof at a 16k thinking cap.** Budget forcing is prior work [FACT:arXiv:2501.19393]. PREP uses an exact token-prefix fork and reports the forcing bound descriptively only.
- **C-0140 (medium reasoning effort) and C-0141 (gpt-oss-20b-first cascade).** Both are rival baselines read out in the main screen.

I re-checked the graveyard and none of these duplicates an entry. I kill nothing this round, because no candidate has new evidence against it.

**Rule 11 (minimum detectable effect, MDE).** PREP makes no effect claim. It produces the paired spreads s_D from which the main screen's MDE ≈ 2.80·s_D/√n is computed, so the power gate applies to the main screen.

## Open questions

- **Can a gpu-server lane serve gpt-oss-120b with a 65,536-token context at the usual memory fraction?** Unknown. The cheapest check is the startup assertion in PREP.
- **Can the guard's allocation detection follow vLLM worker subprocesses that leave the launching process group?** Unknown. Test 0 uses mock handles. The cheapest real check is a 2-minute 20b server launch-and-kill smoke test, run before generation and charged to the G0 allowance.
- **Are at least 6 strict-qualifying positive controls available among the 30 Open Proof Corpus (OPC) candidates?** Unknown. Claude's certification read decides.
- **What is the per-problem completion rate, throughput and paired spread?** Unknown. These are exactly what PREP measures.

## Ranked shortlist

1. **PSCREEN-PREP v4.** The only repaired blocker was budget enforcement. It is the cheapest action that makes Part P measurable.
2. **Main screen** (C-0138 lead; readouts for C-0140, C-0141, C-0142 and C-0107), designed from PREP's planning report.
3. **16k forcing ticket** (C-0139), only if PREP's forced-proof readout justifies it.

## Knowledge updates

```claims-jsonl
{"op":"update","id":"C-0138","notes":"Iteration 76 P: the preparation ticket is PSCREEN-PREP v4. It is unchanged from v3 except that (a) a separate live watchdog enforces the 1.5 GPU-hour cap from allocated GPUs times elapsed allocation time, with phase allowances, soft and hard stops, a 0.05 GPU-hour shutdown reserve and per-allocation ledger rows, demonstrated on a synthetic clock before any GPU use, because the existing job ledger records GPU-hours only after a job ends and the gpu-server wrapper records zero; (b) the cancellation-overrun line is labelled an 8k-overrun sensitivity and no deployment-cost claim is made; (c) required sample sizes are reported only for positive planning distances."}
{"op":"update","id":"C-0120","notes":"Iteration 76 P: this claim directly predicts a negative within-problem late-minus-early validity contrast among completed proofs, but constant per-step error accumulation (C-0106) can produce the same marginal contrast because late completions tend to be longer proofs with more inference steps; separating the two needs length adjustment in the main screen, and the preparation run reports the contrast descriptively only."}
{"op":"update","id":"C-0106","notes":"Iteration 76 P: constant per-step error accumulation can produce a falling within-problem validity with completion time through greater inference-step exposure of longer proofs, so a negative late-minus-early validity contrast alone does not discriminate this claim from late-completion degradation (C-0120); token length is not a validated step count."}
{"op":"update","id":"C-0139","notes":"Iteration 76 P: unchanged design; the forcing fork's generation and offline grading costs are covered by the preparation run's live budget watchdog under a separate 0.07 GPU-hour fork allowance."}
```

```refs-jsonl
{"id":"arXiv:2505.17813","title":"Don't Overthink it. Preferring Shorter Thinking Chains for Improved LLM Reasoning"}
{"id":"arXiv:2501.19393","title":"s1: Simple test-time scaling"}
{"id":"arXiv:2506.21621","title":"The Open Proof Corpus: A Large-Scale Study of LLM-Generated Mathematical Proofs"}
```

```graveyard-jsonl
```

```response
- issue: "The proposed 1.5 GPU-hour guard reads jobs.jsonl, but the existing logger appends accounting only after job completion and the gpu-server wrapper records zero GPU-hours."
  decision: accept
  reason: "Verified in jobs.py lines 51-52 and gpu-server_job.sh line 8; v4 adds a separate watchdog process computing B(t) from allocated GPUs times elapsed allocation time, with phase allowances, a soft stop before the allowance, a hard stop at 1.45 GPU-hours with a 0.05 reserve, problem-boundary censoring so partial data stays usable, per-allocation ledger rows that reconcile without double counting, and a six-scenario synthetic-clock test run before any GPU job."
- issue: "The non-inferiority sample-size formula squares the planning distance even when it is at or below zero."
  decision: accept
  reason: "n_req is reported only for D > 0; otherwise the report states that no finite sample-size target exists under that planning alternative, kept separate from unresolved variance."
- issue: "The deployed-cost line extrapolates 8k cancellation overrun to other cutoffs and concurrent policies."
  decision: accept
  reason: "The line is renamed an 8k-overrun sensitivity, replay cost is primary, and any deployment-cost claim requires overrun measured under the selected configuration in the main screen."
- issue: "The discrimination table says only the late-completion hypothesis predicts declining validity, although constant-hazard accumulation can also produce it."
  decision: accept
  reason: "The table now marks C-0120 as the direct prediction and C-0106 as able to produce the same marginal contrast through step exposure; length adjustment stays descriptive and no annotation is added to PREP."
```

```concept
flowchart LR
  P[10 dry-run OPC problems] --> H["120b high, 6 x 48k"]
  P --> M["120b medium, 3 x 48k"]
  P --> S["20b high, 3 x 48k"]
  W["live GPU-hour watchdog (changed)"] -.stop file / kill.-> H
  W -.-> M
  W -.-> S
  H --> F["fork at 16k: exact token prefix"]
  H --> R["replay frozen grid"]
  R --> J["strict judge x2, offline"]
  M --> J
  S --> J
  F --> J
  J --> O["planning report: replay cost + 8k-overrun sensitivity (changed)"]
```

~~~prereg
# Preregistration — PSCREEN-PREP v4: configuration, instrument tests, live budget guard and dry run for the natural proof-attempt screen

- Type: diagnostic (pilot tier; changes no claim status)
- Part: P (proofs), standard no-check setting; judging is offline measurement only and is never charged to a policy
- Target claims: C-0138 (primary), C-0107, C-0120, C-0106, C-0139, C-0140, C-0141, C-0142 (descriptive planning readouts only)
- Question (one sentence): Can the natural proof-attempt screen be run exactly as configured below, inside a live-enforced 1.5 GPU-hour budget, with passing guard, context, accounting, replay and grader tests, and what are the planning spreads, completion profiles and costs from which the main-screen design will be written?
- Depends on: none. The main-screen prereg is written only after this ticket's results are analyzed.
- Changes from v3: (1) live budget watchdog and test 0; (2) n_req only for D > 0; (3) the deployed-cost line becomes the 8k-overrun sensitivity; (4) C-0106 is listed beside C-0120 for the late-minus-early contrast. Everything else is identical to v3.

## Hypotheses under test & predictions
| Hypothesis (claim id) | Predicted outcome if true | Predicted outcome if false |
|---|---|---|
| The instrument executes as configured and within budget (supports the C-0138 design) | Test 0 (guard) and CPU tests 1–4 pass before any generation; replay recount matches 20 of 20 attempts; request-error rate at most 2%; ungraded rate at most 5%; final reconciled GPU-hours at most 1.50 | Any failure or rate above threshold: infeasible as designed (not falsified); the named component is repaired |
| The strict judge discriminates (prerequisite for the C-0110 / C-0111 readouts) | Among Claude-certified strict controls, at least ceil(0.8·n_c) accepted and at least ceil(0.8·n_c) of their broken counterparts rejected | Fewer in either class: grader unfit, ticket stops before generation. If n_c < 6: grader reported as an unresolved prerequisite (not failed); generation proceeds with the grader labelled uncertified |
| Planning quantities are estimable (main-screen design) | For each primary contrast, at least one discordant problem, so s_D > 0 | Zero discordance: "variance unresolved", no n_req |

## Configuration artifact (written to `results/proof/pscreen_prep/config.json`, sha256 logged before any GPU call)
- **Models.** gpt-oss-120b and gpt-oss-20b from the local checkpoint directories. The sha256 of each `config.json` and tokenizer file is recorded. Active parameters are read from the config and reported.
- **Server context.** vLLM is launched with `--max-model-len 65536`, overriding the lane default of 40,960. At startup the entry point reads the served `max_model_len` and aborts if it is below 65,536.
- **Generation transport.**
  - Raw harmony completions via `/v1/completions`, with the prompt passed as token IDs.
  - System header: `Reasoning: <effort>`, with the date frozen as the literal string `2026-12-03`, not the wall clock.
  - User message: `<problem>\n\nWrite a complete and rigorous proof.`
  - Generation starts at `<|start|>assistant`, so the model opens its own channels.
  - Sampling: temperature 1.0, top_p 1.0, logprobs = 5 with `return_tokens_as_token_ids`.
  - max_tokens 48,000. Every prompt is tokenized first and must satisfy prompt_tokens + 48,000 ≤ 65,536.
  - Seed = crc32("pid|arm|j") mod 2^31.
- **Arms per problem.** 120b high: 6 attempts. 120b medium: 3 attempts. 20b high: 3 attempts. Order: problem-major in manifest order. Within a problem the arms are issued concurrently.
- **Channels and completion.**
  - Thinking = every generated token before the first `<|channel|>final<|message|>`. Writing = final-channel tokens.
  - An attempt is COMPLETED at cutoff b if and only if its final channel ends with `<|return|>` at cumulative generated tokens ≤ b.
  - Special-token IDs are read from the tokenizer at build.
- **Terminal categories.**
  - COMPLETED.
  - EMPTY_FINAL.
  - NO_FINAL.
  - TRUNCATED: reached 48k (administrative censoring).
  - ERROR: the request failed.
  - BUDGET_CENSORED: cancelled by the watchdog. The whole problem is then dropped from replay and its count is reported.
  - Only COMPLETED attempts submit.
- **Errors and retries.** An ERROR attempt is charged the tokens generated before the error. One same-seed retry is made and logged, and its tokens go to the measurement-overhead line. The retry is not replayed.
- **Judge.**
  - Prompt: the `JUDGE` string of `host/proof/opc_sel.py` (sha256 recorded), on gpt-oss-120b at medium effort, temperature 0.7, top_p 0.95, max_tokens 16,000.
  - Context check: the tokenized judge input must satisfy input + 16,000 ≤ 65,536. Otherwise the outcome is UNGRADED_CONTEXT.
  - Verdict parse: only an explicit final `\boxed{CORRECT}` or `\boxed{INCORRECT}`. The narrative-word fallback is disabled.
  - Outcomes: GRADED, UNGRADED_CONTEXT, UNGRADED_TRUNCATED, UNGRADED_PARSE, UNGRADED_ERROR. No ungraded outcome counts as INCORRECT.
  - Readings: two, r ∈ {1, 2}, with seed r·1000 + crc32("pid|arm|j|kind") mod 997. Reading 1 is primary. Reading 2 is used for agreement only.
  - Judge tokens are a measurement cost and are never charged to any policy.
- **Replay policies (frozen grid; no selection in this ticket; exact expectations over all ordered tuples of distinct attempts).**
  - **ONE@b:** b ∈ {8, 16, 24, 32, 48}k, cost min(L, b), where L is the attempt's total generated tokens.
  - **RESTART(b,K):** b ∈ {8, 12, 16, 24, 32}k, K ∈ {2, 3}. Each attempt is charged min(L_j, b). Submit the first attempt COMPLETED by b. If none completes, V = 0.
  - **WHOLE-FIRST-k:** k ∈ {2, 3}, lockstep clock on cumulative generated tokens.
    - t* is the first completion position among the k attempts.
    - Each attempt is charged min(L_j, t*). Ties go to the lower tuple index.
    - If none completes by 48k, cost is Σ min(L_j, 48k) and V = 0.
  - **THINK-FIRST-k:** k ∈ {2, 3}, lockstep clock on thinking tokens.
    - t* is the first entry into the final channel. Ties go to the lower tuple index.
    - Competitors are charged min(L_j, t*), except an attempt that ended earlier without a final channel, which is charged its own L_j.
    - The selected attempt is charged its full length up to 48k. If its write-up fails, V = 0, with no fallback to a cancelled competitor.
    - If no attempt enters the final channel by 48k, cost is Σ min(L_j, 48k) and V = 0.
  - **MEDIUM:** one 120b-medium attempt at 48k.
  - **CASCADE(b_s):** b_s ∈ {16, 32, 48}k. One 20b attempt capped at b_s; if it completes, submit it, otherwise run one 120b-high attempt at 48k. Tokens and active-parameter tokens are both reported.
- **Cost lines.** Replay cost is primary. The **8k-overrun sensitivity** adds ô × (the number of cancellations a policy issues), where ô is the mean overrun measured by the 10 live cancels at 8k. It is labelled as an extrapolation and supports no deployment-cost claim.
- **Forcing fork (descriptive, C-0139).**
  - Implemented by a new `force_fork` function. The legacy `think_cuts` helper is not used.
  - Every 120b-high attempt still thinking at 16,000 generated tokens is forked once.
  - The request is the prompt token IDs, then the first 16,000 generated IDs, then the token IDs of `<|end|><|start|>assistant<|channel|>final<|message|>`, and nothing else.
  - The forced proof has max_tokens 6,000 and seed = attempt seed + 1.
  - Its charged cost is 16,000 plus the forced-proof tokens.
- **Audit.**
  - Claude re-reads proofs blind to the judge verdict, the arm and the length, using the strict criteria of the JUDGE prompt.
  - Every UNGRADED completed proof is audited with ρ = 1, and its audit label H replaces the judge label.
  - GRADED proofs are Poisson-sampled with ρ = 0.6 if J = CORRECT and 0.3 if J = INCORRECT, using a numpy generator with seed 20261205.
  - A_π = (1/n) Σ_i [Σ_a q_{π,ia}Ĵ_ia + Σ_{a∈S_i} q_{π,ia}(H_ia − Ĵ_ia)/ρ_ia], where q is the exact tuple share in which π submits attempt a and S_i is the audited set.
  - Problem-clustered bootstrap, labelled "audit-label accuracy", not ground truth. All-wrong and all-right bounds for ungraded proofs are reported before audit.
- **Hazards.**
  - (a) Whole-proof completion hazard on generated tokens.
  - (b) Thinking-termination hazard on thinking tokens.
  - Bins in thousands of tokens: [0,4), [4,8), [8,12), [12,16), [16,24), [24,32), [32,40), [40,48].
  - TRUNCATED attempts are right-censored. The other non-completed categories are competing events.
  - The yield curve p·F(b)/M(b) is reported separately.
- **Live budget watchdog (new).**
  - Module `host/proof/budget_guard.py`, run as a separate process.
  - Allocation ℓ runs from the server launch command until `nvidia-smi` shows no process of that group on its g_ℓ GPUs.
  - Live total: B(t) = B_completed + Σ_active g_ℓ(t − t_ℓ,start)/3600, written every 30 s to `results/proof/pscreen_prep/budget_live.jsonl`.
  - Phase allowances in GPU-hours: G0 0.15, generation 0.85, forks 0.07, cancels 0.03, judge 0.35, shutdown reserve 0.05. Unused allowance carries forward only.
  - Soft stop: when the phase total + (active GPUs × 90 s)/3600 reaches the phase allowance, write the stop file. The generator checks it before every request and cancels in-flight streams.
  - Hard stop: at B = 1.45, SIGTERM to every active process group, then SIGKILL after 60 s.
  - At most 2 concurrent allocations: the 120b server and the 20b server.
  - On exit the guard appends one `jobs.jsonl` row per allocation (`gpu-alloc:<id>`, gpus, secs, gpu_h). Wrapper rows carry 0 GPU-hours, so the sum is not double counted.

## Design
- **Manipulated variable:** none beyond the fixed arms. Policies are replayed offline.
- **Controlled variables:** every field of the configuration artifact; fresh sessions; one frozen prompt.
- **Strongest simple baseline:** ONE@48k and the fixed-cap grid ONE@b. MEDIUM, WHOLE-FIRST-k, THINK-FIRST-k and CASCADE are replayed beside them. The matched-cost mixture of caps is descriptive, and marked unavailable where the frontier does not reach a policy's cost.
- **Model / data:** 10 problems drawn with numpy seed 20261203 from `nlp_data/proof/opc/sel_items.json`, splits S2test, S3 and S4, without reading labels. The manifest and its sha256 are written before generation. S1 and S2dev are excluded because they were used to develop the judge.
- **Seeds:** 6 / 3 / 3 independent attempts per problem per arm.
- **Statistical criterion:** none for effects (pilot diagnostic). Problem-clustered bootstrap intervals are descriptive only.
- **Known-answer / sanity tests, in order.** A failure stops the ticket as infeasible, not falsified.
  0. **Guard (CPU, synthetic clock).** Injected clock and mock process handles, in six scenarios:
     - one allocation crossing both stop levels;
     - two overlapping allocations;
     - a crash plus a retry allocation;
     - a guard restart resuming from the live file;
     - a SIGTERM-ignoring process that must receive SIGKILL;
     - phase carry-forward.

     Pass when every stop fires within one tick of its computed time, the simulated B never exceeds 1.50, each allocation id appears once in the ledger, and the ledger sum equals the final B within 10⁻⁶. A real smoke test follows: launch and kill a 20b server for about 2 minutes, which must account for all its GPU processes, including vLLM workers. It is charged to G0.
  1. **Accounting (CPU).** Synthetic attempts of every terminal category, plus ties, all-failed problems and ungraded proofs, reproduce hand-computed submissions, denominators, replay cost and the 8k-overrun sensitivity for every policy, including THINK-FIRST with a failed write-up.
  2. **Planted effect (CPU).** Planted RESTART(16k,2) − ONE@48k utility gains of 0 and +4 U are covered in at least 91% of 300 replications, each with 1,000 bootstrap draws.
  3. **Closed form (CPU).** Replay matches N_i·G_i(b) and N_i·M_i(b) within Monte Carlo error.
  4. **Context and structure.** All four checks must pass:
     - the served max_model_len is 65,536;
     - every prompt fits the context;
     - a mock `force_fork` request equals prompt IDs + 16,000 generated IDs + the channel-transition IDs, and nothing else;
     - the parser accepts only explicit verdicts.
  5. **Grader (GPU, before generation).**
     - Pool: 30 human-correct OPC proofs from S2test/S3/S4 problems outside the manifest, ordered by numpy seed 20261204.
     - Claude certifies candidates in that order against the strict rubric, blind to any judge output. The first ≤10 qualifying ones from distinct problems become controls.
     - Each control gets one counterpart with a necessary step replaced by a false claim, confirmed consequential by a blind strict re-read. Controls and counterparts are frozen before any judge call.
     - Pass: at least ceil(0.8·n_c) controls accepted and at least ceil(0.8·n_c) counterparts rejected. If n_c < 6, the test is unresolved, the grader is labelled uncertified, and generation proceeds.
  6. **Replay (GPU).** For 20 random attempts, token counts and channel boundaries recomputed from logged IDs equal the logged values. Then 10 live streaming cancels at 8k.

## Metrics
- **Primary (diagnostic):**
  - pass or fail of tests 0–6;
  - request-error rate and ungraded rate;
  - final reconciled GPU-hours;
  - the number of BUDGET_CENSORED problems;
  - the planning report, with no admission verdict.
- **Contrasts:**
  - each RESTART grid cell minus ONE@48k, and minus each fixed cap;
  - WHOLE-FIRST-k and THINK-FIRST-k minus ONE@48k;
  - THINK-FIRST-k minus WHOLE-FIRST-k;
  - MEDIUM minus ONE@48k, and minus each grid cell;
  - CASCADE minus ONE@48k.
- **Per contrast:**
  - the point estimate;
  - the paired across-problem SD s_D and the number of discordant problems;
  - n_req = (2.80·κ·s_D/D)² for κ ∈ {1, 1.5, 2, 3}, **only when D > 0**.
- **Planning distance D:**
  - 2.0 U for utility superiority.
  - For accuracy non-inferiority with margin m = 5 points, D = Δ_A^plan + m, for Δ_A^plan ∈ {observed point estimate, 0, −2.5}.
  - If D ≤ 0: "no finite sample-size target under this planning alternative".
  - If there are zero discordant problems: "variance unresolved".
- **Secondary:**
  - tokens, active-parameter tokens, wall-clock and GPU-hours by arm and by phase;
  - terminal-category and judge-outcome rates;
  - both hazards, writing duration and the yield curve;
  - validity among completions by completion bin: descriptive, because C-0120 predicts a decline directly and C-0106 can produce one through step exposure;
  - forced-proof validity versus continued validity, with eligible counts, and the descriptive forcing bound;
  - agreement between judge readings 1 and 2;
  - audit false-accept and false-reject rates with Clopper–Pearson intervals;
  - corrected accuracy, uncorrected accuracy and the bounds per policy;
  - the 8k cancellation overrun.

```predictions
- id: kat_guard
  metric: budget_guard_synthetic_clock_tests_pass
  expect: true
- id: kat_accounting
  metric: accounting_test_pass
  expect: true
- id: kat_planted
  metric: planted_coverage_min
  expect: ">= 0.91"
- id: kat_context
  metric: context_and_structure_tests_pass
  expect: true
- id: kat_replay
  metric: replay_recount_match
  expect: "20/20"
- id: kat_grader
  metric: grader_accept_and_reject_fraction_of_certified_controls
  expect: ">= 0.8 and >= 0.8"
- id: error_rate
  metric: request_error_rate
  expect: "<= 0.02"
- id: ungraded_rate
  metric: ungraded_fraction_of_completed_proofs
  expect: "<= 0.05"
- id: budget
  metric: reconciled_gpu_hours
  expect: "<= 1.5"
```

## Decision rule (outcome → next action)
| Outcome | Interpretation | Claim status change | Next stage |
|---|---|---|---|
| Test 0 fails, or the guard smoke test misses a GPU process | Budget enforcement unreliable; no generation spent | none | D: repair the guard |
| Test 1, 2, 3 or 4 fails | Accounting, replay, context or structure faulty; infeasible as designed | none | D: repair the named component and rerun |
| Test 5 fails | Grader unfit; no generation spent | none | D: grader repair or another offline instrument |
| Test 5 unresolved (n_c < 6) | Grader uncertified, not failed | none | Generation proceeds; A, then P/D to find a certified control source |
| Test 6 fails, error rate > 2%, or ungraded rate > 5% | Replay, serving or judge capacity unreliable | none | D: repair and rerun |
| Budget hard stop with fewer than 6 complete problems | Infeasible as budgeted; throughput planning number obtained | none | A: re-budget from the measured throughput |
| All tests pass | Instrument executable; planning report available | none | A, then P/D: main-screen prereg with cross-fitted selection, a selection-aware audit, and cancellation measured at the selected configuration |
| All pass, but every primary contrast needs n_req > 600 problems at κ = 1.5, or has no finite target | Main screen likely underpowered | none | P: redesign before any main run |

## Budget
- **Cap:** 1.5 GPU-hours, enforced live by the watchdog. Phase allowances: G0 0.15, generation 0.85, forks 0.07, cancels 0.03, judge 0.35, reserve 0.05.
- **Planning figures (speculation):** generation about 0.8, forks about 0.05, judging about 0.3, controls about 0.05 GPU-hours.
- **Labour:** Claude's certification and audit reading are labour, not GPU-hours.
- **Wall-clock and hardware:** at most 6 h on gpu-server, any of GPUs 0–7, with at most 2 concurrent allocations. CPU tests, replay and statistics run on CPU. GPU memory and temporary files are cleaned on exit.
- **Entry point:** `host/proof/pscreen.py` with `host/proof/budget_guard.py`, written by Claude and run through `python -m rloop job`.

## Pseudocode
```
config:   write config.json -> sha256
cpu:      test 0 (guard, synthetic clock, 6 scenarios); tests 1-3; test 4 (context, force_fork structure, parser); stop on failure
guard:    start budget_guard (separate process); 20b launch/kill smoke under G0 allowance
manifest: 10 problems (seed 20261203); certify strict controls (seed 20261204), write counterparts -> freeze
g0:       judge controls/counterparts; stop if unfit; mark uncertified if n_c < 6
gen:      problem-major: 120b-high x6, 120b-medium x3, 20b-high x3 @48k; check stop file before each request;
          on soft stop cancel in-flight, mark that problem BUDGET_CENSORED
fork:     force_fork for 120b-high attempts thinking at 16k (fork allowance)
cancel:   10 live cancels at 8k -> overrun (cancel allowance)
replay:   test 6 recount; exact tuple replay -> acc, tokens, active-param tokens, U; replay cost + 8k-overrun sensitivity
judge:    readings 1 and 2 (judge allowance); outcome categories
audit:    ungraded rho=1; Poisson 0.6/0.3; normalized HT; bounds; problem bootstrap
report:   hazards, yield, categories, forcing readout, planning table (n_req only for D>0), reconciled GPU-h per allocation and phase; cleanup gpu-server
```
~~~

~~~brief
**What changed.** Nothing new was measured. The proof preparation run was repaired so its 1.5 GPU-hour limit is actually enforced while it runs. That was the last major objection from the reviewing model.

**Question.** For gpt-oss-120b writing hard competition proofs with nothing checking the answer, can we reliably measure policies such as "restart at a token cutoff" against one long attempt, fixed cutoffs, lower reasoning effort, a small-model-first cascade and first-to-finish selection, without overspending?

**Result.** The project's job log records GPU usage only after a job ends, and the gpu-server wrapper records zero. So the old design could not stop itself at its budget. Version 4 adds a separate watchdog process:
- It counts GPUs times elapsed time for every running model server.
- It gives each phase its own allowance, and stops new requests before an allowance is reached.
- It kills the servers at 1.45 GPU-hours, keeping a shutdown reserve within 1.5.
- It is tested on a simulated clock before any GPU is used.

Three smaller fixes:
- Sample-size targets are given only where they are mathematically meaningful.
- Cancellation costs measured at 8,000 tokens are labelled an extrapolation.
- Constant per-step error accumulation is acknowledged as a second explanation of late proofs being less valid.

**Why we think so.** Reasoning only, plus a direct check of the logging code. No proof from our own generator has been graded.

**What would prove it wrong.** Any of these means the run is infeasible as designed, not that the methods fail:
- a failed guard, bookkeeping, context or replay test;
- a grader that accepts broken proofs;
- more than 2% failed requests or more than 5% ungraded proofs.

**Disagreements.** None open. All four review points were accepted.

**Next.** Queue the preparation run (at most 1.5 GPU-hours), analyze it, then design the main run, probably 12–30 GPU-hours.
~~~

~~~research-md
# Efficient mathematics without answer-time checks — research overview
## Problem
The project looks for methods that keep or raise accuracy on mathematical computation and proofs while cutting cost. It has three parts:
- Part A: inference-time answering.
- Part B: training by reinforcement learning.
- Part P: hard natural-language proofs.

In the standard setting nothing checks an answer at answer time: no external verifier, no self-built test, no model judging candidates. Accuracy is measured offline. Results are reported as accuracy, fully charged tokens and active-parameter tokens, with the secondary utility U = 100·accuracy − 0.5·thousands of tokens, always next to measured baselines.

## What is established
- C-0042 (stored hindsight opportunity), from the audited experiment E-0035: sizeable hindsight headroom over fixed baselines on Euler, word problems and MathConstruct. This is an opportunity, not a policy.
- C-0054 (the shorter attempt tends to be correct), from the audited E-0040: on MathConstruct, the shorter of two disagreeing gpt-oss-120b attempts was correct 66.1% of the time, against 50% chance.
- C-0058 (token-gated keep-the-shorter selection), from the audited E-0047: it met its efficiency criterion on MathConstruct and falls back to one attempt on Euler and word problems.
- C-0031, from the audited E-0026: on corrected word-problem grading, hint prompting showed no utility advantage over agreement sampling.
- C-0002: the stored Lean baseline solved 17 of 120 G1 statements and 0 of 116 G2 statements.
- Verified papers:
  - shorter thinking chains, including taking the first chain to finish, are preferred for final-answer math (arXiv:2505.17813);
  - budget forcing cuts or extends reasoning at test time (arXiv:2501.19393);
  - the Open Proof Corpus provides a large set of human-evaluated model-written proofs (arXiv:2506.21621).

## Current hypotheses
**Part A (thread T05, C-0100: restart policies on the inference-time frontier).** An unaudited fresh run, E-0100, put the existing restart rule about 1.8 points above the line between one attempt and two-sample agreement. Its baseline panel is incomplete and failed-run costs were not charged. Live ideas, all reasoning only:
- C-0144: late Euler answers are less precise than restarts.
- C-0145: most failures are early stops.
- C-0146: a cross-fitted cutoff restart with a fixed fallback.

**Part B (thread T06, C-0101: label-free training of Qwen3-4B on MathConstruct).** The fresh untrained screen E-0102 is running. Its calibration observation, C-0147, shows a low finish rate and few problems with mixed outcomes. Reward hypotheses C-0124 to C-0129 are reasoning only.

**Part P (thread T07, C-0102: no-check proof generation).** The lead candidate is C-0138: restart at a token cutoff chosen on half the problems and submit the first finished proof. Rivals and readouts:
- C-0140: lower reasoning effort is just as good.
- C-0141: a gpt-oss-20b-first cascade.
- C-0139: forcing the proof at a 16,000-token thinking cap.
- C-0107 and C-0142: long thinking wastes tokens, and where the valid-proof yield peaks.
- C-0120: late-finishing proofs are less valid.
- C-0106: errors accumulate at a constant rate per inference step. This can produce the same late-proof decline through longer proofs.
- C-0104: censoring only.

All are reasoning only, and no proof from our own generator has been graded. The next step is the preparation run PSCREEN-PREP v4. It fixes the server context, certifies grader controls under the strict rubric, runs bookkeeping, replay and structural tests, and runs a 10-problem dry run. A live watchdog now enforces its 1.5 GPU-hour budget.

## Tried and dropped
The graveyard holds:
- Euler reduction menus and longer runtimes.
- Operator or witness interventions and constraint compilation on MathConstruct.
- Unidentifiable zero-inflated failure models.
- Hint-adoption mixtures and provenance-gated hints.
- Proof-refutation gates, donor-lemma recombination, single-hole repair and numerical-root hints.
- The infeasible Lean resource ladder.

Stored-row diagnostics in threads T01, T02 and T04 were stopped because the required metadata was missing.

## Open questions and next step
- **Part P.** We don't know yet whether the strict offline judge separates good from broken proofs, how often gpt-oss-120b finishes a proof within 48,000 tokens, or how variable policy differences are across problems. The cheapest way to find out is the preparation run, at most 1.5 GPU-hours.
- **Part A.** The next step is one fresh, fully logged Euler and MathConstruct bank of about 10–14 GPU-hours.
- **Part B.** Proceeds from E-0102.

Infeasible, falsified and imprecise outcomes are kept apart throughout.
~~~

```threads
threads:
  - problem: C-0102
    key_hypothesis: C-0107
    key_solution: C-0138
    why: "Restarting at a token cutoff is the cheapest real no-check proof policy, and whether long thinking is wasted decides whether any cutoff policy can win; nothing can be tested until the budget-guarded preparation run shows the measuring instrument is sound."
```

## Vote

- The only blocking objection was the unenforceable budget. It is now repaired with a live watchdog and a synthetic-clock test. The three minor points are fixed in the text.
- Once the ticket is queued, A is the right next stage. If the gate rejects it again, the thread returns to D.
- This is the eighth design round without a measurement, so the non-blocking escalation stays on.
- Priority stays high, because a 1.5 GPU-hour run decides whether the whole proof-policy line is measurable.

```vote
next: A
focus: [C-0138, C-0107, C-0139, C-0140, C-0141, C-0142]
reason: "Run the preparation ticket, now with a live watchdog that enforces its 1.5 GPU-hour budget, and analyze its planning numbers before designing the main proof-policy screen."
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
escalate_reason: "The proof thread is in its eighth design round without a measurement. The last rejection had one real blocker, an unenforceable GPU budget caused by the job log recording GPU-hours only after a job ends. That is now fixed. If a 1.5 GPU-hour preparation run is rejected again, please check whether the gate's bar matches the pilot tier."
```