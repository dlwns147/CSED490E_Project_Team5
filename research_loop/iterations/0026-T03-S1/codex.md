I reviewed the prior diagnostic, the claims ledger, and the confidence-logging code. The proposed confidence test needs a measurement-feasibility check first: the logger drops missing token probabilities, rounds retained values, and stores a different portion of the final message than the text writer retains. [OBS:~/SJ/POSTECH/nlp/poc/lp_session.py] [OBS:~/SJ/POSTECH/nlp/poc/tir_dispute2.py] I recommend one bounded, zero-GPU diagnostic; it can resolve whether the intended confidence quantity is recoverable without pretending that a hidden shortcut mechanism has already been identified. [INFER]

## Ranked proposal 1 — Resolve what stored final-message confidence measures

**Scope and target.** This is a Part A diagnostic in the standard no-check setting. It addresses C-0083 (wrong attempts have higher final-message confidence within same-problem pairs), a component of C-0053 (the latent confident-shortcut hypothesis). It does not propose a selector, change generation, or duplicate the acquisition-policy work in thread T02. [INFER]

### Why this experiment comes first

The current writer provides three concrete reasons to question the previous alignment requirement:

- `final_lp` begins after a detected channel marker, removes `None` entries, retains at most 64 values, and rounds them to three decimal places. It does not retain the corresponding token identities in the summary. [OBS:~/SJ/POSTECH/nlp/poc/lp_session.py]
- The final text stored by `tir_dispute2.py` is its last 2,000 characters, whereas the probability list retains a prefix. Re-tokenizing that text cannot generally reconstruct the missing prefix or the positions of discarded probabilities. [OBS:~/SJ/POSTECH/nlp/poc/tir_dispute2.py] [INFER]
- The writer records raw finish reasons and explicitly compares them with `"stop"`; the previous pseudocode instead required `"normal"`. That literal filter is not justified by the inspected writer. [OBS:~/SJ/POSTECH/nlp/poc/tir_dispute2.py] [OBS:prev/synthesis.md]

These are code observations, not measurements of how frequently stored rows are affected. [INFER]

### Competing explanations and quantitative predictions

Let \(\ell_j\) denote the sampled-token log-probability at position \(j\), and let \(R\) be the positions retained by the logger. The stored statistic is

\[
Q_{\mathrm{stored}}
=\frac{1}{|R|}\sum_{j\in R}\operatorname{round}(\ell_j,3).
\]

The intended content-token statistic is

\[
Q_{\mathrm{content}}
=\frac{1}{|A|}\sum_{j\in A}\ell_j,
\]

where \(A\) contains the retained final-message **content** positions. These statistics coincide only when the retained positions and boundary conventions coincide, apart from rounding. [INFER]

| Explanation | Discriminating prediction |
|---|---|
| The logged statistic represents the intended content tokens. | Retained token positions are recoverable and match the declared content boundary; differences from the unrounded mean are bounded by rounding precision. [INFER] |
| Boundary tokens contaminate the statistic. | For \(b\) boundary tokens and \(m\) content tokens, \(Q_{\mathrm{stored}}-Q_{\mathrm{content}}=\frac{b}{m+b}(\bar\ell_{\mathrm{boundary}}-Q_{\mathrm{content}})\), before rounding. The discrepancy depends on boundary composition and message length. [INFER] |
| Missing probabilities or text clipping prevent identification. | Distinct complete token records can produce the same retained text and probability summary while assigning different values to \(Q_{\mathrm{content}}\). Exact recovery is then impossible from those fields alone. [INFER] |

This experiment discriminates measurement explanations. None of these outcomes alone establishes or falsifies a latent behavioral mode. [INFER]

### Smallest setup and measurements

Claude would inspect only the initial Euler attempts from the previously proposed seed blocks 14/15 and 16/17, excluding referee, judge, and continuation outputs. The initial summaries are written before those later operations in the inspected solver. [OBS:~/SJ/POSTECH/nlp/poc/tir_dispute2.py]

