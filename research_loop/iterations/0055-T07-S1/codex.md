I recommend one fresh, gated diagnostic for **C-0102 (efficient natural-language proof generation without answer-time checking)**: compare early and late completions along unchanged generation trajectories. It can test whether completion time predicts proof validity within problems, but it cannot by itself identify why that association occurs. The current record supplies neither a computed power estimate nor a validated generation instrument, so this is a proposed experiment, not an execution-ready registration. [OBS:knowledge/claims.jsonl] [OBS:prev/decision.yaml]

## 1. Ranked proposal: coupled-cap completion diagnostic

**Setting:** Part P, standard no-check generation; grading occurs offline. No new method or solution is proposed.

### Target claims and question

The primary contrast addresses:

- **C-0104 (pure completion censoring):** conditional on the problem, natural completion time and eventual proof validity are independent.
- **C-0120 (late completions have lower validity):** proofs finishing after 16,000 but by 48,000 generated tokens are less often valid than proofs finishing by 16,000 tokens. [OBS:knowledge/claims.jsonl]

Secondary readouts concern **C-0107 (long-thinking yield waste)**, **C-0109 (limited within-problem outcome variability)**, **C-0110 (grading or accounting artifacts)**, and **C-0121 (a late-validity association remaining after adjustment for submitted-proof length)**. These readouts have narrower identification limits than the primary comparison. [INFER]

### Mathematical model and predictions

For problem \(i\), let \(T\) be total generated tokens until natural completion and \(V\) indicate a valid completed proof. Define

\[
e_i=P(T\le16{,}000),\qquad
\ell_i=P(16{,}000<T\le48{,}000),
\]

\[
p_{E,i}=P(V=1\mid T\le16{,}000),\qquad
p_{L,i}=P(V=1\mid16{,}000<T\le48{,}000).
\]

When no completed submission counts as failure, the exact cap-accuracy identities are

\[
A_i(16{,}000)=e_i p_{E,i},
\qquad
A_i(48{,}000)-A_i(16{,}000)=\ell_i p_{L,i}.
\]

Thus the shortfall from pure censoring is

\[
G_i=\ell_i(p_{L,i}-p_{E,i}).
\]

These are probability identities, not measured results. [INFER]

| Competing explanation | Predicted diagnostic outcome | What the outcome establishes |
|---|---|---|
| Pure censoring, C-0104 | \(p_{L,i}-p_{E,i}=0\), hence \(G_i=0\). | A reliable within-problem difference contradicts independence of completion time and validity. [INFER] |
| Late-validity deficit, C-0120 | The registered weighted late-minus-early contrast is negative; its practical prediction is at most −15 percentage points. | A sufficiently precise negative contrast supports an association, not a causal degradation mechanism. [OBS:knowledge/claims.jsonl] [INFER] |
| Yield waste without a validity deficit, C-0107 | Early-cap valid-output yield can exceed long-cap yield even when \(p_L=p_E\). | Equal early and late validity does not rule out a yield advantage. [INFER] |
| Grading/accounting artifacts, C-0110 | Correcting labels or costs can materially alter the recorded contrast without changing generated proofs. | Automated grading alone cannot settle the scientific contrast. [INFER] |

Early route choice, local error accumulation and recall-versus-derivation mixtures can also produce a negative late-validity contrast. This experiment must not claim to distinguish those mechanisms. [INFER]

### Smallest setup

**Population.** Use a frozen, label-independent sample of problem IDs from the local Open Proof Corpus input identified by `host/proof/opc_sel.py`: `nlp_data/proof/opc/sel_items.json`. Deduplicate by problem ID, retain only problem text for generation, and record the manifest and its hash before calls. Existing proofs, labels and judge outputs must not enter generation prompts. The script confirms the input location; I have not measured its eligible population. [OBS:~/SJ/POSTECH/nlp/host/proof/opc_sel.py]

