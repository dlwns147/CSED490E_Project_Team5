# T05 · Stage P, final after review: restart-cutoff hypotheses for the Part A frontier (C-0100)

## Summary

This is the final Stage P output for thread T05. The thread owns C-0100, the open problem of whether a restart-style policy beats the accuracy–tokens frontier of measured baselines with gpt-oss-120b on Euler and MathConstruct, with no answer-time check.

The review raised eight issues. I accept all eight. One of them, the claim-ID repair, needed a further correction: the reviewer suggested starting at C-0138, but C-0138 to C-0142 already belong to thread T07, so the new claims start at C-0143.

Four things change from the draft:
- **Cost model.** The restart model now separates "has not submitted" from "is still running", and it includes the answer-fallback term.
- **Replay.** Replay is limited to completed-request boundaries on a fresh, fully logged attempt bank, checked against direct execution in a dry run.
- **No historical diagnostic.** The planned 0-GPU recomputation on stored E-0100 rows is dropped, because the latest directive allows fresh generation only.
- **Salvage.** Forced-answer salvage becomes a charged comparator arm, not a method claim.

I am confident in the corrected identities, which are reasoning checked against `poc/tir_submit.py`. I am not confident about any effect size. The next step is to design one fresh attempt bank on Euler and MathConstruct, of about 10–14 GPU-hours.

## Answers to the review

**Issue 1: the cost model charged terminated non-submitters as still running, and the accuracy prediction left out the fallback. Accepted.**
- The runner ends an attempt early in three ways: after more than three unsubmitted messages (`fin="stop"`), after 200 tool calls, or on an exception. [OBS:~/SJ/POSTECH/nlp/poc/tir_submit.py]
- The cost derivative must therefore use R(t) = P(H > t), where H is the actual termination point, not the non-submission probability.
- The fallback adds a term (Analysis §2).
- Accuracy and token predictions are now stated separately, at fixed grid cutoffs, as policy-level differences. They are no longer an interval-averaged derivative.

**Issue 2: exact replay at any cutoff is not established, and the historical rows cannot support it. Accepted.**
- The stored rows keep only aggregate `out_tokens`, `outs` truncated to 300 characters, and `codes` truncated to 3,000 characters, with no per-request token IDs. [OBS:~/SJ/POSTECH/nlp/poc/tir_submit.py]
- Replay is therefore defined only on a fresh bank, at completed-request boundaries.
- It covers only policies that stop at, or select among, unchanged trajectories. Prompt-changing arms (PHP, forced answer) are generated separately.
- **Known-answer test.** Each request is seeded `seed + calls`. A directly executed capped run on the same seed should therefore reproduce the bank's prefix token for token. The dry run checks this on 10 problems before anyone calls the replay exact. [INFER]

**Issue 3: the early-stop inference rests on second attempts that were selected by first-attempt failure, and a historical stage breaks the fresh-only directive. Accepted.**
- The arithmetic from E-0100 concerns second attempts that followed a failed first attempt. It does not establish how first attempts end, or that the restart curve is flat.
- The 2026-12-03 directive says "fresh generation only, no more stored-row diagnostics". [OBS:process/directives.md]
- Termination composition and late precision move into the fresh pilot. The early-stop hypothesis (now C-0145) predicts policy-level cutoff insensitivity, not a share of failures.
- MathConstruct stays in the bank with its own explicit decision (Analysis §4).

**Issue 4: the power argument borrowed the variance of a different contrast and suggested pooling reused rotations. Accepted.**
- The 1.6-point figure came from RESTART versus ONE, which is not the frontier endpoint.
- Rotations reuse the same executions, so they are not extra problem clusters. Adding OR problems would change the population.
- The design will compute 2.80·s_D/√n for each endpoint, with all rotations of a problem kept in one cluster, and with cutoff and mixture selection repeated inside the bootstrap.
- An underpowered endpoint is reported as imprecise or untested.

**Issue 5: capped ONE is missing as a pure stopping control. Accepted.**
- Capped ONE (one attempt stopped at the same boundary, with fallback) separates the value of stopping from the value of buying a second attempt.
- It is replayable from the same bank at no extra cost.
- The full frontier claim waits for the scoped panel: PHP, short-1@2, online DeepConf, ASC-2, PROV2, termination-triggered RESTART with the same fallback, and matched-cost mixtures.

**Issue 6: missing retry costs do not fix the direction of the corrected gain. Accepted.**
- The wrapper overwrites the usage of a failed run.
- When both tries fail, it returns an error row charged 0 tokens. So not every kept row is a selected success.
- C-0118 now predicts a differential correction, estimated on fresh rows that log both runs. The historical corrected utility stays unidentified.

