The reference-dependent parser is a real implementation concern, but the revised experiment is not ready for admission. Source inspection confirms that reference shape affects parsing and reward construction; it also contradicts the draft’s description of shortness ranking. The main remaining problem is that the proposed disagreement audit does not identify all correctness-dependent contrasts it promises to report. [OBS:~/SJ/POSTECH/nlp/poc/e0102_grade.py] [OBS:~/SJ/POSTECH/nlp/poc/e0102_analysis.py] [INFER]

### C-0133 — Text equality splits identical constructions

The draft appropriately leaves this gpt-oss-120b hypothesis unchanged: a Qwen3-4B reward replay cannot establish whether text equality handicaps the gpt-oss stop-at-agreement policy. Keep the proposed note explicitly marked “untested”; any future test needs the fully logged, unassisted generation panel identified in the draft. [OBS:draft.md] [INFER]

### C-0134 — Distinct valid constructions make agreement rare

Deferring this hypothesis is appropriate. Certifying distinct constructions on Qwen3 would not test the original claim’s joint predictions about gpt-oss agreement frequency and agreement precision. No status change is warranted. [OBS:knowledge/claims.jsonl] [INFER]

### C-0135 — Apparent gains arise from false merges or parseability

Separating confirmed inequivalence from unresolved adjudication repairs the earlier false-merge interpretation. However, pair equivalence labels cannot substitute for individual correctness labels, and the revised audit still leaves the reward-alignment conclusions unidentified unless every relevant unaudited label enters explicit bounds. [OBS:draft.md] [INFER]

### Major issues and concrete repairs

**1. The audit does not cover the coefficients of the proposed correctness contrasts.**

E-0102, the Qwen3-4B reward screen, uses within-problem covariance. For any reward difference \(d_{ij}=r^{ref}_{ij}-r^{S}_{ij}\),

\[
\Delta C=\frac1{IK}\sum_{ij}(d_{ij}-\bar d_i)Y^*_{ij}.
\]

Even when a row’s reward is unchanged, its correctness can affect the contrast through the within-problem mean. Auditing only finish-status disagreements therefore does not generally identify the contrast. Majority membership can also change without a parse-status disagreement, while within-state centering can change coefficients on other rows. [INFER]

**Counter-proposal:** Freeze the coefficient vector for each endpoint before reading labels. For total covariance use \(c_{ij}=d_{ij}-\bar d_i\); for within-state covariance use the draft’s residual difference \(b_{ij}\); apply the same centered-difference construction to majority membership. Give individual answers separate labels of valid, invalid or unresolved, retaining pair-equivalence judgments separately. [INFER]

For each endpoint, let \(A\) contain independently adjudicated rows and \(U\) contain every other row with a nonzero coefficient. Report the conservative identification interval

\[
\frac{
\sum_A c_{ij}Y^*_{ij}+\sum_U\min(0,c_{ij})
}{IK}
\;\leq\;\Delta\;\leq\;
\frac{
\sum_A c_{ij}Y^*_{ij}+\sum_U\max(0,c_{ij})
}{IK}.
\]

The existing audit cap can remain; unaudited answers must remain unknown rather than silently inheriting the recorded grader’s labels. If the interval cannot resolve the threshold, report the alignment question as imprecise. [INFER]

**2. The shortness-score description contradicts the implementation.**

The draft states that shortness ranks only finished rows and changes when finish status changes. In the inspected `problem_stats`, `shortness(L)` ranks all attempts before multiplication by finish reward \(F\). The registered definition likewise ranks all eight attempts. Thus, on identical rows and lengths, the implemented shortness score is fixed across readers. [OBS:~/SJ/POSTECH/nlp/poc/e0102_analysis.py] [OBS:~/SJ/POSTECH/nlp/host/rloop/experiments/E-0102/prereg.md]

**Counter-proposal:** Preserve the registered all-attempt score and remove the finished-only ranking and score-shift language. Reproduce stored \(F,R,Z\) and majority membership, not just parsing and canonical keys. In particular, \(F\) requires normal termination and closed thinking as well as successful parsing; parse disagreement and finish-reward disagreement need separate variables. [OBS:~/SJ/POSTECH/nlp/poc/e0102_grade.py] [INFER]

**3. Hypotheses, falsifiers and decision rows still disagree.**

Proposed C-0153, the negligible-reference-effect hypothesis, requires both few parse changes and small endpoint changes, but its falsifier requires both conditions to fail. That leaves outcomes contradicting one conjunct unclassified. Parse counts also cannot imply negligible majority effects because canonical keys and tie ordering can change without parse-status changes. [OBS:draft.md] [INFER]

Proposed C-0154, the positive reward-alignment hypothesis, specifies finish-only or shortness covariance, whereas the decision table accepts “some endpoint,” potentially including majority or within-state covariance. Its magnitude-based falsifier also fails to classify a resolved materially negative signed contrast correctly. [OBS:draft.md] [INFER]