**Generator.** Use gpt-oss-120b with a frozen checkpoint, prompt, tokenizer, sampling configuration and serving configuration. Generate eight independently seeded attempts per problem. Eight attempts follows the existing screen design; it is not a demonstrated power requirement. [OBS:prev/synthesis.md]

**Coupling.** Generate each attempt once, uninterrupted, up to 48,000 generated tokens, retaining the exact prefix at 16,000. Score the two caps from that same trajectory. This avoids an unvalidated resume request changing the model context or sampling process. It estimates the shorter-cap policy only if the cap is a server-side stopping rule and does not otherwise change generation. [INFER]

**Submission rule.** A submission requires the frozen final-channel/completion protocol. Truncation, an empty final answer or an unfinished proof receives zero submitted-proof accuracy; these remain separate failure categories. A refusal that terminates normally is retained and graded as an unsuccessful submission, rather than excluded as missing data. [INFER]

**Preparation and sample size.**

1. Claude performs the rubric audit and synthetic instrument checks described below.
2. Run **10 fresh trajectory rows**, excluded from scientific inference, to validate logging, context capacity, prefix reconstruction and throughput.
3. Compute the pre-run power gate using the checked estimator and explicit planning assumptions.
4. Admit a fixed-size screen only if the power and aggregate compute gates pass. The previous proposal of 100 problems × eight attempts is a candidate ceiling, not evidence of sufficient power. [OBS:prev/synthesis.md] [INFER]

The 10-row instrument run cannot supply a credible clustered variance estimate for a rare late-completion contrast. If no relevant variance evidence exists, Claude must use declared sensitivity scenarios and report the gate as model-based; an uncomputed gate must remain pending. [INFER]

### Primary measurement and power

Freeze the primary endpoint before evaluation labels are inspected:

\[
\widehat R=
\frac{\sum_i w_i(\bar V_{L,i}-\bar V_{E,i})}{\sum_i w_i},
\qquad
w_i=\frac{m_{E,i}m_{L,i}}{m_{E,i}+m_{L,i}},
\]

with weight zero when either completion group is absent. Here \(m_E,m_L\) are completion counts, and \(\bar V_E,\bar V_L\) are their validity fractions. [INFER]

This estimates a completion-overlap-weighted contrast under the fixed eight-attempt design. It does **not** estimate an equally weighted effect across all proof problems, and it does not identify a causal effect of thinking longer. [INFER]

Resample whole problems, retaining all associated attempts and recomputing weights. Report

\[
\operatorname{MDE}\approx2.80\,\operatorname{SE}_{\text{problem bootstrap}}(\widehat R),
\]

equivalently \(2.80s_D/\sqrt n\) under the corresponding problem-level standard-deviation convention. Compare the minimum detectable effect (MDE) with the ledger’s provisional 15-percentage-point effect. Do not choose among differently scaled endpoints by their raw MDEs, or switch endpoints after seeing which gives a favorable result. [INFER]

A planned MDE above 15 percentage points fails admission for the primary diagnostic. Degenerate resamples with no early/late overlap indicate insufficient information, not zero uncertainty. [INFER]

### Evaluation and trace audit

There is a concrete rubric issue to resolve first. The inspected script’s `JUDGE` prompt requires a complete, rigorous proof, whereas its `OPCJ` prompt accepts some slips and omissions under an “at least 5 of 7” criterion. Those prompts cannot be assumed to measure the same binary target. [OBS:~/SJ/POSTECH/nlp/host/proof/opc_sel.py]

Claude should therefore:

- Freeze strict proof validity as the target and verify whether each calibration label matches that target.
- Audit a probability sample of fresh outputs, supplemented by disagreement cases, using blinded independent expert adjudication where available. Preserve inclusion probabilities; disagreement-only review cannot estimate population grading bias.
- If independent adjudication is unavailable, label the primary result **grader-recorded validity**, propagate plausible grading-error sensitivity, and leave true-validity conclusions unresolved. Claude’s own assessment is not independent ground truth. [INFER]

