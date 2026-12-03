I checked the reviewer's code claims against the repo and they hold. The server default is `--max-model-len 40960`. The `boxed` parser falls back to verdict words in the last 400 characters. The judge's token allowance is character-based. `think_cuts` also adds an early-stop sentence and stamps the wall-clock date. Below is the final answer, with all five issues accepted and adjusted where the reviewer's fix needed tightening.

## Summary

This is the final propose-and-design answer for thread T07 (Part P: no-check generation methods for hard natural-language proofs). Nothing has been measured. No proof from our own generator has been graded, and no experiment from this thread has been queued in seven design rounds.

The reviewer's five objections are all valid and repairable. The 48k generation cap exceeds the 40,960 default server context, so the instrument itself could create a length effect. Failed grading also became INCORRECT. The positive controls were certified under a more lenient rubric than the one being tested. The closest-work comparison missed thinking-first selection. The discrimination table conflated yield with validity. I accept all five, and the redesigned ticket is PSCREEN-PREP v3. The hypotheses are unchanged and no claims are added. Confidence that the ticket is executable is moderate. Confidence in any scientific claim is unchanged, which means reasoning only.

## Analysis

### Response to the review

1. **Context limits and grading failures (major): accept, with two additions.**
   - I verified in `host/gpu-server/mk.sh` that the server default is `--max-model-len 40960`. A 48k generation cap would silently truncate at about 40k.
   - I verified in `host/proof/opc_sel.py` that the judge allowance is character-based and that `boxed` falls back to narrative verdict words.
   - PREP v3 fixes the server context at 65,536. It asserts the server's reported `max_model_len` before any call.
   - It tokenizes every complete prompt and requires prompt tokens plus the registered output allowance to fit in context. A generation prompt plus 48,000 tokens must fit. A judge input plus 16,000 tokens must fit.
   - Judge outcomes are now GRADED (explicit final `CORRECT` or `INCORRECT` only), UNGRADED_CONTEXT, UNGRADED_TRUNCATED, UNGRADED_PARSE and UNGRADED_ERROR. None of the ungraded outcomes is treated as INCORRECT.
   - My addition 1: every ungraded proof is audited by Claude with inclusion probability 1. Its audit label replaces the judge label in the estimator, so no accuracy depends on an imputed label.
   - My addition 2: accuracy is also reported as a bound, with ungraded proofs counted as all-wrong and all-right. If more than 5% of completed proofs are ungraded, the ticket is infeasible as designed, because the judge cannot process this population.
2. **Positive controls not certified under the strict rubric (major): accept.** I add one thing to the counter-proposal. Certification uses a deterministic candidate order so that the choice of controls cannot depend on judge output. If fewer than 6 strict-qualifying controls are found in the 30-candidate budget, the grader test is reported as an unresolved prerequisite. Generation then proceeds with the grader labelled uncertified, because generation does not depend on it. This stops a missing control from blocking the whole ticket.
3. **Closest-work comparison overstated (major): accept.** Short-1@k selects the first chain to finish thinking, and sequential execution is not new [FACT:arXiv:2505.17813]. I keep whole-proof-first and add thinking-first replay from the same traces. The contribution is narrowed to a development-selected, fixed-cutoff, submit-first-completed policy evaluated on full-proof validity [INFER].
4. **Yield and validity conflated (minor): accept.** Under censoring-only behaviour G_i(b) = p_i·F_i(b), so yield p_i·F_i(b)/M_i(b) varies with the cutoff even when validity among completions is constant [INFER]. The table now has a separate yield row. The negative late-minus-early validity prediction belongs to C-0120 only.
5. **Forcing helper mismatch (minor): accept.** I had wrongly said `think_cuts` implements the registered intervention. It reconstructs prefixes through text, appends an early-stop sentence and stamps the wall-clock date. PREP adds a separate `force_fork` function. A structural test asserts that the forced request is exactly the prompt token IDs, plus the first 16,000 generated token IDs, plus the channel-transition tokens. Forced-proof tokens are charged to the policy, and everything else goes on the overhead line.

### Targets and hypotheses

**C-0107 (long thinking wastes tokens on proof attempts).** Its yield version says valid-proof yield per charged token is higher under a cap. That version can coexist with C-0104, the censoring-only hypothesis, so it is not an exclusive mechanism.

