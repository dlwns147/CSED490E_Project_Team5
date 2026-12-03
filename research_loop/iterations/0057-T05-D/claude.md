I have what I need: iteration 49's design was rejected twice and never queued, and the stored E-0100 rows can't support branching because their code and outputs were truncated. Writing the D-stage output now.

# T05 · Stage D — Experiment designs for C-0113, C-0114 and C-0118 (RESTART frontier thread)

## Summary

I read the charter and directives, the ledger, the iteration-43 synthesis, and iteration 49 (T05 · S1). Its synthesis was rejected twice and nothing was queued. I also read the solver code (`poc/tir_native.py`, `poc/tir_submit.py`) and the E-0100 scorer (`poc/restart_confirm.py`). E-0100 is the fresh Euler RESTART comparison: RESTART beats keeping one attempt by +2.65 accuracy points for +3.75k tokens, recorded but not audited. I propose two fresh-generation preregistrations. [OBS:host/rloop/iterations/0049-T05-S1/synthesis_check1.md]

1. **Prefix-branching on Euler (discriminative, ≈ 10 GPU-h estimated, hard cap 16).** It re-samples continuations from the exact token prefix of still-running attempts at two elapsed-token landmarks (8k and 16k). This separates:
   - C-0113: within-problem runaway; the chance of submitting soon falls as an attempt runs longer.
   - C-0114: problem heterogeneity; the hazard is flat within a problem, and mixing problems only makes the pooled hazard fall.

   The comparison is within problem, and also within attempt. That removes the between-problem confound that made stored-row hazard fits model-dependent and underpowered. The same fully logged base attempts give a fully charged, audited Euler RESTART-vs-ONE gap. That gap tests C-0118 (evaluation artifacts explain the gain) for Euler.
2. **Fresh MathConstruct RESTART pilot (pilot tier, ≈ 5 GPU-h estimated).** This is the iteration-49 design, with both of the checker's blocking issues fixed. ASC-2 agreement now uses the project's existing normalisation (`RC.norm` via `restart_confirm.ans`), and arm names are defined in the brief. It tests C-0118 and C-0117 (baseline mixtures explain the gain) on MathConstruct in the standard no-check setting, where the thread has no evidence yet.

How sure I am:
- The branching design discriminates by construction: C-0114 predicts an exact equality, and C-0113 predicts a decline.
- Whether it is powered is unknown until step 0. Step 0 is a 0-GPU computation on the E-0100 rows and must pass before any generation.

---

## Analysis

### Why the stored-row hazard designs were dropped, and why branching replaces them

The iteration-43/49 designs fit Weibull-frailty or piecewise hazards to six stored attempts per problem. The cross-reviews found three problems with that. [OBS:host/rloop/iterations/0049-T05-S1/synthesis.md]
- Six attempts per problem give few events.
- Per-call timelines add time points but no independent events.
- A within-problem decline cannot separate an attempt-level state from fixed attempt-level heterogeneity.

The 12-03 operator directive also asks for fresh generation, not more stored-row diagnostics. [OBS:process/directives.md]

Branching changes what we observe. Let T be the generated-token count at which an attempt submits. For attempt a of problem i, still running at generated-token count t, draw K fresh continuations from its exact prefix. Then record whether each one calls `submit` within a further Δ generated tokens. This gives a direct sample of the residual cumulative incidence

  p_a(t) = P(submit in (t, t+Δ] | prefix of a up to t).

Endings by `stop`, `calls`, `error` or the cap count as non-submission. That is the policy-relevant cumulative incidence, so no censoring model is needed. [INFER]

**Model and derived predictions** (t1 = 8k, t2 = 16k, Δ = 8k generated tokens):
- **C-0114.** Each problem has a constant hazard λ_i after a landmark t0 ≤ t1, with no attempt-level state. Memorylessness then gives p_a(t1) = p_a(t2) = 1 − exp(−λ_i Δ) for every attempt of problem i. The within-problem contrast C = E_i[p̄_i(t2) − p̄_i(t1)] = 0, and the within-attempt contrast W = E_a[p_a(t2) − p_a(t1)] = 0. [INFER]
- **C-0113.** The within-problem hazard declines after t0, so C < 0. For a declining hazard with ratio κ = λ_late/λ_early, p(t2) ≈ 1 − (1 − p(t1))^κ. At p(t1) = 0.45 and κ = 2/3, the decline is about 0.12. This is the declared smallest effect of interest, not a measured or expected value. [INFER]
- **New split inside C-0113** (proposed as C-0122). A decline within problems can arise in two ways:
  - (a) the prefix itself degrades, a "state" runaway: W < 0;
  - (b) attempts differ from the start and the bad ones survive longer, which is selection: W = 0 while C < 0.

  The within-attempt pairing separates the two, because both landmarks branch from the same attempt. [INFER]
