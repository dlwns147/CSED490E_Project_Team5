# T05 · Stage P (iteration 77), final version: conditional truncation replay with a full transport inventory

## Summary

The draft proposed replaying every cutoff policy by truncating logs of the unmodified solver `tir_submit.py`, which is the Python runner for Euler and MathConstruct attempts. The reviewer accepted the removal of the chunked runner. They found three problems with the replacement instrument: it claimed more than a mock can establish, it logged above the client's retry layer, and its logs omitted the tool and submission state needed for replay.

I accept all three. The final ticket is still a pilot-tier instrument check with a 1 GPU-hour cap and no efficacy claim.

The replay claim (C-0160) is now conditional on stated assumptions. A mock test validates only the transition code. Every replay is classed as reconstructable or unresolved, and unresolved weight is carried as an identification interval. Logging moves beneath the client retry layer and also captures tool and submission events. The reasoning rests on source code; nothing has been run yet.

## Response to the review

| Issue | Decision | What changes |
|---|---|---|
| C-0160 asserts real-server equivalence that the mock only assumes; a lost response across a cutoff leaves the shorter policy's outcome unidentified | accept | C-0160 is rewritten as a conditional statement. Mock correctness and real-server equivalence are separated. Each replay is classed reconstructable or unresolved. Unresolved weight enters ΔA ∈ [d_known − m, d_known + m]. A lost-crossing-response fixture must yield "unresolved". Direct capped evaluation is required before any efficacy conclusion if the bounds cannot decide the contrast. |
| The wrapper on `completions.create` sits above the OpenAI client's automatic retries, so transport attempts and their usage are hidden | accept | Each HTTP attempt is logged beneath the retry layer. The client version and effective `max_retries` are frozen and recorded. Usage bounds apply per transport attempt. Transport retries are kept distinct from the solver's whole-attempt retry. A fail-then-succeed fixture is added. All attempts are charged. |
| Completion logs lack tool outputs, submission records and attempt state; `main()` deletes or truncates them | accept | The passive logger also persists prompt token IDs, tool inputs and solver-visible outputs, submission records, session restarts, and return or exception events, all before cleanup and truncation. Replay uses recorded tool events and never re-executes code. Fixtures are added for terminal submission with no further request and for an exception after tool execution. |

I make one addition beyond the reviewer's counter-proposals. Resolved replays and unresolved replays are reported as separate counts, so a reader can see how much of the bank rests on the assumptions. I also treat any request whose generated length is unknown as unresolved for every cutoff it could straddle.

## Analysis

### 1. Conditional replay lemma (C-0160)

**What the code establishes.** Request k of `solve()` sends the current ids with seed `s + calls` and `max_tokens = room_k`. The cap enters only through `room_k = min(cap − used_k, ctx − len(ids_k) − 8)`. This is a fact about how requests are built. It is not a fact about the whole server, tool and failure process. [OBS:~/SJ/POSTECH/nlp/poc/tir_submit.py] [INFER]

**Lemma, stated conditionally.** Suppose all four assumptions hold:
- **A1, cap-invariant transitions.** Before the two policies diverge, the model's sampling and the tool-execution transitions do not depend on the cap.
- **A2, observed events.** Every event the transition needs is in the log: requests, generated tokens, tool inputs and outputs, submissions, restarts and exceptions.
- **A3, matching semantics.** Terminal-token handling and usage accounting agree between the capped and the long-cap run.
- **A4, prefix consistency.** A response generated under a smaller `max_tokens` is a prefix of the same-seed longer response.

Then the cap-τ run equals the truncation of the 38k-cap run. It reproduces requests 1…k*−1, where k* is the first request with `used + |g| > τ`, or the first loop top with `τ − used < 16`. At k* it returns the first `τ − used` tokens with `finish = "length"`. [INFER]

**Mock versus real server.**
- The mock generates a fixed sequence from (prompt ids, seed) and truncates it, so it assumes A4 by construction. Passing it means "the transition implementation is correct under A1–A4". It does not mean "the real server satisfies A4".
- Same-seed determinism does not imply prefix consistency, and vLLM does not promise reproducibility by default. [OBS:draft.md] [INFER]
- Real-server agreement is therefore measured descriptively and never promoted to equivalence.