| Hypothesis | Yield p·F(b)/M(b) vs cutoff | Validity among completions vs completion time (within problem) | Pooled association vanishes within problem | Grader false-accept varies with length |
|---|---|---|---|---|
| C-0104 censoring only | may vary | flat | yes | no |
| C-0107 (yield version) | peaks at a cutoff below 48k | not predicted | not predicted | no |
| C-0120 late completions less valid | not predicted | falls | no | no |
| C-0106 constant hazard | not predicted | falls only through proof length | no | no |
| C-0108 composition | not predicted | flat | yes | no |
| C-0110 / C-0111 artifacts | not predicted | apparent fall that vanishes after audit | not predicted | yes |

The preparation sample cannot discriminate these, and PREP reports them descriptively [INFER]. The highest-value measurement per GPU-hour remains the within-problem late-minus-early validity among natural completions, with an audit subsample. That measurement belongs to the main screen.

**C-0138 (dev-selected restart cutoff, lead solution).**
- Under independent fresh attempts, RESTART(b,K) has U_i = N_i·u_i(b), where N_i = Σ_{j<K}(1−F_i(b))^j. It beats a single capped attempt only where u_i(b) = 100·G_i(b) − 0.5·M_i(b)/1000 > 0 [INFER].
- The strongest simple baselines are a dev-selected fixed cap and the matched-cost mixture of caps.
- The trivial explanations are capping alone, lower effort alone (C-0140), and a judge that favours short proofs (C-0111).
- The cheapest kill is the held-out main-screen contrast against the best fixed cap.

**C-0139 (forced proof at a thinking cap).** The forcing bound E_i[a_i(100 − u_i^C)] stays descriptive, with eligible-event counts and no parking [INFER]. Budget forcing is prior work [FACT:arXiv:2501.19393].

**C-0140, C-0141, C-0142.** These remain secondary readouts. No graveyard entry is duplicated.

## Open questions

- Per-problem completion rates, throughput, live-cancel overrun and paired spreads are unknown. PREP measures them for at most 1.5 GPU-hours.
- Whether 65k context fits the 120b on one GPU alongside the usual memory fraction is unknown. The entry point's startup assertion is the check.
- Whether strict-qualifying OPC controls are available is unknown. Claude's certification reading answers it.
- The main screen may need a selection-aware audit design. That is left to its own design.

## Ranked shortlist

1. **PSCREEN-PREP v3.** It is the cheapest action that makes Part P measurable.
2. **Main screen** (C-0138 lead, with C-0140, C-0141, C-0142 and C-0107 readouts), designed after PREP's planning report.
3. **16k forcing ticket** (C-0139), designed only if PREP's forced-proof readout makes it worthwhile.

## Knowledge updates

```claims-jsonl
{"op":"update","id":"C-0138","notes":"Iteration 71 P final: the preparation ticket is PSCREEN-PREP v3. It fixes the server context at 65,536 and asserts it at startup, tokenizes every prompt and judge input against registered output allowances, keeps ungraded proofs separate from invalid proofs (audited with probability 1 and reported with all-wrong and all-right bounds), certifies positive controls against the strict rubric before any judge call, and adds a thinking-first replay policy. The novelty statement is narrowed to a development-selected, fixed-cutoff, submit-first-completed policy evaluated on full-proof validity, since short-1@k already selects by thinking completion and describes sequential execution. No selection of cutoffs happens in PREP."}
{"op":"update","id":"C-0107","notes":"Iteration 71 P final: the valid-proof yield curve p*F(b)/M(b) is a separate descriptive readout and can vary with the cutoff even under censoring-only behaviour (C-0104), so it is not mutually exclusive with it. Completion and thinking-termination hazards stay separate. Everything is descriptive in the preparation run."}
{"op":"update","id":"C-0120","notes":"Iteration 71 P final: this claim alone carries the prediction that validity among completed proofs falls with completion time within a problem. The preparation run reports the late-minus-early difference descriptively and does not claim to discriminate it from censoring-only behaviour."}
{"op":"update","id":"C-0139","notes":"Iteration 71 P final: PREP adds a separate force_fork function, not the legacy think_cuts helper, which reconstructs prefixes through text, appends an early-stop sentence and uses the wall-clock date. A structural test asserts that the forced request equals the prompt token IDs plus the first 16,000 generated token IDs plus only the channel-transition tokens. The forcing bound is reported descriptively with eligible-event counts and is not used to exclude or park the claim."}
```

```refs-jsonl
{"id":"arXiv:2505.17813","title":"Don't Overthink it. Preferring Shorter Thinking Chains for Improved LLM Reasoning"}
{"id":"arXiv:2506.21621","title":"The Open Proof Corpus: A Large-Scale Study of LLM-Generated Mathematical Proofs"}
{"id":"arXiv:2501.19393","title":"s1: Simple test-time scaling"}
```

