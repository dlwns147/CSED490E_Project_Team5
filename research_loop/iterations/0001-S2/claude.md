# S2 problem discovery, iteration 1 (Claude, lens: boundary exploration)

**What I read:** `CHARTER.md`, `process/directives.md`, `STATE.yaml`, `knowledge/*.jsonl`, `prev/`, `context/`, the results for E-0001…E-0024, the KIT-G `BRIEF.md`, the T2 section of `host/PROOF.md`, and the sizes of the generator's Lean proofs.

**Limits on what I measured:** One CPU parse of the stored Goedel rows needed permission and was not run. Every number below is either a value already in the record (`[OBS]`) or arithmetic on those values (`[INFER]`, with the arithmetic shown). No new measurement was made.

**Citations:** Papers marked "located this session" were found by web search in this run. Papers marked "refs.jsonl" were verified by the engine earlier today; I did not search for them again.

---

## P1 — At the project's price, PHP is already about at the oracle limit for independent resampling on Euler and MathConstraint
**kind:** observation → question

**1. Statement.** At 0.5 U per kilotoken, the best utility any selector over independent attempts can reach (even a perfect verifier) is at most about 2 U above PHP on Euler and MathConstraint. The paired MDE is larger than that. So no sampling, aggregation or selection method can meet the charter's success criterion (§7) on those families. Only methods that raise per-token success p, or cut tokens per attempt, can.

**2. Evidence.**
- **Euler fitted model.** The ZIBB fit is a = 0.66, b = 0.27, π0 = 0.26, and it reproduces pass@6 [OBS:E-0012].
  - Its pass@k = (1−π0)·[1 − ∏_{i<k}(b+i)/(a+b+i)].
  - That gives pass@1 52.5, pass@2 59.9, pass@3 63.0, pass@6 67.0 [INFER].
  - So a perfect selector adds +7.4 accuracy points at k = 2, and only +3.1 more at k = 3 [INFER].
- **Cost of one Euler attempt.**
  - Attempts use 8.9k to 11.5k tokens [OBS:E-0014 NONE; E-0003 P].
  - That is 4.4–5.8 U per extra attempt [INFER].
  - The best oracle gain over one attempt is therefore about +1.6 to +3.0 U, at k = 2 [INFER].
- **What PHP already gets on Euler.**
  - PHP beats its own base attempt by +7.65 accuracy [+3.53, +12.35] at about 2 attempts' tokens [OBS:E-0001].
  - That is the oracle's k = 2 accuracy gain, from a selector with no verifier [INFER].
  - This explains why every design so far ties PHP: RECIPE, ASC-2, SV-K, P-PHP [OBS:E-0001, E-0004, E-0005, E-0016].
  - MDE ≈ 2.80 × 22 / √170 ≈ 4.7 U [OBS:E-0017 power note].
- **MathConstraint** (corrected grading):
  - one attempt 91.5% at 3.55k tokens; PHP 94.8% at 6.61k (U 91.53); SV-8 96.1% [OBS:E-0004].
  - The ceiling is 100%, so even a free oracle adds at most 5.2 points over PHP. A realistic k = 2 oracle adds less than 1 U [INFER].
- **OR:** about half of the sampled errors are gold or grader defects [OBS:E-0006]. That makes the label ceiling, not selection, the binding limit there [INFER].
- **Speculation:** fresh OEIS may be the only family where the oracle frontier sits above the MDE [SPEC].

**3. Why it matters.** It explains the project's main empirical pattern: about 15 methods all tie PHP. It does this with a boundary argument rather than a separate failure story for each method. It also shows which method classes can still meet §7 at this price: methods that raise per-attempt p, or cut tokens per correct answer.

**4. Fundamental or engineering.** Fundamental. It is a direct consequence of the U metric and the heavy-tailed per-problem p distribution. No implementation choice changes it.

