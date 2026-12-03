# Synthesis — Iteration 10, Stage S1 (diagnose), revised after the faithfulness check

**Summary.** Both candidates ask one question about the standard no-check setting: does information available **before** paying for a second attempt pick out the problems where that attempt pays? I merged them into one experiment, E-0046 (acquisition-information diagnostic). It uses candidate A's implementable payoff: a fixed selector that keeps the shorter attempt, charged with the full cost of the second attempt. To that I added candidate B's three-family coverage, held-out evaluation of the gate rule, paired ASC-2 comparator and evaluation-audit controls. The ladder design is my choice as synthesizer. The reviews disagreed on it: R1 preferred A's minimal design plus selected additions from B, and R2 recommended B's ladder with A's payoff.

E-0046 is **preparation-only** until a recorded Phase 0 produces the row manifest, cost reconciliation, a decision on setting eligibility, and endpoint-specific power. The estimated-difficulty rung is descriptive and cannot support or refute C-0046. I am confident about the accounting. I am not confident about power, because no endpoint variance has been computed yet.

Every issue in `check_feedback.md` is addressed below. Where a fix changes the earlier draft, the text says so.

---

## 1. Convergent (both candidates support; agreement is not evidence)

- **The target question.** C-0047 (useful information arrives only after the decision to buy attempt 2) is separated from its alternatives by comparing a hindsight ceiling with a ceiling restricted to first-attempt information. Both candidates frame the diagnostic around this contrast. [OBS:knowledge/claims.jsonl] [INFER]
- **Stored rows only, 0 GPU-hours, setting (iii).** Neither candidate needs a checker, a self-test, a judge or generation. Recorded labels score outcomes and are never used to make decisions. [INFER]
- **Ceilings are not methods.** A partition ceiling such as A_Z is an oracle quantity over cells. A positive value says opportunity exists, not that a deployable gate achieves it. Only a rule fitted on training folds and evaluated on held-out folds estimates achievable value (B's R3). A states the same distinction in words. [INFER]
- **Power must be computed before locking.** Both candidates say the numerical MDE is unknown. The cheapest check is a stored-row pass that computes the problem-clustered standard error. [INFER]
- **E-0040 evidence.** E-0040 is the audited stored trace-discrimination experiment. It found that the shorter attempt is the correct one in 66.1% of correctness-discordant MathConstruct pairs, with simultaneous interval [0.545, 0.770] (276 instances, 12 seeds). Discordant pairs are pairs where exactly one attempt is graded correct. Its separate descriptive comparison buys every second attempt and keeps the shorter one. Against ONE (keep the first attempt), that policy scores −3.50 U, interval [−7.17, +0.08]. That comparison weights all pairs, uses the first stored seed pair only, and charges tokens, so it is a different estimand from the 66% figure. [OBS:~/SJ/POSTECH/nlp/host/rloop/experiments/E-0040/results.md]

## 2. Divergent (one candidate only; survived review)

**From A:**
- **Implementable payoff.** For attempts a and b, Y is validated correctness and T is generated tokens. K_b is the full charged cost of attempt b in thousands of tokens. The fixed selector is S = 1[T_b < T_a]. Then R = S(Y_b − Y_a) is the accuracy change and D = 100R − 0.5K_b is the utility change against keeping a. Attempt b is charged even when the selector keeps a, and replacing a correct a with a wrong b counts as harm. Both reviews keep this payoff. [INFER]
- **Accounting identity.** max(0, E[D]) ≤ A_Z ≤ H_D, where A_Z = Σ_z P(z)(E[D|z])₊ and H_D = E[D₊]. [INFER]
- **Missing-cost rule.** The existing loader turns a missing token count into 0 (`poc/discord.py:101`, `int(z.get("out_tokens") or 0)`), which would make retries look free. Missing cost must instead make the full-panel endpoint unavailable. [OBS:~/SJ/POSTECH/nlp/poc/discord.py]
- **No-check eligibility comes from the generating protocol.** MathConstruct tool outputs are not stored, and a missing output does not prove that no self-testing happened. [OBS:E-0040/results.md] [INFER]
- **Blinded validity audit before interpretation.** The audit samples rescues, harms and concordant controls. Its sample size is fixed in the prereg below. [INFER]
- **Restricted scope.** A small H_D excludes useful opportunity only for this combination of selector, retry distribution and costs. R1 adds that it does not isolate terminal selection as the cause, since expensive retries or scarce rescues produce the same result. [INFER]

**From B:**
- **Coverage of three families:** Euler (170 problems, seeds 1–6), MathConstruct OWN-EF (276 instances, seeds 1–12) and OR (2,596 problems). The directive requires every applicable family. [OBS:process/directives.md]
- **Held-out rule (R3).** A sign rule is fitted on training folds and evaluated on held-out folds. This rung estimates achievable value.
- **Estimated-difficulty rung (R1).** p̂ is a leave-pair-out difficulty estimate, shrunk by empirical Bayes. It is **retained only as descriptive**; see Dropped and C-0057.
- **Trace reporting per cell:** finish reasons, truncation, the 3,000-character code cut, and token quantiles.
- **Frozen comparators.** ONE is primary and ASC-2 is a paired secondary comparator. PHP (Progressive-Hint Prompting) is used only where stored, on Euler. This is restored; see the prereg.
- **Evaluation audit for C-0048.** C-0048 says grading or cost defects inflate apparent opportunity. B's audit compares discordant and concordant pairs, plants grader errors, and counts by script the discordant pairs whose two attempts have the same normalised answer. The script count runs inside E-0046. The labelled audit is ranked second and needs R1's repairs: signed errors (recorded minus validated correctness) and inclusion weights.
- **Misgrading attenuation model:** r_obs = 0.5 + (1−2δ)(r* − 0.5). It holds only under a pure label-swap model with restricted noise, which R1 requires to be stated. [INFER]

## 3. Conflicts (not resolved by argument)

| Conflict | Positions | Cheapest resolving action | Cost |
|---|---|---|---|
| Minimal design vs ladder | R1 prefers A's single-partition design and says to add B's useful pieces "without carrying forward the full three-proposal package". R2 recommends B's ladder with A's payoff. | The Phase 0 power computation. Any family or rung that fails its power gate becomes descriptive, which shrinks the design to whatever can be decided. | < 1 CPU-h |
| G-0005 test | G-0005 is the buried model that adds a zero-success atom: zero-inflated beta-binomial (ZIBB) vs plain beta-binomial (BB). B proposes testing whether its revive_if condition ("≥ 12 seeds let the refit bootstrap separate ZIBB from BB") is now met. R1 says the condition is unmet because having 12 seeds is not separation. R2 accepts the proposal as a test of the condition, not a revival. | Run the registered refit bootstrap (`poc/theory_fit.py`, BOOT=refit) on MathConstruct's 12 seeds with B's known-answer simulation. Only a separating result meets revive_if. | ≤ 1 CPU-h |
| Diagnostic vs method PoC | The 12-02 directive asks for a method PoC. The S1 rules forbid proposing methods. R1 flags that this conflict is unacknowledged. | A PI or operator decision. E-0046 decides which method class (pre-payment gate or terminal selection) the PoC should belong to. | none |
| Status of E-0042 numbers | E-0042 was the attempted accounting run on visible and silent failures, recorded as infeasible as run. B uses its MDEs (1.62 U Euler, 1.97 U MathConstruct), audit counts and truncation counts for planning. Both reviews say they are descriptive context only. | Phase 0 recomputes the MDEs; E-0042 values are not used. | included |

## 4. Dropped

| Item | Reason from review |
|---|---|
| B's V = 100(1−Y₁)Y₂ − c₂ as an "achievable no-check gate" | **Fatal** in both reviews. V keeps the right attempt by using labels and drops the (2r−1) factor of C-0046, overstating gains by about 1/(2r−1) ≈ 3× at r = 0.66. Replaced by D. V may still be reported as an oracle-selection quantity with that label. |
| "Nested ceilings" and closing gating when G_p < 2 | **Fatal** (R1). Difficulty and first-attempt features are different information sets, so G_p does not upper-bound A_Z. A small difficulty-only value cannot exclude gates that use other information. |
| B's falsifier "P(Y₂=1 \| Y₁=0, p̂) ≈ p̂" and the inverted-U reading | **Fatal** (R1). Under the null model this conditional rate equals E[p(1−p)\|p̂]/E[1−p\|p̂], not p̂, so the proposed discrepancies can appear even when the model holds. R2 adds that the row does not discriminate. **Consequence of the check fix:** the difficulty rung no longer carries any support or refutation decision for C-0046, and it is renamed *estimated difficulty*. |
| E-0042 values as observations | Evidence-status problem (both reviews). E-0042 is infeasible as run. |
| Fixed "MDE > 1.5 U → descriptive" cutoff and "cover a synthetic 3 U" as the power test (earlier draft of this synthesis) | Checker finding. A single linear MDE does not establish power for nonlinear positive-part ceilings or for a decision above 2 U. Replaced by the planning-effect procedure for each endpoint in the prereg. |
| "2% missing-cost threshold" (earlier draft) | Checker finding. It left smaller amounts of missingness undefined. Restored A's rule. |

## 5. Ranked shortlist (experiments)

1. **E-0046, acquisition-information diagnostic.** It uses A's D payoff, B's families, a held-out rule and the ASC-2 comparator, with Phase 0 preparation gating Phase 1. It is the only design whose outcome chooses between a pre-payment gate and a terminal-selection method. Cost: 0 GPU-h, ≤ 4 CPU-h.
2. **Labelled discordant-vs-concordant audit (C-0048).** It uses signed errors, inclusion weights and planted errors, with labels produced by Claude. It corrects the inputs to item 1 and does not decide the method class. Cost: 0 GPU-h, plus labelling time for about 240 pairs.
3. **G-0005 separation test.** It is cheap, and it only determines whether revive_if is met. It changes C-0046's difficulty prior, not the decision about method class. Cost: ≤ 1 CPU-h.

## 6. Knowledge updates

```claims-jsonl
{"op":"add","id":"C-0057","kind":"question","statement":"On stored Euler (170 problems, seeds 1-6), MathConstruct OWN-EF (276 instances, seeds 1-12) and OR (2,596 problems) attempt pairs in the no-check setting, where S=1 if the second attempt has fewer generated tokens than the first, Y is validated correctness, K_b is the fully charged cost of the second attempt in thousands of tokens and D=100*S*(Y_b-Y_a)-0.5*K_b is the utility change of buying the second attempt and keeping the shorter one rather than keeping the first, how large are the hindsight ceiling H_D=E[max(D,0)], the first-attempt partition ceiling A_Z=sum_z P(z)*max(E[D|z],0) and the held-out value of a cross-fitted cell sign rule, relative to 2.0 utility units?","status":"open","evidence":[],"parents":["C-0046","C-0047","C-0048","C-0054"],"predictions":["Accounting identity: max(0,E[D]) <= A_Z <= H_D for every family; a violation in computed values indicates an implementation error.","If information arrives too late for this selector, the simultaneous lower bound of H_D exceeds 2.0 U while the upper bound of A_Z is below 2.0 U; if first-attempt cells carry identifiable opportunity, the lower bound of A_Z exceeds 2.0 U."],"falsified_by":"This is an open question, answered per family only where the Phase 0 power gate passes: intervals wholly above or below 2.0 U decide; intervals crossing 2.0 U are imprecise; missing costs, missing lineage, or failed no-check eligibility make the affected endpoint infeasible, not falsified. The estimated-difficulty ceiling is descriptive and cannot support or refute the C-0046 functional form.","source":"both"}
{"op":"update","id":"C-0047","status":"hypothesized","notes":"Proposed for testing by E-0046 (acquisition-information diagnostic, preparation-only until its Phase 0 record exists), using the implementable fixed-selector payoff D rather than the label-selected V in this claim's predictions; not yet run."}
{"op":"update","id":"C-0046","status":"hypothesized","notes":"Iteration-10 reviews showed that a leave-pair-out estimated-difficulty ceiling cannot test this model's functional form, because under the model P(Y2=1|Y1=0,p_hat)=E[p(1-p)|p_hat]/E[1-p|p_hat] differs from p_hat; a calibrated model-derived test is still needed and is not part of E-0046."}
{"op":"update","id":"C-0048","status":"hypothesized","notes":"E-0046 includes a script-only count of same-normalised-answer discordant pairs and a blinded validity audit of contributing pairs; a labelled audit with signed errors and inclusion weights is ranked second for a later iteration."}
```

No papers were located or cited in this iteration, so there are no `refs-jsonl`, `matrix-csv` or graveyard entries.

---

~~~brief
**What changed.** Nothing was measured. The next diagnostic is now specified with an achievable payoff, and it stays in preparation until its data, costs and statistical power are checked.
**Question.** In the standard setting with no answer checker, can information available after a first attempt predict when buying a second attempt pays? Utility is 100 × accuracy minus 0.5 per thousand tokens, with every stage charged.
**Result.** We propose E-0046 (acquisition-information diagnostic) on stored Euler, MathConstruct and OR rows, using zero GPU-hours. It buys a second attempt and keeps the shorter of the two, which needs no labels. It then compares three numbers: the gain if we knew in hindsight when to buy, the gain from the best decision within simple first-attempt cells, and the held-out gain of a fitted buying rule. A preparation step must first produce the row list, reconcile token costs, confirm no self-testing, and compute power.
**Why we think so.** This is reasoning only. The motivating fact comes from an audited experiment, E-0040 (stored trace discrimination). Among MathConstruct pairs where exactly one attempt was right, the shorter attempt was right 66% of the time. Yet always buying a second attempt lost 3.5 utility units against keeping the first, a separate all-pairs comparison.
**What would prove it wrong.** If the hindsight gain falls below 2 units, buying second attempts with this selector cannot pay on these panels.
**Disagreements.** The two reviews disagree on minimal versus broad design. They also disagree on whether testing a buried difficulty model is allowed.
**Next.** Preparation step, then the diagnostic if it passes: under 4 CPU-hours.
~~~

~~~prereg
# Preregistration — E-0046: acquisition-information diagnostic (fixed shorter-attempt selector, no-check setting)

> STATUS: PREPARATION-ONLY. Phase 1 (inference) must not run, and this file must not be locked as confirmatory, until the Phase 0 record (`results/E-0046/prep.json`, written through `python -m rloop job`) exists and every Phase 0 gate below is recorded. Phase 0 outputs are never reinterpreted as confirmation.

- Type: diagnostic
- Target claims: C-0057 (primary), C-0047, C-0048 (scoped); C-0046 descriptive context only
- Setting: (iii) no check. Recorded labels score outcomes only.
- Question: on stored attempt pairs, is the value of buying a second attempt, with the shorter attempt kept, identifiable from first-attempt information, relative to the 2.0 U useful-effect line?

## Definitions
For a problem i and an ordered pair of distinct stored seeds (a, b):
- Y_a, Y_b: validated correctness. This is recorded correctness corrected by any systematic defect found in the audit and applied across its whole affected scope.
- T_a, T_b: generated tokens.
- K_b: full charged cost of attempt b in thousands of tokens. It is the sum over every model call of attempt b of input plus output tokens. Phase 0 enumerates the exact stored field names per family and records them in prep.json. `out_tokens` is the known MathConstruct field. Tool-execution time is not charged.
- S = 1[T_b < T_a]; ties keep a. R = S(Y_b − Y_a). D = 100R − 0.5K_b.
- Partition Z (frozen): finish status of attempt a ("submitted" means the attempt ended normally by submitting an answer, versus anything else) × (T_a > 7,536). The 7,536-token boundary comes from an earlier recipe recorded in `docs/prereg/PREREG_DIFF.md`. Phase 0 records which population that boundary was tuned on and how much it overlaps these panels. If they overlap, Z results are labelled "exposed partition" and are not independent confirmation.
- Endpoints per family:
  - H_D = E[D₊] (hindsight ceiling).
  - A_Z = Σ_z P(z)(E[D|z])₊ (partition ceiling).
  - G_R3 = held-out value of the cross-fitted sign rule.
  - E[D] (always buy).
  - Accuracy and token coordinates (E[gR], E[gK_b]) for each rule g.
- Expectations average ordered pairs within a problem, then average problems. Bootstrap clusters are source problems: on MathConstruct, the source id is the prefix before `__`.

## Hypotheses under test & predictions
| Hypothesis | Predicted if true | Predicted if false |
|---|---|---|
| C-0047, scoped to this selector and Z | LCL(H_D) > 2 U and UCL(A_Z) < 2 U | LCL(A_Z) > 2 U, or UCL(H_D) < 2 U |
| Early-identifiable opportunity | E[D] ≤ 0 and LCL(A_Z) > 2 U; LCL(G_R3) > 0 | UCL(A_Z) < 2 U |
| This selector/cost combination cannot pay | UCL(H_D) < 2 U | LCL(H_D) > 2 U |
| C-0048, scoped | corrected and recorded H_D or A_Z fall on opposite sides of 2 U | same side |
| C-0046 | **No decision.** The estimated-difficulty ceiling is descriptive only. | — |

## Design
- Manipulated variable: the information available to the acquisition decision (none / Z / full hindsight). The estimated-difficulty rung is descriptive.
- Controlled: the selector S, the cost accounting, the populations, and the cluster bootstrap.
- Comparators (frozen before any row is read):
  - ONE (keep attempt a) is primary.
  - ASC-2 is a paired secondary comparator: the ASC-2 policy computed exactly as in audited E-0035 from the same stored attempts. The paired differences are G_R3 − ASC-2 and always-buy − ASC-2, Holm-corrected together with the ONE comparisons.
  - PHP: paired on Euler only, where it is stored (E-0001 / E-0026).
  - If ASC-2 cannot be reconstructed for a family, its comparison is infeasible for that family and is not replaced by a historical number. Historical baseline coordinates (for example OWN-EF-GJ 82.8% at 8.00 ktok vs ONE 79.1% at 5.30 ktok) appear only in a table labelled "context, not head-to-head".
- Data: as listed in C-0057. MathConstruct uses `tirsubf_OWN_mcong_medium_s{1..12}.jsonl` with the population definition of `poc/discord.py`, Euler uses the `poc/headroom.py` (E-0035) loader, and OR uses `poc/or_reader.py`. The loaders are reused, except that the zero-default on missing tokens is removed.
- Entry point: `python -m rloop job -- python poc/acq_info.py --phase {prep,infer} --family {euler,mcst,or} --out results/E-0046/`. jobs.jsonl records t, cmd, rc, secs and the log. All audit evidence is kept under results/E-0046/.
- Folds: fold(source) = int(sha256("E-0046|" + family + "|" + source_id).hexdigest(), 16) mod 5.
- Estimated-difficulty rung (descriptive):
  - p̂ for a pair (a, b) comes from the problem's other seeds (leave-pair-out).
  - Shrinkage uses a beta-binomial prior fitted by maximum likelihood on training folds, with method of moments as the fallback if the optimiser does not converge or the dispersion goes to the boundary. If both fail, the rung is reported as unavailable.
  - p̂ is binned into 5 fixed bins: [0, .2), …, [.8, 1].
- Empty or sparse cells: any Z cell (or p̂ bin) with fewer than 10 source clusters in a training fold is merged with its neighbour, in a fixed order (merge on the token split first, then on finish status). If a cell is still sparse after merging, it gets the rule "do not buy".
- Validity audit (A):
  - Sample per family: 10 source problems per stratum (rescue: S·(Y_b−Y_a) = +1; harm: −1; concordant control), selected by ascending sha256("E-0046-audit|" + family + "|" + source_id).
  - Within a selected source, the audited pair is the first ordered seed pair (a < b) in that stratum.
  - Claude labels each pair blind to the recorded grade, checking the specification, the submitted answer, the grader and the charged stages. Codex reviews the labels only.
  - The script-only count of same-normalised-answer discordant pairs (B) runs in the same job.
- Phase 0 gates (all recorded in prep.json):
  1. Manifest: a per-family list of (problem, seed, file, sha256) and the counts of instances and source clusters.
  2. Cost reconciliation:
     - The fields that make up K_b, and the number of attempts missing any cost field.
     - **Any missing cost makes the full-panel endpoint unavailable**, unless costs are recovered, or reported with valid bounds: missing K_b set to 0 and to that family's recorded generation cap, both reported.
     - A complete-case analysis may be reported only as a different population, named as such, with its exclusion count.
  3. No-check eligibility: from the generating protocol (prompt and tool configuration), whether the attempts could self-test. If this cannot be determined, the family is labelled "eligibility unresolved" and its results are not headline results.
  4. Lineage: whether stored seeds are independent generations. Seeds that continue the same session are not independent replications.
  5. Power, for each decision-bearing endpoint and family (procedure below).
  6. Known-answer tests pass.
- Seeds: 6 (Euler), 12 (MathConstruct) and the stored OR seeds, used as attempts and not as replications.

## Power procedure (each decision-bearing endpoint)
- **Planning effects:**
  - "Above 2 U" decisions (LCL(H_D) > 2, LCL(A_Z) > 2, LCL(G_R3) > 0 for a rule worth pursuing) use A_plan = 4.0 U, a margin of 2.0 U above the line. The justification: a gain below about 4 U on the stored panels could not be separated from 2 U in a prospective method PoC on 170–276 problems, given the paired SEs those panels showed historically. This planning rationale is to be confirmed by the Phase 0 SEs.
  - "Below 2 U" decisions (UCL < 2) use a planted true value of 0 U.
- **Procedure:**
  - Resample source clusters from the observed family panel (200 replicates).
  - In each replicate, shift D by a constant within the cells or pairs that carry the endpoint, so that the true endpoint equals the planning value.
  - Run the **whole** pipeline in each replicate, including cell merging, folds, fitting and bounds.
  - Power is the fraction of replicates that reach the decision.
- **Gate:** power ≥ 0.80, otherwise that endpoint in that family is descriptive only. The linear MDE ≈ 2.80·SE_cluster is also reported for E[D] and the comparator differences, but it is not used as the gate for nonlinear endpoints.

## Inference
- 20,000 source-cluster bootstrap resamples. Holm correction across families for each endpoint, and across the ONE / ASC-2 / PHP comparisons.
- H_D: percentile interval of E[D₊], 95%.
- A_Z: simultaneous 95% intervals (Bonferroni over the frozen cells) for each cell contribution E[1(Z=z)D], propagated through the positive part. The lower bound is Σ max(LCL_z, 0) and the upper bound is Σ max(UCL_z, 0). Cells are fixed in advance, so no resample re-selects cells.
- G_R3: cell merging, the sign rule and the empirical-Bayes fit are **refitted inside each bootstrap resample** on that resample's training folds. Each resample is evaluated on its held-out folds; percentile 95% interval.
- Outcomes are kept apart:
  - infeasible: Phase 0 gate fails;
  - falsified: the interval decides against the prediction;
  - imprecise: the interval crosses the line.

## Known-answer / sanity tests (synthetic, analytically specified)
1. The utility identity: D summed directly equals rescue contribution − harm contribution − 0.5·cost, to floating-point tolerance.
2. Every cell mean is −1 U but some pairs are positive.
   - The partition ceiling must have true A_Z = 0 exactly, and its upper bound must be ≥ 0. H_D must be > 0.
   - The fitted rule's target is computed separately as its analytic expected held-out value under the generating model, by Monte Carlo over training samples (it can be negative). The G_R3 interval must contain that target in ≥ 90% of 200 simulations.
3. A planted A_Z = 4.0 U (the planning value) is recovered: the interval contains 4.0 in ≥ 90% of 200 simulations.
4. A missing K_b makes the full-panel endpoint "unavailable". It is never treated as a zero-cost retry.
5. A planted pure-noise partition with E[D] < 0 gives a G_R3 interval that contains its analytic target.

## Metrics
- Primary: H_D, A_Z, G_R3 per family, plus accuracy and token coordinates against ONE, ASC-2 and PHP (Euler), with a Pareto view.
- Secondary (descriptive): the estimated-difficulty ceiling; V-based oracle-selection quantities, labelled as oracle; per-cell finish reasons, truncation, the code cut, token quantiles and logit availability; the audit defect rates; the same-answer discordant count.

## Decision rule
| Outcome (powered family) | Interpretation | Claim change | Next stage |
|---|---|---|---|
| LCL(A_Z) > 2 and LCL(G_R3) > 0 | Opportunity exists before payment and is partly learnable | C-0057 answered; C-0047 unchanged (scoped evidence against it is noted) | S2, then S3 for a gate method |
| LCL(H_D) > 2, UCL(A_Z) < 2 | Information arrives too late for Z and this selector | Scoped evidence for C-0047 in the notes; no promotion | S2, then S3 for a selection method |
| UCL(H_D) < 2 | No useful acquisition with this selector and these costs | C-0057 answered; other selectors remain open | S2 |
| Correction flips the 2 U side | Evaluation defects drive the opportunity | C-0048 scoped support in the notes; recompute | S1 (evaluation repair) |
| Crossing intervals | Imprecise | none | S1 |
| A Phase 0 gate fails | Infeasible for that endpoint | none | S1 (instrument repair) |

## Budget
- Max GPU-hours: 0
- Max wall-clock: 4 CPU-hours, excluding labelling time for the audit

## Pseudocode
```
prep: build manifest; reconcile K_b fields (no zero-default); record eligibility/lineage/boundary-overlap;
      run KA tests 1-5; power-simulate each endpoint x family; write prep.json; STOP.
infer (only if prep.json gates pass):
  for fam in families:
    pairs = ordered distinct seed pairs per problem; compute S,R,D
    audit sample by hash -> blinded labels -> apply systematic corrections -> corrected D
    H_D, A_Z (simultaneous cell bounds), G_R3 (refit per bootstrap), E[D]
    paired vs ONE, ASC-2 (if reconstructable), PHP (Euler); Holm; traces per cell
  write results.md with infeasible/falsified/imprecise kept separate
```
~~~