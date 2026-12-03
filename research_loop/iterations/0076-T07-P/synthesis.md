# Iteration 76 · Stage P · Thread T07 (Part P: no-check proof generation) — final version, PSCREEN-PREP v5

## Summary

This is the final answer of the gate response for thread T07, which covers Part P (no-check generation methods for hard natural-language proofs). The reviewing model rejected the v4 preparation ticket for three major reasons. First, the shutdown reserve did not cover multi-GPU allocations or detection and release delays. Second, budget interruptions of later phases were not handled and a completed prefix of problems could be selected by runtime. Third, the yield estimand p_i·F_i(b)/M_i(b) assumed that validity does not depend on completion time. I accept all three and rewrite the ticket as v5 in this answer. Nothing has been measured, and every scientific claim is still supported by reasoning only. I am fairly confident the ticket is now executable. The code files the reviewer cites were not re-read in this session; I rely on the reviewer's verification of them and on the draft's own check [OBS:review.md] [OBS:draft.md].

## Analysis

### Answers to the review

**1. Shutdown reserve does not guarantee the cap (major): accept.**

v5 freezes exactly two single-GPU lanes: one for the gpt-oss-120b server and one for the gpt-oss-20b server, so G_max = 2. The guard rejects any other allocation before launch.

The hard-stop threshold is derived rather than asserted: B_stop = 1.50 − G_max·(Δ_detect + Δ_terminate + Δ_release)/3600 − ε [INFER].

- The registered bounds are Δ_detect = 35 s (a 30 s poll plus 5 s of processing), Δ_terminate = 60 s and Δ_release = 30 s. Together they total 125 s.
- ε = 0.01 GPU-h of accounting slack.
- This gives B_stop = 1.50 − 2·125/3600 − 0.01 ≈ 1.42 GPU-h, and the shutdown reserve becomes 0.08.
- The smoke test measures the real termination and release delays. If either exceeds its registered bound, B_stop is recomputed and re-registered before any generation starts.
- Allocation lifecycle: accounting for an allocation ends only after its launcher and every tracked worker have exited and GPU release is confirmed by `nvidia-smi`. An empty GPU-process query while the launcher is alive, such as during model startup, never closes an allocation.
- The synthetic-clock test gains two scenarios. One uses the frozen G_max with a threshold crossing immediately after a poll. The other is a startup interval with an empty GPU query.

**2. Partial-run handling is incomplete (major): accept.**

- Every phase now has a registered completion flag and required artifacts, as listed in the preregistration below.
- Any budget stop that leaves a required phase incomplete makes the ticket outcome **BUDGET-INCOMPLETE**. Missing forks, missing cancellation tests, missing grader controls and missing judge readings are recorded as missing and never as invalid proofs or request failures. All traces and costs are kept.
- Summaries over the completed problems are labelled conditional and descriptive. They are never population estimates, because the prefix of problems that finished first may be selected by runtime. Random manifest order does not remove this selection.
- Sample-size projections from an interrupted manifest are labelled conditional and do not trigger the population-level power decision.
- If the full manifest cannot be finished, measured throughput is used to design a smaller fresh pilot. The retained prefix is not treated as representative.

This replaces v4's rule that dropped the in-flight problem and kept the completed prefix as usable data.

**3. Yield estimand assumes cutoff-independent validity (major): accept.**

The reviewer is right. The factorization p_i·F_i(b)/M_i(b) holds only if validity is independent of completion time, which is exactly the restriction of C-0104 (censoring only). Applying it generally could impose that explanation. v5 defines, for problem i and cutoff b:

- F_i(b) = P(a proof completes by b | i);
- G_i(b) = P(a valid proof completes by b | i);
- M_i(b) = E[charged tokens at cutoff b | i];
- Y(b) = E_i[G_i(b)] / E_i[M_i(b)].

G_i(b) is estimated from completion indicators and the audit-corrected labels. The product p_i·F_i(b) is shown separately as the censoring-only model prediction. The gap between G_i(b) and p_i·F_i(b) is the measured departure from C-0104. This uses the planned observations and needs no extra generation. C-0142 (where the valid-proof yield peaks) is read from Y(b). The RESTART utility is rewritten with G_i(b) throughout.

### Hypotheses and solutions (carried forward; restated so this section stands alone)

**Problem C-0102.** Can a generation-side method raise the number of valid natural-language proofs per charged token without any check at answer time? Accuracy is measured offline only.

| Hypothesis | Valid-proof yield Y(b) vs cutoff b | Validity among completions vs completion time, within problem | Gap between G(b) and p·F(b) | Grader false-accept varies with length |
|---|---|---|---|---|
| C-0104: censoring only (validity independent of completion time) | may vary | flat | none (the product form holds) | no |
| C-0107 / C-0142: long thinking wastes tokens | peaks below 48k | not predicted | not predicted | no |
| C-0120: late completions less valid | not predicted | falls (direct prediction) | G(b) below p·F(b) for large b | no |
| C-0106: constant per-step error hazard | not predicted | can fall through step exposure of longer proofs | can appear | no |
| C-0108: difficulty composition | not predicted | flat within problem | none within problem | no |
| C-0110 / C-0111: grading or accounting artifact | not predicted | apparent fall that vanishes after audit | vanishes after audit | yes |

