I reviewed the Part B hypotheses, the previous synthesis, and the stored experiment’s implementation and audit. The best next diagnostic is a termination-matched, label-validated test of the MathConstruct shorter-attempt signal; the existing result does not establish that the signal survives these controls or transfers to reinforcement learning. [OBS:prev/synthesis.md] [OBS:~/SJ/POSTECH/nlp/host/rloop/experiments/E-0040/audit.json] [INFER]

## Ranked proposal 1 — Does shortness retain correctness information?

**Part B; standard setting (iii), no check.** This is an offline diagnostic of an existing signal, not a proposed training method. Labels are used only to evaluate the signal, never to construct its preference. [INFER]

### Target claims and existing evidence

The primary contrast is between **C-0073 (termination explains shortness)** and the information premise of **C-0071 (correctness-aligned reward transfer)**. **C-0075 (evaluation and accounting artifacts)** is a competing explanation that must be checked before interpreting the contrast. [OBS:knowledge/claims.jsonl]

**E-0040 (stored-attempt trace discrimination)** reports shorter-attempt correctness selection of **0.661**, versus chance **0.5**, with simultaneous interval **[0.545, 0.770]**. The MathConstruct panel contained **276 instances and 12 stored inference seeds**, with observed correctness discordance on **110 instances**. These are not independent training replications. Its audit limits the finding to recorded labels and observed discordance, and reports that raw rows were unavailable for verification. [OBS:~/SJ/POSTECH/nlp/host/rloop/experiments/E-0040/results.md] [OBS:~/SJ/POSTECH/nlp/host/rloop/experiments/E-0040/audit.json]

### Smallest setup

Claude should use only the existing MathConstruct panel:

- Input files: `tirsubf_OWN_mcong_medium_s{s}.jsonl`, for stored seeds `s=1,…,12`, under the results root resolved by `poc/tir_native.py`.
- Population and source-problem grouping: the existing `mcong` population and the grouping used by `poc/discord.py`.
- No new generations, training, Euler diagnostic, or changes to the other thread’s experiment. [OBS:~/SJ/POSTECH/nlp/poc/discord.py] [INFER]

Before reading diagnostic outcomes, freeze a manifest containing file hashes, checkpoint and recipe identifiers, instance IDs, seed/session lineage, and field definitions. Conflicting duplicate rows must stop the affected endpoint rather than silently overwrite an attempt. The old loader overwrites duplicate instance–seed entries, converts missing MathConstruct token counts to zero, and reduces finish information to a submitted/not-submitted Boolean; those behaviors cannot establish the required matching. [OBS:~/SJ/POSTECH/nlp/poc/discord.py] [INFER]

Use exact recorded termination categories, explicit truncation status, and available execution-failure categories. Require matching checkpoint, recipe, and documented execution conditions. Missing tool outputs prevent claims about execution provenance; missing termination or lineage evidence makes the corresponding controlled endpoint infeasible. Do not infer “normal completion” from a missing field. [INFER]

### Measurement and mathematical prediction

For instance \(i\), let \(\mathcal M_i\) contain all unordered attempt pairs that:

1. match the frozen execution and termination conditions; and
2. have exactly one validated correct answer.

For pair \((j,k)\), define \(W_{ijk}=1\) when the correct attempt is shorter, \(0\) when it is longer, and \(1/2\) for equal lengths. Define

\[
r_i=\frac{1}{|\mathcal M_i|}
       \sum_{(j,k)\in\mathcal M_i}W_{ijk},
\qquad
r_{\mathrm{matched}}
=\frac{1}{|\mathcal I|}\sum_{i\in\mathcal I}r_i,
\]

where \(\mathcal I\) contains instances with an eligible discordant pair. This retains problem weighting rather than allowing instances with more pairs to dominate. [INFER]

Under the restricted termination explanation,

\[
Y\perp L\mid(i,Z,B),
\]

where \(Y\) is correctness, \(L\) is generated length, \(Z\) is termination state, and \(B\) is execution condition. With exchangeable matched attempts, the prediction is

\[
r_{\mathrm{matched}}=\tfrac12.
\]

Residual correctness information predicts \(r_{\mathrm{matched}}>1/2\). This tests conditional association, not whether termination causally mediates the original signal. [INFER]

| Competing explanation | Discriminating prediction |
|---|---|
| C-0071, residual-information premise | Validated matched selection remains above chance. This supports only the information premise; optimizer alignment remains unknown. [INFER] |
| C-0073, termination-only restriction | Matched selection equals chance even if the unmatched statistic favors shorter attempts. [INFER] |
| C-0075, recorded-label artifact | Revalidating correctness materially changes the eligible discordant pairs or removes the apparent matched advantage. [INFER] |

These explanations can coexist. Report the unmatched estimate on the same eligible instances alongside the matched estimate, so population exclusion is not mistaken for attenuation from matching. [INFER]

### Evaluation and trace audit

