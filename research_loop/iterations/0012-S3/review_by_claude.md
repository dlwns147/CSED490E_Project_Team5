# Phase B review: iteration 12, stage S3 (competing hypotheses for the Euler no-check acquisition gap)

**Summary.** I read both candidates and checked their cited numbers against `prev/synthesis.md`, `knowledge/claims.jsonl` and `knowledge/graveyard.jsonl`. Every number I checked appears in the ledger, and neither candidate adds a literature citation, so I suspect no fabrication.

- **Candidate B is more useful for the next step.** Its measurements run on the same stored seeds 1–6 population as E-0047 (the stored evaluation of a token gate with a shorter-attempt selector). It has an explicit statistical-power hypothesis and a sharper discrimination table.
- **B has one serious flaw.** Its headline measurement partitions first attempts into "wrong answer submitted" versus "correct answer submitted". That uses correctness, which is not known before buying attempt 2 in the no-check setting. It is fixable.
- **Candidate A is careful and correct in its algebra.** But it relies on seeds 16/17 confidence records that may not exist or match the population, and it leaves out the imprecision explanation.

I am fairly confident in the flaw in B. I am moderately confident in the overall preference.

---

## Candidate A

### Fatal flaws
None that invalidate its conclusions. The main weakness is the recommended measurement, which may turn out infeasible (see fixable weaknesses).

### Evidence problems
- The numbers are faithful to the ledger. The E-0047 table (ONE 51.5% at 10.50k tokens; hindsight 55.5% at 10.92k tokens) matches `prev/synthesis.md`.
- **It leaves out ledger evidence that bears on its hypothesis 1 ("information arrives too late").** E-0040 (stored trace discrimination) reports 0.66 within-pair accuracy on Euler for "finished normally". Whether an attempt finished normally is partly known after attempt 1, so this is evidence against hypothesis 1. A does not mention it.

### Fixable weaknesses
1. **The chosen measurement may be infeasible.**
   - It needs CONF-TAIL (tail-confidence selector) fields that may exist only for seeds 16/17. A says itself that eligibility is unverified.
   - Seeds 16/17 are not the seeds 1–6 population behind the 3.8 U hindsight headroom. So even a clean result would not directly explain the E-0047 gap.
2. **It has no statistical-power or imprecision hypothesis, although that explanation is in the ledger.**
   - G-0007 (provenance-gated progressive-hint prompting) was dropped as *imprecise*, with a minimum detectable effect (MDE) of about 4.7 U at n = 170 problems. The same thing could happen on this Euler panel.
   - A declares power "unknown" but never makes it a hypothesis or a measurement.
3. **Many discrimination-table cells are not real predictions.** Several cells say "may survive" or "not determined". Hypotheses 1 and 2 are told apart only by the selector swap, so most columns carry no information.
4. **Hypothesis 1's prediction uses only the binary submitted/not-submitted partition.** A ceiling below 2 U for that one coarse partition says little about whether information arrives too late in general. A admits this, which weakens the hypothesis's "unique" prediction.

### Unique value (should survive into the synthesis)
- **Hypothesis 5, execution-state confounding (C-0051).**
  - The idea: a trace signal may identify a stronger recipe, seed block or continuation state rather than the quality of an individual attempt.
  - Its test: does the pooled selection value vanish within matched execution states? B has no equivalent.
- **The corrected selector-accuracy factor.** Under independent attempts, E[D | problem i] = 100·π_i·(r_i − ½) − c_i, where π_i = 2p_i(1−p_i) is the disagreement rate. A notes that writing 100·π_i·(2r_i − 1) would double-count the correctness term. This is right and worth keeping.
- **A partition ceiling bounds only that partition.** A states that a partition ceiling does not bound all first-attempt information, which guards against over-reading a negative result.

### Clarity
- The opening says "C-0057 (acquisition value under a fixed shorter-attempt selector)". The ledger and B describe C-0057 as the open question of the first-attempt partition ceiling, so the gloss is vague.
- A never says what "eligible pairs" means.
- Some LaTeX-dense passages (the D_conf − D_short identity) need one plain sentence saying the acquisition costs cancel.

---

## Candidate B

