# Synthesis — iteration 10, stage S1 (diagnose)

**Summary.** Both candidates worked in the standard no-check setting (setting iii: no external checker, no self-built test). Both asked whether information available *before* paying for a second attempt can pick out the problems where that attempt pays. That question separates C-0046 from C-0047. C-0046 says the value of attempt 2 is 100·p(1−p)(2r−1) − c, an inverted U in the per-problem success rate p. C-0047 says the information needed for that decision only arrives after paying.

Candidate A scored the second attempt with a selector that needs no check: keep the attempt with fewer tokens, and charge both attempts. Candidate B added a rung that uses oracle difficulty and covered three families. But B scored the second attempt as if the labels chose which answer to keep. Both reviews call this a fatal flaw in B's "achievable gate" rung.

Both reviews recommend the same merge: B's ladder of information sets, scored with A's fixed-selector utility difference D. That merge is the top proposal here. I am moderately confident in the design logic and not confident about power. The clustered variance of these estimands has not been computed yet, so computing it is the first gating step of the preregistration.

**Scope note.** The latest operator directive (2026-12-02, after E-0045) asks this S1 to lock a **method** PoC in setting iii. The S1 stage instructions forbid proposing methods. Both candidates proposed diagnostics, and one review (R1) flagged the conflict. A faithful merge cannot turn a diagnostic into a method. The conflict is recorded under Conflicts (K1) and in the brief, not resolved here.

---

## 1. Convergent (both candidates)

1. **The target question.** An average loss from buying a second attempt can hide positive value that is identifiable before purchase. E-0040 is the audited experiment on stored rows that tested whether trace signals pick the correct answer within a pair. It covered 276 MathConstruct instances with 12 seeds.
   - Within discordant pairs, the shorter attempt is the correct one at rate 0.661, simultaneous interval [0.545, 0.770].
   - In the same run, the ungated policy "buy two, keep the shorter" loses to ONE (keep the first attempt) by −3.50 U, interval [−7.17, +0.08]. [OBS:~/SJ/POSTECH/nlp/host/rloop/experiments/E-0040/results.md]
   - So the signal discriminates, but buying unconditionally does not pay. The open quantity is the value of buying only in cells defined by pre-payment information (F1). [INFER]
2. **The partition-ceiling estimand.** For a finite partition Z of first-attempt information, fixed before any outcome is read: A_Z = Σ_z P(z)·(E[value | z])₊.
   - It satisfies max(0, E[value]) ≤ A_Z ≤ E[value₊]. [INFER]
   - Both candidates say A_Z is a ceiling for an ideal cell rule, not an achieved method result. [INFER]
3. **Stored rows only, 0 GPU-hours.** No generation, checker, self-test or judge call is needed. Recorded labels are used only for scoring. [INFER]
4. **Problem-clustered bootstrap, with the MDE computed before locking.** MDE ≈ 2.80·SE_cluster. Both candidates say the numerical MDE is not yet known. [INFER]
5. **Evaluation validity (C-0048) can move a 2 U decision.** Both require an audit of the contributing disagreements before an opportunity result is interpreted. [INFER]
6. **Known-answer controls with planted values.** A plants A_Z = 3.0 U. B plants a difficulty cell and a pure-noise cell. [INFER]

## 2. Divergent (one candidate only; survived review, some with repairs)

**From A**

- **A1 — Fixed no-check selector with an implementable payoff.**
  - Selector: S = 1[T_b < T_a]. Keep the shorter attempt; on ties keep the first.
  - R = S(Y_b − Y_a) is the accuracy change.
  - D = 100R − 0.5K_b is the utility change against keeping attempt a. K_b is the fully charged incremental cost of attempt b, in thousands of tokens.
  - Both attempts are charged even when the first is kept, and a replacement that overwrites a correct first answer counts as harm. [INFER]
  - Both reviews call D the correct endpoint for setting iii.