- **Policy link to C-0100.** Let q_i(Δ) be the probability that a fresh attempt on problem i submits within Δ generated tokens. It can be estimated free from the other base attempts. The restart contrast R = E_a[q_i(Δ) − p_a(t2)] is the value of "restart at t2" against "continue" at equal Δ. R_Y is the same contrast for correct submissions. A positive R_Y is the precondition for any lower-cap restart successor. [INFER]

**Prior art, located this session.**
- *Thinking Traps in Long Chain-of-Thought: A Measurable Study and Trap-Aware Adaptive Restart* (arXiv:2601.11940) reports that early wrong commitments create prefix-dominant impasses. Its method, TAAR, restarts from a truncated prefix chosen by a trained diagnostic policy. That is the state-runaway mechanism (C-0122). [FACT:arXiv:2601.11940]
- *Re²: Unlocking LLM Reasoning via Reinforcement Learning with Re-solving* (arXiv:2603.07197) trains restart behaviour with RL. [FACT:arXiv:2603.07197]
- Our experiment is not a method. It is a cheap measurement of whether the state mechanism exists for gpt-oss-120b with tools on Euler, without a trained detector and in the no-check setting. If W < 0, a TAAR-style or token-triggered restart becomes a Part A candidate, and TAAR must then be cited as the closest baseline. [INFER]

**Graveyard check.**
- G-0002 (longer 30-minute replays of timed-out Euler sessions) is not revived: branches stay inside the original 38k cap, and wall-clock time is not raised.
- G-0005 (zero-inflated failure model) is unrelated.

[OBS:knowledge/graveyard.jsonl]

### C-0118 (evaluation artifacts) is tested by an accounting difference on the same rows

On the same rows, B = ΔU_recorded − ΔU_validated = 100(ε_c − ε_b) + 0.5(m_c − m_b). Here ε is the grading error and m is the omitted thousands of tokens, for the candidate c and the baseline b. [INFER]

B is a paired within-row correction, so its uncertainty comes only from the agreement-case audit sample. It does not need the power that the frontier gap needs. C-0118 is contradicted on a family when B's upper bound is below the recorded positive gap on the same rows. Whether the corrected gap itself is above 0 is reported separately, and called imprecise if its interval spans 0. [INFER]

For Euler, the recorded E-0100 gap is about +0.78 U: 100 × 0.0265 − 0.5 × 3.75. A label audit of E-0100's discordant rotations (0 GPU) adds the historical check. [OBS:host/rloop/experiments/E-0100/results/jobs/score_20261202192942.log]

### Power (rule 11)

Step 0 of each prereg computes the MDE before any generation.
- **Prereg 1.** No branch data exist yet. Step 0 therefore:
  - counts the attempts still running at 8k and 16k per problem in the 1,020 E-0100 rows (still running at t ⇔ `out_tokens` > t);
  - estimates the pooled residual submission within Δ;
  - simulates the registered analysis under C = 0 and under C = −0.12;
  - reports MDE = 2.80 × the problem-clustered bootstrap SE.
- **Gate for prereg 1.** Generation runs only if MDE ≤ 0.12. One pre-fixed escalation is allowed (K at t2 from 4 to 8). If MDE is still above 0.12, the run is not executed and is reported as infeasible as powered.
- **Prereg 2** is pilot tier. Its MDE is computed and reported. The planning reference comes from E-0100's RESTART − ONE interval, which implies SE ≈ 0.57 points and MDE ≈ 1.6 points at 170 problems × 6 rotations. That reference does not transfer automatically to MathConstruct. [OBS:host/rloop/experiments/E-0100/results/jobs/score_20261202192942.log] [INFER]

## Open questions

- **Survivor counts at 8k and 16k on Euler.** Unknown. Step 0 computes them from the E-0100 rows on gpu-server in under 0.1 CPU-h.
- **Replaying the Python tool state at a branch point.** Replaying the earlier cells in a fresh `python -I` child may not reproduce the logged outputs (timeouts, randomness). The dry run measures the mismatch rate. Mismatched branches are kept and flagged, with a sensitivity analysis that excludes them.
- **Real throughput.** The GPU-h figures are estimates scaled from E-0100's ≈ 10.7M generated tokens (1,020 attempts × 10.53k mean). The wall-clock time behind them is unverified. Each dry run measures throughput.

## Ranked shortlist (experiments)

1. **Euler prefix-branching (C-0113 vs C-0114, plus C-0122 and the C-0118 Euler accounting).**
   - It is the only design that can separate runaway from difficulty without a frailty model.
   - It gives the restart-at-t policy value for free.
   - Its base attempts give the first fully charged Euler RESTART gap.
