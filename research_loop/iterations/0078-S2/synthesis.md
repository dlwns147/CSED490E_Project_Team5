## S2 problem discovery, iteration 78 — final version after review

**Summary.** No search lens was supplied, so I used assumption mining on the cost metric, plus a power check on the focus item C-0122 (construction size may change how well "shorter is correct" works). After the review I narrowed both findings.

- **Cost accounting.** The generated-token cost that the inspected runner and scorer charge omits the context the runner re-sends on every tool call, and the runner records that amount without charging it. I confirmed this in code. It is an evaluation requirement to attach to the two active method threads (T05 and T06). It is not a new research thread, and its effect on any ranking is unknown. The closest published work already covers the general issue.
- **C-0122.** I withdraw "infeasible, park it". The pooled historical interval does not give the variance of a size-stratum contrast, so feasibility is unknown. C-0122 stays open at low priority.
- **Evidence.** Everything here is reasoning from code and from reported numbers, with no new measurement. The code reading and the two paper titles were checked in this session. The paper claims come from abstracts only.

## Responses to the review

| Issue | Decision | What changes |
|---|---|---|
| C-0122 declared infeasible from a pooled interval | accept | Status stays `open`, priority low, feasibility unknown. The size contrast is estimated inside the fresh reward screen (see C-0122 below). |
| Requested prompt length is not uncached computation | accept | The claim is scoped to the inspected runner and scorer. I define requested input I and uncached input separately, and a single coefficient is only a sensitivity analysis. |
| Prediction and falsifier were backwards; the 15% ratio rule is invalid | accept | A ranking reversal now counts as support for the concern. The 15% rule is removed. The test is the frontier gap under each declared cost model. |
| Variance and "mixture is noisier" assertions | accept | The chord arithmetic is descriptive only. Population statements need the C-0117 paired problem-clustered bootstrap with the frontier refitted in each replicate. |
| C-0114 variance and cutoff-independent rescue ceiling | accept | The C-0114 update and the ceiling are deleted. |
| Accounting ranked as a new thread, and a standalone stored-row diagnostic | alternative | Accounting becomes a requirement inside T05 and T06 fresh evaluations, with no new thread and no standalone diagnostic. I keep one ledger question, C-0161, so the requirement stays visible and has a falsifier. A descriptive sensitivity re-scoring of the fresh E-0100 rows is part of T05's own analysis, not a stored-row diagnostic. |
| C-0160 id collision | accept | C-0160 stays as the replay hypothesis. The new question is C-0161. |
| Incomplete title for arXiv:2601.06007 | accept | I fetched the abstract page and use the exact title. Claims are limited to what the abstract says. |

## Analysis

### 1. Cost accounting in tool-loop runs (new question C-0161; Parts A and B)

**Statement.** In the inspected gpt-oss tool-loop runner and its E-0100 scorer, cost is generated tokens only, although the runner records the length of each re-sent request. `kind`: question. It supports the existing frontier threads and opens no new thread.

**Evidence.**
- In `poc/tir_submit.py`, each loop iteration adds the request length to `prefill_tokens` and calls the server with the full context. The cost counter is `completion_tokens`. [OBS:poc/tir_submit.py:113-115,147]
- The E-0100 scorer (`poc/restart_confirm.py`, the fresh Euler restart comparison) builds each attempt's cost from `out_tokens` alone, and RESTART's cost is the sum of `min(tokens, cap)` over attempts. [OBS:poc/restart_confirm.py:2-3,40]
- Part B's plan charges active-parameter cost on input plus output tokens, so small-model arms and gpt-oss baselines are currently charged on different bases. [OBS:host/rloop/review/PARTB_PLAN.md]
- The directive of 12-03 asks for FLOPs-proportional cost alongside tokens. [OBS:process/directives.md]

