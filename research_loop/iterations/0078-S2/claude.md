## S2 problem discovery, iteration 78

**Summary.** No search lens was supplied, so I used assumption mining on the cost metric, plus a power gate on the one focus item, C-0122 (construction size may reverse shortness alignment). I found one new problem that I think is the most important this scan. Every cost in this project is generated tokens only, although the tool-loop runner re-sends the full context on every call and records that re-sent amount without charging it. I also computed from the stored numbers that C-0122 cannot be decided at its stated 0.10 precision on any panel we can build. I recommend parking it. I am fairly confident in the code reading, which I checked in this session. I am unsure how large the effect is, because I did not read the stored rows (see Open questions). Nothing here is a new measurement. Part P has no new finding.

## Analysis

### 1. New problem: the cost metric ignores context re-reading in multi-call tool sessions

**Statement.** In the gpt-oss tool-loop runners, the cost charged is generated tokens only. Each tool call re-sends the whole accumulated context as the prompt, and the runner records that amount without charging it. `kind`: problem. Parts A, B and P are all affected.

**Evidence.**
- In `poc/tir_submit.py` (lines 113–115), every loop iteration does `prefill += len(ids)` and calls the server with the full `ids`. The cost counter is `used += r.usage.completion_tokens`. The row stores `out_tokens`, `prefill_tokens`, `calls` and `tool_tokens` separately. [OBS:poc/tir_submit.py:113-115,147]
- The E-0100 scorer (`poc/restart_confirm.py:40`) builds each attempt's cost from `out_tokens` alone, and RESTART's cost is the sum of `min(tokens, cap)` over attempts. [OBS:poc/restart_confirm.py:2-3,40]
- The ledger has no claim that mentions input or prefill cost. A text search of `claims.jsonl` for "prefill", "input tokens" and "prompt tokens" returned nothing. [OBS:knowledge/claims.jsonl]
- Part B's plan charges active-parameter cost as P_active·(T_in + T_out). So the Qwen3-4B arms are charged input tokens, while the gpt-oss baselines they are compared to are not. [OBS:host/rloop/review/PARTB_PLAN.md]
- CHARTER §4 and the directives require every stage to be charged. The directive of 12-03 asks for FLOPs-proportional cost. [OBS:CHARTER.md] [OBS:process/directives.md]

**Why it matters.** The headline objective is accuracy at lower cost. If the cost axis omits a term that scales with the number of tool calls, rankings of policies that differ in call count or session length may be wrong. The tool-loop runner is the only system that has this term, so the asymmetry also biases the Part B versus gpt-oss comparison.

