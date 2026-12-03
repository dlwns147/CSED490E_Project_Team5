# Stage S3: competing hypotheses for the Euler second-attempt gap (iteration 33, main thread, Part A)

## Summary
The question is why Euler shows priced hindsight headroom while no measured way of buying a second attempt converts it into utility. E-0035 measured that headroom at 2.9–14.3 utility units across families. E-0049's recorded value on Euler is H = 3.81 U, against U = 100·acc − 0.5·ktok. The second, narrower question is why a hint-conditioned second attempt (Progressive-Hint Prompting, PHP) records more accuracy than fresh resampling. I propose six mechanistically distinct hypotheses. Two are deliberately "boring": a provenance or evaluation artefact, and a lack of statistical power. Every number below is a recorded, unaudited label from stored rows. Nothing has been tested by an audited experiment.

The most informative next measurement per GPU-hour costs 0 GPU. It is a cross-tabulation of the stored seed-5 PHP and single-attempt rows by the first attempt's submission status and by whether the final answer equals the first answer, reconstructed under matched provenance. It separates the preservation, termination-conversion and artefact hypotheses. The best GPU measurement is a fresh three-arm run with full logs: no hint, real hint, random-number hint. My confidence in any single hypothesis is low to moderate.

## Target and facts in hand
The focus claims:
- **C-0047** (late-arriving information): information that exists before buying attempt 2 poorly predicts whether attempt 2 pays.
- **C-0048** (grading and accounting distortion): hindsight selection picks misgraded or undercharged attempts.
- **C-0059** (failure recoverability): first attempts that end in a process failure are rescued more often than submitted wrong answers.
- **C-0085** (hinted versus fresh second attempts on Euler).

Recorded Euler numbers from the E-0049 report, 170 problems, gpt-oss-120b [OBS:experiment/results/report.json]:

| Arm | Accuracy | Mean tokens | Source |
|---|---|---|---|
| ONE (single attempt) | 51.5% | 10.50k | mean of 6 rotations |
| ASC-2 (two fresh attempts + selector) | 54.8% | 27.20k | 6 rotations |
| ALWAYS-SHORTER (two attempts, keep shorter) | 52.0% | 21.00k | 6 rotations |
| ONE, seed 5 | 51.8% | 9.99k | seed 5 only |
| PHP, seed 5 | 59.4% | 23.54k | seed 5 only |

- PHP − ONE on seed 5 is +7.6 points for +13.6k tokens, or about +0.8 U.
- ASC-2 − ONE is +3.3 points for +16.7k tokens, or about −5.0 U [INFER].
- The PHP and ASC-2 rows do not share provenance.
- E-0049's endpoints were withdrawn as infeasible because retry costs were not logged and outputs were cut to 300 characters. Its `pass: true` field is wrong and should read descriptive-only [OBS:experiment/exec_stdout.md].

Graveyard constraints:
- **G-0006** (adoption-only mixture). Any adoption-type mechanism must aim at its revive condition: "a two-component model (adoption + recomputation) predicts held-out PERT outcomes within 8 points."
- **G-0007** (provenance-gated PHP as a policy, imprecise at MDE ≈ 4.7 U). None of the hypotheses below re-proposes it as a method. They only explain it.

## Hypotheses

Notation used throughout:
- Y₁, Y₂: validated correctness of attempt 1 and of the final second-stage answer.
- p: per-problem success probability.
- K₂: tokens of the second stage, in thousands.
- σ: the first attempt's submission status (submitted versus no parsable final answer).

### H1 — Provenance/evaluation artefact ("boring")
**Mechanism.** The PHP arm and the comparison arms differ in seed, token budget, answer reader or retry handling. The apparent PHP-over-fresh gap (+7.6 versus +3.3 points) is produced by that mismatch, not by the hint.

**Unique prediction.** Rebuild ASC-2 and ONE from exactly the seed-5 first attempts that PHP conditioned on, using the same reader and budget. The PHP − ASC-2 accuracy difference then shrinks to within ±2 points, and seed 5's fresh second attempts by themselves look like PHP.

