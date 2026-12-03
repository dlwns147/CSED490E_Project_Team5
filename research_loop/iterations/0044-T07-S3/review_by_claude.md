# Blind review: S3 competing hypotheses for C-0102 (thread T07, Part P)

## Summary

Both candidates take on C-0102. That claim asks whether a generation-side method, with no answer-time checking, can raise the rate of valid natural-language proofs per token on hard competition proofs. Both correctly say the project has no data on its own generators writing natural-language proofs. I checked this: host/PROOF.md holds only selection and judging runs (PR-SEL 1–9) on proofs written by other models, plus Lean work.

**I prefer B.**
- **Where B is stronger:**
  - Every hypothesis has a numerical threshold.
  - B includes the decision-relevant "nothing to gain" null hypothesis, a two-moded capability floor.
  - Its project numbers check out against the record.
  - It proposes a zero-GPU grader audit that must come first under rule 14.
  - It gives a concrete, costed first measurement.
- **Where A is stronger:**
  - A cleaner covariance formulation of route lock-in.
  - An exact censoring identity for truncation.
  - A grader-artifact model that also covers omitted token costs.
- **Problems in B:**
  - H3's "unique" prediction is not unique.
  - H2's first-error threshold contradicts B's own model on hard problems.
  - The η² estimator is biased at m = 4 continuations.

I found no fatal flaws and no fabricated citations in either candidate.

**What I verified:**
- **Citations.** All six arXiv ids exist with the stated titles: 2506.21621, 2510.13888, 2511.01846, 2511.13027, 2506.22058 and 2505.17813.
- **B's PR-SEL numbers** match host/PROOF.md:
  - pass@1 26.8% and pass@8 53.3% with 28 mixed problems (S1);
  - 48.7% / 68.0% with 41 mixed problems (S2test);
  - judge agreement 85.6% (medium effort) and 80.0% / 78.1% (low effort);
  - SKO − IND-2 = +2.80 [+0.64, +4.96].
- **B's Lean truncation range of 23–55%** matches the BLOCKER arms (55 to 101 of 240 samples) and the NUMHINT arms (214 and 252 of 456).
- **B's RESTART figure** (+2.65 [+1.57, +3.82] accuracy for +3.75k tokens) matches review/MERGED_PLAN.md, and B correctly marks it as not an audited ledger claim.

---

## Candidate A

### 1. Fatal flaws
None. A's hypotheses are distinct, each has an explicit model, and its recommended measurement is cautious and sound in principle.

### 2. Evidence problems
- **A cites `[OBS:/tmp/fl_df_2sago]` twice**: once to say there are no prior decision or experiment files, and once for "suitable target traces are not supplied". That path is the agent's own temporary workspace, not a project record. It cannot support an observation that an outsider could check. The claim itself, that there is no natural-language generation data for our models, is true (I checked host/PROOF.md and host/proof/), but the source should be the proof record.
- **A misses the closest ledger claim for H1 (truncation).** A supports H1 with C-0040 (truncation counts in stored Goedel Lean rows) but never cites C-0028. C-0028 is the open question "does the proof generation cap censor useful completions…, and what is their fully charged utility". It is the direct ancestor of H1, and the synthesis should link the two.
- **The OPC, ProofBench and IMO-Bench descriptions are accurate but generic.** A states no sizes, and its evidence sections contain no project numbers at all. Verified figures exist and bear on H4 and H5, for example o4-mini's 28 of 60 mixed problems on OPC S1 and the 85.6% judge agreement. A therefore understates the evidence available.

### 3. Fixable weaknesses
- **No "nothing to gain" hypothesis.** A's boring hypotheses are difficulty composition (H4) and evaluation/accounting artifacts (H5). Neither says that per-problem validity rates p_i pile up near 0 and 1, which would leave no room for any reallocation, restart or stopping policy. That is the hypothesis the merged plan's capability screen exists to test. The Lean analogue makes it plausible: Goedel solved 0 of 116 nonzero-count G2 statements (C-0002). Without it, A's table cannot say when the whole method space is closed.
- **H3's "necessary inference count" M cannot be observed without a definition.** The model P(Y=1 | i, M) = (1 − ε_i)^M is testable only if M can be counted reproducibly. A says raw token length is not a substitute, but gives no counting procedure. As written, the prediction cannot be falsified.
- **H3's falsifier is ambiguous.** A says to reject constant hazard if first errors show "strong early concentration". But a constant per-step hazard already produces a geometric first-error distribution, which is concentrated early. The test should compare the empirical hazard curve with a flat one, not the location distribution with an unspecified "strong" concentration.
- **No numerical thresholds anywhere.** Rule 12 asks for a quantitative prediction that the PoC can contradict. A's identities qualify (A(b) = p·F(b), the pair rate of exactly 1/2, constant hazard). But every falsifier says "registered minimum", "practical margin" or "calibrated prediction" without a number, so S1 has to invent all of them.
- **The recommended measurement is underspecified.** A proposes a "joint audit of completion status, first material defect and final validity on a fresh, fully logged baseline panel". It names no generator (gpt-oss-120b or Qwen3-8B), no problem set, no k and no n, and gives no estimate of GPU-hours or annotation load. The stage asks for the measurement with the best discrimination per GPU-hour, and A explicitly declines to estimate either side of that ratio.
- **Weak discrimination table.** Each row of the last column ("adjudication and full accounting") says some version of "the signature persists", and several cells say "unrestricted". Only the artifact row makes a distinct prediction there.
- **Unvalidated error localisation.** A's flagship audit relies on locating the first material error in hard olympiad proofs. A requires blinded adjudication but gives no reliability target, for example inter-annotator agreement on first-error position, before reading hazard shapes from those labels.