2. **Fresh MathConstruct RESTART pilot (C-0118, C-0117 and C-0100 on MathConstruct).**
   - It is cheap and fills the missing standard-setting family.
   - It is ranked second because it is pilot tier and cannot change claim status.

## Knowledge updates

```claims-jsonl
{"op":"add","id":"C-0122","kind":"hypothesis","title":"Prefix-carried runaway state on Euler","statement":"On fresh Euler attempts with gpt-oss-120b in the standard no-check setting, an attempt that is still running at 16,000 generated tokens has a lower probability of submitting within the next 8,000 tokens than continuations re-sampled from the same attempt's own prefix at 8,000 tokens, so the decline is carried by the attempt's prefix state rather than by selection of attempts that were bad from the start.","status":"hypothesized","evidence":[],"parents":["C-0113"],"predictions":["The within-attempt paired contrast W, defined as the mean over attempts still running at 16,000 tokens of the 8,000-token submission rate of prefix branches at 16,000 tokens minus that of prefix branches at 8,000 tokens, has a problem-clustered 95% confidence interval entirely below zero."],"falsified_by":"A problem-clustered 95% interval for the within-attempt contrast W lying inside plus or minus 0.06 while the within-problem contrast C is below zero rejects prefix-carried state in favour of fixed attempt heterogeneity; an interval spanning zero and wider than that is imprecise.","source":"A"}
{"op":"update","id":"C-0113","status":"hypothesized","notes":"Iteration 57 designs a fresh Euler prefix-branching test: continuations are re-sampled from exact token prefixes of still-running attempts at 8,000 and 16,000 generated tokens, and the within-problem contrast C of 8,000-token submission rates (late minus early) is predicted below zero under this hypothesis, with a declared smallest effect of interest of 0.12 that corresponds to a late-to-early hazard ratio of two thirds. A zero-GPU power gate computed from E-0100 survivor counts must show a minimum detectable effect at or below 0.12 before generation."}
{"op":"update","id":"C-0114","status":"hypothesized","notes":"Iteration 57 derives an exact restriction from this hypothesis: with a constant within-problem hazard after the landmark, memorylessness makes prefix-branch submission rates within 8,000 further tokens equal at 8,000 and 16,000 elapsed tokens, so the within-problem contrast C is zero. A problem-clustered interval excluding zero falsifies it; an interval within plus or minus 0.06 is consistent with it; anything else is imprecise."}
{"op":"update","id":"C-0118","status":"hypothesized","notes":"Iteration 57 tests this hypothesis per family as an on-the-same-rows correction B equal to recorded utility gap minus validated utility gap, from full request logging of fresh attempts (Euler base attempts of the prefix-branching experiment; MathConstruct fresh pilot) plus a grading audit of all discordant cases and a 10 percent probability sample of agreement cases, together with a zero-GPU label audit of E-0100 discordant Euler rotations. The hypothesis is contradicted on a family when the upper bound of B is below the recorded positive gap on the same rows; whether the corrected gap itself exceeds zero is reported separately."}
```

```refs-jsonl
{"id":"arXiv:2505.17813","title":"Don't Overthink it. Preferring Shorter Thinking Chains for Improved LLM Reasoning"}
{"id":"arXiv:2601.11940","title":"Thinking Traps in Long Chain-of-Thought: A Measurable Study and Trap-Aware Adaptive Restart"}
{"id":"arXiv:2603.07197","title":"Re²: Unlocking LLM Reasoning via Reinforcement Learning with Re-solving"}
```

```matrix-csv
arXiv:2601.11940,"Thinking Traps in Long Chain-of-Thought: A Measurable Study and Trap-Aware Adaptive Restart","long-CoT math and science reasoning (AIME24/25, GPQA-Diamond, HMMT25, BRUMO25)","failures stem from early wrong commitments that dominate later reasoning","prefix-dominant trap; truncating before the trap and resampling escapes it","method results plus trap annotation on a DAPO-MATH subset (89% of failures show traps)","needs a trained diagnostic policy that reads partial trajectories; not shown for tool-integrated attempts","closest work to C-0122 (prefix-carried runaway); our branching test measures the mechanism without a detector and would make TAAR the baseline for any restart method"
arXiv:2603.07197,"Re²: Unlocking LLM Reasoning via Reinforcement Learning with Re-solving","RL training of reasoning LLMs","base models rarely redo; RL can amplify restart behaviour","learned abandon-and-restart of unproductive paths","training experiments versus RLVR at equal compute","requires RL training","Part B relative: learned restart; Part A restart policies should be compared conceptually"
```

