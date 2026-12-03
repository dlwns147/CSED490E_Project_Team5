# T05 · Stage P — Revising the RESTART frontier hypotheses after the rejected branching design

## Summary

I re-examined the Part A thread T05 (C-0100: does a restart-style policy beat measured baselines on the accuracy–tokens frontier on Euler and MathConstruct with gpt-oss-120b, no check). The iteration-57 design was rejected again and never queued. Its cost and its fragility came from one instrument: exact-prefix branching, which resumes an attempt from a saved state. That instrument was aimed at a mechanism question (does a prefix deteriorate, or is the attempt of a fixed slow type?) that does not decide the policy.

I show four things:
1. **No branching is needed.** The runner exposes the token cap only as `max_tokens`, so any stop-or-restart policy that reads only the prefix can be scored exactly from complete, independent attempts.
2. **What decides the policy.** For a two-attempt restart, the policy-relevant quantity is not the submission hazard (C-0113/C-0114). It is whether late submissions are *less precise* than a fresh attempt's whole success probability.
3. **What the recorded traces imply.** The E-0100 traces imply that many non-submitting attempts end well before the 38k cap. If so, a token cutoff may add little to the existing termination-triggered RESTART.
4. **External evidence against the window test.** A 2026 paper finds that continuation beats restart at matched budget in 9 of 9 testable cases. This lowers my prior for C-0132 (late restart beats continuing).

I am fairly confident in the identities, which are derived and checked against the code. I am not confident about any effect size. The cheapest next step is a 0-GPU recomputation on the stored fresh E-0100 rows, followed by one fresh, fully logged attempt bank.

## Analysis

### 1. Why the iteration-57 design should not be repaired but replaced

The rejected design branched 4 continuations from each surviving attempt at completed-message landmarks (8k, 16k). This needed:
- a new `solve_resume` instrument;
- replay of tool cells;
- a 20-problem variance pilot, before anything could be estimated.

The reviewer had already shown that the within-attempt contrast cannot separate prefix deterioration from a fixed latent attempt type. [OBS:prev/synthesis.md] Its predictions block also carried a mislabelled key (`C_0122` for the restart-versus-continue test that belongs to C-0132), a small but real defect. [OBS:prev/synthesis.md]

The deeper problem: a restart policy re-samples *the same problem*. Its value therefore depends only on the within-problem distribution of an attempt's sample path. That distribution mixes over attempt types and prefix histories, and why the paths have that distribution does not matter. Both "deterioration" and "fixed slow types" give the same policy value. [INFER] The mechanism split is not identified and not needed, so I drop it. It is a design element, not a claim, and is recorded in C-0113's notes.

### 2. The prefix-truncation identity (code-checked)

In `poc/tir_submit.py`:
- The only place the token cap enters generation is `room = min(T.CAP - used, ctx - len(ids))`, passed as `max_tokens` (lines 110–117).
- The prompt never states a budget.
- Nudges (`msgs > 3`) and the 200-call limit depend on counts, not on the cap. [OBS:~/SJ/POSTECH/nlp/poc/tir_submit.py]

So an attempt run with cutoff τ is the full attempt's sample path cut at the first request where cumulative generated tokens reach τ. [INFER] Two consequences follow:
- Every policy whose decisions are functions of prefixes can be scored exactly from K complete, independent attempts per problem. This covers ONE, RESTART(τ) for any τ, short-m@k (arXiv:2505.17813), ASC/ESC, and online DeepConf (arXiv:2508.15260) when logprobs are logged.
- One fresh bank gives the whole frontier, including matched-cost mixtures (C-0117), with no resumption instrument. Only PHP needs an extra generated arm, because its second attempt is conditioned on the first answer.

**Caveat (C-0118):** lines 180–184 re-run `solve` from scratch when it raises an exception and keep only the second run. Recorded attempts are therefore selected on "no exception on the kept run", and the discarded run's tokens are uncharged. [OBS:~/SJ/POSTECH/nlp/poc/tir_submit.py] A fresh bank must log and charge both runs.

### 3. A two-attempt restart model with a derived, falsifiable prediction

Notation, for problem i and one attempt:
- T = generated tokens at submission (∞ if the attempt never submits within the cap L = 38k).
- f_i(t) = submission density and S_i(t) = P(T > t).
- q_i(t) = P(correct | submitted at t), the precision of submissions at t.
- a_i = a fresh capped attempt's probability of a correct submission.
- k_i = a fresh attempt's expected charged cost, in thousands of tokens.

The policy RESTART(τ) abandons attempt 1 at τ if it has not submitted and runs one fresh attempt capped at L. It has
- accuracy A_i(τ) = F^c_i(τ) + S_i(τ)·a_i, where F^c_i(τ) = P(T ≤ τ, correct);
- cost K_i(τ) = E[min(T,τ)] + S_i(τ)·k_i.