- **A2 — Missing-cost rule.** `poc/discord.py:101` reads `int(z.get("out_tokens") or 0)`, so a missing MathConstruct token count becomes 0. That would make D look spuriously positive. A missing count must make the full-cost endpoint unavailable, never a zero-cost retry. [OBS:~/SJ/POSTECH/nlp/poc/discord.py] Both reviews confirmed the code line.
- **A3 — Frozen 2×2 partition on MathConstruct.**
  - Axis 1: does the finish status equal `submitted`, i.e. did the attempt end normally by submitting an answer?
  - Axis 2: are first-attempt tokens above 7,536? That threshold comes from an earlier recorded recipe. [OBS:~/SJ/POSTECH/nlp/docs/prereg/PREREG_DIFF.md]
  - Repair (R1): identify the population on which 7,536 was originally tuned and its overlap with this panel. Prior exposure limits claims of independent confirmation but does not invalidate descriptive accounting.
- **A4 — Simultaneous intervals on the cell contributions E[1(Z=z)·D], propagated through the positive-part sum.** This avoids treating outcome-selected positive cells as fixed. [INFER] Repair (R1): freeze the confidence level, the multiplicity method, the number of resamples and the handling of sparse cells.
- **A5 — Accuracy and token coordinates for any cell rule g(Z).** Δaccuracy = E[gR] and Δktok = E[gK_b], as the trade-off directive requires. [INFER]
- **A6 — Known-answer controls.** [INFER]
  1. Direct utility subtraction equals rescue contribution minus harm contribution minus cost.
  2. A population with positive hindsight value but identical negative cell means gives H_D > 0 and A_Z = 0.
  3. A planted A_Z = 3.0 U is recovered.
  4. A missing cost gives an unavailable endpoint.
- **A7 — No-check eligibility must be checked against the generating protocol.** E-0040's records do not store MathConstruct tool outputs, so missing outputs cannot show that no self-testing occurred. [OBS:~/SJ/POSTECH/nlp/host/rloop/experiments/E-0040/results.md]
- **A8 — Blinded trace audit** of rescues, harms and concordant controls: ten source problems per stratum, chosen by a frozen hash ordering.
- **A9 — Scoped interpretation** (strengthened by R1). A small H_D for the shorter-attempt selector rules out useful opportunity only for that combination of selector, retry distribution and costs. It does not show that terminal selection is the cause, because expensive retries or rare rescues give the same result. [INFER]

**From B**

- **B1 — Oracle-difficulty rung G_p.** G_p = E[(E[value | p̂])₊]. Here p̂ is estimated from the problem's other seeds, leaving out the pair being scored, and shrunk with an empirical-Bayes beta-binomial fit.
  - R2 calls this the part that lets the diagnostic separate C-0046 from C-0047.
  - Repair (both reviews): score it with A's D, not B's V.
  - Further repair (R1): G_p and A_Z use different information sets, so G_p does **not** upper-bound A_Z, and the word "nested" must go. Comparing G_p with A_Z is informative, but it is not an ordering. [INFER]
- **B2 — Three-family coverage with per-cell trace reports.**
  - Families: Euler (170 problems, stored S0 seeds 1–6); MathConstruct OWN-EF (276 instances, seeds 1–12); OR (2,596 problems).
  - Each cell reports finish reasons, truncation rate, the rate of code cut at 3,000 characters, and token quantiles.
  - OWN-EF is the stored MathConstruct recipe in which the model executes its own code (named in the ledger at C-0056). The reviews ask for an operational definition.
- **B3 — Cross-fitted sign rule tested on held-out folds (rung R3).** A cell sign rule is fitted on training problem folds and applied to held-out folds. That gives the value of a fitted rule, which is a lower bound on the partition ceiling. Repair: it is achievable in setting iii **only** when scored with an implementable selector such as A1. As written, B's label "achievable no-check gate" was a fatal flaw (see Dropped).
- **B4 — Clustered SE on the hindsight rung as the cheapest first power check** (about 1 CPU-minute). Caveat (R1): this SE does not establish power for the nonlinear partition ceiling. A's planted-control precision check is also needed.
- **B5 — Discordant-vs-concordant evaluation audit (Proposal 2, targets C-0048).**
  - Pairs: 40 discordant + 40 concordant per family, chosen by SHA-256, labelled blind, plus 10 planted grader errors per family.
  - It applies a contribution-weighted correction and the misgrading attenuation model r_obs = 0.5 + (1−2δ)(r* − 0.5), where δ is the misgrading rate.
  - Repairs (R1): the error term must be signed (recorded minus validated correctness). The population correction needs inclusion weights and recomputation of the affected oracle choices. The model's symmetric-noise assumption must be stated, and the control criterion must be single and unambiguous.
  - One part needs no labels: a script that counts discordant pairs whose normalised answers are identical. B and R2 both recommend running it in the same job as the top proposal.
