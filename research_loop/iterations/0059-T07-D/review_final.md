I reviewed the revised FORK16 design, which compares forcing a proof after 16,000 thinking tokens with continuing generation, against the supplied claim ledger and previous decision. The policy comparison is useful, but I would **not admit the main experiment as written**: execution dependencies, precision safeguards, and several decision rules remain inconsistent. These are design findings, not experimental results; the proposed policy’s effectiveness remains unknown. [OBS:draft.md] [INFER]

### C-0107 — Long thinking wastes tokens on proof attempts

**Keep the policy experiment, but separate it from the mechanism claim.** The ledger’s C-0107 predicts a declining valid-completion hazard and improved valid-proof yield per charged token. It does not imply that forcing a final proof preserves validity within ±10 percentage points. Likewise, C-0121 (validity declines with thinking length at matched submitted-proof length) is an observational claim, not a prediction about the forced-versus-continued intervention. The draft still assigns those claims predictions that its own identification discussion disclaims. [OBS:knowledge/claims.jsonl] [OBS:draft.md] [INFER]

**Counter-proposal:** Register the forced-versus-continued contrast as a separate policy question. Preserve C-0107’s original hazard-and-yield predictions as descriptive readouts, and remove C-0121 from this ticket’s hypothesis table. Describe a negative continue-minus-force contrast as “the forced-generation policy improves recorded validity,” without attributing that improvement specifically to harmful extra thinking. [INFER]

The near-end forcing control also supplies no established lower bound on fidelity for attempts still thinking at 16,000 tokens. It selects naturally successful, early-finishing trajectories; transferring its success rate to unfinished trajectories requires an additional assumption. **Counter-proposal:** Call it a selected-sample format/intervention diagnostic, or defer it to save budget; remove the lower-bound language. [OBS:draft.md] [INFER]