Differentiating:

- dA_i/dτ = f_i(τ)·(q_i(τ) − a_i)
- dK_i/dτ = S_i(τ) − f_i(τ)·k_i
- dU_i/dτ = 100·f_i(τ)·(q_i(τ) − a_i) − 0.5·(S_i(τ) − f_i(τ)·k_i)

[INFER] Consequences:
- **Accuracy:** with at most two attempts, lowering the cutoff gains accuracy exactly where late submissions are *less precise than a whole fresh attempt* (q_i(τ) < a_i). The hazard shape alone does not decide this.
- **Tokens:** lowering the cutoff saves tokens where the submission hazard h_i = f_i/S_i satisfies h_i(τ)·k_i < 1.
- **Under C-0114's strong form:** a constant within-problem hazard with constant precision q_i gives a_i = q_i·P(T ≤ L) < q_i. So dA/dτ > 0 everywhere, and a lower cutoff always costs accuracy. It can then only buy tokens, at an exchange rate computable from f_i, S_i and k_i.
- **Dominance case:** a lower cutoff wins on both axes only if late precision drops below a_i. That is new hypothesis C-0134.

This is the classical restart setting (fixed-cutoff restarts for Las Vegas algorithms [FACT:doi:10.1016/0020-0190(93)90029-9]; heavy-tailed runtimes removed by rapid restarts [FACT:doi:10.1023/A:1006314320276]). There, the objective is time to *any* solution and the number of restarts is unbounded, so the hazard shape decides everything. Our setting differs in two ways: solutions can be wrong (precision q(t)), and there are at most two attempts. The precision term enters for both reasons. [INFER]

### 4. What the recorded E-0100 traces already imply (unaudited)

E-0100 used fresh Euler seeds 21–26 (170 problems × 6 cyclic rotations = 1,020). [OBS:host/rloop/experiments/E-0100/results/jobs/score_20261202192942.log]

| Policy | Accuracy | Mean tokens |
|---|---|---|
| ONE | 50.7% | 10.53k |
| RESTART | 53.3% | 14.28k |
| ASC-2 | 54.1% | 27.09k |
| ALWAYS-SHORTER | 51.9% | 21.06k |

Here RESTART is the termination-triggered policy: it moves to a second attempt only if attempt 1 ends without submitting within 38k.

Traces: 778 rotations completed at attempt 1, 104 at attempt 2, and 138 had no completion. So 242 of 1,020 first attempts (23.7%) did not submit, and 138 of 242 second attempts (57%) did not submit either.

Two inferences from these numbers:
- **Many non-submitting attempts stop early.** RESTART's extra cost of 3.75k = 0.237 × E[cost of attempt 2 | attempt 1 failed], so the second attempts average about 15.8k tokens. If the 57% that did not submit had all run to the 38k cap, they alone would average at least 0.57 × 38 = 21.7k. So non-submitting attempts end, on average, well before the cap: at most about 27.7k (15.8 / 0.57). This is evidence for C-0135: unsubmitted stops after nudges or at the call limit. [INFER]
- **RESTART sits above the ONE–ASC-2 chord.** On the line between ONE and ASC-2, the point at RESTART's cost (weight (14.28 − 10.53)/(27.09 − 10.53) = 0.226 on ASC-2) has accuracy 51.5%. RESTART is about +1.8 points above that chord. This is unaudited, uses an incomplete panel (no PHP, short-m@k or DeepConf), and charges no retry costs. [INFER] The recorded RESTART − ONE accuracy interval [+1.57, +3.82] suggests an MDE of about 1.6 points at n = 170, so a frontier gap of this size is borderline detectable. [INFER]
- **A free accuracy loss in RESTART's definition.** RESTART scores "no completion" as wrong, while ONE keeps a parsable non-submitted fallback answer. Any successor must keep the last non-empty fallback, otherwise the comparison handicaps the candidate. [OBS:~/SJ/POSTECH/nlp/poc/restart_confirm.py]

### 5. External evidence

*It's the Problem, Not the Path* (arXiv:2609.03436) compares continuing from truncated prefixes with from-scratch restarts at matched total budget:
- On 89 MATH problems × 2 small models, continuation beat restart in 9 of 9 cases where the comparison was possible.
- Only 1 of 178 problem-model cells showed prefix-limited behaviour.
- Within-problem early signals were at chance once difficulty was controlled.

[FACT:arXiv:2609.03436] This is a different regime (no tools, small models, short traces), but it is the closest direct test. It lowers the prior for C-0132 and supports the within-problem framing. [INFER]