- **B6 — Is the difficulty distribution identifiable? (Proposal 3, targets the input to C-0046.)**
  - A likelihood-ratio test of zero-inflated beta-binomial against plain beta-binomial at 12 MathConstruct seeds, using the registered refit bootstrap (`poc/theory_fit.py`). Zero-inflated beta-binomial (ZIBB) adds a point mass of unreachable problems at p = 0; plain beta-binomial is BB.
  - Also a conditional-independence variance check.
  - Known-answer test: data with a 15% zero atom must be rejected as BB in ≥ 80% of 200 simulations, and plain BB data must be rejected in ≤ 5%.
  - Its graveyard status is disputed (Conflict K2).

## 3. Conflicts

| # | Conflict | Cheapest resolving action | Cost |
|---|---|---|---|
| K1 | **Method or diagnostic.** The 2026-12-02 operator directive asks to lock one minimal no-check METHOD PoC. The S1 stage instructions forbid methods. Both candidates proposed diagnostics. | An operator decision, recorded in `process/directives.md`, on which rule governs this iteration. If the method directive wins, the diagnostic still gives the directive's required stored-row estimate of effect and MDE. | No compute; one operator line. |
| K2 | **May Proposal 3 (testing whether graveyard entry G-0005 can be revived) run?** G-0005 buried the ZIBB failure model because 3 seeds could not separate it from BB. R1: G-0005's revive_if requires 12 seeds *that let the refit bootstrap separate* ZIBB from BB, and 12 seeds alone do not meet that. R2: B quotes the condition exactly and proposes to *test* it, which is acceptable. | Run only B6's 200-simulation power check of the refit bootstrap at 12 seeds. If simulated separation power is below 80%, the condition cannot be met on this panel and the question closes. | < 1 CPU-hour. |
| K3 | **Which candidate is the better base.** R1 prefers A, for its implementable and properly scoped accounting. R2 prefers B, because the oracle-difficulty rung and three-family coverage are what let the result choose between a gating method and a selection method. Both prescribe the same merge. | None needed. The merged design takes A's payoff and B's ladder. | — |
| K4 | **Is B's difficulty falsifier valid?** B predicts P(Y₂=1 \| Y₁=0, p̂) ≈ p̂ and rescue mass ∝ p̂(1−p̂). R1: under the null these equal E[p(1−p)\|p̂]/E[1−p\|p̂] and E[p(1−p)\|p̂], so finite-seed noise in p̂ creates discrepancies even when C-0046 holds. R2: the row does not discriminate and is close to circular. The reviews agree it fails, for different reasons. | Calibrate by simulation: draw data from the fitted BB with the panel's per-problem seed counts, and compare the observed curves with the simulated null band. | Minutes of CPU. Deferred; not part of the locked preregistration. |

## 4. Dropped

| Item | Source | Reason (review) |
|---|---|---|
| The payoff V = 100(1−Y₁)Y₂ − c₂, and rung R3 labelled "the achievable no-check gate" | B | **Fatal (R1 and R2).** V credits every rescue and never charges harm, so the labels effectively choose the kept attempt. That makes V a hindsight-selection ceiling. It also drops the (2r−1) factor of B's own C-0046 model, overstating the no-check value by about 1/(2r−1), roughly 3× at r = 0.66. It could have sent a gate that cannot be implemented into the prospective head-to-head stage. V may survive only as an explicitly labelled oracle-selection reference. |
| The "nested ceilings" ordering H₂ ≥ G_p ≥ A_Z, and the rule "G_p < 2 U on every family ⇒ close pre-payment gating" | B | **Fatal (R1).** Difficulty and first-attempt trace features are different information sets, so G_p need not bound A_Z. A small difficulty-only value cannot rule out gates that use attempt-specific information or other selectors. |
| Using P(Y₂=1 \| Y₁=0, p̂) ≈ p̂ and a visual inverted U as falsifiers of C-0046 | B | **Fatal (R1)**: miscalibrated under the null. R2: does not discriminate. See K4. |
| E-0042 numbers used as observations. E-0042 was the visible/silent headroom accounting experiment. The numbers: power figures (MDE 1.62 U Euler, 1.97 U MathConstruct; OR interval 1.66–2.98 U), audit counts (12/30 OR, 4/30 MathConstruct, 3/30 Euler) and truncation counts (4/1,020 Euler attempts) | B | **Evidence-status error (R1, R2).** The 2026-12-02 directive records E-0042 as *infeasible as run*, because its execution and audit evidence could not be recovered. These numbers may appear only as unaudited descriptive context, never as support. No fabrication is suspected. |
| B's 54-cell partition (finish × provenance × token tercile × confidence tercile) | B | **Fixable but too large (R2)** for 170 Euler problems with cross-fitting. Replaced by a small frozen partition, with cell sizes reported before inference. |
| B's control "a noise partition must return 0", as stated | B | **Wrong target (R1).** When the unconditional value is positive, a noise partition returns max(0, E[D]), not 0. Restated in the preregistration with an analytic target. |