**5. Closest work.**
- Compute-optimal inference frontiers in FLOPs: [FACT:arXiv:2408.00724] (located this session).
- The modal and correlation ceilings of plurality selection: [FACT:arXiv:2606.28661] (located this session).
- Optimal static allocation is inverted-U in difficulty, and priors matter more than policies: [FACT:arXiv:2611.06372] (located this session; I read only its conclusion).
- The power laws behind heavy-tailed p: [FACT:arXiv:2502.17578] (refs.jsonl).
- **Why this is not resolved:** none of these computes the priced oracle frontier against a measured baseline's position and the paired MDE on our families. That calculation decides where our method search is even possible.
- **Novelty risk:** the inverted-U result is published, so we must not claim it.

**6. What would make this a non-problem.** On at least two families, the problem-clustered bootstrap of the priced oracle frontier, minus PHP's utility, comes out above the MDE. Hinted (dependent) attempts that are much shorter than independent ones would also break the "about 2 attempts" cost assumption.

**7. Cheapest experiment.** 0 GPU-h, about 1 CPU-h, on stored multi-seed rows (Euler S0 seeds 1–6, MathConstraint 12 seeds, OR seeds 1/2/5, OEIS seeds 1–6).
- For each family, compute the empirical oracle frontier max_k [pass@k − pass@1 − 0.5·(k−1)·t̄_k], with paired, problem-clustered bootstrap CIs.
- Compare it with U_PHP − U_ONE and with each family's MDE.
- **Falsified if** the frontier minus PHP is greater than the MDE on two or more families.

---

## P2 — On G2, the only known proofs are about as long as Goedel's whole output budget
**kind:** problem

**1. Statement.** Every known kernel-accepted proof of a G2 statement with roots is a 15–41 KB certificate: an exact identity quotient, Bernstein sign pieces, and pairwise distinctness. Whole-proof generation under a 16k-token cap, which also has to hold about 10k tokens of thinking, may be unable to emit such a proof at all.

**2. Evidence.**
- **Generator proofs:**
  - g2_dev_060_full: 15.1 KB, 2 roots;
  - g2_dev_069_full: 32.8 KB;
  - g2_dev_064_full: 40.8 KB, degree 4, 6 roots;
  - the no-root case g2_dev_076: 5.7 KB [OBS:host/proof/kit_gen/examples/, wc].
- **Model results:**
  - Goedel uses 10.1k tokens per attempt, and 320 of 960 attempts are cut at 16k [OBS:E-0002].
  - It proves only the zero-root G2 statements (3/3 dev, 4/4 test, by a short Cauchy–Schwarz bound) and 0 of 116 with a root [OBS:E-0002].
- **The failure mode:** false steps are "guessed nice roots" [OBS:E-0022, E-0023], which is what a short proof of a long certificate has to fall back on [INFER].
- **Token estimate:** at about 3 bytes per token (Lean Unicode), 33–41 KB is about 11–14k tokens [SPEC; needs the actual tokenizer].
- **Background:** Mathlib has no Sturm or root-isolation library (Lean FRO eval problem "sturm", web page located this session). Isabelle has one: [FACT:arXiv:1811.11093] (located this session).

**3. Why it matters.** It is a proof-length lower bound set against the generation horizon. If it holds, G2 failure is infeasibility by construction, not a lack of capability, and the useful work is splitting the proof (model for the structure, program for the certificate) rather than resampling. It also gives a free, falsifiable prediction for the running E-0024 (NUMHINT): any closures should be degree-1 or few-root statements, with about 0 at degree 4 [INFER].

**4. Fundamental or engineering.** Fundamental if no short proof exists, since the certificate's size grows with degree and root count. Engineering if a short tactic route exists, such as an `nlinarith` or `polyrith` certificate.

**5. Closest work.**
- Maestro separates hard, false and flawed-decomposition lemmas: [FACT:arXiv:2610.25920] (refs.jsonl).
- EconProver addresses token economy in CoT versus non-CoT mode: [FACT:arXiv:2509.12603] (located this session).
- **Gap:** neither relates the minimal certificate length to the output cap.

**6. What would make this a non-problem.**
- The Goedel-tokenizer length of the generator proofs is well below 6k tokens.
- Or a 32k-cap rerun closes degree ≥ 2 statements anyway.

