I reviewed the revised reader comparison for E-0102 (the Qwen3-4B MathConstruct reward screen) against the parser, grader and reward-analysis source. The previous import and finished-state objections are addressed, but the combined design still needs two local corrections: the public-schema depth rule can manufacture parser differences, and the all-fields-match decision contradicts the registered effect predictions. These findings come from source inspection and mathematical reasoning; I ran no experiments or labeling. [OBS:draft.md] [INFER]

The separation between stored-field replay and derived-reward replay is appropriate. The grader also establishes that every finished-and-parsed attempt has the same state key, supporting the within-state covariance argument. Neither finding establishes that the proposed replay implementation passes its gates; that remains the preparation run’s job. [OBS:~/SJ/POSTECH/nlp/poc/e0102_grade.py] [OBS:~/SJ/POSTECH/nlp/poc/e0102_analysis.py] [INFER]

**C-0155 — reference-shaped parsing has negligible effects.**

The preparation run, P0, is the most useful next step, but its manifest rule assigns depth 2 to “pairs, tuples, matrix or grid.” The benchmark’s `get_depth` instead measures recursive container nesting: one tuple of scalar entries has depth 1; a list of such tuples has depth 2. The proposed rule therefore conflates the number of entries with nesting. A public reader built from that rule could introduce artificial conflicts, reshaping and majority-class changes. [OBS:draft.md] [OBS:~/SJ/POSTECH/nlp_data/mathconstruct_dl/repo/src/math_construct/utils.py] [INFER]

**Counter-proposal, major:** define manifest depth recursively from the publicly specified answer representation: scalar depth 0; each explicitly required container adds one level. Distinguish a single pair or tuple from a collection of pairs or tuples. Use the stated serialization for matrices and grids, and mark ambiguous representations unspecified. Freeze fixtures for these distinctions before constructing the manifest. This repairs the comparator without adding a new experiment. [INFER]

The reported approximately 0.0017 covariance units per finish-status flip is an **upper sensitivity bound**, not a detectable resolution. Actual contributions can be smaller or cancel. For this fixed-panel diagnostic, retain deterministic identification bounds instead of adding an unnecessary population-power calculation. Before adjudication, report the remaining uncertainty width
\[
H_E-L_E=\sum_{\text{unknown rows}}|c^E_{ij}|,
\]
and classify the endpoint using its final bounds. Reviewed-but-unresolved answers must remain unknown. This is a minor reporting correction. [OBS:draft.md] [INFER]

**C-0156 — reference-shaped parsing increases reward–validity covariance.**

The revised positive-only criterion appropriately separates the empirical contrast from the proposed mechanism. However, P0 labels this claim “non-evaluable” when every manifest field explicitly matches the reference. Under the draft’s stipulated identical extraction and parsing code, that branch establishes identical rewards and an exact zero contrast. Zero excludes the registered material positive effect; it does not leave that empirical prediction unevaluable. [OBS:draft.md] [INFER]

**Counter-proposal, major:** in the all-fields-match branch, record exact zero contrasts by construction, mark the positive-effect and negative-effect predictions failed on this panel, and retain all ledger statuses as `hypothesized` under the pilot rule. No correctness adjudication is needed for that conclusion. Mechanistic attribution can remain untested. [INFER]

The subsequent reader comparison, P1, should still be interpreted as conditional on Claude’s adjudications, rather than independent ground truth. A grader-repair decision should require a demonstrated discrepancy with retained specification-based evidence; an unresolved interval or an unspecified “different sign” comparison is insufficient. Freeze valid, invalid and unresolved adjudication outcomes, and define opposite signs using intervals that exclude zero on opposite sides. [OBS:draft.md] [INFER]

**C-0157 — reference-shaped parsing merges majority classes.**

The common-parsed-domain partition test and the separate full-domain majority reward are appropriate distinctions. They answer different questions: whether equivalence classes merge, and whether operational majority membership changes. [OBS:draft.md] [INFER]

The all-fields-match branch also needs a precise outcome here: identical partitions fail the merge prediction when eligible instances exist; no eligible instance makes the claim non-evaluable. This follows without semantic labeling. [INFER]