The most discriminating measurement per GPU-hour is the within-problem late-minus-early validity contrast among natural completions, with an audit subsample. Separating C-0120 from C-0106 needs length adjustment, and token length is not a validated count of inference steps. That limitation stays in the main-screen design, and PREP reports the contrast descriptively only [INFER].

**Solutions under test:**

- **C-0138 (lead): restart at a development-selected cutoff.** Run fresh attempts one after another, stop each at b tokens, submit the first completed proof, and give up after K attempts. Under independent attempts, U_i = N_i·u_i(b), with N_i = Σ_{j<K}(1−F_i(b))^j and u_i(b) = 100·G_i(b) − 0.5·M_i(b)/1000 [INFER]. Baselines are the development-selected fixed cap and the matched-cost mixture of caps. Trivial explanations are capping alone, lower effort alone (C-0140) and a grader that favours short proofs (C-0111). Closest prior work is short-1@k, which selects the first chain to finish thinking [FACT:arXiv:2505.17813]. The delta is a fixed development-selected cutoff with submit-first-completed, evaluated on full-proof validity.
- **C-0139: force the proof at a 16k thinking cap.** Budget forcing is prior work [FACT:arXiv:2501.19393]. PREP reports an exact-prefix forcing readout descriptively.
- **C-0140 (medium reasoning effort) and C-0141 (gpt-oss-20b-first cascade).** Both are rival baselines read out in the main screen.

None of these duplicates a graveyard entry, and nothing is killed this round.

**Rule 11 (MDE).** PREP makes no effect claim. It produces the paired spreads s_D from which the main screen's MDE ≈ 2.80·s_D/√n is computed, so the power gate applies to the main screen.

## Open questions

- Can a gpu-server lane serve gpt-oss-120b with a 65,536-token context at the usual memory fraction? Unknown. The startup assertion in PREP is the cheapest check.
- Do the guard's real termination and release delays fit the registered 60 s and 30 s bounds, and does it follow vLLM worker processes? Unknown. The 2-minute 20b launch-and-kill smoke test checks both.
- Are at least 6 strict-qualifying positive controls available among the 30 Open Proof Corpus candidates? Unknown. Claude's certification read decides.
- What are the per-problem completion rates, throughput and paired spreads? Unknown. PREP measures them.

## Ranked shortlist

1. **PSCREEN-PREP v5.** The cheapest action that makes Part P measurable, now with a derived shutdown bound, explicit partial-run handling and a correct yield estimand.
2. **Main screen** (C-0138 lead; readouts for C-0140, C-0141, C-0142 and C-0107), designed from PREP's planning report.
3. **16k forcing ticket** (C-0139), only if PREP's forced-proof readout justifies it.

## Knowledge updates

```claims-jsonl
{"op":"update","id":"C-0138","notes":"Iteration 76 P, final: the preparation ticket is PSCREEN-PREP v5. A separate live watchdog enforces the 1.5 GPU-hour cap with two frozen single-GPU lanes, a hard-stop threshold derived from the maximum GPU count and registered detection, termination and release delays (about 1.42 GPU-hours), an allocation lifecycle that closes accounting only after launcher and workers exit and GPU release is confirmed, and a synthetic-clock test before any GPU use. Every phase has a completion flag and required artifacts; a budget stop that leaves one incomplete makes the outcome budget-incomplete, with no population power decision from the retained prefix. Utility is written with G_i(b), the probability that a valid proof completes by cutoff b, instead of a cutoff-independent validity rate."}
{"op":"update","id":"C-0107","notes":"Iteration 76 P, final: the yield estimand is Y(b) = E_i[G_i(b)] / E_i[M_i(b)], where G_i(b) is the probability that a valid proof completes by cutoff b and M_i(b) the expected charged tokens. The product of per-problem validity and completion probability is shown only as the censoring-only model prediction, so the gap between the two measures the departure from C-0104."}
{"op":"update","id":"C-0142","notes":"Iteration 76 P, final: the location of the yield maximum is read from Y(b) = E_i[G_i(b)] / E_i[M_i(b)], which does not assume that validity is independent of completion time."}
{"op":"update","id":"C-0120","notes":"Iteration 76 P: this claim directly predicts a negative within-problem late-minus-early validity contrast among completed proofs, but constant per-step error accumulation (C-0106) can produce the same marginal contrast because late completions tend to be longer proofs with more inference steps; separating the two needs length adjustment in the main screen, and the preparation run reports the contrast descriptively only."}
{"op":"update","id":"C-0106","notes":"Iteration 76 P: constant per-step error accumulation can produce falling within-problem validity with completion time through greater step exposure of longer proofs, so a negative late-minus-early validity contrast alone does not discriminate this claim from late-completion degradation (C-0120); token length is not a validated step count."}
{"op":"update","id":"C-0139","notes":"Iteration 76 P, final: unchanged design; forced proofs from incomplete forks are recorded as missing interventions, never as failures, and the fork's generation and offline grading costs fall under a separate 0.07 GPU-hour allowance of the live watchdog."}
```

