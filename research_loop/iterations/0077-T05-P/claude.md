Both baseline papers are verified. I'm now writing the revised proposal: a smaller Stage-0 ticket that drops the chunked runner.

# T05 · Stage P (iteration 77): replay by truncating long-cap logs instead of building a chunked runner

## Summary

At iteration 72 the reviewer rejected the Stage-0 instrument ticket for four reasons:
- the chunked runner mixed up a request reaching its 2,000-token limit with the end of an attempt;
- the DeepConf-6 stopping rule contradicted its own fixtures;
- the estimator tests mixed exact checks with stochastic ones;
- lost requests could be "unresolved" while the text still called the accounting complete.

I accept all four. I also fix issue 1 at its root rather than patching it. Re-reading `poc/tir_submit.py` shows that each model request is seeded with `seed + calls` and asks for `max_tokens = room`. The cap enters only through `room`. So a run stopped at cap τ is, request for request, the same random process as the 38k-cap run up to the first request that would cross τ, which it cuts off with `finish = "length"`. [OBS:~/SJ/POSTECH/nlp/poc/tir_submit.py] [INFER]

This means every cutoff policy can be replayed by **truncating the logs of the unmodified runner**. No chunked runner is needed, and chunk-exhaustion events no longer exist. Stage 0 shrinks to five checks:
- a mocked differential test of truncation replay against direct capped runs of the unmodified `solve()`;
- request accounting with explicit bounds on lost usage;
- whether detokenized prefixes match the server text;
- logprob availability;
- an exact-cutoff probe.

DeepConf-6 fixtures and the estimator coverage simulation move to the full-bank design review, as the reviewer suggested. I am confident in the code facts and the truncation argument. How much any cutoff policy gains is still unknown, and Stage 0 does not estimate it.

## Response to the iteration-72 review

| Issue (severity) | Decision | What changes |
|---|---|---|
| The chunked runner confuses internal request exhaustion with terminal exhaustion, and the replay oracle conflates the chunked runner with the unmodified solver (major) | Accept, and remove the cause | No chunked runner. The unmodified `solve()` runs at the 38k cap behind a logging wrapper around `llm.client.completions.create`. The wrapper records per request: try index, seed, max_tokens, prompt length, token ids, text, raw finish and stop reasons, usage, and top-5 logprobs. Replay at τ is a pure function of these logs. The exact oracle is the **same unmodified `solve()` run directly at cap τ** against a request-aware deterministic mock. The mock returns a fixed token sequence for each (prompt ids, seed), cut to max_tokens. So the oracle and the replayed process are the same runner. |
| DeepConf-6 checks consensus only after warm-up yet expects agreeing warm-ups to stop at two; disagreement does not fix the weighted consensus (major) | Accept | DeepConf-6 leaves Stage 0. The full-bank design adopts the counter-proposal: consensus is checked right after both warm-ups and after every later trace; eligibility, vote weights, short-trace scores and missing-logprob handling are frozen; the continuation fixture uses equal weights. Stage 0 keeps only the logprob-availability check that DeepConf needs. |
| The estimator gate mixes exact recovery with stochastic estimation and is underspecified (major) | Accept the "defer" option | The hazard, frontier and bootstrap estimators, with their coverage simulations, are frozen and validated at full-bank design review, before any efficacy admission. Stage 0 has only deterministic tests. |
| Unresolved usage is called complete charging (minor) | Accept | Two outcomes are reported separately: "complete accounting" and "all requests inventoried, some usage bounded". A request that raised before returning gets the bounds [0, its max_tokens], and these bounds are carried into the cost projection and the descriptive U. |

## Analysis

### 1. Truncation lemma: the mathematical model behind replay

**Setup.** Fix a problem and an attempt seed s. Request k of `solve()` sends the current ids with seed `s + calls` and `max_tokens = room_k`, where `room_k = min(cap − used_k, ctx − len(ids_k) − 8)`. The server samples token t from p(· | ids, earlier tokens) with a generator seeded per request. The sampling rule does not use max_tokens. [OBS:~/SJ/POSTECH/nlp/poc/tir_submit.py] [INFER]

