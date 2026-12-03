# Phase B — Blind review (thread T02, claim C-0060)

## Summary

Both candidates propose the same zero-GPU core: compare the submitted-status partition ceiling of CONF-TAIL (keep the attempt with higher DeepConf confidence over the last 2,048 tokens) against the shorter-attempt selector. They use the stored Euler log-probability pairs (seeds 14/15 and 16/17, 170 problems). Candidate A is more careful about the mechanism. It found from the code that historical CONF-TAIL contains an answer-availability fallback, and it splits the selector difference into a confidence-ranking part and a fallback part. Candidate B is more quantitative and adds a label-free power gate, but that gate contains a logic error. B also redefines the shorter selector in a way that removes the very mechanism A identifies. I prefer A, with B's derivation of the cell-A break-even and its use of the stored numbers carried into the synthesis.

---

## Candidate A

**Fatal flaws.** None.

**Evidence problems.**
- A says historical CONF-TAIL uses confidence only when both answers are parsable and different, and otherwise falls back. This matches `poc/tir_dispute2.py`: line 43 has the `if x is None or y is None` branch, and line 152 documents that "the order decides the fallback (first attempt)".
- The file and seed identifiers match `docs/prereg/PREREG_DIFF.md`.
- No external citations, so nothing to suspect.

**Fixable weaknesses.**
1. **No quantitative prediction is derived from the stored data.** A table lists inequalities (A_CONF > 2, A_SHORT < 2) but never uses the existing records to estimate where the ceilings are likely to fall. Those records are unaudited and pre-loop: ONE (keep attempt 1) 40.94 U, always-buy CONF-TAIL 41.29 U, ORACLE2 (perfect choice between the two attempts) 44.23 U on seeds 16/17. This shortfall matters under rule 12 (each hypothesis needs a mathematical model with a derived prediction the run can contradict).
2. **The power gate is postponed rather than computed.** A states that "no numerical minimum detectable effect is established here" and defers it to a later registration. That is honest. But it skips a cheap label-free bound that would show beforehand whether the panel can detect the effect. The bound: selectors can differ only on rows where they disagree, so the gap |ΔA| is at most 100·P(disagree and Y1 ≠ Y2) ≤ 100·P(disagree).
3. **Too many outcome branches and caveats.** Seven outcome rows and repeated "unestablished" hedges make the decision rule hard to follow. It should be compressed into one gate followed by one decisive comparison.

**Unique value (should survive).**
- **The fallback/confidence decomposition** (m_CONF,z − m_SHORT,z split on Q = "both parsable and disagreeing"). It is the only item in either candidate that separates "confidence ranks well" from "CONF-TAIL never keeps a missing answer". It is also exact for the linear cell terms. A correctly notes that it does not carry over to the nonlinear ceiling difference.
- Rules to use only initial-attempt snapshots and to exclude referee, judge and continuation stages from the counterfactual trajectory.
- The warning that full charged costs may not be recoverable from what the script persists.
- Sanity check 6: max(0, E[D]) ≤ A ≤ E[max(D, 0)].
- The warning that the E-0049 process-failure partition is not C-0060's submitted-status partition.

**Clarity.** Mostly clear. "Q", "m_S,z" and "PHP/ASC-2" are not defined in plain words. E-0048 is explained (the stopped failure-partition diagnostic) but C-0032 is not.

---

## Candidate B

**Fatal flaws.**
1. **The "refuted without labels" gate is logically wrong.** B says that if 100·P(disagree)/2 < 2.0 U, then C-0060 is refuted. But C-0060 is a joint claim: A(CONF-TAIL) > 2 and A(shorter) < 2. That claim does not require the gap between the two ceilings to be ≥ 2. For example, 2.4 and 1.8 satisfy C-0060 with a gap of only 0.6. A small bound on the gap therefore cannot refute C-0060. The same error affects B's prediction table, where the C-0060 column reads "A(CT) − A(SH) ≥ about 2 U", and the first row of its ledger table.
2. **The bound itself is misstated.** In disagreeing discordant rows, the attempt-2 choices can all favour one selector, so the cell-level difference reaches up to 100·P(disagree, Y1 ≠ Y2). Nothing justifies the factor ½. Together with flaw 1, the deterministic stop rule as written could wrongly mark C-0060 refuted.