```graveyard-jsonl
```

```response
- issue: "Server context limit unspecified, character-based judge allowance, and failed grading treated as INCORRECT can create a length-dependent measurement error"
  decision: accept
  reason: "I verified that the repo default is a 40,960-token context, below the 48k generation cap, and that the parser falls back to narrative verdict words; v3 fixes context at 65,536 with a startup assertion, tokenizes every input against registered allowances, parses only an explicit final verdict, keeps ungraded proofs separate, and audits them with probability 1, with an added 5% ungraded-rate stop."
- issue: "Open Proof Corpus positive labels do not certify the strict rubric, so rejecting controls could falsely disqualify a working grader"
  decision: accept
  reason: "Claude certifies each candidate control against the frozen strict rubric before any judge call, in a deterministic order from a 30-candidate pool; if fewer than 6 qualify, the grader is reported as an unresolved prerequisite rather than failed, and generation proceeds because it does not depend on the grader."
- issue: "Closest-work comparison overlooks short-1@k and sequential execution, and whole-proof-first replay does not implement thinking-first selection"
  decision: accept
  reason: "Short-1@k selects on thinking completion, so I add a thinking-first replay policy from the same traces with specified cancellation charges, ties and no hindsight fallback, keep whole-proof-first separately, and narrow the contribution to a development-selected fixed-cutoff submit-first-completed policy on full-proof validity."
- issue: "Discrimination table conflates cutoff-yield improvement with declining completed-proof validity"
  decision: accept
  reason: "Under censoring-only behaviour yield p*F(b)/M(b) varies with the cutoff while validity among completions is flat, so yield gets its own row and the negative late-minus-early validity prediction is assigned to C-0120 only."
- issue: "The existing think_cuts helper does not implement the registered exact token-prefix forcing"
  decision: accept
  reason: "I confirmed it uses text reconstruction, an inserted early-stop sentence and the wall-clock date, so PREP adds a separate force_fork function with a structural token-ID test and charges forced-proof tokens to the policy and everything else to overhead."
```

```concept
flowchart LR
  P[10 dry-run OPC problems] --> H["120b high, 6 x 48k"]
  P --> M["120b medium, 3 x 48k"]
  P --> S["20b high, 3 x 48k"]
  H --> F["fork at 16k: exact token prefix, 6k proof (changed)"]
  H --> R["replay frozen grid: caps, RESTART, whole-proof-first, thinking-first (changed)"]
  H --> L[10 live cancels at 8k]
  R --> J["strict judge x2, context-checked, offline"]
  M --> J
  S --> J
  F --> J
  J --> A["audit: ungraded at prob 1, Poisson otherwise, normalized HT"]
  A --> O["planning report with bounds, no admission verdict"]
```

~~~prereg
# Preregistration — PSCREEN-PREP v3: configuration, instrument tests and dry run for the natural proof-attempt screen

- Type: diagnostic (pilot tier; changes no claim status)
- Target claims: C-0138 (primary), C-0107, C-0120, C-0139, C-0140, C-0141, C-0142 (descriptive planning readouts only)
- Question (one sentence): Can the natural proof-attempt screen be run exactly as configured below, with passing context, accounting, replay and grader tests, and what are the planning spreads, completion profiles and costs from which the main-screen design will be written?
- Depends on: none. The main-screen prereg is written only after this ticket's results are analyzed.

## Hypotheses under test & predictions
| Hypothesis (claim id) | Predicted outcome if true | Predicted outcome if false |
|---|---|---|
| The instrument executes as configured (supports the C-0138 design) | CPU tests 1–3 and the context and structural checks pass before any generation; replay recount matches for 20 of 20 attempts; request-error rate at most 2%; ungraded rate at most 5% | Any mismatch or rate above threshold: infeasible as designed (not falsified); the named component is repaired |
| The strict judge discriminates (prerequisite for the C-0110 / C-0111 readouts) | Among Claude-certified strict controls, at least ceil(0.8·n_c) accepted and at least ceil(0.8·n_c) of their counterparts rejected | Fewer in either class: grader unfit, ticket stops before generation. If n_c < 6: grader reported as an unresolved prerequisite (not failed), generation proceeds with the grader labelled uncertified |
| Planning quantities are estimable (main-screen design) | For each primary contrast, at least one discordant problem, so the paired spread is nonzero | Zero discordance: reported as "variance unresolved", not as zero required sample size |

