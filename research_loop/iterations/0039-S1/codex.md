I reviewed the active Euler diagnostic, the previous rejected proposal, and the generation code. A concrete reader mismatch deserves a small diagnostic: ordinary attempts can receive credit from unsubmitted final text, whereas hinted rounds require explicit submission. Its contribution is unknown, and the proposed fresh matched panel still lacks a justified prospective precision calculation. [OBS:experiment/audit_codex.md] [OBS:prev/decision.yaml] [OBS:~/SJ/POSTECH/nlp/poc/tir_submit.py] [OBS:~/SJ/POSTECH/nlp/poc/php_eul.py]

## 1. Ranked first: quantify the submission-reader contribution

**Part A; standard no-check setting; offline diagnostic only.** This addresses C-0048 (evaluation and accounting distortion) and C-0085 (unresolved hinted-versus-fresh Euler behavior). It tests a narrow, observable evaluation discrepancy without proposing an answering method. [INFER]

### Question and mathematical prediction

The ordinary generation runner grades `final` without requiring `finish == "submitted"`. The Progressive-Hint Prompting implementation, abbreviated **PHP**, reads the first answer without that restriction but imposes it on subsequent hinted rounds. The stored Euler diagnostic also reads final answers without requiring submission. These are source-level observations, not measurements of their frequency or effect. [OBS:~/SJ/POSTECH/nlp/poc/tir_submit.py] [OBS:~/SJ/POSTECH/nlp/poc/php_eul.py] [OBS:experiment/results/euler_identification_diagnostic.py]

For the **same retained attempt**, define:

- \(L\): correctness under a frozen final-text reader and recorded gold answer.
- \(Z\): whether the attempt explicitly submitted an answer.
- \(S=ZL\): correctness under the same reader with submission required.

The exact recorded-label discrepancy is

\[
B_{\mathrm{reader}}=E[L-S]=E[(1-Z)L]\geq0.
\]

Thus the question is whether recorded-correct, unsubmitted final answers contribute materially to the existing comparisons. This identity does not establish specification-valid correctness. [INFER]

For a raw hinted-versus-fresh comparison that scores hints strictly and fresh attempts loosely,

\[
\Delta_{\mathrm{common\ submission}}
-\Delta_{\mathrm{mixed\ readers}}
=B_{\mathrm{reader},F}\geq0.
\]

Consequently, **this particular asymmetry disadvantages the hinted branch**; it cannot alone manufacture a positive raw hinted advantage. Complete PHP has additional stopping and fallback behavior, so the identity must not be applied to its complete-policy contrast. [INFER]

### Competing predictions

| Restricted explanation | Predicted observation |
|---|---|
| Submission-reader differences are inactive on the retained panel. | \(B_{\mathrm{reader}}=0\); changing only submission eligibility changes no recorded scores. |
| Submission-reader differences affect the retained panel. | \(B_{\mathrm{reader}}>0\), entirely attributable to recorded-correct attempts without explicit submission. |
| Remaining differences require another explanation. | Any comparison surviving common reading remains unexplained by this restriction; execution differences, gold errors, and policy behavior remain candidates. |

These distinguish reader activity, not the full evaluation-distortion hypothesis. [INFER]

### Smallest setup

Claude performs one deterministic replay over the Euler files and problem identifiers already listed in `experiment/results/manifest.json`: the stored six-seed panel, with seed 5 reported separately because it supplied the historical PHP first attempts. Freeze the actual files, reader, gold contents, and dependency hashes before replay; enforce those hashes rather than re-resolving a glob. [OBS:experiment/results/manifest.json] [INFER]

Use only retained final text, explicit finish/submission records, recorded grades, and recorded tokens. Compare the original stored grade, the frozen final-text reader, and that identical reader with submission required. Preserve disagreements between the original grade and reconstructed grade as a separate unresolved category; retained final text was truncated during storage. [OBS:~/SJ/POSTECH/nlp/poc/tir_submit.py] [INFER]