```refs-jsonl
{"id":"arXiv:2505.17813","title":"Don't Overthink it. Preferring Shorter Thinking Chains for Improved LLM Reasoning"}
{"id":"arXiv:2501.19393","title":"s1: Simple test-time scaling"}
{"id":"arXiv:2506.21621","title":"The Open Proof Corpus: A Large-Scale Study of LLM-Generated Mathematical Proofs"}
```

```graveyard-jsonl
```

```response
- issue: "The fixed shutdown reserve does not establish the 1.5 GPU-hour cap because the registration bounds allocation count rather than total GPUs and does not bound detection and release delays; allocation closure during startup is unspecified."
  decision: accept
  reason: "v5 freezes two single-GPU lanes (G_max = 2), derives the hard stop B_stop = 1.50 - G_max*(detect + terminate + release)/3600 - epsilon, about 1.42 GPU-hours with registered bounds of 35, 60 and 30 seconds, closes an allocation only after launcher and workers exit and GPU release is confirmed, and tests the worst polling alignment and the startup interval on the synthetic clock."
- issue: "Budget interruption is specified only partly: later phases can remain incomplete, soft stops lack a decision rule, and the completed problem prefix can be selected by runtime, so population sample-size planning from it is unjustified."
  decision: accept
  reason: "Every phase gets a completion flag and required artifacts; any budget stop leaving one incomplete gives a budget-incomplete outcome with missing interventions and grades kept apart from invalid proofs, costs and traces preserved, conditional descriptive summaries only, no population power decision, and a smaller fresh pilot designed from measured throughput."
- issue: "The reported yield p_i*F_i(b)/M_i(b) assumes cutoff-independent validity, which is the censoring-only hypothesis, so the diagnostic can impose that explanation."
  decision: accept
  reason: "Yield is now E_i[G_i(b)]/E_i[M_i(b)] with G_i(b) the probability that a valid proof completes by b, estimated from completion indicators and audit-corrected labels; p_i*F_i(b) is shown only as the labelled censoring-only prediction and the RESTART utility is rewritten with G_i(b)."
```

```concept
flowchart LR
  P[10 dry-run OPC problems] --> H["120b high, 6 x 48k"]
  P --> M["120b medium, 3 x 48k"]
  P --> S["20b high, 3 x 48k"]
  W["watchdog: 2 single-GPU lanes, derived hard stop (changed)"] -.stop file / kill.-> H
  W -.-> M
  W -.-> S
  H --> F["fork at 16k: exact token prefix"]
  H --> R["replay frozen grid"]
  R --> J["strict judge x2, offline"]
  M --> J
  S --> J
  F --> J
  J --> O["report: yield from G(b), phase completion flags (changed)"]
```

~~~prereg
# Preregistration — PSCREEN-PREP v5: configuration, instrument tests, bounded live budget guard and dry run for the natural proof-attempt screen

- Type: diagnostic (pilot tier; changes no claim status)
- Part: P (proofs), standard no-check setting; judging is offline measurement only and is never charged to a policy
- Target claims: C-0138 (primary), C-0107, C-0142, C-0120, C-0106, C-0139, C-0140, C-0141 (descriptive planning readouts only)
- Question (one sentence): Can the natural proof-attempt screen be run exactly as configured below, inside a live-enforced and provably bounded 1.5 GPU-hour budget, with passing guard, context, accounting, replay and grader tests, and what are the planning spreads, completion profiles, valid-proof yield curves and costs from which the main-screen design will be written?
- Depends on: none. The main-screen prereg is written only after this ticket's results are analyzed.
- Changes from v4: (1) two frozen single-GPU lanes, derived hard stop, allocation lifecycle rule, two added guard scenarios; (2) per-phase completion flags and a BUDGET-INCOMPLETE outcome, with no population power decision from an interrupted manifest; (3) yield defined as E_i[G_i(b)]/E_i[M_i(b)], with p·F shown only as the censoring-only prediction. Everything else is identical to v4.

## Hypotheses under test & predictions
| Hypothesis (claim id) | Predicted outcome if true | Predicted outcome if false |
|---|---|---|
| The instrument executes as configured and within budget (supports the C-0138 design) | Test 0 (guard) and CPU tests 1–4 pass before any generation; replay recount matches 20 of 20 attempts; request-error rate at most 2%; ungraded rate at most 5%; every phase flag complete; final reconciled GPU-hours at most 1.50 | Any failure or rate above threshold: infeasible as designed (not falsified); the named component is repaired. An incomplete phase flag: BUDGET-INCOMPLETE |
| The strict judge discriminates (prerequisite for the C-0110 / C-0111 readouts) | Among Claude-certified strict controls, at least ceil(0.8·n_c) accepted and at least ceil(0.8·n_c) of their broken counterparts rejected | Fewer in either class: grader unfit, ticket stops before generation. If n_c < 6: grader reported as an unresolved prerequisite (not failed); generation proceeds with the grader labelled uncertified |
| Planning quantities are estimable (main-screen design) | For each primary contrast, at least one discordant problem, so s_D > 0, on a complete manifest | Zero discordance: "variance unresolved", no n_req. Incomplete manifest: conditional summary only |