## Configuration artifact (written to `results/proof/pscreen_prep/config.json`, sha256 logged before any GPU call)
- **Models.** gpt-oss-120b and gpt-oss-20b from the local checkpoint directories. The sha256 of each `config.json` and tokenizer file is recorded. Active parameters are read from the config at build and reported.
- **Server context.** vLLM is launched with `--max-model-len 65536`, overriding the lane default of 40960. At startup the entry point reads the served `max_model_len` and aborts if it is below 65,536.
- **Generation transport.** Raw harmony completions via `/v1/completions` with the prompt passed as token IDs, so token IDs are logged.
  - System header: the harmony system message with `Reasoning: <effort>` and the date frozen as the literal string `2026-12-03`, not the wall clock.
  - User message: `<problem>\n\nWrite a complete and rigorous proof.`
  - Assistant generation starts at `<|start|>assistant`, so the model opens its own channels.
  - Sampling: temperature 1.0, top_p 1.0, `logprobs` = 5 with `return_tokens_as_token_ids`.
  - max_tokens 48,000 total generated tokens. Before generation every prompt is tokenized and must satisfy prompt_tokens + 48,000 ≤ 65,536.
  - Seed = crc32("pid|arm|j") mod 2^31.
- **Arms per problem.** 120b high: 6 attempts. 120b medium: 3 attempts. 20b high: 3 attempts.
- **Channels and completion.** Thinking = every generated token before the first `<|channel|>final<|message|>`. Writing = tokens of the final channel. An attempt is COMPLETED at cutoff b if and only if its final channel ends with `<|return|>` at cumulative generated tokens ≤ b. Its proof is the final-channel text. Special-token IDs are read from the tokenizer at build.
- **Terminal categories.** COMPLETED; EMPTY_FINAL; NO_FINAL; TRUNCATED (reached 48k, administrative censoring); ERROR (request failed). Only COMPLETED attempts submit.
- **Errors and retries.** On ERROR the logical attempt is not completed and is charged the tokens generated before the error. One same-seed retry is made and logged, and its tokens go to a measurement-overhead line. The retry is not replayed.
- **Judge.**
  - Prompt: the `JUDGE` prompt string of `host/proof/opc_sel.py` (sha256 recorded), gpt-oss-120b, reasoning effort medium, temperature 0.7, top_p 0.95.
  - Allowance: max_tokens = 16,000, fixed. The complete formatted judge input is tokenized and must satisfy input_tokens + 16,000 ≤ 65,536. Otherwise the proof is UNGRADED_CONTEXT. No character-based allowance is used.
  - Verdict parse: only an explicit final `\boxed{CORRECT}` or `\boxed{INCORRECT}`. The inherited narrative-word fallback is disabled.
  - Judge outcomes: GRADED (CORRECT or INCORRECT), UNGRADED_CONTEXT, UNGRADED_TRUNCATED (finish reason length with no verdict), UNGRADED_PARSE (no explicit verdict), UNGRADED_ERROR (request failed after one retry). None is treated as INCORRECT.
  - Readings: r ∈ {1, 2}, seed = r·1000 + crc32("pid|arm|j|kind") mod 997. The primary label J is reading 1. Reading 2 is used only for agreement. A proof is ungraded if reading 1 is ungraded.
  - Judge tokens are a measurement cost and are never charged to any policy, because grading happens offline.
- **Replay policies (frozen grid; no selection in this ticket).** Every expectation is computed exactly over all ordered tuples of distinct attempts of the problem.
  - ONE@b: one 120b-high attempt, cost min(L, b), where L is its total generated tokens. b ∈ {8, 16, 24, 32, 48}k.
  - RESTART(b,K): attempts in tuple order, each charged min(L_j, b). Submit the first attempt COMPLETED by b. If none is, V = 0. b ∈ {8, 12, 16, 24, 32}k, K ∈ {2, 3}.
  - WHOLE-FIRST-k (adaptation of short-1@k to whole proofs), k ∈ {2, 3}: lockstep token clock over cumulative generated tokens. t* is the smallest completion position in the tuple. Each attempt is charged min(L_j, t*). The attempt completing at t* is submitted, ties to the lower tuple index. If none completes by 48k, cost is Σ min(L_j, 48k) and V = 0.
  - THINK-FIRST-k (closer to short-1@k), k ∈ {2, 3}: lockstep clock over thinking tokens. t* is the smallest thinking-termination position, meaning the first entry into the final channel. Ties go to the lower tuple index. Competitors are cancelled at t* and charged min(L_j, t*), except an attempt that ended earlier without a final channel, which is charged its own L_j. The selected attempt is charged its full length up to its original 48k cap. If its write-up ends EMPTY_FINAL or TRUNCATED, V = 0 with no hindsight fallback to a cancelled competitor. If no attempt enters the final channel by 48k, cost is Σ min(L_j, 48k) and V = 0.
  - MEDIUM: one 120b-medium attempt at 48k.
  - CASCADE(b_s): one 20b attempt capped at b_s ∈ {16, 32, 48}k. If it completes, submit it. Otherwise run one 120b-high attempt at 48k. All pairs are used. Tokens and active-parameter tokens are both reported.