**Claim (C-0154).** Let R_k = (g_k, f_k) be the k-th response of the 38k-cap run. For every cap τ ≤ 38k, the cap-τ run has the same distribution as the following truncation of the 38k run, and on a deterministic server it is exactly that truncation:
- it reproduces requests 1…k* − 1 unchanged, where k* is the first request with `used_k + |g_k| > τ`, or the first loop top with `τ − used < 16`;
- at k* it returns the first `τ − used_k*` tokens of g_k* with `finish = "length"`, or ends at the loop top with `finish = "length"` and the previous text;
- the answer is the final-channel text of the (truncated) last response, else the last submission, by `tir_submit.py:143-146`. [INFER]

The context term of `room` is the same for all caps, so it cannot break the coupling. [INFER]

**Two edge cases.**
- **A stop or call token exactly at the last allowed position** (`|g_k| = τ − used_k`). Whether the server then reports `stop` or `length` is an empirical server fact. The probe I7 measures it, and replay copies whatever it finds.
- **Exception retries.** `main()` reruns `solve()` once if it raises. If the first try's exception came after τ was reached, the cap-τ run would never have seen it. Replay at τ then uses the first try's log up to τ and charges only the requests up to that point. If the exception came before τ, the cap-τ run would have hit it too, so replay uses the retry and charges both tries. The wrapper logs the try index so this rule can be computed. [INFER]

**Why the coupling helps.** All cutoffs are evaluated on the *same* sampled trajectories. Paired differences between cutoff policies therefore contain no between-sample noise from the shared prefix. This is the policy-level identity from iteration 72, ΔA = P(E)·E[Y_τ1 − Y_τ2 | E], where E is reaching the first point where the two policies differ. It now holds with an exact coupling rather than an approximation. [INFER]

**What would refute the lemma.**
- On the mock: any mismatch in full state between replay and direct capped `solve()`.
- On the real server: a request where same-seed direct cap-8k tokens differ from the 38k prefix *before* any batching-induced logit difference could explain it. We cannot separate the two on a real server, so the real comparison is descriptive (prefix-agreement rate), as before.

**Departures from the reference runner.**
- The wrapper adds `logprobs=5` to each request. This does not change sampling.
- Usage of failed tries is now logged instead of overwritten.

Both are listed as intended departures.

### 2. Target C-0117 (a mixture of baselines at matched cost explains any apparent frontier gain)

The comparator definition from iteration 72 stands, and the reviewer did not challenge it. The frontier is the best accuracy of any randomized mixture of panel arms, capped single attempts at every cutoff in {8, 12, 16, 24, 38}k, and abstention, at expected charged tokens no higher than the candidate's. The truncation lemma makes the capped single attempts free to compute: they are truncations of attempts already in the bank. [INFER]

The reviewer's remaining point is that refitting the frontier inside each bootstrap replicate does not by itself show that the interval covers the true value. I agree. The bootstrap procedure and its coverage simulation (including tied arms) are frozen at full-bank design review, before efficacy admission. C-0117 stays hypothesized. Nothing in Stage 0 can change it.

### 3. Target C-0113 (the within-problem submission hazard declines with elapsed tokens)

The narrow reading stays. A negative problem-stratified slope describes the submission process, but it cannot separate deterioration during an attempt from a fixed mixture of fast and slow attempt types. [INFER]

The truncation lemma adds one fact. Because the 38k log contains every request boundary and token count, the risk sets for each 2,000-token bin come straight from the same bank with no extra generation. The estimator (cause-specific discrete-time logit stratified by problem, with competing terminations censored) is frozen at full-bank review, with deterministic fixtures and a separate coverage simulation. The diagnostics C-0152 (submission chance as a per-call property) and C-0153 (reminder messages shaping the hazard) stay descriptive.

