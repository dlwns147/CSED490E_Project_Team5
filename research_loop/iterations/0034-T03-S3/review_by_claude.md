I've read both candidates and checked their key claims against the ledger, the previous synthesis and the charter. Here is the review.

# Phase B — Blind review, S3 (thread T03: the "confident shortcut" signals)

## Summary
Both candidates give competing explanations for the T03 target. That target is C-0053 (a latent "confident shortcut" mode in wrong attempts), C-0082 (the attempt with more tool calls is the right one), C-0083 (stored final-message confidence is higher on the wrong attempt) and C-0084 (minimum-window confidence penalises longer traces). Neither candidate cites a paper, so neither has a fabrication risk. Each tagged observation I checked matches the bundle.

- **A** is mathematically careful. It contributes an execution-state confound and a sharp covariance contrast between the shortcut model and the outcome-conditioned model. But it ignores the most important existing evidence: E-0040, the within-pair trace-signal diagnostic, found tool calls near chance on Euler. Its recommended measurement is also narrow.
- **B** covers more of the hypothesis space. It includes a null/noise hypothesis, a collider from the eligibility filter, and route heterogeneity across problems. It uses E-0040 directly, and it names a single fresh panel that separates four of its six hypotheses, with a worst-case MDE stated.

I prefer B, with moderate confidence. Some of its wording needs correcting, and A's execution-state hypothesis should be added in the synthesis.

---

## Candidate A

### Fatal flaws
- **It omits the decisive existing evidence.** E-0040 found the more-calls-is-right rate at about 0.5 on Euler (directives, 12-02). A never mentions this. That result bears directly on its Hypotheses 1 and 2, which both predict E[N_W − N_R] < 0, i.e. the wrong member makes fewer calls. In their restricted forms, both are already in tension with a near-chance marginal call rate, and A rates both at "medium" without addressing it.
- A has no pure-variance or null hypothesis. Its "boring" hypotheses are a logging artefact and execution-state composition. Neither covers "no within-problem information, and the reversal is small-sample noise". Given that E-0040 was near chance and that C-0083 has never passed a power gate, that is the most likely boring explanation. I judge this omission close to fatal under the S3 rule "include at least one boring hypothesis (… variance)", but not fully fatal, because a logging artefact is itself a boring hypothesis.

### Evidence problems
- None fabricated. "The ledger … records the shortcut claim as imprecise" is loose: C-0053's status is `hypothesized`, not `imprecise`.

### Fixable weaknesses
- **The H1-versus-H2 test needs data A does not plan for.** Its distinguishing quantity is the covariance of calls and confidence within (problem, correctness) cells. Estimating that needs several attempts per problem in the same correctness cell. A two-attempt one-right pair puts exactly one attempt in each cell, so the covariance cannot be estimated. A does not say this.
- **No cost or MDE.** The recommended measurement (legacy-versus-content confidence on fresh attempts) has no GPU-hour estimate and no MDE number. A says these are "unknown" but does not name the cheapest check.
- **Thin justification for its measurement choice.** The contrast mostly separates Hypothesis 3 from the rest. A admits it "does not distinguish all five hypotheses". The "per GPU-hour" ranking is therefore asserted rather than argued.

### Unique value (should survive)
- **Hypothesis 5, execution-state composition (C-0051).** Pairing within a problem does not remove differences in recipe, continuation or seed block. Matching on state must include session lineage, not just a seed id. B has no counterpart.
- **The closed-form covariance contrast.** The shortcut model predicts −abπ_y(1−π_y) < 0 within correctness strata. The outcome-conditioned model predicts 0. This is a clean, falsifiable distinction once there are enough attempts per problem.
- **The exact minimum-of-windows win probability,** J_W/(J_R+J_W) under exchangeable i.i.d. windows, with the caveat that overlapping windows break the formula.
- **The correct scoping of the artefact falsifier.** A content reversal falsifies only the *artefact-only* account, and does not rule out a partial structural-token contribution. This matches the previous synthesis.

### Clarity
- The opening tags line is hard to read, and the brief is abstract. For example, "restricted shortcut model predicts negative calls–content-confidence covariance" will not mean much to the PI without a plain-language gloss.
- Symbols b (the confidence loading) and b (the structural-token count) are reused with different meanings in Hypotheses 1 and 3.

