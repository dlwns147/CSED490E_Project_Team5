I reviewed E-0048 (the stopped Euler failure-partition diagnostic), its implementation, and the proposed replacement. E-0048 supplies evidence about a failed statistical instrument, but no evidence for or against the Euler hypotheses. [OBS:experiment/audit_codex.md] I recommend one bounded, zero-GPU diagnostic that first determines what the stored panel can identify; confidence in this design correction is higher than confidence in any scientific explanation. [INFER]

### Corrections needed before another registration

The proposed E-0049 replacement still conflates three different problems: an undefined conditional rescue rate, an uncertain acquisition ceiling, and an underpowered scientific comparison. [OBS:prev/synthesis.md] [INFER]

- **An empty failure cell does not make the entire empirical ceiling undefined.** Its contribution is zero, leaving the normal-cell contribution. The conditional rescue-rate difference is undefined when a required denominator is zero; generalization to unseen failures remains unsupported. [INFER]
- **A rare-failure planting constraint is not an estimability criterion.** If a scenario requires failure-cell mean payoff \(3/q>100\), that particular planting is impossible under the payoff bound. The total ceiling can still be defined, and its normal cell can contribute positively. [INFER]
- **The proposed rescue simulation does not plant its stated contrast.** With \(p\) varying across problems, replacing \(p\) by \(\min(p+r,1)\) produces an average increment \(E[\min(r,1-p)]\), generally smaller than \(r\). Detecting a lower limit above zero also does not calibrate the registered decision requiring a lower limit of at least 0.10. [INFER]
- **A failure-frequency inventory cannot establish power.** Payoff variance, correctness discordance, costs, and dependence within problems also matter. [INFER]

These are reasons to simplify the replacement, not to revise E-0048’s stopped disposition. [INFER]

### Ranked proposal 1 — Euler identification and precision diagnostic

**Part A: inference-time answering. Standard setting: no check.** Correctness validation occurs offline; no gold label or checker becomes an answer-time feature. This proposal measures existing records and proposes no new answering method.

**Target questions.** C-0057 asks how much acquisition value exists within a fixed first-attempt partition. C-0059 hypothesizes that observable process failures identify valuable fresh attempts. C-0048 hypothesizes that grading or accounting defects inflate apparent opportunity. C-0047 concerns information arriving too late for acquisition; this diagnostic addresses only its binary failure-partition restriction. [OBS:knowledge/claims.jsonl]

**Immediate question:** Can the frozen Euler panel distinguish a failure-partition ceiling above versus below 2.0 utility units, after accounting for uncertain correctness and complete costs?

#### Mathematical model and measurements

For an ordered attempt pair, define:

\[
S=\mathbf1\{T_2<T_1\},\qquad
D=100S(Y_2-Y_1)-0.5K_2.
\]

Here \(T_j\) is generated-token length, \(Y_j\) is specification-valid correctness, and \(K_2\) is the fully charged second-attempt cost in thousands of tokens. Ties retain attempt 1. Thus \(D\) measures utility change relative to keeping attempt 1, with \(U=100\,\mathrm{accuracy}-0.5\,\mathrm{ktok}\). [INFER]

Let \(Z\) distinguish observable process failure from normal submission. Define

\[
m_z=E[\mathbf1\{Z=z\}D],\qquad
A=\sum_z\max(m_z,0),\qquad
H=E[\max(D,0)].
\]

The diagnostic must satisfy

\[
\max(0,E[D])\le A\le H.
\]

\(A\) is an oracle ceiling within this partition, not achieved performance of a learned gate. [INFER]

The useful addition is a **label-uncertainty bound before expensive validation**. For an entirely unresolved correctness pair,

\[
-100S-0.5K_2\le D\le100S-0.5K_2.
\]

Known labels tighten these bounds. Average lower and upper contributions within each problem, then across problems, obtaining \(\underline m_z,\overline m_z\). The finite-panel ceiling obeys

\[
\sum_z\max(\underline m_z,0)
\le A_{\mathrm{panel}}\le
\sum_z\max(\overline m_z,0).
\]

These are deterministic identification bounds, not confidence intervals or population guarantees. Bounding pairs separately is conservative when attempts recur across rotations. [INFER]

#### Competing predictions

| Explanation | Quantitative prediction | What distinguishes it |
|---|---|---|
| Useful failure-partition opportunity, the ceiling component of C-0059 | Validated population \(A>2.0\) utility units. | An eventual adequately powered interval lies above 2.0. A positive ceiling alone does not establish the separate rescue-rate mechanism. [INFER] |
| Opportunity exists but this early partition misses it, a restricted C-0047 explanation | \(A<2.0\), while \(H>2.0\). | Both quantities must use the same payoff and validated accounting; this excludes only the specified partition. [INFER] |
| Apparent opportunity is an evaluation/accounting artifact, C-0048 | Recorded \(A>2.0\), but corrected \(A\le2.0\). | Corrections remove the threshold crossing after cell choices are recomputed. Broad unresolved bounds alone do not establish this explanation. [INFER] |

The preparatory diagnostic may show that these predictions cannot yet be distinguished. That is an informative precision or validation result, not a scientific falsification. [INFER]

#### Smallest setup

Use the existing manifest for **170 Euler problems, seeds 1–6**, with cyclic ordered pairs \(1\to2,\ldots,6\to1\). Average rotations within each problem; the six rotations are not six independent replications. [OBS:experiment/results/manifest.json] [OBS:experiment/prereg.md]

