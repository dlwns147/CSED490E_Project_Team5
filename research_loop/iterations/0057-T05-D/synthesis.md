# T05 · Stage D (final) — Euler prefix branching and MathConstruct RESTART pilot, revised after review

## Summary

The reviewer rejected my draft and I accept the core of every objection. I now see the draft's mechanism claim (prefix-carried runaway state) as unidentified. Three things in it did not hold up:
- The within-attempt contrast W cannot separate a worsening prefix from a fixed attempt type revealed by the continuation.
- A constant hazard does not make the residual submission probability equal across landmarks once competing terminations exist.
- Neither design had a computed power gate, and the Euler design assumed an instrument that has not been shown to resume correctly.

The final version replaces the mechanism claim with a narrower and more useful design. The Euler experiment now has three pieces:
- **Landmarks and gates:** it branches at completed-message boundaries and passes through a dry run, a 20-problem variance pilot and a computed gate before production.
- **Descriptive contrast:** it reports the within-problem contrast C as a descriptive "residual submission probability" contrast, with mutually exclusive decisions.
- **Actionable test:** it adds a test of fresh restart versus continuation at 16k generated tokens, on the same eligible attempts, scored on charged utility over an equal extra budget.

The MathConstruct pilot now estimates the corrected utility gap directly. It stops without running if its computed MDE exceeds the plausible effect. I am confident in the corrected logic, since the reviewer's counterexamples are right. I do not know whether either experiment is powered until the in-run gates compute it. Both can end as "infeasible as powered", and I have written that as a legitimate outcome.

## Response to the review

| # | Reviewer's issue | Decision | What changes |
|---|---|---|---|
| 1 | The C-0118 rule can refute the artifact explanation while the corrected gap is imprecise, and historical retry costs are unbounded | accept | The corrected gap G_val is estimated directly with paired problem-cluster resampling and the grading-audit uncertainty propagated into it. The artifact explanation counts as refuted only when the lower bound of G_val is above 0 and accounting is bounded. The historical E-0100 label audit is dropped. Euler utility is underpowered, so Euler decides only the accuracy component. |
| 2 | W does not separate prefix deterioration from latent attempt heterogeneity | accept | The old C-0132 is withdrawn. W is descriptive only. A restart-versus-continue test on the same late-prefix population replaces it. |
| 3 | A constant hazard does not imply equal prefix-level probabilities under competing terminations; the decision rules overlap | alternative | The endpoint is renamed residual submission probability. Cause-specific incidence is reported, and a bridge condition (below 2% non-submit terminations) allows hazard language. Decisions are mutually exclusive. C-0114 needs separate pooled-decline evidence. |
| 4 | Exact-prefix branching is not demonstrated | accept | Landmarks are completed-message boundaries, with fixtures and exact-reconstruction tests before production. Mismatched replays leave the primary estimand. |
| 5 | No computed power gate; the MathConstruct design permits running despite underpower | alternative | A 5-problem dry run cannot give variance components. I add a 20-problem (Euler) and 25%-of-clusters (MathConstruct) variance pilot, retained in the analysis, and a registered gate. Underpowered means do not run. |
| 6 | Runtime-based partial completion and escalation break the population | accept | The manifest is frozen to fit the budget, and K is fixed before launch. An interrupted run is infeasible for the registered analysis. |

## Analysis

### What the experiment can and cannot identify

Let a be an Euler attempt (gpt-oss-120b with the Python tool) that is still running at a landmark. Define its **residual submission probability** (RSP) as the probability that a fresh continuation from the attempt's exact state calls `submit` within the next Δ = 8,000 generated tokens. This is a cumulative incidence. Stopping after repeated unsubmitted-answer nudges, hitting the 200-call limit and errors all count as non-submission, so RSP is the policy-relevant quantity. [INFER]

The reviewer's counterexample shows what RSP cannot do. Suppose attempts have a fixed fast or slow type and the type is only revealed by the continuation. Then survivors at 16k are enriched for slow types by selection, while a resampled continuation from the same attempt's 8k prefix is not selected. So a lower RSP at 16k than at 8k can occur with no deterioration of any attempt. Pairing within attempt does not remove this. W is therefore reported as "the difference in continuation prospects between selected prefixes of the same attempts", with no mechanism assigned. [INFER]

Competing terminations also confound hazard language. With constant submission hazard λ_i and a termination hazard μ_a(t) that grows as call and nudge budgets are used up:

p_a(t) = ∫₀^Δ λ_i · exp[−λ_i·u − ∫₀^u μ_a(t+v) dv] du

This decreases with elapsed time even for constant λ_i. [INFER] The window ends at about 16k + 8k = 24k generated tokens, below the 38k token cap, so the cap should not bind. The nudge and call limits can. The design therefore records and reports cause-specific outcomes. It allows hazard-level wording only under a stated bridge condition (below).

**The three comparisons that remain:**
1. **C, the within-problem contrast.** Between the first completed-message boundary after 8k and the one after 16k, the problem-averaged RSP difference. C < 0 means RSP falls within problems for the survivors. This is evidence against the strong form of C-0114 (a problem-only hazard). It is not evidence of a mechanism. C_pool is the same contrast ignoring problem identity. The difference C_pool − C is the composition effect between problems.
2. **ΔU_win, the actionable test.** For each eligible attempt at the 16k landmark, compare continuing it with abandoning it for a fresh attempt, each given an extra Δ = 8,000 generated tokens:
   - Continue arm: the 4 branches from the attempt's own state.
   - Restart arm: the first 8,000 tokens of the problem's other base attempts (leave-this-attempt-out), which are independent draws.
   - Metric: ΔU_win = 100·(P_restart(correct submission in window) − P_continue(correct submission in window)) − 0.5·(E[K_restart] − E[K_continue]), with K the thousands of tokens charged in the window.

   The sunk 16k tokens are identical in both arms. This screens an actionable policy without assuming a mechanism. It ignores what happens beyond the window, so it is a screen and not a full policy test. [INFER]
