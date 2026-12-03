I reviewed the claims, previous decision, failed Euler diagnostic, and current generation code. I recommend **one fresh, paired hinted-versus-fresh diagnostic**, with reader and accounting checks incorporated into preparation. The design can distinguish several restricted explanations, but the available records do not establish its prospective precision or runtime, so it is not launch-ready. [OBS:knowledge/claims.jsonl] [OBS:prev/decision.yaml] [OBS:experiment/audit_codex.md] [INFER]

## Rank 1 — Matched hinted versus fresh attempts

**Part A: inference-time answering; standard no-check setting.** This is a diagnostic of existing behavior, not a proposed answering method. Its intended decision is whether hint conditioning deserves further investigation after matching execution and evaluation. [INFER]

### 1. Target claims and actionable question

The targets are:

- **C-0085 (hinted versus fresh Euler attempts):** whether conditioning on a first answer changes correctness through preservation, rescue, or submission behavior. [OBS:knowledge/claims.jsonl]
- **C-0088 (execution confounding):** whether the historical difference disappears under matched execution conditions and common evaluation. [OBS:knowledge/claims.jsonl]
- **C-0048 (evaluation and accounting distortion):** whether differential grading errors or omitted costs materially inflate the apparent advantage. [OBS:knowledge/claims.jsonl]

A validated contrast would inform **T05, the thread comparing inference-time methods on the accuracy–cost frontier**. This proposal does not duplicate that thread’s complete-policy baseline comparisons, the reinforcement-learning threads, or the proof thread. [OBS:knowledge/threads.json] [INFER]

### 2. Smallest retained setup

Use the existing **170-problem Euler panel and gpt-oss-120b**, initially specifying one independent generation block per problem. Each block contains a newly generated first attempt and two reset-session branches. Fresh first attempts avoid importing the historical panel’s unrecoverable costs and execution lineage. [OBS:CHARTER.md] [OBS:experiment/exec_stdout.md] [INFER]

| Component | Frozen behavior |
|---|---|
| First attempt | Generate from the original problem, retaining complete outputs and usage. |
| Fresh branch \(F\) | Generate again from the original problem in a reset session. |
| Hinted branch \(H\) | Generate in a reset session from the original problem plus the existing first-answer hint template. |
| Missing first answer | Use the literal `unknown`, matching the existing template’s missing-answer behavior; retain these problems in the primary population. |
| Execution | Match checkpoint, sampling settings, tool environment, token limits, and serving configuration. Randomize branch order within each problem. |
| Evaluation | Use the same frozen, gold-independent answer reader for every attempt. Gold answers and offline judgments never affect generation or branch selection. |

These are proposed design choices, not executed conditions. The existing hint template and `unknown` behavior are visible in the PHP implementation. [OBS:~/SJ/POSTECH/nlp/poc/php_eul.py] [INFER]

Use **explicit parsable submission** as the primary answer endpoint; absent submission counts as incorrect. Retain a common final-text reader as an evaluation sensitivity analysis on the same trajectories. Do not change readers after observing which favors an arm. [INFER]

Remove the random-number arm. It introduces another contrast without being necessary to test the matched hinted-minus-fresh prediction. The resulting experiment cannot identify whether any effect comes specifically from answer content rather than the presence of a hint sentence. [INFER]