### 4. Target C-0114 (differences between problems explain the pooled decline)

Following the reviewer, the slope sign and practical negligibility (within ±0.20 log-odds per 8,000 tokens) are reported separately, because both can hold at once. The result reads as "compatible with composition", not as an identified explanation. There is no other change. Stage 0 does not test it.

### 5. Other focus claims (one line each)

- **C-0144** (late Euler answers are less precise than restarts) and **C-0145** (failed attempts stop early, so cutoffs barely matter): unchanged. Both are decided by per-cutoff-pair reach probabilities and paired contrasts in the full bank. Stage 0 gives a descriptive preview of the termination-cause table only.
- **C-0146** (cross-fitted cutoff restart with answer fallback): the method is unchanged. Its comparators are now truncation replays of the unmodified runner, not of a new runner.
- **C-0118** (grading or accounting errors explain any gain): the audit design from iteration 72 is unchanged. Stage 0 adds the bounded-usage ledger that its accounting term needs.
- **C-0152** and **C-0153**: unchanged, descriptive.

### 6. Closest prior work (verified this session)

- **short-m@k** runs k chains in parallel, stops once the first m finish, and takes a majority vote among them [FACT:arXiv:2505.17813]. It remains a panel arm.
- **Online DeepConf** stops traces whose windowed confidence falls below a threshold set from warm-up traces [FACT:arXiv:2508.15260]. It remains a panel arm, labelled as a six-trace adaptation.

Replaying several cutoffs from one long trajectory is standard bookkeeping, not a contribution. The scientific claim is still the matched-cost comparison of C-0146 against the frontier.

## Open questions

- **Does truncation replay match direct capped runs of the unmodified solver on the mock?** We don't know yet. Stage 0 answers it on CPU in minutes.
- **What does the server report when a stop token lands exactly at max_tokens?** Unknown. The I7 probe is a single controlled request.
- **Does the server's text for a response equal `/detokenize` of its token ids, including on cut prefixes?** Unknown. Stage 0 checks this on every logged response.
- **How often do first attempts reach each cutoff (P(E) per cutoff pair)?** Unknown. Stage 0 gives a descriptive preview at n = 15. The full bank measures it. A zero-GPU tabulation of the E-0100 rows (fresh Euler run, seeds 21–26) is still waiting for a PI decision and is not assumed.

## Ranked shortlist

1. **Stage-0 truncation-replay instrument (queue now; ≤ 1 GPU-hour).** It is the only blocker, it is smaller than the rejected version, and it removes the reviewer's main objection by construction.
2. **Full-bank design review:** freeze the estimators, coverage simulations, DeepConf-6 rules and audit strata, then calibrate paired precision.
3. **C-0146 against identical-fallback RESTART and the frontier (C-0117):** the efficacy question, decided only in the full bank.
4. **Hazard diagnostics (C-0113, C-0114, C-0152, C-0153):** no extra cost, descriptive.

## Knowledge updates

