I reviewed the claim ledger, graveyard, previous synthesis, and the stored trace-discrimination implementation and report. The strongest next diagnostic is to determine whether first-attempt information identifies profitable acquisition opportunities when terminal selection is held fixed; existing evidence establishes discrimination, not profitable acquisition. [OBS:knowledge/claims.jsonl] [INFER] I propose one zero-GPU diagnostic in the standard **no-check setting**, with no new method, measurement, or claim-status promotion in this response.

## 1. First-attempt information versus terminal selection value

### Target question and evidence

This diagnostic addresses C-0047 (useful information arriving after the acquisition decision), C-0046 (difficulty-dependent acquisition value), and C-0048 (grading and cost defects inflating apparent opportunity). [OBS:knowledge/claims.jsonl]

E-0040 (the stored within-pair trace-discrimination experiment) reports that shorter attempts identify the correct member of discordant MathConstruct pairs at rate 0.661, with simultaneous interval [0.545, 0.770], using the stored panel of 276 instances and 12 seeds. However, its descriptive always-buy-two, shorter-answer selection comparison against ONE—retaining the first attempt—has utility difference −3.50 U, with interval [−7.17, +0.08]. These endpoints use different weighting and cannot be substituted for one another. [OBS:~/SJ/POSTECH/nlp/host/rloop/experiments/E-0040/results.md] [OBS:~/SJ/POSTECH/nlp/poc/discord.py]

The missing observation is whether negative average acquisition value conceals positive value identifiable **before** purchasing the second attempt. [INFER]

### Mathematical model and measurements

Freeze the already-studied terminal selector: choose the attempt with fewer generated tokens, retaining the first on ties. This is an instrument for diagnosing existing information, not a proposed solution. [INFER]

For ordered attempts \(a,b\), let \(Y_a,Y_b\) denote validated correctness, \(T_a,T_b\) generated-token counts, and \(K_b\) the fully charged incremental cost of acquiring attempt \(b\), in thousands of tokens. Define

\[
S=\mathbf 1[T_b<T_a],\qquad
R=S(Y_b-Y_a),\qquad
D=100R-0.5K_b.
\]

Here \(R\) is the accuracy change and \(D\) is the utility change relative to retaining attempt \(a\); both attempts are charged whenever acquisition occurs, including when the selector keeps the first. [INFER]

Use the fixed first-attempt partition

\[
Z=(\text{finish equals submitted},\;T_a>7536).
\]

The token boundary is inherited from an earlier recorded recipe rather than selected on this diagnostic’s outcomes. It is a restricted information partition, not a claim that these features exhaust available information. [OBS:~/SJ/POSTECH/nlp/docs/prereg/PREREG_DIFF.md] [INFER]

Measure

\[
\mu_z=E[D\mid Z=z],\qquad
A_Z=\sum_zP(Z=z)(\mu_z)_+,\qquad
H_D=E[D_+].
\]

\(A_Z\) is the population value of an ideal acquisition decision restricted to these cells and this fixed selector. \(H_D\) is the hindsight ceiling for the same selector. Neither is an achieved, held-out method result. [INFER]

The accounting requires

\[
\max(0,E[D])\le A_Z\le H_D.
\]

For any cell-based acquisition indicator \(g(Z)\), also report its accuracy–token coordinates through

\[
\Delta accuracy=E[gR],\qquad
\Delta ktok=E[gK_b].
\]

These separate whether acquisition improves accuracy from whether its cost is worthwhile. [INFER]

### Competing predictions

The following are operational alternatives for this restricted diagnostic, not newly established hypotheses. The useful-effect boundary is the existing 2.0 U threshold. [OBS:knowledge/claims.jsonl]

| Explanation | Quantitative prediction | What would distinguish it |
|---|---|---|
| Useful information arrives too late. | \(H_D>2\) U but \(A_Z<2\) U. | Hindsight can identify profitable purchases, while the fixed first-attempt partition cannot. [INFER] |
| Average losses conceal early-identifiable opportunity. | \(E[D]\le0\), but \(A_Z>2\) U. | At least one first-attempt cell has sufficient positive acquisition value despite an unfavorable overall average. [INFER] |
| This terminal selector is the limiting component. | \(H_D<2\) U. | Even hindsight acquisition cannot extract the useful-effect threshold with shorter-attempt selection. [INFER] |
| Recorded opportunity is materially distorted. | Corrected and recorded estimates fall on opposite sides of 2 U. | Grading or cost correction changes the scientific conclusion, supporting the scoped concern in C-0048. [INFER] |

A small \(A_Z\) cannot establish that **all** first-attempt information is unhelpful. A large \(A_Z\) cannot establish that its cell decisions can be learned reliably. [INFER]

### Smallest setup

- **Population:** the existing MathConstruct panel, using `tirsubf_OWN_mcong_medium_s{1..12}.jsonl` and the population definition already used by `poc/discord.py`. These are verified loader specifications, not a newly verified row manifest. [OBS:~/SJ/POSTECH/nlp/poc/discord.py]
- **Pairing:** average all ordered distinct seed pairs within each instance, then average instances; preserve source-problem clusters using the existing source identifier before `__`. Verify execution lineage before interpreting pairs as independent retries. [INFER]
- **Execution:** Claude implements and runs the diagnostic, retaining input hashes, execution logs, controls, and audit evidence. Codex reviews the implementation and resulting records without producing labels or measurements.
- **Scope:** no generation, checker, self-test, judge call, threshold search, or learned gate is required.

