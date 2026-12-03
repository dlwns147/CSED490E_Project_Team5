I reviewed both candidates against the claim ledger, previous synthesis, and retained experiment audit. **A is the stronger basis for synthesis:** it separates descriptive contrasts from causal explanations and handles evaluation uncertainty correctly. Neither candidate supplies an executable pilot; B adds useful calibration details, but several of its proposed conclusions exceed what its measurements could establish. [OBS:candidates/A.md] [OBS:candidates/B.md] [INFER]

## Candidate A

### Fatal flaws

No fatal scientific inference error identified. A explicitly treats cost, precision, and execution readiness as unresolved rather than claiming that its proposed comparison is already feasible or powered. This makes it a defensible diagnostic outline, not a completed execution design. [OBS:candidates/A.md] [INFER]

### Evidence problems

- **Its ranking is conditional.** A acknowledges that complete generation cost is unknown, so “rank first” is a judgment about scientific relevance, not an established ranking by information gain per GPU-hour. The synthesis should preserve that distinction. [OBS:candidates/A.md] [INFER]
- **The historical withdrawal is supported.** E-0049, the stored Euler acquisition diagnostic, was declared infeasible for its registered failure and fully charged endpoints because retained outputs were censored and retry costs were missing. A appropriately avoids using its descriptive numbers as validated identification evidence. [OBS:experiment/exec_stdout.md]

### Fixable weaknesses

1. **The next action remains underspecified.** “Separately specify a bounded throughput-and-variance calibration” leaves the sample, complete branch budget, hardware allocation, and stopping rule undecided. The previous synthesis already requested these missing elements. A should turn that suggestion into one fixed pilot contract, with descriptive outputs and no claim promotion, before proposing a larger discrimination run. [OBS:candidates/A.md] [OBS:prev/synthesis.md] [INFER]

2. **The validation companion lacks an operational endpoint.** A correctly requests weighted correction bounds and unresolved-case handling, but does not choose the audited contrast, sampling allocation, or correction margin. A sampled audit also does not automatically turn every outcome into “validated correctness”; validation uncertainty must propagate into the primary hinted-minus-fresh contrast. [OBS:candidates/A.md] [INFER]

3. **“Near-zero” needs a defined interpretation.** A cautiously says a precise near-zero result would “prioritize execution confounding.” Even that prioritization should remain provisional: opposing rescue and preservation effects can cancel in the average. A should specify an equivalence margin and report both conditional components before interpreting a small overall difference. [OBS:candidates/A.md] [INFER]

4. **Baseline execution still needs freezing.** Naming complete baseline trajectories is valuable, but selector definitions, ties, missing signals, stopping rules, and behavior when the first attempt submits no answer remain operational choices. These choices affect both the estimand and token accounting. [OBS:candidates/A.md] [INFER]

### Unique value

A’s strongest contribution is its signed distortion identity: grading or accounting defects do not necessarily inflate a particular contrast. It also requires recomputing hindsight choices after corrections, includes concordant outcomes in validation, and distinguishes uncertain labels from validated ones. Those safeguards should survive into synthesis. [OBS:candidates/A.md] [INFER]

A additionally keeps rescue and preservation as descriptive components rather than treating them as identified adoption mechanisms. That respects G-0006, the retired adoption-only or hint-closeness explanation, whose revival condition has not been met in the supplied record. [OBS:candidates/A.md] [OBS:knowledge/graveyard.jsonl]

### Clarity

“Population-weighted correction bounds” needs a short explanation of the target population and how sampled judgments affect unaudited outcomes. ASC-2 should be expanded and its continuation rule stated; merely calling it an existing baseline makes the design harder to understand without project history. [OBS:candidates/A.md] [INFER]

## Candidate B

### Fatal flaws

1. **A zero average contrast does not establish execution confounding or explain the complete baseline’s gain.** B states that a precise hinted-minus-fresh contrast near zero means the historical Progressive-Hint Prompting gain “is an artefact of how it was run.” But the raw second-attempt comparison differs from the complete baseline’s stopping and fallback behavior. Moreover,
   \[
   \Delta a=(1-p)(r_H-r_F)+p(b_F-b_H)
   \]
   can vanish while rescue and preservation effects are individually nonzero. C-0088, the execution-confounding hypothesis, predicts a zero matched average; the converse does not follow. B’s prediction table also imposes equal conditional rescue, preservation, and submission rates that the ledger’s average-zero prediction does not require. [OBS:candidates/B.md] [OBS:knowledge/claims.jsonl] [INFER]