```claims-jsonl
{"op":"add","id":"C-0154","kind":"hypothesis","title":"Long-cap logs replay every shorter cap","statement":"For the unmodified submit runner tir_submit.solve with gpt-oss-120b, an attempt run at any generated-token cap below 38,000 is, request for request, the truncation of the same-seed attempt run at the 38,000-token cap, because the cap enters only through each request's max_tokens and the per-request seed does not depend on the cap; therefore every cutoff policy can be replayed exactly from fully logged 38,000-token attempts on a deterministic server and in distribution on a real one.","status":"hypothesized","evidence":[{"type":"code","ref":"~/SJ/POSTECH/nlp/poc/tir_submit.py"}],"parents":["C-0100","C-0146"],"predictions":["On a request-aware deterministic mock server, the truncation replay of 38,000-token runs equals direct runs of the unmodified solve at caps of 8,000, 12,000, 16,000, 24,000 and 38,000 tokens in answer, submitted flag, finish reason, generated tokens, calls and unsubmitted-message count on 100 percent of fixtures."],"falsified_by":"Any full-state mismatch between truncation replay and a direct capped run of the unmodified solve on the deterministic mock refutes exact replay for the runner as written; real-server prefix disagreement is descriptive only because batched inference is not bitwise reproducible.","source":"A"}
{"op":"update","id":"C-0146","notes":"Iteration 77: comparators and cutoff variants are computed by truncating fully logged 38,000-token attempts of the unmodified runner (C-0154), replacing the chunked runner of iteration 72; exception retries are replayed by try index, so a cutoff reached before a first-try exception uses and charges only that try's requests up to the cutoff."}
{"op":"update","id":"C-0117","notes":"Iteration 77: capped single attempts at every cutoff come from truncation replay at no extra generation; the bootstrap frontier procedure and its coverage simulation (including tied arms) are frozen at full-bank design review before efficacy admission, since refitting inside replicates does not itself establish coverage."}
{"op":"update","id":"C-0113","notes":"Iteration 77: risk sets per 2,000-token bin come from the request-level logs of the 38,000-token bank; the stratified cause-specific estimator is frozen and validated by deterministic fixtures plus a separate coverage simulation at full-bank design review; narrow descriptive reading unchanged."}
{"op":"update","id":"C-0114","notes":"Iteration 77: slope sign and practical negligibility are reported separately because both can hold at once; the result is read as compatible with composition, not as identification of problem heterogeneity."}
```

```refs-jsonl
{"id":"arXiv:2505.17813","title":"Don't Overthink it. Preferring Shorter Thinking Chains for Improved LLM Reasoning"}
{"id":"arXiv:2508.15260","title":"Deep Think with Confidence"}
```

```concept
flowchart LR
  P[15 dry-run problems: 10 Euler + 5 MathConstruct] --> S[unmodified solve, cap 38k]
  W["request logger wrapper (changed): ids, seed, try, usage, top-5 logprobs"] --> S
  S --> L[request-level log]
  L --> T["truncate(log, tau) (changed)"]
  M[request-aware deterministic mock] --> D[unmodified solve run directly at cap tau]
  M --> S
  T --> K[full-state equality + accounting + detokenize checks]
  D --> K
```

~~~prereg
# Preregistration — T05 Stage 0 (rev. 77): truncation replay of the unmodified submit runner (dry run)

- Type: diagnostic (pilot tier; Part A; standard no-check setting; instrument validation only. Success means "ready for full-bank design review", not admission)
- Target claims: C-0154 (exact replay on a deterministic server); instrument for C-0146, C-0117, C-0118, C-0113, C-0114. No claim status can change.
- Question: are capped runs of the unmodified `tir_submit.solve` exactly the truncations of the same-seed 38k-cap runs on a deterministic mock, is every request inventoried with its usage known or bounded, and are logprobs and detokenized prefixes available on the real gpt-oss-120b server?
- Execution: Claude implements and runs. Codex reviews the artifacts and never measures.

