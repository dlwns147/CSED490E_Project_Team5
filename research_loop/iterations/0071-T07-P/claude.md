## Summary

This is the propose stage for thread T07, Part P: generation-side methods for hard natural-language proofs with nothing checking the answer at answer time. No new evidence exists. No proof from our own generator has been graded yet, and nothing from this thread has entered the experiment queue in six design iterations (44, 48, 52, 59, 63, 66).

I read the reviewer's final verdict on iteration 66 (`host/rloop/iterations/0066-T07-D/review_final.md`). It names five major issues, all repairable and none of them a falsification:
1. execution-defining configurations were left unspecified;
2. the power gate was not valid evidence of power;
3. the audit estimator was not normalized and mixed two inferential targets;
4. the completion-hazard risk set was inconsistent;
5. the forcing bound was used as a population exclusion rule from 10 problems.

This answer keeps the hypothesis and solution set for C-0107, C-0138 and C-0139 (with related C-0140, C-0141, C-0142) unchanged. It adds no new claims, because adding ideas to a thread that has never measured anything has no information value. It re-designs the single preparation ticket, PSCREEN-PREP v2, so that every reviewer counter-proposal is adopted in full. I checked the existing code (`host/proof/opc_sel.py`, `poc/llm.py`) so that the configuration artifact names prompts, parsers and fork mechanics that already exist. Confidence that the ticket is now executable as written is moderate. Confidence in any scientific claim is unchanged: reasoning only.

## Analysis

### Targets and their competing explanations (restated, unchanged)

**C-0107 (long thinking wastes tokens on proof attempts).** The claim: valid proofs come mostly from attempts that settle early in their thinking, so a thinking cap raises valid-proof yield per charged token [SPEC]. Competing hypotheses already in the ledger:
- C-0104: censoring only. A cap removes valid completions in proportion to the completion distribution.
- C-0105: early route lock-in.
- C-0106: constant-hazard local errors.
- C-0108: difficulty composition, the "boring" explanation.
- C-0120 / C-0121: late-finishing proofs are less valid.
- C-0110 / C-0111: grading or accounting artifacts, the evaluation explanation.

None is tested [OBS:knowledge/claims.jsonl]. The discriminating measurement remains the one from iteration 63: a fresh, fully logged multi-attempt screen with the per-bin completion hazard, validity among completions, and the within-problem late-minus-early validity. Its cheapest prerequisite is the preparation ticket below. A 10-problem dry run cannot discriminate these hypotheses, and I do not claim it will [INFER].

| Hypothesis | Validity among completions vs completion time (within problem) | Completion hazard by generated tokens | Pooled association disappears within problem | Grader false-accept differs by length |
|---|---|---|---|---|
| C-0104 censoring only | flat | any | yes | no |
| C-0107 / C-0120 waste or late degradation | falls | falls | no | no |
| C-0106 constant hazard | falls only through proof length | any | no | no |
| C-0108 composition | flat | any | yes | no |
| C-0110 / C-0111 artifacts | apparent fall that vanishes after audit | any | — | yes |

The highest-value measurement per GPU-hour is the within-problem late-minus-early validity among natural completions, with an audit subsample. It needs the main screen. PREP only makes it executable and supplies planning spreads [INFER].

**C-0138 (dev-selected restart cutoff, the lead solution).**
- **Mechanism.** Under independent fresh attempts on problem i, RESTART(b,K) gives U_i = N_i·u_i(b), with N_i = Σ_{j<K}(1−F_i(b))^j. So it beats its own single capped attempt only where u_i(b) = 100·G_i(b) − 0.5·M_i(b)/1000 > 0 [INFER].
- **Baselines.** The strongest simple ones are a dev-selected fixed cap and the matched-cost mixture of caps.
- **Trivial explanations.** The gain could be capping alone or lower effort alone (C-0140), or the judge could favour short proofs (C-0111).
- **Closest prior work.** Short-m@k stops when the first m of k parallel chains finish and votes among them [FACT:arXiv:2505.17813]. Restart differs in two ways: it is sequential, and it has no vote, since a proof has no comparable final answer. The fixed-cutoff restart theory of Luby et al. assumes success is recognisable. Here completion is recognisable but validity is not, which is exactly the delta.
- **Cheapest kill.** The held-out main-screen contrast against the best fixed cap.