Claude performs the following bounded preparation; Codex reviews its artifacts:

1. **Verify inputs and traces.** Enforce frozen file, population, parser, and dependency hashes. Establish execution lineage, failure-flag semantics, finish reasons, truncation, and complete token accounting. Missing metadata remains unknown. Retain provenance and logprob availability without reconstructing absent signals. [INFER]
2. **Produce the label-free inventory and bounds.** Record failure membership, unknown metadata, token lengths, and charged costs. Compute the finite-panel ceiling bounds allowing correctness to remain unresolved. Do not stop the total ceiling calculation merely because the failure cell is empty. [INFER]
3. **Perform bounded validation.** Retain the existing maximum of 40 ordered pairs: up to 10 from each failure-status × recorded-discordance stratum, sampled with the registered sorted-key procedure and PCG64 seed 20261213. Claude checks answers, specifications, and gold labels blind to selector payoff; retain inclusion probabilities and unresolved judgments. Apply corrections wherever an attempt recurs. [OBS:experiment/prereg.md] [INFER]
4. **Report identification and precision.** Recompute recorded, corrected, and uncertainty-bounded cell contributions. Estimate problem-level variability for later planning, without promoting a population claim from this preparatory pass. [INFER]

If the initial bounds already exclude a useful **finite-panel** ceiling, additional labeling is unnecessary for that narrow conclusion. If even optimistic resolution of the permitted audit cannot settle the threshold, record that limitation rather than silently expanding the audit. [INFER]

#### Known-answer sanity checks

Exercise the production pairing and contribution functions, rather than duplicate their algebra in a separate test:

- Enumerate correctness combinations, token ties, and both acquisition-cost cases; verify cost is charged even when attempt 1 is retained.
- Supply a fixture with no failures and a positive normal-cell contribution; the ceiling must remain defined.
- Supply known labels and then hide them; the uncertainty interval must contain the known ceiling and collapse when all labels are restored.
- Enforce the historical baseline-reproduction stop before computing scientific endpoints. [INFER]

The existing implementation’s algebra check duplicates formulas, and its baseline-reproduction failure does not stop later computation; both require repair before reuse. [OBS:experiment/results/euler_failure_diagnostic.py]

#### Detectable effect and execution boundary

**No numerical Euler minimum detectable effect is available in the supplied results.** The immediate deliverable is the bounded preparation needed to obtain it, not a confirmatory proof of concept. [OBS:experiment/exec_stdout.md]

For each linear cell contribution, report

\[
\mathrm{MDE}_z\approx
2.80\,s_{D_z}/\sqrt n
\approx2.80\,\mathrm{SE}_{\mathrm{bootstrap},z},
\]

using whole-problem resampling. Do not divide the bootstrap standard error by \(\sqrt n\) again or present a cell-level MDE as the MDE of nonlinear \(A\). [INFER]

A subsequent confirmatory registration must calibrate the actual ceiling decision against its distance from 2.0, using a coherent payoff model and measured variability. If detectable effects exceed defensible plausible effects, do not run that comparison. The stored rare-failure calibration already warns against assuming adequate precision: it detected a planted 3.0-unit ceiling above the 2.0 threshold in 6.8% of 500 synthetic panels, versus 96.6% in the balanced configuration; neither percentage measures Euler power. [OBS:experiment/results/ka.json]

**Resources:** 0 GPU-hours; proposed caps of 4 CPU-hours, 4 person-hours of validation, and 8 elapsed hours. These are caps, not measured runtime estimates. Preserve actual exit codes, unfiltered logs, versioned outputs, and incomplete artifacts at a cap. [INFER]

Report matched baseline accuracy, fully charged tokens, and utility wherever records permit. Keep seed-5 Progressive-Hint Prompting comparisons separate from rotation-averaged comparisons; identify unavailable baselines explicitly. An oracle ceiling is not an achieved point on the accuracy–tokens frontier. [INFER]

#### Outcomes and ledger consequences

| Outcome | Consequence and next stage |
|---|---|
| Missing lineage, costs, or valid failure semantics | Record the affected endpoint as infeasible; leave scientific claims unchanged and remain in S1. |
| Correctness uncertainty straddles 2.0 | Record validation-limited identification; retain C-0048 as hypothesized and design targeted validation in S1. |
| Precision cannot distinguish the competing predictions | Record a planning limitation; leave C-0059 unchanged and redesign in S1. |
| Finite-panel bounds exclude 2.0 | Record the scoped bound, without claiming population falsification; proceed to S2 observation/gap review. |
| Validated opportunity and plausible precision survive preparation | Proceed to S2 review, then register the powered discriminating experiment; do not automatically support C-0059. |

These dispositions keep infeasibility, falsification, and imprecision separate. [INFER]

### Why the top proposal beats the others

This proposal uses existing attempts and directly checks whether the desired conclusion is identifiable before spending effort repairing conditional rescue intervals. It avoids selecting between competing interval procedures, inventing a rescue-effect planting, or treating failure prevalence as sufficient evidence of power. [INFER]

The MathConstruct information-timing diagnostic remains a reasonable later comparison, but its precision is also unknown; moving there now would not resolve that requirement. Reinforcement-learning work remains with thread T01, and no graveyard proposal is revived. [OBS:prev/synthesis.md] [OBS:knowledge/threads.json] [OBS:knowledge/graveyard.jsonl]