A single hinted branch is **not complete Progressive-Hint Prompting**. The verified paper, *Progressive-Hint Prompting Improves Reasoning in Large Language Models*, describes repeated interactions using previous answers as hints; this diagnostic isolates one such interaction. [FACT:arXiv:2304.09797] [Paper](https://arxiv.org/abs/2304.09797)

### 3. Measurements and quantitative predictions

Let \(Y_1,Y_H,Y_F\) denote specification-valid binary correctness under the common submission endpoint. Define

\[
p=P(Y_1=1),\qquad
r_T=P(Y_T=1\mid Y_1=0),\qquad
b_T=P(Y_T=0\mid Y_1=1).
\]

The primary contrast decomposes exactly as

\[
\Delta a=E[Y_H-Y_F]
=(1-p)(r_H-r_F)+p(b_F-b_H).
\]

The first term measures additional rescue of incorrect first attempts; the second measures additional preservation of correct first attempts. This identity describes outcomes without establishing an internal reasoning mechanism. [INFER]

| Competing explanation | Quantitative prediction | Discriminating observation |
|---|---|---|
| Pure execution confounding, C-0088 | \(\Delta a=0\) under matched conditions. | A sufficiently precise, validated nonzero contrast contradicts this scoped prediction. |
| Preservation-only difference | \(r_H-r_F=0\), while \(b_F-b_H>0\). | A rescue contrast distinguishable from zero contradicts preservation-only behavior. |
| Rescue-only difference | \(b_F-b_H=0\), while \(r_H-r_F>0\). | A preservation contrast distinguishable from zero contradicts rescue-only behavior. |
| Opposing effects | \((1-p)(r_H-r_F)=-p(b_F-b_H)\ne0\). | The pooled contrast is zero despite nonzero conditional contributions. |
| Evaluation/accounting explanation, C-0048 | Correcting differential label errors and omitted costs removes the claimed useful margin. | A bounded correction too small to remove the margin contradicts this explanation for the measured contrast. |

The first prediction comes from the ledger; the remaining rows are restricted explanatory models derived from the decomposition. They are not mutually exclusive descriptions of every possible outcome. In particular, C-0088’s zero population mean does not imply zero conditional effects. [OBS:knowledge/claims.jsonl] [INFER]

For recorded-minus-valid correctness error \(e_T\) and omitted cost \(m_T\), measured in thousands of tokens,

\[
\Delta U_{\rm recorded}-\Delta U_{\rm valid}
=100E[e_H-e_F]+0.5E[m_H-m_F].
\]

This provides a signed correction target; merely discovering some grading errors does not establish inflation. [INFER]

Also retain submission rates, raw finish reasons, truncation, full tool outputs, tool failures, token identities, available log probabilities, session lineage, and per-call usage. Submission-conditioned accuracy is descriptive because the intervention can change which attempts submit. [INFER]

### 4. Accuracy and cost reporting

Report three freshly measured points: retaining the first attempt, returning the fresh branch after purchasing the first attempt, and returning the hinted branch after purchasing the first attempt. Charge the first attempt to both branch procedures, including when its answer is missing. [INFER]

For each, report:

- Accuracy and paired accuracy differences.
- Fully charged tokens, with input and generated tokens separately visible.
- \(U=100\,acc-0.5\,ktok\), using an identical declared accounting convention.
- Active parameters × processed tokens as the requested FLOPs-proportional cost proxy.
- Failed and retried calls, including consumed work that produced no answer. [INFER]

These points diagnose conditioning. They cannot establish superiority over complete contemporary baselines; that comparison remains T05’s responsibility. [OBS:knowledge/threads.json] [INFER]

### 5. Precision and resource admission

For problem \(i\), let \(D_i\) be the hinted-minus-fresh correctness difference, averaged over any prespecified independent blocks. The required approximate minimum detectable effect is

\[
\mathrm{MDE}_{a}\approx 2.80\,s_D/\sqrt{170},
\]

with paired bootstrap resampling of whole problems. Conditional rescue and preservation contrasts require their own precision assessments. [INFER]

**No endpoint-compatible numerical \(s_D\) is supplied.** The stored diagnostic’s failure-cell utility MDE cannot be reused for this accuracy contrast. Historical seed rotations also do not establish independent replication or variance transport to freshly hinted attempts. [OBS:experiment/results/report.json] [OBS:prev/decision.yaml] [INFER]

The previous **four-percentage-point contradiction target** remains a provisional planning target, not an evidence-backed expected effect. Its admission condition would be

\[
2.80\,s_D/\sqrt{170}\le 0.04.
\]

Claude must calculate endpoint-specific planning scenarios and justify the plausible effect before generation. If the MDE exceeds that effect, the diagnostic must be redesigned rather than launched. Increasing repetitions must preserve problem clustering and account for between-problem effect heterogeneity. [OBS:knowledge/claims.jsonl] [INFER]

**GPU estimate:** unknown for this reduced, fully fresh design. The earlier 6–12 GPU-hour estimate concerned a different proposal and should not be inherited. Set a **16 aggregate GPU-hour ceiling**, including any generation dry run; admit the design only after a serving-time estimate supports completion within that ceiling. GPU count multiplied by elapsed time is the charged resource. [OBS:prev/synthesis.md] [OBS:CHARTER.md] [INFER]

Preparation uses zero generation GPU-hours. Codex reviews the resulting artifacts; Claude performs calculations, implementation, labeling, and execution. [INFER]

### 6. Known-answer and evaluation checks

Before substantive generation, require the following production-path fixtures:

| Fixture | Required result |
|---|---|
| Submitted correct, unsubmitted correct, submitted wrong, and empty outputs | Only the unsubmitted-correct fixture changes between submission-required and final-text scoring. |
| Planted preservation, rescue, and cancellation populations | Recover the exact decomposition, including zero aggregate effect with nonzero conditional effects. |
| A failed call with known consumed tokens followed by success | Accuracy remains unchanged; charged cost includes both calls. |
| First-answer and missing-answer prompts | Delivered prompt bytes match the frozen specification. |
| Deliberately failed prerequisite with stale passing artifacts present | Dependent execution refuses to continue. |

These are proposed deterministic checks, not results obtained this session. [INFER]

Offline validation must inspect specifications, gold labels, and a sample of disagreements before attributing a gain. Include concordant cases through a probability-based sample if estimating a population correction; a selected disagreement sample alone cannot bound C-0048’s contribution. Preserve unresolved judgments and correction uncertainty. [INFER]

**E-0049, the stored Euler acquisition diagnostic, remains unsuitable as validated endpoint evidence:** its executor withdrew the registered failure-partition and full-cost endpoints, while its retained machine-readable report still conflicts with that withdrawal. A fresh experiment need not recover those missing historical costs. [OBS:experiment/exec_stdout.md] [OBS:experiment/audit_codex.md]

### 7. Outcomes, ledger consequences, and next stage

| Outcome | Interpretation and next action |
|---|---|
| Validated matched difference excludes zero | Record a descriptive pilot observation and proceed to **S2, observation and gap review**. C-0088 remains hypothesized until an appropriate confirmation and audit. |
| Correction removes the apparent advantage | Record the signed correction and its uncertainty; prioritize evaluation repair before method attribution. Proceed to S2. |
| Rescue and preservation cancel | Record the conditional pattern; do not interpret the pooled null as evidence for execution confounding. Proceed to S2. |
| Confidence intervals remain too wide | Report **imprecise**, with no hypothesis status change; return to S1 only for a cost-justified redesign. |
| Required accounting, evaluation, or execution conditions fail | Report **infeasible**, retain the failure evidence, and repair the specific instrument in S1. |
| A later adequately powered confirmation contradicts a registered prediction | Only then consider a scoped **falsified** status after audit. |

These are proposed decision rules; no claim status changes follow from this design document. [INFER]

**G-0006, the retired adoption-mixture explanation, is not revived.** The proposed outcome decomposition does not provide its required held-out predictive calibration. [OBS:knowledge/graveyard.jsonl] [INFER]

```refs-jsonl
{"id":"arXiv:2304.09797","title":"Progressive-Hint Prompting Improves Reasoning in Large Language Models"}
```

~~~brief
The strongest diagnostic is a fresh comparison of hinted and unhinted second attempts on the same Euler problems. It addresses C-0085 (how hints change outcomes), C-0088 (execution differences explain the historical contrast), and C-0048 (grading or accounting inflates apparent gains).

Source inspection confirms inconsistent submission requirements and missing failed-retry costs. Those findings justify common evaluation and complete logging, but do not establish how much either defect changes the reported advantage.

The proposed experiment separates rescue of wrong first attempts from preservation of correct ones. This is mathematical reasoning, not an experimentally established mechanism.

We do not know whether the contrast is detectable within 16 aggregate GPU-hours. The cheapest next step is Claude’s endpoint-specific precision calculation and runtime estimate, followed by the required production checks. No experiment was run or queued, and no scientific claim changed.
~~~

## Why the top proposal beats the others

Matched fresh generation directly changes hint conditioning while controlling execution, so the competing explanations predict different outcomes. Reader replay belongs inside preparation because it cannot independently distinguish rescue, preservation, and execution confounding. Targeted historical gold screening can find defects but cannot establish their population contribution. One paired contrast therefore offers the clearest anticipated information per GPU-hour, although its actual cost efficiency remains unmeasured. [INFER]