Other related work:
- **TAAR** (arXiv:2601.11940) needs a *trained* trap detector reading partial trajectories. [FACT:arXiv:2601.11940]
- **Re²** (arXiv:2603.07197) learns re-solving by RL. [FACT:arXiv:2603.07197]
- **ReD** (arXiv:2601.21522) applies the restart principle across tasks for coverage on *verifiable* tasks, so it presupposes a check. [FACT:arXiv:2601.21522]

None evaluates a fixed-cutoff restart with a precision term in a no-check, tool-integrated setting. That is the delta, and it is modest. [INFER]

### 6. Competing hypotheses for the RESTART frontier (C-0100)

| Hypothesis | Mechanism | Unique prediction | Falsified by | Evidence | Prior |
|---|---|---|---|---|---|
| C-0113 (within-problem declining hazard) | Within each problem the submission-time law is DFR / new-better-than-used (a mixture of fast and slow paths) | Problem-averaged restart-minus-continue window difference D̄(τ,Δ) > 0 from complete i.i.d. attempts, while precision is flat | Stratified within-problem hazard flat; D̄ inside ±0.06 | Restart literature on heavy tails (other domain) [FACT:doi:10.1023/A:1006314320276]; continuation beat restart in 9/9 on MATH [FACT:arXiv:2609.03436] | Moderate-low |
| C-0114 (problem-only constant hazard) | Each problem has constant hazard; the pooled decline comes from composition | D̄ = 0 within problems, pooled D > 0; RESTART(τ) accuracy nondecreasing in τ | Within-problem D̄ outside the band | None direct | Moderate |
| **C-0134** (late precision decline), new | Late submissions are less often correct than a fresh attempt overall (q_i(t) < a_i for t > 16k) | dA/dτ < 0 on (16k, 38k]: lowering the cutoff raises accuracy *and* cuts tokens | Within-problem late precision minus a_i has lower bound ≥ 0 | Shorter-is-right within pairs on MathConstruct, rate 0.661 (C-0054); Euler imprecise | Moderate |
| **C-0135** (early unsubmitted stops), the boring runner/termination one, new | Most non-submission is the model ending without `submit` after nudges, or the call limit, not runaway generation | Over half of non-submitting first attempts end below 16k with finish `stop` or `calls`; the RESTART(τ) curve is flat in both axes for τ ≥ 16k | Most non-submitters end by the length cap | E-0100 cost arithmetic above [INFER] | Moderate-high |
| C-0118 (evaluation/accounting artefact) | The retry loop discards exception runs (selection plus undercharge); grader errors | The gain shrinks when both runs are logged and charged and grading is audited | Corrected gap lower bound > 0 with reconciled usage | Code inspection of lines 180–184 | Moderate |
| C-0117 (baseline mixtures) | The gain disappears against the best matched-cost mixture including PHP, short-1@2 and DeepConf | Frontier gap g ≤ 0 with the full panel | g lower bound > 0 | +1.8 points above the ONE–ASC-2 chord, unaudited [INFER] | Moderate |

**Discrimination table.** Rows are hypotheses; columns are candidate measurements.

| | M1: finish kind × T of non-submitting first attempts (E-0100 rows, 0 GPU) | M2: within-problem late precision minus a_i (E-0100 rows, 0 GPU; fresh bank) | M3: within-problem D̄ vs pooled D (same rows) | M4: fresh bank with both retry runs logged | M5: frontier with PHP, short-1@2 and DeepConf (fresh bank plus PHP arm) |
|---|---|---|---|---|---|
| C-0113 | — | flat | D̄ > 0 | — | — |
| C-0114 | — | flat | D̄ = 0, pooled > 0 | — | — |
| C-0134 | — | **< 0** | either | — | — |
| C-0135 | **most below 16k, `stop`/`calls`** | few late rows | few survivors | — | — |
| C-0118 | — | — | — | gap shrinks | — |
| C-0117 | — | — | — | — | g ≤ 0 |

**Highest information per GPU-hour.** M1+M2+M3 together, on the stored E-0100 rows, at 0 GPU. This includes computing the full RESTART(τ) curve with fallback, and the variance components that rule 11's MDE needs before any fresh run. The rows are on gpu-server (`results/x44/tirsub3_S0_euler*_medium_s21..26.jsonl`), not readable from here. They are already-generated fresh seeds the operator declared usable. The retry selection caveat makes the result descriptive only.

### 7. Solutions (proposed as hypothesized; they rest on unsupported hypotheses)