## Configuration artifact (written to `results/proof/pscreen_prep/config.json`, sha256 logged before any GPU call)
- **Models.** gpt-oss-120b and gpt-oss-20b from the local checkpoint directories. The sha256 of each `config.json` and tokenizer file is recorded. Active parameters are read from the config and reported.
- **Server context.** vLLM is launched with `--max-model-len 65536`, overriding the lane default of 40,960. At startup the entry point reads the served `max_model_len` and aborts if it is below 65,536.
- **Generation transport.**
  - Raw harmony completions via `/v1/completions`, with the prompt passed as token IDs.
  - System header: `Reasoning: <effort>`, with the date frozen as the literal string `2026-12-03`.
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
- **Terminal categories.** COMPLETED; EMPTY_FINAL; NO_FINAL; TRUNCATED (reached 48k, administrative censoring); ERROR (request failed); BUDGET_CENSORED (cancelled by the watchdog). Only COMPLETED attempts submit.
- **Errors and retries.** An ERROR attempt is charged the tokens generated before the error. One same-seed retry is made and logged, and its tokens go to the measurement-overhead line. The retry is not replayed.
- **Judge.**
  - Prompt: the `JUDGE` string of `host/proof/opc_sel.py` (sha256 recorded), on gpt-oss-120b at medium effort, temperature 0.7, top_p 0.95, max_tokens 16,000.
  - Context check: the tokenized judge input plus 16,000 must be at most 65,536, otherwise UNGRADED_CONTEXT.
  - Verdict parse: only an explicit final `\boxed{CORRECT}` or `\boxed{INCORRECT}`. The narrative-word fallback is disabled.
  - Outcomes: GRADED, UNGRADED_CONTEXT, UNGRADED_TRUNCATED, UNGRADED_PARSE, UNGRADED_ERROR, and MISSING_BUDGET (not read because the judge allowance ran out). No ungraded or missing outcome counts as INCORRECT.
  - Readings: two, r ∈ {1, 2}, with seed r·1000 + crc32("pid|arm|j|kind") mod 997. Reading 1 is primary; reading 2 is for agreement only.
  - Judge tokens are a measurement cost and are never charged to any policy.
- **Replay policies (frozen grid; no selection in this ticket; exact expectations over all ordered tuples of distinct attempts).**
  - **ONE@b:** b ∈ {8, 16, 24, 32, 48}k, cost min(L, b), where L is the attempt's total generated tokens.
  - **RESTART(b,K):** b ∈ {8, 12, 16, 24, 32}k, K ∈ {2, 3}. Each attempt is charged min(L_j, b). Submit the first attempt COMPLETED by b. If none completes, V = 0.
  - **WHOLE-FIRST-k:** k ∈ {2, 3}, lockstep clock on cumulative generated tokens. t* is the first completion position among the k attempts, each attempt is charged min(L_j, t*), ties go to the lower tuple index. If none completes by 48k, cost is Σ min(L_j, 48k) and V = 0.
  - **THINK-FIRST-k:** k ∈ {2, 3}, lockstep clock on thinking tokens. t* is the first entry into the final channel, ties to the lower tuple index. Competitors are charged min(L_j, t*), except an attempt that ended earlier without a final channel, which is charged its own L_j. The selected attempt is charged its full length up to 48k. If its write-up fails, V = 0, with no fallback to a cancelled competitor. If no attempt enters the final channel by 48k, cost is Σ min(L_j, 48k) and V = 0.
  - **MEDIUM:** one 120b-medium attempt at 48k.
  - **CASCADE(b_s):** b_s ∈ {16, 32, 48}k. One 20b attempt capped at b_s; if it completes, submit it, otherwise run one 120b-high attempt at 48k. Tokens and active-parameter tokens are both reported.
- **Cost lines.** Replay cost is primary. The **8k-overrun sensitivity** adds ô × (the number of cancellations a policy issues), where ô is the mean overrun measured by the 10 live cancels at 8k. It is labelled an extrapolation and supports no deployment-cost claim.
- **Forcing fork (descriptive, C-0139).**
  - Implemented by a new `force_fork` function; the legacy `think_cuts` helper is not used.
  - Every 120b-high attempt still thinking at 16,000 generated tokens is forked once.
  - The request is the prompt token IDs, then the first 16,000 generated IDs, then the IDs of `<|end|><|start|>assistant<|channel|>final<|message|>`, and nothing else.
  - The forced proof has max_tokens 6,000 and seed = attempt seed + 1. Its charged cost is 16,000 plus the forced-proof tokens.
  - A fork that is not run or not finished because of a budget stop is a missing intervention, never a failure.
- **Audit.**
  - Claude re-reads proofs blind to the judge verdict, the arm and the length, using the strict criteria of the JUDGE prompt.
  - Every UNGRADED completed proof is audited with ρ = 1, and its audit label H replaces the judge label.
  - GRADED proofs are Poisson-sampled with ρ = 0.6 if J = CORRECT and 0.3 if J = INCORRECT, using a numpy generator with seed 20261205.
  - Estimator for a policy π: A_π = (1/n) Σ_i [Σ_a q_{π,ia}Ĵ_ia + Σ_{a∈S_i} q_{π,ia}(H_ia − Ĵ_ia)/ρ_ia], where q is the exact tuple share in which π submits attempt a and S_i is the audited set.
  - Problem-clustered bootstrap, labelled "audit-label accuracy", not ground truth. All-wrong and all-right bounds for ungraded proofs are reported before audit.