**Falsified by.** A matched reconstruction that keeps a PHP − ASC-2 difference of 4 points or more, with identical reader and budget verified in code.

**Evidence.** For: the provenance mismatch is documented, and retry calls were never logged [OBS:experiment/exec_stdout.md]. Against: none yet.

**Prior plausibility.** Medium. Mismatched provenance has inflated contrasts in this project before (E-0005, E-0006, E-0011).

**Opens.** If true, there is no hint-specific Euler gap, and the Euler question becomes purely C-0047 or C-0046 (the value of buying an attempt).

### H2 — Differential grading/accounting distortion (C-0048)
**Mechanism.** Two effects inflate the recorded contrasts:
- Recorded labels are wrong more often on discordant pairs (where exactly one attempt is recorded correct) than on concordant pairs.
- The arms with more calls leave out more tokens, for example retries.

By the exact identity ΔU_rec − ΔU_val = 100·E[e_π − e_b] + 0.5·E[m_π − m_b], both hindsight headroom and PHP's recorded advantage are overstated. Here e is the signed recorded-minus-validated correctness and m the omitted thousands of tokens [INFER].

**Unique prediction.** A blinded, contribution-weighted audit that samples both concordant and discordant rows finds a defect rate in discordant pairs at least 2× the concordant rate. The corrected H falls below 2 U.

**Falsified by.** Discordant defect rate ≤ concordant rate, with omitted tokens reconciled from logs. The rescue, preservation and termination hypotheses (H3–H5) would then be untouched.

**Evidence.** For: grader and gold defects carried large apparent signal on OR and MathConstruct [OBS:E-0005, E-0006, E-0004]. Against: no Euler-specific grader defect has been documented. Only 22 validated labels exist [OBS:experiment/results/report.json].

**Prior plausibility.** Low to medium. Euler answers are single integers and easier to grade, but undercharged retries are plausible.

**Opens.** Evaluation-corrected selection: the target becomes accounting, not a new selector.

### H3 — Selective preservation: the hint is a near-perfect "keep" selector on correct first answers
**Mechanism.** A fresh second attempt plus a selector with within-pair accuracy r loses some already-correct first answers: selection harm ≈ P(Y₁=1, Y₂=0)·(1−r). Conditioning on the first answer lets the model copy it when it re-derives it.

Model:

PHP acc ≈ p̄ + P(Y₁=0)·q_fix − P(Y₁=1)·q_break, with q_break ≈ 0.

Fresh ASC-2 instead pays harm at rate (1−r) on discordant pairs. The PHP-over-fresh gap is therefore about 100·P(disc, Y₁=1)·(1−r) [INFER].

**Unique prediction.** Among seed-5 problems with Y₁=1, P(final = first answer) ≥ 0.95 under PHP. Under ASC-2 on the same rows, P(selected = first | Y₁=1) is lower by roughly the measured (1−r)·P(Y₂=0 | Y₁=1). PHP's q_fix on Y₁=0 problems is no higher than the fresh rescue rate P(Y₂=1 | Y₁=0).

**Falsified by.** Either of the following:
- PHP's rescue rate on Y₁=0 problems exceeds the fresh rescue rate by at least 5 points. The gain then comes from fixing, not preserving.
- PHP changes correct first answers at a rate similar to fresh selection.

**Evidence.** For: one reviewer raised preservation as the untested alternative to an adoption explanation [OBS:prev/synthesis.md]. E-0013/14 found that the hint acts through adoption [OBS:E-0013, E-0014]. Against: none measured.

**Prior plausibility.** Medium to high. It is the simplest account consistent with "adoption, not better computation".

**Opens.** Correlated (anchored) acquisition models in which the second draw is coupled to the first. That changes the C-0046 bound, which assumes conditional independence.

### H4 — Termination/submission conversion (C-0059 for hinted attempts)
**Mechanism.** Many Euler first attempts end without a parsable answer: timeout, truncation or a code error. Any number in context (the hint) makes the second stage submit something, and fallback copying turns non-submissions into submissions.