**What this does not show.** Requested prompt tokens are not computation actually done. Let L_c be the request length at call c and H_c the prompt tokens served from a reusable cache. The existing counter records I = Σ_c L_c. The quantity closer to real work is I_uncached = Σ_c (L_c − H_c). H_c is not recorded, and the initial prompt and newly appended tool output must be processed even with perfect prefix reuse. A single cache coefficient κ in C = P_active·(T_out + κ·I) is therefore a sensitivity assumption, not an identified serving-cost model. [INFER] Whether the omission changes any ranking is unknown.

**Closest work, which already covers the general problem.**
- *Beyond Accuracy: Unveiling Inefficiency Patterns in Tool-Integrated Reasoning*, arXiv:2604.05404. The abstract proposes Prefill Token Equivalents (PTE), a hardware-aware metric combining reasoning and tool-call cost, including recomputation after cache eviction and long tool outputs. It reports that PTE tracked latency better than token counts in a high-concurrency setting. [FACT:arXiv:2604.05404]
- *Don't Break the Cache: An Evaluation of Prompt Caching for Long-Horizon Agentic Tasks*, arXiv:2601.06007. The abstract reports that caching reduces cost and latency across three providers on more than 500 agent sessions, and that excluding frequently changing content from the cache works more reliably than caching everything. This shows cache effectiveness depends on the workload. It does not establish our stack's effectiveness. [FACT:arXiv:2601.06007]

The remaining project question is only whether consistent accounting changes our measured frontier conclusions. This is an evaluation repair, not a new methods gap. [INFER]

**Requirement for T05 and T06 evaluations.**
- Report separately: accuracy, generated tokens, requested input tokens, active-parameter-token cost, and the registered utility U = 100·acc − 0.5·ktok (unchanged).
- Log cache reuse and timing where observable, and mark anything unobservable as unknown.
- Treat κ-based rescoring as sensitivity analysis over a declared range of κ.

**Prediction that can fail.** For each declared cost model (κ = 0, a mid value, κ = 1), define Δ = accuracy of the candidate minus the measured-baseline frontier at the candidate's cost. Rebuild the ONE–ASC-2 matched-cost mixture on that model's cost axis. Use the C-0117 procedure: paired problem-clustered resampling with the frontier refitted inside each replicate. Three outcomes are kept apart:
- a detected sign reversal of Δ between cost models, which supports the concern that accounting matters;
- robustness, meaning the CI of Δ keeps its sign over the declared κ range;
- imprecise, meaning the CI of Δ spans zero under some cost model.

Detectable effects come from this endpoint's bootstrap standard error, not from another contrast. [INFER]

**Non-problem conditions.** Effective caching near total reuse with a small uncached fraction, or robustness over the declared κ range.

**Cost.** About 0 extra GPU-hours. It is a logging requirement in fresh runs, plus a descriptive κ-sensitivity re-scoring of the already-fresh E-0100 rows inside T05's analysis. Claude does the rescoring.

### 2. Descriptive arithmetic on C-0117 (no population claim)

On the unaudited E-0100 aggregates, ONE gets 50.7% at 10.53k tokens, RESTART 53.3% at 14.28k, ASC-2 54.1% at 27.09k and ALWAYS-SHORTER 51.9% at 21.06k. The ONE–ASC-2 chord at RESTART's cost has weight 0.226 on ASC-2, giving 51.47%. RESTART sits 1.83 points above that chord, while ALWAYS-SHORTER sits 0.96 points below the chord at its own cost. These are rounded aggregates and describe the sample only. A population statement needs the C-0117 bootstrap above. [OBS:host/rloop/experiments/E-0100/results/jobs/score_20261202192942.log] [INFER]

RESTART and ONE are scored asymmetrically: RESTART scores non-completion as wrong, while ONE keeps fallback answers. Usage from failed exception runs was overwritten rather than charged. The net bias on the contrast is unknown. [OBS:knowledge/claims.jsonl C-0143]