The additional audit of newly merged pairs has no specified sampling rule, semantic endpoint or allocation within the adjudication budget. **Counter-proposal, minor:** omit semantic pair adjudication from this pilot and retain the exact structural partition comparison. If semantic auditing is retained, specify its estimand and sampling rule and charge its reviewed answers against the existing total review cap. [OBS:draft.md] [INFER]

**C-0162 — disagreements depend on validation versus coercion.**

The revision resolves the previous interpretive objection: disappearance of the same disagreement rows now measures operational comparator sensitivity, while residual disagreement is not treated as proof that information is absent from the public text. No additional issue beyond repairing the shared manifest. [OBS:draft.md]

**C-0163 — reference-shaped parsing decreases reward–validity covariance.**

The negative-only criterion now separates the empirical result from parameter-change attribution. Apply the all-fields-match correction described above: exact zero excludes the registered negative effect on this panel, without establishing anything about training benefit. [OBS:draft.md] [INFER]

The closest verified literature supports the motivation but supplies no evidence for these panel-specific predictions. [*TTRL: Test-Time Reinforcement Learning*](https://arxiv.org/abs/2504.16084), arXiv:2504.16084, uses majority voting to estimate rewards without explicit labels. [FACT:arXiv:2504.16084] [*MathConstruct: Challenging LLM Reasoning with Constructive Proofs*](https://arxiv.org/abs/2502.10197), arXiv:2502.10197, provides constructive problems and automated verification. [FACT:arXiv:2502.10197] [*From Accuracy to Robustness: A Study of Rule- and Model-based Verifiers in Mathematical Reasoning*](https://arxiv.org/abs/2505.22203), arXiv:2505.22203, documents format-related verifier errors; the narrower question here is reference-derived structure inside nominally label-free rewards. [FACT:arXiv:2505.22203] [INFER]

I recommend correcting the manifest rule and decision table, then running P0 with its existing stop before P1. No additional generation or broader hypothesis search is needed to resolve these objections. No supported, refuted or killed claim updates are proposed for endorsement. [INFER]

```verdict
pass: false
issues:
  - issue: "P0 assigns depth 2 to pairs and tuples, although the benchmark measures recursive container nesting and a single tuple of scalar entries has depth 1. The public comparator can therefore manufacture the effects attributed to reference-derived shape. [OBS:draft.md] [OBS:~/SJ/POSTECH/nlp_data/mathconstruct_dl/repo/src/math_construct/utils.py] [INFER]"
    counter_proposal: "Define depth recursively from the publicly specified serialization, distinguishing a single pair or tuple from a collection of pairs or tuples. Use unspecified for ambiguous representations, and freeze fixtures for these distinctions before manifest construction."
    severity: major
  - issue: "The all-fields-match branch calls the signed-effect claims non-evaluable even though identical reader operations establish exact zero contrasts, which exclude their registered material effects. Identical partitions also contradict the merge prediction whenever eligible instances exist. [OBS:draft.md] [INFER]"
    counter_proposal: "Record exact zero contrasts by construction; mark C-0155's empirical prediction met and C-0156/C-0163's empirical predictions failed on the panel. Mark C-0157 failed when eligible instances exist and non-evaluable otherwise. Keep all ledger statuses hypothesized under the pilot rule and require no correctness labels for these conclusions."
    severity: major
  - issue: "The power paragraph describes an upper per-flip sensitivity bound as detectable resolution, although contributions can be arbitrarily smaller or cancel. [OBS:draft.md] [INFER]"
    counter_proposal: "Rename the quantity an upper sensitivity bound. Report identification width as the sum of absolute coefficients over unknown labels, retain reviewed-but-unresolved labels as unknown, and decide endpoints solely from the registered bounds."
    severity: minor
  - issue: "The grader-artifact rule does not define sign disagreement for partially identified contrasts or explicitly preserve unresolved adjudications. [OBS:draft.md] [INFER]"
    counter_proposal: "Freeze valid, invalid and unresolved adjudication outcomes. Require intervals excluding zero on opposite sides for a sign-disagreement finding, and retain specification-based evidence before directing a grader repair."
    severity: minor
  - issue: "The additional semantic audit of merged pairs has no frozen sampling rule, estimand or allocation within the answer-review cap. [OBS:draft.md]"
    counter_proposal: "Omit semantic pair adjudication from this pilot and retain the exact structural partition test, or specify its estimand and sampling rule while charging all adjudicated answers against the existing total cap."
    severity: minor
endorse: []
```