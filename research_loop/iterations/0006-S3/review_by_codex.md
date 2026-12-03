**Candidate A**

**Fatal flaws:** None identified. Its central distinction between hindsight headroom, matched-cost selection, and achievable acquisition value is mathematically defensible under its stated assumptions. It explicitly avoids treating unsuccessful fitted gates as upper bounds on achievable value. [OBS:candidates/A.md] [INFER]

**Evidence problems**

- The provenance-censoring premise is supported: the producer stores `out[:300]`. However, this establishes truncation, not nondifferential censoring or a consequential loss of selection information. A appropriately presents those additional assumptions as hypotheses. [OBS:~/SJ/POSTECH/nlp/poc/tir_submit.py] [INFER]
- The selected OEIS result does not establish shared execution lineage or correlated errors on the E-0035 panels. A acknowledges this limitation; its H3 should remain speculative rather than acquire stronger evidential status during synthesis. [OBS:knowledge/claims.jsonl] [OBS:candidates/A.md]

**Fixable weaknesses**

- **The proposed next measurement remains underspecified.** “One frozen contrast” does not identify the signal, agreement-only tie rule, eligible execution states, or support-retention strata. Those choices determine both the estimand and its variance. This is acceptable hypothesis-stage incompleteness, but it is not yet an executable next experiment. [OBS:candidates/A.md] [INFER]
- **Several predictions need effect sizes or identification conditions.** H3 predicts positive collision excess without specifying a scientifically meaningful magnitude. H4 needs complete paired logs to identify retention and missed support. A correctly leaves the MDE unknown, but these hypotheses still need prospective alternatives before a power gate can be computed. [OBS:candidates/A.md] [INFER]
- **H6 overstates its transfer prediction.** Conditional independence within execution state implies zero within-state selection value; it does not imply failure on held-out states. A feature can identify stronger states through a relationship that transfers. Retain disappearance within matched states as the prediction; make transfer failure an additional hypothesis. [OBS:candidates/A.md] [INFER]
- The common utility equation must explicitly charge any paid selection or verification stage. It is valid as written for free stored-feature selection, or if such costs are included in its acquisition charge. [OBS:candidates/A.md] [INFER]

**Unique value**

Preserve the information-set formulation and Jensen bound, the warning that a fitted gate supplies a lower bound rather than a ceiling, the explicit joint-independence assumption, the shared-lineage collision model, and the distinction between provenance censoring and genuine absence of execution support. Its artifact equation also correctly distinguishes fixed-policy correction from recomputing the oracle after corrected grading. [OBS:candidates/A.md] [INFER]

**Candidate B**

**Fatal flaws**

1. **H1 calls a particular policy a causal ceiling.** Its
   \[
   E[(1-Y_1)(100Y_2-c_2)]
   \]
   is the value of always buying attempt two after a verified first failure. An optimal causal gate can decline acquisitions with negative conditional expected value. With free perfect verification and an early-information set \(\mathcal F_1\) containing \(Y_1\), the corresponding optimum is
   \[
   E\!\left[\left(E[100(1-Y_1)Y_2-c_2\mid\mathcal F_1]\right)_+\right].
   \]
   Consequently, B’s oracle-minus-policy difference is not generally unreachable headroom. Its proposed exclusion of OR from the conversion agenda does not follow. The simplified oracle-gap identity also requires ruling out rescue costs above the correctness reward, as the previous synthesis already cautioned. [OBS:candidates/B.md] [OBS:prev/synthesis.md] [INFER]

2. **H2’s universal impossibility conclusion exceeds its assumptions.** Marginal independence \(X_j\perp Y_j\mid p_i\) does not establish joint independence between all observed features and the correctness vector, or conditional independence between attempts. Cross-attempt information can invalidate the cancellation argument. Even a valid null for the listed stored signals would not falsify C-0035’s broader, explicitly scoped claim about some free signal and strongest-comparator utility. [OBS:candidates/B.md] [OBS:knowledge/claims.jsonl] [INFER]