I withdraw my earlier C-0114 arithmetic. Exchangeability does not remove the within-problem covariance term, and a cutoff-independent rescue ceiling is not identified. The recorded persistence is descriptive only: 138 of 242 second attempts also did not submit, where 242 of 1,020 first attempts did not submit. It describes those seed rotations under that policy.

### 3. C-0122 (focus): construction size and shortness alignment

The target contrast is δ = r_large − r_small, where r is the within-pair rate that the shorter completed attempt is the correct one. The standard error of δ̂ must come from the specified size strata and source-problem clustering, and MDE ≈ 2.80·SE(δ̂). [INFER]

- **Pooled interval.** The pooled MathConstruct rate (0.661, simultaneous interval [0.545, 0.770] in C-0054) is a different endpoint. It does not give the size-stratum variance, how informative problems split across strata, or dependence among related instances. [OBS:knowledge/claims.jsonl C-0054]
- **Rough scale only.** If strata were equal and independent, SE(δ̂) would be at least about √2 times the pooled SE of roughly 0.05, so about 0.07 or more. That implies an MDE of at least 0.2, well above the 0.10 target. This is a heuristic with unknown correlation structure, not a feasibility verdict. [INFER]
- **Qwen3 calibration.** The retained E-0102 calibration found only 2 of 10 problems with mixed correctness. That signals sparse informative outcomes, but it is not a variance estimate for this contrast. [OBS:experiment/results/calibration.json]
- **Selection.** Conditioning on completed attempts can change the compared populations, so completion selection must stay explicit. [OBS:prev/synthesis.md]
- **Status and plan.** The status is `open`, priority low, feasibility unknown. In the fresh T06 reward-screen evaluation, Claude freezes specification-defined size strata and keeps source-problem clusters and shared attempts. It estimates SE(δ̂) and the MDE before any separate generation is admitted. If the task specifications do not justify the strata, it is not run.

## Open questions

1. How large is the requested-input to output ratio across the ONE, RESTART and ASC-2 arms in fresh E-0100 rows? Cheapest check: read `prefill_tokens` on those rows, at 0 GPU-hours. I have not read them.
2. Was prefix caching enabled in the vLLM launches, and can cached-prompt counts be logged? Cheapest check: launch flags and server metrics.
3. What is SE(δ̂) for the C-0122 size contrast on the fresh Qwen3 reward-screen panel? Cheapest check: a clustered bootstrap inside the existing screen.

Part P has no new finding in this scan.

## Ranked shortlist

1. **C-0161 (new): does consistent cost accounting change the T05/T06 frontier conclusions?** It is cheap and the omission is confirmed in code. It is attached to existing threads and claims no separate gap.
2. **C-0122: construction size and shortness alignment.** It is plausible but feasibility is unknown, so it is conditional on the fresh reward screen and low priority.

## Knowledge updates

