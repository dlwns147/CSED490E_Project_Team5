I merged the two candidates and their cross-reviews, retaining the disagreement between testing accuracy and testing answer matching. The immediate executable proposal is a zero-GPU admission diagnostic for Claude; neither candidate establishes that fresh generation is ready to launch. The mathematical restrictions are useful, but their numerical power advantages remain planning assumptions rather than measured findings. [OBS:candidates/A.md] [OBS:candidates/B.md] [OBS:reviews/review_of_A.md] [OBS:reviews/review_of_B.md]

## 1. Convergent

### The shared question and experimental contrast

Both candidates address **C-0085 (how hinted second attempts differ from fresh attempts on Euler)**, **C-0088 (execution differences explain the historical accuracy contrast)**, and **C-0048 (grading and omitted costs inflate apparent headroom)**. Both propose comparing newly generated hinted and fresh second attempts under matched execution conditions, with common offline evaluation. [OBS:candidates/A.md] [OBS:candidates/B.md]

This is Part A, inference-time answering, in the standard **no-check setting**: gold labels and judgments are used offline, never to choose answers during generation. The comparison diagnoses hint conditioning; it is not a new answering method or a complete baseline evaluation. [OBS:candidates/A.md] [OBS:candidates/B.md]

Both candidates retain:

- Reset sessions, randomized branch order, and matched checkpoint, sampling, serving, and tool settings.
- A common submission-required reader, with absent submission scored incorrect and final-text scoring reported separately.
- Complete outputs, token identities, available log probabilities, finish reasons, truncation, tool failures, session lineage, and failed-call usage.
- Accuracy–tokens reporting, secondary utility \(U=100\,acc-0.5\,ktok\), and active parameters × tokens.
- Pilot outcomes without automatic hypothesis promotion or refutation. [OBS:candidates/A.md] [OBS:candidates/B.md]