```concept
flowchart LR
  P[170 Euler problems] --> B["4 fresh fully logged attempts each"]
  B --> S1["still running at 8k tokens"]
  B --> S2["still running at 16k tokens"]
  S1 --> K1["4 continuations from exact prefix at 8k (changed)"]
  S2 --> K2["4 continuations from exact prefix at 16k (changed)"]
  K1 --> M["submit within next 8k?"]
  K2 --> M
  B --> F["fresh-restart rate within 8k"]
  M --> C["C, W, R contrasts"]
  F --> C
  B --> A["fully charged RESTART vs ONE + grading audit"]
```

~~~prereg
# Preregistration — Euler prefix-branching: runaway versus problem heterogeneity

- Type: discriminative
- Tier: discriminative diagnostic. Claim status changes only through the A-stage gate.
- Part and setting: Part A; standard no-check setting. Correctness is graded offline only; no answer-time check, judge or test.
- Target claims: C-0113 (within-problem hazard declines), C-0114 (problem heterogeneity with a constant within-problem hazard), C-0122 (prefix-carried runaway state), C-0118 (Euler artifact explanation); parent C-0100.
- Question: For gpt-oss-120b on Euler, is the probability of submitting within the next 8,000 generated tokens lower for prefix continuations at 16,000 elapsed tokens than at 8,000, within problems and within attempts, and does the RESTART gain over ONE survive full cost accounting and a grading audit?
- Execution ownership: Claude implements, runs and labels. Codex pre-flights the dry run and audits; Codex never labels or measures.

## Hypotheses under test & predictions

Definitions:
- t1 = 8,000 and t2 = 16,000 generated tokens; Δ = 8,000.
- An attempt is still running at t when `out_tokens` > t and it has not submitted or terminated before t.
- p_a(t) is the fraction of K branches from attempt a's exact prefix at t that call `submit` within (t, t+Δ].
- p̄_i(t) is the mean of p_a(t) over the problem's attempts still running at t.
- C = mean over problems with at least one attempt still running at t2 of [p̄_i(t2) − p̄_i(t1)].
- W = mean over attempts still running at t2 of [p_a(t2) − p_a(t1)].
- R = mean over attempts still running at t2 of [q_i(Δ) − p_a(t2)], where q_i(Δ) is the leave-this-attempt-out fraction of the problem's fresh base attempts that submit within Δ generated tokens.
- R_Y is the same as R, counting only correct submissions.

| Hypothesis | Predicted outcome if true | Predicted outcome if false |
|---|---|---|
| C-0113 (within-problem decline) | C < 0: 95% upper bound below 0 | C ≥ 0 or interval spans 0 |
| C-0114 (constant within-problem hazard) | C = 0: interval inside ±0.06 | Interval excludes 0 |
| C-0122 (prefix state), given C < 0 | W < 0: upper bound below 0 | W inside ±0.06 (selection of bad attempts instead) |
| Fixed attempt heterogeneity, given C < 0 | W ≈ 0 while C < 0 | W < 0 |
| C-0118 (Euler artifacts explain the gain) | Correction B ≥ recorded RESTART − ONE utility gap on the same rows | Upper bound of B < recorded gap |

```predictions
setting: no_check
tier: discriminative
model_scope: gpt-oss-120b
family: euler
primary_metric: within_problem_contrast_C
landmarks_generated_tokens: [8000, 16000]
window_generated_tokens: 8000
branches_per_prefix: 4
C_0113: {C_upper95_lt: 0}
C_0114: {C_ci95_within: [-0.06, 0.06]}
C_0122: {W_upper95_lt: 0, conditional_on: "C_upper95_lt 0"}
smallest_effect_of_interest_C: -0.12
power_gate: "step-0 simulated MDE = 2.80 * problem-clustered bootstrap SE <= 0.12, else K at t2 -> 8 once, else do not run (infeasible as powered)"
C_0118_euler: {artifact_only_if: "B_lower95 >= recorded_gap_U", rejected_if: "B_upper95 < recorded_gap_U"}
secondary: [W, R, R_Y, fully_charged_RESTART_minus_ONE_accuracy_pp, fully_charged_tokens_k, U]
```

## Design

- **Manipulated variable:** the elapsed-token landmark at which continuations are re-sampled from an attempt's own exact prefix (8,000 versus 16,000), at a fixed further budget of 8,000 tokens. The fresh-restart comparator is q_i(Δ).
- **Controlled variables:**
  - Problem.
  - Attempt: the W contrast is paired within attempt.
  - Prompt (the existing S0 Euler prompt in `tir_submit.py`, no OWN/BLIND).
  - Sampling: medium effort, temperature 1.0, top-p 0.95.
  - Limits: 64k context, 38k overall cap, tool limits unchanged.
  - Serving configuration and checkpoint hash.