**Reconstructable versus unresolved.** Each (attempt, τ) pair is classed as one of:
- **Reconstructable.** All needed events are logged and the shorter policy's trajectory is determined by them.
- **Unresolved.** A response was lost after the server may have generated past τ. The shorter run's answer and retry behaviour are then unidentified, and bounding usage does not recover an answer.

Unresolved pairs are never silently dropped and never given the retry's output. For a policy contrast, let m be the evaluation weight of unresolved outcomes and d_known the weighted accuracy difference from resolved outcomes. Then ΔA ∈ [d_known − m, d_known + m]. Cost bounds are propagated separately into utility. If these bounds cannot decide a contrast, a direct capped run is required before any efficacy conclusion. [INFER]

**Exception retries.** `main()` reruns `solve()` once after an exception.
- An exception that logs a completed response before τ and a failure after τ is reconstructable, by try index.
- An exception whose lost request could have crossed τ is unresolved.

**Exact-cutoff edge.** Whether the server reports `stop` or `length` for a stop or call token at exactly `max_tokens` is measured by the I6 probe. Both conventions are carried as fixtures if it is not measurable.

### 2. Target C-0117 (baseline mixtures explain apparent frontier gain)

The comparator stays: the best accuracy of any randomized mixture of panel arms, capped single attempts at every cutoff in {8, 12, 16, 24, 38}k, and abstention, at no higher expected charged tokens. Its capped-arm coordinates now depend on C-0160. They are reconstructable only where the replay is resolved, so frontier inference is deferred until the replay limitations are bounded. C-0117 stays `hypothesized`. The bootstrap procedure, with its coverage simulation including tied arms, is frozen at full-bank design review. [INFER]

### 3. Targets C-0113 and C-0114 (within-problem hazard; pooled decline)

The reviewer raised no new objection, so these stay as drafted.
- **C-0113.** The problem-stratified slope is read as a descriptive within-problem association. It cannot separate deterioration during an attempt from fixed fast and slow attempt types.
- **C-0114.** The negative slope and practical equivalence within ±0.20 log-odds per 8,000 tokens are reported separately and read as "compatible with composition".
- **Logging.** The enlarged event log supplies their risk sets, so these two claims need no extra generation.
- **Estimators.** Estimator validation is deferred to full-bank design review.

### 4. Other focus claims

- **C-0144 (late submissions less precise than restarts) and C-0145 (early stops make cutoffs irrelevant).** These are decided by per-cutoff reach probabilities and paired contrasts in the full bank. Stage 0 gives only a descriptive termination-cause preview.
- **C-0146 (cross-fitted cutoff restart).** The method is unchanged. Its comparators are replays of the unmodified runner where resolved, and direct capped runs where not.
- **C-0118 (evaluation artifacts).** The audit design is unchanged. The per-transport-attempt usage ledger supplies its accounting term.
- **C-0152 and C-0153.** These stay descriptive.

### 5. Closest prior work

- **short-m@k.** It runs k chains in parallel, stops when the first m finish, and votes among them. It remains a panel arm. [FACT:arXiv:2505.17813]
- **Online DeepConf.** It stops traces whose windowed confidence is low, with a threshold set from warm-up traces. It remains a panel arm, as a six-trace adaptation. [FACT:arXiv:2508.15260]
- **What neither paper shows.** Neither establishes the replay equivalence. Replaying several cutoffs from one long trajectory is bookkeeping, not a contribution; the claim is the matched-cost comparison in C-0146. [INFER]

## Open questions

- **Does the transition code replay correctly under A1–A4?** We don't know yet. The mock differential test answers it on CPU in minutes.
- **Does the real server satisfy prefix consistency (A4)?** Unknown. Stage 0 reports a descriptive prefix-agreement rate on 15 problems. If the rate is low, direct capped runs are needed for the arms affected.
- **How much attempt weight is unresolved?** Unknown. Stage 0 reports the count at n = 15, and the full bank measures it.
- **What is the effective client retry setting, and how often do transport retries occur?** Unknown. Stage 0 records it.
- **What does the server report at exactly `max_tokens`?** Unknown. The I6 probe measures it.
- **How often do first attempts reach each cutoff?** Unknown. A zero-GPU tabulation of the stored E-0100 rows (fresh Euler run, seeds 21–26) still awaits a PI decision and is not assumed.