Retain complete prompts and outputs, token IDs, thinking/final-channel boundaries, available token log probabilities, finish reasons, truncation flags, request IDs, seeds, checkpoint/version information, retries, errors and execution logs. The existing judge function saves a shortened response tail and records zero tokens on caught request failures, so that function alone does not establish complete trace retention or incurred-cost accounting. [OBS:~/SJ/POSTECH/nlp/host/proof/opc_sel.py]

### Economic and secondary readouts

Report measured single-attempt baselines at both caps, alongside the already-specified continue and restart comparators. Replay restart using a label-independent attempt order, stopping at the first completed submission among at most three 16,000-token attempts; charge all preceding failed attempts. These are existing diagnostic comparators, not proposed solutions. [OBS:prev/synthesis.md] [INFER]

For every comparator, report submitted-proof accuracy, total tokens, active-parameter-weighted tokens and

\[
U=100\,\mathrm{accuracy}-0.5\,\mathrm{ktok}.
\]

Separate policy deployment cost from the full experimental collection and offline-grading bill, while recording both completely. Retain paired problem-clustered uncertainty and distinguish simulated replay cost from physically measured execution cost. [INFER]

Also report:

- Valid completions per charged token at each **total-token** cap; this is not a thinking-only intervention.
- Recorded mixedness, using \(S_i(8-S_i)/56\), where \(S_i\) is the number of accepted attempts. Do not treat this as true mixedness without addressing grader errors.
- The proof-length-adjusted late-validity association as descriptive only. Submitted length is a realized variable and is not interchangeable with the number of necessary inference steps. [INFER]

### Known-answer sanity checks

Before substantive generation, Claude should test the analysis on synthetic fixtures with:

1. Completion time independent of validity: the population late-minus-early contrast is exactly zero.
2. A planted early/late validity difference: the estimator recovers the explicitly weighted target.
3. Identical true validity but differential grader errors: recorded contrasts change while true contrasts do not.
4. Truncated, empty, refused and retried submissions: denominators and incurred costs remain correct.
5. Prefix reconstruction: the shorter-cap output exactly matches the retained prefix, without an added instruction or re-encoded continuation. [INFER]

These checks validate the instrument; they are not observations about proof-generation mechanisms.

### GPU-hours and stopping

Reserve **at most 16 GPU-hours total**, including the instrument run and any local offline grading. This is a proposed allocation limit, not a measured runtime estimate. Throughput and grading cost remain unknown; the cheapest check is the 10-row instrument run. [SPEC]

Before admitting the main screen, Claude must project aggregate GPU-hours from measured throughput and reject any sample size that exceeds the cap or fails the power gate. If both constraints cannot be satisfied, record **infeasible as designed**, rather than launching an underpowered mechanistic test. [INFER]

### Outcomes, ledger implications and next stage

| Outcome | Consequence |
|---|---|
| Instrument, rubric, cost or power gate fails | Remain at S1 and repair the specific failure. No scientific claim changes. |
| Corrected contrast is materially negative with adequate precision | Record a pilot observation; return to S2 to distinguish competing explanations before confirmation. Pure censoring is challenged on the sampled scope. |
| Confidence interval lies within ±8 percentage points and MDE is at most 15 points | The registered late-validity deficit is contradicted on the tested scope; yield waste and route effects remain unresolved. |
| Interval is too wide | Record **imprecise**, not falsified. |
| Label/cost correction removes the apparent effect | Prioritize evaluation repair; do not attribute a generation mechanism. |

These are prospective interpretations. Pilot results do not promote or refute ledger claims without the required confirmation and audit. [INFER]

## Why the top proposal beats the others

One trajectory collection supplies a directly discriminating censoring contrast, measured cap baselines and full failure traces. Prefix-forking currently cannot separate route effects from remaining exposure and informative stopping; proof-length matching cannot independently identify thinking-related degradation. The coupled-cap diagnostic therefore offers the clearest available information gain per GPU-hour, conditional on passing its grading, power and execution gates. [INFER]