Do not reconstruct missing hinted outputs, rerun tools, infer failure absence from truncated logs, or replay a different PHP stopping policy. Changing a reader can change subsequent hints and stopping, so rescoring a realized trajectory does not identify the performance of a regenerated policy. [INFER]

### Measurements, precision, and sanity check

Report the reader discrepancy by problem and seed, submission status, finish reason, retained-text availability, recorded accuracy, and recorded token cost. With the same fixed trajectory cost \(K\),

\[
U_L-U_S
=\left(100L-0.5K\right)-\left(100S-0.5K\right)
=100(L-S).
\]

This cancellation identifies the **readout-only utility difference**; it does not recover omitted retry costs or establish full-cost method utility. [INFER]

The primary target is a census of a fixed retained panel. There is no sampling-based minimum detectable effect for that exact replay; unresolved reconstruction or validation remains identification uncertainty. Any generalization beyond those records requires a separate problem-clustered analysis and prospective detectable-effect calculation. [INFER]

The known-answer fixture contains a correct submitted answer, a correct unsubmitted final answer, an incorrect final answer, and an empty final answer. Only the correct unsubmitted answer changes score when submission becomes mandatory; token charges remain identical. A second fixture must demonstrate that changing a reader can change PHP stopping, preventing accidental interpretation as a complete-policy replay. [INFER]

**Estimated generation cost: 0 GPU-hours.** Proposed execution cap: one CPU-hour, excluding any new labeling, which is outside this diagnostic. Claude executes through a recorded job wrapper; Codex reviews retained outputs. [SPEC]

### Outcomes and next stage

| Outcome | Ledger implication | Next stage |
|---|---|---|
| Positive, reproducible reader discrepancy | Add a narrowly scoped recorded-panel observation after review; leave C-0048 and C-0085 unresolved. | S2: incorporate the signed contribution into the research gap. |
| Zero discrepancy on complete retained records | Exclude this specific reader contribution on that panel only. | S2: prioritize execution matching and fallback behavior. |
| Missing records or irreproducible grades | Mark the affected replay infeasible; do not interpret absence of reconstructed differences as zero. | S1: carry the endpoint into fresh logging. |

Pilot execution itself changes no scientific claim status. [INFER]

## 2. Ranked second: fresh, matched hinted-versus-fresh Euler panel

**Part A; standard no-check setting.** This targets C-0085 and C-0088 (the hypothesis that execution differences entirely explain the historical hinted contrast). It retains the previous matched design but makes its unresolved precision explicit. [OBS:knowledge/claims.jsonl] [INFER]

### Measurements and competing predictions

Generate a shared first attempt \(A_1\), followed by reset-session hinted and fresh attempts \(H,F\), with matched checkpoint, sampling, tool limits, reader, and serving conditions. Randomize branch execution order. Define correctness \(Y_1,Y_H,Y_F\), first-attempt accuracy \(p\), rescue probability \(r_T=P(Y_T=1\mid Y_1=0)\), and breakage probability \(b_T=P(Y_T=0\mid Y_1=1)\). Then

\[
\Delta a=E[Y_H-Y_F]
=(1-p)(r_H-r_F)+p(b_F-b_H).
\]

This is an outcome decomposition, not an identified adoption mechanism. [INFER]

| Restricted explanation | Quantitative prediction |
|---|---|
| Pure execution confounding | The validated matched mean satisfies \(\Delta a=0\). |
| Preservation-only difference | \(r_H-r_F=0\); any mean difference comes from \(b_F-b_H\). |
| Rescue-only difference | \(b_F-b_H=0\); any mean difference comes from \(r_H-r_F\). |
| Evaluation distortion accounts for the apparent difference | The recorded contrast disappears after valid correction or remains unidentified within correction bounds. |

These explanations overlap. Opposing rescue and preservation effects can produce a zero average, so a nonsignificant mean cannot establish execution confounding. [INFER]