The value is concentrated in the σ = no-submit cell. It does not depend on the hint being correct, because E-0014 found that a wrong hint helps through "any number" [OBS:E-0014].

**Unique prediction.** At least 60% of the seed-5 PHP − ONE accuracy difference comes from first attempts with σ = no submission. In a fresh run, a random-number hint reproduces at least half of the real-hint gain in that cell and roughly none in the σ = submitted cell.

**Falsified by.** Either of the following:
- The PHP − ONE difference falls mainly (≥ 60%) on σ = submitted first attempts.
- The random-number hint's gain in the no-submit cell has an upper bound below 25% of the real-hint gain.

**Evidence.** For: E-0013/14 found fallback copying and "any number" effects [OBS:E-0013, E-0014]. Against: E-0049 recorded negative population-weighted contributions in both cells for fresh pairs: −2.76 U for failures and −2.00 U for normal submissions [OBS:experiment/results/report.json]. Those numbers are contributions, not conditional means, and they were withdrawn.

**Graveyard.** This is the "recomputation-free" component of a two-component model. A test must state in advance a held-out prediction within 8 points to meet G-0006's revive condition.

**Prior plausibility.** Medium.

**Opens.** Theory of the submission process as a separate stochastic stage, distinct from correctness.

### H5 — Late-arriving information (C-0047)
**Mechanism.** Whether attempt 2 pays is decided by information that only appears late in attempt 1 or in attempt 2: tool outputs, self-consistency of printed values, the finish path. Pre-purchase features F₁ are nearly uninformative.

For nested checkpoints s ≤ t, A_s ≤ A_t ≤ E[D₊], where A_t = E[(E[D|F_t])₊] [INFER].

**Unique prediction.** On fresh pairs with checkpoint logs, the oracle partition value computed on prefix information rises steeply only at the end. A gate that uses the first 25% of attempt-1 tokens reaches below 1 U. The terminal-information partition reaches above 2 U, with the prefix already paid charged at each checkpoint.

**Falsified by.** Either of the following:
- An F₁-measurable gate reaches ≥ 2 U over ONE.
- A_t is flat in t, meaning the information is early or absent.

**Distinguishing it from "more trace = better prediction".** The prediction is about where the jump happens in t (a late step change), not merely that A_t increases.

**Evidence.** For: E-0040 found pre-payment-type signals near 0.5 within pairs on Euler, while terminal signals ("finished normally" 0.66, "printed by own code" 0.62) are higher [OBS:E-0040]. DeepConf filters during generation [FACT:arXiv:2508.15260]. Against: none.

**Prior plausibility.** Medium.

**Opens.** Mid-generation stopping or branching policies, where the decision point moves inside the attempt.

### H6 — Underpowered contrasts ("boring": variance)
**Mechanism.** No real difference exists between PHP, fresh resampling and ONE beyond about 1 U. The observed +0.8 U and the PHP-over-fresh pattern are noise from one seed, n = 170.

**Unique prediction.** The paired, problem-clustered bootstrap s_D for the seed-5 PHP − ONE U contrast gives MDE = 2.80·s_D/√170 ≥ 4 U, with a CI covering both 0 and ±3 U. A second independent seed gives a PHP − ONE accuracy difference whose sign is not stable.

**Falsified by.** An endpoint-specific MDE below 2 U with a CI excluding 0, or replication on an independent seed (not a continuation) within 3 points.

**Evidence.** For: G-0007 found MDE ≈ 4.7 U at n = 170 for the related P-PHP policy [OBS:knowledge/graveyard.jsonl G-0007]. Against: the +7.6-point accuracy difference is large for n = 170. Its significance is unknown.

**Prior plausibility.** High for the U contrast; medium for the accuracy contrast.

**Opens.** Pooling across families or a larger Euler-like population, which would meet G-0007's revive condition.

## Discrimination table