## Ranked shortlist

1. **Stage-0 instrument check (≤ 1 GPU-hour).** It is the only blocker, and the revision removes all three of the reviewer's objections without raising its budget.
2. **Full-bank design review.** It freezes the estimators, coverage simulations, DeepConf-6 rules, audit strata and the resolved/unresolved reporting.
3. **C-0146 against identical-fallback RESTART and the frontier (C-0117).** This is the efficacy question, decided only in the full bank.
4. **Hazard diagnostics (C-0113, C-0114, C-0152, C-0153).** They cost nothing extra and are descriptive.

## Knowledge updates

```claims-jsonl
{"op":"add","id":"C-0160","kind":"hypothesis","title":"Conditional replay of capped runs from long logs","statement":"For the unmodified submit runner tir_submit.solve with gpt-oss-120b, if generation and tool transitions before policy divergence do not depend on the token cap, every needed event (requests, generated tokens, tool inputs and outputs, submissions, restarts, exceptions) is logged, terminal-token and usage semantics match, and a response generated under a smaller max_tokens is a prefix of the same-seed longer response, then a run at any cap below 38,000 tokens equals the truncation of the same-seed 38,000-token run; attempts whose lost responses may span a cutoff are unresolved, not reconstructed.","status":"hypothesized","evidence":[{"type":"code","ref":"~/SJ/POSTECH/nlp/poc/tir_submit.py"}],"parents":["C-0100","C-0146"],"predictions":["On a request-aware deterministic mock server that satisfies the prefix assumption, truncation replay of 38,000-token runs equals direct runs of the unmodified solve at caps of 8,000, 12,000, 16,000, 24,000 and 38,000 tokens in answer, submitted flag, finish reason, generated tokens, calls and unsubmitted-message count on 100 percent of reconstructable fixtures, and a fixture with a lost response spanning a cutoff is classed unresolved."],"falsified_by":"Any full-state mismatch between truncation replay and a direct capped run on a reconstructable mock fixture, or a lost-crossing-response fixture classed as reconstructable, refutes the replay implementation; the mock cannot test real-server prefix consistency, which is reported only as a descriptive agreement rate on the real server because batched inference is not bitwise reproducible.","source":"A"}
{"op":"update","id":"C-0146","notes":"Iteration 77: comparators and cutoff variants are computed by truncating fully logged 38,000-token attempts of the unmodified runner where replay is reconstructable (C-0160); unresolved attempts carry accuracy and cost bounds and need direct capped runs before any efficacy conclusion if the bounds cannot decide the contrast. Exception retries are replayed by try index."}
{"op":"update","id":"C-0117","notes":"Iteration 77: capped single attempts at each cutoff come from conditional truncation replay (C-0160), so frontier inference waits until unresolved replay weight is bounded; the bootstrap frontier procedure and its coverage simulation, including tied arms, are frozen at full-bank design review before efficacy admission."}
{"op":"update","id":"C-0113","notes":"Iteration 77: risk sets per 2,000-token bin come from the request-level logs of the 38,000-token bank, including tool and submission events; the stratified cause-specific estimator is validated at full-bank design review; the narrow descriptive reading is unchanged."}
{"op":"update","id":"C-0114","notes":"Iteration 77: the slope sign and practical negligibility within plus or minus 0.20 log-odds per 8,000 tokens are reported separately because both can hold at once; the result is read as compatible with composition, not as identification of problem heterogeneity."}
```

```refs-jsonl
{"id":"arXiv:2505.17813","title":"Don't Overthink it. Preferring Shorter Thinking Chains for Improved LLM Reasoning"}
{"id":"arXiv:2508.15260","title":"Deep Think with Confidence"}
```

```concept
flowchart LR
  P[15 dry-run problems] --> S[unmodified solve, cap 38k]
  W["transport-level logger (changed): each HTTP attempt, ids, tool and submission events"] --> S
  S --> L[event log]
  L --> C{"reconstructable?"}
  C -->|yes| T["truncate(log, tau) (changed)"]
  C -->|no| U[unresolved: bounds]
  M[prefix-consistent mock] --> D[unmodified solve at cap tau]
  T --> K[full-state equality + accounting checks]
  D --> K
```