- **Deployed cost.** Replay cost plus ô × (the number of cancellations the policy issues), where ô is the mean overrun measured in the live-cancel test. Both the replay line and the deployed line are reported.
- **Forcing fork (descriptive, C-0139).** Implemented as a new `force_fork` function. The legacy `think_cuts` helper is not used.
  - Every 120b-high attempt still in its thinking channel at 16,000 generated tokens is forked once.
  - The request is the token IDs of the original prompt, then the first 16,000 generated token IDs, then `<|end|><|start|>assistant<|channel|>final<|message|>` as token IDs. Nothing else is added, and no text is re-tokenized.
  - The forced proof has max_tokens 6,000, seed = attempt seed + 1, and is judged like any proof.
  - Its charged cost is 16,000 plus the forced-proof tokens.
- **Audit.**
  - Claude re-reads proofs blind to the judge verdict, arm and length, with the strict criteria of the JUDGE prompt.
  - Every UNGRADED completed proof is audited with inclusion probability ρ = 1, and its audit label H replaces the judge label.
  - Every GRADED completed natural or forced proof is Poisson-sampled with ρ = 0.6 if J = CORRECT and 0.3 if J = INCORRECT, using a numpy generator with seed 20261205.
  - For each frozen grid policy π: A_π = (1/n) Σ_i [ Σ_a q_{π,ia} Ĵ_ia + Σ_{a∈S_i} q_{π,ia}(H_ia − Ĵ_ia)/ρ_ia ]. Here q is the exact tuple share in which π submits attempt a. S_i is the audited set. Ĵ = J for graded proofs and Ĵ = 0 for ungraded ones, whose ρ = 1 makes the term collapse to H. Missing submissions contribute 0.
  - The interval comes from a problem-clustered bootstrap of the per-problem corrected term, conditional on the frozen policies. It is labelled "audit-label accuracy", not ground truth.
  - The bound report gives accuracy with ungraded proofs all counted wrong and all counted right, before audit.
- **Hazards (C-0107).**
  - (a) Whole-proof completion hazard on cumulative generated tokens, with every not-yet-terminated attempt at risk.
  - (b) Thinking-termination hazard on thinking tokens, with still-thinking attempts at risk.
  - Bins (thousands of tokens): [0,4), [4,8), [8,12), [12,16), [16,24), [24,32), [32,40), [40,48].
  - TRUNCATED attempts are right-censored. EMPTY_FINAL, NO_FINAL and ERROR are separate competing terminal events.
  - Writing duration is logged per attempt. The valid-proof yield curve p·F(b)/M(b) is reported as a separate descriptive readout.