Candidate measurements:
- **M1** (0 GPU): stored seed-5 cross-tab of PHP − ONE by σ, by final = first, and by Y₁.
- **M2** (0 GPU): matched-provenance reconstruction of ONE and ASC-2 from the same seed-5 first attempts, with a code check of reader and budget.
- **M3** (0 GPU, needs human/Codex review): blinded, contribution-weighted label audit of concordant and discordant rows.
- **M4** (GPU): fresh Euler run with full logs and three arms (no hint, real hint, random-number hint).
- **M5** (GPU): fresh pairs with checkpoint logs to compute A_t.
- **M6** (0 GPU): endpoint-specific s_D and MDE for every contrast.

| Hypothesis | M1 cross-tab | M2 matched reconstruction | M3 audit | M4 three-arm fresh | M5 checkpoints | M6 MDE |
|---|---|---|---|---|---|---|
| H1 artefact | No cell pattern needed; gap may vanish | PHP−ASC-2 within ±2 pts | — | Real hint ≈ fresh | — | — |
| H2 accounting | Uninformative | Partly | Discordant defects ≥ 2× concordant; H < 2 U after correction | Logged retries change costs | — | — |
| H3 preservation | final=first ≥ 0.95 given Y₁=1; fix rate ≤ fresh | Gap ≈ ASC-2 selection harm | — | Random hint gives no gain on Y₁=1 | — | — |
| H4 termination | ≥ 60% of gain in σ = no-submit | — | — | Random hint reproduces ≥ 50% of the no-submit gain | — | — |
| H5 late info | Uninformative | — | — | — | Step rise of A_t near the end | — |
| H6 power | Cell CIs wide | — | — | Sign unstable across independent seeds | — | MDE ≥ 4 U |

**Highest discriminative power per GPU-hour: M1, run together with M2 and M6 on the same stored rows.** At 0 GPU it separates three of the six hypotheses:
- preservation (H3) predicts the gain sits in Y₁=1 with final = first;
- termination (H4) predicts the gain sits in σ = no-submit;
- artefact (H1) predicts the gap collapses under matched provenance.

M6 tells us at once whether any cell contrast is decidable or only imprecise.

M1 has a limit. With 300-character output prefixes, σ may be censored. T04 owns that censoring question, so check its ledger before trusting σ. If more than 10% of σ labels are ambiguous, M1 is infeasible, not falsified.

Among GPU measurements, M4 is the most discriminating, because the random-number-hint arm alone separates H3 from H4. Its GPU-hour cost is unknown; the cheapest way to estimate it is the per-attempt seconds in the existing jobs.jsonl rows. It must log retries and full outputs, which also serves H2.

## Parking lot
- The A2 question (C-0086, difficulty-dependent sign of shorter-is-right) belongs with T03 and T01, not here.
- E-0049's `report.json` should be relabelled descriptive-only. That is an executor fix, not a hypothesis.

## Knowledge updates