**7. Cheapest experiment.** About 0 GPU-h.
- Tokenize the 60 generator proofs; Claude has them locally, and they are not shared with the teammate.
- Regress length on degree and root count, then compare with the cap minus median thinking length.
- Then read the E-0024 closures by degree. They are already pre-registered to be reported that way, so this costs nothing extra.

---

## P3 — On G1, does the drop from N = 10³ to 10⁴ come from tactic limits or from the lack of an "all N" lemma?
**kind:** question

**1. Statement.** Goedel's G1 successes stop exactly where its enumeration tactics stop working. We do not know whether that boundary is a kernel or tactic artefact (fixable), or a real inability to state and prove the period / digit-DP lemma once, for all N, that makes every N the same work.

**2. Evidence.**
- **Model results:** Goedel proves 6/15 dev and 16/30 test statements at 10³. These are only the divisibility, square and gcd kinds, which brute force also proves. It proves 1/30 at 10⁴ and 0 at 10⁶ and 10⁹ [OBS:E-0002].
- **Brute force:** `decide +kernel` proves 9/9 periodic statements at 10⁴ in seconds [OBS:BRIEF.md], yet Goedel proves 0/15 at 10⁴ on dev [OBS:E-0002].
- **Error kinds:** the most common error is recursion depth (236 of the errors) [OBS:E-0002]. On T2, `rfl` fails by recursion depth where `decide +kernel` or a raised maxRecDepth passes [OBS:host/PROOF.md T2 kernel probe].
- **The lemma is the missing piece:**
  - The period lemma proves 10⁹ statements in about 1 minute [OBS:BRIEF.md].
  - gpt-oss-120b got the plan right but failed at that one lemma, 0/36 [OBS:BRIEF.md].

**3. Why it matters.** If the 10³→10⁴ step is a tactic artefact, the true boundary is 10⁶ and above, and it isolates "lemma synthesis by generalisation" as the capability LLM provers lack. That is a clean target, and it is the line between our work and the teammate's.

**4. Fundamental or engineering.** It splits. The 10⁴ step is likely engineering [SPEC]. Never generalising over N would be fundamental.

**5. Closest work.**
- TaoBench measures how provers generalise beyond Mathlib conventions: [FACT:arXiv:2603.12744] (located this session).
- Answer-construction problems in Lean: [FACT:arXiv:2505.18492] (located this session).
- **Gap:** three searches found no study of prover success as a function of an instance-size parameter.

**6. What would make this a non-problem.** Stored 10⁴ attempts already try structural proofs, and they fail on the mathematics rather than on recursion depth.

**7. Cheapest experiment.**
- 0 GPU-h first: CPU text classification of the 960 dev and 1,920 test rows by tier into enumeration-style / structural / error kind. Test rows are read by Claude only and never shown to the teammate.
- If warranted, about 1.5 GPU-h: Goedel ×8 on the 9 periodic dev templates at N ∈ {10³, 3·10³, 10⁴, 10⁵}.
- **Prediction to falsify:** success is a step function at the threshold where the tactic stops working, and does not differ between kinds within the periodic family.

---

## P4 — Is the 16k cap censoring successes, or is truncated thinking simply wasted?
**kind:** question

**1. Statement.** A third of proof attempts hit the cap, and each truncated attempt costs about 8 U. We do not know whether the cap hides proofs that would have succeeded (censored mass) or cuts off attempts that were already doomed.

**2. Evidence.**
- **How many are cut:**
  - KIT-G: 320/960 dev and 678/1,920 test attempts cut with no body [OBS:E-0002].
  - BLOCKER arms: 92, 101 and 55 of 240 cut [OBS:E-0022].
  - DeepSeek-Prover on T2: 38 of 40 empty outputs were at the length cap [OBS:host/PROOF.md].
- **Utility at this price:** 8 × 10.1k tokens costs about 40 U per statement, while test accuracy is 17/240 [INFER from OBS:E-0002]. So whole-proof sampling has U < 0 on KIT-G unless accuracy is above about 40%.
- **Model design point:** Goedel-Prover-V2 may have been designed for a context longer than 16k [unverified recollection; the paper is located: arXiv:2508.03613, but I did not check its eval cap].