The proposed execution is bounded to **2 CPU-hours and 0 GPU-hours**, with no model calls. These are planning limits, not measured runtime estimates. [SPEC]

1. Freeze the exact input manifest and available writer-version evidence. Stop if initial-attempt lineage cannot be established. [INFER]
2. Inventory existing fields for token identities, token probabilities, final text, finish reasons, truncation, calls, token accounting, and execution provenance. Missing data remain missing. [INFER]
3. Determine whether the saved artifacts identify the token positions entering `final_lp`; do not substitute successful re-tokenization for evidence of alignment. [INFER]
4. Report each failure kind separately: absent probabilities, discarded-position ambiguity, boundary ambiguity, clipped text, conflicting duplicates, or missing lineage. [INFER]

No correctness labels are needed for this diagnostic, and no correctness-oriented endpoint is computed. Its purpose is recoverability, so a minimum detectable effect for an accuracy contrast is not applicable. [INFER]

### Known-answer sanity checks

Use handcrafted response fixtures with explicit token identities and probabilities covering boundary tokens, missing probabilities, messages exceeding the retention limit, and text clipping. The expected retained positions and rounded summaries must follow exactly from the writer. [INFER]

Include two complete fixtures with identical saved summaries but different content-token means. If the analysis reports unique recovery for that pair, the instrument fails its known-answer test. This checks non-identifiability directly rather than assuming that missing information can be reconstructed. [INFER]

### Outcomes, ledger consequences, and next stage

| Outcome | Consequence |
|---|---|
| Exact content-token recovery is demonstrated. | Record feasibility evidence without promoting C-0083; proceed to S1’s bounded statistical design and implementation pre-flight. [INFER] |
| Only the logger-defined rounded statistic is recoverable. | Record the measurement limitation; any subsequent test must explicitly target that statistic, without silently calling it answer-content confidence. C-0083 remains hypothesized. [INFER] |
| Required artifacts or lineage are absent. | Record the intended endpoint as **infeasible on these artifacts**, not falsified; stop this diagnostic. [INFER] |
| Fixtures fail or the CPU limit is reached. | Record an instrument failure or incomplete feasibility assessment; no substantive claim changes. [INFER] |

The pilot does not produce a method result, so it cannot claim an accuracy–tokens or utility improvement. Any subsequent performance report must include accuracy, all-stage token costs, and \(U=100\,acc-0.5\,ktok\), alongside measured baselines. [INFER]

## Statistical repair required before a subsequent correctness test

The previous design proposed estimating correctness-oriented variance from eligibility and tie counts alone. Those counts do not determine the covariance between two seed-block contributions belonging to the same problem. Treating the historical pair total as independent problem clusters is therefore unjustified. [OBS:prev/decision.yaml] [INFER]

For a future test, define a pair score as one when the wrong member has higher confidence, zero for the reverse, and one-half for a tie. Average scores within each problem before averaging across problems. The minimum detectable effect must use the variance of these **problem-level** contributions, with both seed blocks retained together during resampling. [INFER]

An independent planning panel or an explicitly conservative variance bound is needed before the target test; an outcome-blind tie census cannot supply the unknown covariance. The previously declared effect of 0.20 is a planning assumption, not an effect justified by pooled confidence discrimination. Until that assumption and the computed power gate are defensible, no correctness test or fresh generation should be scheduled. [OBS:prev/synthesis.md] [INFER]

C-0082 (more calls identify the correct attempt among normally finished, submitted pairs) remains unresolved. It should not be added as another endpoint merely because call counts are available; that would expand this diagnostic without resolving its measurement question. [INFER]

## Why the top proposal beats the others

The feasibility diagnostic tests a specific ambiguity exposed by the actual writer, requires no GPU time, and has deterministic known-answer checks. A fresh-generation experiment would spend compute before establishing which quantity needs replacement, while another correctness analysis could produce a precise answer about the wrong confidence statistic. The bounded diagnostic therefore offers the clearest immediate information gain, without changing any hypothesis status or reviving a graveyard proposal. [INFER]