The existing loader converts missing MathConstruct token counts to zero. The diagnostic must instead distinguish missing accounting from genuine zero cost; otherwise \(D\) can be spuriously positive. [OBS:~/SJ/POSTECH/nlp/poc/discord.py] [INFER]

### Evaluation and trace audit

Before interpreting opportunity, Claude should inspect a fixed, blinded sample of contributing rescues, harms, and concordant controls, checking the problem specification, submitted answer, grader, and charged stages. Use ten source problems per available stratum, selected by a frozen hash ordering; this is a proposed audit size, not an observed count. Systematic defects require correction throughout their affected scope. [INFER]

Retain finish reasons, truncation, calls, execution lineage, and logit availability alongside the endpoint. MathConstruct tool-output provenance is unavailable in the reviewed E-0040 records; absence of those outputs cannot establish absence of self-testing. Consequently, eligibility for a strict no-check interpretation must be verified from the generating protocol, with unresolved contamination reported explicitly. [OBS:~/SJ/POSTECH/nlp/host/rloop/experiments/E-0040/results.md] [INFER]

### Known-answer sanity checks

Claude should execute synthetic controls with analytically specified correctness transitions and token costs:

1. Direct utility subtraction must equal rescue contribution minus harm contribution minus acquisition cost.
2. A population with positive hindsight opportunity but identical negative cell means must yield \(H_D>0\) and \(A_Z=0\).
3. A population with planted \(A_Z=3.0\) U must recover that value under the registered uncertainty procedure.
4. Missing costs must produce an unavailable full-cost endpoint, never a zero-cost retry.

These are proposed controls, not experimental results. [INFER]

### Precision and execution gate

Bootstrap **source problems**, retaining their instances and seed pairs. Construct simultaneous intervals for the four cell contributions \(E[\mathbf1(Z=z)D]\); propagate their bounds through the positive-part sum to bound \(A_Z\). This avoids treating an outcome-selected set of positive cells as fixed. [INFER]

Before an inferential run, Claude must report the verified cluster count, endpoint variance, and numerical minimum detectable effect:

\[
MDE\approx2.80\,s_D/\sqrt n
       =2.80\,SE_{\text{cluster}}.
\]

For the nonlinear ceiling, supplement this approximation with the planted-control precision assessment. Detecting a positive effect and establishing a value above 2 U require different margins; the latter must be powered against \(A_{\text{plan}}-2\), not merely \(A_{\text{plan}}\). [INFER]

**The numerical MDE is unknown.** The cheapest check is a separately recorded stored-row preparation by Claude. This proposal is not a locked, powered preregistration until those quantities and the manifest exist; preparation cannot be retroactively called confirmation.

### Cost and outcome-to-ledger decisions

Estimated GPU cost is **0 GPU-hours**. Proposed processing cap is four CPU-hours, excluding human validity review; this is a planning cap, not a runtime measurement. [SPEC]

| Outcome | Ledger consequence and next stage |
|---|---|
| Corrected \(A_Z\) lower bound exceeds 2 U. | Record restricted early-information opportunity; do not mark a method supported or broadly refute C-0047. Proceed to S2 observation-and-gap review. [INFER] |
| \(H_D\) lower bound exceeds 2 U and \(A_Z\) upper bound is below 2 U. | Record evidence for an information-timing limitation restricted to this partition and selector. Proceed to S2. [INFER] |
| \(H_D\) upper bound is below 2 U. | Exclude useful acquisition opportunity for this selector on this panel; leave other selectors open. Proceed to S2. [INFER] |
| Corrections remove the apparent useful-effect margin. | Record scoped support for C-0048 and revisit affected opportunity claims. Proceed to evaluation repair in S1. [INFER] |
| Intervals cross the relevant boundaries. | Record **imprecise**, with no broad hypothesis promotion or rejection. Remain in S1. [INFER] |
| Costs, lineage, setting eligibility, or required records cannot be established. | Record **infeasible for the affected endpoint**, not falsified. Remain in S1 for instrument repair. [INFER] |

## Why the top proposal beats the others

This diagnostic resolves the gap between demonstrated terminal discrimination and unprofitable unconditional acquisition using existing rows and a fixed selector. It also avoids reviving graveyard entries or proposing a method during S1. [INFER]

C-0056 (stored-check failure-triggered replacement) depends on checking evidence and belongs to a secondary setting; C-0055 (restricted checker and acquisition-ceiling accounting) contains broader components unnecessary for this minimal discriminator. Neither needs to be falsified or closed to prioritize the standard no-check question. [OBS:knowledge/claims.jsonl] [INFER]

The result would identify which bottleneck deserves subsequent hypothesis development—early information, terminal selection, or evaluation validity—without mistaking an oracle ceiling for a usable method. [INFER]