## Design
- Manipulated variable: none, beyond the fixed arms above. Policies are replayed offline on one request configuration.
- Controlled variables: every field of the configuration artifact; fresh sessions only; one frozen prompt.
- Strongest simple baseline: ONE@48k and the fixed-cap grid ONE@b. MEDIUM, WHOLE-FIRST-k and THINK-FIRST-k are also replayed. The matched-cost mixture of caps is computed descriptively and reported as unavailable where the frontier does not reach the policy's cost.
- Model / data: 10 problems drawn with numpy seed 20261203 from the problem ids in `nlp_data/proof/opc/sel_items.json`, splits S2test, S3 and S4, without reading labels. The manifest and its sha256 are written before generation. S1 and S2dev are excluded because they were used to develop the judge.
- Seeds: 6 / 3 / 3 independent attempts per problem per arm (at least 3 each).
- Known-answer / sanity tests, in this order. A failure stops the ticket as infeasible, not falsified.
  1. **Accounting (CPU).** Synthetic attempts that are completed, empty-final, no-final, truncated, errored, tied, all-failed and ungraded reproduce hand-computed submissions, denominators, replay cost and deployed cost for every policy, including THINK-FIRST with a failed write-up and no fallback.
  2. **Planted effect (CPU).** Synthetic populations with planted RESTART(16k,2) − ONE@48k utility gains of 0 and +4 U. The fixed-policy replay estimator with problem bootstrap covers the planted value in at least 91% of 300 replications with 1,000 draws. This is an implementation check only.
  3. **Closed form (CPU).** Tuple replay matches N_i·G_i(b) and N_i·M_i(b) on synthetic data within Monte Carlo error.
  4. **Context and structure (CPU plus server).**
     - The served `max_model_len` equals 65,536.
     - The tokenized length check passes for all prompts.
     - A mock `force_fork` request equals prompt IDs + the first 16,000 generated IDs + the channel-transition IDs, with no other tokens.
     - The judge parser accepts the explicit verdict forms and returns ungraded for narrative-only text.
  5. **Grader (GPU, before generation).**
     - Candidate pool: 30 OPC proofs with human label correct, from S2test/S3/S4 problems not in the dry-run manifest, ordered by numpy seed 20261204.
     - Claude reads candidates in that order against the frozen strict rubric, blind to any judge output. It freezes the first 10 qualifying ones from distinct problems as strict controls (n_c ≤ 10), with sha256 logged. Candidates are not skipped or reordered afterwards.
     - For each control Claude writes one counterpart with one necessary step replaced by a false claim. Consequentiality is confirmed by a blind strict re-reading. Controls and counterparts are frozen together before any judge call.
     - Pass: at least ceil(0.8·n_c) controls accepted and at least ceil(0.8·n_c) counterparts rejected. A rejected strict control counts as a grader error, since it is already certified.
     - If n_c < 6 within the 30 candidates, this test is reported as an unresolved prerequisite (not a failure), and the grader is labelled uncertified. Generation proceeds.
  6. **Replay (GPU).** Token counts and channel boundaries recomputed from logged token IDs equal the logged values for 20 random attempts. 10 live streaming cancels at 8k record the tokens generated after the cancel.

## Metrics
- Primary (diagnostic): pass or fail of tests 1–6, the request-error rate and the ungraded rate. Then the planning report, with no admission verdict. For each primary contrast:
  - **Contrasts:** RESTART grid cells minus ONE@48k; RESTART minus each fixed cap; WHOLE-FIRST-k and THINK-FIRST-k minus ONE@48k; THINK-FIRST-k minus WHOLE-FIRST-k; MEDIUM minus ONE@48k and minus each grid cell; CASCADE minus ONE@48k.
  - **Per contrast:** the point estimate; the paired across-problem SD s_D with the number of discordant problems; and n_req = (2.80·κ·s_D/D)² for κ ∈ {1, 1.5, 2, 3}.
  - **Planning distance D:** 2.0 U for utility superiority. For accuracy non-inferiority with margin m = 5 points, D = Δ_A^plan + m, reported at Δ_A^plan ∈ {observed point estimate, 0, −2.5} points.
  - **Zero discordance:** "variance unresolved", with no n_req.
- Secondary:
  - tokens, active-parameter tokens, wall-clock and GPU-hours per attempt by arm;
  - terminal-category rates and judge-outcome rates, including each ungraded kind;
  - both hazards, writing duration and the yield curve;
  - validity among completions by completion bin (descriptive; only C-0120 predicts a decline);
  - forced-proof validity versus same-attempt continued validity, with eligible-attempt and eligible-problem counts;
  - the forcing bound point estimate (descriptive only);
  - judge reading-1 versus reading-2 agreement;
  - audit false-accept and false-reject rates with Clopper–Pearson intervals;
  - audit-corrected accuracy, uncorrected accuracy and the all-wrong / all-right bounds per grid policy;
  - live-cancel overrun.

```predictions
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
```

## Decision rule (outcome → next action)
| Outcome | Interpretation | Claim status change | Next stage |
|---|---|---|---|
| Test 1, 2, 3 or 4 fails | Accounting, replay, context or structural code faulty; infeasible as designed | none | D: repair the named component and rerun PREP |
| Test 5 fails (grader rejects strict controls or accepts broken counterparts) | Grader unfit; no generation was spent | none | D: grader repair, or a different offline grading instrument |
| Test 5 unresolved (n_c < 6) | Strict controls unavailable; grader uncertified, not failed | none | Generation proceeds; A, then P/D to find a certified control source before the main screen |
| Test 6 fails, error rate above 2%, or ungraded rate above 5% | Replay contract, serving or judge capacity unreliable; infeasible as designed | none | D: repair and rerun |
| All tests pass | Instrument executable; planning report available | none | A, then P/D: write the main-screen prereg from the planning report, with cross-fitted selection, a selection-aware audit design and a sparse-event-valid forcing procedure |
| All pass, but every primary contrast needs n_req above 600 problems at κ = 1.5 | The main screen as conceived is likely underpowered | none | P: redesign (fewer contrasts, or a larger paired effect per problem) before any main run |