**Counter-proposal:** Define separate parse-disagreement, finish-reward-disagreement and majority-membership-disagreement shares. Treat C-0153’s requirements as a conjunction, with a resolved failure of either requirement contradicting that conjunction. For C-0154, restrict the positive decision to a lower bound of at least 0.005 for the registered signed finish-only or shortness contrast. If both upper bounds are below 0.005, record that the positive prediction failed on this panel; otherwise record imprecision. Keep majority and within-state endpoints separately classified. All outcomes remain notes, with no pilot claim promotion. [INFER]

**4. The preparation sequence remains incomplete.**

The draft correctly acknowledges that no frozen executable or dry-run evidence accompanies the proposal. Its pseudocode nevertheless runs reader fixtures before freezing the public schema those fixtures require, and its audit promises a census in the response but sampling above the cap in the preregistration. These are execution ambiguities, not merely missing presentation. [OBS:draft.md]

**Counter-proposal:** Make the next deliverable one bounded preparation package: freeze the public-schema file and provenance first; freeze the reader implementation and exact command; run fixtures and the calibration replay; retain input hashes, logs and expected-output comparisons. Specify one audit rule consistently, with unaudited rows handled by the bounds above. Submit that package for admission without another expanded proposal. The present review does not authorize a substantive run or change E-0102’s existing gates. [INFER]

### Minor issue: claim identifiers need reconciliation

The supplied `knowledge/INDEX.md` already lists C-0152 as “Submission hazard follows per-call clock” and C-0153 as “Nudge protocol shapes submission hazard,” whereas Run info allocates C-0152 onward to this draft. This is an input inconsistency, not evidence that either scientific claim is wrong. Have the engine reserve unused identifiers and rewrite all new references atomically before applying ledger changes. [OBS:knowledge/INDEX.md] [OBS:PROMPT.md]

### Literature and scope

I verified **TTRL: Test-Time Reinforcement Learning**, arXiv:2504.16084, which studies majority-derived rewards without explicit labels, and **From Accuracy to Robustness: A Study of Rule- and Model-based Verifiers in Mathematical Reasoning**, arXiv:2505.22203, which reports format-related verifier failures. These support the relevance of auditing reward extraction; neither establishes the proposed panel’s effect or a new training method. [FACT:arXiv:2504.16084] [FACT:arXiv:2505.22203] [TTRL](https://arxiv.org/abs/2504.16084), [verifier study](https://arxiv.org/abs/2505.22203)

Keeping this work as an evaluation-validity component of Part B is appropriate. Its results must remain distinct from measured accuracy–tokens or utility gains from training. No supported, refuted or killed claim transition is endorsed. [INFER]

```verdict
pass: false
issues:
  - issue: "The proposed disagreement audit does not identify the promised correctness-covariance contrasts because centering and majority changes can give nonzero coefficients to unaudited rows."
    counter_proposal: "Freeze each endpoint's coefficient vector before labels; adjudicate individual validity separately from pair equivalence; bound every unaudited or unresolved nonzero-coefficient label over [0,1], and report imprecision whenever those bounds cross the decision threshold."
    severity: major
  - issue: "The draft describes shortness ranking among finished attempts, but the inspected implementation and registration rank all eight attempts before multiplying by finish reward."
    counter_proposal: "Preserve the registered all-attempt shortness score, remove score-shift language, distinguish parse-status changes from finish-reward changes, and require replay agreement for F, R, Z and majority membership as well as parsing and canonical keys."
    severity: major
  - issue: "The negligible-effect hypothesis has an incomplete conjunctive falsifier, and the positive-alignment decision table accepts endpoints and signs outside its stated hypothesis."
    counter_proposal: "Separate parse, finish-reward and majority disagreement shares; classify each endpoint independently; contradict the negligible-effect conjunction when either requirement demonstrably fails; restrict positive alignment to a signed finish-only or shortness lower bound of at least 0.005, with explicit negative and unresolved outcomes and no status promotion."
    severity: major
  - issue: "The proposal lacks executable preparation evidence and orders reader fixtures before freezing their required schema, while its audit census and sampling rules conflict."
    counter_proposal: "Supply one preparation package containing the schema frozen first, reader code, exact command, immutable input manifest, passing fixtures and logged calibration replay; use one consistent capped audit rule with conservative bounds for unaudited labels before requesting admission."
    severity: major
  - issue: "The supplied knowledge index assigns C-0152 and C-0153 to existing submission-hazard hypotheses, conflicting with the draft's new claim identifiers and Run info."
    counter_proposal: "Have the engine reconcile the shared ledger and reserve unused identifiers, then atomically rewrite every new claim reference before applying the draft."
    severity: minor
endorse: []
```