### 4. Unique value (should survive into the synthesis)
- **H1's pure-censoring identity.** A_i(b) = p_i·F_i(b), tested with coupled caps on identical prefixes. Any accuracy gain from a larger cap must equal the completions recovered times an unchanged validity rate p_i. This is the cleanest falsifiable form of the truncation hypothesis, and it maps directly onto C-0028.
- **Route lock-in as a covariance.** Two continuations from a shared prefix have outcome covariance π_i(1 − π_i)(q_{i1} − q_{i0})², while fresh attempts have zero covariance given the problem. This is the bias-free way to estimate B's η² (see B below). A's wording "Cov(Y₁, Y₂ | i, shared prefix)" should read "across prefixes of problem i": once a fixed prefix is conditioned on, the covariance is zero.
- **H5 includes a cost-accounting artifact**, not only label noise: ΔŨ = ΔU + 100(B_a − B_b) + 0.5(m_a − m_b), where B_a is the grader's bias on arm a and m_a the omitted mean cost in thousands of tokens. B's grader hypothesis covers labels only.
- **Annotation rule.** An abandoned mistake that the proof later corrects is distinct from an unsupported step the submitted proof still relies on. Only the second makes the proof invalid.
- **Trace rule.** A missing trace field is missing evidence, not a zero. Human-grading and offline-grader tokens are reported separately from deployment cost.

### 5. Clarity
The structure and notation are clear, and the IDs are explained. "/tmp/fl_df_2sago" is opaque to any reader. The `brief` block is suitable for the PI.

---

## Candidate B

### 1. Fatal flaws
None. The problems below weaken specific separations, but they do not change the choice of first measurement. That choice is the screen of 8 attempts per problem (M2), justified mainly by its test of the capability floor (H4), and B correctly puts the zero-GPU grader audit (M1) before it.

### 2. Evidence problems
- **One literature claim is overstated.** B writes that "binary graders leave most of the best-of-n gap unclosed compared with rubric graders [arXiv:2510.13888]". What the paper reports is a best-of-16 selection score of 4.14 out of 7 for ProofGrader, which uses reference solutions and marking schemes, against 2.48 for a naive binary evaluator and 4.62 for the human oracle. That is a comparison of ProofGrader with a naive binary judge, not a general "binary vs rubric" result, and "most of the gap" has no stated baseline. It should be restated with the actual numbers.
- **IMO-ProofBench "60 problems"** is not stated in the arXiv:2511.01846 abstract, which I checked. The figure is plausible but should be checked in the paper body. The "1,000 human gradings" figure for IMO-GradingBench is confirmed.
- **OPC's "binary human label"** is not stated in the abstract either. The project's PR-SEL scoring does treat the labels as binary, so B should cite host/PROOF.md for that.
- **All PR-SEL, Lean-truncation and RESTART numbers are correct** (verified, see the Summary).

### 3. Fixable weaknesses
- **H3's unique prediction is not unique.** B says a decreasing hazard of valid completion h_V(t) against thinking tokens is unique to H3, thinking-budget waste. But any mixture of attempts with different completion speeds produces a decreasing aggregate hazard, even when each component's hazard is flat. This is the standard frailty or survivorship effect.
  - Under H1 (route lock-in), good routes finish fast and bad routes run long, so h_V(t) decreases within each problem without any thinking being "wasted".
  - Pooling across problems (difficulty composition) does the same.
  - So M2b cannot separate H3 from H1 as B claims, and the bold cell in B's table is misleading.
  - B's restart condition, P(V=1, T ≤ b)/E[min(T, b)] > P(V=1)/E[T], is still correct and useful as a policy criterion, whatever the mechanism.