## Hypotheses under test & predictions
| Hypothesis | Predicted outcome if true | Predicted outcome if false |
|---|---|---|
| I1 (C-0154): truncation replay equals a direct capped run of the unmodified `solve()` on the mock | 100% full-state equality (answer, submitted flag, finish reason, used tokens, calls, unsubmitted-message count, charged requests) on every fixture at every τ ∈ {8, 12, 16, 24, 38}k | any mismatch |
| I2: request inventory | every request issued by the wrapper appears in the log with its try index (0 missing). Report "complete" if every usage is known; otherwise "inventoried, bounded", with [0, max_tokens] per lost request propagated into cost | a request missing from the log |
| I2b: text reconstruction | `/detokenize(token_ids)` equals the server's `text` on 100% of logged responses, and on 100% of real cut-prefix pairs (seed-141 direct-8k response vs the same tokens detokenized from the 38k log) whose token prefixes agree | any mismatch, so replay must call the server's detokenizer on prefixes and this is re-tested |
| I3: logprobs | top-5 logprobs present for ≥ 99.9% of generated tokens | below 99.9%, so DeepConf-6 is reported infeasible in the full bank |
| I4: policy arithmetic | deterministic fixtures pass for CAP-ONE(τ), termination-triggered RESTART with fallback, C-0146's restart at τ with its fallback order, and retry-by-try-index replay | any fixture fails |
| I5: cost | projected full-bank cost (6 attempts × 38k cap × 170 Euler + MathConstruct) ≤ 14 GPU-hours from measured throughput | > 14 GPU-hours |
| I6: exact-cutoff behaviour | the server's finish reason for a stop or call token at exactly max_tokens is measured and written into replay | not measurable; fixtures then cover both outcomes and the uncertainty is carried forward |

No effect is estimated, so no MDE applies (rule 11 concerns effect estimates). The full bank computes its MDEs from its own calibration slice. The hazard, frontier and bootstrap estimators, their coverage simulations, and the DeepConf-6 rules are frozen at full-bank design review and are not part of this ticket.

```predictions
setting: no_check
tier: pilot
kind: instrument_validation
model: gpt-oss-120b (reasoning medium, S0 prompt, unmodified tir_submit.solve)
real_dry_run: {euler: 10, mathconstruct: 5, seeds: [141, 142, 143], cap_k: 38, direct_cap_8k_seed: 141}
I1_state_equality_rate: 1.0
I2_missing_requests: 0
I2b_detokenize_match_rate: 1.0
I3_logprob_coverage_min: 0.999
I4_fixtures_pass: all
I5_projected_full_bank_gpu_h_max: 14
claim_promotion: none
```

## Design
- **Manipulated variable:** how a cap-τ run is obtained. Either truncation replay of a 38k-cap log, or a direct run of the unmodified `solve()` with `T.CAP = τ`.
- **Controlled variables:**
  - the code of `solve()` and `main()` is unchanged (commit hash frozen); the only change is a logging wrapper around `llm.client.completions.create` that adds `logprobs=5`;
  - S0 prompt and TAIL; T = 1.0 and top-p 0.95; 3 reminder messages; 200-call limit; 64k context; tool driver;
  - grader and normalizer;
  - seed schedule `seed·1000 + crc32(id) % 997` per attempt and `+ calls` per request, exactly as in the reference.