2. **The acquisition diagnostic overgeneralizes a restricted partition.** B says a precise early ceiling below its threshold supports C-0047, the late-information hypothesis, and means “no pre-purchase gate is worth building on Euler from these features.” A ceiling for failure kind crossed with confidence terciles bounds only policies measurable in that partition. Finer confidence distinctions or other first-attempt information can contain additional value. Furthermore, B’s stated restricted late-information prediction requires a useful *late* ceiling as well; a low early ceiling alone cannot distinguish late information from no useful information. [OBS:candidates/B.md] [OBS:knowledge/claims.jsonl] [INFER]

3. **The grading audit’s decision table cannot test the full distortion claim.** C-0048 concerns signed distortion of headroom through grading and omitted costs. B instead predicts that higher discordant-pair defect rates imply corrected headroom below the utility threshold, while equal defect rates imply retained headroom. Neither implication holds: defect direction and contribution matter, and the acknowledged missing retry costs prevent a fully corrected utility conclusion. An accuracy-only audit can establish a scoped label correction, not settle total utility distortion. [OBS:candidates/B.md] [OBS:knowledge/claims.jsonl] [OBS:experiment/exec_stdout.md] [INFER]

### Evidence problems

- **The budget remains speculative.** B labels its throughput assumptions as speculation, which is appropriate, but then asserts that both stages fit within the experiment cap. The assumed average branch count and throughput do not establish that result without complete baseline trajectories, serving-GPU accounting, retries, and enforceable limits. This is unsupported feasibility language, not evidence of fabricated measurements. [OBS:candidates/B.md] [INFER]
- **The precision gaps are not closed.** B’s proposed six-percentage-point minimum detectable effect is a chosen target, not a justified plausible effect for hinted versus fresh attempts. It supplies neither a numerical equivalence criterion for “precise ≈ 0” nor precision plans for the conditional rescue and partition-ceiling conclusions. [OBS:candidates/B.md] [INFER]
- **The paper citation is genuine.** I located *Progressive-Hint Prompting Improves Reasoning in Large Language Models*, arXiv:2304.09797. Its abstract supports using earlier answers as hints; it does not independently verify the project’s exact fallback implementation or GPU budget. [Paper](https://arxiv.org/abs/2304.09797). [FACT:arXiv:2304.09797]

### Fixable weaknesses

1. **Freeze the calibration-to-main-run transition.** B should specify whether calibration observations are reused, how the number of repetitions is selected, and how uncertainty in the estimated discordance and within-problem correlation affects the decision. An illustrative variance formula is useful planning material, but not a completed problem-clustered precision procedure. [OBS:candidates/B.md] [INFER]

2. **Specify the no-answer intervention.** B predicts hinted rescue among first attempts with no submitted answer, yet its prompt fixture supplies exactly the parsed first answer. The actual hinted prompt in that stratum is undefined. If the hinted and fresh prompts become identical, systematic differences cannot be attributed to answer conditioning under otherwise matched generation. [OBS:candidates/B.md] [INFER]

3. **Keep pilot outcomes descriptive.** B calls calibration a pilot but later uses “supports,” “falsifies,” and “settles” without a clear confirmation boundary. The synthesis should distinguish observations motivating follow-up from audited claim-status changes. [OBS:candidates/B.md] [INFER]

4. **Do not infer mechanisms from associations.** Rescue concentrated after non-submission does not establish that changed termination causes correctness gains. Likewise, preservation alone does not demonstrate that a cheaper selector can reproduce the benefit without knowing which first answers are correct. [OBS:candidates/B.md] [INFER]

### Unique value

Retain B’s explicit within-problem dependence model, proposed bounded calibration sample, prompt-construction fixtures, token-counter reconciliation, and blinded planted-label checks. These are concrete additions to A’s outline, provided their budgets and interpretation are fixed before execution. [OBS:candidates/B.md] [INFER]

### Clarity

The summary describes a different proposal ordering from the body and mentions an “exact recount” of historical retry costs that the execution record says were never retained. It also calls the primary targets “side outputs.” Rewrite these passages around one primary contrast, explicitly exploratory secondary endpoints, and a separate accounting calibration. [OBS:candidates/B.md] [OBS:experiment/exec_stdout.md] [INFER]

## Head-to-head judgment

Prefer **A** for its scientifically defensible interpretation and treatment of evaluation uncertainty. [INFER]  
Retain B’s concrete calibration and instrument checks, but remove its causal and population-level overclaims. [INFER]  
Neither should be described as executable until the bounded pilot, baseline trajectories, missing-answer behavior, and validation contract are fixed. [OBS:candidates/A.md] [OBS:candidates/B.md]

```verdict
preferred: A
fatal:
  A: []
  B:
    - "A zero raw hinted-minus-fresh average does not establish execution confounding or explain the complete baseline's gain."
    - "A low early partition ceiling neither excludes richer pre-purchase gates nor establishes useful late information."
    - "Defect-rate enrichment and accuracy-only corrections cannot decide fully corrected utility distortion when costs are missing."
fabrication_suspected:
  A: []
  B: []
```