- **Hazards and valid-proof yield.**
  - (a) Whole-proof completion hazard on generated tokens. (b) Thinking-termination hazard on thinking tokens. Bins in thousands of tokens: [0,4), [4,8), [8,12), [12,16), [16,24), [24,32), [32,40), [40,48]. TRUNCATED attempts are right-censored; the other non-completed categories are competing events.
  - Definitions, for problem i and cutoff b: F_i(b) = P(a proof completes by b | i); G_i(b) = P(a valid proof completes by b | i); M_i(b) = E[charged tokens at cutoff b | i].
  - **Valid-proof yield Y(b) = E_i[G_i(b)] / E_i[M_i(b)]**, with G_i(b) estimated from completion indicators and the audit-corrected labels.
  - **Censoring-only prediction** p_i·F_i(b) is shown separately, where p_i is the per-problem rate of valid completed proofs. It is the model that holds only if validity is independent of completion time (C-0104). The difference G_i(b) − p_i·F_i(b) is reported as the measured departure from that model.
- **Live budget watchdog (v5).**
  - Module `host/proof/budget_guard.py`, run as a separate process from the generator.
  - **Frozen lanes.** Exactly two single-GPU lanes (the 120b server and the 20b server), so G_max = 2. The guard rejects any other allocation, with a different GPU count or a third allocation, before launch.
  - **Lifecycle.** Allocation ℓ's accounting starts at its launch command and ends only after its launcher and all tracked workers have exited and `nvidia-smi` confirms its GPUs are released. An empty GPU-process query while the launcher is alive, such as during model startup, never ends accounting.
  - **Live total.** B(t) = B_completed + Σ_active g_ℓ(t − t_ℓ,start)/3600, written every 30 s to `results/proof/pscreen_prep/budget_live.jsonl`.
  - **Registered bounds.** Δ_detect = 35 s, Δ_terminate = 60 s, Δ_release = 30 s, ε = 0.01 GPU-h.
  - **Derived hard stop.** B_stop = 1.50 − G_max·(Δ_detect + Δ_terminate + Δ_release)/3600 − ε = 1.50 − 2·125/3600 − 0.01 ≈ 1.42 GPU-h. At B_stop the guard sends SIGTERM to every active process group, then SIGKILL after 60 s. If the smoke test shows a delay above its bound, B_stop is recomputed and re-registered before generation, and the guard refuses to start otherwise.
  - **Phase allowances (GPU-h):** G0 0.15, generation 0.85, forks 0.07, cancels 0.03, judge 0.32, shutdown reserve 0.08. They sum to 1.50. Unused allowance carries forward only.
  - **Soft stop.** When the phase total + (active GPUs × 90 s)/3600 reaches the phase allowance, the guard writes a stop file. The generator checks it before every request and cancels in-flight streams.
  - **Ledger.** On exit the guard appends one `jobs.jsonl` row per allocation (`gpu-alloc:<id>`, gpus, secs, gpu_h). Wrapper rows carry 0 GPU-hours, so the sum is not double counted.
- **Phase completion flags and required artifacts (budget-interruption rule).**

  | Phase | Complete when | Required artifacts |
  |---|---|---|
  | G0 grader controls | every frozen control and counterpart has one graded reading | control manifest, judge outputs |
  | Generation | every manifest problem has all 12 attempts in a terminal category other than BUDGET_CENSORED | token and logprob logs per attempt |
  | Forks | every eligible attempt has a finished forced proof | fork request IDs and outputs |
  | Cancels | 10 live cancels at 8k recorded | overrun log |
  | Judge | every COMPLETED proof has reading 1 and reading 2, or a non-missing ungraded outcome | judge outputs |
  | Audit | every ungraded completed proof and every Poisson-sampled proof is read | audit labels |

  Any budget stop that leaves a required phase incomplete gives the ticket outcome **BUDGET-INCOMPLETE**. All traces and costs are kept. Missing forks, missing cancels and missing judge readings are recorded as missing, never as invalid proofs or request failures.
  Summaries over problems that happen to be complete are labelled conditional and descriptive, because the problems that finish first may be selected by runtime. Sample-size projections from an interrupted manifest are labelled conditional and do not trigger the population-level power decision. Instead, measured throughput is used to design a smaller fresh pilot.