**Issue 7: salvage left out its own cost, and an absolute 10% threshold cannot test a relative claim. Accepted.**
- The correct condition is ΔU = 100·(q_F − a_R) − 0.5·(k_F − k_R) on the same survivors.
- Here q_F and k_F are the forced answer's accuracy and cost, and a_R and k_R are the restart's.
- The extra answer request alone is not a methods contribution. Forced answering becomes a charged comparator arm.
- The draft's C-0137 is not added.
- The relevant prior work is *Dynamic Early Exit in Reasoning Models*, which the reviewer verified. It decides exits from the confidence of trial answers, which our comparator does not do.

**Issue 8: new IDs C-0133 to C-0137 collide with existing claims. Accepted, with a correction.**
- `knowledge/INDEX.md` already lists C-0138 to C-0142 (thread T07's proof claims), even though Run info gives C-0138 as the next free ID.
- New claims therefore start at C-0143:
  - C-0143: the E-0100 observation;
  - C-0144: late precision decline;
  - C-0145: early unsubmitted stops;
  - C-0146: the cross-fitted cutoff restart.
- Every reference below uses these IDs.

```response
- issue: "Restart cost model charged already-terminated non-submitters as still running and the accuracy prediction omitted the proposed answer fallback."
  decision: accept
  reason: "The runner ends attempts early after more than three unsubmitted messages, at 200 tool calls or on exceptions, so the cost derivative must use the still-running probability R(t)=P(H>t); the final model adds the fallback term and states accuracy and token predictions separately at fixed cutoffs."
- issue: "Exact arbitrary-cutoff replay is not established by the runner nor supported by the aggregate historical rows."
  decision: accept
  reason: "Stored rows keep only aggregate usage and truncated tool records, so replay is restricted to completed-request boundaries on a fresh bank with per-request token ids, finish reasons, submission events and fallback state, validated token-for-token against seeded direct capped execution in the dry run."
- issue: "Selected second-attempt arithmetic does not establish first-attempt early-stop prevalence, and a historical diagnostic stage conflicts with the fresh-generation directive."
  decision: accept
  reason: "The 2026-12-03 directive forbids further stored-row diagnostics; termination composition and late precision become diagnostics inside one fresh pilot, the early-stop hypothesis is restated as a policy-level cutoff-insensitivity prediction, and MathConstruct gets an explicit arm in the same bank."
- issue: "The frontier power argument borrowed uncertainty from the RESTART-versus-ONE contrast and suggested pooling reused rotations."
  decision: accept
  reason: "Rotations reuse executions and OR changes the population; each endpoint gets its own paired problem-clustered MDE with cutoff and mixture selection repeated inside the bootstrap, and underpowered endpoints are reported as imprecise."
- issue: "Capped ONE is missing as a direct stopping control and the panel does not yet support a frontier claim."
  decision: accept
  reason: "Capped ONE with the same fallback is free to replay from the same bank and separates the value of stopping from the value of buying a second attempt; the frontier claim waits for PHP, short-1@2, DeepConf, ASC-2, PROV2 and termination-triggered RESTART with identical fallback."
- issue: "Missing retry costs establish an accounting defect but not the direction of the corrected relative gain."
  decision: accept
  reason: "The wrapper overwrites failed-run usage and can return a zero-token error row after two failures, so C-0118 now predicts a differential correction estimated on fresh rows that log both runs, and historical corrected utility stays unidentified."
- issue: "Forced-answer salvage omitted its own request cost and used an absolute accuracy threshold unrelated to its comparative claim."
  decision: accept
  reason: "The correct condition is 100(q_F-a_R)-0.5(k_F-k_R)>0 on identical survivors; forced answering becomes a charged comparator arm, not a method claim, and the draft's salvage solution is not added to the ledger."
- issue: "Proposed new claim IDs C-0133 to C-0137 already belong to other claims."
  decision: accept
  reason: "Checking availability showed C-0138 to C-0142 are also taken by thread T07's proof claims, so the new claims use C-0143 to C-0146 and every reference is updated."
```

## Analysis

### 1. Why the branching design is replaced rather than repaired

The iteration-57 design branched continuations at 8k and 16k tokens from saved prefixes. It needed three things:
- a new resumption instrument;
- replay of tool cells;
- a separate variance pilot.

It aimed at a mechanism question: does the prefix deteriorate, or is the attempt of a fixed slow type? The earlier review showed that this question is not identified within attempts. [OBS:prev/synthesis.md]

A restart policy re-samples the same problem, so its value depends only on the within-problem distribution of an attempt's sample path, whatever produces that distribution. [INFER] The mechanism split therefore cannot change the policy value. The design is dropped, and the dropping is recorded in the notes of C-0113 (within-problem declining submission hazard).

### 2. Corrected two-attempt restart model

**Definitions**, for problem i and one attempt, with tokens in thousands:
- H = the actual termination point: submission, unsubmitted stop, call limit, error, or the 38k cap.
- R(t) = P(H > t), the probability the attempt is still running at t.
- F_s(t) = the probability of a submission by t, with density f_s.
- F_c(t) = the probability of a correct submission by t.
- q(t) = P(correct | submitted at t).
- ã = the probability that a fresh second attempt yields a correct answer, counting its own fallback when it does not submit.
- k = the second attempt's expected charged cost.
- e = the probability that the second attempt leaves no parsable answer at all.
- G(τ) = the probability that attempt 1 has not submitted by τ and its last non-empty answer at min(H, τ) is correct.

**Policy RESTART(τ):**
- Restart when attempt 1 ends without submitting, or when it reaches the completed-request boundary τ, whichever comes first.
- **Fallback precedence:** attempt 2's submission, then attempt 2's last non-empty answer, then attempt 1's last non-empty answer.

**Accuracy and cost:**
- A(τ) = F_c(τ) + (1 − F_s(τ))·ã + e·G(τ)
- K(τ) = E[min(H, τ)] + (1 − F_s(τ))·k

**Derivatives,** where densities exist:
- A′(τ) = f_s(τ)·(q(τ) − ã) + e·G′(τ)
- K′(τ) = R(τ) − f_s(τ)·k

[INFER] Three consequences follow:
- Lowering the cutoff raises accuracy only where late submissions are less precise than a fresh attempt's success including its fallback, up to the attempt-1 fallback term. The shape of the submission hazard alone does not decide this.
- Lowering the cutoff saves tokens only where the still-running mass R(τ) exceeds f_s(τ)·k. Attempts that have already terminated cost nothing more, which was the reviewer's correction.
- **Under the strong form of C-0114** (constant within-problem hazard and constant precision q), a fresh attempt succeeds with probability below q, because it can terminate without submitting. A′ is then positive apart from the fallback term, and a lower cutoff can only buy tokens.

**Predictions** are made at a fixed grid τ ∈ {8k, 16k, 24k, 38k} as policy-level paired differences: A(τ) − A(38k) and K(τ) − K(38k), each with its own interval. A sign on one interval says nothing about pointwise derivatives.

**Classical restart theory.** This is the classical cutoff-restart setting:
- Luby et al. derive optimal fixed cutoffs for Las Vegas algorithms. [FACT:doi:10.1016/0020-0190(93)90029-9]
- Gomes et al. show that rapid restarts remove heavy-tailed runtimes. [FACT:doi:10.1023/A:1006314320276]

Our setting departs in three ways: answers can be wrong (the precision term), there are at most two attempts, and attempts can end early without succeeding (R ≠ 1 − F_s). [INFER]

### 3. Replay instrument (fresh bank only)

In the runner, the token budget enters generation only through `max_tokens = min(CAP − used, ctx − len(ids))`. The prompt never states a budget, and the nudges and the call limit depend on counts. [OBS:~/SJ/POSTECH/nlp/poc/tir_submit.py]

So stopping at a completed-request boundary is a deterministic function of the logged trajectory. [INFER] That makes the following replayable from K complete independent attempts per problem:
- ONE and capped ONE;
- RESTART(τ) and C-0146;
- short-1@2 under a stated cancellation and overshoot convention;
- ASC-2;
- online DeepConf, if logprobs are logged.

PHP and forced answering change the prompt, so they are generated as separate arms. The bank logs, for each request: token IDs, finish reason, usage, submission events and fallback state. It also logs both retry runs, charged.

### 4. What the earlier records suggest (descriptive only, not a stage)

E-0100 was an unaudited run on fresh Euler seeds 21–26 (170 problems × 6 cyclic rotations). [OBS:host/rloop/experiments/E-0100/results/jobs/score_20261202192942.log]

| Policy | What it does | Accuracy | Mean tokens |
|---|---|---|---|
| ONE | one attempt | 50.7% | 10.53k |
| RESTART | second attempt only if the first ends without submitting | 53.3% | 14.28k |
| ASC-2 | stop when two answers agree, otherwise buy a third | 54.1% | 27.09k |
| ALWAYS-SHORTER | always take two attempts and keep the shorter answer | 51.9% | 21.06k |

Reading of these numbers:
- RESTART lies about 1.8 points above the straight line between ONE and ASC-2 at its own cost. This is unaudited. [INFER]
- The panel is incomplete: no PHP, short-m@k or DeepConf.
- Retry costs are not charged.
- RESTART scored "no completion" as wrong, while ONE kept fallback answers. [OBS:~/SJ/POSTECH/nlp/poc/restart_confirm.py]
- The second attempts averaged about 15.8k tokens while 57% of them did not submit. This hints that unsubmitted attempts often stop before the cap. As the reviewer noted, those second attempts were selected by first-attempt failure, so this only motivates C-0145 and does not test it. [INFER]

**MathConstruct decision.** MathConstruct gets an arm in the same bank, using the standard S0 prompt (E-0101 used the OWN-EF prompt).
- A short mean attempt length (about 5k tokens) does not rule out a costly tail.
- CHARTER §7 needs two problem families anyway.

### 5. External evidence

*It's the Problem, Not the Path* found that continuation beat matched-budget restart in 9 of 9 testable comparisons, on 89 MATH problems with two small models. Within-problem early signals carried no information beyond difficulty. [FACT:arXiv:2609.03436]

Limits of that evidence:
- It is a selected small-model cohort, without tools.
- It is not a test of our policy.

It lowers the prior for C-0132 (late restart beats continuing) and supports the within-problem framing. [INFER]

Other related work:
- **TAAR** detects traps with a trained detector. [FACT:arXiv:2601.11940]
- **Re²** learns re-solving by reinforcement learning. [FACT:arXiv:2603.07197]
- **ReD** restarts across tasks and needs a verifier. [FACT:arXiv:2601.21522]

**Delta.** None of these evaluates a no-check, tool-integrated, precision-aware two-attempt cutoff. The delta is modest. [INFER]

**Cross-thread note.** Thread T07's C-0138, a dev-selected restart cutoff for proofs, uses the same replay logic on proofs. The instrument validation here should be shared with T07.

### 6. Competing hypotheses for C-0100

| Hypothesis | Mechanism | Unique prediction | Falsified by | Prior |
|---|---|---|---|---|
| C-0144: late precision decline (new) | Within problems, submissions after 16k tokens are less precise than a fresh attempt with fallback | A(16k) − A(38k) > 0 on Euler, with tokens also lower | A(16k) − A(38k) has a lower bound ≥ 0 at adequate power | Moderate. Supported indirectly by C-0054 (on MathConstruct, the shorter of two disagreeing attempts was correct 66.1% of the time); imprecise on Euler |
| C-0145: early unsubmitted stops (new, the boring runner explanation) | Most non-submission is a stop after nudges, the call limit or an error, not running to the cap | The cutoff curve is flat: \|A(16k) − A(38k)\| < 0.5 points and \|K(16k) − K(38k)\| < 1k tokens | Either difference lies outside those bands | Moderate. Reasoning only |
| C-0113 | Within-problem declining submission hazard | Within-problem hazard declines over complete independent attempts | Flat within-problem hazard | Moderate-low [FACT:arXiv:2609.03436] |
| C-0114 | Problem-only constant hazard | Pooled hazard declines while the within-problem hazard is flat; A(τ) does not decrease in τ apart from fallback | Within-problem hazard is not flat | Moderate |
| C-0118 | Grading or accounting artefact | The differential correction moves the gap | Corrected gap lower bound > 0 with reconciled usage | Moderate |
| C-0117 | Matched-cost baseline mixtures explain the gain | Frontier gap g ≤ 0 against the full panel | g lower bound > 0 | Moderate |

**Discrimination table.** Every measurement comes from one fresh bank.

| | M1: termination-cause table by token position | M2: A(τ) − A(38k) and K(τ) − K(38k) | M3: within-problem vs pooled hazard | M4: differential retry and grading correction | M5: gap against the full panel |
|---|---|---|---|---|---|
| C-0144 | — | **A up and K down at 16k** | either | — | — |
| C-0145 | **mostly stop, calls or error before 16k** | **flat** | — | — | — |
| C-0113 | — | — | within-problem declines | — | — |
| C-0114 | — | A does not decrease in τ | pooled declines, within-problem flat | — | — |
| C-0118 | — | — | — | the gap shifts | — |
| C-0117 | — | — | — | — | g ≤ 0 |

**Most informative per GPU-hour:** M1 and M2 together, from the same fresh Euler bank. Its token-for-token known-answer test also validates the replay instrument for T07.

### 7. Solutions

**C-0146: cross-fitted cutoff restart with fallback (minimal change).**
- **Policy.** Choose τ* by cross-fitting over problem folds from {8k, 12k, 16k, 24k, 38k}, restart at the boundary, and apply the fallback precedence of §2.
- **Why it could work.** If C-0144 holds, the A′ identity makes the gain possible.
- **Comparators:**
  - capped ONE (stopping alone);
  - termination-triggered RESTART with the identical fallback (fallback alone);
  - the scoped panel and its matched-cost mixtures.
- **Trivial fakes:** the fallback alone, and τ chosen on evaluation rows. The comparators above and the cross-fitting remove both.
- **Cheapest kill:** M2 shows no τ < 38k with A higher and K lower.
- **Plausible effect:** about 1–2 points. This is speculation, and it may sit near the endpoint's MDE, which must be computed in stage D.

**Forced answering at τ (comparator only).** It is charged in full and tested with ΔU = 100·(q_F − a_R) − 0.5·(k_F − k_R) on identical survivors. Prior work is *Dynamic Early Exit in Reasoning Models*. [FACT:arXiv:2504.15895]

**Dropped:**
- the exact-prefix branching design (not identified, and not needed for the policy);
- Luby-style universal restart sequences with three or more attempts (Euler is limited by accuracy, not time);
- C-0132's window test as a primary endpoint (proposed for parking);
- the stored-row recomputation stage (forbidden by the directive).

## Open questions

- **How failed Euler attempts end, and whether late answers are less precise.** We don't know yet. M1 and M2 on the fresh bank answer both.
- **Whether replay is exact.** We don't know yet. A seeded direct-capped re-run on 10 problems in the dry run answers it, at under 1 GPU-hour.
- **Whether the frontier endpoint is powered.** We don't know yet. In stage D, compute the endpoint-specific MDE from the dry-run variance. If it is too large, keep the run at pilot tier and make no confirm claim.
- **MathConstruct.** The tail behaviour under the S0 prompt is unknown. It is measured in the same bank.

## Ranked shortlist

1. **C-0144 (late precision decline).** The only route to a cutoff that wins on both accuracy and tokens. Decided by M2.
2. **C-0145 (early unsubmitted stops).** The boring explanation that would make every cutoff variant moot. Decided by the same bank.
3. **C-0146 (cross-fitted cutoff restart).** The method candidate. Fully replayable, with capped ONE and identical-fallback RESTART as controls.
4. **C-0117 and C-0118 (mixtures and artefacts).** Required before any frontier claim.
5. **C-0113 and C-0114 (hazard shape).** Secondary to the policy question, and estimated from the same bank.

## Knowledge updates

```claims-jsonl
{"op":"add","id":"C-0143","kind":"observation","title":"E-0100 Euler RESTART records (unaudited)","statement":"In the unaudited E-0100 run on fresh Euler seeds 21-26 with gpt-oss-120b (170 problems, 6 cyclic rotations reusing executions), 242 of 1,020 first attempts and 138 of the 242 second attempts ended without a submission; ONE scored 50.7% at 10.53 thousand tokens, termination-triggered RESTART 53.3% at 14.28 thousand, ASC-2 54.1% at 27.09 thousand and ALWAYS-SHORTER 51.9% at 21.06 thousand, with RESTART scoring no-completion as wrong while ONE kept fallback answers, and with usage of failed exception runs overwritten rather than charged.","status":"observed","evidence":[{"type":"log","ref":"host/rloop/experiments/E-0100/results/jobs/score_20261202192942.log"}],"parents":["C-0100"],"predictions":[],"falsified_by":"","source":"A"}
{"op":"add","id":"C-0144","kind":"hypothesis","title":"Late Euler submissions less precise than restarts","statement":"On Euler with gpt-oss-120b in the standard no-check setting, submissions made after 16,000 generated tokens are correct less often than a fresh second attempt yields a correct answer including its fallback, so a two-attempt restart at the 16,000-token request boundary has higher accuracy and lower fully charged tokens than the same policy at the 38,000-token cap.","status":"hypothesized","evidence":[],"parents":["C-0100"],"predictions":["On a fresh fully logged Euler bank replayed at completed-request boundaries, the paired problem-clustered 95% interval for accuracy at the 16,000-token cutoff minus accuracy at 38,000 lies above zero and the interval for the token difference lies below zero, each reported separately."],"falsified_by":"A problem-clustered 95% interval for the accuracy difference between the 16,000-token and 38,000-token restart cutoffs with lower bound at or above zero is not what is predicted; an upper bound at or below zero, at an endpoint-specific MDE below 2 accuracy points, rejects the hypothesis, and an interval spanning zero is imprecise.","source":"A"}
{"op":"add","id":"C-0145","kind":"hypothesis","title":"Early unsubmitted stops make cutoffs irrelevant","statement":"On Euler with gpt-oss-120b in the standard no-check setting, most first attempts that fail to submit terminate before 16,000 generated tokens by stopping after the runner's unsubmitted-message nudges, by the 200-call limit or by an error, rather than by running to the 38,000-token cap, so moving the restart cutoff between 16,000 and 38,000 tokens changes neither accuracy nor tokens materially.","status":"hypothesized","evidence":[{"type":"reasoning","ref":"Unaudited E-0100 second attempts after a failed first attempt averaged about 15.8 thousand tokens although 57% did not submit; these attempts are selected by first-attempt failure, so this motivates but does not test the claim."}],"parents":["C-0100","C-0143"],"predictions":["On a fresh fully logged Euler bank, the 95% intervals for restart accuracy at 16,000 minus at 38,000 tokens lie within plus or minus 0.5 points and for mean charged tokens within plus or minus 1 thousand tokens, and the termination-cause table shows most non-submitting first attempts ending before 16,000 tokens by stop, call limit or error."],"falsified_by":"A 95% interval for the 16,000-versus-38,000 restart accuracy difference or token difference that lies entirely outside the plus or minus 0.5-point or plus or minus 1-thousand-token band rejects it; intervals overlapping the band edges are imprecise.","source":"A"}
{"op":"add","id":"C-0146","kind":"solution","title":"Cross-fitted cutoff restart with answer fallback","statement":"On Euler and MathConstruct with gpt-oss-120b in the standard no-check setting, a two-attempt policy that restarts at a completed-request cutoff chosen by cross-fitting over problem folds from 8,000 to 38,000 generated tokens, or immediately after an unsubmitted termination, and answers with attempt 2's submission, else attempt 2's last non-empty answer, else attempt 1's last non-empty answer, reaches higher accuracy at no more fully charged tokens than both capped single-attempt ONE and termination-triggered RESTART with the identical fallback, and lies above the matched-cost mixture frontier of ONE, ASC-2, short-1@2, online DeepConf, PROV2 and PHP.","status":"hypothesized","evidence":[],"parents":["C-0100","C-0144"],"predictions":["On a fresh fully logged bank replayed at completed-request boundaries, with cutoff and mixture selection repeated inside a problem-clustered paired bootstrap, the held-out accuracy difference against RESTART with identical fallback has a 95% lower bound above zero with a token-difference upper bound at or below zero, and the frontier gap against the full measured panel has a 95% lower bound above zero, in each family separately."],"falsified_by":"A 95% upper bound at or below zero for the held-out accuracy difference against RESTART with identical fallback, or for the frontier gap against the full panel, rejects it in that family; intervals spanning zero or endpoints whose computed MDE exceeds the plausible 1-2 point effect are reported as imprecise or untested.","source":"A"}
{"op":"update","id":"C-0113","status":"hypothesized","notes":"Iteration 64 (final): the exact-prefix branching design is dropped because the prefix-deterioration versus fixed-attempt-type split is not identified within attempts and does not change the value of a restart policy, which depends only on the within-problem distribution of attempt sample paths; the within-problem hazard is to be estimated from several complete independent fresh attempts per problem, with termination (submission, unsubmitted stop, call limit, error, cap) distinguished from submission. For a two-attempt restart the accuracy effect of the cutoff is governed by late precision relative to a fresh attempt with fallback (C-0144), not by the hazard alone."}
{"op":"update","id":"C-0114","status":"hypothesized","notes":"Iteration 64 (final): under a constant within-problem submission hazard with constant precision, a fresh attempt that can terminate without submitting succeeds less often than late submissions, so a two-attempt restart's accuracy is nondecreasing in the cutoff apart from the attempt-1 fallback term and lowering the cutoff can only buy tokens; tested with C-0113 by within-problem versus pooled hazard on a fresh fully logged Euler bank."}
{"op":"update","id":"C-0132","status":"hypothesized","notes":"Iteration 64 (final): proposed for parking, not falsified. Its fixed 8,000-token window endpoint ignores value beyond the window and is superseded by policy-level cutoff differences A(tau)-A(38k) and K(tau)-K(38k) and by the cross-fitted cutoff restart C-0146; arXiv:2609.03436 found continuation beating matched-budget restart in 9 of 9 testable comparisons for a selected small-model MATH cohort without tools, relevant but not a direct test."}
{"op":"update","id":"C-0117","status":"hypothesized","notes":"Iteration 64 (final): on unaudited E-0100 Euler records RESTART (53.3% at 14.28 thousand tokens) lies about 1.8 points above the ONE-to-ASC-2 line at its cost, but the panel lacks PHP, short-1@2 and DeepConf, RESTART scored no-completion as wrong, and the earlier 1.6-point MDE belongs to the RESTART-versus-ONE contrast, not the frontier gap; the frontier gap needs its own problem-clustered MDE with mixture selection inside the bootstrap, rotations kept as one cluster, and capped ONE plus identical-fallback RESTART as controls."}
{"op":"update","id":"C-0118","status":"hypothesized","notes":"Iteration 64 (final): poc/tir_submit.py re-runs solve after an exception and overwrites the failed run's usage, and returns a zero-token error row when both tries fail, so kept rows are not uniformly selected successes and omitted costs need not shrink the relative gain unless they differ between arms; the differential correction is to be estimated on fresh rows that log and charge both runs, while historical corrected utility stays unidentified."}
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
{"id":"arXiv:2504.15895","title":"Dynamic Early Exit in Reasoning Models"}
```

```matrix-csv
arXiv:2609.03436,"It's the Problem, Not the Path: Budget and Difficulty Confounds in LLM Reasoning Trajectories","89 MATH problems x two small open models; truncation probes vs from-scratch restarts","matched total generated-token budget; difficulty-controlled test","prefix value is rare; continuation beats restart when budget permits (9/9 testable); early signals uninformative beyond difficulty","measurement study with restart counterfactuals","small models, no tools, short traces, selected cohort","closest direct evidence on restart vs continuation; lowers prior for C-0132; supports within-problem framing of C-0113/C-0114"
arXiv:2601.21522,"More Bang for the Buck: Improving the Inference of Large Language Models at a Fixed Budget using Reset and Discard (ReD)","verifiable tasks; coverage at fixed cost","a verifier identifies solved tasks","restart principle across tasks raises coverage per cost","theory plus benchmarks","needs a check; coverage objective","with-check comparator only for C-0146"
doi:10.1016/0020-0190(93)90029-9,"Optimal speedup of Las Vegas algorithms","randomized algorithms with runtime distribution","success recognisable; unlimited restarts","fixed cutoff optimal for known distribution","theory","no wrong answers, no attempt limit, no early unsuccessful termination","classical basis; C-0146 adds precision, a two-attempt limit and early unsuccessful termination"
doi:10.1023/A:1006314320276,"Heavy-Tailed Phenomena in Satisfiability and Constraint Satisfaction Problems","backtrack search on SAT/CSP","heavy-tailed runtimes from randomisation","rapid restarts remove heavy tails","empirical","runtime-only objective; verifiable solutions","mechanism analogue for C-0113"
arXiv:2504.15895,"Dynamic Early Exit in Reasoning Models","long-CoT reasoning models; early exit","trial answers' confidence indicates readiness","exit when trial-answer confidence is high","empirical","needs trial-answer generation, charged","prior work for the forced-answer comparator at a cutoff; our comparator uses no confidence trial"
```

## Parking lot

- **A TAAR-style trained trap detector** (arXiv:2601.11940). It overlaps with Part B. Revisit only if C-0144 shows a late-precision effect that a prefix signal could target.
- **A PHP-hinted restart** (C-0116). It stays tied to the main thread's question C-0085, hinted versus fresh second attempts.

~~~brief
**What changed.** The restart line now rests on one fresh, fully logged bank of independent attempts instead of a fragile "resume from a saved state" instrument, and the corrected model separates attempts that are still running from attempts that ended without answering.
**Question.** Can abandoning a long Euler or MathConstruct attempt at a token cutoff and starting fresh beat one attempt and other measured baselines on the accuracy–tokens trade-off, with no answer-time check?
**Result.** A two-attempt restart model shows that a lower cutoff raises accuracy only if late answers are right less often than a fresh attempt (including its fallback answer). It saves tokens only while many attempts are still running. Two rival hypotheses: late answers are less precise (C-0144), or most failures are early stops without submitting, so the cutoff hardly matters (C-0145). The method candidate is a cutoff chosen by cross-fitting, with a fixed answer fallback (C-0146). It is tested against capped single attempts and against the existing restart rule with the same fallback.
**Why we think so.** Reasoning only, checked against the solver code. An earlier unaudited run (E-0100) put the existing restart rule about 1.8 accuracy points above the line between one attempt and ASC-2 (stop when two answers agree, otherwise buy a third). A verified 2026 paper found that continuing usually beats restarting on small models.
**What would prove it wrong.** Restart accuracy at a 16,000-token cutoff no higher than at the 38,000-token cap, or a flat curve across cutoffs.
**Disagreements.** None left: all eight review points were accepted.
**Next.** Design stage: one fresh Euler and MathConstruct attempt bank of about 10–14 GPU-hours, with a dry run that checks replay against direct runs.
~~~

~~~research-md
# Efficient mathematics without answer-time checks — research overview
## Problem
The project seeks methods that keep or raise accuracy on mathematical computation and proofs while reducing cost. There are three parts: Part A (inference-time answering), Part B (reinforcement-learning training) and Part P (hard natural-language proofs). In the standard setting nothing checks an answer at answer time: no external verifier, no self-built test and no model judging. Accuracy is measured offline. Results are reported as accuracy, fully charged tokens, active-parameter tokens and the secondary utility U = 100·accuracy − 0.5·thousands of tokens, always next to measured baselines.
## What is established
- **C-0042 (stored hindsight opportunity).** The audited experiment E-0035 shows sizeable hindsight headroom over fixed baselines on Euler, word problems and MathConstruct. It is an opportunity, not an implementable policy.
- **C-0054 (the shorter attempt tends to be correct).** In the audited E-0040 on MathConstruct, the shorter of two disagreeing gpt-oss-120b attempts was correct 66.1% of the time, against 50% chance.
- **C-0058 (token-gated keep-the-shorter selection).** It met its efficiency criterion on MathConstruct (audited E-0047). It falls back to one attempt on Euler and word problems.
- **C-0031.** On corrected word-problem evaluation, hint prompting showed no utility advantage over agreement sampling (audited E-0026).
- **C-0002.** The stored Lean baseline solved 17 of 120 G1 statements and 0 of 116 G2 statements.
- **Verified papers:**
  - shorter thinking chains are preferred for final-answer math (arXiv:2505.17813);
  - continuing beats restarting at a matched budget for small models on school-level math (arXiv:2609.03436);
  - fixed-cutoff restarts are optimal for randomized algorithms whose success is recognisable (Luby et al. 1993).
## Current hypotheses
**Part A (thread T05, C-0100: restart policies on the inference-time frontier).** The unaudited fresh run E-0100 (C-0143) recorded:
- the existing restart rule at 53.3% accuracy for 14.28 thousand tokens;
- one attempt at 50.7% for 10.53 thousand tokens;
- ASC-2 (stop when two answers agree, otherwise buy a third) at 54.1% for 27.09 thousand tokens.

That is about 1.8 points above the line between one attempt and ASC-2. It is not audited, the baseline panel is incomplete, and failed-run costs were not charged.

The solver never states the budget, so any stop-or-restart rule at completed-request boundaries can be scored by replaying complete independent attempts from a fresh, fully logged bank. The replay is validated against direct runs in a dry run. A two-attempt model shows that a lower cutoff raises accuracy only if late answers are less precise than a fresh attempt with its fallback. It saves tokens only while attempts are still running. Live hypotheses, all reasoning only:
- C-0144: late Euler answers are less precise than restarts;
- C-0145: most failures are early stops without submitting, so the cutoff hardly matters;
- C-0113 and C-0114: within-problem declining versus problem-only constant submission hazard;
- C-0117 and C-0118: matched-cost mixtures or differential grading and accounting errors explain the gain.

The method candidate is C-0146, a cross-fitted cutoff restart with a fixed answer fallback. It is compared with capped single attempts, the existing restart rule with the same fallback, Progressive-Hint Prompting (PHP), short-1@2, DeepConf, ASC-2 and PROV2. Forced answering at the cutoff is a charged comparator only.

**Part B (thread T06, C-0101: label-free training of Qwen3-4B on MathConstruct).** The fresh untrained screen E-0102 is running. Hypotheses C-0124 to C-0129 (reasoning only) cover finish-only and shortness rewards, early forced answering, a frozen-policy null, shuffled-reward controls and the continuation of capped attempts.

**Part P (thread T07, C-0102: no-check proof generation).** The lead candidate is C-0138, restart at a cutoff chosen on half the problems. It uses the same replay logic as Part A. Rivals:
- C-0140: lower reasoning effort is just as good;
- C-0141: a gpt-oss-20b-first cascade.

No proof from our own generator has been graded yet.
## Tried and dropped
The graveyard holds:
- Euler reduction menus and longer runtimes;
- operator or witness interventions and constraint compilation on MathConstruct;
- unidentifiable zero-inflated failure models;
- hint-adoption mixtures and provenance-gated hints;
- proof-refutation gates, donor-lemma recombination, single-hole repair and numerical-root hints;
- the infeasible Lean resource ladder.

Part A dropped exact-prefix branching, because it targeted a mechanism that is not identifiable and does not decide the policy. It also dropped further stored-row recomputation, because stored rows lack per-request tokens and retry costs. C-0132 (restart beats continuing over a fixed window) is proposed for parking. The stored-row diagnostics in threads T01, T02 and T04 were stopped for missing metadata.
## Open questions and next step
- **Part A.** We don't know yet whether failed Euler attempts stop early or run long, whether late answers are less precise, or whether replay matches direct runs. The next step is to design one fresh, fully logged bank on Euler and MathConstruct, of about 10–14 GPU-hours. It has a 10-problem replay check, an endpoint-specific minimum detectable effect for each comparison, and every retry charged.
- **Part B and Part P** proceed in their own threads on fresh generation.

Infeasible, falsified and imprecise outcomes are kept apart throughout.
~~~

```threads
threads:
  - problem: C-0100
    key_hypothesis: C-0144
    key_solution: C-0146
    why: "Whether late Euler answers are less precise than a fresh attempt decides if a lower restart cutoff can win on accuracy and tokens at once; one fresh logged bank answers it."
```

## Vote

- All review issues are accepted, so the thread can move to design.
- The design is one fresh, fully logged attempt bank on Euler and MathConstruct:
  - independent attempts per problem;
  - per-request logging and both retry runs charged;
  - separately generated PHP and forced-answer arms;
  - a 10-problem replay-versus-direct check.
- Every cutoff policy, capped ONE and the replayable baselines then come from the same rows.
- The design must compute an endpoint-specific MDE from dry-run variance before the main run.
- No stored-row stage is planned, per the directive.
- C-0132 is parked because its window endpoint is superseded by the policy-level cutoff differences.
- Priority stays high: this is Part A's only positive signal, and the replay instrument also serves thread T07.

```vote
next: D
focus: [C-0144, C-0145, C-0146, C-0117, C-0118, C-0113, C-0114]
reason: "Design one fresh, fully logged Euler and MathConstruct attempt bank (about 10-14 GPU-hours, with a replay-versus-direct dry run) that measures whether late answers are less precise than restarts, how failed attempts end, and whether a cross-fitted restart cutoff beats capped single attempts, the existing restart rule and the measured baseline panel."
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