~~~prereg
# Preregistration — T05 Stage 0 (rev. 77b): conditional truncation replay of the unmodified submit runner (dry run)

- Type: diagnostic (pilot tier; Part A; standard no-check setting; instrument validation only. Success means "transition implementation validated under stated assumptions and ready for full-bank design review", not "real-server equivalence established" and not admission)
- Target claims: C-0160 (conditional replay); instrument for C-0146, C-0117, C-0118, C-0113, C-0114. No claim status can change.
- Question: does a truncation replay implementation reproduce direct capped runs of the unmodified `tir_submit.solve` on a prefix-consistent mock; does it class lost-crossing responses as unresolved; is every transport attempt inventoried with its usage known or bounded; are tool and submission events persisted; and what do logprobs, detokenization and the exact-cutoff behaviour look like on the real gpt-oss-120b server?
- Execution: Claude implements and runs. Codex reviews the artifacts and never measures.

## Hypotheses under test & predictions
| Hypothesis | Predicted outcome if true | Predicted outcome if false |
|---|---|---|
| I1 (C-0160, mock only): replay equals a direct capped run on reconstructable fixtures | 100% full-state equality (answer, submitted flag, finish reason, used tokens, calls, unsubmitted-message count, charged requests) at every τ ∈ {8, 12, 16, 24, 38}k | any mismatch |
| I1b: lost-crossing response | the fixture is classed unresolved, keeps its evaluation weight, and yields ΔA ∈ [d_known − m, d_known + m] with separate cost bounds | classed reconstructable, dropped, or given the retry's output |
| I2: transport inventory | every HTTP attempt, including client-library retries, is logged beneath the retry layer with attempt identity, request body, response or exception, and server request id when available; client version and effective max_retries are recorded; 0 missing | a transport attempt absent from the log |
| I2b: usage | each transport attempt has usage known or bounded by [0, its max_tokens]; returned token-id counts match usage; transport retries are distinguished from whole-solver retries | any unbounded or mismatched attempt |
| I2c: event persistence | prompt ids, tool inputs and solver-visible outputs, submission records, session restarts, and return or exception events are written before cleanup and truncation; replay uses recorded tool events without re-executing code | any event needed for replay missing |
| I2d: text reconstruction | `/detokenize(token_ids)` equals the server `text` on 100% of logged responses, and on real cut-prefix pairs whose token prefixes agree | any mismatch |
| I3: logprobs | top-5 logprobs present for ≥ 99.9% of generated tokens | below 99.9%, so DeepConf-6 is infeasible in the full bank |
| I4: policy arithmetic | fixtures pass for CAP-ONE(τ), termination-triggered RESTART with fallback, C-0146's restart at τ with its fallback order | any fixture fails |
| I5: cost | projected full-bank cost ≤ 14 GPU-hours from measured throughput, including measured transport retries | > 14 GPU-hours |
| I6: exact cutoff | the server's finish reason for a stop or call token at exactly max_tokens is measured | not measurable; both conventions carried as sensitivity fixtures |
| I7 (real server, descriptive): prefix agreement | the rate at which direct 8k responses equal the 38k prefix is reported; no equivalence is asserted | not applicable (always reported) |

No effect is estimated, so no MDE applies (rule 11 concerns effect estimates). The full bank computes MDEs from its own calibration slice. Hazard, frontier and bootstrap estimators, their coverage simulations, and the DeepConf-6 rules are frozen at full-bank design review.

```predictions
setting: no_check
tier: pilot
kind: instrument_validation
model: gpt-oss-120b (reasoning medium, S0 prompt, unmodified tir_submit.solve)
real_dry_run: {euler: 10, mathconstruct: 5, seeds: [141, 142, 143], cap_k: 38, direct_cap_8k_seed: 141}
I1_state_equality_rate_reconstructable: 1.0
I1b_lost_crossing_classed_unresolved: true
I2_missing_transport_attempts: 0
I2b_unbounded_usage_attempts: 0
I2c_missing_replay_events: 0
I2d_detokenize_match_rate: 1.0
I3_logprob_coverage_min: 0.999
I4_fixtures_pass: all
I5_projected_full_bank_gpu_h_max: 14
claim_promotion: none
```