3. **Full-policy frontier from the same rows (secondary).** RESTART-16k abandons attempt 1 at the first boundary after 16k generated tokens if it has not submitted, then uses a fresh attempt up to the 38k cap. It is compared with ONE, RESTART (E-0100's rule, with the same 38k first-attempt cap) and the matched-cost mixtures, with every request charged. It is computed from the base attempts only (no branches). It is descriptive.

**Declared design parameters** (choices, not measured values):
- Equivalence band for C: ±0.06.
- Smallest effect of interest (SESOI) for C: −0.12. This equals a late-to-early hazard ratio κ = 2/3 at an early RSP of 0.45, through p(t2) ≈ 1 − (1 − p(t1))^κ.
- SESOI for ΔU_win: 5 U. If RSP falls by 0.12 and about half of submissions are correct (E-0100's ONE accuracy is 50.7%), the correct-submission difference is about 0.06, i.e. 6 U before the small cost difference. This is a target, not an expected value. [INFER]

**Decision categories for any contrast with interval [L, U] and band ±b** (mutually exclusive and exhaustive), applied in this order:
1. **Equivalent.** The interval lies inside [−b, b]. It supports only "no practically important contrast at these landmarks", even if it excludes 0.
2. **Decline.** U < −b.
3. **Rise.** L > b.
4. **Imprecise.** Everything else. If the interval excludes 0 but straddles a band edge, the report says "detectable but not shown practically important".

### C-0118: the corrected gap is estimated directly

On the same fresh rows:
- Legacy scoring reproduces the recorded convention: failed executions' usage discarded, legacy grader.
- Validated scoring charges every request, including failed executions and retries, and applies audited grading.
- G_rec and G_val are the utility gaps under the two scorings. B = G_rec − G_val is the paired correction.
- The uncertainty comes from paired problem-cluster resampling over problems and over the grading-audit sampling frame. Audited-disagreement cases are inspected in full. Agreement cases are probability-sampled at 10%, and un-inspected cases enter through worst-case bounds in the lower and upper bounds.

The historical E-0100 gap cannot be corrected. The inspected runner (`poc/tir_submit.py`) discards the usage of a failed execution when it retries: on an exception the retry loop sets `out_tokens` to 0 and runs `solve` again. So the omitted cost in E-0100 is unidentified. [OBS:~/SJ/POSTECH/nlp/poc/tir_submit.py] Historical Euler stays unresolved. The fresh logged data are the primary test. [INFER]

**Euler's utility gap is underpowered, and I say so plainly.**
- E-0100's recorded accuracy gap is +2.65 points with a bootstrap SE of about 0.57 points, so its MDE is about 1.6 accuracy points.
- Its recorded utility gap is only about +0.78 U (100 × 0.0265 − 0.5 × 3.75). The utility SE is not above 0.57 × 100 / 100 = 0.57 U only if tokens do not add noise, so the utility MDE is at least about 1.6 U, above the 0.78 U planning value. [OBS:host/rloop/experiments/E-0100/results/jobs/score_20261202192942.log] [INFER]

So prereg 1 decides C-0118 on Euler only through the accuracy component ("does the +2.65-point accuracy gain survive complete charging and audited grading?"). The utility gap and the token cost are reported with their intervals and are expected to be imprecise. This part adds no GPU cost, because it rides on the base attempts.

### The instrument

The solver (`tir_submit.solve`) keeps a tool process, session resets, call and nudge counters, a generated-token budget and a context limit. It parses tool code from the current completion. Resuming inside a message would need the unfinished message and parser state, and replaying finished cells would not be enough. [OBS:~/SJ/POSTECH/nlp/poc/tir_submit.py] The design therefore uses **completed-message landmarks**:
- A landmark at t is the first request boundary at which cumulative generated tokens are ≥ t. The next step of the loop there is a fresh completion request on a prompt of token ids.
- The state at a landmark is the exact request prompt ids, the counters (used tokens, calls, nudges, session-reset points) and the executed tool cells since the last session reset.
- Realised elapsed tokens at the landmark vary (t plus an overshoot up to one message length). They are recorded and used as a covariate. The window is Δ further generated tokens from the realised landmark.

The needed instrumentation is one new function, `solve_resume(state, seed, extra_budget)`, plus extending `solve` to persist every request. The extended solve must also accept a `cap` parameter and return full prompt ids, generated ids, usage per request, finish and stop reasons, the full tool code and output before truncation, session-reset points and retry executions.

### Prior art

- *Thinking Traps in Long Chain-of-Thought: A Measurable Study and Trap-Aware Adaptive Restart* (arXiv:2601.11940) reports prefix-dominant impasses and a trained restart policy. [FACT:arXiv:2601.11940]
- *Re²: Unlocking LLM Reasoning via Reinforcement Learning with Re-solving* (arXiv:2603.07197) trains re-solving by RL. [FACT:arXiv:2603.07197]

Both papers were verified when I drafted this and were independently verified by the reviewer. They are related work, not support for this experiment's identification. If ΔU_win is positive, TAAR (the restart method of arXiv:2601.11940) becomes the closest baseline for any no-check restart method.

Graveyard: G-0002 (longer wall-clock replays of timed-out Euler sessions) is not revived, because branches stay inside the original 38k cap. G-0005 (zero-inflated failure model) is unrelated. [OBS:knowledge/graveyard.jsonl]

## Open questions

- **Survivor counts at the two landmarks on Euler.** Unknown. The E-0100 rows live on gpu-server and are not readable from here. The variance pilot measures them on fresh data.
- **Replay faithfulness.** Whether replayed cells reproduce the logged outputs (timeouts, randomness, wall-clock reads) is unknown. The dry run classifies every mismatch by named cause. If a class is systematic, the runner is repaired (for example a fixed seed set in the session preamble, applied to all base attempts so arms stay comparable) before production.
- **Throughput.** The GPU-hour figures are estimates scaled from E-0100's about 10.7M generated tokens, whose wall-clock time is unverified. The dry run measures throughput, and the manifest is sized from it.
- **Whether RESTART has any room on MathConstruct.** Mean MathConstruct attempts are about 5k tokens against a 38k cap, so few attempts may fail to submit. If so, the MathConstruct gate will fail cheaply, which is itself a recorded trace.

## Ranked shortlist (experiments)

1. **Euler prefix branching with restart-versus-continue (C-0113, C-0114, new C-0132, plus the accuracy part of C-0118).** It has the only design that tests an actionable restart policy on the same selected prefixes, and it gives the first fully charged fresh Euler RESTART comparison. Gated by a computed MDE. About 10 GPU-h estimated, 16 hard cap.
2. **Fresh MathConstruct RESTART pilot (C-0118, C-0117 on MathConstruct).** Pilot tier. It fills the missing standard-setting family and stops cheaply if the gate fails. About 5 GPU-h estimated, 8 hard cap.

## Knowledge updates

```claims-jsonl
{"op":"add","id":"C-0132","kind":"hypothesis","title":"Late restart beats continuing on Euler","statement":"On Euler with gpt-oss-120b in the standard no-check setting, for attempts still running at the first completed-message boundary after 16,000 generated tokens, abandoning the attempt for a fresh one gives higher charged utility over the next 8,000 generated tokens than continuing the same attempt, where window utility is 100 times the probability of a correct submission within the window minus 0.5 times the thousands of tokens spent in the window.","status":"hypothesized","evidence":[],"parents":["C-0100","C-0113"],"predictions":["The paired, problem-clustered 95% confidence interval of the window utility difference restart minus continue, estimated on the same eligible attempts with independent seeds, lies entirely above zero; the declared smallest effect of interest is 5 utility units."],"falsified_by":"A problem-clustered 95% interval whose upper bound is below zero rejects it; an interval spanning zero is imprecise, and a failed power gate means it was not tested.","source":"A"}
{"op":"update","id":"C-0113","status":"hypothesized","notes":"Iteration 57 (final) narrows the endpoint to residual submission probability, the chance that a fresh continuation from a completed-message boundary submits within the next 8,000 generated tokens, with competing terminations reported by cause. The within-problem contrast C between the landmarks after 8,000 and after 16,000 generated tokens is classified by mutually exclusive rules against an equivalence band of plus or minus 0.06, with a declared smallest effect of interest of minus 0.12. Hazard wording is allowed only if non-submission terminations are below 2 percent of branches, and an equivalence result updates only the note, not the status. Generation is gated by a computed minimum detectable effect from a 20-problem variance pilot."}
{"op":"update","id":"C-0114","status":"hypothesized","notes":"Iteration 57 (final) tests the strong form, a problem-only hazard, as the restriction that the within-problem contrast C of residual submission probability is zero when competing terminations are negligible. Support requires two separate results: C inside the equivalence band of plus or minus 0.06, and a pooled (problem-ignoring) contrast that shows a decline beyond the band; an equivalence result alone supports only no practically important contrast at these landmarks. A declining C refutes the strong form only, not fixed attempt-level heterogeneity."}
{"op":"update","id":"C-0118","status":"hypothesized","notes":"Iteration 57 (final) estimates the corrected utility gap directly on fresh fully logged rows, with paired problem-cluster resampling and the grading-audit uncertainty and worst-case bounds for un-inspected cases propagated into the same interval. The artifact explanation is refuted for a family only when the lower bound of the corrected gap exceeds zero and token accounting reconciles; it is supported only when the upper bound is at or below zero while the recorded gap on the same rows is positive; otherwise imprecise. Historical Euler E-0100 retry costs are unidentified because the runner discards failed-execution usage, so history stays unresolved. Euler utility is underpowered (planning minimum detectable effect at least about 1.6 units against a recorded 0.78), so Euler decides only the accuracy component."}
```

```refs-jsonl
{"id":"arXiv:2505.17813","title":"Don't Overthink it. Preferring Shorter Thinking Chains for Improved LLM Reasoning"}
{"id":"arXiv:2601.11940","title":"Thinking Traps in Long Chain-of-Thought: A Measurable Study and Trap-Aware Adaptive Restart"}
{"id":"arXiv:2603.07197","title":"Re²: Unlocking LLM Reasoning via Reinforcement Learning with Re-solving"}
```

```matrix-csv
arXiv:2601.11940,"Thinking Traps in Long Chain-of-Thought: A Measurable Study and Trap-Aware Adaptive Restart","long-CoT math and science reasoning (AIME24/25, GPQA-Diamond, HMMT25, BRUMO25)","failures stem from early wrong commitments that dominate later reasoning","prefix-dominant trap; truncating before the trap and resampling escapes it","method results plus trap annotation on a DAPO-MATH subset","needs a trained diagnostic policy reading partial trajectories; not shown for tool-integrated attempts","closest work to a no-check restart-at-a-token-count method; would be the baseline if the restart-versus-continue test is positive"
arXiv:2603.07197,"Re²: Unlocking LLM Reasoning via Reinforcement Learning with Re-solving","RL training of reasoning LLMs","base models rarely redo; RL can amplify restart behaviour","learned abandon-and-restart of unproductive paths","training experiments versus RLVR at equal compute","requires RL training","Part B relative: learned restart; Part A restart policies are compared conceptually"
```

```concept
flowchart LR
  P[Euler problems] --> B["4 fresh fully logged attempts each"]
  B --> L1["landmark: first message boundary after 8k"]
  B --> L2["landmark: first message boundary after 16k"]
  L1 --> K1["4 continuations from exact state (changed)"]
  L2 --> K2["4 continuations from exact state (changed)"]
  K1 --> C["contrast C: residual submission probability"]
  K2 --> C
  K2 --> D["window utility: continue"]
  B --> F["other attempts' first 8k tokens: restart"]
  F --> D
  D --> U["delta U_win and full-policy RESTART-16k"]
```

~~~prereg
# Preregistration — Euler prefix branching and late restart versus continuation

- Type: discriminative
- Tier: discriminative diagnostic. Claim status changes only through the A-stage gate.
- Part and setting: Part A; standard no-check setting. Correctness is graded offline only. There is no answer-time check, judge or test.
- Target claims: C-0113 (within-problem submission hazard declines), C-0114 (problem heterogeneity explains the pooled hazard), C-0132 (late restart beats continuing), C-0118 (evaluation artifacts explain the utility gain; Euler accuracy component only); parent C-0100.
- Question: On Euler with gpt-oss-120b, does the residual submission probability within the next 8,000 generated tokens fall between completed-message landmarks after 8k and after 16k generated tokens within problems, and does abandoning an attempt at the 16k landmark for a fresh one beat continuing it on charged utility over an equal extra budget?
- Execution ownership: Claude implements, runs and labels. Codex pre-flights the dry run and audits and never labels or measures.

## Hypotheses under test & predictions

Definitions:
- t1 = 8,000, t2 = 16,000 generated tokens; Δ = 8,000.
- The landmark at t is the first request boundary at which cumulative generated tokens ≥ t. An attempt is eligible at t if it has not submitted or terminated before that boundary.
- The state at a landmark is the exact request prompt token ids, the counters (used tokens, calls, nudges), the session-reset points and the executed cells since the last reset.
- RSP_a(t) is the fraction of K branches from attempt a's state at t that call `submit` within Δ generated tokens of the realised landmark. Non-submission terminations (stop after nudges, 200-call limit, error) count as non-submission and are also reported by cause.
- p̄_i(t) is the mean of RSP_a(t) over problem i's eligible attempts.
- C = mean over problems with at least one attempt eligible at t2 of [p̄_i(t2) − p̄_i(t1)]. Problems have equal weight (sensitivity: weighted by eligible attempts).
- C_pool = the same contrast taken over all attempts, ignoring problem identity.
- W = mean over attempts eligible at t2 of [RSP_a(t2) − RSP_a(t1)]. It is descriptive only.
- ΔU_win = 100·(P_restart − P_continue) − 0.5·(E[K_restart] − E[K_continue]) for correct submission within the window and K in thousands of tokens charged in the window. The continue arm is the branches at t2. The restart arm uses the first Δ tokens of the problem's other base attempts, leave-this-attempt-out.
- Decision categories for an interval [L, U] against a band ±b: Equivalent (inside [−b, b]), Decline (U < −b), Rise (L > b), otherwise Imprecise; applied in that order.
- Bridge condition: non-submission terminations (stop, calls, error) are below 2% of branches at both landmarks. Only then may a result be worded as a submission-hazard result.

| Hypothesis | Predicted if true | Predicted if false |
|---|---|---|
| C-0113 (within-problem decline) | C: Decline, bridge holds | C: Equivalent, or C ≥ −b |
| C-0114 (problem-only hazard explains the pooled decline) | C: Equivalent, bridge holds, and C_pool: Decline | C: Decline (strong form rejected) |
| C-0132 (late restart beats continuing) | ΔU_win lower 95% bound > 0 | ΔU_win upper 95% bound < 0 |
| C-0118 (Euler accuracy gain is an artifact) | corrected accuracy gap upper 95% bound ≤ 0 while the recorded gap on the same rows is positive | corrected accuracy gap lower 95% bound > 0 with token accounting reconciled |

```predictions
setting: no_check
tier: discriminative
model_scope: gpt-oss-120b
family: euler
primary_metrics: [within_problem_contrast_C, window_utility_difference_dU_win]
landmarks: "first completed-message boundary at or after 8000 and 16000 generated tokens"
window_generated_tokens: 8000
branches_per_prefix: 4
equivalence_band_C: [-0.06, 0.06]
smallest_effect_of_interest_C: -0.12
smallest_effect_of_interest_dU_win: 5.0
C_0113: {C_decline_upper95_lt: -0.06, bridge_noncompeting_terminations_lt: 0.02}
C_0114: {C_equivalent_within: [-0.06, 0.06], C_pool_decline_upper95_lt: -0.06}
C_0122: {dU_win_lower95_gt: 0}
power_gate: "registered hierarchical simulation on the variance-pilot rows, including survivor selection, branch noise and cause-specific terminations: 2.80 * clustered SE of C <= 0.06 and 2.80 * clustered SE of dU_win <= 5.0 U, else infeasible as powered"
C_0118_euler_accuracy_component: {artifact_if: "corrected accuracy gap upper95 <= 0 with recorded gap > 0", refuted_if: "corrected accuracy gap lower95 > 0 and usage reconciled"}
secondary: [W, C_pool, cause_specific_incidence, RESTART_16k_full_policy, fully_charged_RESTART_minus_ONE, utility_gap_with_CI]
```

## Design

- **Manipulated variable:** the landmark (about 8k versus 16k generated tokens) at which continuations are re-sampled from an attempt's own state; and, at 16k, continue versus restart over an equal extra budget Δ.
- **Controlled variables:**
  - Problem.
  - The existing S0 Euler prompt in `tir_submit.py` (no OWN or BLIND arm).
  - Sampling: medium effort, temperature 1.0, top-p 0.95.
  - Limits: 64k context, 38k overall token cap, tool and call limits unchanged.
  - Checkpoint hash and serving configuration.
  - The replay-faithful population: only branches whose replayed tool outputs all equal the logged outputs are in the primary estimand. Mismatched branches are reported separately.
- **Strongest simple baseline:**
  - For C: the null of no within-problem change (C = 0).
  - For ΔU_win: continuing the attempt.
  - For the full-policy frontier and C-0118: ONE (keep attempt 1's final answer, including a non-submitted fallback), E-0100's RESTART (first `submitted` answer within 38k, at most 2 attempts, no submission scored wrong), and the best mixture of these at matched cost.
  - PHP, short-m@k (arXiv:2505.17813), online DeepConf, PROV2 and GATE-SHORT are not measured here, and no result is described as beating them.
- **Model / data:** gpt-oss-120b. Euler problems in the fixed SHA-256 order of `T05-57|<id>`, from the 170 (`euler` + `eulert`). No selection by past correctness.
- **Base generation:** 4 fresh attempts per problem, seed labels 57001–57004. The instrumented runner (extended `tir_submit.solve`) persists, per request:
  - the prompt token ids, generated token ids, usage, finish and stop reason;
  - sampled logprobs where exposed;
  - the full tool code and output before truncation;
  - session-reset points and every execution (including the retry executions that the current runner discards). All of them are charged.
- **Branching:** `solve_resume(state, seed, extra_budget)` reconstructs the exact request prompt, replays executed cells since the last session reset in a fresh `python -I` child, compares each replayed output with the logged one, and then runs the normal loop with the generation limit `min(38k, realised_landmark + Δ)`. Branch seed = crc32(attempt id | landmark | k). The original continuation is a fifth draw used only in a sensitivity analysis.
- **Seeds:** 4 independent base seeds; 4 branch seeds per prefix.

### Stages

- **Stage 1 — instrument dry run (excluded from estimates, charged).** 5 problems × 2 base seeds (labels 57091, 57092), plus branches for eligible attempts. It must show, and Codex pre-flights:
  - Throughput and projected cost.
  - Exact reconstruction: the reconstructed request prompt ids at a landmark equal the logged prompt ids token for token.
  - Fixtures: a landmark after a code cell; a landmark after a session reset (timeout); a landmark at a nudge boundary with the nudge counter at 1, 2 and 3; and a synthetic cap boundary.
  - Usage reconciliation: the sum of per-request usage equals the cumulative count.
  - A classified mismatch table (named cause for every replay output mismatch). A systematic cause is repaired before Stage 2.
- **Stage 2 — variance pilot and computed gate (rows retained).** The next 20 problems in hash order × 4 base seeds, with branches (K = 4). The registered simulation resamples problems, eligible-attempt counts, branch outcomes and cause-specific terminations from the pilot rows, plants C = 0 and C = −0.12, and computes the clustered SE for C and for ΔU_win (B = 20,000, seed 20261257). The gate uses variance components only, never the estimated effects. It evaluates K ∈ {4, 8} and the manifest sizes in advance and freezes the smallest K and the largest manifest N (up to 170) that pass and whose projected cost, with the measured throughput, is at most 14 GPU-h. If no choice passes, the run stops as infeasible as powered.
- **Stage 3 — production on the frozen manifest.** Run the remaining problems of the frozen manifest. The hard budget is enforced during execution. An interrupted run (manifest not completed) is infeasible for the registered analysis, and partial results are descriptive.

### Known-answer / sanity tests

1. **Planted-effect simulations (0 GPU).**
   - (a) Constant per-problem hazards, heterogeneous across problems: C is Equivalent and C_pool is Decline.
   - (b) A planted hazard ratio κ = 2/3: C is recovered near −0.12 and classified Decline.
   - (c) A fixed fast/slow attempt type revealed only by the continuation, with no deterioration: W < 0 and C < 0, to document that W does not identify deterioration (the reviewer's counterexample).
   - (d) Constant λ_i with a termination hazard that rises as call and nudge budgets are used: C < 0 while the bridge condition fails, so hazard wording is not allowed.
2. **Mechanical.** The exact-reconstruction and fixture tests of Stage 1 must pass before Stage 2.
3. **Accounting fixtures.** A failed execution followed by a successful retry, two failed executions, and a submission exactly at the cap must give the declared eligibility and costs.
4. **Scorer.** On E-0100's stored rows (on gpu-server) the scorer reproduces ONE 50.7% at 10.53k tokens and RESTART 53.3% at 14.28k tokens.

## Metrics

- **Primary:**
  - C with a 95% problem-clustered bootstrap interval (B = 20,000, seed 20261257), with the decision categories above and the bridge condition.
  - ΔU_win with the same interval.
- **Secondary:**
  - W (descriptive), C_pool and the composition effect C_pool − C.
  - Cause-specific incidence of branches by landmark: submitted, stop after nudges, call limit, error, still running at the window end.
  - RSP adjusted for the realised landmark overshoot, calls so far and nudges so far (sensitivity).
  - Fully charged ONE, RESTART and RESTART-16k (abandon at the first boundary after 16k if not submitted, then a fresh attempt up to 38k) on 4 cyclic rotations, with accuracy (points), generated tokens (thousands, retries charged), U = 100·acc − 0.5·ktok, and active-parameter × token proxies (5.1B active) reported separately.
  - C-0118: the paired corrected gap G_val for accuracy, tokens and U with one interval that propagates the audit uncertainty, and B = G_rec − G_val. The audit inspects every rotation where RESTART and ONE disagree plus a 10% probability sample of agreement rotations (audit seed 57049), with worst-case bounds for the rest.
- **Traces:** finish-kind distribution of branches; replay-mismatch stratum and its effect on estimates; descriptive entropy of the last 1,000 tokens before each landmark.

## Decision rule (outcome → next action)

| Outcome | Interpretation | Claim status change (proposed for the A gate) | Next stage |
|---|---|---|---|
| Stage 1 fixtures fail and cannot be repaired | Infeasible as designed | None | P: use a different resumption instrument |
| Stage 2 gate fails for every allowed K and manifest | Infeasible as powered | None | P: redesign (larger Δ, pooled landmarks or another family) |
| Run not completed on the frozen manifest | Infeasible for the registered analysis | None; partial results descriptive | P |
| C: Decline and bridge holds | RSP falls within problems for survivors | C-0113 supported (Euler, survivor-selected scope); C-0114 strong form refuted | P: with C-0132's result below |
| C: Decline and bridge fails | Fall in RSP possibly from competing terminations | Notes only | P |
| C: Equivalent and C_pool: Decline | No practically important within-problem change; the pooled decline is composition | C-0114 supported (scope) | P: difficulty-allocation ideas |
| C: Equivalent and C_pool not Decline | No pooled decline to explain | Notes only (no change of status) | P |
| C: Rise or Imprecise | Unexpected or undecided | Notes only | P or A, imprecision recorded |
| ΔU_win lower bound > 0 | Late restart beats continuing in the window | C-0132 supported (Euler scope) | P: a no-check restart-at-a-token-count method, with TAAR (arXiv:2601.11940) as the closest baseline |
| ΔU_win upper bound < 0 | Continuing beats restarting at 16k | C-0132 refuted | P: lower-cap restart closed for Euler at this landmark |
| ΔU_win interval spans 0 | Imprecise | None | P |
| Corrected Euler accuracy gap upper bound ≤ 0 with a recorded positive gap | The recorded accuracy gain is an artifact | C-0118 supported for Euler accuracy | P: re-scope the thread |
| Corrected Euler accuracy gap lower bound > 0 and usage reconciled | The accuracy gain survives audit and full charging | C-0118 refuted for Euler accuracy (U gap reported imprecise) | A |
| More than 20% of branches mismatch on replay and primary results change when they are excluded | Instrument confound | None | Repair, then re-run |

## Budget

- Max GPU-hours: 16 (hard cap, enforced during execution). Estimated about 10:
  - base: 680 attempts × about 11k tokens ≈ 7.5M generated tokens;
  - branches: roughly 375 eligible prefixes × 4 × at most 8k, expected about 9M generated tokens after early terminations;
  - throughput: E-0100's about 10.7M generated tokens took an unverified GPU-time; Stage 1 measures it, and the manifest is sized from it.
- Max wall-clock: 24 h on gpu-server GPUs 0–7.
- CPU: under 1 CPU-h for simulation, replay and scoring.

## Pseudocode

```
# stage 1: dry run
run solve_logged on 5 problems x 2 seeds; build landmarks; assert reconstructed ids == logged prompt ids
run fixtures (mid-code, post-reset, nudge boundary, cap); classify replay mismatches; repair; codex_preflight()
# stage 2: variance pilot (rows retained)
for p in hash_order(EULER170)[:20]:
    for s in 57001..57004: A[p,s] = solve_logged(p, s)
    for a in A[p,*]:
        for t in (8000, 16000):
            if eligible(a, t):
                st = state_at_first_boundary(a, t)
                for k in 1..K: B[a,t,k] = solve_resume(st, crc32(a,t,k), extra_budget=8000)
(K, N) = smallest passing choice of simulate(pilot rows; C=0 and C=-0.12; K in {4,8}; N in sizes <=170)
    with 2.80*SE_C <= 0.06 and 2.80*SE_dU <= 5.0 and projected cost <= 14 GPU-h
if none: report INFEASIBLE_AS_POWERED; stop
# stage 3: production on the frozen manifest of N problems; stop = infeasible if cap reached before completion
for p in hash_order(EULER170)[20:N]: same loop
# analysis
C, C_pool, W, cause_specific = contrasts(replay_faithful(B)); dU_win = restart_vs_continue(B, A)
CI = cluster_bootstrap(problems, 20000, 20261257)
fully_charged ONE / RESTART / RESTART-16k on 4 rotations; grading audit -> G_val with propagated audit uncertainty
```
~~~

~~~prereg
# Preregistration — Fresh MathConstruct RESTART pilot with full accounting and a computed gate

- Type: poc (pilot tier; reports trade-off numbers and traces; no claim promotion)
- Part and setting: Part A; standard no-check setting (prompt S0; no OWN self-test, no BLIND check, no format-rejection feedback). Grading is offline.
- Target claims: C-0118 (evaluation artifacts explain the utility gain), C-0117 (baseline mixtures explain the frontier gain); parent C-0100.
- Question: On fresh no-check MathConstruct attempts, does two-attempt RESTART keep a favourable accuracy–tokens trade-off against ONE, ASC-2 and ALWAYS-SHORTER after full request accounting and a grading audit, and is the comparison powered to say so?
- Execution ownership: Claude implements, runs and labels. Codex pre-flights the dry run and audits and never labels or measures.
- Arms (defined once, used throughout):
  - ONE: keep attempt 1's final answer, including a parsable non-submitted fallback.
  - RESTART: take the first `submitted` answer within the 38k generated-token cap, using at most 2 attempts; no submission scores as wrong.
  - ASC-2: if the normalised answers of attempts 1 and 2 agree, return attempt 2's answer, otherwise buy attempt 3 and return the latest non-empty answer in the order 3, 2, 1. Agreement uses the project's existing normalised comparison (`restart_confirm.ans`, which applies `RC.norm` to the extracted boxed answer), as in E-0100; exact-string agreement is a sensitivity row only.
  - ALWAYS-SHORTER: buy 2 attempts and keep the answer with fewer generated tokens; a tie keeps attempt 1.

## Hypotheses under test & predictions

Accuracy and cost of RESTART versus ONE:
- A_R = E[S1·Y1 + (1−S1)·S2·Y2], where S_j means attempt j submitted within 38k and Y_j means it is correct.
- A_ONE = E[Y1_any], the correctness of attempt 1's answer whether submitted or not.
- K_R = E[K1 + (1−S1)·K2] in thousands of tokens, with every execution and retry charged.
- Gap G(x) of RESTART against comparator x is U_R − U_x with U = 100·acc − 0.5·ktok. G_rec is under legacy scoring and G_val under validated scoring (all requests charged, audited grading). B = G_rec − G_val.
- The frontier gap g = A_R − F(K_R), where F is the best mixture of ONE, ASC-2 and ALWAYS-SHORTER at RESTART's cost.
- Decision categories for an interval [L, U] against 0: Positive (L > 0), Non-positive (U ≤ 0), otherwise Imprecise.

| Hypothesis | Predicted if true | Predicted if false |
|---|---|---|
| C-0117 (baseline mixtures explain the gain, restricted panel) | g: Non-positive | g: Positive |
| C-0118 (artifacts explain the gain) | G_val: Non-positive while G_rec > 0 on the same rows | G_val: Positive with token accounting reconciled |
| Genuine recovery | Correct second-attempt submissions exceed lost first-answer credit after correction | Corrected difference Non-positive |

```predictions
setting: no_check
tier: pilot
model_scope: gpt-oss-120b
family: mathconstruct_mcong
primary_metric: restricted_frontier_accuracy_gap_pp
baseline_panel: [ONE, ASC-2, ALWAYS-SHORTER]
asc2_agreement: "restart_confirm.ans (RC.norm of extracted boxed answer); exact-string as sensitivity"
restart: {maximum_attempts: 2, cap_generated_tokens: 38000}
baseline_mixture_explanation: {g_upper95_lte: 0}
artifact_explanation: {G_val_upper95_lte: 0, G_rec_gt: 0}
artifact_refuted: {G_val_lower95_gt: 0, usage_reconciled: true}
power_gate: "after the variance pilot (first 25% of source clusters in hash order, 6 attempts each): projected 2.80 * source-cluster bootstrap SE of g at the full manifest <= e_star, where e_star = pi_ns * (a_fresh - a_fallback) in accuracy points, with pi_ns the measured share of first attempts that do not submit within 38k, a_fresh the accuracy of a fresh attempt and a_fallback the accuracy of a non-submitted fallback; else infeasible as powered"
mde_formula: "2.80 * source-problem-clustered bootstrap SE"
underpowered_action: "do not run production; report infeasible as powered with the pilot traces"
claim_promotion: false
```

## Design

- **Manipulated variable:** the answering policy applied to a shared bank of fresh attempts (the four arms above).
- **Controlled variables:** the S0 prompt, the model, medium effort, temperature 1.0, top-p 0.95, the 38k cap, 64k context, unchanged tool limits, and the checker version (the repaired statement checker, E-0004).
- **Strongest simple baseline:** the best mixture of ONE, ASC-2 and ALWAYS-SHORTER at RESTART's mean cost. Results are not described as beating PHP, short-m@k (arXiv:2505.17813), online DeepConf, PROV2 or ESC, because those are not measured here.
- **Data:** all `mcong` instances from `$POC_DATA/construct/instances_g.jsonl` (the existing 276-instance panel) through `run_compute.problems("mcong")`. Source-problem clusters use the ID prefix before `__`. The manifest is frozen with hashes of data, prompt, runner, parser and checker, and ordered by SHA-256 of `T05-57M|<cluster>`.
- **Seeds:** 6 fresh attempts per instance (labels 57101–57106) and 6 cyclic rotations, averaged within instance. Rotations are not replications.
- **Logging:** the same instrumented runner as the Euler prereg (full ids, usage per request, retries charged, full tool output, logprobs where exposed).

### Stages

1. **Dry run** (excluded from estimates, charged): 5 source clusters × 2 attempts (labels 57191, 57192). It measures throughput, logging completeness and usage reconciliation; one Codex pre-flight.
2. **Variance pilot and computed gate** (rows retained): the first 25% of source clusters in hash order × 6 attempts. It computes pi_ns, a_fresh, a_fallback, and the projected clustered SE of g and of the RESTART − ONE paired differences at the full manifest. The gate in the predictions block decides. If pi_ns is very small (RESTART almost never triggers), the gate fails cheaply, and that failure is a recorded finding about MathConstruct.
3. **Production:** the remaining clusters, only if the gate passes. An interrupted run is infeasible for the registered analysis.

### Known-answer / sanity tests

1. The scorer reproduces E-0100's Euler numbers on E-0100's stored rows (ONE 50.7% at 10.53k, RESTART 53.3% at 14.28k).
2. A candidate placed exactly on a baseline chord gives g = 0; a baseline added above the chord gives g < 0.
3. Retry and cap-boundary fixtures give the declared costs; usage reconciles per request.
4. The checker accepts known valid constructions and rejects mutated ones for the dry-run classes.
5. A planted RESTART effect in simulated rows is recovered by the gate computation and the interval procedure.

## Metrics

- **Primary:** each arm's (accuracy, fully charged generated tokens) point; RESTART's frontier gap g against the restricted panel; and G_val per comparator. Both use paired source-cluster bootstrap with simultaneous bounds over the arms (20,000 resamples, seed 20261258). The grading-audit uncertainty is propagated into the same interval.
- **Secondary:**
  - Paired accuracy and token differences against each arm.
  - U = 100·acc − 0.5·ktok and active-parameter × token proxies.
  - B per comparator, from a grading audit of every rotation where any two arms disagree plus a 10% probability sample of agreement rotations (audit seed 57149), with worst-case bounds for cases not inspected.
- **Traces:** finish kinds (submitted, stop, calls, length, error), cap hits, retry charges, lost first-answer credit, gross correct second submissions, and P(correct | not submitted).

## Decision rule (outcome → next action)

| Outcome | Interpretation | Claim status change | Next stage |
|---|---|---|---|
| Dry run fails logging or reconciliation | Infeasible as designed | None | P: repair the runner |
| Gate fails after the variance pilot | Infeasible as powered | None; note on C-0117 and C-0118 that MathConstruct has no powered test | P |
| g Positive and G_val Positive against every comparator | Promising pilot on a restricted panel | None (pilot) | P: powered confirmation adding PHP and short-m@k |
| g Non-positive, or G_val Non-positive against some comparator | Fails the pilot screen; the report says which channel (comparator, grading or cost) | None; notes on C-0117 and C-0118 | P |
| Any interval Imprecise | Imprecise | None | P: redesign |
| Run not completed on the frozen manifest | Infeasible for the registered analysis | None | P |

## Budget

- Max GPU-hours: 8 (hard, enforced during execution). Estimated about 5: 1,656 attempts × about 5k tokens ≈ 8.3M generated tokens. The dry run measures this; the variance pilot is about 25% of it.
- Max wall-clock: 12 h on gpu-server.

## Pseudocode

```
M = manifest(mcong, hash_order); dry_run(); codex_preflight()
pilot = first 25% of source clusters
for p in pilot: for s in 57101..57106: A[p,s] = solve_logged(p, s)
pi_ns, a_fresh, a_fallback = measure(A); e_star = pi_ns * (a_fresh - a_fallback)
mde = 2.80 * projected_cluster_SE(g, pilot -> full manifest)
if mde > e_star: report INFEASIBLE_AS_POWERED; stop
for p in rest(M): for s in 57101..57106: A[p,s] = solve_logged(p, s)
for p, rot in instances x 6 rotations:
    a,b,c = A[p,rot], A[p,rot+1], A[p,rot+2]
    ONE=(y(a),K(a)); RESTART=first_submitted(a,b,cap=38000)
    ASC2 = (y(b),K(a)+K(b)) if ans(a) and ans(a)==ans(b) else (latest_nonempty(c,b,a), K(a)+K(b)+K(c))
    SHORT = (y(b) if tok(b)<tok(a) else y(a), K(a)+K(b))
grading_audit(discordant + 10% agreement sample); G_rec, G_val, B per comparator; g
simultaneous source-cluster bootstrap with audit uncertainty; trade-off table
```
~~~

```response
- issue: "C-0118: the artifact decision rule can refute the explanation while the corrected utility gap is imprecise, and historical retry costs are unbounded"
  decision: accept
  reason: "The corrected gap G_val = G_rec minus B is now estimated directly with paired problem-cluster resampling and the audit uncertainty in the same interval, refutation needs a lower bound above zero with reconciled usage, the historical E-0100 relabelling is dropped because the runner discards failed-execution usage, and Euler (utility MDE at least 1.6 vs a recorded 0.78) decides only the accuracy component."
- issue: "C-0132 and the within-attempt contrast W do not separate prefix deterioration from fixed latent attempt heterogeneity and survivor selection"
  decision: accept
  reason: "The reviewer's fast/slow-type example is correct, since an early prefix does not preserve a type revealed only by the continuation; the old C-0132 is withdrawn, W is descriptive, and a restart-versus-continue test on the same eligible late-prefix population scored on charged window utility replaces the mechanism claim (new C-0132 is that actionable hypothesis)."
- issue: "A constant submission hazard does not give equal prefix-level probabilities under competing terminations, and the decision rules overlap"
  decision: alternative
  reason: "Neither renaming alone nor a full joint model is best: I rename the endpoint to residual submission probability, report cause-specific incidence, allow hazard wording only when non-submission terminations are under 2% of branches, state the strong problem-only form as the tested restriction, make the decisions mutually exclusive, and require a separate pooled-decline result before C-0114 can be supported."
- issue: "The exact-prefix branching instrument has not demonstrated mid-message parsing, session resets, counters or budgets"
  decision: accept
  reason: "Landmarks become completed-message boundaries, where the next step is a fresh request on prompt ids, so no parser state is needed; Stage 1 must pass exact prompt-id reconstruction and fixtures for code cells, resets, nudge boundaries and the cap before any production, and mismatched replays leave the primary estimand instead of being tolerated below a threshold."
- issue: "Neither design has a computed contrast-specific power and throughput gate, and the MathConstruct design permits running despite underpower"
  decision: alternative
  reason: "A 5-problem dry run cannot give variance components, so I add a retained variance pilot (20 Euler problems; 25% of MathConstruct clusters) and a registered hierarchical simulation with survivor selection, branch noise and cause-specific terminations for the gate; underpowered now means do not run, in both designs."
- issue: "Runtime-based partial completion and branch-count escalation can invalidate the declared population and budget"
  decision: accept
  reason: "The manifest and K are frozen before production to fit the measured throughput within 14 GPU-h, the hard cap is enforced during execution, and an interrupted run is infeasible for the registered analysis with partial results descriptive only."
```

```brief
**What changed.** The RESTART thread's two designs were rejected once and are now narrower: the Euler design no longer claims to identify why attempts get stuck, and both designs have a computed power check that can stop them before any large run.

**Question.** If a first attempt has not submitted an answer by 16,000 generated tokens, is it better to keep going or to start fresh, and does the earlier recorded gain of RESTART (start one fresh attempt if the first does not submit within 38,000 tokens) over keeping one attempt survive full token accounting and grading checks?

**Result.** Experiment 1 (Euler) re-samples continuations from the exact state of still-running attempts at message boundaries after 8,000 and 16,000 tokens. It compares the chance of submitting soon within each problem, and compares keeping an attempt against replacing it with a fresh one over the same extra 8,000 tokens, scored on accuracy minus a token penalty. Experiment 2 repeats the RESTART comparison on MathConstruct against keeping one attempt, ASC-2 (stop if two answers agree, else buy a third) and a keep-the-shorter-attempt rule.

**Why we think so.** Reasoning only. The recorded Euler gain (+2.65 accuracy points for +3.75 thousand tokens, experiment E-0100) is not audited. A verified paper on early wrong commitments in long reasoning motivates it but does not test it.

**What would prove it wrong.** The fresh-restart arm not beating continuation on utility, or the corrected gap including zero after audit.

**Disagreements.** The reviewer rejected the first draft on six points; this version adopts or adapts all of them. The reviewer has not yet re-checked it.

**Next.** A computed power check first, about 1 GPU-hour for Euler and 1.5 for MathConstruct. Full runs follow only if powered: about 10 GPU-hours (Euler) and 5 (MathConstruct).
```

## Parking lot

- A no-check restart triggered at a fixed token count, or by a generation-side signal, as a Part A method. It is designed only if the restart-versus-continue test (C-0132) is positive, with TAAR (arXiv:2601.11940) as the closest work.
- PHP-hinted restart (C-0116) stays with the main thread's C-0085 (hinted versus fresh second attempts on Euler).

## Vote

Both preregistrations have in-run computed gates and fixtures that can stop them as infeasible, which the decision tables treat as legitimate outcomes. Once queued, this thread's experiments are pending, so A is the valid next stage while the engine pauses this thread's idea work. Priority stays high: the restart-versus-continue test can decide the only positive Part A frontier signal cheaply.

```vote
next: A
focus: [C-0113, C-0114, C-0132, C-0118, C-0117]
reason: "Run the Euler prefix-branching experiment (does an attempt still running at 16,000 tokens do worse over the next 8,000 tokens than a fresh restart) and the MathConstruct RESTART pilot, each behind a computed power gate, then analyse."
est_cost_gpu_h: 15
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