- **C-0136, cross-fitted cutoff restart with fallback (minimal change).**
  - Policy: abandon attempt 1 at a cutoff τ* chosen by cross-fitting over problems from the grid {8k, 12k, 16k, 24k, 38k}, run one fresh attempt capped at 38k, and return the last non-empty answer if neither submits.
  - Why it should work: the dA/dτ and dK/dτ identities, if C-0134 holds.
  - Strongest simple baselines: E-0100 RESTART with fallback, short-1@2, and ONE–ASC-2–PHP mixtures.
  - Trivial explanations that could fake a gain: the fallback alone, or choosing τ on evaluation rows. Cross-fitting and a with-fallback 38k comparator remove both.
  - Closest work: Luby's fixed-cutoff restarts (doi:10.1016/0020-0190(93)90029-9), short-m@k and TAAR. The delta is a precision-aware, two-attempt cutoff without a check or training.
  - Cheapest kill: M2 shows late precision ≥ a_i, or M1 shows few survivors past 16k.
  - Plausible effect, speculation: about 1–2 accuracy points, plus token savings of E[(min(T,L) − τ)₊] minus restart cost. This is near the MDE of 1.6 points.
- **C-0137, forced-answer salvage (qualitatively different).**
  - Policy: at τ, instead of restarting, append one fixed user turn asking for the final boxed answer now, and keep that answer.
  - Model: A = F^c(τ) + S(τ)·q_force(τ). It beats restart iff q_force(τ) > a_i − 0.005·k_i (in accuracy units).
  - Instrument: it needs only one extra request on the *logged* prompt ids at a request boundary, with no tool replay.
  - Prior work: early exit, e.g. *Dynamic Early Exit in Reasoning Models* (arXiv:2504.15895, in the ledger but not re-located this session). Unlike DEER, salvage uses no confidence trial.
  - Cheapest kill: on 30 survivors at 16k, a forced-answer accuracy below 10%. Part B's analogous claim C-0129 also expects capped attempts to rarely be correct.
  - Prior: low.

**Killed or dropped here:**
- The exact-prefix branching design: not identified, and not needed for the policy.
- A Luby universal restart sequence with three or more attempts: Euler is accuracy-limited, not time-limited, and the mean attempt is about 10.5k tokens against a 38k cap.
- C-0132's window test as a primary endpoint: it ignores value beyond the window and is superseded by the policy derivative. I vote to park C-0132.

## Open questions

- **The non-submission composition and late precision on Euler** (C-0135, C-0134). Unknown. The cheapest check is the 0-GPU M1/M2 computation on E-0100 rows on gpu-server, which needs about 1 CPU-minute.
- **How often the retry loop fired in E-0100.** Unknown, because the discarded runs were not logged. Only a fresh bank answers this.
- **Whether a fresh bank is powered for the cutoff-restart frontier.** The MDE is computed from the E-0100 variance components first; if it exceeds about 1.5 points, Euler alone is underpowered and the bank must pool rotations or add OR.
- **MathConstruct.** Attempts average about 5k tokens, so a cutoff is likely irrelevant there. E-0101 used the OWN-EF prompt, not S0, so the standard-setting MathConstruct pilot is still missing.

## Ranked shortlist

1. **C-0134 (late precision decline).** It decides whether a lower cutoff can dominate on both axes. It is testable at 0 GPU first.
2. **C-0135 (early unsubmitted stops).** This is the boring explanation that can make every cutoff variant moot. It is resolved by the same computation.
3. **C-0136 (cross-fitted cutoff restart with fallback).** This is the method candidate. It is evaluable from one fresh bank via the truncation identity, with no new instrument.
4. **C-0117 / C-0118 (mixture and artefact checks).** Needed before any frontier claim. The fresh bank must log and charge exception runs and include short-1@2, DeepConf and PHP.
5. **C-0137 (forced-answer salvage).** A cheap long shot.

## Knowledge updates