- **Strongest simple baseline:**
  - For the mechanism: the memoryless null (C = 0) and the fresh restart q_i(Δ).
  - For C-0118: ONE (keep the first attempt's answer, including a non-submitted fallback) and RESTART as defined in E-0100. RESTART takes the first `submitted` answer within 38k, uses at most two attempts, and scores no submission as wrong.
- **Model / data:**
  - Model: gpt-oss-120b.
  - Problems: all 170 Euler problems (`euler` + `eulert`). No selection by past correctness.
- **Base generation:**
  - 4 fresh attempts per problem, seed labels 57001–57004, using the instrumented runner.
  - The runner is `tir_submit.solve`, extended to persist every request's prompt token ids, generated token ids, usage, finish and stop reason, and sampled logprobs where exposed.
  - It also persists full tool code and full tool output before truncation, a per-token generated/non-generated mask, and cell boundaries.
  - Internal exception retries (at most 2 executions, as now) are logged, and both are charged.
- **Branching:**
  - Prefix: for each attempt still running at t ∈ {t1, t2}, the prefix is the full token sequence up to and including its t-th generated token. This can cut inside a message.
  - Kernel state: a new `python -I` child re-runs, in order, every tool cell that finished before that position. Each replayed output is compared with the logged output, and any mismatch is flagged.
  - Draws: K = 4 continuations per prefix. Request seed = crc32(attempt id | t | k). The original attempt's own continuation is kept as a fifth draw, in a sensitivity analysis only.
  - Each branch runs the normal loop with generation limited to t + Δ; the `unsubmitted_messages` nudge is unchanged.
  - Outcome: whether `submit` is called within (t, t+Δ], and the offline correctness of that submission.
- **Seeds:** 4 independent base seeds; 4 branch seeds per prefix (more than 3).
- **Hard budget rule:** problems are processed in SHA-256 order of `T05-57|<id>`. If the 16 GPU-h cap is reached, generation stops. If fewer than 80% of problems are complete, the outcome is infeasible as designed.

### Step 0 (0 GPU, before anything else)

1. **Power.** From the 12 E-0100 files (`results/x44/tirsub3_S0_{euler,eulert}_medium_s{21..26}.jsonl`, on gpu-server):
   - Count attempts still running at 8k and at 16k per problem.
   - Compute the pooled residual 8k-window submission rate among them.
   - Simulate the registered C and W estimators with 4 base seeds, K = 4, under C = 0 and under C = −0.12 (hazard ratio 2/3).
   - Report MDE = 2.80 × the clustered bootstrap SE.
   - Apply the gate in the predictions block.
2. **E-0100 label audit.** Claude labels every E-0100 rotation where RESTART and ONE differ in correctness: gold validity, `RC.norm` normalisation, and whether ONE's answer came from `submit` or free text. This gives ε for the historical +0.78 U gap.

### Dry run

- Scope: 5 problems (first in hash order) × 2 base seeds (57091, 57092), plus branches for any attempts still running at a landmark.
- Checks:
  - Throughput.
  - Replay-mismatch rate.
  - Usage reconciliation: the sum of per-request usage equals the cumulative count.
  - Exact prefix length, i.e. a branch's first new token sits at generated index t+1.
- Then one quick Codex pre-flight, then production.
- Dry-run rows are excluded from the estimates but charged to the experiment total.

### Known-answer / sanity tests

1. **Simulation.** Planted constant hazards per problem, with heterogeneous λ_i drawn from Beta-like spread, must give C's interval covering 0, while the pooled, problem-ignoring contrast is negative. Planted κ = 2/3 must give C within its interval. Planted attempt-level fixed heterogeneity must give W ≈ 0 with C < 0.
2. **Mechanical.** A branch at t whose first forced tokens are the original's next 20 tokens must reproduce the logged token ids exactly; this checks the prefix construction.
3. **Accounting fixtures.** A failed execution followed by a successful retry, two failed executions, and a submission exactly at the cap must give the declared eligibility and costs.
4. **Scorer.** The scorer reproduces E-0100's logged numbers on E-0100's rows: ONE 50.7% at 10.53k, RESTART 53.3% at 14.28k.

## Metrics

- **Primary:** C, with a 95% problem-clustered bootstrap interval (B = 20,000, seed 20261257).
- **Secondary:**
  - W and R, each with its interval.
  - R_Y, the policy quantity for C-0100.
  - From the 4 base seeds (4 cyclic rotations; attempt 2 = next seed), fully charged RESTART − ONE accuracy (points) and generated tokens (thousands), including failed retries.
  - U = 100·acc − 0.5·ktok.
  - Prefill tokens and active-parameter × token proxies reported separately (5.1B active).
  - B for C-0118, using a grading audit of every discordant rotation plus a 10% probability sample of agreement rotations (audit seed 57049), with worst-case bounds for cases not inspected.
- **Traces:**
  - Finish-kind distribution of branches: submitted, stop, calls, length, error.
  - Replay-mismatch stratum.
  - Logprob-based entropy over the last 1,000 tokens before each landmark, descriptive only.

## Decision rule (outcome → next action)

| Outcome | Interpretation | Claim status change (proposed for the A gate) | Next stage |
|---|---|---|---|
| Power gate fails after the K escalation | Infeasible as powered | None | P: redesign, e.g. a larger Δ or a pooled family |
| C upper bound < 0 and W upper bound < 0 | Runaway carried by prefix state | C-0113 supported, C-0114 refuted, C-0122 supported (Euler scope) | P: restart-at-t method if R_Y > 0, with TAAR (arXiv:2601.11940) as related work |
| C upper bound < 0 and W inside ±0.06 | Decline comes from selection of attempts that were bad from the start | C-0113 supported, C-0114 refuted, C-0122 refuted | P: early-detection or difficulty-allocation ideas |
| C inside ±0.06 | No within-problem decline at this resolution | C-0114 supported for the window, C-0113 refuted | P: lower-cap restarts closed on Euler |
| Interval spans 0 and is wider than ±0.06 | Imprecise | None | P or A, with the imprecision recorded |
| Upper bound of B < recorded gap (Euler) | Artifacts do not explain the gain | C-0118 refuted for Euler | — |
| Lower bound of B ≥ recorded gap | The gain is an artifact | C-0118 supported for Euler; C-0100 note updated | P: re-scope the thread |
| More than 20% of branches have a replay mismatch and results change when they are excluded | Instrument confound | None | Repair, then re-run |

## Budget

- Max GPU-hours: 16 (hard). Estimated about 10:
  - base: 680 attempts × about 11k tokens ≈ 7.5M generated tokens;
  - branches: about 375 prefixes × 4 × at most 8k ≈ 10M tokens;
  - throughput: E-0100's ≈ 10.7M generated tokens took an unverified ≈ 6 GPU-h; the dry run measures it.
- Max wall-clock: 24 h on gpu-server GPUs 0–7.
- CPU: under 1 CPU-h for step 0, scoring and simulation.

## Pseudocode

```
# step 0 (0 GPU)
E = load E-0100 rows; surv8, surv16 = per-problem counts with out_tokens>8000 / >16000
r8 = pooled P(submitted and out_tokens<=16000 | out_tokens>8000)
mde = simulate(C, W estimators; 4 base seeds, K=4, null and kappa=2/3) -> 2.80*SE
if mde > 0.12: K2 = 8; mde = resimulate(); if mde > 0.12: report INFEASIBLE_AS_POWERED; stop
label_audit(E-0100 discordant rotations)
# dry run, Codex pre-flight
for p in hash_order(EULER170):
    for s in 57001..57004: A[p,s] = solve_logged(p, s)            # full ids, usage, retries
    for a in A[p,*]:
        for t in (8000, 16000):
            if alive(a, t):
                pre = prefix_ids(a, t); ker = replay_cells(a, t)   # flag mismatch
                for k in 1..K: b = continue_logged(pre, ker, seed=crc(a,t,k), limit=t+8000)
                    record(sub = b.submitted_by(t+8000), y = grade_offline(b), cost = b.usage)
    if gpu_h_used >= 16: break
C, W, R, R_Y = contrasts(); CI = cluster_bootstrap(problems, 20000, 20261257)
RESTART/ONE fully charged on 4 rotations; grading audit -> B; report trade-off table
```
~~~

~~~prereg
# Preregistration — Fresh MathConstruct RESTART pilot with full accounting (corrected iteration-49 design)

- Type: poc (pilot tier; reports trade-off numbers and traces; no claim promotion)
- Part and setting: Part A; standard no-check setting (prompt S0; no OWN self-test, no BLIND check, no format-rejection feedback). Grading is offline.
- Target claims: C-0118 (artifacts explain the utility gain), C-0117 (baseline mixtures explain the frontier gain); parent C-0100.
- Question: On fresh no-check MathConstruct attempts, does two-attempt RESTART keep a favourable accuracy–tokens trade-off against ONE, ASC-2 and ALWAYS-SHORTER after full request accounting and a grading audit?
- Changes from the rejected iteration-49 version:
  1. ASC-2 agreement uses the project's existing normalised comparison (`restart_confirm.ans`, i.e. `RC.norm` of the extracted boxed answer), the same as E-0100 and P01. Exact-string agreement is reported only as a sensitivity row.
  2. Arm names are defined wherever they appear.

## Hypotheses under test & predictions

Accuracy and cost of RESTART versus ONE:
- A_R = E[S1·Y1 + (1−S1)·S2·Y2], where S_j means attempt j submitted within 38k and Y_j means it is correct.
- A_ONE = E[Y1_any], the correctness of attempt 1's answer whether submitted or not.
- K_R = E[K1 + (1−S1)·K2], with every execution and failed retry charged.

| Hypothesis | Predicted if true | Predicted if false |
|---|---|---|
| C-0117 (baseline mixtures) | Frontier gap g = A_R − F(K_R) ≤ 0, where F is the best mixture of ONE, ASC-2 and ALWAYS-SHORTER at RESTART's cost | g's lower bound > 0 (restricted panel only) |
| C-0118 (artifacts) | Correction B ≥ recorded RESTART − comparator utility gap on the same rows | Upper bound of B < recorded gap |
| Genuine recovery | Correct second-attempt submissions exceed lost first-answer credit after correction | Corrected difference ≤ 0 |

```predictions
setting: no_check
tier: pilot
model_scope: gpt-oss-120b
family: mathconstruct_mcong
primary_metric: restricted_frontier_accuracy_gap_pp
baseline_panel: [ONE, ASC-2, ALWAYS-SHORTER]
asc2_agreement: "restart_confirm.ans (RC.norm of extracted boxed answer); exact-string as sensitivity"
restart: {maximum_attempts: 2, cap_generated_tokens: 38000}
baseline_mixture_explanation: {frontier_gap_pp_lte: 0}
artifact_explanation: {correction_B_gte_recorded_utility_gap: true}
planning_mde_accuracy_pp: 1.6
mde_formula: "2.80 * source-problem-clustered bootstrap SE"
underpowered_action: "run the fixed pilot; no confirmatory interpretation; redesign before any confirm tier"
claim_promotion: false
```

## Design

- **Manipulated variable:** the answering policy applied to a shared bank of fresh attempts:
  - ONE: keep attempt 1's final answer, including a parsable non-submitted fallback.
  - RESTART: the first `submitted` answer within 38k; at most 2 attempts; no submission scores as wrong.
  - ASC-2: if the normalised answers of attempts 1 and 2 agree, return attempt 2's answer. Otherwise buy attempt 3 and return the latest non-empty answer, in the order 3, 2, 1.
  - ALWAYS-SHORTER: buy 2 attempts and keep the answer with fewer generated tokens; a tie keeps attempt 1.
- **Controlled variables:** the S0 prompt, the model, medium effort, temperature 1.0, top-p 0.95, the 38k cap, 64k context, unchanged tool limits, and the checker version (the repaired statement checker, E-0004).
- **Strongest simple baseline:** the best mixture of ONE, ASC-2 and ALWAYS-SHORTER at RESTART's mean cost. Results are not described as beating PHP, short-m@k (arXiv:2505.17813), online DeepConf, PROV2 or ESC, because those are not measured here.
- **Data:**
  - All `mcong` instances from `$POC_DATA/construct/instances_g.jsonl` (the existing 276-instance panel) through `run_compute.problems("mcong")`.
  - Source-problem clusters use the ID prefix before `__`.
  - The manifest is frozen, with hashes of data, prompt, runner, parser and checker.
- **Seeds:** 6 fresh attempts per instance (labels 57101–57106) and 6 cyclic rotations, averaged within instance. Rotations are not replications.
- **Logging:** the same instrumented runner as the Euler prereg (full ids, usage per request, retries charged, full tool output, logprobs where exposed).
- **Known-answer / sanity tests:**
  1. The scorer reproduces E-0100's Euler numbers when given E-0100's rows.
  2. A candidate placed exactly on a baseline chord gives g = 0; a baseline added above the chord gives g < 0.
  3. Retry and cap-boundary fixtures give the declared costs.
  4. The checker accepts known valid constructions and rejects mutated ones, for the dry-run classes.
  5. Usage reconciles per request.
- **Dry run:** 5 source clusters × 2 attempts (labels 57191, 57192). It measures throughput, the MDE projection and logging completeness, followed by one Codex pre-flight.

## Metrics

- **Primary:** each arm's (accuracy, fully charged generated tokens) point. RESTART's frontier gap g against the restricted panel, with simultaneous bootstrap bounds over the arms' accuracies and costs (20,000 source-problem resamples, seed 20261258).
- **Secondary:**
  - Paired accuracy and token differences against each arm.
  - U = 100·acc − 0.5·ktok.
  - Active-parameter × token proxies.
  - B per comparator, from a grading audit of every rotation where any two arms disagree plus a 10% probability sample of agreement rotations (audit seed 57149), with worst-case bounds for cases not inspected.
- **Traces:** finish kinds (submitted, stop, calls, length, error), cap hits, retry charges, lost first-answer credit, gross correct second submissions, and P(correct | not submitted).

## Decision rule (outcome → next action)

| Outcome | Interpretation | Claim status change | Next stage |
|---|---|---|---|
| Corrected g > 0 with positive U against the best measured comparison | Promising pilot on a restricted panel | None (pilot) | P: powered confirmation, adding PHP and short-m@k |
| Corrected g ≤ 0, or the gain disappears after corrections | Fails the pilot screen; the report says which channel (comparator, grading or cost) | None; C-0117/C-0118 notes updated | P |
| Intervals too wide | Imprecise | None | P: redesign |
| Population, accounting or execution not obtainable within limits | Infeasible as designed | None | P |

## Budget

- Max GPU-hours: 8 (hard). Estimated ≈ 5: 1,656 attempts × about 5k tokens ≈ 8.3M generated tokens. The dry run measures this.
- Max wall-clock: 12 h on gpu-server.

## Pseudocode

```
M = manifest(mcong); dry_run(); codex_preflight()
for p in hash_order(M): for s in 57101..57106: A[p,s] = solve_logged(p, s)
for p, rot in instances x 6 rotations:
    a,b,c = A[p,rot], A[p,rot+1], A[p,rot+2]
    ONE=(y(a),K(a)); RESTART=first_submitted(a,b,cap=38000)
    ASC2 = (y(b),K(a)+K(b)) if ans(a) and ans(a)==ans(b) else (latest_nonempty(c,b,a), K(a)+K(b)+K(c))
    SHORT = (y(b) if tok(b)<tok(a) else y(a), K(a)+K(b))
grading_audit(discordant + 10% agreement sample); B per comparator
frontier g with simultaneous source-cluster bootstrap; MDE report; trade-off table
```
~~~

~~~brief
**What changed.** The RESTART thread now has two runnable fresh-generation designs instead of a rejected one. The first tests directly whether long-running attempts get stuck. The second gives the first standard-setting MathConstruct comparison.

**Question.** Is RESTART's gain on Project Euler real, and why does it work? RESTART means: if the first attempt does not submit an answer within 38,000 generated tokens, start one fresh attempt. Two explanations compete. In one, attempts get "stuck" as they run longer (C-0113, within-problem runaway). In the other, some problems are simply hard and the attempt itself does not worsen (C-0114, problem heterogeneity).

**Result.** Experiment 1 generates fresh Euler attempts with full logging. For attempts still running at 8,000 and at 16,000 tokens, it re-samples four continuations from the attempt's own exact text and records whether they submit within the next 8,000 tokens. If nothing gets stuck, the two rates are equal by construction; if attempts get stuck, the later rate is lower. The same rows also re-measure RESTART against ONE (keep the first attempt's answer) with every token charged and grading audited. Experiment 2 repeats the RESTART comparison on MathConstruct. It compares against ONE, ASC-2 (stop if the first two answers agree, otherwise buy a third) and ALWAYS-SHORTER (buy two, keep the one with fewer tokens).