### Smallest candidate setup and prospective precision

Retain the proposed **40 randomly selected Euler problems with two independent first-attempt blocks per problem**, rather than expanding endpoints or adding another population. The repetitions remain clustered by problem. [OBS:prev/synthesis.md]

For problem-level paired differences

\[
D_i=\frac12\sum_{j=1}^{2}(Y_{Hij}-Y_{Fij}),
\qquad
\mathrm{MDE}_a\approx\frac{2.80s_D}{\sqrt{40}}.
\]

Before observing data, \(D_i\in[-1,1]\) supplies only the conservative standard-deviation bound of one. That gives an approximate worst-case detectable effect of **44 accuracy percentage points**, an analytical planning bound—not a measured result. It does not justify discrimination at the previously discussed four- or six-point scales. [INFER]

A more informative planning model is

\[
\mathrm{MDE}_a\approx
2.80\sqrt{\frac{(q-\Delta a^2)(1+\rho)}{2n}},
\]

where \(q=P(Y_H\ne Y_F)\) and \(\rho\) is the within-problem correlation between paired differences. Neither quantity has a verified matched-panel estimate in the supplied record. Historical PHP-versus-ONE differences cannot substitute for this estimand. [OBS:prev/synthesis.md] [INFER]

**Admission decision:** do not launch this panel as a hypothesis-discrimination PoC under the present precision justification. A calibration-only proposal needs an explicit prospective precision target for its planning quantities; merely postponing the MDE calculation until after generation repeats the previous defect. The cheapest next check is for Claude to calculate the proposed calibration’s operating characteristics under declared variance scenarios, with Codex reviewing the retained calculation before generation. [OBS:prev/decision.yaml] [INFER]

### Baselines, traces, and validation

If admitted, preserve complete trajectories for ONE (retain the first attempt), PHP, ASC-2 (the existing agreement-based continuation baseline), PROV2 (the provenance-based selector), and CONF-TAIL (the tail-confidence selector). A single hinted continuation is not complete PHP. Report paired accuracy and token differences, the accuracy–tokens trade-off, and secondary utility \(U=100\,acc-0.5\,ktok\), charging every purchased stage and failed work. [OBS:prev/synthesis.md] [INFER]

Retain token identities and log probabilities, raw and model-visible tool outputs, finish reasons, submission records, truncation, execution lineage, and consumed failed-request tokens. Audit specifications, gold answers, and a frozen disagreement sample before attributing any gain. Missing cost reconciliation makes full-cost endpoints unavailable. [INFER]

Known-answer tests must recover planted zero, rescue-only, preservation-only, and cancellation cases; exercise baseline stopping/fallback behavior; and show that injected failed-call tokens reduce utility without changing correctness. [INFER]

**Cost:** the previous proposal’s 1–2 GPU-hour estimate is speculative. Retain a hard cap of **16 aggregate allocated GPU-hours**, but do not assert that the complete panel fits until serving cost is justified. [OBS:prev/synthesis.md] [SPEC]

### Outcomes and next stage

A completed pilot supplies descriptive observations for S2, without claim promotion. A later adequately powered, validated nonzero matched contrast could contradict C-0088. Wide intervals mean **imprecise**; failed logging, accounting, or completion means **infeasible**. Neither outcome falsifies the substantive explanation. [INFER]

The retired adoption-mixture explanation is not revived: no evidence supplied here meets its held-out calibration condition. [OBS:knowledge/graveyard.jsonl]

## Why the top proposal beats the others

The reader replay has a concrete source-level discrepancy, an exact signed prediction, frozen input locations, and zero generation cost. It can establish whether that discrepancy matters on the retained panel without pretending to recover missing historical costs or execution traces. The fresh matched panel has greater eventual scientific value, but its present precision justification does not support the intended discrimination. No experiments, labels, measurements, file changes, or queue updates were performed in this review. [INFER]