```claims-jsonl
{"op":"add","id":"C-0133","kind":"observation","title":"E-0100 Euler RESTART traces and costs","statement":"In the unaudited E-0100 run on fresh Euler seeds 21-26 with gpt-oss-120b (170 problems, 6 cyclic rotations), 242 of 1,020 first attempts did not submit within 38,000 generated tokens and 138 of those 242 second attempts also did not submit; ONE scored 50.7% at 10.53 thousand tokens, termination-triggered RESTART 53.3% at 14.28 thousand, ASC-2 54.1% at 27.09 thousand and ALWAYS-SHORTER 51.9% at 21.06 thousand, with retry runs after exceptions uncharged.","status":"observed","evidence":[{"type":"log","ref":"host/rloop/experiments/E-0100/results/jobs/score_20261202192942.log"}],"parents":["C-0100"],"predictions":[],"falsified_by":"","source":"A"}
{"op":"add","id":"C-0134","kind":"hypothesis","title":"Late Euler submissions less precise than restarts","statement":"On Euler with gpt-oss-120b in the standard no-check setting, within a problem, submissions made after 16,000 generated tokens are correct less often than a fresh attempt capped at 38,000 tokens is correct overall, so lowering a two-attempt restart cutoff from 38,000 to 16,000 tokens raises accuracy as well as reducing tokens.","status":"hypothesized","evidence":[],"parents":["C-0100"],"predictions":["On complete independent attempts, the problem-weighted mean over submissions between 16,000 and 38,000 generated tokens of (correctness minus the same problem's fresh-attempt correct-submission rate) is below zero, so the accuracy derivative of the restart policy, f(t) times (q(t) minus a), is negative on that interval."],"falsified_by":"A problem-clustered 95% interval for that late-precision-minus-fresh-success contrast with lower bound at or above zero rejects it; an interval spanning zero is imprecise.","source":"A"}
{"op":"add","id":"C-0135","kind":"hypothesis","title":"Early unsubmitted stops drive Euler non-submission","statement":"On Euler with gpt-oss-120b in the standard no-check setting, most first attempts that fail to submit end before 16,000 generated tokens by stopping without calling submit after the runner's nudges or by reaching the 200-call limit, rather than by running to the 38,000-token cap, so a token-cutoff restart adds little to the termination-triggered RESTART.","status":"hypothesized","evidence":[{"type":"reasoning","ref":"E-0100 second attempts after a failed first attempt average about 15.8 thousand tokens while 57% of them do not submit, which is impossible if non-submitting attempts ran to the 38,000-token cap."}],"parents":["C-0100","C-0133"],"predictions":["More than half of non-submitting first attempts end below 16,000 generated tokens with finish reason stop or calls, and the restart policy's accuracy and tokens change by less than 0.5 points and 1 thousand tokens between cutoffs 16,000 and 38,000."],"falsified_by":"A finish-kind table in which most non-submitting first attempts end at the length cap, or a restart curve that moves by more than 1 accuracy point between the 16,000 and 38,000 cutoffs, rejects it.","source":"A"}
{"op":"add","id":"C-0136","kind":"solution","title":"Cross-fitted cutoff restart with answer fallback","statement":"On Euler with gpt-oss-120b in the standard no-check setting, a two-attempt policy that abandons attempt 1 at a cutoff chosen by cross-fitting over problems from 8,000 to 38,000 generated tokens, runs one fresh attempt capped at 38,000 tokens and returns the last non-empty answer if neither submits, reaches higher accuracy at no more fully charged tokens than termination-triggered RESTART with the same fallback, and lies above the matched-cost mixture frontier of ONE, ASC-2, short-1@2 and PHP.","status":"hypothesized","evidence":[],"parents":["C-0100","C-0134"],"predictions":["Scored exactly from complete independent attempts by truncating each attempt at the cutoff, the held-out paired accuracy difference against RESTART with fallback has a lower 95% bound above zero with a token difference upper bound at or below zero, and the frontier gap against the full baseline panel has a lower 95% bound above zero."],"falsified_by":"An upper 95% bound at or below zero for the held-out accuracy difference against RESTART with fallback, or for the frontier gap against the full baseline panel, rejects it; intervals spanning zero are imprecise.","source":"A"}
{"op":"add","id":"C-0137","kind":"solution","title":"Forced-answer salvage at a token cutoff","statement":"On Euler with gpt-oss-120b in the standard no-check setting, asking an attempt that has not submitted by a token cutoff for its final boxed answer in one extra request, instead of restarting, yields correct answers on those attempts at a rate above the fresh-attempt success rate minus 0.005 times the fresh-attempt cost in thousands of tokens, so salvage beats restart on utility at that cutoff.","status":"hypothesized","evidence":[],"parents":["C-0100","C-0134"],"predictions":["On attempts still running at 16,000 generated tokens, forced-answer accuracy exceeds the same problems' fresh-attempt correct-submission rate minus 0.005 times their mean fresh-attempt cost in thousands of tokens."],"falsified_by":"Forced-answer accuracy below 10% on 30 or more survivors at 16,000 tokens, or a problem-clustered interval for the salvage-minus-restart utility difference with upper bound below zero, rejects it.","source":"A"}
{"op":"update","id":"C-0113","status":"hypothesized","notes":"Iteration 64: because the runner exposes the cap only as max_tokens and the prompt states no budget, a restart policy can be scored exactly from complete independent attempts by truncation, so the within-problem declining hazard is identified from within-problem survival of submission time over several fresh attempts per problem, with no exact-prefix branching; the prefix-deterioration versus fixed-attempt-type split is unidentified and irrelevant to policy value and is dropped. For a two-attempt restart, the accuracy effect of the cutoff is set by late precision (C-0134), not by the hazard alone."}
{"op":"update","id":"C-0114","status":"hypothesized","notes":"Iteration 64: under constant within-problem hazard with constant precision, a fresh capped attempt succeeds less often than late submissions, so a two-attempt restart's accuracy is nondecreasing in the cutoff and lowering the cutoff can only buy tokens; tested together with C-0113 by the within-problem restart-minus-continue contrast computed from complete independent attempts, against the pooled contrast."}
{"op":"update","id":"C-0132","status":"hypothesized","notes":"Iteration 64: proposed for parking. The 8,000-token window comparison ignores value beyond the window and is superseded by the policy-level cutoff derivative and the cross-fitted cutoff restart C-0136; arXiv:2609.03436 found continuation beating matched-budget restart in 9 of 9 testable MATH cases with small models, lowering its prior. If kept, it is estimable from complete independent attempts without branching."}
{"op":"update","id":"C-0117","status":"hypothesized","notes":"Iteration 64: on unaudited E-0100 Euler numbers, RESTART (53.3% at 14.28 thousand tokens) lies about 1.8 accuracy points above the ONE to ASC-2 chord at its cost (51.5%), close to the recorded minimum detectable effect of about 1.6 points; PHP, short-1@2 and DeepConf are not in that panel, and RESTART scored no-completion as wrong while ONE kept fallback answers."}
{"op":"update","id":"C-0118","status":"hypothesized","notes":"Iteration 64: poc/tir_submit.py re-runs solve from scratch after an exception and keeps only the second run, so recorded attempts are selected on no exception and the discarded run's tokens are uncharged; a fresh bank must log and charge both runs before any corrected-gap estimate."}
```