**C-0139 (forced proof at a thinking cap).**
- **Mechanism.** Closing the thinking channel at 16k and writing a bounded proof from the same prefix. This is s1-style budget forcing, which cuts reasoning short or extends it [FACT:arXiv:2501.19393].
- **Bound.** For forcing versus continuing, the utility gain is bounded by E_i[a_i(100 − u_i^C)], where a_i is the probability of still thinking at the cutoff [INFER]. The reviewer accepts the bound as valid but not as a 10-problem exclusion rule.
- **New in PREP.** `poc/llm.py:128` (`think_cuts`) already implements prefix forking in gpt-oss harmony format. So PREP can measure forced-proof validity on the same prefixes for almost no extra cost, at most 60 forks of up to 6k tokens. This is a descriptive planning readout and changes no status [INFER].

**C-0140 (medium effort), C-0141 (20b-first cascade), C-0142 (yield curve).** These stay secondary readouts, as the reviewer suggested.

**Self-kill check.** I considered parking C-0142, because it is a descriptive restatement of C-0107's yield inequality. I keep it, because it costs nothing extra and is the only claim whose falsifier is purely on the yield curve. No candidate in this thread duplicates a graveyard entry. G-0011 (NUMHINT) and G-0010 (single-hole repair) are Lean-side and unrelated.

### Response to the iteration-66 final review (all five major issues)

| # | Issue | Decision | Change in PREP v2 |
|---|---|---|---|
| 1 | Unspecified judges, rubric, 20b effort, parallel replay and cancellation | accept | A full configuration artifact `config.json` is specified below. It is written and hashed before any GPU call. CPU accounting tests must pass before generation. |
| 2 | Power gate not valid (normal-model multiplier, synthetic inflation, margin vs planning distance) | accept | PREP returns planning estimates and a sensitivity table only, with **no admission verdict**. Zero observed discordance is reported as "variance unresolved". The non-inferiority planning distance is Δ_A^plan + m. |
| 3 | Audit estimator unnormalized; conditional vs selection-repeating inference mixed | accept | The reviewer's normalized fixed-policy estimator is used, over a frozen policy grid with no selection in PREP. Every completed proof has a known positive inclusion probability. Results are labelled audit-label accuracy, not ground truth. |
| 4 | Hazard event and risk set inconsistent | accept | There are two separate hazards: whole-proof completion on cumulative generated tokens with all unfinished attempts at risk, and thinking termination on thinking tokens with still-thinking attempts at risk. Writing duration and terminal categories are logged. |
| 5 | Forcing bound used for exclusion | accept | The bound is reported descriptively with eligible-event counts, and no parking. A sparse-event-valid upper procedure is deferred to the main design. |

## Open questions

- Per-problem completion rates, throughput, live-cancel overrun and paired spreads are unknown. PREP measures them for at most 1.5 GPU-hours.
- Whether the strict judge accepts human-certified Open Proof Corpus (OPC) proofs at all is unknown. The OPC rubric (5 of 7 points) is more lenient than our strict prompt, so a control failure may be a rubric mismatch rather than a broken grader. PREP reports which.
- Whether a selection-aware audit design is needed for the main screen is left to that design.
- Contamination of competition years in gpt-oss training data stays a descriptive stratum.

## Ranked shortlist

1. **PSCREEN-PREP v2.** It is the cheapest action that makes the whole thread measurable, and nothing in Part P can move without it.
2. **Main screen** (C-0138 lead, with C-0140, C-0141, C-0142 and C-0107 readouts). Its design is written from PREP's planning estimates.
3. **16k forcing fork ticket** (C-0139). It is designed only if PREP's forced-proof readout and bound make it worthwhile.