3. **The primary M2 discriminator can manufacture its distinguishing pattern.** B defines strata using whether the *wrong member* exhibits a trace feature, then tests that feature’s ability to identify the correct member within those strata. Conditioning on the wrong member’s feature can create apparent discrimination even when the feature is uninformative before conditioning. Therefore H2 does not imply chance selection in both V/S strata, and observing B’s H4 pattern would not distinguish the mechanisms as claimed. This invalidates the main justification for its recommended measurement. [OBS:candidates/B.md] [INFER]

**Evidence problems**

- **A substantive family misattribution:** the passage cited at `PREREG_DIFF.md L2141` concerns MathConstraint and OR certificate/encoding experiments. B presents it as evidence about MathConstruct errors. That transfer is unsupported. [OBS:~/SJ/POSTECH/nlp/docs/prereg/PREREG_DIFF.md:2141] [OBS:candidates/B.md]
- **The opening summary omits relevant contrary evidence.** C-0032 includes OWN-EF-GJ − ONE at \(+2.33\,[+1.06,+3.73]\) U on MathConstruct. This remains unaudited and does not establish the target claim, but omitting it while characterizing all recorded conversion as about 2 U or less biases the motivating account. [OBS:knowledge/claims.jsonl]
- **No fabricated paper citation identified.** Both [*Give Up to Get More: Priors, Not Policies, Govern Test-Time Compute Allocation* (arXiv:2611.06372)](https://arxiv.org/abs/2611.06372) and [*Deep Think with Confidence* (arXiv:2508.15260)](https://arxiv.org/abs/2508.15260) were located in this session. The former supports an inverted-U allocation analogue, but its “at most 13%” result concerns the best published difficulty-proportional rule on the studied hard workloads, not arbitrary optimal allocation. [FACT:arXiv:2611.06372] [FACT:arXiv:2508.15260]

**Fixable weaknesses**

- **H3 needs tighter assumptions.** Its expression follows under conditionally independent attempts, symmetric selection accuracy, and the stated cost model. Correlation, gate-dependent selector performance, and heterogeneous costs can change the bound. Its “rescue rate” must distinguish unconditional rescue mass from success conditional on a first failure. [OBS:candidates/B.md] [INFER]
- **H4’s quantitative threshold is asserted, not derived.** Silent-error indistinguishability does not imply selection accuracy of at least 0.8 among visible errors. Likewise, the uncomputed-answer fraction alone does not bound a union of unsubmitted, empty, truncated, and unsupported answers. [OBS:candidates/B.md] [INFER]
- **H5 needs an explicit noise model.** A single defect fraction among discordant pairs does not imply the stated attenuation equation; defects can introduce, remove, or reverse discordance. Its sampling proposal also needs contribution weights before supporting corrected population headroom. [OBS:candidates/B.md] [INFER]
- **The MDE examples are not a passed gate.** The assumed cluster variance and mixed-problem counts do not establish power for V/S-stratified, multiple-signal contrasts. Preserve these as illustrations and require contrast-specific calibration before execution. [OBS:candidates/B.md] [INFER]
- H1’s falsifier tests an absolute ceiling threshold rather than the size of its claimed accounting effect; H6’s prose and claims block disagree over whether its falsifiers are joined by “or” or “and.” Both require correction before registration. [OBS:candidates/B.md] [INFER]

**Unique value**

Retain the visible-versus-silent-error hypothesis after repairing outcome-dependent stratification, the confident-wrong latent-mode hypothesis, and the difficulty-band model with explicit assumptions. Its concrete historical trace inventory and connection to allocation literature are useful inputs to synthesis. [OBS:candidates/B.md] [INFER]

**Head-to-head judgment**

A is more useful for the next step because its mathematical claims are better scoped and it preserves the distinction between recorded headroom and achievable utility. B supplies valuable additional mechanisms, but its ceiling and primary discrimination argument require substantive repair. Neither candidate presently supplies a computed power gate or an executable experiment. [INFER]

```verdict
preferred: A
fatal:
  A: []
  B:
    - "H1 mistakes an always-continue policy value for a causal ceiling."
    - "H2 derives universal trace-policy impossibility from insufficient independence assumptions."
    - "M2 conditions on the wrong member's features, invalidating its claimed mechanism discrimination."
fabrication_suspected:
  A: []
  B: []
```