```refs-jsonl
{"id":"arXiv:2609.03436","title":"It's the Problem, Not the Path: Budget and Difficulty Confounds in LLM Reasoning Trajectories"}
{"id":"arXiv:2601.21522","title":"More Bang for the Buck: Improving the Inference of Large Language Models at a Fixed Budget using Reset and Discard (ReD)"}
{"id":"doi:10.1016/0020-0190(93)90029-9","title":"Optimal speedup of Las Vegas algorithms"}
{"id":"doi:10.1023/A:1006314320276","title":"Heavy-Tailed Phenomena in Satisfiability and Constraint Satisfaction Problems"}
{"id":"arXiv:2505.17813","title":"Don't Overthink it. Preferring Shorter Thinking Chains for Improved LLM Reasoning"}
{"id":"arXiv:2508.15260","title":"Deep Think with Confidence"}
{"id":"arXiv:2601.11940","title":"Thinking Traps in Long Chain-of-Thought: A Measurable Study and Trap-Aware Adaptive Restart"}
{"id":"arXiv:2603.07197","title":"Re²: Unlocking LLM Reasoning via Reinforcement Learning with Re-solving"}
```

```matrix-csv
arXiv:2609.03436,"It's the Problem, Not the Path: Budget and Difficulty Confounds in LLM Reasoning Trajectories","89 MATH problems x two small open models; truncation probes vs from-scratch restart curves","matched total generated-token budget; difficulty-controlled preregistered test","prefix value is rare; continuation beats restart when budget permits (9/9); early signals carry no information beyond difficulty within problems","measurement study with restart-controlled counterfactuals","small models, no tools, short traces; restart grid limits comparisons","closest direct test of restart versus continuation; lowers prior for C-0132; supports within-problem framing of C-0113/C-0114"
arXiv:2601.21522,"More Bang for the Buck: Improving the Inference of Large Language Models at a Fixed Budget using Reset and Discard (ReD)","verifiable tasks (HumanEval, GSM8K, MMLU-Pro, SWE-bench Lite); coverage at fixed cost","a verifier (possibly imperfect) identifies solved tasks; pass@k power law","restart principle applied across tasks raises coverage@cost","theory plus benchmark results","needs a check; coverage objective, not single-answer accuracy","related restart theory in LLMs but presupposes a check, so it is a with-check comparator only"
doi:10.1016/0020-0190(93)90029-9,"Optimal speedup of Las Vegas algorithms","randomized algorithms with a runtime distribution","success is recognisable; unlimited restarts","a fixed cutoff is optimal for a known distribution; the universal sequence is within a log factor otherwise","theory","no wrong answers, no attempt limit","classical basis of cutoff restarts; our two-attempt, precision-aware derivative extends it to answers that can be wrong"
doi:10.1023/A:1006314320276,"Heavy-Tailed Phenomena in Satisfiability and Constraint Satisfaction Problems","backtrack search on SAT and CSP","heavy-tailed runtime from randomisation","rapid restarts remove heavy tails and cut expected solution time","empirical study","runtime-only objective; solutions verifiable","mechanism analogue for within-problem declining hazard (C-0113)"
```