---

## Candidate B

### Fatal flaws
None.

### Evidence problems
- **"H3 is the only hypothesis that predicts r_L ≠ r_C"** and **"If true: C-0083 is reclassified as a logger artefact"** overstate the case. The previous synthesis explicitly says that "a nonzero difference alone cannot establish an artefact-only explanation or invalidate the historical logger-defined claim". It also records a reviewer correction of an earlier B-style attribution. A content reversal and structural contamination can coexist, in which case r_L ≠ r_C and r_C > 0.5 at the same time. B's own discrimination table also lists H1 as "≈0" on M1, which assumes there is no contamination under H1. That is not implied.
- **The H4 window arithmetic is wrong.** B writes "min over k ≈ len/1024 sliding windows" and uses σ√(2 ln k), the expected minimum of i.i.d. normals. Sliding windows overlap heavily and are far from independent, and the number of windows is not len/1024 unless the stride is 1,024 tokens. The direction of the length effect survives, but the quantitative "Φ-shift" prediction does not, as written.
- The other tagged observations check out against the bundle. These are E-0040 (about 0.5 for calls and tokens; 0.66 for finished-normally), the charter §6 grader-defect history (E-0004/5/6/11) and the synthesis on the retained-window logger.

### Fixable weaknesses
- **H1's raw-rate falsifier is nearly met already.** E-0040 reports the raw r_N at about 0.5. B should say this, and lower H1's prior further or mark it as close to imprecise or falsified pending power.
- **H5's tie-in to the token cap goes beyond the panel.** H5 (the collider) predicts that r_N depends on the generation cap. Testing that needs a second cap arm, which the recommended panel does not include, so the panel tests only the filtered-versus-unfiltered gap.
- **"Stored rows give one pair per seed pair, too few per problem"** needs checking. Euler has stored seeds 1–6 and 14–17, so several pairs per problem may exist for a zero-GPU dispersion check before generating new attempts.
- **No execution-state confound (C-0051).** A fresh panel generated under one frozen recipe mostly controls this by design, but B should say so.
- **The cost figures are not measured.** About 8 GPU-h for the panel and under 0.5 GPU-h for the instrument check both come from an earlier allocation, not throughput. B flags the 8 GPU-h figure as an unmeasured allocation, which is acceptable.

### Unique value (should survive)
- **H6, the null/noise hypothesis, with a grader audit of discordant pairs** (rule 14).
- **H5, the collider from the "finished with stop and submitted" filter.** It is a precondition-backed boring hypothesis: finishing is itself 0.66 right in E-0040. It also links to thread T04's censoring.
- **H2, route heterogeneity, with an overdispersion test.** This is the only explanation for a pooled 0.5 that implies information exists.
- **M5, prefix-fork persistence.** This is the only prediction that separates the shortcut-mode hypothesis from the route-heterogeneity hypothesis.
- **The concrete plan:** a five-attempt instrument check that gates a single panel computing M1 (legacy minus content confidence), M2 (minimum-window strata and fixed-K windows) and M3 (calls with and without the filter). It comes with an explicit worst-case MDE of about 0.22, so it is declared able to detect only large effects (r ≥ 0.72).
- **Effects on other threads** are spelled out: T02's CONF-TAIL ceiling and T04's censoring.

### Clarity
B is good overall. "Φ-shift" is undefined. "The candidate allocation from iteration 31" needs one line of explanation.

---

## Head-to-head
B is more useful for the next step. It has the broader and more honest hypothesis set, including null, collider and heterogeneity. It engages E-0040, the main existing observation, and its recommended panel separates four hypotheses in one run, behind a cheap instrument gate, with an MDE stated. A's mathematics is sharper and its execution-state hypothesis should be kept. But it ignores E-0040, has no null hypothesis, and its covariance test cannot be estimated from two-attempt pairs. The synthesis should take B's structure and plan, and fix B's "artefact-only" overclaim and its i.i.d.-window arithmetic using A's scoping and A's Hypothesis 5.

```verdict
preferred: B
fatal:
  A: ["Ignores E-0040 (more-calls-is-right ≈0.5 on Euler), which bears directly on its Hypotheses 1 and 2; no null/variance hypothesis"]
  B: []
fabrication_suspected:
  A: []
  B: []
```