Neither candidate cites a paper, so there are no fabrication findings and no refs block.

## 5. Ranked shortlist (S1 experiments)

1. **E-0046 GATE-LADDER-D (preregistered below).** It measures four quantities, all scored with the fixed shorter-attempt selector D, on MathConstruct (primary) and Euler (secondary):
   - H_D, the hindsight ceiling;
   - G_p^D, the oracle-difficulty ceiling;
   - A_Z^D, the frozen-partition ceiling;
   - C_Z, the value of the cross-fitted rule on held-out folds.

   The same job runs the label-free count of identical-answer discordant pairs and applies the missing-cost rule. It is the only proposal whose outcome bears on both C-0046 and C-0047 in setting iii, and it costs 0 GPU-hours.
2. **Evaluation audit for C-0048 (B5 as repaired).** It is needed before any opportunity result near 2 U is credited to information rather than to grading. It ranks second because it corrects item 1's inputs instead of discriminating between hypotheses, and it needs about 240 blinded labels, done by Claude only.
3. **ZIBB vs BB identifiability at 12 seeds (B6).** It is cheap, but whether it may run under the graveyard rule is disputed (K2). The 200-simulation power check comes first.

## 6. Knowledge updates

```claims-jsonl
{"op":"add","id":"C-0057","kind":"question","statement":"In the no-check setting, on stored MathConstruct OWN-EF attempts (276 instances, seeds 1-12) and stored Euler S0 attempts (170 problems, seeds 1-6), how much of the hindsight value of buying a second attempt, scored with the fixed keep-the-shorter-attempt selector and charging both attempts, is recoverable from oracle difficulty and from a frozen partition of first-attempt finish status and token count?","status":"open","evidence":[{"type":"experiment","ref":"E-0040"},{"type":"log","ref":"candidates/A.md"},{"type":"log","ref":"candidates/B.md"}],"parents":["C-0046","C-0047","C-0048","C-0054"],"predictions":["With D = 100*S*(Y_b - Y_a) - 0.5*K_b and S = 1[T_b < T_a], the accounting max(0,E[D]) <= A_Z^D <= H_D = E[D_+] holds exactly; under C-0047 H_D exceeds 2 U while the A_Z^D upper bound is below 2 U; under C-0046 with informative difficulty G_p^D exceeds 2 U."],"falsified_by":"This is a question and is answered rather than falsified: E-0046 reports H_D, G_p^D, A_Z^D and the cross-fitted held-out rule value with problem-clustered simultaneous intervals, or records the endpoint as infeasible if full token costs or no-check eligibility cannot be established.","source":"both"}
{"op":"add","id":"C-0058","kind":"observation","statement":"The stored-row loader poc/discord.py converts a missing MathConstruct out_tokens field to zero tokens (line 101, int(z.get('out_tokens') or 0)), so any utility endpoint built on it charges missing-cost attempts as free and can make acquiring a second attempt look spuriously profitable.","status":"observed","evidence":[{"type":"log","ref":"~/SJ/POSTECH/nlp/poc/discord.py"}],"parents":[],"predictions":[],"falsified_by":"","source":"A"}
{"op":"update","id":"C-0047","status":"hypothesized","notes":"Iteration 10: both reviews found that the payoff V = 100(1-Y1)Y2 - c2 in this claim's predictions assumes the labels choose the kept attempt; in the no-check setting the test must use an implementable selector payoff D = 100*S*(Y2-Y1) - c2 with both attempts charged. Tested by E-0046 on the frozen finish-status x token-count partition only, so a small A_Z cannot establish that all first-attempt information is unhelpful."}
{"op":"update","id":"C-0046","status":"hypothesized","notes":"Iteration 10: a leave-pair-out difficulty estimate p_hat is noisy, so under the null P(Y2=1|Y1=0,p_hat) = E[p(1-p)|p_hat]/E[1-p|p_hat] and rescue mass = E[p(1-p)|p_hat], not functions of p_hat itself; any curve-shape falsifier needs a simulated null band. E-0046 measures the oracle-difficulty ceiling G_p^D with the shorter-attempt selector, which includes the selector's (2r-1) attenuation empirically."}
{"op":"update","id":"C-0048","status":"hypothesized","notes":"Iteration 10: E-0046 includes only the label-free check (count of discordant pairs with identical normalised answers) and a 10-problem-per-stratum blinded trace audit; the full discordant-vs-concordant audit with signed errors and inclusion weights is ranked second. E-0042 audit counts are unaudited descriptive context only."}
```