**Mathematical model.** Let a session make n calls. Let L₀ be the prompt length, g_c the tokens generated in call c, and t_c the tool-output tokens added after call c. The context seen at call c is L_c = L₀ + Σ_{c'<c}(g_c' + t_c'). Define the charged cost as

C = P_active·(T_out + κ·Σ_c L_c), with T_out = Σ_c g_c.

Here κ = 0 is the current accounting. κ = 1 is the FLOPs bound with no prefix caching. A prefix cache puts the effective κ between the two. For roughly constant per-call growth d, Σ_c L_c ≈ nL₀ + d·n(n−1)/2. The ratio of prefill to generated tokens therefore grows about linearly in n. Long 200-call sessions and short ones then differ in cost by far more than their generated-token ratio suggests. [INFER] If a session made about 30 calls at about 350 tokens per call, Σ L_c would be an order of magnitude above T_out. That number is illustrative only and not measured. [SPEC]

**Contradictable prediction.** On the fresh E-0100 Euler rows (gpt-oss-120b, seeds 21–26), recompute U with κ = 1 and with κ = 0. The sign of (RESTART utility minus the utility of the ONE–ASC-2 matched-cost mixture) is predicted to be the same under both. A flip in sign falsifies it. A prefill-to-output ratio that differs by less than about 15% across the ONE, RESTART and ASC-2 arms would show the issue is a non-problem for this comparison.

**Fundamental or engineering.** Mostly engineering: a missing column in the scorer. It becomes fundamental only if the ranking flips, because then "fewer generated tokens" and "less compute" disagree for tool-loop policies.

**Closest work.**
- *Beyond Accuracy: Unveiling Inefficiency Patterns in Tool-Integrated Reasoning*, arXiv:2604.05404. The abstract proposes Prefill Token Equivalents (PTE), a metric that puts reasoning and tool-use cost on one scale. It reports that PTE tracked wall-clock latency better than token counts in a high-concurrency test, and that higher-PTE trajectories tend to be less accurate. Only the abstract was inspected. The abstract does not define PTE in detail, and the paper concerns tool-integrated reasoning in general, not no-check restart policies. [FACT:arXiv:2604.05404]
- *Don't Break the Cache: An Evaluation of Prompt Caching*, arXiv:2601.06007. Search results show it measures prompt-caching effects on agent cost and latency. I read only the result listing, not the abstract. It motivates treating κ as a bracket, not a constant. [FACT:arXiv:2601.06007]

Neither paper tests whether a utility ranking among sampling policies flips under input-token charging.

**Uncertainty.** This is a non-problem if the serving stack's prefix cache makes κ_eff near 0, or if the prefill ratio is similar across arms. I did not check whether prefix caching was on. The cheapest check is to read the stored `prefill_tokens` field and the vLLM launch flags.

**Cheapest experiment.** About 0 GPU-hours. It is a rescore of fresh E-0100 rows, plus making sure future T05 and T06 runs log prefill_tokens, tool_tokens and calls. Under the project's own rules, Claude performs it. I did not, because it is a measurement and not part of this stage.

**Power gate (rule 11).** The question is a recomputation, not a new sampling experiment, so there is no new variance to power. The decision threshold is not free, though. The RESTART-minus-ONE accuracy interval in E-0100 is +2.65 [+1.57, +3.82] points. That is a standard error of about 0.57 points and a minimum detectable effect (MDE) of about 1.6 points for that contrast. The utility-versus-mixture contrast is noisier. [OBS:host/rloop/experiments/E-0100/results/jobs/score_20261202192942.log] [INFER]

### 2. Arithmetic added to existing claims (no new claim)

These use the unaudited E-0100 numbers: ONE 50.7% at 10.53k tokens, RESTART 53.3% at 14.28k, ASC-2 54.1% at 27.09k, ALWAYS-SHORTER 51.9% at 21.06k. [OBS:experiment results log above]

- **Matched-cost mixture (C-0117).** At RESTART's cost, the ONE–ASC-2 chord has weight w = (14.28 − 10.53)/(27.09 − 10.53) = 0.226 on ASC-2. Its accuracy is 50.7 + 0.226 × 3.4 = 51.47%. RESTART sits +1.83 points above that chord. ALWAYS-SHORTER sits −0.96 points below the chord at its own cost. The 1.83-point lift is about one MDE of the simpler RESTART-minus-ONE contrast, so it may well be imprecise. The chord contrast has a larger standard error. [INFER]
- **Opposing biases (C-0143).** RESTART scores no-completion as wrong, while ONE keeps fallback answers. That biases RESTART downward. Usage from failed exception runs was overwritten, not charged. That biases RESTART's cost downward. The net direction is unknown. [OBS:knowledge/claims.jsonl C-0143]
- **Problem-level persistence of non-submission (C-0114, C-0145).**
  - Of 1,020 first attempts, 242 ended without a submission (23.7%). Of those 242 second attempts, 138 also did not submit (57.0%).
  - Under exchangeable attempts with per-problem failure probability q, P(fail₂ | fail₁) = E[q²]/E[q]. That gives E[q²] = 0.135 and Var(q) = 0.135 − 0.0563 = 0.079, about 44% of the maximum possible variance 0.181 at that mean. [INFER]
  - So non-submission is strongly a problem-level trait. A same-prompt restart rescues at most about 43% of failures whatever the cutoff. Whether rescued answers are correct is unknown. [INFER]

### 3. C-0122 (focus): construction size and shortness alignment

Nothing new has been measured on it. A power gate on stored numbers now says it cannot be decided at its stated precision.

- **Historical data.** The pooled within-pair rate is 0.661 with a simultaneous interval [0.545, 0.770] on MathConstruct (C-0054). Treat the standard error as about 0.05. Splitting the pairs into two equal strata gives a difference standard error of about 0.10. MDE ≈ 2.80 × 0.10 ≈ 0.28 probability units. [OBS:knowledge/claims.jsonl C-0054] [INFER]
- **Target.** The ledger's practical contrast is 0.10. Reaching it would need about (0.28/0.10)² ≈ 8 times more discordant-problem information. MathConstruct has 503 problems, versus the 276 used. Even all 503 would give an MDE of about 0.21. [INFER]
- **Qwen3 panel.** The retained E-0102 calibration found only 2 of 10 problems with mixed correctness. A 64-instance panel would then hold about 13 mixed problems, about 6 per stratum, giving an MDE of about 0.5 or more. [OBS:experiment/results/calibration.json] [INFER]
- **Selection concern.** The earlier completion-selection concern (a token cap changes which attempts complete) still applies on top. [OBS:prev/synthesis.md]
- **What would revive it.** A size contrast with an effect of at least about 0.25 expected on a panel large enough for that MDE, or a prior pooled finding that size reverses the sign.
- **Status.** This is not falsified. It is infeasible at the stated precision. I propose `parked`, with the revive condition stated. A one-line pre-registered size stratification inside any existing panel costs nothing and may still be reported descriptively.

## Open questions

1. Is the prefill-to-output ratio similar across arms (about 15% or less)? Cheapest check is a read of the stored `prefill_tokens` field on E-0100 rows. 0 GPU-hours. I did not read those rows in this session.
2. Was prefix caching on in the vLLM launches? Cheapest check is the launch flags and server logs.
3. Are fallback answers on non-submitting first attempts more or less often correct than correctly submitted rescues? That decides whether RESTART's accuracy lift comes from rescues or from scoring. Cheapest check is a field read on fresh E-0100 rows.

## Ranked shortlist

Ranked by (significance × probability real) / cost to verify.

1. **C-0160 (new): uncharged context re-reading.** Highest significance, probability real is high because the code confirms the omission, and it costs about 0 GPU-hours.
2. **C-0122: construction size and shortness alignment.** Plausible, but the computed MDE is about 2–3 times the target even on all of MathConstruct and about 5 times on the Qwen3 panel. Park it.

## Knowledge updates

```claims-jsonl
{"op":"add","id":"C-0160","kind":"problem","title":"Uncharged context re-reading in tool-loop sessions","statement":"In the gpt-oss tool-loop runners the charged cost is generated tokens only, although every tool call re-sends the whole accumulated context and the runner records but does not charge that prefill, so utility comparisons among policies that differ in the number of calls or session length (restart, agreement sampling, keep-the-shorter, small-to-large cascades) may rank differently under compute-proportional cost than under generated-token cost.","status":"open","evidence":[{"type":"log","ref":"poc/tir_submit.py:113-115,147 (prefill_tokens accumulated per call; cost counter is completion_tokens)"},{"type":"log","ref":"poc/restart_confirm.py:2-3,40 (cost is the sum of min(out_tokens, cap))"},{"type":"log","ref":"host/rloop/review/PARTB_PLAN.md (Part B charges P_active times T_in + T_out)"},{"type":"citation","ref":"arXiv:2604.05404"}],"parents":["C-0100","C-0143"],"predictions":["On the fresh E-0100 Euler rows, recomputing utility U = 100 times accuracy minus 0.5 times thousands of charged tokens with prefill weight kappa = 1 and with kappa = 0 gives the same sign for RESTART minus the matched-cost mixture of one attempt and ASC-2, and the prefill-to-output ratio differs across the compared arms by less than about 15 percent."],"falsified_by":"A sign flip of that utility contrast between kappa = 0 and kappa = 1, or a prefill-to-output ratio that differs across arms by more than about 15 percent, shows the accounting matters for the ranking; a ratio that is similar across arms, or prefix caching that makes the effective weight near zero, shows it is a non-problem for this comparison.","source":"A"}
{"op":"update","id":"C-0122","status":"parked","notes":"Iteration 78 computes the power gate from stored numbers. The pooled shorter-is-correct rate 0.661 with simultaneous interval [0.545, 0.770] implies a standard error near 0.05, a two-stratum difference standard error near 0.10 and a minimum detectable effect near 0.28 probability units on 276 instances, near 0.21 even on all 503 MathConstruct problems, against the 0.10 target. The retained Qwen3-4B calibration had 2 of 10 problems with mixed correctness, which would give an even larger minimum detectable effect. This is an infeasible-at-stated-precision outcome, not a falsification. Revive if a panel gives an expected minimum detectable effect of at most 0.10, or if a prior pooled analysis shows size reverses the sign. Reasoning only, from reported intervals.","source":"A"}
{"op":"update","id":"C-0117","notes":"Iteration 78 arithmetic on the unaudited E-0100 numbers: the matched-cost chord between ONE (50.7% at 10.53k tokens) and ASC-2 (54.1% at 27.09k) at RESTART's cost (14.28k) is 51.47%, so RESTART (53.3%) is +1.83 points above it, about one minimum detectable effect of the simpler RESTART-minus-ONE contrast (standard error about 0.57 points), while ALWAYS-SHORTER (51.9% at 21.06k) is 0.96 points below the chord at its own cost (52.86%). RESTART scores no-completion as wrong while ONE keeps fallback answers, and failed-exception usage was not charged. Reasoning only; no measurement.","source":"A"}
{"op":"update","id":"C-0114","notes":"Iteration 78: in unaudited E-0100, 242 of 1,020 first Euler attempts did not submit (23.7%) and 138 of those 242 second attempts did not submit either (57.0%). Under exchangeable attempts this implies E[q^2] = 0.135 and Var(q) = 0.079 for the per-problem non-submission probability q, about 44% of the maximum 0.181 at that mean, so non-submission looks like a strong problem-level trait. Reasoning only, from reported counts.","source":"A"}
```

```refs-jsonl
{"id":"arXiv:2604.05404","title":"Beyond Accuracy: Unveiling Inefficiency Patterns in Tool-Integrated Reasoning"}
{"id":"arXiv:2601.06007","title":"Don’t Break the Cache: An Evaluation of Prompt Caching"}
```

```matrix-csv
arXiv:2604.05404,"Beyond Accuracy: Unveiling Inefficiency Patterns in Tool-Integrated Reasoning","Tool-integrated reasoning on five benchmarks","Latency and cache effects of tool calls are not captured by token counts","Prefill Token Equivalents (PTE) metric that puts reasoning and tool cost on one scale","Abstract fetched this session","Does not test no-check sampling or restart policies; PTE definition not in the abstract","Closest accounting work for C-0160: we need a prefill-aware charge for the gpt-oss tool loop"
arXiv:2601.06007,"Don’t Break the Cache: An Evaluation of Prompt Caching","Agent sessions with prompt caching","Cache hits change cost and latency","Empirical caching evaluation","Title and snippet seen in search results; abstract not read","Not about math policies","Motivates bracketing the prefill weight kappa between 0 and 1 instead of assuming one value"
```

~~~brief
**What changed.** We found that the cost we charge tool-loop answers leaves out the context the runner re-sends on every call, and a power check shows the construction-size question cannot be decided.

**Question.** Is the accuracy–tokens comparison between our policies fair, and can we test whether output size reverses the "shorter is correct" signal?

**Result.** The gpt-oss tool-loop code re-sends the whole conversation at each tool call and records that amount, but the scorer charges only generated tokens. New problem C-0160 (uncharged context re-reading) asks whether the ranking of RESTART, agreement sampling and one attempt changes when it is charged. On the size question, C-0122 (output size may reverse shortness alignment), the computed minimum detectable effect is about 0.2–0.3 against a 0.10 target, so we propose parking it.

**Why we think so.** Code reading confirms the omission. The size result is reasoning from reported intervals, not a new measurement. Neither has been tested by an audited experiment.

**What would prove it wrong.** C-0160 is a non-problem if prefix caching makes the extra cost near zero, or the extra cost is similar across the compared policies. C-0122 comes back if a panel can reach a detectable effect of 0.10.

**Disagreements.** None yet; this is single-author and awaits review.

**Next.** Rescore the fresh Euler restart rows with and without the re-sent context, at about 0 GPU-hours, and log it in every future run.
~~~

```vote
next: P
focus: [C-0160]
reason: "The cost metric charges only generated tokens while tool-loop sessions re-send their whole context each call, so a zero-GPU rescore of the fresh restart rows is the cheapest way to learn whether any accuracy–tokens ranking changes; the construction-size question is parked because its detectable effect is far above the 0.10 target."
est_cost_gpu_h: 0
unresolved_fatal: []
kill: []
park: [C-0122]
kill_direction: false
exploration_exception: false
calibration_passed: null
split: []
priority: normal
escalate: false
escalate_reason: ""
```