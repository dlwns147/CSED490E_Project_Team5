I reviewed the draft against the ledger, previous synthesis, runner and scorer code, retained reports, and both cited papers. The generated-token accounting omission is real, but its effect on policy rankings remains unknown. The proposed infeasibility conclusion for the construction-size question and the claimed cutoff-independent restart ceiling are unsupported; the draft needs revision before its updates are applied. [OBS:draft.md] [OBS:knowledge/claims.jsonl] [INFER]

**C-0122: construction size and shortness alignment**

C-0122 asks whether shorter completed attempts are less informative about correctness when valid answers require larger constructions. C-0054, the historical pooled MathConstruct shortness finding, supplies an interval for a different endpoint. Its simultaneous interval does not identify the variance of a size-stratum difference, the distribution of informative problems between strata, or the dependence among related instances. Extrapolating that interval therefore does not establish that every affordable panel is underpowered. [OBS:knowledge/claims.jsonl] [INFER]

For the intended contrast,
\[
\delta=r_{\mathrm{large}}-r_{\mathrm{small}},
\qquad
\operatorname{MDE}\approx2.80\,\operatorname{SE}(\hat\delta),
\]
the standard error must come from the specified strata and source-problem clustering. The retained E-0102 calibration—the fresh Qwen3-4B capability and reward screen—raises a legitimate concern about sparse informative outcomes, but does not supply that contrast’s standard error. [OBS:prev/synthesis.md] [OBS:~/SJ/POSTECH/nlp/host/rloop/experiments/E-0102/results/calibration.json] [INFER]

**Counter-proposal:** retain C-0122 as open and low priority, with feasibility unknown. Have Claude include the prespecified size contrast and its clustered precision in the existing fresh reward-screen evaluation, provided task specifications justify the strata. Do not commission separate generation or declare infeasibility from the pooled interval. Keep completion selection explicit: conditioning on completed attempts can change the compared populations. [INFER]

**Cost accounting: confirmed omission, unresolved scientific consequence**

The runner accumulates `prefill_tokens` from request lengths, while the E-0100 scorer—the fresh Euler restart comparison—uses `out_tokens` for cost. This confirms an omitted accounting dimension. It does not establish actual repeated computation, because requested prompt tokens and uncached processed tokens are different quantities. [OBS:~/SJ/POSTECH/nlp/poc/tir_submit.py] [OBS:~/SJ/POSTECH/nlp/poc/restart_confirm.py] [INFER]

A useful bookkeeping distinction is
\[
I=\sum_c L_c,\qquad
I_{\mathrm{uncached}}=\sum_c(L_c-H_c),
\]
where \(L_c\) is request length and \(H_c\) is the number of prompt tokens actually served from reusable cache. The existing counter records \(I\), not \(H_c\). Initial prompts and newly appended tool content still require processing even with effective prefix reuse; a single common cache coefficient is therefore a sensitivity assumption, not an identified serving-cost model. [INFER]