No new graveyard entries, papers or literature-matrix rows this iteration.

~~~prereg
# Preregistration — E-0046: GATE-LADDER-D, pre-payment information vs hindsight for buying a second attempt, scored with an implementable no-check selector

- Type: diagnostic (discriminative between C-0046 and C-0047; setting iii, no check)
- Target claims: C-0057 (question), C-0047, C-0046; guard for C-0048
- Question (one sentence): On stored rows, does information available before buying a second attempt (oracle difficulty, or a frozen 2×2 first-attempt partition) recover a useful share (≥ 2 U) of the hindsight value of buying it when the kept answer is chosen by keep-the-shorter-attempt and both attempts are charged?

## Definitions
- Attempts a (first) and b (second) of the same instance; Y ∈ {0,1} recorded correctness; T generated tokens; K_b = charged ktok of attempt b (all stages, including tool turns).
- Selector S = 1[T_b < T_a] (ties keep a). R = S(Y_b − Y_a). D = 100R − 0.5K_b (utility vs ONE, i.e. keeping attempt a only).
- H_D = E[D₊] (hindsight). G_p^D = E[(E[D | p̂])₊], with p̂ the leave-pair-out success rate from the instance's other seeds, shrunk by an empirical-Bayes beta-binomial fit on training folds and binned into 5 frozen bins (0–0.2, …, 0.8–1.0). A_Z^D = Σ_z P(z)(E[D|z])₊ over Z = (finish == "submitted") × (T_a > 7,536). C_Z = cross-fitted value: sign rule g(z) = 1[mean D in z > 0] fitted on 4 of 5 problem folds and applied to the 5th; report Δacc = E[gR] and Δktok = E[gK_b].
- Accuracy–token report: for ONE, ungated buy-two-keep-shorter, and the C_Z rule, report (accuracy, mean ktok) points with paired differences against ONE, plus a Pareto view. U is a secondary summary.

## Hypotheses under test & predictions
| Hypothesis (claim id) | Predicted outcome if true | Predicted outcome if false |
|---|---|---|
| C-0047: information arrives too late | H_D lower bound > 2 U and A_Z^D upper bound < 2 U | A_Z^D lower bound ≥ 2 U, or H_D upper bound < 2 U (question moot) |
| C-0046 with informative difficulty | G_p^D lower bound > 2 U | G_p^D upper bound < 2 U |
| Early-identifiable opportunity | E[D] ≤ 0, A_Z^D lower bound > 2 U, and C_Z lower bound > 0 | A_Z^D upper bound < 2 U |
| Selector/cost limit (not isolable as the cause) | H_D upper bound < 2 U | H_D lower bound > 2 U |
| C-0048 guard | discordant pairs with identical normalised answers > 0, or the audit finds systematic defects that move an endpoint across 2 U | none found |