**3. Why it matters.** It decides whether proof-side U is governed by an optimal-stopping problem on reasoning length. That has a theoretical model: a hazard of success per token, set against a doomed-trace detector.

**4. Fundamental or engineering.** Mainly engineering, unless the success-hazard curve proves non-monotone.

**5. Closest work.** EconProver [FACT:arXiv:2509.12603] (located this session) studies switching CoT on and off, not stopping a trace partway.

**6. What would make this a non-problem.** Accepted proofs (T2 ×32, KIT-G 10³) all finish well below the cap, and a 32k rerun of truncated pairs closes nothing new.

**7. Cheapest experiment.**
- 0 GPU-h: the length distribution of accepted versus failed attempts from stored rows (CPU tokenizer).
- Then about 1 GPU-h: rerun 40 truncated (statement, seed) pairs at 32k.

---

## P5 — In the low-p tail, can any trace signal pick out correct singleton answers? (Logits have never been measured.)
**kind:** question (worth doing only if P1 finds frontier room)

**1. Statement.** On Euler, about 90% of correct-but-not-plurality answers appear only once. Only provenance has been tested as a signal, and it is weak. Answer-token logits have never been measured.

**2. Evidence.**
- Answers that appear once out of 6 attempts are right 6.4% of the time (10/156). Provenance raises that only to 8.3%, versus 2.1% for unprinted values (+0.016 nats overall) [OBS:E-0018].
- No experiment in the record uses logprobs [OBS:E-0001…E-0024 results].

**3. Why it matters.** This is the identifiability limit [FACT:arXiv:2606.28661] at the low-p extreme. Logits are the one trace channel the directive names that has not been used.

**4. Fundamental or engineering.** Fundamental, because without a verifier the question is information-theoretic.

**5. Closest work.** arXiv:2606.28661 and arXiv:2611.06372 (both located this session) work with priors and verifiers, not per-sample logit evidence inside singleton clusters.

**6. What would make this a non-problem.** P1 shows that even a perfect identifier cannot pay at k > 2 (the likely outcome on Euler).

**7. Cheapest experiment.** About 2–4 GPU-h: regenerate Euler 170 × 6 with logprobs on, then measure AUROC within singletons.

---

## Ranking: (significance × P(real)) / cost

1. **P1:** high × about 0.7 / 0 GPU-h.
2. **P2:** medium-high × about 0.6 / about 0 GPU-h.
3. **P3:** high × about 0.5 / 0–1.5 GPU-h.
4. **P4:** medium × about 0.5 / about 1 GPU-h.
5. **P5:** medium × about 0.3 / 2–4 GPU-h, and conditional on P1.

**Why this order.** P1 comes first because it is free and decides whether the computation track can meet §7 through selection at all; if it holds, the method search must target p per token or tokens per correct answer. P2 and P3 are the proof-side counterparts: they say whether KIT-G failure is length-infeasibility (P2) or a missing all-N generalisation (P3), and P2 also gives a free prediction for the running E-0024. P4 is mostly engineering. P5 runs only if P1 leaves room.

## Parking lot
- OR's label ceiling: about 50% of errors are gold defects [OBS:E-0006]. This depends on E-0026, and the method question there belongs to evaluation validity.
- MathConstruct's every-size-failing families are in the graveyard (G-0003/G-0004). Their revive_if conditions are not met.

Sources:
- [arXiv:2408.00724](https://arxiv.org/abs/2408.00724v3)
- [arXiv:2508.03613](https://arxiv.org/abs/2508.03613v1)
- [arXiv:2606.28661](https://arxiv.org/abs/2606.28661)
- [arXiv:2611.06372](https://arxiv.org/pdf/2611.06372)
- [arXiv:2509.12603](https://arxiv.org/pdf/2509.12603)
- [arXiv:2603.12744](https://arxiv.org/html/2603.12744)
- [arXiv:2505.18492](https://arxiv.org/pdf/2505.18492)
- [arXiv:1811.11093](https://arxiv.org/pdf/1811.11093)
- [Lean FRO eval: Sturm](https://lean-lang.org/eval/problems/sturm/)