## Design
- **Manipulated variable:** none beyond the fixed arms. Policies are replayed offline.
- **Controlled variables:** every field of the configuration artifact; fresh sessions; one frozen prompt.
- **Strongest simple baseline:** ONE@48k and the fixed-cap grid ONE@b. MEDIUM, WHOLE-FIRST-k, THINK-FIRST-k and CASCADE are replayed beside them. The matched-cost mixture of caps is descriptive, and marked unavailable where the frontier does not reach a policy's cost.
- **Model / data:** 10 problems drawn with numpy seed 20261203 from `nlp_data/proof/opc/sel_items.json`, splits S2test, S3 and S4, without reading labels. The manifest and its sha256 are written before generation. S1 and S2dev are excluded because they were used to develop the judge.
- **Seeds:** 6 / 3 / 3 independent attempts per problem per arm.
- **Statistical criterion:** none for effects (pilot diagnostic). Problem-clustered bootstrap intervals are descriptive only.
- **Known-answer / sanity tests, in order.** A failure stops the ticket as infeasible, not falsified.
  0. **Guard (CPU, synthetic clock).** Injected clock and mock process handles, in eight scenarios:
     - one allocation crossing both stop levels;
     - two overlapping allocations;
     - a crash plus a retry allocation;
     - a guard restart resuming from the live file;
     - a SIGTERM-ignoring process that must receive SIGKILL;
     - phase carry-forward;
     - the frozen maximum of two GPUs with a threshold crossing immediately after a poll (worst alignment);
     - a startup interval in which the GPU query is empty while the launcher is alive, which must not close the allocation.

     Pass when every stop fires within one tick of its computed time, the simulated B never exceeds 1.50, a rejected non-frozen allocation never launches, each allocation id appears once in the ledger, and the ledger sum equals the final B within 10⁻⁶. A real smoke test follows: launch and kill a 20b server for about 2 minutes. It must account for all GPU processes, including vLLM workers, and it measures Δ_terminate and Δ_release against their registered bounds. It is charged to G0.
  1. **Accounting (CPU).** Synthetic attempts of every terminal category, plus ties, all-failed problems, ungraded and missing proofs, reproduce hand-computed submissions, denominators, replay cost and the 8k-overrun sensitivity for every policy, including THINK-FIRST with a failed write-up.
  2. **Planted effect (CPU).** Planted RESTART(16k,2) − ONE@48k utility gains of 0 and +4 U are covered in at least 91% of 300 replications, each with 1,000 bootstrap draws.
  3. **Closed form (CPU).** Replay matches N_i·G_i(b) and N_i·M_i(b) within Monte Carlo error. A synthetic population whose validity falls with completion time must give G_i(b) below p_i·F_i(b), and one with independent validity must give equality within error.
  4. **Context and structure.** All must pass: the served max_model_len is 65,536; every prompt fits the context; a mock `force_fork` request equals prompt IDs + 16,000 generated IDs + the channel-transition IDs, and nothing else; the parser accepts only explicit verdicts.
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
  - final reconciled GPU-hours per allocation and per phase;
  - the status of every phase completion flag and the number of BUDGET_CENSORED problems;
  - the planning report, with no admission verdict.
- **Contrasts:**
  - each RESTART grid cell minus ONE@48k, and minus each fixed cap;
  - WHOLE-FIRST-k and THINK-FIRST-k minus ONE@48k;
  - THINK-FIRST-k minus WHOLE-FIRST-k;
  - MEDIUM minus ONE@48k, and minus each grid cell;
  - CASCADE minus ONE@48k.
- **Per contrast** (complete manifest only):
  - the point estimate;
  - the paired across-problem SD s_D and the number of discordant problems;
  - n_req = (2.80·κ·s_D/D)² for κ ∈ {1, 1.5, 2, 3}, **only when D > 0**.
- **Planning distance D:**
  - 2.0 U for utility superiority.
  - For accuracy non-inferiority with margin m = 5 points, D = Δ_A^plan + m, for Δ_A^plan ∈ {observed point estimate, 0, −2.5}.
  - If D ≤ 0: "no finite sample-size target under this planning alternative".
  - If there are zero discordant problems: "variance unresolved".
  - If the manifest is incomplete: all of the above are labelled conditional and descriptive.
- **Secondary:**
  - tokens, active-parameter tokens, wall-clock and GPU-hours by arm and by phase;
  - terminal-category and judge-outcome rates;
  - both hazards and the writing duration;
  - the yield curve Y(b) = E_i[G_i(b)]/E_i[M_i(b)], with the censoring-only prediction p_i·F_i(b) and the gap G_i(b) − p_i·F_i(b) shown beside it;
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
- id: phases_complete
  metric: all_phase_completion_flags_complete
  expect: true
- id: budget
  metric: reconciled_gpu_hours
  expect: "<= 1.5"