- **H2's first-error threshold contradicts its own model on hard problems.** Under P(V=1) = exp(−λL), the first-error fraction F/L in an invalid proof follows an exponential truncated to [0, 1] with rate λL. Its median is −ln((1 + e^{−λL})/2)/(λL).
  - At validity 0.3 (λL ≈ 1.2) the median is about 0.36.
  - At validity 0.1 (λL ≈ 2.3) it is about 0.26.
  - On hard proof sets, where validity is low, H2 itself therefore predicts a median below 0.35. B's prediction "median > 0.35" would then reject H2 when H2 is true, and the falsifier "median < 0.2" only bites at even lower validity.
  - Fix: either test the hazard curve for flatness, or derive the threshold from each problem's estimated λL.
- **H2's slope is stated in the wrong scale.** Under exp(−λL), it is log P(V=1), not the log-odds, that falls linearly with L. The difference matters when validity is not small.
- **The η² estimator is biased upward at m = 4.** η²(t) = Var(q | i)/[p_i(1 − p_i)] with q estimated from 4 continuations picks up binomial noise of about E[q(1 − q)]/4 per prefix. That noise can push the naive estimate past the 0.3 threshold when the true value is near 0.
  - Fix: use the unbiased pairwise covariance between continuations of the same prefix, which is exactly A's covariance form.
  - B's thresholds (0.3 for the prediction; upper bound below 0.2 to falsify) should then be applied to the corrected estimator.
- **The 10% prefix uses future information.** "10% of the attempt's tokens" depends on the attempt's final length, which is only known after it ends. Forking at a fixed absolute token position (for example 1k, 3k and 6k thinking tokens) avoids conditioning on the outcome and matches what a deployable restart policy could see.
- **H3's other thresholds are arbitrary.** "At least 80% of valid proofs before the median thinking length" and "at least 20% truncation" are not derived from the hazard model. They can be kept as screening heuristics, but labelled as such.
- **Error localisation is unvalidated.** M2c uses the first error "that the grader locates". M1 audits only the grader's accept/reject decisions, not its error locations. A small Claude-adjudicated subsample of locations is needed before F/L is read, which is A's adjudication point.
- **M1 transfers from other models' proofs.** M1 measures length-dependent grader error on OPC proofs written by o4-mini and others. Our generators' proofs may differ in style, so M1 bounds H5 only partly. A small human- or Claude-adjudicated subsample of M2 proofs closes this gap.
- **The M1 falsifier needs a size check.** "95% CI inside ±8 points" on the false-accept gap between terciles may not be reachable. With roughly 1,400 stored S1+S3 judged proofs and about half of them invalid, each tercile holds roughly 230 invalid proofs. A difference of two proportions near 0.15 then has a 95% half-width of about ±6–7 points. That is feasible, but only barely, and it should be computed before the run.
- **Possible contamination of OPC problems.** OPC problems come from public competitions, so the generator may have seen them in training. That would make validity rates on M2 optimistic. B's alternative pool, IMO-ProofBench basic, may be less exposed.

### 4. Unique value (should survive into the synthesis)
- **H4, the two-moded capability floor**, in the C-0046 form. The accuracy gain of any K = 2 generation policy is at most 100·E[p(1 − p)]·(2r − 1), where r is the policy's within-pair accuracy. B gives a numerical threshold (E[p(1 − p)] ≤ 0.04) and a beta-binomial shape test. This is the decision-relevant null, and only B has it.
- **M1, the zero-GPU audit** of how the stored gpt-oss-120b verdicts err by proof-length tercile against the OPC human labels. It is cheap, it is required by rule 14, and it directly tests the grader-artifact hypothesis (H5).
- **H6, the answer channel.** It factors validity as V = A·J (answer correct, and justification valid given a correct answer). It also correctly notes that the OPC gap between final-answer accuracy and proof validity counts against H6.
- **The restart-at-budget condition** and the restart gain bound 100·E[(p_i − q)₊] − 0.5·t₀/1000 per restart.
- **A table of verified project evidence**, a SPEC-tagged cost estimate (4–8 GPU-h) with a dry run named as the cheapest way to settle it, and a rule to run the prefix forks (M3) only if H4 is rejected.

### 5. Clarity
Generally clear. The terms (OPC, SKO, GenSelect, "mixed problem") are defined at first use. "ONE" (a single attempt) is defined, but "IND-2" (an independent second reading by the judge) is used without definition. "Bold cells are unique" is wrong for the H3 column, as explained above.

---

## Head-to-head

B is more useful for the next step. Its hypotheses carry numbers that a PoC can contradict, it includes the capability-floor null that decides whether any Part P generation method is worth building, and its first measurement is concrete and costed: the zero-GPU grader audit, then the screen of 8 attempts per problem. A contributes the better mathematics for three items:
- the censoring identity, to be linked to C-0028;
- covariance instead of η² for route lock-in;
- a grader-artifact model that includes cost accounting.

The synthesis should adopt those into B's frame. It should also drop B's claims that the hazard shape separates H3 from H1 and H2, and that a fixed F/L threshold separates H2 from H1.

```verdict
preferred: B
fatal:
  A: []
  B: []
fabrication_suspected:
  A: []
  B: []
```