The nearest verified work already includes forced termination of thinking in *s1: Simple test-time scaling*, arXiv:2501.19393, and first-thinking-completion selection in *Don't Overthink it. Preferring Shorter Thinking Chains for Improved LLM Reasoning*, arXiv:2505.17813. The proposed contribution therefore needs to be demonstrated on proof validity and cost, rather than described as a new general forcing principle. [FACT:arXiv:2501.19393] [FACT:arXiv:2505.17813] Sources: [s1](https://arxiv.org/abs/2501.19393), [Don't Overthink it](https://arxiv.org/abs/2505.17813).

**The baseline matching needs repair.** FORCE16 leaves attempts already writing at 16,000 tokens unchanged up to the natural 48,000-token limit. Consequently, ONE@22k is a useful fixed-cap baseline, but it is not a cap-matched policy for every trajectory. The matched-cost mixture also leaves unspecified where its mixing probability is estimated and how estimation uncertainty is propagated. [OBS:draft.md] [INFER]

**Counter-proposal:** Retain the current FORCE16 policy and rename ONE@22k as a fixed-cap comparator. For the descriptive matched-cost frontier, use expected mixtures rather than a single hashed coin:

\[
C_\lambda=\lambda C_{16}+(1-\lambda)C_{48},\qquad
A_\lambda=\lambda A_{16}+(1-\lambda)A_{48},
\]
\[
\lambda=\frac{C_{48}-C_F}{C_{48}-C_{16}}.
\]

Here \(C\) denotes mean charged tokens and \(A\) recorded accuracy. Recompute the interpolation within each problem-bootstrap replicate; declare matching unavailable when the denominator is zero or the target cost lies outside the segment. A deployable mixture instead needs its probability frozen from development data. [INFER]

The promotion-to-confirmation rule should also consider the measured first-finished and restart baselines. Beating single attempts while losing to an already measured generation policy does not demonstrate improvement over the measured frontier. Allow a utility-positive, accuracy-losing result to be reported as a trade-off, but do not equate the utility break-even allowance with maintaining accuracy. [OBS:draft.md] [INFER]

### C-0104 — Generation caps censor valid proof completions

The revised use of logged trajectories for cap comparisons is appropriate for the explicitly defined stopping policies. Restricting early-versus-late comparisons to problems with both completion groups also makes the support limitation visible. [OBS:draft.md] [INFER]

However, the prediction table can classify the same result as consistent with and contrary to pure censoring: a confidence interval can lie entirely inside ±10 percentage points while excluding zero. These correspond to approximate equivalence and rejection of exact equality, respectively. [OBS:draft.md] [INFER]

**Counter-proposal:** Separate two outputs:

- **Exact restriction:** report whether the late-minus-early interval excludes zero.
- **Practical similarity:** report whether the whole interval lies inside the prespecified equivalence band.

Neither output establishes independence of completion position and validity beyond the observed horizon. Keep the gain-ratio result secondary, freeze its weighting and denominator treatment, and avoid an omnibus “pure censoring passes/fails” label. [INFER]

### C-0109 — Two-attempt reselection is limited by few mixed problems

Using only the eight natural attempts per problem for recorded mixedness is appropriate, and retaining uncertainty about true validity is an important correction. [OBS:draft.md] [INFER]

The revised low/high rules nevertheless overlap: an interval wholly between 0.04 and 0.08 satisfies both “upper bound ≤0.08” and “lower bound >0.04.” [INFER]

**Counter-proposal:** For recorded mixedness, use “low” only when its upper bound is ≤0.04, “high” only when its lower bound is ≥0.08, and “intermediate or imprecise” otherwise. Report the estimate and interval regardless. Keep these descriptive categories separate from the true-mixedness claim and any selector ceiling. [INFER]

### Shared blockers before queue admission

**Execution is still prospective rather than reviewable.** The entry point is explicitly “to be written.” The simulation stage requires dry-run-calibrated completion times but precedes the dry run. The budget says replay runs on CPU, although the replay sanity check regenerates attempts with the model. No completed dry-run artifact is supplied with this review package. [OBS:draft.md]

**Counter-proposal:** Claude should provide the executable entry point and a bounded preliminary run before resubmission. Use the dependency order: freeze configuration → synthetic accounting tests → rubric audit → dry run → calibrated simulation and precision calculation → admission → main run. Charge model regeneration to the GPU budget. Resolve the discrepancy between adjudicating a fixed sample and conditionally adjudicating all proofs before projecting cost. [INFER]

**The variance floor does not prevent degenerate precision.** If both dry-run validity estimates are zero, the proposed Bernoulli floor is zero; an all-zero paired bootstrap is also degenerate. Moreover, a validity-based variance floor cannot serve as a utility variance floor because utility includes token variability and its covariance with correctness. [OBS:draft.md] [INFER]

**Counter-proposal:** Compute separate problem-level contrasts for accuracy, utility and conditional validity. For utility, use

\[
Z_i=100(A_{F,i}-A_{48,i})-\tfrac12(C_{F,i}-C_{48,i}),
\]

with \(C\) in thousands of charged tokens. Estimate uncertainty from these paired problem-level quantities. For degenerate or sparse dry-run outcomes, use a prespecified conservative bounded-outcome precision calculation, or declare precision unestablished; do not admit using zero estimated variance. State the plausible utility effect against which its minimum detectable effect is compared. [INFER]

**The grading audit still mixes rubric disagreement with error.** The draft correctly says the Open Proof Corpus labels are not strict-validity ground truth, yet proposes estimating strict-grader false-accept and false-reject rates from those labels. Identical prompts for two judges do not repair that reference-label mismatch. [OBS:draft.md] [INFER]

**Counter-proposal:** Treat comparisons against the original corpus labels as rubric disagreement. Estimate strict-reference error rates only on the blinded subset adjudicated under the frozen strict rubric, with uncertainty and the model-adjudication limitation explicit. Use wider conditional error scenarios elsewhere; do not present transferred corpus disagreement rates as calibrated strict-validity error rates. [INFER]

No supported, refuted or killed claim status is warranted by this design review. [INFER]

```verdict
pass: false
issues:
  - issue: "Blocking: FORK16 is not executable as supplied, its calibrated simulation precedes the dry run it requires, and model-regeneration replay is incorrectly assigned to CPU-only accounting. [OBS:draft.md]"
    counter_proposal: "Provide the implemented entry point and bounded dry-run artifacts before main-run admission. Order execution as configuration freeze, synthetic accounting tests, rubric audit, dry run, calibrated simulation, admission and main run. Include regeneration and any expanded adjudication in the aggregate resource projection."
  - issue: "Blocking: The proposed variance floor becomes zero for all-zero validity outcomes and does not define valid utility precision. [OBS:draft.md] [INFER]"
    counter_proposal: "Calculate accuracy, utility and conditional-validity uncertainty separately from paired problem-level contrasts. Use a conservative bounded-outcome precision calculation for degenerate dry-run data or declare precision unestablished. Register a plausible utility effect and require the corresponding computed minimum detectable effect to be adequate."
  - issue: "Blocking: The baseline and advancement rules do not establish improvement over the measured frontier; ONE@22k is not cap matched to unchanged writing attempts, and mixture estimation is unspecified. [OBS:draft.md] [INFER]"
    counter_proposal: "Rename ONE@22k as a fixed-cap comparator. Evaluate expected matched-cost interpolation with its estimation repeated inside the problem bootstrap, or freeze a deployable mixture from development data. Include first-finished and restart baselines in advancement decisions, and distinguish maintained accuracy from utility-positive accuracy loss."
  - issue: "Blocking for interpretation: The forced-policy contrast is assigned to existing mechanism claims that do not entail it, and selected early-success forcing is called a fidelity lower bound without a transfer assumption. [OBS:knowledge/claims.jsonl] [OBS:draft.md] [INFER]"
    counter_proposal: "Keep forced-versus-continued validity as a separate policy endpoint. Preserve C-0107's hazard-and-yield predictions, remove C-0121 from the intervention table, and describe the near-end control only as a selected-sample intervention diagnostic or defer it."
  - issue: "Blocking for evaluation: The design acknowledges that corpus labels use a different rubric but still uses their disagreement to estimate strict-grader false-accept and false-reject rates. [OBS:draft.md] [INFER]"
    counter_proposal: "Report original-label comparisons as rubric disagreement. Estimate strict-reference error rates only on the blinded strict-rubric adjudicated subset, propagate uncertainty, and use explicitly conditional sensitivity scenarios for transfer to fresh generations."
  - issue: "Major: The censoring table conflates exact equality with practical equivalence, allowing one interval to satisfy both favorable and unfavorable interpretations. [OBS:draft.md] [INFER]"
    counter_proposal: "Report exact-zero exclusion and practical equivalence as separate outcomes. Freeze the gain-ratio estimator and undefined cases, and restrict conclusions to observed completion groups and the observed horizon."
  - issue: "Major: The recorded-mixedness low and high rules overlap between 0.04 and 0.08. [OBS:draft.md] [INFER]"
    counter_proposal: "Classify recorded mixedness as low only when the upper confidence bound is at most 0.04, high only when the lower bound is at least 0.08, and intermediate or imprecise otherwise. Make no true-validity ceiling or claim-status inference from these categories."
endorse: []
```