## Design
- **Manipulated variable:** how a cap-τ run is obtained, either by truncation replay of a 38k-cap log or by a direct run of the unmodified `solve()` with `T.CAP = τ`.
- **Controlled variables:**
  - `solve()` and `main()` are unchanged (commit hash frozen).
  - The openai client version and effective `max_retries` are frozen and recorded. Retry behaviour is preserved, not disabled.
  - The only instrumentation is a passive logger beneath the client retry layer (HTTP transport level), plus copies of tool inputs and outputs, submission records, restarts and return or exception events taken before cleanup and truncation. It adds `logprobs=5`, which does not change sampling.
  - S0 prompt; T = 1.0 and top-p 0.95; 3 reminder messages; 200-call limit; 64k context; grader and normalizer; seed schedule `seed·1000 + crc32(id) % 997` per attempt and `+ calls` per request.
- **Replay rule:** truncation per Analysis §1, with the room < 16 loop-top rule, the I6 exact-cutoff convention, replay of recorded tool events, retry-by-try-index, and the unresolved class.
- **Strongest simple baseline:** the direct run of the unmodified `solve()` at cap τ. On the mock it is the exact oracle. On the real server the comparison is descriptive, because batched vLLM is not bitwise reproducible.
- **Model / data:** 10 Euler problems (the first 10 in SHA-256 order of `T05-77|<id>`) and 5 MathConstruct source problems. Seeds 141–143 are checked to be unused in `results/` and are not bank seeds.
- **Seeds:** 3 real seeds; 3 mock RNG seeds for the synthetic fixtures.
- **Known-answer / sanity tests (deterministic):**
  - **KA1 (I1, mock).** A prefix-consistent mock maps (prompt ids, seed) to a fixed token sequence, cut to max_tokens. It covers 100 synthetic attempts × 5 cutoffs, including:
    - a call token as the last token of a cut response;
    - more than 200 calls;
    - a stop or call token exactly at τ under both server conventions;
    - used ∈ [τ − 15, τ) at the loop top;
    - conflicting finish_reason and stop_reason;
    - unsubmitted final messages with more than 3 reminders;
    - a non-final rejected submission followed by a final one;
    - context exhaustion;
    - a terminal submission with no further model request;
    - an exception after tool execution;
    - an exception raised before τ and one after τ.
  - **KA1b (I1b).** A long response is lost after generating past the shorter cutoff, and the fixture must come out unresolved. A second fixture loses a response entirely before the cutoff and must come out reconstructable.
  - **KA2 (I4).** Hand-computed policy outcomes on 12 synthetic attempt pairs.
  - **KA3 (I2, I2b).** A transport failure followed by a successful retry keeps both attempts in the inventory with per-attempt bounds. A lost response gets [0, max_tokens] bounds that are carried into the cost projection and the descriptive U.
  - **KA4 (identification interval).** On a synthetic bank with known unresolved weight m, ΔA is reported as [d_known − m, d_known + m] and contains the planted truth.

## Metrics
- **Primary:** pass or fail of I1–I6, each reported separately with the failing cases listed. "Complete accounting" and "inventoried, some usage bounded" are reported as separate outcomes.
- **Secondary (descriptive only, no inference at n = 15):**
  - real-server prefix-agreement rate between direct 8k and the 38k prefix (I7);
  - counts of reconstructable versus unresolved attempt-cutoff pairs;
  - transport-retry frequency;
  - per-attempt accuracy, generated, prefill and tool tokens, and active-parameter tokens (5.1B × generated);
  - U = 100·acc − 0.5·ktok, with bounded tokens shown as an interval;
  - termination-cause table by 2,000-token bin;
  - preview of reach probability per cutoff pair and family;
  - throughput.