```claims-jsonl
{"op":"add","id":"C-0088","kind":"hypothesis","title":"Selective preservation explains hinted second attempts on Euler","statement":"On the 170 Euler problems with gpt-oss-120b in the no-check setting, a second attempt conditioned on the first answer gains over fresh resampling mainly because it keeps correct first answers almost always, avoiding the selection harm that a fresh-pair selector with imperfect within-pair accuracy incurs, rather than because it fixes wrong first answers more often.","status":"hypothesized","evidence":[{"type":"log","ref":"experiment/results/report.json"},{"type":"experiment","ref":"E-0014"}],"parents":["C-0085"],"predictions":["Among seed-5 problems whose first attempt is correct, the hinted final answer equals the first answer in at least 95% of cases, and the hinted rescue rate on wrong first attempts is no higher than the fresh second-attempt rescue rate on the same problems."],"falsified_by":"The hinted rescue rate on wrong first attempts exceeds the fresh rescue rate by at least 5 percentage points, or hinted second attempts change correct first answers at a rate similar to fresh-pair selection.","source":"claude"}
{"op":"add","id":"C-0089","kind":"hypothesis","title":"Hints convert non-submitting first attempts into submissions","statement":"On the 170 Euler problems with gpt-oss-120b in the no-check setting, most of the hinted-second-attempt accuracy gain over a single attempt comes from first attempts that ended without a parsable final answer, and the gain there does not depend on the hint being correct.","status":"hypothesized","evidence":[{"type":"experiment","ref":"E-0013"},{"type":"experiment","ref":"E-0014"}],"parents":["C-0085","C-0059"],"predictions":["At least 60% of the seed-5 hinted-minus-single-attempt accuracy difference falls on first attempts without a parsable final answer; in a fresh run a random-number hint reproduces at least half of the real-hint gain in that cell."],"falsified_by":"At least 60% of the difference falls on first attempts that submitted an answer, or the random-number-hint gain in the non-submitting cell has an upper bound below 25% of the real-hint gain; any test must state in advance a held-out prediction within 8 points to address graveyard G-0006.","source":"claude"}
{"op":"add","id":"C-0090","kind":"hypothesis","title":"Euler hinted-versus-fresh gap is a provenance artefact","statement":"The recorded Euler difference between hinted second attempts (59.4% accuracy, seed 5) and fresh two-attempt resampling (54.8%, six rotations) is produced by mismatched seed, budget, reader or retry handling rather than by the hint.","status":"hypothesized","evidence":[{"type":"log","ref":"experiment/results/report.json"}],"parents":["C-0085","C-0048"],"predictions":["Rebuilding single-attempt and two-attempt resampling arms from the same seed-5 first attempts with the same reader and budget shrinks the hinted-minus-resampling accuracy difference to within 2 percentage points."],"falsified_by":"A matched reconstruction with reader and budget verified identical in code keeps a hinted-minus-resampling accuracy difference of at least 4 percentage points.","source":"claude"}
{"op":"add","id":"C-0091","kind":"hypothesis","title":"Late information appears as a step at the end of the attempt","statement":"For fresh Euler attempt pairs in the no-check setting, the oracle partition value of buying a second attempt, computed on information available at checkpoint t of the first attempt with the paid prefix charged, stays below 1 utility unit through the first quarter of the first attempt's tokens and exceeds 2 utility units only with terminal information.","status":"hypothesized","evidence":[{"type":"experiment","ref":"E-0040"}],"parents":["C-0047"],"predictions":["Partition values computed at prefix fractions 0.25, 0.5, 0.75 and 1.0 of the first attempt rise mainly between 0.75 and 1.0."],"falsified_by":"A gate using only information available before the second attempt is bought reaches at least 2 utility units over a single attempt, or the partition value is flat across checkpoints.","source":"claude"}
```

~~~brief
**What we did.** We turned the open Euler questions into six competing explanations, each with a prediction that only it makes. The central question is why buying a second attempt never beats a single attempt on the utility score (100 × accuracy minus 0.5 × thousands of tokens), even though hindsight says there is room (about 3.8 utility units on Euler, recorded labels). A narrower question is why a hint-conditioned second attempt recorded 59.4% accuracy, against 51.8% for one attempt (same seed) and 54.8% for fresh two-attempt resampling (six other rotations).

**The six explanations.**
1. A comparison artefact: different seeds, budgets or answer readers.
2. Grading and cost errors that are concentrated in the pairs that matter.
3. Preservation: the hint mainly protects already-correct answers that a fresh selector sometimes throws away.
4. Submission conversion: the hint makes the model submit some number when its first attempt never produced one.
5. Late information: the signal that a second attempt will pay only appears near the end of the first attempt.
6. Plain noise at 170 problems.

**How strong is the support.** Reasoning only, on unaudited stored rows. The stored Euler diagnostic, E-0049, was withdrawn as infeasible.

**Next.** A zero-GPU breakdown of the stored seed-5 hint and single-attempt rows separates explanations 1, 3 and 4. It splits the rows by whether the first attempt submitted an answer and whether the final answer kept the first one, rebuilds the comparison arms from the same seed, and computes a power estimate for each comparison. If the result survives, the best GPU run is a fresh, fully logged three-arm run: no hint, real hint, random-number hint. We don't know its GPU-hour cost yet; the cheapest way to find out is the per-attempt timing already in the job logs.
~~~