```

## Decision rule (outcome → next action)
| Outcome | Interpretation | Claim status change | Next stage |
|---|---|---|---|
| Test 0 fails, or the smoke test misses a GPU process or a registered delay bound is exceeded and not re-registered | Budget enforcement unreliable; no generation spent | none | D: repair the guard |
| Test 1, 2, 3 or 4 fails | Accounting, replay, yield estimator, context or structure faulty; infeasible as designed | none | D: repair the named component and rerun |
| Test 5 fails | Grader unfit; no generation spent | none | D: grader repair or another offline instrument |
| Test 5 unresolved (n_c < 6) | Grader uncertified, not failed | none | Generation proceeds; A, then P/D to find a certified control source |
| Test 6 fails, error rate > 2%, or ungraded rate > 5% | Replay, serving or judge capacity unreliable | none | D: repair and rerun |
| BUDGET-INCOMPLETE (any required phase flag incomplete at a budget stop) | Infeasible as budgeted; throughput planning number obtained; retained problems are a runtime-selected prefix, so conditional descriptive summaries only | none | A: design a smaller fresh pilot from measured throughput; no population power decision |
| All tests pass, all phases complete | Instrument executable; planning report available | none | A, then P/D: main-screen prereg with cross-fitted selection, a selection-aware audit, and cancellation measured at the selected configuration |
| All complete, but every primary contrast needs n_req > 600 problems at κ = 1.5, or has no finite target | Main screen likely underpowered | none | P: redesign before any main run |

## Budget
- **Cap:** 1.5 GPU-hours, enforced live by the watchdog with hard stop at about 1.42 GPU-h derived from G_max = 2. Phase allowances: G0 0.15, generation 0.85, forks 0.07, cancels 0.03, judge 0.32, reserve 0.08.
- **Planning figures (speculation):** generation about 0.8, forks about 0.05, judging about 0.3, controls about 0.05 GPU-hours.
- **Labour:** Claude's certification and audit reading are labour, not GPU-hours.
- **Wall-clock and hardware:** at most 6 h on gpu-server, any of GPUs 0–7, exactly two single-GPU lanes. CPU tests, replay and statistics run on CPU. GPU memory and temporary files are cleaned on exit.
- **Entry point:** `host/proof/pscreen.py` with `host/proof/budget_guard.py`. Neither file exists yet at those paths; Claude writes them and runs them through `python -m rloop job`, and retains the test-0 evidence under `results/` before any generation.

## Pseudocode
```
config:   write config.json -> sha256; register G_max=2, delay bounds, B_stop
cpu:      test 0 (guard, synthetic clock, 8 scenarios); tests 1-3; test 4; stop on failure
guard:    start budget_guard (separate process, frozen two lanes); 20b launch/kill smoke -> measure delays; re-register B_stop if needed
manifest: 10 problems (seed 20261203); certify strict controls (seed 20261204), write counterparts -> freeze
g0:       judge controls/counterparts; stop if unfit; mark uncertified if n_c < 6
gen:      problem-major: 120b-high x6, 120b-medium x3, 20b-high x3 @48k; check stop file before each request;
          on soft stop cancel in-flight, mark BUDGET_CENSORED, set phase flag incomplete
fork:     force_fork for 120b-high attempts thinking at 16k (fork allowance); unfinished -> missing
cancel:   10 live cancels at 8k -> overrun (cancel allowance)
replay:   test 6 recount; exact tuple replay -> acc, tokens, active-param tokens, U; replay cost + 8k-overrun sensitivity
judge:    readings 1 and 2 (judge allowance); outcome categories incl. MISSING_BUDGET
audit:    ungraded rho=1; Poisson 0.6/0.3; normalized HT; bounds; problem bootstrap
report:   hazards, Y(b)=E[G]/E[M], p*F prediction and gap, categories, forcing readout, phase flags,
          planning table (complete manifest, n_req only for D>0; else conditional), reconciled GPU-h; cleanup gpu-server