## Decision rule (outcome → next action)
| Outcome | Interpretation | Claim status change | Next stage |
|---|---|---|---|
| I1–I6 pass and the Codex pre-flight passes | Transition implementation validated under assumptions A1–A4; real-server equivalence still unestablished; ready for full-bank design review | none | A (record), then D: full bank with frozen estimators, with unresolved weight reported and direct capped arms for any contrast the bounds cannot decide |
| I1 fails | The replay implementation does not reproduce the runner as written (infeasible as designed) | none | D: locate the failing transition; if not fixable, run direct capped arms per cutoff |
| I1b fails | Unresolved cases would be mis-assigned | none | D: repair classification, rerun fixtures |
| I2, I2b or I2c fails | Inventory or replay state incomplete | none | D: repair the logger, rerun Stage 0 |
| I2d fails | Prefix text must come from server-side detokenization | none | D: switch replay to `/detokenize`, re-test |
| I7 prefix agreement low | The real server violates prefix consistency for the affected arms | none | full bank uses direct capped runs for those arms |
| I3 fails | DeepConf-6 infeasible | none | full bank without DeepConf-6, reported infeasible |
| I4 fails | Policy code wrong | none | fix it, rerun the fixtures only |
| I5 fails | Full bank too expensive | none | D: Euler only or 4 seeds, with the MDE recomputed |
| I6 not measurable | Edge behaviour unresolved | none | both conventions carried as a sensitivity row |

## Budget
- **Max GPU-hours:** 1.0. The real run is 15 problems × 3 seeds × ≤ 38k tokens plus 15 direct 8k attempts, under 1.9M generated tokens in the worst case. Mock tests run on CPU.
- **Max wall-clock:** 2 hours.
- **On reaching either ceiling:** stop, save artifacts, release GPUs, and remove sandboxes and temporary files on gpu-server.

## Pseudocode
```text
freeze: solve()/main() commit hash, openai client version and max_retries, transport logger
        (per HTTP attempt: attempt id, try, seed, max_tokens, prompt ids, body, response or exception,
         server request id, usage, top-5 logprobs), event persister (tool in/out, submissions,
         restarts, return/exception) hooked before cleanup/truncation, truncate+classify rule,
        policy fixtures, problem order sha256('T05-77|id'), seeds 141-143 (check unused)
CPU: KA1 mock differential, KA1b lost-crossing -> unresolved, KA2 policy fixtures,
     KA3 transport failure+retry and lost-response bounds, KA4 identification interval
GPU: start gpt-oss-120b; I6 probe; I3 logprob check
for p in 10 Euler + 5 MathConstruct: for s in 141..143: solve at CAP=38k through the loggers
for p in same: solve at CAP=8k, seed 141, through the loggers
I2/I2b/I2c/I2d checks; I7 prefix agreement; reconstructable vs unresolved counts
descriptive: termination table, reach preview, throughput -> I5 projection
write artifacts; release GPUs; clean temporary files; hand to Codex pre-flight
```
~~~

```response
- issue: "C-0160 asserts real-server equivalence that the prefix-consistent mock only assumes, and a lost response spanning a cutoff leaves the shorter policy's outcome unidentified"
  decision: accept
  reason: "Same-seed determinism does not imply prefix consistency, and a lost response cannot be recovered from usage bounds; C-0160 is now conditional, mock and real server are separated, unresolved attempts keep their weight and enter a worst-case interval, and direct capped runs are required when the interval cannot decide a contrast."
- issue: "The completions.create wrapper sits above the client library's automatic retries, so failed transport attempts and their usage are hidden and the per-call max_tokens bound understates total usage"
  decision: accept
  reason: "The client constructor sets no max_retries, so one outer call can hide several HTTP attempts; logging moves beneath the retry layer, the client version and effective retry setting are frozen, bounds apply per transport attempt, and a fail-then-succeed fixture is added."
- issue: "Completion-request logs omit tool outputs, submission records and attempt state that the solver deletes or truncates, so terminal answers cannot be reconstructed"
  decision: accept
  reason: "The terminal answer depends on tool outputs and submission records removed by cleanup in solve() and main(); the logger now persists them before cleanup, replay uses recorded tool events, and fixtures cover a terminal submission with no further request and an exception after tool execution."
```

~~~brief
**What changed.** The restart experiment's instrument check now says only what it can show: replay code is tested on a fake server, and the real server's behaviour is measured separately and never assumed.