### Fatal flaws
1. **The headline measurement M1 (failure-kind partition ceiling) is not computable in the no-check setting as specified.**
   - **What it does.** M1 splits first attempts into "process failure / wrong answer submitted / correct answer submitted". The same split is in C-0059's second prediction.
   - **Why that is invalid.** Knowing whether a submitted answer is wrong or correct needs a checker. Project rule 17 forbids that in the main setting, so this cell is not part of the information available before buying attempt 2.
   - **Why it matters.** A ceiling computed on that partition is not a valid first-attempt ceiling. It is partly a hindsight ceiling and will be inflated.
   - **Effect on the conclusion.** That inflation would produce spurious support for B's hypothesis H4 (two kinds of failure) and spurious evidence against H1 (information timing), which is exactly the contrast M1 is meant to decide.
   - **Fix.** Collapse the cells to "process failure" versus "answer submitted", plus finish reason and truncation. That is essentially A's submitted-status partition. Keep the wrong-versus-correct split only as a diagnostic: the rescue rate P(Y2 = 1 | Y1 = 0, kind) may legitimately condition on correctness to explain the mechanism, but not to compute the achievable ceiling.

### Evidence problems
- **The checked figures all match the ledger:**
  - hindsight headroom 50.03 − 46.22 ≈ 3.8 U (prev/synthesis);
  - CONF-TAIL picks the right attempt in 0.70–0.79 of Euler one-right pairs, and CONF-TAIL − PROV2 = −0.87 U [−3.34, +1.53] (C-0032);
  - 0 hits in 84 runtime replays (G-0002);
  - MDE ≈ 4.7 U (G-0007);
  - 0.66 for "finished normally" (E-0040).
- **The support for a U-shaped difficulty distribution is overstated.** H2 lists "the beta-binomial fit [E-0012]" as evidence *for* U-shaped difficulty. C-0012 records only that E-0012 did not distinguish the zero-inflated from the plain beta-binomial model. It does not establish the shape. C-0046 makes the same assumption, but B should mark it as an assumption of the model rather than as supporting evidence.
- **H6's s_D ≈ 25 U is correctly tagged as speculation.** s_D is the paired standard deviation of the per-problem utility change. The MDE arithmetic is right (2.80·25/√170 ≈ 5.4 U).

### Fixable weaknesses
1. **The C-0059 first prediction cannot be computed from pre-purchase data.** It is stated in correctness-conditioned terms, which is fine as a mechanism diagnostic. But its ceiling prediction carries the fatal flaw above and must be restated with cells that do not depend on correctness.
2. **H2 uses leave-pair-out success estimates from seeds 3–6.** B's own caveat says seeds that continue the same sessions are correlated (project rule 16). The independence test in M3 may therefore be biased toward rejecting independence. B should say which seeds are truly independent before freezing M3.
3. **H4 and H1 are not exclusive.** "Finished normally" is a terminal-ish signal that is partly known before buying, so a positive failure-kind ceiling could fit a weak form of H1. The discrimination table should say what "H1 survives" means once the ceiling is positive.
4. **The "<1 CPU-hour" estimate is unverified.** B says so, which is acceptable.

### Unique value (should survive into the synthesis)
- **H6, statistical imprecision.** M5 measures s_D and the MDE from the same per-problem utility vector. This applies rule 11 (gates are computed, not asserted) and ties to G-0007.
- **H4, failure-kind heterogeneity.** First-attempt failures may be stochastic process failures or persistent reasoning failures. B tests this with a repeated-wrong-answer rate checked against an independence prediction, and separates it explicitly from the dead runtime-extension idea in G-0002 (resampling versus extending the same session).
- **The audit is gated.** M4 runs only if a ceiling above 2 U appears.
- **A known-answer test.** A synthetic population with a planted ceiling of 3.0 U must be recovered before the real computation.
- **A uses no ledger evidence against H1; B does.** B lists "finished normally" at 0.66 and CONF-TAIL − PROV2 ≈ −0.87 U as against-evidence.

### Clarity
B is generally clear and defines its IDs. Two points need fixing:
- "PE" is defined but never used.
- H5's threshold "removes at least 1.8 U of the 3.8 U" should say that 3.8 U is recorded, not fully charged.

---

## Head-to-head
B is more useful for the next step for three reasons:
- Its measurements target the seeds 1–6 population that defines the gap, at 0 GPU-hours.
- It turns statistical power into a testable hypothesis.
- Its table gives opposite-sign predictions.

The synthesis must fix B's no-check violation: compute the partition ceiling from cells that do not depend on correctness. It should also import A's execution-state confounding hypothesis and the corrected factor 100·π·(r − ½). A's seeds 16/17 confidence measurement should come second and depend on an eligibility check.

```verdict
preferred: B
fatal:
  A: []
  B: ["Headline measurement M1 and C-0059's ceiling prediction partition first attempts by 'wrong answer submitted' vs 'correct answer submitted', which requires correctness of attempt 1 and is not available before purchase in the no-check setting; the resulting ceiling is partly hindsight and inflated"]
fabrication_suspected:
  A: []
  B: []
```