## Parking lot

- **A TAAR-style learned trap detector** (arXiv:2601.11940) reading prefix content. It needs training, which overlaps Part B. Revisit only if C-0134 shows a late-precision effect that a prefix signal could target.
- **PHP-hinted restart** (C-0116). It stays with the main thread's question C-0085 (hinted versus fresh second attempts).

~~~brief
**What changed.** The restart line no longer needs the fragile "resume from a saved state" instrument: because the solver never tells the model its budget, any stop-or-restart rule can be scored exactly by cutting complete independent attempts, and the deciding quantity is the precision of late answers, not why attempts get stuck.
**Question.** Can abandoning a long Euler attempt at a token cutoff and starting fresh beat keeping one attempt and other measured baselines on the accuracy–tokens trade-off, with no answer-time check?
**Result.** A two-attempt restart model shows that lowering the cutoff raises accuracy only where answers submitted late are right less often than a fresh attempt is overall, and saves tokens where few running attempts finish soon. Two new hypotheses: late answers are less precise (C-0134), or most failures are early stops without submitting, so a cutoff adds nothing (C-0135). The method candidate is a cutoff restart chosen by cross-fitting, with answer fallback (C-0136).
**Why we think so.** The identities are reasoning only, checked against the solver code. The earlier unaudited RESTART run (E-0100) implies many failed attempts stop well before the cap, and puts RESTART about 1.8 accuracy points above the line between one attempt and ASC-2 (stop when two answers agree, else buy a third). A verified 2026 paper found continuing usually beats restarting on small models.
**What would prove it wrong.** Late answers at least as precise as fresh attempts, or most failures ending before 16,000 tokens.
**Disagreements.** None yet. The other model has not reviewed this.
**Next.** Design stage: a 0-GPU recomputation on the stored E-0100 rows (failure kinds, late precision, restart curve, power), then one fresh, fully logged attempt bank of about 8–12 GPU-hours if powered.
~~~

~~~research-md
# Efficient mathematics without answer-time checks — research overview
## Problem
The project seeks methods that keep or raise accuracy on mathematical computation and proofs while reducing cost. Part A covers inference-time answering, Part B reinforcement-learning training and Part P hard natural-language proofs. In the standard setting nothing checks an answer at answer time: no external verifier, no self-built test and no model judging. Accuracy is measured offline. Results are reported as accuracy, fully charged tokens, active-parameter tokens, and the secondary utility U = 100·accuracy − 0.5·thousands of tokens, always next to measured baselines.
## What is established
- C-0042 (stored hindsight opportunity): the audited experiment E-0035 shows sizeable hindsight headroom over fixed baselines on Euler, word problems and MathConstruct. It is an opportunity, not an implementable policy.
- C-0054 (shorter attempt tends to be correct): in the audited E-0040 on MathConstruct, the shorter of two disagreeing attempts was correct 66.1% of the time, against 50% chance.
- C-0058 (token-gated keep-the-shorter selection): met its efficiency criterion on MathConstruct (audited E-0047), but reverts to one attempt on Euler and word problems.
- C-0031: on corrected word-problem evaluation, hint prompting showed no utility advantage over agreement sampling (audited E-0026).
- C-0002: the stored Lean baseline solved 17 of 120 G1 and 0 of 116 G2 statements.
- Verified papers establish shorter-chain preference (arXiv:2505.17813) and fixed-cutoff restarts for randomized algorithms (Luby et al. 1993) as prior work.
## Current hypotheses
**Part A (thread T05, C-0100: restart policies on the inference-time frontier).** The unaudited fresh run E-0100 (C-0133) recorded:
- termination-triggered RESTART at 53.3% accuracy for 14.28 thousand tokens;
- one attempt at 50.7% for 10.53 thousand tokens;
- ASC-2 (stop when two answers agree, else buy a third) at 54.1% for 27.09 thousand tokens.

That places RESTART about 1.8 points above the line between one attempt and ASC-2. This is not audited and lacks Progressive-Hint Prompting (PHP), short-m@k and DeepConf. The solver never states the budget, so any cutoff or restart rule can be scored exactly from complete independent attempts, with no resumption instrument. A two-attempt model shows that a lower cutoff raises accuracy only if late answers are less precise than a fresh attempt. Live hypotheses, all reasoning only:
- C-0134: late Euler answers are less precise than restarts;
- C-0135: most failures are early stops without submitting, so a cutoff adds nothing;
- C-0113 and C-0114: within-problem declining versus problem-only constant submission hazard;
- C-0117 and C-0118: matched-cost mixtures or grading and accounting artefacts explain the gain.