## Knowledge updates

```claims-jsonl
{"op":"update","id":"C-0138","notes":"Iteration 71 P: unchanged claim; the preparation ticket is redesigned as PSCREEN-PREP v2, which adopts every iteration-66 review counter-proposal (explicit configuration artifact written before generation, CPU accounting tests before any GPU call, planning estimates instead of a power-admission verdict, a normalized fixed-policy audit estimator over a frozen policy grid, separate completion and thinking-termination hazards, descriptive forcing bound). No selection of (b, K) happens in PREP; cross-fitted selection is reserved for the main screen."}
{"op":"update","id":"C-0107","notes":"Iteration 71 P: readouts redefined per review: whole-proof completion hazard on cumulative generated tokens with all unfinished attempts at risk; thinking-termination hazard on thinking-token count with still-thinking attempts at risk; writing duration logged; terminal categories completed, empty final, no final channel, truncated at 48k (administrative censoring) and request error kept apart. All descriptive."}
{"op":"update","id":"C-0139","notes":"Iteration 71 P: PREP v2 adds a descriptive same-prefix forcing readout: every high-effort gpt-oss-120b attempt still in its analysis channel at 16k generated tokens is forked once, its thinking channel closed and a proof of at most 6k tokens written, then judged. The bound E_i[a_i(100 - u_i^C)] is reported with counts of eligible attempts and problems and is not used to exclude or park the claim; a sparse-event-valid upper confidence procedure is deferred to the main design."}
```

```refs-jsonl
{"id":"arXiv:2505.17813","title":"Don't Overthink it. Preferring Shorter Thinking Chains for Improved LLM Reasoning"}
{"id":"arXiv:2506.21621","title":"The Open Proof Corpus: A Large-Scale Study of LLM-Generated Mathematical Proofs"}
{"id":"arXiv:2501.19393","title":"s1: Simple test-time scaling"}
```

```graveyard-jsonl
```

```threads
threads:
  - problem: C-0102
    key_hypothesis: C-0107
    key_solution: C-0138
    why: "Restarting at a token cutoff is the cheapest real no-check proof policy, and whether long thinking is wasted decides if any cutoff policy can win; nothing can be tested until the preparation run measures the instrument."
```

```concept
flowchart LR
  P[10 dry-run OPC problems] --> H["120b high, 6 x 48k"]
  P --> M["120b medium, 3 x 48k"]
  P --> S["20b high, 3 x 48k"]
  H --> F["fork at 16k: close thinking, 6k proof (changed)"]
  H --> R["replay frozen grid: caps, RESTART(b,K), first-finished (changed)"]
  H --> L[10 live cancels at 8k]
  R --> J[strict judge x2, offline]
  M --> J
  S --> J
  F --> J
  J --> A[Poisson audit, normalized HT]
  A --> O["planning report (no admission verdict)"]
```

~~~prereg
# Preregistration — PSCREEN-PREP v2: configuration, instrument tests and dry run for the natural proof-attempt screen

- Type: diagnostic (pilot tier; changes no claim status)
- Target claims: C-0138 (primary), C-0107, C-0139, C-0140, C-0141, C-0142 (descriptive planning readouts only)
- Question (one sentence): Can the natural proof-attempt screen be run exactly as configured below, with passing accounting, replay and grader tests, and what are the planning spreads, completion profiles and costs from which the main-screen design will be written?
- Depends on: none. The main-screen prereg is written only after this ticket's results are analyzed.