A single hinted interaction must not be called complete Progressive-Hint Prompting (PHP). The verified paper describes repeated interactions that feed earlier answers back as hints. [*Progressive-Hint Prompting Improves Reasoning in Large Language Models*, arXiv:2304.09797](https://arxiv.org/abs/2304.09797). [FACT:arXiv:2304.09797]

### Historical evidence cannot supply missing prospective costs

**E-0049 (the stored Euler acquisition diagnostic)** withdrew its failure-partition and fully charged endpoints because retained outputs were censored and failed retries were not recorded. Its report still contains validity language inconsistent with that withdrawal. Historical summaries remain recorded-label, recorded-cost descriptions, not validated identification evidence. [OBS:experiment/exec_stdout.md] [OBS:experiment/audit_codex.md] [OBS:experiment/results/report.json]

The retained report gives these descriptive comparisons:

| Historical comparison | Accuracy | Recorded generated tokens | Runs |
|---|---:|---:|---|
| ONE, retaining one attempt | 51.47% | 10.50k per problem | Six seed rotations |
| ASC-2, the stored adaptive sampling baseline | 54.80% | 27.20k per problem | Six rotations |
| PHP | 59.41% | 23.54k per problem | One run, seed 73 |
| PHP’s seed-5 ONE comparator | 51.76% | 9.99k per problem | One first-attempt run |

These values do not establish a contemporary, fully charged advantage or the effect of one hinted round. [OBS:experiment/results/report.json] [OBS:reviews/review_of_B.md]

## 2. Divergent

### A — A quantitative cancellation model and answer-match diagnostic

Let the first attempt fall into **C**, submitted and correct; **W**, submitted and wrong; or **N**, no parsable submission. Let \(p_i\) be fresh submission-required correctness on problem \(i\), and \(s_i\) the probability that an incorrect fresh attempt nevertheless submits. Let \(F\) denote a fresh branch and \(H\) a hinted branch. [OBS:candidates/A.md]

For submitted first attempts, A’s two-component benchmark assumes that \(H\) returns the first answer with probability \(\alpha\), and otherwise draws from the fresh-answer law. Writing \(f_z=P(Y_F=1\mid z)\) and \(m_z^F=P(F\text{ matches first answer}\mid z)\),

\[
\Delta match_z=\alpha(1-m_z^F),\qquad
\Delta_C=\alpha(1-f_C),\qquad
\Delta_W=-\alpha f_W.
\]

For correct first answers, \(m_C^F=f_C\) only when normalization and gold validity make answer equality equivalent to correctness. [OBS:candidates/A.md] [INFER]

Under a common first-attempt and fresh-branch law, conditional independence, and zero hinted-minus-fresh contribution from N,

\[
\Delta a=\alpha E[p_i(1-p_i)(1-s_i)].
\]

The positive contribution from preserving correct first answers largely cancels the negative contribution from repeating wrong first answers. This is a possible explanation for a small accuracy contrast despite substantial answer matching. It is not an established property of Euler. [OBS:candidates/A.md] [OBS:reviews/review_of_A.md] [INFER]

A’s planning scenarios must remain visible:

| Quantity | Candidate A’s planning value | Interpretation |
|---|---:|---|
| Population hinted-minus-fresh accuracy | About 1.4–3.6 percentage points | Assumes \(\alpha=0.5\), \(E[p(1-p)]\in[0.06,0.15]\), and an aggregate non-submission substitution |
| Accuracy minimum detectable effect (MDE) | About 3.7–5.9 percentage points | 170 problems and four blocks under the stated independence approximation |
| Wrong-first-answer match contrast | 0.18–0.27 probability units | Assumes \(\alpha=0.3\) and fresh collision probability 0.1–0.4 |
| Match MDE | About 0.13–0.20 probability units | Assumes difference standard deviation 0.61 and independent-instance versus dependent-cluster scenarios |

These are speculative inputs and derived planning ranges, not new measurements. The aggregate non-submission rate cannot generally replace a difficulty-weighted expectation. Historical first attempts also need not share the current generation law—the very transport assumption questioned by C-0088. [OBS:candidates/A.md] [OBS:reviews/review_of_A.md] [SPEC]

A’s submitted-subset bound also survives, with its qualification. If \(S=C\cup W\),

\[
E[(Y_H-Y_1)\mathbf1_S]
=-(1-\alpha)E[p(1-p)(1-s)]\le0.
\]

Divide by \(P(S)\) for the conditional mean. A fresh resample obeys the same restriction with \(\alpha=0\), so this is **not hint-specific**. It also does not apply automatically to historical multi-round PHP with stopping and fallback. [OBS:candidates/A.md] [OBS:reviews/review_of_A.md] [OBS:reviews/review_of_B.md] [INFER]

These equations are retained to examine A’s proposal, not to revive **G-0006 (the retired hint-adoption mixture explanation)**. Its required evidence is prediction of held-out **PERT**, the historical perturbed-hint outcomes, within eight percentage points; the proposed panel does not supply those outcomes. [OBS:knowledge/graveyard.jsonl] [OBS:reviews/review_of_A.md]

### B — Fresh first attempts, complete branch costs, and an exact outcome decomposition

B generates a new first attempt before both branches. This permits contemporaneous comparisons among retaining the first attempt, purchasing the first attempt plus \(F\), and purchasing the first attempt plus \(H\), with every purchased stage charged. A’s stored-first-attempt variant can match \(H\) against \(F\), but cannot recover complete historical first-attempt costs. [OBS:candidates/B.md] [OBS:reviews/review_of_B.md]

B retains N by using the existing template’s literal `unknown` placeholder. The overall estimand therefore includes both answer-bearing hints and placeholder hints; report their strata separately. A’s zero-N-contribution population equation cannot be imposed on that complete-template contrast. [OBS:candidates/B.md] [OBS:reviews/review_of_A.md]

Let \(p=P(Y_1=1)\), \(r_T=P(Y_T=1\mid Y_1=0)\), and \(b_T=P(Y_T=0\mid Y_1=1)\). Then

\[
\Delta a=(1-p)(r_H-r_F)+p(b_F-b_H).
\]

This exact identity separates additional rescue from additional preservation. Nonzero components can cancel, so zero population accuracy difference does not imply unchanged conditional behavior or establish execution confounding. The decomposition describes outcomes rather than an internal copying mechanism. [OBS:candidates/B.md] [INFER]

For recorded-minus-valid correctness error \(e_T\) and omitted thousands of tokens \(m_T\),

\[
\Delta U_{\rm recorded}-\Delta U_{\rm valid}
=100E[e_H-e_F]+0.5E[m_H-m_F].
\]

Finding errors is insufficient: their **signed contribution** must remove the apparent margin. This fixed-procedure identity does not settle C-0048’s broader hindsight-selection claim, which additionally requires recomputing selections after corrections. [OBS:candidates/B.md] [OBS:reviews/review_of_A.md] [INFER]

B also contributes the stale-artifact fixture: a failed prerequisite must block downstream execution even when an old passing artifact exists. [OBS:candidates/B.md]

### A — Specification census and historical decomposition

A’s census of all 170 Euler specifications survives as a check of transcription, parameters, output requirements, and normalization. It does not independently validate mathematical gold answers. Its proposed five blinded statement mutations, with at least four detected, remain a useful instrument check. A estimates 4–6 CPU/labelling hours and zero GPU-hours. [OBS:candidates/A.md] [OBS:reviews/review_of_A.md] [SPEC]

The census may supply evidence relevant to **C-0094 (evaluation errors in Euler discordant pairs)**, owned by paused thread T03. It cannot resolve that claim without representative or appropriately weighted label validation. Equal defect rates also need not imply equal signed corrections. [OBS:knowledge/claims.jsonl] [OBS:reviews/review_of_A.md]

A’s historical PHP cross-tab survives only as descriptive context: report first-answer strata and final-answer matching if the fields exist, first reproducing the recorded baseline. Its estimate is under one CPU-hour and zero GPU-hours. Historical multi-round outcomes cannot test the single-round sign restriction or separate hinting from execution period. [OBS:candidates/A.md] [OBS:reviews/review_of_A.md]

## 3. Conflicts

The reviews prefer different candidates. The synthesis preserves that disagreement rather than choosing a scientific winner by argument. [OBS:reviews/review_of_A.md] [OBS:reviews/review_of_B.md]

| Conflict | Retained positions | Cheapest resolving action and cost |
|---|---|---|
| Which endpoint should lead? | A prioritizes wrong-first-answer matching; B preserves population accuracy. One review accepts matching as the better pilot target; the other permits it only as a secondary behavioral diagnostic. | Claude executes the zero-GPU admission calculation below for both endpoints. A estimates minutes of CPU time; the registration imposes a one-hour cap. This resolves precision scenarios, not equivalence of the scientific questions. |
| Is one accuracy block viable? | Review of B calls the design almost surely underpowered; review of A treats its missing calculation as an incomplete deliverable rather than a false conclusion. | Compute stored-seed discordance and endpoint-compatible MDE under explicit assumptions, at zero GPU cost. |
| Can historical first attempts support the panel? | A reduces generation cost by reusing them; B removes era and first-stage accounting confounds by generating them afresh. | Evaluate both sampling plans in admission calculations and retain separate scope statements. Fresh throughput must later be measured and charged. |
| Can answer matching establish adoption? | A supplies mixture predictions; the opposing review notes that matching changes neither establish copying nor contradict the registered accuracy null. | Retain matching as behavior, test quantitative restrictions only with suitable precision, and leave G-0006 closed. The proposed held-out calibration is not admitted. |
| Does a clean census resolve grading distortion? | A proposes refutation after zero defects; both reviews reject that scope. | Validate mathematical labels independently and calculate signed, contribution-weighted corrections. The specification census alone costs an estimated 4–6 CPU/labelling hours; complete gold-validation cost is unknown. |
| Will fresh generation fit the budget? | A gives speculative runtime ranges; B correctly declines to transfer them to a larger, fully fresh design. | Obtain a serving estimate, then charge an admitted initial tranche to the experiment cap. A’s stored-first-attempt estimates are 3.5–7 GPU-hours for four blocks or 5.5–11 for six; these do not price the fully fresh design. |

The one-block precision objection has a deterministic part and an empirical part. At 170 problems, the four-percentage-point target requires

\[
2.80s_D/\sqrt{170}\le0.04,\quad\text{hence }s_D\le0.186.
\]

For \(D\in\{-1,0,1\}\), \(\operatorname{Var}(D)=P(D\ne0)-E[D]^2\). At the zero-mean null, this corresponds to roughly 3.5% or fewer discordant problems, with the usual finite-sample variance adjustment. That relationship is arithmetic. The assertion that Euler will exceed that discordance is the reviewer’s plausibility judgment, not a measurement performed here. [OBS:reviews/review_of_B.md] [INFER]

### Retained prospective signatures

| Explanation | Prediction | Limit |
|---|---|---|
| C-0088, execution-only accuracy explanation | Matched population \(\Delta a=0\). | Allows changed wrong-answer matching and cancelling conditional effects. |
| A’s stronger no-distribution-change null | Accuracy, answer matching, and submission contrasts are zero. | Stronger than C-0088; do not substitute it for the registered claim. |
| A’s blind-adoption benchmark | Positive matching, \(\Delta_C=\alpha(1-f_C)\), and \(\Delta_W=-\alpha f_W\). | Requires the specified mixture and common-law assumptions. |
| Selective preservation | Adoption parameters differ between C and W. | Arbitrarily small differences need not exceed an eight-point calibration threshold. |
| Rescue by exclusion | Wrong-first-answer matching decreases while wrong-stratum accuracy increases. | Negative mixture probabilities are invalid; a generative exclusion model needs a separate definition. |
| Termination beyond the mixture | Submission exceeds \(\alpha+(1-\alpha)\sigma_F\). | Extra submissions do not necessarily improve correctness. |
| Evaluation/accounting distortion | Validated labels and complete costs change the signed contrast. | Correcting labels can change W membership and its matching statistic. |

These are retained restrictions and alternative signatures, not newly supported mechanisms. [OBS:candidates/A.md] [OBS:candidates/B.md] [OBS:reviews/review_of_A.md] [INFER]

## 4. Dropped

| Removed item | Review reason |
|---|---|
| Answer matching presented as a direct falsifier of C-0088 | Fatal estimand mismatch: C-0088 concerns population accuracy. |
| “Gold-free” or grading-invariant wrong-stratum matching | Fatal dependency error: corrected labels change stratum membership. |
| Zero specification/normalization defects refute C-0048 | Fatal validation gap: mathematical gold correctness and signed accounting remain unresolved. |
| Automatic G-0006 revival from this panel | Graveyard endpoint substitution: PERT outcomes are absent. |
| Selective preservation necessarily causes error above eight percentage points | Unsupported separation claim; alternatives can be arbitrarily close. |
| Negative \(\alpha\) used as a mixture probability | Invalid simulation model; omit that fixture until a valid exclusion law is specified. |
| Applying the single-round bound to historical multi-round PHP | The stopping and fallback procedure differs. Retain the cross-tab only descriptively. |
| Claim identifier C-0103 for adoption | Identifier collision with the existing unseen-family efficiency-training hypothesis. No replacement claim is added. |
| Fully charged superiority from stored ONE costs | Historical failed-retry costs are unavailable. |
| Launching the one-block accuracy design without its admission calculation | Review of B’s fatal operational objection remains unresolved. |
| Automatic pilot promotion or refutation | Pilot outputs do not change scientific claim status. |

These are removals of unsupported conclusions or execution claims, not experimental falsifications. [OBS:reviews/review_of_A.md] [OBS:reviews/review_of_B.md]

## 5. Ranked shortlist

1. **Zero-GPU admission diagnostic, registered below.** It turns A’s concrete Step 0 into a bounded executable task and tests whether either proposed endpoint has defensible precision under the declared planning assumptions. [OBS:check_feedback.md] [INFER]
2. **Fresh matched hinted-versus-fresh panel, conditional on admission.** It directly manipulates hint conditioning and should retain B’s fresh first attempts, N-stratum coverage, and complete accounting; its endpoint priority and runtime remain unresolved. [OBS:candidates/A.md] [OBS:candidates/B.md]
3. **Specification and normalization census, retained as evaluation preparation.** It can discover defects without generation, but must not be presented as full gold validation or a population mechanism test. [OBS:candidates/A.md] [OBS:reviews/review_of_A.md]

The historical cross-tab remains an optional descriptive adjunct, not another queued mechanism experiment. The admission diagnostic ranks first because it can reject an unsuitable design before consuming GPU time; the fresh panel remains the scientifically informative measurement. Information per GPU-hour for that panel has not yet been measured. [INFER]

### Preregistration

~~~prereg
# Preregistration — Euler endpoint admission diagnostic

- Type: diagnostic
- Tier: pilot
- Runnable: true
- Executor: Claude; Codex performs read-only review.
- Target claims: C-0085 (hinted versus fresh Euler behavior), C-0088 (execution-confounded accuracy), and C-0048 (evaluation and accounting distortion).
- Question: Do the retained stored-seed planning scenarios support the proposed answer-match or accuracy precision targets?
- Execution scope: CPU-only input validation, reader replay, simulation, and precision calculation; no model generation.
- Scientific scope: This diagnostic distinguishes adequate versus inadequate planning precision under explicit assumptions; it does not test the truth of the three scientific claims.

## Hypotheses under test & predictions

| Planning hypothesis | Predicted outcome if adequate | Predicted outcome if inadequate |
|---|---|---|
| A's answer-match design can detect its smallest proposed effect. | At least one m in {4,6} has problem-clustered MDE no greater than 0.18 under the fully dependent repetition scenario. | Neither m satisfies the threshold, or the denominator/instrument is unavailable. |
| B's one-block accuracy design can detect its provisional four-point target. | The endpoint-compatible MDE is no greater than 0.04. | The MDE exceeds 0.04. |
| The reader and accounting instrument implements its specified estimands. | Every deterministic fixture matches its expected result, including refusal after failed prerequisites. | Any fixture differs or stale passing artifacts permit execution. |

These predictions concern admission, not hypothesis support. The matching effect of 0.18 and accuracy effect of 0.04 remain provisional planning targets, not measured expected effects. [OBS:candidates/A.md] [OBS:candidates/B.md]

```predictions
scope: admission_only
claim_status_changes: false
items:
  - claim: C-0085
    metric: minimum_match_mde_fully_dependent
    direction: "<="
    threshold: 0.18
    unit: probability
    interpretation: "A qualifying value supports precision planning for an answer-match diagnostic only."
  - claim: C-0088
    metric: one_block_accuracy_mde
    direction: "<="
    threshold: 0.04
    unit: accuracy_fraction
    interpretation: "A qualifying value supports precision planning under the declared null scenario, not the truth of execution confounding."
  - claim: C-0048
    metric: deterministic_fixture_failures
    direction: "=="
    threshold: 0
    unit: count
    interpretation: "Passing fixtures validates implementation behavior, not mathematical gold labels or historical full costs."
```

## Design

- Manipulated variables: proposed block count and dependence of repetitions in planning simulations.
- Controlled variables: problem manifest, reader, normalization, problem weights, bootstrap unit, simulation parameters, and random seeds.
- Strongest simple baseline: no-hint fresh resampling for endpoint planning; the stored ONE baseline is reproduced only for descriptive reader consistency.
- Model/data: stored gpt-oss-120b S0 attempts for the 170 Euler problems and seeds 1–6 identified by `experiment/results/manifest.json`.
- Inputs: consume exactly the twelve seed files and hashes in that manifest, using its population list. Reject missing files, changed hashes, duplicates, absent required fields, or mismatched populations; do not silently select a subset.
- First-attempt blocks: use seed order [5,1,2,3] for m=4 and [5,1,2,3,4,6] for m=6, preserving A's proposed four-block set and its all-six extension.
- Simulation seeds: 1, 2, and 3. These are Monte Carlo reproducibility seeds, not independent model replications.
- Implementation: Claude creates `results/admission_diagnostic.py` within the newly assigned experiment directory. The script does not yet exist; no implementation or execution is claimed by this synthesis.

### Reader and evidence preparation

Freeze the common submission-required reader, normalization, gold-file contents, dependency hashes, and run identifier before endpoint calculation. Retain original-reader scores separately for reproduction of the archived ONE summary. Correctness computed from stored gold remains recorded correctness, not independently validated mathematical truth.

Read submission from retained explicit fields. Do not infer successful execution from truncated tool-output prefixes. If a necessary submission or answer field is unavailable, mark its endpoint infeasible.

Report the retained inventory of finish reasons, truncation, token fields, outputs, log probabilities, and lineage. Missing historical retry usage remains unavailable; it must not be filled with zero. [OBS:experiment/exec_stdout.md]

### Step 0: restored admission calculation

1. With k_i the number of submission-required correct attempts among six stored seeds, compute

   q_hat = mean_i[k_i(6-k_i)/30].

   This estimates E[p_i(1-p_i)] under conditionally independent, identically distributed seeds. Report that assumption explicitly; the filename alone does not establish independent lineage.

2. Compute C/W/N membership, the number and distribution of W observations across problems, and the corresponding first-answer collision frequencies. Report the actual stored-seed calculation rather than substituting the candidate's approximate stratum proportions.

3. For the accuracy planning comparator, report the empirical stored-seed discordance and the conditional-independent no-effect approximation based on 2*q_hat. Evaluate one, four, and six blocks. The one-block admission threshold is MDE <= 0.04.

4. For answer matching, use the empirical per-problem distribution of normalized submitted answers, with non-submission represented as a distinct outcome. Under the strong no-effect planning null, draw H and F from the same empirical distribution.

5. Evaluate two explicitly separate repetition scenarios:
   - Independent repetitions: draw separate H/F pairs for each block.
   - Fully dependent repetitions: draw one H/F outcome pair per problem and reuse that pair across the proposed blocks.

   The latter is a repetition-dependence sensitivity analysis, not a bound over every possible future generation distribution.

6. For each m, define A_i as the block-averaged W-weighted H-minus-F match difference and B_i as the block-averaged W indicator. Estimate the conditional contrast as sum(A_i)/sum(B_i). Resample whole problems with all their blocks, retaining numerator and denominator together. Empty denominators are undefined and cannot pass admission.

7. Compute MDE as 2.80 times the problem-clustered bootstrap standard error, equivalent to 2.80*s_D/sqrt(n) for a problem-level mean. Use 2,000 paired problem-bootstrap draws. Generate 500 null panels for each simulation seed; preserve the per-seed results.

8. Select the smallest m in {4,6} whose fully dependent-scenario match MDE is <= 0.18. If neither qualifies, record "matching precision fails the retained planning gate." Do not generate attempts or silently change the threshold.

9. Report both candidate designs separately. A historical-first-attempt calculation does not validate a fresh-first-attempt population, and a strong answer-law null does not exhaust C-0088's weaker zero-mean accuracy null. The report must name these remaining transport limitations.

The CPU calculation executes regardless of whether either candidate passes. Failure of a planning gate is an informative completed diagnostic, not permission to relax the gate. [OBS:candidates/A.md] [OBS:check_feedback.md] [INFER]

## Known-answer / sanity tests

- Submitted-correct, unsubmitted-correct, submitted-wrong, and empty outputs: only the unsubmitted-correct fixture changes between submission-required and final-text scoring.
- Planted preservation, rescue, and cancellation tables: recover the exact rescue-minus-breakage identity, including zero aggregate change with nonzero components.
- Valid two-component synthetic panels with alpha=0 and alpha=0.4: use valid probabilities, retain the exact planted targets, and apply the same estimator and clustering code.
- Across the 500 synthetic panels per seed, require at least 93% coverage by nominal 95% intervals and at most 6% rejection under the zero-effect null. Report failures as instrument/calibration failures; do not tune until a seed passes.
- Do not implement A's negative-alpha fixture as a mixture probability.
- Correct-first-answer identity: normalized answer equality and correctness must coincide on the synthetic unique-answer fixture. On recorded rows, disagreement is an evaluation flag requiring explanation, not an automatic gold correction.
- Failed-call accounting: a planted consumed failed call increases charged tokens and reduces U while leaving correctness unchanged.
- Execution guard: deliberately fail a prerequisite while stale passing artifacts exist; dependent calculation must refuse to run.
- Missing fields and empty strata: return unavailable or undefined, never a fabricated zero.

## Metrics

Primary:
- Problem-clustered matching MDE for m=4 and m=6 under both dependence scenarios.
- One-block population-accuracy MDE against the 0.04 target.
- Deterministic and simulation-fixture outcomes.

Secondary:
- q_hat, W coverage by problem, collision frequencies, and sensitivity to the common reader.
- Descriptive stored ONE accuracy, recorded tokens, and U=100*accuracy-0.5*recorded_ktok, with the historical missing-cost limitation attached.
- The archived baseline accuracy–tokens points, clearly identified as archival rather than newly measured comparisons.
- Actual CPU runtime and the number of completed simulation panels.
- Availability of active-parameter metadata for the cost proxy; report unavailable rather than infer a checkpoint's active size from its name.

No new full-cost frontier result is produced by this CPU diagnostic. [INFER]

## Decision rule (outcome → next action)

| Outcome | Interpretation | Claim status change | Next stage |
|---|---|---|---|
| Match gate passes; accuracy gate fails | Matching may be measurable under the planning assumptions, while the registered accuracy question remains inadequately resolved. | None | S1 to freeze the narrowly scoped fresh pilot and its resource estimate. |
| Accuracy gate passes | The retained one-block scenario clears its provisional precision target; transport and plausible-effect justification still need review. | None | S1 for the fresh contract. |
| Both fail | Neither retained design is admitted on the present assumptions. | None | S3 to sharpen predictions before another generation proposal. |
| Fixtures fail or required records are unavailable | The affected admission calculation is infeasible with the current instrument or data. | None | S1 for the specific repair. |
| Runtime cap prevents completion | Report incomplete precision evidence; no favorable partial result authorizes generation. | None | S1 for a bounded computational redesign. |

Passing this diagnostic does not itself authorize fresh generation or revive G-0006. A future pilot must freeze its endpoint, credible effect scenario, fresh first-attempt design, `unknown` handling, complete accounting, and runtime estimate. [INFER]

## Budget

- Max GPU-hours: 0.
- Max CPU-hours: 1 on one worker.
- Max wall-clock: 1 hour.
- Expected runtime: minutes according to candidate A; this remains an estimate, not a measurement.
- Model/API calls: none.
- Stop immediately on input-integrity or execution-guard failure.

## Execution provenance and outputs

Run every calculation through `python -m rloop job` or an equivalent wrapper retaining command, return code, elapsed time, and logs in `results/jobs.jsonl`. Bind prerequisites to the current run identifier and enforced hashes.

Retain `results/admission.json`, a readable report, the consumed manifest, simulation configuration and seeds, fixture evidence, and job records. Distinguish planning-gate failure from instrument failure. Do not modify E-0049's archived outputs or reuse its withdrawn validity assertions.

## Pseudocode

```text
validate frozen inputs and required fields
run deterministic fixtures and stale-artifact rejection test
reproduce archived ONE under its original reader
apply frozen submission-required reader
compute stored-seed planning quantities and W cluster structure
simulate independent and fully dependent repetition scenarios
bootstrap whole problems and calculate endpoint MDEs
apply fixed admission thresholds without generating model attempts
write scoped results, limitations, and execution evidence
```
~~~

```concept
flowchart LR
  S["Stored six-seed Euler panel"] --> R["Frozen reader"]
  R --> W["C / W / N and answer matches"]
  W --> P["Block count and dependence (changed)"]
  P --> B["Whole-problem bootstrap"]
  B --> M["Accuracy and match MDE"]
  F["Known-answer fixtures"] --> B
  M --> G["Fixed admission thresholds"]
  G --> D["Fresh design decision"]
```

## 6. Knowledge updates

No scientific claim is added, promoted, refuted, killed, or parked. C-0085 remains open; C-0088 and C-0048 remain hypothesized. G-0006 remains closed. The preregistration is submitted for the engine’s faithfulness check and queue admission; no execution or queue ticket is claimed here. [OBS:knowledge/claims.jsonl] [OBS:knowledge/graveyard.jsonl] [INFER]

Both cited papers were fetched in this session. PHP supplies the repeated-interaction definition. *Large Language Models Cannot Self-Correct Reasoning Yet* reports that intrinsic self-correction can fail or degrade reasoning performance, motivating measurement of breakage without establishing the Euler-specific model or planning values. [*Large Language Models Cannot Self-Correct Reasoning Yet*, arXiv:2310.01798](https://arxiv.org/abs/2310.01798). [FACT:arXiv:2310.01798]

```refs-jsonl
{"id":"arXiv:2304.09797","title":"Progressive-Hint Prompting Improves Reasoning in Large Language Models"}
{"id":"arXiv:2310.01798","title":"Large Language Models Cannot Self-Correct Reasoning Yet"}
```

Potential fresh-panel artifacts may inform T05’s inference-time frontier, T04’s provenance-censoring study, and the training threads’ termination analyses. The census may inform paused T03’s evaluation question. Those threads’ experiments and claims are not reassigned here. [OBS:candidates/A.md] [OBS:candidates/B.md]

**Parking lot.** A’s suggestion to buy another attempt only after non-submission remains a conditional method question for T05 and T02, the selector-versus-purchase thread. The retained benchmark equations do not establish that this policy captures PHP’s gain. [OBS:candidates/A.md] [INFER]

~~~brief
**What changed.** We separated a potentially detectable answer-matching effect from the harder accuracy question and registered a bounded CPU calculation to assess both.

**Question.** C-0085 (hinted versus fresh Euler attempts) asks how hints change outcomes; C-0088 (execution confounding) asks whether their historical accuracy difference disappears under matched conditions.

**Result.** Claude should calculate precision from the stored six-seed panel before fresh generation. The future comparison should retain fresh first attempts, missing-answer cases, and complete costs. C-0048 (grading and accounting distortion) remains unresolved.

**Why we think so.** The mathematical model predicts that preserving correct answers and repeating wrong answers can cancel. Its effect and precision ranges are planning assumptions, not experimental findings. The retained audit documents missing historical costs and incomplete traces.

**What would prove it wrong.** The proposed match design fails admission if its computed minimum detectable effect exceeds 0.18 probability units under the registered dependence scenario. Matching alone cannot disprove execution-confounded accuracy.

**Disagreements.** One review judged the one-block accuracy design almost surely underpowered. The reviews also disagree on whether answer matching should be primary or secondary.

**Next.** Run the zero-GPU admission diagnostic: expected minutes, capped at one CPU-hour. We do not know yet whether fresh generation has adequate precision or fits its budget. No scientific claim changes, and the retired adoption explanation stays closed.
~~~

The CPU registration addresses the concrete admission uncertainty without treating simulations as scientific confirmation. While execution proceeds after approval, S3 can sharpen the distinction between answer-law changes and accuracy changes without duplicating another thread’s work. S8 is not selected because the supplied run information contains no main-thread pending experiment or result inbox. [OBS:check_feedback.md] [OBS:STATE.yaml] [INFER]

```vote
next: S3
focus: [C-0085, C-0088, C-0048]
reason: "Sharpen quantitative predictions for hinted versus fresh Euler behavior while Claude executes the bounded admission diagnostic; answer matching must remain distinct from execution-confounded accuracy and evaluation distortion."
est_cost_gpu_h: 0
unresolved_fatal:
  - "Fresh generation still lacks endpoint-compatible precision evidence and a runtime estimate for the fully fresh design."
  - "Answer matching cannot falsify the registered population-accuracy prediction of C-0088."
  - "E-0049 retains contradictory validity records, and its withdrawn full-cost endpoints cannot support scientific conclusions."
kill: []
park: []
kill_direction: false
exploration_exception: false
calibration_passed: null
split: []
priority: normal
escalate: false
escalate_reason: ""
```