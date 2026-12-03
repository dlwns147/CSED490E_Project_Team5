I reviewed the redesigned reader comparison against the claim ledger and previous gate decision. Holding shortness scores fixed and bounding unresolved validity labels are substantive improvements, but the calibration gate and decision rules still contain contradictions that can change the outcome. I recommend revising the design before admission; this assessment is based on the supplied documents, not a new replay or measurement. [OBS:draft.md] [OBS:prev/decision.yaml] [INFER]

**C-0155 (reference parsing adds nothing beyond public schema).** The proposed comparator records public schema fields but applies depth only for scalar answers. That can omit publicly specified list or matrix structure, making a difference attributable to incomplete public-schema implementation rather than reference information. Destructive depth coercion is a reason to distinguish validation from conversion, not to discard a public constraint. Freeze explicit rules for scalar, list and matrix schemas, including unspecified fields, and fixture their behavior before comparing readers. [OBS:draft.md] [INFER]

The preparation experiment, P0, also requires **both** readers to reproduce the benchmark’s stored fields on all 80 calibration rows. The public-schema reader is the experimental intervention: a legitimate disagreement must not fail its execution gate. Require exact stored-field reproduction only from the reference reader; test the public-schema reader against independently specified fixture expectations and record calibration disagreements without requiring equality. [OBS:draft.md] [INFER]

**C-0156 (reference shape improves reward alignment with valid answers).** The bounds are suitable for a fixed-panel diagnostic, but the stopping rule checks only which side of positive 0.005 contains each interval. That does not resolve the absolute-magnitude decisions required elsewhere. Moreover, the “harmful reference effect” row can overlap the positive-prediction row when the two reward endpoints have opposite signs. Report the finish-only and shortness endpoints independently before aggregating the positive hypothesis. [OBS:draft.md] [INFER]

For an interval \([L,H]\) and the registered threshold \(\tau=0.005\), use the following rules: negligible requires \(L>-\tau\) and \(H<\tau\); materially positive requires \(L\ge\tau\); materially negative requires \(H\le-\tau\); otherwise the endpoint remains unresolved. Stop adjudication only when the relevant decisions are resolved or the review budget is exhausted. These are deterministic identification bounds, not confidence intervals or evidence of population power. [INFER]

The within-state covariance also needs its own explicit coefficient formula because the readers can assign different states. For reader \(q\), define \(a^q_{ij}=R^q_{ij}-\overline R^q_{i,s_q(i,j)}\), using denominator-size state means. Then freeze
\[
c^{W}_{ij}=\frac{a^{\mathrm{ref}}_{ij}-a^{S}_{ij}}{IK},
\qquad
\Delta W=\sum_{ij}c^{W}_{ij}Y^*_{ij}.
\]
Review eligibility must be the union of nonzero coefficients across all endpoints; a reward difference does not necessarily make every centered coefficient nonzero. [INFER]

**C-0157 (reference shape merges majority-vote classes).** Restricting the partition comparison to commonly parsed attempts and prioritizing refinement violations is appropriate. However, “Majority: restrict to commonly parsed attempts” leaves unclear whether the reward-alignment endpoint also discards reader-specific parsed attempts. That restricted reward would not reproduce the actual majority reward when parsing domains differ. Use the common domain only for the coarsening test; construct each operational majority-membership vector on that reader’s full parsed domain, with explicit empty-domain and tie rules. [OBS:draft.md] [INFER]

The merge audit also switches from a census to a sample while retaining the census-style bound \([e/N,(e+u)/N]\). Either report that bound for the reviewed sample alone, or include every unreviewed population pair among the unknowns. A population estimate from the sample instead requires a specified sampling interval. [OBS:draft.md] [INFER]

P0 is a reasonable way to produce the missing implementation evidence, but its completion must trigger a substantive pre-flight of the frozen comparator and endpoint definitions, not automatic release of the main comparison, P1. No strong claim-status changes are warranted. [INFER]

```verdict
pass: false
issues:
  - issue: "P0 requires both readers to reproduce all stored benchmark fields, so a legitimate public-schema intervention effect can be classified as execution failure. [OBS:draft.md]"
    counter_proposal: "Require stored-field reproduction only from the reference reader. Validate the public-schema reader against frozen independent fixtures and record its calibration disagreements without an equality gate. Submit the resulting command, manifests, hashes and log for pre-flight before releasing P1."
    severity: major
  - issue: "The public-schema reader applies depth only for scalar answers, potentially omitting public list or matrix constraints and confounding reference dependence with an incomplete comparator. [OBS:draft.md] [INFER]"
    counter_proposal: "Freeze rules for every publicly specified type and nesting field, distinguishing structural validation from coercion. Preserve unspecified fields without coercion, fixture each supported schema, and scope conclusions to fields the implementation actually represents."
    severity: major
  - issue: "The signed stopping and decision rules do not resolve absolute effects, disagree over whether C-0155 includes three or four endpoints, and allow overlapping positive and harmful C-0156 outcomes. [OBS:draft.md] [INFER]"
    counter_proposal: "Keep C-0155's registered endpoints T_R, W_R and M consistent throughout. For each interval, declare negligible only when L > -0.005 and H < 0.005, positive when L >= 0.005, and negative when H <= -0.005. Classify T_F and T_R separately, allow mixed signs, and stop review only when the applicable decisions resolve or the budget expires."
    severity: major
  - issue: "P1 does not explicitly define the within-state coefficient calculation or how four endpoint coefficients determine a single review order. [OBS:draft.md]"
    counter_proposal: "Define within-state coefficients as the difference of reader-specific state-centered rewards divided by I*K. Review the union of rows with any nonzero endpoint coefficient, ranked by the maximum absolute coefficient across endpoints with a fixed row-ID tie-break. Verify each coefficient identity separately in synthetic fixtures."
    severity: major
  - issue: "The majority endpoint's domain is ambiguous, and the merge-audit bound does not specify how unsampled population pairs enter its denominator and unknown count. [OBS:draft.md]"
    counter_proposal: "Restrict only the partition-coarsening test to commonly parsed attempts. Compute operational majority rewards on each reader's full parsed domain with frozen tie and empty-domain rules. For merge validity, report sample-only bounds explicitly or include all unreviewed population pairs as unknown in population bounds."
    severity: major
endorse: []
```