- **Replay rule:** the truncation rule of Analysis §1, including the room < 16 loop-top rule, the exact-cutoff behaviour found by I6, and retry-by-try-index (the first try's log is used up to τ if τ comes before its exception).
- **Strongest simple baseline:** a direct run of the unmodified `solve()` at cap τ. On the mock it is the exact oracle. On the real server the comparison is descriptive (token-prefix agreement rate, state agreement on rows whose prefixes agree), because batched vLLM is not bitwise reproducible.
- **Model / data:** 10 Euler problems (the first 10 in SHA-256 order of `T05-77|<id>`) and 5 MathConstruct source problems. Seeds 141–143 are checked to be unused in `results/` and are not bank seeds.
- **Seeds:** 3 real seeds; 3 mock RNG seeds for the synthetic fixtures.
- **Known-answer / sanity tests (all deterministic):**
  - **KA1 (I1):** the mock maps (prompt ids, seed) to a fixed token sequence, cut to max_tokens. It covers 100 synthetic attempts × 5 cutoffs, including:
    - a call token as the last token of a cut response (not executed);
    - more than 200 calls before execution;
    - a stop or call token exactly at τ, under both server conventions;
    - used ∈ [τ − 15, τ) at the loop top;
    - conflicting finish_reason and stop_reason;
    - unsubmitted final messages with reminders, and more than 3 of them;
    - a non-final rejected submission followed by a final one;
    - context exhaustion;
    - a mock exception raised before τ and one raised after τ (retry path).
  - **KA2 (I4):** hand-computed policy outcomes on 12 synthetic attempt pairs for CAP-ONE(τ), RESTART with fallback, and C-0146 at a fixed τ (no cross-fitting).
  - **KA3 (I2):** an injected lost response is inventoried with bounds [0, max_tokens] and propagated into the cost projection.

## Metrics
- **Primary:** pass or fail of I1–I6, each reported separately with failing cases listed.
- **Secondary (descriptive only, no inference at n = 15):**
  - real-server prefix-agreement rate between direct 8k and the 38k prefix;
  - per-attempt accuracy, generated, prefill and tool tokens, and active-parameter tokens (5.1B × generated);
  - U = 100·acc − 0.5·ktok, with bounded unresolved tokens shown as an interval;
  - termination-cause table by 2,000-token bin;
  - preview of the reach probability P(E) per cutoff pair and family;
  - throughput.

## Decision rule (outcome → next action)
| Outcome | Interpretation | Claim status change | Next stage |
|---|---|---|---|
| I1–I6 pass and the Codex pre-flight passes | Replay is valid; ready for full-bank design review | none (C-0154 can be proposed as supported only at gate A) | A (record), then D: full bank with frozen estimators and coverage simulation |
| I1 fails | Truncation replay does not reproduce the runner as written (infeasible as designed) | none | D: locate the transition that breaks; if not fixable, run direct capped arms per cutoff |
| I2 fails (a request missing) | Accounting invalid | none | D: repair the wrapper, rerun Stage 0 |
| Only "inventoried, bounded" | Accounting is honest but incomplete | none | proceed, carrying the bounds forward |
| I2b fails | Prefix text must come from server-side detokenization | none | D: switch replay to `/detokenize` and re-test |
| I3 fails | DeepConf-6 infeasible | none | full bank without DeepConf-6, reported infeasible |
| I4 fails | Policy code wrong | none | fix it, rerun the fixtures only |
| I5 fails | Full bank too expensive | none | D: Euler only or 4 seeds, with the MDE recomputed |
| I6 not measurable | Edge behaviour unresolved | none | both conventions carried forward as a sensitivity row |

## Budget
- **Max GPU-hours:** 1.0. The real run is 15 problems × 3 seeds × ≤ 38k tokens plus 15 direct 8k attempts, under 1.9M generated tokens in the worst case. The mock tests run on CPU.
- **Max wall-clock:** 2 hours.
- **On reaching either ceiling:** stop, save artifacts, release GPUs, and remove sandboxes and temporary files on gpu-server.

## Pseudocode
```text
freeze: solve()/main() commit hash, wrapper (log every request: try, seed, max_tokens, prompt_len, ids, text, finish, stop_reason, usage, top-5 logprobs),
        truncate(log, tau) rule, policy fixtures, problem order sha256('T05-77|id'), seeds 141-143 (check unused)
CPU: KA1 mock differential (truncate(log38k, tau) vs solve at CAP=tau, same mock), KA2 policy fixtures, KA3 lost-request bounds
GPU: start gpt-oss-120b; I6 probe (stop token at exactly max_tokens); I3 logprob check
for p in 10 Euler + 5 MathConstruct: for s in 141..143: solve at CAP=38k through wrapper
for p in same: solve at CAP=8k, seed 141, through wrapper
I2/I2b: inventory, usage known or bounded, detokenize(ids) == text, incl. cut prefixes
descriptive: prefix agreement 8k vs 38k, termination-cause table, P(E) preview, throughput -> I5 projection
write artifacts; release GPUs; clean temporary files; hand to Codex pre-flight
```
~~~

~~~brief
**What changed.** The Part A restart experiment no longer needs a new solver. Every cutoff can be replayed by cutting the logs of the existing solver run at its 38,000-token cap, and this removes the reviewer's main objection.

**Question.** Can logs from the unmodified solver reproduce exactly what the same solver would have done at any smaller token cap, with every request and its cost recorded?

**Result.**
- The solver seeds each model request by its tool-call count and passes the cap only as the request's token limit. A run at a smaller cap is therefore the same run cut short at the first request that crosses the cap.
- The instrument check now tests this against the unmodified solver on a scripted fake server, inventories every request, bounds the cost of any lost request, and checks that log-probabilities are logged.
- The reviewer's other three objections are accepted. The confidence-baseline rules and the statistical-estimator checks move to the review of the full experiment. Lost requests are reported as bounded, not as complete.

**Why we think so.** Reasoning from the solver's source code. The check itself has not been run.

**What would prove it wrong.** Any mismatch between a cut log and a direct capped run on the scripted server, or a request missing from the inventory.

**Disagreements.** None open. The reviewer has not yet seen this revision.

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

The new instrument idea (C-0154, reasoning only) is that a run at any smaller token cap is the same run, cut short. The solver passes the cap only as each request's token limit and seeds requests by tool-call count. So fully logged 38,000-token attempts let every cutoff policy be replayed on the same sampled trajectories, which makes the comparisons between cutoffs exactly paired. The instrument check tests this against the unmodified solver on a scripted server and inventories every request. Earlier drafts used a new chunked solver, which the reviewer rejected.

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

For any pair of cutoffs, the accuracy difference is the probability of reaching the first point where the two policies differ, times the average difference in their complete outputs. Efficacy requires a calibrated one-point non-inferiority bound on accuracy together with token savings. Otherwise accuracy stays descriptive.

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

Part A also dropped exact-prefix branching, further stored-row recomputation and, in this iteration, the chunked solver. C-0132 (restart beats continuing over a fixed window) is parked. The stored-row threads T01, T02 and T04 were stopped for missing metadata.
## Open questions and next step
- **Part A.** We don't know yet whether cut logs reproduce direct capped runs, whether every request is inventoried, or what the server reports when a stop token lands exactly at the limit. Next: the instrument check (15 problems, at most 1 GPU-hour). Passing it means ready for design review of the full bank (about 12 GPU-hours), not automatic admission. The statistical estimators and the DeepConf rules are frozen at that review.
- **Parts B and P** continue in their own threads on fresh generation.

Infeasible, falsified and imprecise outcomes are kept apart throughout.
~~~

```threads
threads:
  - problem: C-0100
    key_hypothesis: C-0145
    key_solution: C-0146
    why: "Whether failed first attempts stop early (C-0145) decides if any cutoff restart (C-0146) can matter; replaying cut logs of the unmodified solver measures this on exactly paired trajectories once the 1 GPU-hour instrument check passes."
```

## Vote

The thread has been blocked at the design gate four times (iterations 57, 64, 68 and 72) by objections to an instrument it does not need. Truncation replay of the unmodified solver removes the chunked runner, and the other three objections are accepted as the reviewer proposed. The ticket is now smaller (CPU mock tests plus at most 1 GPU-hour) and fully deterministic in its pass criteria. If it is queued, A analyses it next. Priority stays high, because this one cheap check unblocks C-0144, C-0145, C-0146 and the frontier test C-0117 together. I ask for review at the gate.

```vote
next: A
focus: [C-0154, C-0146, C-0145, C-0144, C-0117, C-0118, C-0113, C-0114]
reason: "Analyse the 1 GPU-hour instrument check, which tests whether cut logs of the unmodified Euler/MathConstruct solver reproduce runs at smaller token caps (C-0154), before designing the roughly 12 GPU-hour restart experiment for C-0146 (cross-fitted cutoff restart)."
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
- [Don't Overthink it. Preferring Shorter Thinking Chains for Improved LLM Reasoning (arXiv:2505.17813)](https://arxiv.org/abs/2505.17813v2)
- [Deep Think with Confidence (arXiv:2508.15260)](https://arxiv.org/abs/2508.15260)