**Question.** Can logs from the existing solver, cut at a smaller token cap, reproduce what the solver would have done at that cap, with every request and its cost recorded?

**Result.**
- A run at a smaller cap is the same run cut short, but only if the model's output at a smaller limit is a prefix of its longer output. A fake server assumes this, so it tests only our replay code.
- Attempts whose lost response may have crossed the cutoff are labelled unresolved. They keep their weight, and accuracy differences get a worst-case interval. Where that interval cannot decide a comparison, the cap is run directly.
- Logging now sits below the client's automatic retries and also saves tool outputs and submissions before the solver deletes them.

**Why we think so.** Reasoning from the solver's source code and the reviewer's reading of the client library. The check itself has not been run, and the real server's prefix behaviour is unknown.

**What would prove it wrong.** A mismatch between a cut log and a direct capped run on the fake server, a lost-response case labelled as reconstructable, or a request missing from the inventory.

**Disagreements.** None open; all three review objections were accepted. The reviewer has not yet seen this revision.

**Next.** Run the instrument check: 15 problems, at most 1 GPU-hour. Then design review of the full experiment (about 12 GPU-hours).
~~~

~~~research-md
# Efficient mathematics without answer-time checks — research overview
## Problem
The project looks for methods that keep or raise accuracy on mathematical computation and proofs while lowering cost. There are three parts:
- Part A: inference-time answering.
- Part B: reinforcement-learning training.
- Part P: hard natural-language proofs.

In the standard setting nothing checks an answer at answer time: no external verifier, no self-written test and no model judging. Accuracy is measured offline. Results are reported as accuracy, fully charged tokens, active-parameter tokens and the secondary utility U = 100·accuracy − 0.5·thousands of tokens, always next to measured baselines.
## What is established
- **C-0042 (stored hindsight opportunity).** The audited experiment E-0035 shows sizeable hindsight headroom over fixed baselines on Euler, word problems and MathConstruct. It is an opportunity, not a policy that can be implemented.
- **C-0054 (the shorter attempt tends to be correct).** In the audited E-0040 on MathConstruct, the shorter of two disagreeing gpt-oss-120b attempts was correct 66.1% of the time, against 50% by chance.
- **C-0058 (token-gated keep-the-shorter selection).** It met its efficiency criterion on MathConstruct (audited E-0047). It falls back to a single attempt on Euler and word problems.
- **C-0031.** On corrected word-problem grading, hint prompting showed no utility advantage over agreement sampling (audited E-0026).
- **C-0002.** The stored Lean baseline proved 17 of 120 G1 statements and 0 of 116 G2 statements.
- **Verified papers:**
  - preferring shorter thinking chains (short-m@k: stop once the first m of k parallel chains finish, then vote);
  - Deep Think with Confidence (stop traces whose windowed confidence falls below a warm-up threshold).
## Current hypotheses
**Part A (thread T05, C-0100: restart policies on the accuracy–cost frontier).** The unaudited fresh run E-0100 (C-0143) recorded:
- one attempt: 50.7% for 10.5 thousand tokens;
- the existing restart rule: 53.3% for 14.3 thousand;
- ASC-2 (stop when two answers agree, otherwise buy a third): 54.1% for 27.1 thousand.

Failed-run costs were not charged and the baseline panel was incomplete.

The new instrument idea (C-0160, reasoning only) is conditional. If transitions do not depend on the token cap, every needed event is logged, and shorter-limit outputs are prefixes of longer ones, then fully logged 38,000-token attempts let every cutoff policy be replayed on the same sampled trajectories. Attempts with a lost response that may span a cutoff are labelled unresolved and carried as accuracy and cost bounds, with direct capped runs where the bounds cannot decide. The instrument check tests the replay code on a fake server, logs every HTTP attempt beneath the client's retries, and saves tool and submission events. It does not establish that the real server behaves this way.

