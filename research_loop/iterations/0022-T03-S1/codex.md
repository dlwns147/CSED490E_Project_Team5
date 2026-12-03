I reviewed the claim ledger, the stored trace-discrimination report, and the confidence-recording code. C-0053 (the confident-shortcut hypothesis) remains unresolved: existing tool-call comparisons are imprecise, and pooled answer-confidence results do not establish the proposed within-problem mechanism. [OBS:knowledge/claims.jsonl] [OBS:~/SJ/POSTECH/nlp/host/rloop/experiments/E-0040/results.md] I recommend one zero-GPU diagnostic on existing Euler attempts, conditional on trace availability and a computed precision gate; no new measurements were performed here. [INFER]

## Rank 1 — Test the joint shortcut signature on matched stored attempts

**Part A: inference-time research. Standard setting: no check at answer time.** This is a diagnostic, not a proposed selector or solution. Offline correctness validation supplies evaluation labels only. [INFER]

### Question and competing explanations

The target is **C-0053**, which predicts that wrong attempts use fewer tool calls while expressing higher answer confidence. The principal alternative is **C-0051 (execution-state confounding)**: apparent trace information identifies different recipes or session states rather than correctness within comparable attempts. A further alternative is that answer-confidence effects reflect answer length or logging artifacts. [OBS:knowledge/claims.jsonl] [INFER]

The existing **E-0040 (stored-attempt trace-discrimination experiment)** reports a more-calls-is-correct rate of 0.511, with simultaneous interval [0.389, 0.629], across 59 Euler problems containing correctness-discordant pairs in the six-seed panel. This is unresolved evidence, not support for shortcut mode. [OBS:~/SJ/POSTECH/nlp/host/rloop/experiments/E-0040/results.md]

The confidence logger retains at most 64 final-message token log-probabilities. Those values are not automatically the probabilities of the normalized answer alone; a sum also depends on the number of retained tokens. This measurement distinction must be resolved before interpreting confidence as a mechanism. [OBS:~/SJ/POSTECH/nlp/poc/lp_session.py] [INFER]

### Smallest setup

Use only the existing Euler `tirdis2` initial-attempt pairs with seeds **14/15 and 16/17**, covering the recorded 170-problem panel. The computation record identifies these as attempts with confidence recorded during generation; their availability and eligibility still require verification. Do not use referee, judge, or continuation outputs. [OBS:~/SJ/POSTECH/nlp/docs/prereg/PREREG_DIFF.md] [INFER]

Claude should freeze the exact file manifest, checksums, model settings, reader version, and session lineage before computing endpoints. Inspect the existing implementations in `poc/lp_session.py` and `poc/tir_dispute2.py`; an analysis implementation and successful preflight are still required, so this proposal is **not execution-ready or locked**. [INFER]

For the primary endpoint, require both attempts to have:

- Comparable initial execution conditions and independent session lineage.
- Normal completion, a parsable final answer, and no recorded truncation.
- Recorded tool-call counts and complete, alignable answer-token log-probabilities.

Missing fields remain missing; do not zero-fill them. Do not define eligibility using correctness, confidence, call count, or recorded output support. Output-support reconstruction belongs to T04 (provenance-censoring research), and this diagnostic does not depend on it. [INFER]

### Measurements and quantitative model

Let \(N\) denote tool calls, \(Q\) mean sampled log-probability over the normalized answer tokens, and \(Y\) validated correctness. Larger \(Q\) means higher answer confidence. On each correctness-discordant pair, define

\[
A=\operatorname{sgn}(N_{\rm right}-N_{\rm wrong}),\qquad
B=\operatorname{sgn}(Q_{\rm wrong}-Q_{\rm right}).
\]

Ties contribute zero. Average eligible pairs within each problem before averaging problems. Then

\[
r_N=\tfrac12+\tfrac12E[A],\qquad
r_Q=\tfrac12+\tfrac12E[B].
\]

Here \(r_Q\) is the rate at which **lower** answer confidence identifies the correct attempt. [INFER]

A minimal shortcut-mixture model assumes that a fraction \(\alpha\) of discordant pairs exhibit shortcut separation, with conditional signed effects \(a>0\) and \(b>0\); the remaining pairs have zero signed effects. It predicts