## Design
- Manipulated variable: the information set used for the acquisition decision (none / oracle difficulty / frozen 2×2 partition / hindsight).
- Controlled variables: selector (keep shorter), cost accounting, panel rows, seed-pair averaging.
- Strongest simple baseline: ONE (keep attempt a). Ungated buy-two-keep-shorter is also reported. PHP (E-0001/E-0026) and ASC-2 coordinates are shown alongside where stored (Euler), taken from their audited records, with no recomputation on evaluation rows.
- Model / data: stored rows only. Primary: MathConstruct OWN-EF `tirsubf_OWN_mcong_medium_s{1..12}.jsonl`, population as defined in `poc/discord.py`. Secondary: Euler, 170 problems, stored S0 seeds 1–6. OR is excluded from this lock because of the unresolved gold-validity concerns from E-0042, and deferred until the C-0048 audit.
- Pairs: all ordered distinct seed pairs within an instance, averaged within the instance, then across instances. Cluster = source problem (MathConstruct: identifier before `__`; Euler: problem id).
- Seeds: 12 (MathConstruct) and 6 (Euler) stored seeds. They are not replications of independent sessions unless lineage is verified (step 0).
- Missing-cost rule: a missing `out_tokens` (or any other charged stage) marks that attempt's K unavailable. If more than 2% of attempts in a family lack cost, the full-cost endpoint for that family is INFEASIBLE, not zero-filled. The loader line `discord.py:101` is wrapped and not reused as is.
- Known-answer / sanity tests (all must pass before real rows are scored):
  1. Identity: summed D equals 100·(rescues − harms among S=1) − 0.5·ΣK_b, exactly.
  2. Synthetic population with H_D > 0 and every cell mean of D = −1 U: A_Z^D = 0 exactly; the C_Z interval contains 0.
  3. Synthetic 300-cluster population with planted A_Z^D = 3.0 U: the simultaneous bounds contain 3.0 in ≥ 90% of 200 replicates.
  4. Noise partition with planted E[D] = +1 U: the A_Z^D interval contains the analytic max(0, E[D]) = 1 U.
  5. Missing-cost row: the endpoint returns UNAVAILABLE, never a finite D.
- Pre-run gates (step 0, recorded as their own job before step 2):
  a. No-check eligibility: confirm from the generating protocol/config of the OWN-EF and Euler S0 recipes that no self-written test or external checker influenced the submitted answer. Otherwise the family is INFEASIBLE for setting iii.
  b. Lineage: confirm that seeds are independent sessions (no continuation). Otherwise report the pairs as non-independent and keep the result descriptive.
  c. Provenance of 7,536: record the population on which the threshold was set and its overlap with these panels.
  d. Power: compute SE_cluster of E[D] and of the four cell contributions, MDE = 2.80·SE_cluster, plus the interval half-width for A_Z^D from known-answer test 3. If the MDE for A_Z^D exceeds 1.5 U in a family, that family is DESCRIPTIVE ONLY and gets no claim-status change. If both families fail, stop and record "imprecise by design" without running inference.

## Metrics
- Primary: A_Z^D and G_p^D with 95% simultaneous bounds per family (Bonferroni over the 4 cell contributions or the 5 difficulty bins, with positive-part propagation of the bounds), and H_D.
- Secondary: C_Z (held-out value) with Δacc and Δktok; E[D]; count of discordant pairs with identical normalised answers; per cell: n problems, finish-reason mix, truncation rate, rate of code cut at 3,000 characters, token quantiles, logprob availability.
- Inference: 20,000 bootstrap resamples over source-problem clusters, keeping instances and seed pairs together. Holm across the two families for each decision boundary. A cell with fewer than 10 clusters is merged with its neighbour on the token axis (rule frozen now).

## Evaluation audit (before interpretation)
Claude blind-reviews 10 source problems per stratum (rescue, harm, concordant-correct, concordant-wrong), chosen by ascending SHA-256 of `E-0046|family|problem`. The review checks the problem specification, submitted answer, grader decision and charged stages. A systematic defect is corrected across its whole scope and all endpoints are recomputed; both recorded and corrected values are reported. Codex reviews the audit records only.