```claims-jsonl
{"op":"add","id":"C-0161","kind":"question","title":"Does cost accounting change frontier conclusions","statement":"In the gpt-oss tool-loop runner and its E-0100 scorer the charged cost is generated tokens only while the runner records but does not charge the re-sent request length, and it is unknown whether charging requested or uncached input under a declared range of cache coefficients changes the accuracy-versus-cost frontier gap of restart, agreement and keep-the-shorter policies against measured baselines.","status":"open","evidence":[{"type":"log","ref":"poc/tir_submit.py:113-115,147 (prefill_tokens accumulated per call; cost counter is completion_tokens)"},{"type":"log","ref":"poc/restart_confirm.py:2-3,40 (cost is the sum of min(out_tokens, cap))"},{"type":"citation","ref":"arXiv:2604.05404"},{"type":"citation","ref":"arXiv:2601.06007"}],"parents":["C-0100","C-0101"],"predictions":["For each declared cost model (cache coefficient 0, a middle value, and 1), the candidate-minus-baseline-frontier accuracy gap at matched cost, with the matched-cost mixture rebuilt on that cost axis and the frontier refitted in each paired problem-clustered bootstrap replicate, either keeps the sign of its interval across the range (robust), flips sign (accounting matters), or has an interval spanning zero under some model (imprecise)."],"falsified_by":"The concern that accounting matters is refuted for the compared policies if the gap interval keeps its sign over the whole declared coefficient range; it is supported if the sign flips between cost models; it is undecided if any interval spans zero. Near-total prefix reuse with a small uncached fraction makes it a non-problem for the comparison.","source":"A"}
{"op":"update","id":"C-0122","status":"open","notes":"Iteration 78: a power check on stored numbers cannot decide feasibility, because the pooled shorter-is-correct interval (0.661, simultaneous [0.545, 0.770], C-0054) is a different endpoint and does not give the variance of a size-stratum difference. A rough heuristic suggests the minimum detectable effect may be at least about 0.2 against the 0.10 target, but this is not a verdict. Keep open at low priority with feasibility unknown. Plan: inside the fresh Qwen3 reward screen, freeze specification-defined size strata, keep source-problem clusters and shared attempts, estimate the standard error of the size contrast, and admit separate generation only if MDE = 2.80 times that standard error is small enough. Completion selection stays explicit. Reasoning only; no measurement.","source":"A"}
{"op":"update","id":"C-0117","notes":"Iteration 78 descriptive arithmetic on unaudited E-0100 aggregates: the ONE (50.7% at 10.53k) to ASC-2 (54.1% at 27.09k) chord at RESTART's cost of 14.28k is 51.47%, so RESTART (53.3%) is 1.83 points above it, and ALWAYS-SHORTER (51.9% at 21.06k) is 0.96 points below the chord at its own cost. These are rounded sample aggregates only; any population statement needs the paired problem-clustered bootstrap with the frontier refitted in each replicate, and RESTART scores non-completion as wrong while ONE keeps fallback answers and failed-exception usage was not charged, so the net bias is unknown. Reasoning only.","source":"A"}
```

```refs-jsonl
{"id":"arXiv:2604.05404","title":"Beyond Accuracy: Unveiling Inefficiency Patterns in Tool-Integrated Reasoning"}
{"id":"arXiv:2601.06007","title":"Don't Break the Cache: An Evaluation of Prompt Caching for Long-Horizon Agentic Tasks"}
```

```matrix-csv
arXiv:2604.05404,"Beyond Accuracy: Unveiling Inefficiency Patterns in Tool-Integrated Reasoning","Tool-integrated reasoning on five benchmarks","Token counts miss recomputation after cache eviction and the cost of long tool outputs","Prefill Token Equivalents (PTE), a hardware-aware metric combining reasoning and tool-call cost","Abstract read this session; PTE tracked latency better than tokens in a high-concurrency setting","Details beyond the abstract not read; not about no-check restart or sampling policies","Closest accounting work for C-0161; it already covers the general efficiency-metric issue"
arXiv:2601.06007,"Don't Break the Cache: An Evaluation of Prompt Caching for Long-Horizon Agentic Tasks","Multi-turn research-agent sessions across three providers","Cache hits cut cost and latency; what is cached matters","Empirical evaluation of three caching strategies on more than 500 sessions","Abstract read this session","Experimental coverage beyond the abstract not examined; not about math policies","Shows caching effectiveness is workload dependent, so the cache coefficient is bracketed, not fixed"
```