```
~~~

~~~brief
**What changed.** Nothing new was measured. The proof preparation run was repaired in three places: its GPU-hour limit now has a derived shutdown bound, an interrupted run is handled explicitly, and the "valid proofs per token" measure no longer assumes its own answer.

**Question.** For gpt-oss-120b writing hard competition proofs with nothing checking the answer, can we reliably measure policies such as "restart at a token cutoff" against one long attempt, fixed cutoffs, lower reasoning effort, a small-model-first cascade and first-to-finish selection, without overspending?

**Result.** The reviewing model raised three problems, and all three were accepted:
- The shutdown reserve ignored how many GPUs run and how long stopping takes. v5 fixes two single-GPU servers and sets the hard stop at about 1.42 of the 1.5 GPU-hours, from registered stop-delay bounds that a short smoke test must confirm.
- If the budget runs out mid-run, the finished problems may be the quicker ones. v5 labels such a run budget-incomplete, keeps all costs, and makes no population sample-size decision from it.
- Valid proofs per token is now measured directly. The earlier formula assumed that late proofs are as valid as early ones, which is what we want to test.

**Why we think so.** Reasoning only, plus the reviewer's reading of the logging code. No proof from our own generator has been graded.

**What would prove it wrong.** A failed guard, bookkeeping, context or replay test, a grader that accepts broken proofs, more than 2% failed requests or more than 5% ungraded proofs. Any of these makes the run infeasible as designed, not the methods falsified.

**Disagreements.** None open; all three review points were accepted.

**Next.** Queue the preparation run (at most 1.5 GPU-hours), analyze it, then design the main run, probably 12–30 GPU-hours.
~~~

~~~research-md
# Efficient mathematics without answer-time checks — research overview
## Problem
The project looks for methods that keep or raise accuracy on mathematical computation and proofs while cutting cost. It has three parts: Part A (inference-time answering), Part B (training by reinforcement learning) and Part P (hard natural-language proofs). In the standard setting nothing checks an answer at answer time: no external verifier, no self-built test, no model judging candidates. Accuracy is measured offline. Results are reported as accuracy, fully charged tokens and active-parameter tokens, with the secondary utility U = 100·accuracy − 0.5·thousands of tokens, always next to measured baselines.

## What is established
- C-0042 (stored hindsight opportunity), from the audited experiment E-0035: sizeable hindsight headroom over fixed baselines on Euler, word problems and MathConstruct. This is an opportunity, not a policy.
- C-0054 (the shorter attempt tends to be correct), from the audited E-0040: on MathConstruct, the shorter of two disagreeing gpt-oss-120b attempts was correct 66.1% of the time, against 50% chance.
- C-0058 (token-gated keep-the-shorter selection), from the audited E-0047: it met its efficiency criterion on MathConstruct and falls back to one attempt on Euler and word problems.
- C-0031, from the audited E-0026: on corrected word-problem grading, hint prompting showed no utility advantage over agreement sampling.
- C-0002: the stored Lean baseline solved 17 of 120 G1 statements and 0 of 116 G2 statements.
- Verified papers: shorter thinking chains, including taking the first chain to finish, are preferred for final-answer math (arXiv:2505.17813); budget forcing cuts or extends reasoning at test time (arXiv:2501.19393); the Open Proof Corpus provides a large set of human-evaluated model-written proofs (arXiv:2506.21621).

## Current hypotheses
**Part A (thread T05, C-0100: restart policies on the inference-time frontier).** An unaudited fresh run, E-0100, put the existing restart rule about 1.8 points above the line between one attempt and two-sample agreement. Its baseline panel is incomplete and failed-run costs were not charged. Live ideas, all reasoning only: C-0144 (late Euler answers are less precise than restarts), C-0145 (most failures are early stops), C-0146 (a cross-fitted cutoff restart with a fixed fallback).

**Part B (thread T06, C-0101: label-free training of Qwen3-4B on MathConstruct).** The fresh untrained screen E-0102 is running. Its calibration observation, C-0147, shows a low finish rate and few problems with mixed outcomes. Reward hypotheses C-0124 to C-0129 are reasoning only.

**Part P (thread T07, C-0102: no-check proof generation).** The lead candidate is C-0138: restart at a token cutoff chosen on half the problems and submit the first finished proof. Rivals and readouts, all reasoning only:
- C-0140: lower reasoning effort is just as good.
- C-0141: a gpt-oss-20b-first cascade.
- C-0139: forcing the proof at a 16,000-token thinking cap.
- C-0107 and C-0142: long thinking wastes tokens, and where the valid-proof yield peaks. Yield is now defined as expected valid completed proofs per expected charged token, which does not assume validity is independent of completion time.
- C-0120: late-finishing proofs are less valid.
- C-0106: errors accumulate at a constant rate per inference step, which can produce the same late-proof decline through longer proofs.
- C-0104: censoring only.

No proof from our own generator has been graded. The next step is the preparation run PSCREEN-PREP v5, which fixes the server context, certifies grader controls, runs bookkeeping, replay and structural tests, and runs a 10-problem dry run under a live watchdog with two single-GPU servers and a derived shutdown bound.

## Tried and dropped
The graveyard holds Euler reduction menus and longer runtimes; operator or witness interventions and constraint compilation on MathConstruct; unidentifiable zero-inflated failure models; hint-adoption mixtures and provenance-gated hints; proof-refutation gates, donor-lemma recombination, single-hole repair and numerical-root hints; and the infeasible Lean resource ladder. Stored-row diagnostics in threads T01, T02 and T04 were stopped because the required metadata was missing.

## Open questions and next step
- **Part P.** We don't know yet whether the strict offline judge separates good from broken proofs, how often gpt-oss-120b finishes a proof within 48,000 tokens, or how variable policy differences are across problems. The cheapest way to find out is the preparation run, at most 1.5 GPU-hours. If the budget stops it early, we only learn throughput and design a smaller fresh pilot.
- **Part A.** The next step is one fresh, fully logged Euler and MathConstruct bank of about 10–14 GPU-hours.
- **Part B.** Proceeds from E-0102.

Infeasible, falsified and imprecise outcomes are kept apart throughout.
~~~

```threads
threads:
  - problem: C-0102
    key_hypothesis: C-0107
    key_solution: C-0138
    why: "Restarting at a token cutoff is the cheapest real no-check proof policy, and whether long thinking is wasted decides whether any cutoff policy can win; nothing can be tested until the budget-bounded preparation run shows the measuring instrument is sound."
```

## Vote

- All three major objections are now repaired in the design: a derived shutdown bound, explicit budget-incomplete handling, and a yield estimand that does not assume the censoring-only model.
- The ticket is queued next; the stage after queuing is A, and the thread returns to D only if the gate rejects it again.
- This is the eighth design round without a measurement, so the non-blocking escalation stays on.
- Priority stays high, because a 1.5 GPU-hour run decides whether the whole proof-policy line is measurable.

```vote
next: A
focus: [C-0138, C-0107, C-0139, C-0140, C-0141, C-0142]
reason: "Run the preparation ticket, now with a bounded live GPU-hour watchdog, explicit handling of budget-interrupted runs and a corrected valid-proof yield measure, and analyze its planning numbers before designing the main proof-policy screen."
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
escalate_reason: "The proof thread is in its eighth design round without a measurement. Each rejection has been about the preparation run's budget and bookkeeping, not about the proof-policy ideas. Please check whether the gate's bar for a 1.5 GPU-hour preparation run matches the pilot tier."
```