Before attributing residual discrimination to correctness, Claude should inspect statement–checker agreement on disagreements between the frozen shortness preference and recorded correctness, including pairs within the matched endpoint. An initial sample is a fault-finding check, not a population correction estimate. [INFER]

For a decisive validated endpoint, validate all attempts that can enter termination-matched pairs, including recorded concordant pairs: label corrections can create discordance as well as remove it. Unresolved cases require explicit sensitivity bounds or an infeasible validated endpoint; a selected audit sample cannot certify the full panel. [INFER]

Retain original and corrected labels, exact finish reasons, truncation, lengths, session lineage, available logits/log probabilities, execution records, and failure kinds. Missing logits do not invalidate a length-only test, but they preclude confidence-based interpretations. [INFER]

### Precision gate and known-answer check

Use a paired bootstrap over **source problems**, preserving their instances and attempts. Recompute pair eligibility and the complete ratio estimator within each replicate. Undefined replicates caused by absent eligible discordance must be reported and handled by a preregistered rule, not silently discarded. [INFER]

For planning, declare **\(r_{\mathrm{matched}}=0.60\)** as a design alternative: an absolute **0.10 selection-probability difference** above chance. This is an explicit sensitivity target, not a new measured effect or a claim that the old pooled result transfers to matched pairs. [SPEC]

Claude must compute the endpoint-specific minimum detectable effect before the confirmatory diagnostic:

\[
\mathrm{MDE}\approx2.80\,\widehat{\mathrm{SE}}_{\mathrm{cluster}},
\]

equivalent to \(2.80s_D/\sqrt n\) when \(s_D\) is the appropriate cluster-level dispersion. Neither pair count nor the number of stored seeds is the independent sample size. If the MDE exceeds the declared plausible effect, redesign before running the confirmatory comparison. **No numerical power clearance is established here.** [INFER]

The synthetic known-answer check should exercise the actual loader, matching, weighting, and bootstrap with:

- a termination-only population whose pooled shortness signal is positive but matched rate is exactly \(0.5\);
- a residual-information population with matched rate \(0.60\);
- clustered instances, length ties, label corrections that create discordance, missing fields, and conflicting duplicates.

The first two populations test discrimination between the hypotheses; the remaining cases test whether implementation defects manufacture that discrimination. Claude should register numerical coverage and detection criteria before executing these checks. [INFER]

### Accuracy, tokens, and utility

Report validated single-attempt accuracy, mean fully charged tokens, and

\[
U=100\,\mathrm{accuracy}-0.5\,\mathrm{ktok}
\]

for the eligible panel, alongside the corresponding recorded-label quantities. Generated length used by the preference is distinct from total charged tokens. If full costs cannot be recovered, mark utility unavailable rather than treating missing costs as zero. [INFER]

This experiment supplies no trained-versus-untrained result. Future training comparisons still require the untrained checkpoint, gold-answer reinforcement learning, and majority-reward reinforcement learning on the same evaluation problems, with training costs and independent training variability accounted for. [OBS:prev/synthesis.md] [INFER]

### Cost and outcome-dependent updates

**Estimated new GPU cost: 0 GPU-hours**, conditional on qualifying stored records. CPU and label-validation effort remain unmeasured; Claude must bound those costs during preparation. Codex performs review only. [INFER]

| Outcome | Ledger consequence and next stage |
|---|---|
| Validated matched interval lies wholly above \(0.5\) | Falsify C-0073 within the eligible population; support only C-0071’s information premise. Proceed to S2, observation and gap assessment, before designing a training-transfer test. [INFER] |
| Validated interval lies wholly below \(0.5\) | Reject the termination-only equality and contradict the shorter-is-better premise on this population. Proceed to S2 with an anti-informative signal observation. [INFER] |
| Validation removes the apparent advantage | Support the scoped artifact explanation in C-0075; retain training transfer as untested. Proceed to S2 using corrected evidence. [INFER] |
| Interval spans \(0.5\) | Record imprecision; do not call C-0073 supported merely because significance is absent. Return to S1 only with a feasible precision improvement. [INFER] |
| Required fields, validation, or controls fail | Record infeasibility, not falsification. Remain in S1 for record recovery or a smaller valid endpoint. [INFER] |

## Why the top proposal beats the others

This single diagnostic tests the empirical premise motivating Part B without spending GPU time or conflating answer selection with learning. A wrong-answer-mode census would address C-0072 (wrong-mode reinforcement) and C-0076 (degenerate-answer reward exploitation), but would not resolve whether the existing shortness signal is valid. A difficulty census would inform C-0077 (difficulty limits correctness signal), but sparse inference attempts cannot establish training dynamics or training power. Those diagnostics are deferred rather than bundled into another oversized registration. [INFER]

The proposal is ready for bounded preparation by Claude, **not yet cleared for confirmatory execution**: field eligibility, validation cost, and the numerical precision gate remain unknown. No experiment was run, no ledger status was changed, and no graveyard method is revived. [INFER]