**Why we think so.** This is reasoning only. The current gain, +2.65 accuracy points for +3.75 thousand tokens over ONE in E-0100, is recorded and not yet audited. A verified paper (Thinking Traps, TAAR) reports that early wrong commitments trap long reasoning.

**What would prove it wrong.** Equal submission rates at 8,000 and 16,000 tokens would rule out getting stuck. Audit corrections as large as the recorded gain would show the gain is an artifact.

**Disagreements.** None yet; the other model reviews at this gate.

**Next.** Step 0 is a zero-GPU power check on E-0100's records, then about 10 GPU-hours (Euler) plus about 5 (MathConstruct).
~~~

## Parking lot
- A no-check restart triggered at a fixed token count, or by a generation-side trap signal, as a Part A method. It is designed only if experiment 1 finds W < 0 and R_Y > 0, with TAAR (arXiv:2601.11940) as the closest work.
- PHP-hinted restart (C-0116) remains with the main thread's C-0085 (hinted versus fresh second attempts on Euler).

## Vote

Both preregs are executable as written, and each has a computed gate before generation. Once queued, this thread's experiments are pending, so A is the valid next stage. While they run, the engine pauses this thread's idea work, which is the intended behaviour. Priority stays high: experiment 1 can decide the mechanism behind the only positive Part A frontier signal.

```vote
next: A
focus: [C-0113, C-0114, C-0122, C-0118, C-0117]
reason: "Run the Euler prefix-branching test (whether attempts still running at 16k tokens submit less often in the next 8k than at 8k, which separates attempts getting stuck from problems simply being hard) and the fresh MathConstruct RESTART pilot with full cost and grading audit, then analyse."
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

Sources:
- [arXiv:2505.17813 — Don't Overthink it](https://arxiv.org/abs/2505.17813)
- [arXiv:2601.11940 — Thinking Traps in Long Chain-of-Thought](https://arxiv.org/abs/2601.11940)
- [arXiv:2603.07197 — Re²](https://arxiv.org/abs/2603.07197)
- [ACL Anthology search hit (Findings 2026)](https://aclanthology.org/2026.findings-acl.1930/)