## Decision rule (outcome → next action)
| Outcome | Interpretation | Claim status change | Next stage |
|---|---|---|---|
| A pre-run gate fails (eligibility, costs) | Infeasible for that family | none; note in C-0057 | S1 instrument repair |
| Power gate fails in both families | Imprecise by design | none | S1 redesign |
| H_D lower > 2, A_Z^D upper < 2, G_p^D upper < 2 | Opportunity exists only in hindsight for this selector, partition and difficulty | C-0047 noted as consistent (scoped); C-0057 answered | S2 (new pre-payment observable or selection-side method) |
| G_p^D lower > 2, A_Z^D upper < 2 | Difficulty would pay, but the frozen partition does not capture it | scoped support for C-0046 needs audited E-0046; C-0057 answered | S2 → S3 on difficulty proxies |
| A_Z^D lower > 2 and C_Z lower > 0 | First candidate pre-payment gate in setting iii | C-0057 answered; no method claim | S3 → S4 prospective head-to-head vs ONE, PHP, ASC-2, OWN-EF-GJ |
| H_D upper < 2 | No useful acquisition opportunity for this selector and cost on this panel | C-0057 answered (scoped); gating with this selector parked | S2 (selection accuracy r, not acquisition) |
| Audit correction moves any endpoint across 2 U | Evaluation defects dominate | scoped evidence for C-0048 | S1 evaluation repair |
| Intervals straddle 2 U after passing power | Imprecise | none | stay in S1 |

## Budget
- Max GPU-hours: 0
- Max wall-clock: 4 CPU-hours of compute, run via `python -m rloop job` (jobs.jsonl rows with t, cmd, rc, secs, log). Audit labelling by Claude is extra. All audit evidence is retained under results/.

## Pseudocode
```
load rows (MathConstruct OWN-EF s1..12; Euler S0 s1..6) with wrapped loader: missing cost -> NA
step0: eligibility/lineage/threshold-provenance records; run known-answer tests 1-5; compute SE_cluster, MDE -> gate
for family in families passing gates:
  for instance i, ordered seed pairs (a,b), a != b:
     S = T_b < T_a ; R = S*(Y_b - Y_a) ; D = 100*R - 0.5*K_b
     z = (finish_a == "submitted", T_a > 7536)
     p_hat = EB-shrunk success rate over seeds excluding a,b  -> bin
  average D within instance per (z) and per (p_bin); cluster by source problem
  H_D = mean(max(D,0)); A_Z = sum_z P(z)*max(mean(D|z),0); G_p = sum_bin P(bin)*max(mean(D|bin),0)
  C_Z: 5 problem folds, fit sign(mean D|z) on 4, apply on 1 -> mean(g*D), mean(g*R), mean(g*K_b)
  bootstrap 20000 over clusters -> simultaneous bounds; Holm across families
  count discordant pairs with equal normalised answers
blind audit sample by SHA-256; correct systematic defects; recompute; report recorded and corrected
```
~~~

~~~brief
**What changed.** Deciding whether a second attempt is worth paying for without any check is now one executable, zero-GPU measurement instead of two incompatible designs. One proposed scoring rule turned out to assume we already know which answer is right.

**Question.** Can what we know before paying for a second attempt (how hard the problem is, how the first attempt ended, how long it was) find the problems where that attempt is worth its tokens, when the kept answer is chosen without any check?

**Result.** The proposed experiment E-0046 (gate ladder) scores every second attempt with a realistic rule: keep the shorter of the two attempts, and pay for both. It compares four quantities: full hindsight, known difficulty, a fixed four-cell split of the first attempt, and a version fitted on some problems and tested on others. It uses stored MathConstruct attempts (276 instances, 12 seeds) and stored Euler attempts (170 problems, 6 seeds).

**Why we think so.** Reasoning only, built on an audited experiment (E-0040). There, shorter attempts picked the correct answer 66% of the time on MathConstruct, yet always buying a second attempt lost about 3.5 utility points against keeping the first.

**What would prove it wrong.** If even full hindsight with this rule stays below 2 utility points, gating with this selector before payment cannot pay.

**Disagreements.** The two reviews preferred different candidates but prescribed the same merge. Still open: whether the operator's request to lock a method overrides this stage's no-methods rule, and whether testing the buried zero-inflated difficulty model is allowed yet.

**Next.** Run E-0046: 0 GPU-hours, at most 4 CPU-hours plus a small blinded audit. It stops early if the power check fails.
~~~