## Budget
- Max GPU-hours: 1.5, enforced by the entry point from the running total in jobs.jsonl. If it is reached, the run stops and reports infeasible as budgeted.
- Planning figures (speculation): generation about 0.8, forks about 0.05, judge readings of about 300 proofs about 0.3, controls about 0.05.
- Claude's certification, edits and audit reading are labour, not GPU-hours.
- Max wall-clock: 6 h on gpu-server (any of GPUs 0–7). Tests 1–4, replay and statistics run on CPU. GPU memory and temporary files are cleaned on exit by the job wrapper.
- Entry point: `host/proof/pscreen.py`, written by Claude and run through `python -m rloop job`.

## Pseudocode
```
config:   write config.json (models+hashes, max_model_len, prompts+hashes, seeds, channels, completion, categories, judge outcomes, replay grid, audit) -> sha256
cpu:      tests 1-3 (accounting, planted, closed form); test 4 (context, force_fork structure, parser); stop on failure
manifest: 10 problems (seed 20261203); Claude certifies strict controls from the ordered 30-candidate pool (seed 20261204) and writes counterparts -> freeze sha256
g0:       judge controls and counterparts; strict re-read of counterparts; stop if unfit; mark uncertified if n_c < 6
gen:      per problem: 120b-high x6, 120b-medium x3, 20b-high x3 @48k, raw harmony with token IDs and top-5 logprobs
fork:     force_fork for 120b-high attempts still thinking at 16k -> exact-prefix close, final <= 6k
cancel:   10 live streaming cancels at 8k -> overrun
replay:   test 6 recount; exact tuple replay of the frozen grid (incl. WHOLE-FIRST, THINK-FIRST) -> acc, tokens, active-param tokens, U (replay and deployed)
judge:    reading 1 and 2 on every completed natural and forced proof; log outcome category
audit:    ungraded at rho=1; Poisson rho 0.6/0.3 otherwise; blind Claude re-read; normalized HT per frozen policy; bounds; problem bootstrap
report:   hazards (a)(b), writing duration, yield curve, categories, forcing readout and bound, planning table with kappa sensitivity -> results/proof/pscreen_prep/; cleanup gpu-server
```
~~~

~~~brief
**What changed.** Nothing new was measured, but the proof thread's preparation run was redesigned to remove a hidden length bias in its own measuring tools, which the reviewing model found and I confirmed in the code.

**Question.** For gpt-oss-120b writing hard competition proofs with nothing checking the answer, can we reliably measure policies such as "restart at a token cutoff" against one long attempt, fixed cutoffs, lower reasoning effort, a small-model-first cascade and first-to-finish selection?

**Result.** The preparation run now fixes the server context at 65,536 tokens, because the default of 40,960 was below the 48,000-token generation cap. It checks every prompt against that limit. A proof the grader could not process is recorded as ungraded and re-read by hand, never counted as wrong. Grader test proofs are certified against the strict grading standard before the grader sees them. A "first to finish thinking" policy is added, since an earlier paper already does that selection for final answers. Everything stays a planning measurement of at most 1.5 GPU-hours.

**Why we think so.** Reasoning only, plus a check of the repository code for the context, parsing and forcing-helper problems. No proof from our own generator has been graded.

**What would prove it wrong.** Failed bookkeeping, context or replay tests, a grader that accepts broken proofs or rejects certified good ones, more than 2% failed requests, or more than 5% ungraded proofs. Each would mean the run is infeasible as designed, not that the methods fail.

**Disagreements.** None open. All five reviewer points were accepted, with two small additions of my own.

**Next.** Queue the preparation run (at most 1.5 GPU-hours), analyze it, then design the main run, probably 12–30 GPU-hours.
~~~

~~~research-md
# Efficient mathematics without answer-time checks — research overview
## Problem
The project looks for methods that keep or raise accuracy on mathematical computation and proofs while cutting cost. It has three parts:
- Part A: inference-time answering.
- Part B: training by reinforcement learning.
- Part P: hard natural-language proofs.

In the standard setting nothing checks an answer at answer time. There is no external verifier, no self-built test and no model judging candidates. Accuracy is measured offline. Results are reported as accuracy, fully charged tokens and active-parameter tokens, with the secondary utility U = 100·accuracy − 0.5·thousands of tokens, always next to measured baselines.