**Evidence problems.**
- The stored numbers match `PREREG_DIFF.md` exactly: 45.6% at 9.30k tokens (40.94 U), 50.6% at 18.61k (41.29 U), 53.5% at 18.61k (44.23 U), 27 one-right pairs, within-pair 0.70 versus 0.56 for fewer tokens, and 0.79 on seeds 14/15.
- C-0079 (the E-0048 calibration in which a planted 3.0-unit ceiling was detected in 6.8% of panels) is quoted correctly.
- The break-even calculation is correct under B's exchangeability assumption: 50·δ·(2r − 1) > c with δ = 0.16 and c = 4.65 U gives r > 0.79.
- B's derivation then mixes cells in a way it does not acknowledge. It substitutes the pooled within-pair rates (0.70 and 0.56, taken over all 27 one-right pairs) for r_A, the rate inside cell A only, and uses the pooled discordance rate for δ_A.
- No fabricated citations.

**Fixable weaknesses.**
1. **B redefines the shorter selector.** B's frozen rule "an attempt with no parsable answer is never kept over one that has an answer" turns the shorter selector into shorter-plus-fallback. C-0060 names the existing shorter-attempt selector. Under B's rule, cell F becomes identical by construction, which is exactly the fallback contribution that A's decomposition measures. Both variants should be preregistered and reported.
2. **The known-answer example is internally inconsistent.** B says "ΔA is 3.2 U by construction", then computes about 1.75·P(A). The planted value must be stated exactly.
3. **Proposal 2 (fresh seeds 18/19, 3–5 GPU-hours) does not raise n.** It adds within-problem draws, not problems. B admits this partly. It should be explicitly conditional on a simulation showing that the MDE drops below the plausible margin.
4. The claim that the confidence rows are probably on the NAS mirror is a reasonable, flagged unknown. Locating the rows should be listed as the first feasibility step.

**Unique value (should survive).**
- The cost-versus-discrimination model: cell A pays only if r_A > 0.5 + c/(100·δ_A). This gives the competing hypothesis "H-cost" (the price of attempt 2, not the selector, is binding) a quantitative form.
- The stored-number table: always-buy CONF-TAIL is worth only +0.35 U over ONE, and the perfect-selection room is +3.29 U.
- A label-free Stage-0 census (P(F) by failure kind, eligibility, disagreement mass, attempt-2 token distribution) run before any label is read. With the logic corrected, this is a good pre-outcome power screen.
- The note that this result matters for other threads: T01's shorter-is-better reward (within-pair 0.56) and T04's censoring of F rows.

**Clarity.** Good overall. "F/A" cells, c, δ_A and r_A are defined. "C-0061" appears without a description. PHP and ASC-2 are not explained.

---

## Head-to-head

A is more useful as the base for the next step. Its fallback decomposition addresses a real ambiguity in the frozen selector, confirmed in `tir_dispute2.py`. It also avoids a decision rule that could wrongly refute C-0060. B adds the needed quantitative prediction, the label-free census, and the stored-number context. The synthesis should adopt A's design with B's Stage-0 census, using the corrected gap bound 100·P(disagree, Y1 ≠ Y2). It should not use that bound as a refutation of the joint claim. It should also add B's cell-A break-even prediction (r_A > 0.79) as the derived, falsifiable quantity.

```verdict
preferred: A
fatal:
  A: []
  B: ["Label-free stop rule declares C-0060 refuted when the selector-ceiling gap bound is below 2 U, but C-0060's joint prediction (A_CONF>2 and A_SHORT<2) can hold with a gap far below 2 U", "Gap bound 100*P(disagree)/2 has an unjustified factor 1/2; the correct bound is 100*P(disagree, Y1!=Y2)"]
fabrication_suspected:
  A: []
  B: []
```