\[
r_N-\tfrac12=\frac{\alpha a}{2},\qquad
r_Q-\tfrac12=\frac{\alpha b}{2}.
\]

Thus both margins must be positive on the same eligible population. The model does not identify \(\alpha\), establish a discrete latent mode, or imply causal effects of tool use. [SPEC] [INFER]

| Explanation | Predicted diagnostic outcome |
|---|---|
| Operational shortcut-mixture model | Both \(r_N>0.5\) and \(r_Q>0.5\) persist within matched execution conditions. |
| Execution-state-only explanation | Both rates equal 0.5 after valid state matching. |
| Answer-length or logging artifact | The confidence reversal disappears with complete answer-token alignment and mean log-probability; the call-count direction is unrestricted. |
| Confident errors without the proposed effort mechanism | \(r_Q>0.5\), but \(r_N\leq0.5\). |

These are model predictions rather than measured outcomes. Matching termination can change the target population; conclusions concern normally completed, eligible attempts only. [INFER]

### Validation, precision, and sanity checks

Claude should first audit the grader, gold answers, and specification on a frozen sample of contributing disagreements. Any discovered correction must propagate to every occurrence of the affected attempt. A sample audit alone cannot certify all remaining labels; report recorded-label estimates separately from validated estimates or conservative bounds where unresolved labels could change the conclusion. [INFER]

For each endpoint, estimate the standard deviation \(s_D\) of the problem-level paired contribution and compute

\[
\operatorname{MDE}\approx 2.80\,s_D/\sqrt n,
\]

where \(n\) is the number of contributing problem clusters, not the number of overlapping pairs. Use paired problem-clustered bootstrap intervals, retaining both seed blocks together when resampling a problem. Require both directional endpoints to pass for joint support, and calibrate joint power rather than treating the two marginal MDEs as sufficient. [INFER]

**The plausible effect and numerical MDE are currently unknown.** Claude must declare a defensible effect before confirmatory evaluation and compute the gate during bounded preparation. If sensitivity is inadequate, report underpowered and stop; do not authorize fresh generation from this proposal. [INFER]

Known-answer tests should include synthetic zero-effect pairs, planted joint-positive pairs, a confidence-only reversal, and ties. Token-alignment fixtures should include multi-token numeric answers, formatting tokens, absent log-probabilities, and finals exceeding the logger’s retention limit. The expected signs and missingness behavior are specified analytically; no calibration success is claimed here. [INFER]

### Cost and reporting

**Estimated generation cost: 0 GPU-hours**, because the proposal uses stored attempts only. A proposed preparation cap is four CPU-hours; actual feasibility remains unverified. Claude performs all extraction, labeling, calibration, and measurement. [INFER]

Report accuracy, mean fully charged thousands of tokens, and \(U=100\,\mathrm{acc}-0.5\,\mathrm{ktok}\) for the underlying attempt panel, alongside finish reasons, truncation, tool failures, confidence coverage, and execution provenance. No new policy utility or baseline superiority follows from this diagnostic. [INFER]

### Ledger consequences and next stage

- **Both validated directional intervals exclude 0.5 upward:** support the restricted observable signature of C-0053, while retaining uncertainty about latent modes and causality; proceed to S2 observation-and-gap review. [INFER]
- **Either directional interval lies wholly below 0.5:** falsify the corresponding component of the operational model on this panel; retain any separately supported confidence-only finding. [INFER]
- **Intervals cross 0.5:** retain C-0053 as imprecise; agreement with its predicted signs is insufficient. [INFER]
- **Required traces, lineage, or evaluation validity cannot be recovered:** record infeasible, not falsified. [INFER]

Any usable result should inform T01 (label-free reinforcement-learning research), but it supplies no evidence of training benefit. T02’s acquisition-ceiling analysis and T04’s provenance reconstruction remain separate. [INFER]

## Why the top proposal beats the others

This diagnostic tests both parts of the shortcut claim on the same attempts and directly addresses confidence measurement validity. Repeating the existing call-count analysis adds little information, while fresh generation has neither a justified effect size nor a computed power gate. Stored-row preparation therefore offers the best immediate information gain without GPU expenditure. [INFER]