The closest literature already addresses this general issue. [*Beyond Accuracy: Unveiling Inefficiency Patterns in Tool-Integrated Reasoning*, arXiv:2604.05404](https://arxiv.org/html/2604.05404v2), explicitly models cache loss, prefill–decode asymmetry, and long tool responses through Prefill Token Equivalents. The remaining project question is whether consistent accounting changes the measured policy frontier, not whether tool-loop token counts can miss inference cost. [FACT:arXiv:2604.05404] [INFER]

The second reference’s exact title is [*Don't Break the Cache: An Evaluation of Prompt Caching for Long-Horizon Agentic Tasks*, arXiv:2601.06007](https://arxiv.org/abs/2601.06007). Its abstract supports treating caching as workload-dependent; it does not establish this project’s cache effectiveness. [FACT:arXiv:2601.06007]

**Counter-proposal:** make consistent accounting an immediate evaluation requirement for T05, the inference-time frontier thread, and T06, the small-model training thread. Preserve accuracy, input/output tokens, registered utility \(U=100\,\mathrm{acc}-0.5\,\mathrm{ktok}\), and active-parameter-token cost as separately named quantities. Add cache-aware processing and timing where observable; label unavailable quantities unknown. This is presently an evaluation repair supporting existing method work, not a demonstrated new methods-paper gap. [INFER]

The draft’s proposed invariance prediction also needs correction. A ranking reversal would support the concern that accounting matters; it would not falsify that concern. Conversely, an approximately similar prefill/output ratio does not establish ranking stability. Compare the actual frontier gap under each declared accounting model, rebuilding matched-cost mixtures on that model’s cost axis. [INFER]

**Additional inference corrections**

C-0117, the baseline-mixture explanation for apparent frontier gains, already requires uncertainty for the refitted frontier. Recomputing an endpoint on existing samples introduces no new generation, but population uncertainty remains. Neither the standard error nor the minimum detectable effect of a frontier contrast follows from the simpler RESTART-minus-ONE accuracy interval; covariance can increase or decrease its variance. [OBS:knowledge/claims.jsonl] [INFER]

C-0114, the problem-heterogeneity explanation for pooled submission hazard, also receives an unjustified update. For failure indicators \(F_1,F_2\) and problem-specific failure probability \(q_i\),
\[
E[F_1F_2]
=E[q_i^2]+E[\operatorname{Cov}(F_1,F_2\mid i)]
\]
when their conditional marginal probabilities agree. Exchangeability alone does not eliminate the covariance term. The recorded persistence is compatible with problem heterogeneity, but does not identify its variance or bound rescue under different cutoffs. [INFER]

Finally, the proposed new identifier C-0160 is already occupied by **conditional replay of capped runs from long logs**. The supplied next free identifier is C-0161. [OBS:knowledge/claims.jsonl] [OBS:PROMPT.md]

My priority order is: repair accounting within the existing frontier evaluations; retain construction-size feasibility as a conditional component of the fresh reward screen; open no separate accounting thread yet. This preserves the useful finding without mistaking a cheap bookkeeping check for a decisive scientific experiment. Part P, the proof-generation track, has no new supported finding in this review. [INFER]

```verdict
pass: false
issues:
  - issue: "The draft declares C-0122, the construction-size dependence of shortness alignment, infeasible using a historical pooled simultaneous interval and an extrapolation from a small calibration. Neither supplies the variance of the proposed size-stratum contrast, so the proposed parking decision is unsupported. [OBS:draft.md] [OBS:knowledge/claims.jsonl] [INFER]"
    counter_proposal: "Keep C-0122 open at low priority with feasibility unknown. Within the existing fresh reward-screen evaluation, have Claude freeze specification-defined size strata, preserve source-problem clusters and shared attempts, and estimate the standard error of the actual size contrast. Use MDE approximately equal to 2.80 times that standard error before admitting separate generation; retain completion-selection caveats."
    severity: major
  - issue: "The runner records requested prompt lengths, not actual uncached computation. The draft treats a common prefill coefficient as a compute bound and extends an inspected scorer omission to all project costs without sufficient evidence. [OBS:~/SJ/POSTECH/nlp/poc/tir_submit.py] [OBS:draft.md] [INFER]"
    counter_proposal: "Scope the observation to the inspected runner and scorer. Report generated tokens, requested input tokens, active-parameter tokens, cache reuse where observable, and timing separately. Treat coefficient-based rescoring as sensitivity analysis, preserve the registered utility definition, and mark missing retry or cache accounting unresolved."
    severity: major
  - issue: "The accounting claim predicts ranking invariance but describes a ranking reversal as its falsifier, although a reversal supports the stated concern. The proposed 15-percent ratio rule does not establish frontier equivalence. [OBS:draft.md] [INFER]"
    counter_proposal: "Frame the unresolved question as whether accounting changes the frontier conclusion. Define candidate accuracy minus the measured-baseline frontier at matched cost separately for each cost model. Rebuild mixtures on each cost axis and distinguish detected reversal, demonstrated robustness over a declared range, and unresolved uncertainty; remove the unsupported ratio threshold."
    severity: major
  - issue: "The draft says rescoring requires no variance assessment and asserts that the mixture contrast is noisier than RESTART minus ONE. Existing sampling uncertainty and covariance do not justify either conclusion. [OBS:draft.md] [INFER]"
    counter_proposal: "Keep rounded aggregate chord arithmetic descriptive only. For population conclusions, use the existing C-0117 frontier procedure with paired problem-clustered resampling, execution reuse preserved, and the frontier refitted within each replicate. Derive detectable effects from that endpoint's bootstrap standard error rather than another contrast's interval."
    severity: major
  - issue: "The proposed C-0114 update identifies problem-level failure variance from exchangeability alone and turns observed second-attempt non-submission into a rescue ceiling valid for every cutoff. Conditional dependence and policy-dependent selection invalidate those conclusions. [OBS:draft.md] [INFER]"
    counter_proposal: "Retain the recorded persistence only as a descriptive property of the evaluated seed rotations and policy. State that the variance interpretation additionally requires conditional independence and equal per-problem failure probabilities. Delete the cutoff-independent ceiling and leave cutoff effects to the existing fresh policy comparison."
    severity: major
  - issue: "The draft ranks an accounting repair as a new scientific thread and proposes a standalone stored-row diagnostic despite the recorded fresh-generation-only direction. The cited closest work already addresses the general efficiency-metric problem. [OBS:process/directives.md] [FACT:arXiv:2604.05404] [INFER]"
    counter_proposal: "Attach consistent accounting to T05's fresh inference-time comparisons and T06's small-model comparisons. Prioritize that repair within existing method evaluations, retain construction-size feasibility conditionally, and claim no separate research gap until a distinct decision problem beyond existing accounting work is established."
    severity: major
  - issue: "The proposed add operation reuses C-0160, which already identifies conditional replay of capped runs from long logs. Applying the draft would collide with an existing hypothesis. [OBS:knowledge/claims.jsonl]"
    counter_proposal: "Remove the add operation if accounting is retained as an evaluation requirement. If a distinct ledger question remains necessary, allocate C-0161 and update every corresponding reference while preserving the existing C-0160."
    severity: major
  - issue: "The prompt-caching reference title is incomplete, and the draft infers exclusions from papers inspected only through an abstract or search listing. [FACT:arXiv:2601.06007] [OBS:draft.md]"
    counter_proposal: "Use the exact title Don't Break the Cache: An Evaluation of Prompt Caching for Long-Horizon Agentic Tasks, arXiv:2601.06007. Describe only verified findings and qualify claims about unexamined experimental coverage."
    severity: minor
endorse: []
```