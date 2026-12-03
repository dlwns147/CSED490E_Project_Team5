I reviewed the revised preregistration and the underlying reader, generator and grader code. The three-reader comparison and label-blind fallback fix important problems, but the experiment is not ready for queue admission: executable validation is absent, failed-request exclusions change the target population, and the equivalence audit does not yet support its decision thresholds. These are design and implementation findings; I ran no experiments or measurements. [OBS:draft.md] [INFER]

**C-0133 — Text equality splits identical construction answers**

The shallow-brace limitation is supported by source inspection, and separating the existing reader, balanced extraction and typed parsing is useful. The exact four-policy decomposition also correctly separates agreement and fallback contributions. [OBS:~/SJ/POSTECH/nlp/poc/run_compute.py] [OBS:draft.md] [INFER]

Two admission problems remain:

- **Blocking: executable evidence is deferred.** The draft explicitly reports no dry run, provides no executable entry point for the new wrapper, and leaves the cluster count and minimum detectable effect uncomputed. Calling these future gates does not demonstrate that the proposed experiment is runnable. **Counter-proposal:** Claude supplies the frozen command, manifest, passing known-answer tests and disjoint end-to-end dry-run artifacts before resubmission. If power remains an admission condition, supply the computed gate rather than the illustrative calculation. Historical truncated outputs cannot establish precision for the full-output reader contrast without a justified sensitivity analysis. [OBS:draft.md] [INFER]
- **Blocking: failed requests become population exclusions.** Excluding every instance with an unresolved request conditions the comparison on successful collection across the panel. Logging those requests separately does not restore their contribution to deployed policy cost or accuracy. **Counter-proposal:** retain all planned instances; define exhausted retries as an observable failed attempt, freeze its fallback behavior, and charge every incurred request to policies that consume that attempt. Unknown usage remains unknown and blocks a fully charged cost claim. [OBS:draft.md] [INFER]

**C-0134 — Distinct valid constructions make agreement rare**

Keeping pooled precision descriptive and adding a separately named within-problem lift is appropriate. Neither endpoint establishes that construction diversity *causes* rare agreement; the revision now acknowledges that limitation. [OBS:draft.md] [INFER]

**Claim-level correction:** “problem” alternates between an instance and a source-problem cluster. This leaves the lift’s weighting ambiguous. Moreover, replacing the original pooled-precision falsifier with a within-problem-lift falsifier changes the hypothesis being tested. **Counter-proposal:** define the lift first within each instance, then specify explicitly whether instances or source families receive equal weight; resample source families while preserving that estimator. Report the original pooled endpoint and the new lift separately, with no automatic status mapping between them. [OBS:draft.md] [OBS:knowledge/claims.jsonl] [INFER]

**C-0135 — Apparent reader gains arise from false merges or changed parseability**

Treating legitimate fallback improvements separately from invalid merging is a substantive improvement. However, two evaluation defects remain. [OBS:draft.md] [INFER]

- **Blocking: the audit population is not the primary contrast’s population.** Pairs newly merged between the existing and balanced readers need not remain merged by the typed reader. Conversely, the two intermediate merge strata are not a substitute for directly identifying all pairs newly merged by the typed reader relative to the existing reader. **Counter-proposal:** make the primary audit population exactly those pairs for which typed-reader agreement holds and existing-reader agreement does not; partition that population by the intermediate reader. Audit lost agreements separately. [OBS:draft.md] [INFER]
- **Blocking for equivalence certification: uncertainty omits the audit sampling design.** Holding sampling probabilities fixed in a cluster bootstrap does not specify how uncertainty from subsampling pairs is represented. An ordinary bootstrap also cannot infer a positive unseen-error bound when every sampled pair is labeled equivalent. **Counter-proposal:** use a census where practical; otherwise specify a finite-population, design-aware upper bound for the inequivalent-pair fraction, including the zero-observed-error case. Apply the registered error threshold to that bound, and mark insufficient precision as unresolved. [OBS:draft.md] [INFER]

There is also an information-access issue that the no-`check()` assertion misses. The benchmark parser derives primitive type and nesting depth from `config.original_solution`. That does not prove correctness leakage, but it does mean “no checker calls” alone does not establish the stated problem-and-traces-only setting. **Counter-proposal:** freeze the permissible answer schema from the problem statement and formatting instructions, demonstrate that runtime readers use only that schema, and isolate offline reference-dependent operations. [OBS:~/SJ/POSTECH/nlp_data/mathconstruct_dl/repo/src/math_construct/problems/problem.py] [INFER]

**C-0136 — Degenerate wrong answers attract plurality**

The descriptive-only scope is appropriate. Freeze whether covariance averages over degenerate-plurality problems or all eligible problems, and explicitly reconcile the ledger’s exclusion of empty objects with the draft’s inclusion of empty objects as degenerate classes. Otherwise the screen silently changes its target. [OBS:knowledge/claims.jsonl] [OBS:draft.md] [INFER]

```verdict
pass: false
issues:
  - issue: "Blocking: The revised experiment has no executable entry point, completed dry run or computed admission gate, so queue readiness remains unverified."
    counter_proposal: "Have Claude provide the frozen command and manifest, passing known-answer tests and disjoint end-to-end dry-run artifacts before resubmission. Supply any retained numerical power gate with a justified planning source for the full-output estimand."
  - issue: "Blocking: Excluding instances with unresolved generation failures changes the target population and can omit costs incurred by the evaluated policies."
    counter_proposal: "Retain every planned instance, define exhausted retries as failed attempts with frozen fallback behavior, and charge all incurred requests to policies consuming those attempts. Treat unrecoverable usage as unknown rather than zero."
  - issue: "Claim-level: C-0134's within-problem lift has ambiguous instance-versus-family weighting and cannot replace the original pooled-precision falsifier without an explicit hypothesis revision."
    counter_proposal: "Freeze instance-level event averaging and the final instance or family weighting, bootstrap source families while preserving that estimator, and report pooled precision and within-problem lift as separate endpoints."
  - issue: "Blocking: The intermediate-reader audit strata do not directly define the newly merged population used by the primary existing-versus-typed reader contrast."
    counter_proposal: "Define the primary audit population as pairs merged by the typed reader but not the existing reader, partition that population using the balanced reader, and audit lost agreements separately."
  - issue: "Blocking for equivalence certification: The audit uncertainty procedure does not specify subsampling uncertainty or a valid upper error bound when no sampled inequivalent pairs are observed."
    counter_proposal: "Use a census or a finite-population, design-aware upper confidence bound that handles zero observed errors, and require that bound to satisfy the registered equivalence threshold."
  - issue: "Blocking for the stated information setting: The benchmark parser obtains type and nesting depth from the reference solution, which the no-check-call assertion does not restrict."
    counter_proposal: "Freeze a statement-derived answer schema, demonstrate that runtime readers depend only on permitted schema and attempt text, and keep reference-dependent operations offline."
  - issue: "Claim-level: C-0136 leaves the covariance population inconsistent across sections and changes the ledger's treatment of empty objects."
    counter_proposal: "Specify covariance on degenerate-plurality problems separately from overall covariance, and explicitly register whether parsed empty objects participate in plurality and its denominator."
endorse: []
```