The method candidate is C-0136, a cross-fitted cutoff restart with answer fallback. A long-shot alternative is C-0137, forcing a final answer at the cutoff.

**Part B (thread T06, C-0101: label-free training of Qwen3-4B on MathConstruct).** The fresh untrained screen E-0102 is queued or running. Competing hypotheses C-0124 to C-0129 separate changes in finish rate, finished-attempt precision and token use against a frozen policy class (non-thinking mode, forced-answer budgets). All are reasoning only.

**Part P (thread T07, C-0102: no-check proof generation).** Does a late finish predict invalid proofs (C-0120), and do thinking caps raise valid-proof yield per token? Validity is still unmeasured.
## Tried and dropped
The graveyard holds:
- Euler reduction menus and longer runtimes;
- operator or witness interventions and constraint compilation on MathConstruct;
- unidentifiable zero-inflated failure models;
- hint-adoption mixtures and provenance-gated hints;
- proof-refutation gates, donor-lemma recombination, single-hole repair and numerical-root hints;
- the infeasible Lean resource ladder.

In Part A, the exact-prefix branching design was dropped because it targeted a mechanism that is not identifiable and does not decide the policy. Stored-row diagnostics in threads T01, T02 and T04 were stopped for missing metadata.
## Open questions and next step
- **Part A.** We don't know yet whether failed Euler attempts stop early or run long, or whether late answers are less precise. The cheapest check is a 0-GPU recomputation on the stored E-0100 rows: failure kinds, late precision, the restart curve and the minimum detectable effect. A fresh, fully logged bank (about 8–12 GPU-hours) then scores every cutoff policy and the baselines on the same problems, with exception reruns charged.
- **Part B and Part P** proceed in their own threads on fresh, fully logged generation.

Infeasible, falsified and imprecise outcomes are kept apart throughout.
~~~

```threads
threads:
  - problem: C-0100
    key_hypothesis: C-0134
    key_solution: C-0136
    why: "Whether late Euler answers are less precise than a fresh attempt decides if a lower restart cutoff can win on accuracy and tokens at once, and it can be checked without new GPU work."
```

## Vote

- The next useful step is design (D) of two items:
  - (1) a 0-GPU computation on the stored fresh E-0100 rows: failure kinds by token position, within-problem late precision, the full restart curve with fallback, and the variance components for the MDE;
  - (2) one fresh, fully logged attempt bank, with exception reruns logged and charged, plus a PHP arm, run only if the computed MDE allows.
- Both test C-0134 and C-0135 directly and give C-0117 and C-0118 their full panel. No resumption instrument is needed.
- I propose parking C-0132: its window endpoint is superseded by the policy derivative, and external evidence lowers its prior.
- Priority stays high: this is the only positive Part A signal, and the next check costs no GPU.

```vote
next: D
focus: [C-0134, C-0135, C-0136, C-0113, C-0114, C-0117, C-0118]
reason: "Design a no-GPU recomputation on the stored fresh Euler RESTART rows (how failed attempts end, whether late answers are less precise than restarts, the full cutoff-restart curve and its detectable effect), then one fresh fully logged attempt bank that scores every cutoff policy against one attempt, ASC-2, short-1@2, DeepConf and PHP."
est_cost_gpu_h: 0
unresolved_fatal: []
kill: []
park: [C-0132]
kill_direction: false
exploration_exception: false
calibration_passed: null
split: []
priority: high
escalate: false
escalate_reason: ""
```

Sources:
- [Optimal speedup of Las Vegas algorithms (PDF)](https://cs.utexas.edu/~diz/Sub%20Websites/Research/optimal_speedup_of_las_vegas_algorithms.pdf)
- [Heavy-tailed phenomena in SAT and CSP (Cornell PDF)](https://www.cs.cornell.edu/gomes/pdf/2000_gomes_jar_phenomena.pdf)
- [Unpaywall record for doi:10.1023/A:1006314320276](https://unpaywall.org/10.1023%2FA%3A1006314320276)
- [It's the Problem, Not the Path (arXiv:2609.03436)](https://arxiv.org/pdf/2609.03436)
- [Reset and Discard (arXiv:2601.21522)](https://arxiv.org/abs/2601.21522)
- [Thinking Traps / TAAR (arXiv:2601.11940)](https://arxiv.org/abs/2601.11940)
- [Don't Overthink it (arXiv:2505.17813)](https://arxiv.org/abs/2505.17813v2)
- [Deep Think with Confidence (arXiv:2508.15260)](https://arxiv.org/abs/2508.15260)
- [Re² (arXiv:2603.07197)](https://arxiv.org/pdf/2603.07197)