```response
- issue: "C-0122 was declared infeasible from a pooled historical interval and a small calibration, which do not give the variance of the size-stratum contrast"
  decision: accept
  reason: "The pooled interval is a different endpoint and cannot identify SE of the size contrast; C-0122 stays open at low priority with feasibility unknown, and the contrast is estimated inside the fresh reward screen before any separate generation."
- issue: "Requested prompt length is not uncached computation, and a common prefill coefficient was treated as a compute bound"
  decision: accept
  reason: "The runner records requested length only; I now separate I from I_uncached, scope the observation to the inspected runner and scorer, and treat any coefficient as sensitivity analysis."
- issue: "The prediction expected ranking invariance but named a reversal as falsifier, and the 15% ratio rule does not establish frontier equivalence"
  decision: accept
  reason: "A reversal supports the concern; the test is now the frontier gap under each declared cost model with mixtures rebuilt per cost axis, distinguishing reversal, robustness and imprecision, and the ratio threshold is removed."
- issue: "No variance assessment for rescoring and an unsupported claim that the mixture contrast is noisier than RESTART minus ONE"
  decision: accept
  reason: "Covariance can go either way and the earlier interval belongs to a different contrast; the chord arithmetic is descriptive only and population claims use the C-0117 clustered bootstrap with the frontier refitted per replicate."
- issue: "The C-0114 update identified problem-level failure variance from exchangeability and a cutoff-independent rescue ceiling"
  decision: accept
  reason: "The within-problem covariance term and policy-dependent selection invalidate both inferences, so the C-0114 update and the ceiling are deleted."
- issue: "Accounting was ranked as a new thread and proposed as a standalone stored-row diagnostic against the fresh-generation direction"
  decision: alternative
  reason: "Accounting becomes a requirement inside T05 and T06 fresh evaluations with no new thread and no standalone diagnostic, but I keep one open ledger question C-0161 so it has a falsifier and does not get lost; a sensitivity re-scoring of the already-fresh E-0100 rows is part of T05's analysis."
- issue: "The add operation reused C-0160, which already holds the conditional replay hypothesis"
  decision: accept
  reason: "I confirmed C-0160 is occupied; the new question uses the next free id C-0161 and every reference is updated."
- issue: "The prompt-caching reference title was incomplete and exclusions were inferred from abstracts or listings"
  decision: accept
  reason: "I fetched the abstract page and use the exact title with the long-horizon subtitle, and now describe only what the abstracts state."
```

~~~brief
**What changed.** We narrowed one finding and withdrew one: the cost we charge tool-loop answers leaves out re-sent context, which is a requirement for the active threads and not a new thread, and the claim that the construction-size question cannot be tested is withdrawn.

**Question.** Is the accuracy-versus-cost comparison between our methods fair, and can we test whether output size changes how well "shorter is correct" works?

**Result.** The gpt-oss tool-loop code records the length of the context it re-sends at each call, but the scorer charges only generated tokens. We don't know whether charging it changes any ranking. Published work already covers the general issue. New question C-0161 (does cost accounting change the frontier conclusions) is attached to the restart and Qwen3 training threads, which will log and report input tokens, cache use and timing separately. C-0122 (output size may reverse shortness alignment) stays open at low priority, and its detectable effect will be measured inside the fresh Qwen3 reward screen.

**Why we think so.** Code reading confirms the omission, and the two paper abstracts were checked. Everything else is reasoning from reported numbers. No audited experiment supports either point.

**What would prove it wrong.** C-0161 is a non-problem if the restart-versus-baseline gap keeps its sign over a declared range of cache assumptions, or if almost all input is served from cache. C-0122 is dropped if its measured detectable effect stays far above 0.10.

**Disagreements.** None remaining; all eight review points were answered, seven adopted and one adapted.

**Next.** Add input-token and cache logging to the fresh restart and Qwen3 runs, about 0 extra GPU-hours.
~~~

```vote
next: P
focus: [C-0161]
reason: "The cost metric charges only generated tokens while the tool-loop runner re-sends its context each call; consistent accounting should be built into the fresh restart (T05) and Qwen3 (T06) comparisons at about zero extra cost, while the construction-size question (C-0122) stays open at low priority until its detectable effect is measured in the Qwen3 reward screen."
est_cost_gpu_h: 0
unresolved_fatal: []
kill: []
park: []
kill_direction: false
exploration_exception: false
calibration_passed: null
split: []
priority: normal
escalate: false
escalate_reason: ""
```