Live hypotheses, all reasoning only:
- C-0144: late Euler answers are less accurate than restarting;
- C-0145: failed attempts stop early, so the cutoff hardly matters;
- C-0113 and C-0114: a decline in the submission rate within problems, versus pooling problems of different difficulty;
- C-0152 and C-0153: descriptive diagnostics (submission chance per tool call; the solver's reminder messages);
- C-0117 and C-0118: mixtures of baselines at matched cost, or grading and accounting errors, explain any gain.

The method candidate is C-0146: restart at a cutoff chosen by cross-fitting across problem folds, with a fixed answer fallback. It is compared with:
- single attempts stopped at the same cutoff;
- the existing restart rule with the same fallback;
- Progressive-Hint Prompting;
- short-1@2;
- a six-trace DeepConf adaptation;
- ASC-2;
- a provenance-gated second attempt.

Efficacy requires a calibrated one-point non-inferiority bound on accuracy together with token savings. Otherwise accuracy stays descriptive.

**Part B (thread T06, C-0101: label-free training of Qwen3-4B on MathConstruct).** The fresh untrained screen E-0102 is running. Hypotheses C-0124 to C-0129 (reasoning only) cover finish-only and shortness rewards, early forced answering, a frozen-policy null, shuffled-reward controls and continuation of capped attempts.

**Part P (thread T07, C-0102: proof generation without checks).** The lead candidate is C-0138, a restart at a cutoff chosen on half the problems. Its rivals are C-0140 (lower reasoning effort is as good) and C-0141 (a gpt-oss-20b-first cascade). No proof from our own generator has been graded yet.
## Tried and dropped
The graveyard holds:
- Euler reduction menus and longer runtimes;
- operator or witness interventions and constraint compilation on MathConstruct;
- unidentifiable zero-inflated failure models;
- hint-adoption mixtures and provenance-gated hints;
- proof-refutation gates, donor-lemma recombination, single-hole repair and numerical-root hints;
- the infeasible Lean resource ladder.

Part A also dropped exact-prefix branching, further stored-row recomputation and the chunked solver. C-0132 (restart beats continuing over a fixed window) is parked. The stored-row threads T01, T02 and T04 were stopped for missing metadata.
## Open questions and next step
- **Part A.** We don't know yet whether the replay code reproduces direct capped runs, whether the real server's shorter-limit outputs are prefixes of longer ones, how much attempt weight is unresolved, or what the server reports when a stop token lands exactly at the limit. Next: the instrument check (15 problems, at most 1 GPU-hour). Passing it means the replay code is validated under stated assumptions and the design of the full bank (about 12 GPU-hours) can be reviewed, not automatic admission. Estimators and DeepConf rules are frozen at that review.
- **Parts B and P** continue in their own threads on fresh generation.

Infeasible, falsified and imprecise outcomes are kept apart throughout.
~~~

```threads
threads:
  - problem: C-0100
    key_hypothesis: C-0145
    key_solution: C-0146
    why: "Whether failed first attempts stop early (C-0145) decides if any cutoff restart (C-0146) can matter; the 1 GPU-hour instrument check shows whether cut logs can answer that on paired trajectories."
```

## Vote

All three objections are accepted, so the instrument ticket stays within its 1 GPU-hour cap. Its identification gap is now an explicit interval rather than an assumption. Nothing else in this thread can proceed without this check, since the frontier and cutoff claims all depend on replay. Experiments are queued only after the gate passes, and A analyses the instrument check next.

```vote
next: A
focus: [C-0160, C-0146, C-0145, C-0144, C-0117, C-0118, C-0113, C-0114]
reason: "Analyse the 1 GPU-hour instrument check, which tests on a fake server whether cut logs of the unmodified Euler/MathConstruct solver reproduce runs at smaller token caps (C-0160, conditional), before designing the roughly 12 GPU-hour restart experiment for C-0146 (cross-fitted cutoff restart)."
est_cost_gpu_h: 1
unresolved_fatal: []
kill: []
park: []
kill_direction: false
exploration_exception: false
calibration_passed: null
split: []
priority: high
escalate: false
escalate_reason: ""
```

Sources:
- [Don't Overthink it. Preferring Shorter Thinking Chains for Improved LLM Reasoning (arXiv:2505.17813)](https://arxiv.org/abs/2505.17813)
- [Deep Think with Confidence (arXiv:2508.15260)](https://arxiv.org/abs/2508.15260)