## Hypotheses under test & predictions
| Hypothesis (claim id) | Predicted outcome if true | Predicted outcome if false |
|---|---|---|
| The instrument executes as configured (supports the C-0138 design) | CPU tests 1–3 pass before any GPU call; replay recount matches for 20 of 20 attempts; request-error rate at most 2% | Any mismatch or error rate above 2%: infeasible as designed (not falsified); the named component is repaired |
| The strict judge discriminates (prerequisite for C-0110 / C-0111 readouts) | At least 8 of 10 valid controls accepted and at least 8 of 10 invalid counterparts rejected | Fewer in either class: grader unfit; the ticket stops before generation |
| Planning quantities are estimable (main-screen design) | For each primary contrast, at least one discordant problem, so the paired spread is nonzero | Zero discordance: reported as "variance unresolved", not as zero required sample size |

## Configuration artifact (written to `results/proof/pscreen_prep/config.json`, sha256 logged before any GPU call)
- **Models.** gpt-oss-120b and gpt-oss-20b from the local checkpoint directories. The sha256 of each `config.json` and tokenizer file is recorded. Active parameters are read from the config at build and reported, not assumed.
- **Generation transport.** Raw harmony completions via the vLLM `/v1/completions` endpoint, as in `poc/llm.py:think_cuts`, so token IDs are logged.
  - System header: the harmony system message with `Reasoning: <effort>` and the date frozen as the literal string `2026-12-03`, not the wall clock.
  - User message: `<problem>\n\nWrite a complete and rigorous proof.`
  - Assistant generation starts at `<|start|>assistant`, so the model opens its own channels.
  - Sampling: temperature 1.0, top_p 1.0, `logprobs` = 5 with `return_tokens_as_token_ids`.
  - max_tokens 48,000 total generated tokens.
  - Seed = crc32("pid|arm|j") mod 2^31.
- **Arms per problem.**
  - 120b at reasoning effort high: 6 attempts.
  - 120b at medium: 3 attempts.
  - 20b at high: 3 attempts.