## What is established
- C-0042 (stored hindsight opportunity), from the audited experiment E-0035: sizeable hindsight headroom over fixed baselines on Euler, word problems and MathConstruct. This is an opportunity, not a policy.
- C-0054 (the shorter attempt tends to be correct), from the audited E-0040: on MathConstruct, the shorter of two disagreeing gpt-oss-120b attempts was correct 66.1% of the time, against 50% chance.
- C-0058 (token-gated keep-the-shorter selection), from the audited E-0047: it met its efficiency criterion on MathConstruct and falls back to one attempt on Euler and word problems.
- C-0031, from the audited E-0026: on corrected word-problem grading, hint prompting showed no utility advantage over agreement sampling.
- C-0002: the stored Lean baseline solved 17 of 120 G1 statements and 0 of 116 G2 statements.
- Verified papers:
  - shorter thinking chains, including taking the first chain to finish, are preferred for final-answer math (arXiv:2505.17813);
  - budget forcing cuts or extends reasoning at test time (arXiv:2501.19393);
  - the Open Proof Corpus provides over 5,000 human-evaluated model proofs, graded under a competition-scoring rubric that allows limited errors (arXiv:2506.21621).

## Current hypotheses
**Part A (thread T05, C-0100: restart policies on the inference-time frontier).** An unaudited fresh run, E-0100, put the existing restart rule about 1.8 points above the line between one attempt and two-sample agreement. Its baseline panel is incomplete and failed-run costs were not charged. Live ideas, all reasoning only:
- C-0144: late Euler answers are less precise than restarts.
- C-0145: most failures are early stops.
- C-0146: a cross-fitted cutoff restart with a fixed fallback.

**Part B (thread T06, C-0101: label-free training of Qwen3-4B on MathConstruct).** The fresh untrained screen E-0102 is running. Reward hypotheses C-0124 to C-0129 are reasoning only.

**Part P (thread T07, C-0102: no-check proof generation).** The lead candidate is C-0138: restart at a token cutoff chosen on half the problems, submitting the first finished proof. This is a development-selected, fixed-cutoff, submit-first-completed policy judged on full-proof validity. Rivals and readouts:
- C-0140: lower reasoning effort is just as good.
- C-0141: a gpt-oss-20b-first cascade.
- C-0139: forcing the proof at a 16,000-token thinking cap.
- C-0107 and C-0142: long thinking wastes tokens, and where the valid-proof yield peaks.
- C-0120: late-finishing proofs are less valid. This is the only hypothesis that predicts validity falling with completion time.
- C-0104: censoring only. It can produce a cutoff-dependent yield without any validity change.

All are reasoning only. No proof from our own generator has been graded. The next step is the preparation ticket PSCREEN-PREP v3. It fixes the server context and every configuration, certifies grader controls under the strict rubric, runs bookkeeping, replay and structural tests, and runs a 10-problem dry run with a small forcing test. It reports planning numbers rather than a power verdict.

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
- **Part P.** We don't know yet whether the strict offline judge separates good from broken proofs, how often gpt-oss-120b finishes a proof within 48,000 tokens, whether the judge can process long proofs, or how variable policy differences are across problems. The cheapest way to find out is the preparation run, at most 1.5 GPU-hours.
- **Part A.** The next step is one fresh, fully logged Euler and MathConstruct bank of about 10–14 GPU-hours.
- **Part B.** Proceeds from E-0102.

Infeasible, falsified and imprecise outcomes are kept apart throughout.
~~~

```threads
threads:
  - problem: C-0102
    key_hypothesis: C-0107
    key_solution: C-0138
    why: "Restarting at a token cutoff is the cheapest real no-check proof policy, and whether long thinking is wasted decides if any cutoff policy can win; nothing can be tested until the preparation run shows the measuring instrument is sound."
```

## Vote

- The only action that moves Part P is queueing and running the preparation ticket. The remaining objections are repaired, and none was a falsification.
- If it is queued, A (analyze) is the right next stage. If the gate rejects it, the thread returns to D.
- Seven design rounds have passed with no measurement in this thread, so I keep the non-blocking escalation.
- Priority stays high because the ticket cheaply decides whether the whole proof-policy line is measurable.

```vote
next: A
focus: [C-0138, C-0107, C-0139, C-0140, C-0141, C-0142]
reason: "Run the redesigned preparation ticket (fixed 65k server context, certified grader controls, ungraded proofs kept apart from wrong ones, 10-problem dry run with a small forcing test, at most 1.5 GPU-hours) and analyze its planning numbers before designing the main proof-policy screen."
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
escalate_reason: "The proof thread has gone seven design iterations without queuing any experiment. The latest review found real measurement flaws, such as a server context below the generation cap, so the repairs are warranted. If the gate still rejects a 1.5 GPU-hour preparation run, the PI should check whether the admission bar is higher than the pilot tier intends."
```