- **Channels and completion.** Thinking = every generated token before the first `<|channel|>final<|message|>`. Writing = tokens of the final channel. An attempt is COMPLETED at cutoff b if and only if its final channel ends with the `<|return|>` token at cumulative generated tokens ≤ b. Its proof is the final-channel text. Special-token IDs are read from the tokenizer at build.
- **Terminal categories.** COMPLETED; EMPTY_FINAL (the final channel is empty after stripping whitespace); NO_FINAL (stopped without opening a final channel); TRUNCATED (reached 48k: administrative censoring); ERROR (request failed). Only COMPLETED attempts submit.
- **Errors and retries.** On ERROR the logical attempt is not completed and is charged the tokens generated before the error. One same-seed retry is made and logged, and its tokens go to a measurement-overhead line. The retry is not replayed.
- **Judge.**
  - Prompt and procedure: the `JUDGE` prompt string of `host/proof/opc_sel.py` (sha256 recorded), gpt-oss-120b, reasoning effort medium, temperature 0.7, top_p 0.95, max_tokens = min(16000, 34000 − len(prompt)//2 − 500).
  - Readings: reading r ∈ {1, 2}, with seed = r·1000 + crc32("pid|arm|j|kind") mod 997.
  - Verdict parse: `opc_sel.boxed`. No verdict means INCORRECT, flagged as a parse failure. A judge request error gets one retry, then INCORRECT with a flag.
  - The primary label J is reading 1. Reading 2 is used only for agreement.
  - Judge tokens are a measurement cost and are never charged to any policy, because grading happens offline and is not part of the answer-time method.
- **Replay policies (frozen grid; no selection in this ticket).** Every expectation is computed exactly over all ordered tuples of distinct attempts of the problem.
  - ONE@b: one 120b-high attempt, cost min(L, b), where L is its total generated tokens. b ∈ {8, 16, 24, 32, 48}k.
  - RESTART(b,K): attempts in tuple order, each charged min(L_j, b). Submit the first attempt COMPLETED by b. If none is, V = 0. b ∈ {8, 12, 16, 24, 32}k, K ∈ {2, 3}.
  - FIRST-FINISHED-k (an adaptation of short-1@k to whole proofs), k ∈ {2, 3}, run on a lockstep token clock. t* is the smallest completion position in the tuple. Each attempt is charged min(L_j, t*), so an attempt that ended earlier without completing is charged its own L_j. The attempt completing at t* is submitted, with ties broken by the lower tuple index. If none completes by 48k, the cost is Σ min(L_j, 48k) and V = 0.
  - MEDIUM: one 120b-medium attempt at 48k.
  - CASCADE(b_s): one 20b attempt capped at b_s ∈ {16, 32, 48}k. If it completes, submit it. Otherwise run one 120b-high attempt at 48k. All pairs are used. Both tokens and active-parameter tokens are reported.
- **Deployed cost.** Replay cost plus ô × (the number of cancellations the policy issues), where ô is the mean overrun measured in the live-cancel test. Both the replay line and the deployed line are reported.
- **Forcing fork (descriptive, C-0139).** Every 120b-high attempt still in its thinking channel at 16,000 generated tokens is forked once.
  - The prefix is the first 16,000 generated token IDs, followed by `<|end|><|start|>assistant<|channel|>final<|message|>`, with no added sentence.
  - The forced proof has max_tokens 6,000, seed = attempt seed + 1, and is judged like any proof.
  - Its charged cost is 16,000 plus the forced-proof tokens.
- **Audit.**
  - Claude re-reads proofs blind to the judge verdict, arm and length, with the strict criteria of the JUDGE prompt.
  - Every COMPLETED natural or forced proof is Poisson-sampled with known inclusion probability ρ = 0.6 if J = CORRECT and 0.3 if J = INCORRECT, using a numpy generator with seed 20261205.
  - For each frozen grid policy π, A_π = (1/n) Σ_i [ Σ_a q_{π,ia} J_ia + Σ_{a∈S_i} q_{π,ia}(H_ia − J_ia)/ρ_ia ]. Here q is the exact tuple share in which π submits attempt a, S_i is the audited set of problem i, H is the audit label, and missing submissions contribute 0.
  - The interval comes from a problem-clustered bootstrap of the per-problem corrected term, conditional on the frozen policies. It is labelled "audit-label accuracy", not ground truth.
- **Hazards (C-0107).**
  - (a) Whole-proof completion hazard on cumulative generated tokens, with every not-yet-terminated attempt at risk.
  - (b) Thinking-termination hazard on thinking tokens, with still-thinking attempts at risk.
  - Bins (thousands of tokens): [0,4), [4,8), [8,12), [12,16), [16,24), [24,32), [32,40), [40,48].
  - TRUNCATED attempts are right-censored. EMPTY_FINAL, NO_FINAL and ERROR are separate competing terminal events, not completions.
  - Writing duration (final-channel tokens) is logged per attempt.

## Design
- Manipulated variable: none, beyond the fixed arms above. Policies are replayed offline on one request configuration.
- Controlled variables: every field of the configuration artifact; fresh sessions only; one frozen prompt.
- Strongest simple baseline: ONE@48k and the fixed-cap grid ONE@b. MEDIUM and FIRST-FINISHED-k are also replayed. The matched-cost mixture of caps is computed descriptively and reported as unavailable where the frontier does not reach the policy's cost.
- Model / data: 10 problems drawn with numpy seed 20261203 from the problem ids in `nlp_data/proof/opc/sel_items.json`, splits S2test, S3 and S4, without reading labels. The manifest and its sha256 are written before generation. S1 and S2dev are excluded because they were used to develop the judge.
- Seeds: 6 / 3 / 3 independent attempts per problem per arm (at least 3 each).
- Known-answer / sanity tests, run in this order. A failure stops the ticket as infeasible, not falsified.
  1. **Accounting (CPU).** Synthetic attempts that are completed, empty-final, no-final, truncated, errored, tied and all-failed reproduce hand-computed submissions, denominators, replay cost and deployed cost for every policy.
  2. **Planted effect (CPU).** Synthetic populations with planted RESTART(16k,2) − ONE@48k utility gains of 0 and +4 U. The fixed-policy replay estimator with problem bootstrap covers the planted value in at least 91% of 300 replications with 1,000 draws. This is an implementation check only and makes no claim about transfer to real problems.
  3. **Closed form (CPU).** Tuple replay matches N_i·G_i(b) and N_i·M_i(b) on synthetic data within Monte Carlo error.
  4. **Grader (GPU, before generation).**
     - Valid controls: 10 OPC proofs with human label correct, one per problem, from S2test/S3/S4 problems not in the dry-run manifest, drawn with seed 20261204.
     - Invalid counterparts: each control with one necessary step replaced by a false claim, edited by Claude. All 10 edits are frozen with sha256 before any judge call, and their consequentiality is confirmed by the blind strict re-reading.
     - Pass: at least 8 of 10 controls accepted and at least 8 of 10 counterparts rejected.
     - Rejected controls are also re-read to separate rubric mismatch from grader error. Either stops the ticket.
  5. **Replay (GPU).** Token counts and channel boundaries recomputed from logged token IDs equal the logged values for 20 random attempts. 10 live streaming cancels at 8k record the tokens generated after the cancel.

## Metrics
- Primary (diagnostic): pass or fail of tests 1–5 and the error rate. Then the planning report, with no admission verdict. For each primary contrast:
  - **Contrasts:** RESTART grid cells minus ONE@48k; RESTART minus each fixed cap; FIRST-FINISHED-k minus ONE@48k; MEDIUM minus ONE@48k and minus each grid cell; CASCADE minus ONE@48k.
  - **Per contrast:** the point estimate; the paired across-problem SD s_D with the number of discordant problems; and n_req = (2.80·κ·s_D/D)² for κ ∈ {1, 1.5, 2, 3}.
  - **Planning distance D:** 2.0 U (the useful utility effect) for utility superiority. For accuracy non-inferiority with margin m = 5 points, D = Δ_A^plan + m, reported at Δ_A^plan ∈ {observed point estimate, 0, −2.5} points.
  - **Zero discordance:** "variance unresolved", with no n_req.
- Secondary:
  - tokens, active-parameter tokens, wall-clock and GPU-hours per attempt by arm;
  - terminal-category rates;
  - both hazards and writing duration;
  - validity among completions by completion bin;
  - forced-proof validity versus same-attempt continued validity, with eligible-attempt and eligible-problem counts;
  - the forcing bound point estimate (descriptive only);
  - judge reading-1 versus reading-2 agreement;
  - audit false-accept and false-reject rates with Clopper–Pearson intervals;
  - audit-corrected versus uncorrected accuracy per grid policy;
  - live-cancel overrun.

```predictions
- id: kat_accounting
  metric: accounting_test_pass
  expect: true
- id: kat_planted
  metric: planted_coverage_min
  expect: ">= 0.91"
- id: kat_replay
  metric: replay_recount_match
  expect: "20/20"
- id: kat_grader
  metric: grader_valid_accept_and_invalid_reject
  expect: ">= 8/10 and >= 8/10"
- id: error_rate
  metric: request_error_rate
  expect: "<= 0.02"
```

## Decision rule (outcome → next action)
| Outcome | Interpretation | Claim status change | Next stage |
|---|---|---|---|
| Test 1, 2 or 3 fails | Accounting or replay code faulty; infeasible as designed | none | D: repair the named component and rerun PREP |
| Test 4 fails | Grader unfit (or rubric mismatch, reported separately); no generation was spent | none | D: grader repair, or a different offline grading instrument |
| Test 5 fails, or error rate above 2% | Replay contract or serving unreliable; infeasible as designed | none | D: repair and rerun |
| All tests pass | Instrument executable; planning report available | none | A, then P/D: write the main-screen prereg from the planning report, with the cross-fitted selection, a selection-aware audit design and a sparse-event-valid forcing procedure |
| All pass, but every primary contrast needs n_req above 600 problems at κ = 1.5 | The main screen as conceived is likely underpowered | none | P: redesign (fewer contrasts, or a larger paired effect per problem) before any main run |

## Budget
- Max GPU-hours: 1.5, enforced by the entry point from the running total in jobs.jsonl. If it is reached, the run stops and reports infeasible as budgeted.
- Planning figures (speculation): generation about 0.8, forks about 0.05, judge readings of about 280 proofs about 0.3.
- Max wall-clock: 6 h on gpu-server (any of GPUs 0–7). Tests 1–3, replay and statistics run on CPU. GPU memory and temporary files are cleaned on exit by the job wrapper.
- Entry point: `host/proof/pscreen.py`, written by Claude and run through `python -m rloop job`.

## Pseudocode
```
config:   write config.json (models+hashes, prompts+hashes, seeds, channels, completion, categories, replay grid, judge, audit) -> sha256
cpu:      test1 accounting; test2 planted (300 reps x 1000 boots); test3 closed form; stop on failure
manifest: 10 problems (seed 20261203, S2test/S3/S4), 10 controls (seed 20261204, disjoint); Claude writes 10 invalid edits -> sha256
g0:       judge controls and counterparts; strict re-read of the counterparts and of any rejected control; stop unless >= 8/10 each
gen:      per problem: 120b-high x6, 120b-medium x3, 20b-high x3 @48k, raw harmony, token ids + top-5 logprobs
fork:     120b-high attempts still thinking at 16k -> close thinking, final <= 6k
cancel:   10 live streaming cancels at 8k -> overrun
replay:   test5 recount 20 attempts; exact tuple replay of the frozen grid -> acc, tokens, active-param tokens, U (replay and deployed)
judge:    reading 1 and 2 on every completed natural and forced proof
audit:    Poisson sample (rho 0.6 / 0.3, seed 20261205); blind Claude re-read; normalized HT per frozen policy; problem bootstrap
report:   hazards (a)(b), writing duration, categories, forcing readout and bound, planning table with kappa sensitivity -> results/proof/pscreen_prep/; cleanup gpu-server
```
~~~

~~~brief
**What changed.** Nothing new was measured. The proof thread's preparation run was redesigned so that every remaining objection from the reviewing model is fixed. Its role is now only to build and test the measuring tools and to report planning numbers.

**Question.** For gpt-oss-120b writing hard competition proofs with nothing checking the answer, can we reliably measure policies such as "restart at a token cutoff" against one long attempt, fixed cutoffs, lower reasoning effort and a small-model-first cascade?

**Result.** The design now does four things:
- It fixes every setting before any GPU is used: prompts, judge, effort levels, seeds, what counts as a finished proof, and how parallel and cancelled attempts are charged.
- It runs bookkeeping tests on the CPU first.
- It tests the offline grader on 10 known-good and 10 deliberately broken proofs before generating anything.
- It runs a 10-problem dry run, including a small test of forcing a proof at 16,000 tokens.

It no longer claims to prove the later main run has enough power. It reports spreads and a sensitivity table instead.

**Why we think so.** Reasoning only. Both reviewer objections and the existing code were checked in this session. No proof from our generator has been graded yet.

**What would prove it wrong.** Failed bookkeeping or replay tests, a grader that accepts broken proofs or rejects good ones, or more than 2% failed requests. Any of these means the run is infeasible as designed, not that the methods fail.

**Disagreements.** None open. All five reviewer points were accepted.

**Next.** Queue the preparation run (at most 1.5 GPU-hours), analyze it, then design the main run, which will probably cost 12–30 GPU-hours.
~~~

~~~research-md
# Efficient mathematics without answer-time checks — research overview
## Problem
The project looks for methods that keep or raise accuracy on mathematical computation and proofs while cutting cost. It has three parts:
- Part A: inference-time answering.
- Part B: training by reinforcement learning.
- Part P: hard natural-language proofs.

In the standard setting nothing checks an answer at answer time. There is no external verifier, no self-built test and no model judging candidates. Accuracy is measured offline. Results are reported as accuracy, fully charged tokens, active-parameter tokens and the secondary utility U = 100·accuracy − 0.5·thousands of tokens, always next to measured baselines.

## What is established
- C-0042 (stored hindsight opportunity), from the audited experiment E-0035: sizeable hindsight headroom over fixed baselines on Euler, word problems and MathConstruct. This is an opportunity, not a policy.
- C-0054 (the shorter attempt tends to be correct), from the audited E-0040: on MathConstruct, the shorter of two disagreeing gpt-oss-120b attempts was correct 66.1% of the time, against 50% chance.
- C-0058 (token-gated keep-the-shorter selection), from the audited E-0047: it met its efficiency criterion on MathConstruct and falls back to one attempt on Euler and word problems.
- C-0031, from the audited E-0026: on corrected word-problem grading, hint prompting showed no utility advantage over agreement sampling.
- C-0002: the stored Lean baseline solved 17 of 120 G1 statements and 0 of 116 G2 statements.
- Verified papers:
  - shorter thinking chains are preferred for final-answer math (arXiv:2505.17813);
  - budget forcing cuts or extends reasoning at test time (arXiv:2501.19393);
  - the Open Proof Corpus provides over 5,000 human-evaluated model proofs (arXiv:2506.21621).

## Current hypotheses
**Part A (thread T05, C-0100: restart policies on the inference-time frontier).** An unaudited fresh run, E-0100, put the existing restart rule about 1.8 points above the line between one attempt and two-sample agreement. Its baseline panel is incomplete and failed-run costs were not charged. Live ideas, all reasoning only:
- C-0144: late Euler answers are less precise than restarts.
- C-0145: most failures are early stops.
- C-0146: a cross-fitted cutoff restart with a fixed fallback.

**Part B (thread T06, C-0101: label-free training of Qwen3-4B on MathConstruct).** The fresh untrained screen E-0102 is running. Reward hypotheses C-0124 to C-0129 are reasoning only.

**Part P (thread T07, C-0102: no-check proof generation).** The lead candidate is C-0138: restart at a token cutoff chosen on half the problems, submitting the first finished proof. Rivals and readouts:
- C-0140: lower reasoning effort is just as good.
- C-0141: a gpt-oss-20b-first cascade.
- C-0139: forcing the proof at a 16,000-token thinking cap.
- C-0107 and C-0142: long thinking wastes tokens, and where the valid-proof yield peaks.

All are reasoning only. No proof from our own generator has been graded. The next step is the preparation ticket PSCREEN-PREP v2. It fixes every configuration, runs bookkeeping, replay and grader tests, and runs a 10-problem dry run with a small forcing test. It reports planning numbers rather than a power verdict.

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

## Vote

- The only action that can move Part P is to get the preparation ticket queued and run. Every remaining reviewer objection is adopted, so this design should pass the gate.
- If it is queued, A (analyze) is the right next stage. If the gate rejects it again, the fallback will return the thread to P or D as before.
- Six design iterations have now passed without a measurement in this thread. I flag that to the PI as a non-blocking escalation.
- Priority stays high: the ticket cheaply decides whether the whole proof-policy line is measurable.

```vote
next: A
focus: [C-0138, C-0107, C-0139, C-0140, C-0141, C-0142]
reason: "Run the redesigned preparation ticket (fixed configuration, bookkeeping and grader tests, 10-problem dry run with a small forcing test, at most 1.5 GPU-hours) and analyze its planning numbers before designing the main proof-policy screen."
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
escalate_reason: "The proof thread has gone six design iterations without queuing any experiment; this redesign adopts every remaining reviewer objection, and if the gate still rejects it the PI should check whether the admission bar for a 1.5 GPU-hour preparation run is set higher than the pilot tier intends."
```