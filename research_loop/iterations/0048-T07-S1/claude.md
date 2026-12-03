# S1 (iteration 48, thread T07, Part P): diagnostic proposals for no-check natural-language proofs

## Summary

Thread T07 has nine competing hypotheses about why a generation-side proof method might, or might not, raise the number of valid proofs per token. They are C-0104 to C-0112. None of them has data from our own generators. This document proposes three measurements:

1. **The main proposal:** a fresh, fully logged screen of 8 attempts per problem by gpt-oss-120b on 100 hard competition problems from the Open Proof Corpus (OPC). The screen continues truncated attempts to a larger cap from the exact same tokens ("coupled caps"). All grading is offline.
2. **A zero-GPU audit** of the stored gpt-oss-120b grader verdicts against OPC human labels.
3. **A prefix-branching experiment**, run only if the screen finds enough problems where some attempts are valid and some are not.

The main new point comes from the arithmetic, not from a measurement. The planned test of C-0109 (two-attempt reselection is limited by few "mixed" problems) is confounded by grader noise as designed. With the stored grader's error level (85.6% agreement with human labels), the recorded mixedness can exceed C-0109's falsification threshold even when the true mixedness is small. Every proposal below therefore carries the grader-error correction from the start.

How sure I am:
- The confound is high-confidence: it is an algebraic identity under a stated noise model.
- The cost and power figures are moderate: they rest on derived formulas, but the truncation rate and throughput are still unknown.
- I do not believe any single hypothesis yet.

---

## 0. Before designing: three repairs to the premises

**Status of C-0104 to C-0112.** These claims entered the ledger from the iteration-44 synthesis, which Codex rejected twice and which was applied anyway (Codex flagged this in iteration 44). Here I treat them only as working hypotheses that the measurements must tell apart. Nothing below promotes them or uses one as an established premise. The S1 synthesis should record a reconciliation note for them.

Codex's two remaining fatal points get the following fixes [INFER]:

- **C-0106, at-risk population.** The constant-hazard model (local proof errors accumulate at a constant rate per step) cannot be read from invalid proofs alone, because selecting on failure biases the estimate. The estimand becomes a discrete-time hazard over annotated steps s: h(s) = P(first material error at step s | no error before s). All proofs count, and a valid proof is right-censored at its last step M. Under C-0106, h(s) = ε_i, a constant for problem i.
- **C-0107, accuracy versus yield.** Its yield inequality says nothing about the accuracy of the proof that is actually submitted. Proposal 1 instead evaluates two submission policies defined in advance, offline, on the same trajectories:
  - *continue*: submit whatever attempt 1 produces by cap b2;
  - *restart*: discard an attempt that hits cap b1 and start a fresh one, until one completes or the total budget runs out; every discarded token is charged.

  Both are generation-side policies with no check, so they are in scope for the standard setting.

### The confound in C-0109 (derived here)

Notation:
- p_i is the true validity rate on problem i.
- The grader falsely accepts an invalid proof with probability f and falsely rejects a valid one with probability g.
- Δ = 1 − f − g.
- The recorded per-attempt rate is p'_i = f + Δ·p_i.

If grader errors are independent across proofs, the recorded labels within a problem are i.i.d. Bernoulli(p'_i), so the unbiased 8-attempt estimator recovers E[p'(1−p')]. Expanding gives the identity [INFER]:

E[p'(1−p')] = Δ²·E[p(1−p)] + f(1−f) + Δ(g−f)·E[p]

**Worked example.** Take f = 0.10 and g = 0.15 (roughly the 85.6% agreement in the stored PR-SEL5 record [OBS:host/PROOF.md]), true mixedness 0.03, and E[p] = 0.33. Then:
- Δ = 0.75;
- the first term is 0.5625 × 0.03 ≈ 0.017;
- the false-accept term is 0.09;
- the asymmetry term is 0.75 × 0.05 × 0.33 ≈ 0.012;
- **the recorded mixedness is ≈ 0.12.**

That is above C-0109's falsification level of 0.08. With f = 0.05 and g = 0.10, the recorded value is still ≈ 0.083. Grader noise alone can produce a false "falsification" of C-0109 [INFER].

**When the errors are problem-specific instead.** Suppose the grader errs consistently on a given problem, for example by always accepting the same flawed argument. Then the false-accept rate f_i varies across problems, and on a problem with p_i = 0 the inflation becomes:

E[f_i(1−f_i)] = f(1−f)(1−ρ_f)

Here ρ_f = Var(f_i) / (f(1−f)) is the intra-problem correlation of false accepts [INFER]. Consistent errors shift p rather than spread it. So the size of the correction depends on ρ_f, and Proposal 2 can measure ρ_f at zero GPU cost.

**Suggested new claim C-0113** (kind: hypothesis):
- *Statement:* "On hard natural-language proof problems, gpt-oss-120b grader false accepts are largely proof-specific rather than problem-specific (intra-problem correlation ρ_f below 0.3). As a result, recorded mixedness exceeds true mixedness by about f(1−f)(1−ρ_f), which is comparable to or larger than the 0.04 threshold used for C-0109."
- *Falsifier:* "the ρ_f estimate on stored OPC verdicts has a lower 95% bound above 0.5."

---

## Proposal 1 (top): coupled-cap capability screen, "PSCREEN-C"

**Part P, standard no-check setting. Grading is offline only.**

### 1. Targets

| Claim | Short description |
|---|---|
| C-0109 | Two-attempt reselection is limited by few mixed problems. |
| C-0104 | The generation cap censors proofs that would have completed validly. |
| C-0107 | Long thinking wastes tokens; tested here in the accuracy form with an explicit submission policy. |
| C-0108 | Problem difficulty alone explains any pooled length–validity link. |
| C-0112 | Wrong final answers dominate invalidity. |
| C-0110 / C-0111 | Grading or accounting artifacts carried by the adjudication arm. |

The open problem is C-0102: can a no-check generation-side method raise valid proofs per token?

### 2. What is measured

**Generation.**
- gpt-oss-120b, medium reasoning effort, temperature 1.0, k = 8 independent attempts per problem.
- Problems: OPC S1's 60 problems (o4-mini pass@1 26.8% and 28 of 60 mixed on these same problems [OBS:host/PROOF.md]), plus 40 problems from OPC S4 that have at least one human-valid proof.
- First cap b1 = 16k tokens.
- Every attempt truncated at b1 is continued from its exact token IDs to b2 = 48k.

**Logging (rule 13).**
- Token IDs and the top-5 log-probabilities for every token.
- The boundary between thinking and the final proof.
- The finish reason at b1 and at b2.
- Timing.
- Every run goes through `python -m rloop job`.

**Offline grading.**
- Grader: gpt-oss-120b at medium effort, given a reference solution (a human-valid OPC proof by another model for the same problem), with two independent readings per proof.
- A proof counts as valid only if both readings accept it.
- Grader tokens are research cost and are reported separately.

**Grader calibration.** The same grader configuration is calibrated on 400 human-labelled OPC proofs from S2test and S3, which are problems disjoint from the screen.

**Adjudication.** Claude adjudicates blind all 8 proofs on 15 randomly chosen screen problems (120 proofs). This estimates f and g on our own generator's proofs and gives a direct mixedness value on those 15 problems. It is not independent ground truth.

**Readouts.**

| Readout | Definition |
|---|---|
| R1 | Recorded mixedness, corrected mixedness under independent errors, and corrected mixedness using ρ_f from Proposal 2. Each with a problem-clustered bootstrap that includes the uncertainty in f and g. |
| R2 | Fraction of attempts truncated at b1 (F_i(b1), the completion fraction at b1) and still truncated at b2. |
| R3 | Coupled-cap shortfall: (A_i(b2) − A_i(b1)) − p̂_i·(F_i(b2) − F_i(b1)), where p̂_i is the validity of the attempts that completed by b1. |
| R4 | Within-problem validity difference: attempts completing late (between b1 and b2) minus attempts completing early (by b1). |
| R5 | Among completed discordant pairs on the same problem, the problem-weighted rate at which the shorter attempt is the valid one. |
| R6 | On problems that ask for an answer: P(answer wrong \| invalid proof). |

**Secondary report.** Accuracy and fully charged tokens for the *continue* and *restart* policies, with accuracy, tokens and U = 100·accuracy − 0.5·thousands of tokens each, plus active parameters × tokens. This answers C-0107 in its accuracy form.

### 3. Predicted outcomes under each hypothesis

| Hypothesis | R1 corrected mixedness | R3 coupled-cap shortfall | R4 late − early validity | R5 shorter-valid rate | R6 |
|---|---|---|---|---|---|
| C-0104 pure censoring (completion time independent of validity) | unrestricted | **0** | **0** | unrestricted | unrestricted |
| C-0107 thinking-budget waste | needs mixed problems | **> 0** (late completions are worse) | **< 0** | unrestricted | unrestricted |
| C-0108 difficulty only | unrestricted | 0 | 0 | **0.5** | unrestricted |
| C-0105 route lock-in, if bad routes run long | needs mixed problems | ≥ 0 | ≤ 0 | unrestricted | unrestricted |
| C-0109 capability floor | **≤ 0.04** | unrestricted | unrestricted | hard to estimate | unrestricted |
| C-0110 / C-0111 grader artifact | **recorded value well above corrected**; adjudicated f,g disagree with calibration | biased if f differs by length | biased | biased | unrestricted |
| C-0112 answer channel | unrestricted | unrestricted | unrestricted | unrestricted | **≥ 0.5** |

The R3 and R4 columns separate C-0104 and C-0108 from C-0107. R5 separates C-0108 from a genuine within-problem length signal. R1 decides C-0109 only after correction. R6 decides C-0112. Route lock-in (C-0105) versus local error accumulation (C-0106) is not separated here; that is Proposal 3.

### 4. Smallest setup and power

The design is the 100 problems × 8 attempts above, with no training. The power figures below are analytic approximations [INFER]. The dry run replaces them with measured values before the main run.

- **R1.** The per-problem standard deviation of the unbiased mixedness estimator is about 0.1. With 100 problems the sampling half-width is about 0.02.
  - Uncertainty in f dominates. With about 80 adjudicated invalid proofs, SE(f) ≈ 0.035, which moves the corrected estimate by about 0.8 × 0.035 / Δ² ≈ 0.05.
  - **Pre-stated:** if the corrected interval spans both 0.04 and 0.08, C-0109 is recorded as *imprecise*. The screen then reports how many adjudicated proofs a decision would need. A grader with a lower false-accept rate is the only cheap way to tighten this.
- **R4.**
  - MDE ≈ 2.80·s_D/√m, where m is the number of problems with at least one early and one late completion.
  - With a late-completion fraction near 0.2: s_D ≈ 0.29, m ≈ 80, so **MDE ≈ 9 points**.
  - With a late-completion fraction near 0.05: s_D ≈ 0.35, m ≈ 34, so **MDE ≈ 17 points**.
  - **Gate:** R4 counts toward a decision only if the dry-run MDE is at most 15 points (a provisional "plausible effect" size for C-0107). Otherwise R4 is descriptive only.

### 5. Known-answer sanity checks

1. **Continuation instrument.** On 10 attempts that completed naturally, cut each one at an earlier position and resubmit it as token IDs. The returned sequence must reproduce the prefix byte-for-byte and continue it, and the finish reasons must be recorded.
2. **Estimator recovery on synthetic data.**
   - A synthetic population with planted p_i and F_i, where completion time is independent of validity, must give a shortfall interval that contains 0.
   - A planted shortfall of 0.15 must be recovered.
   - A planted population with true mixedness 0.03, noised with f = 0.1 and g = 0.15, must be corrected back to within its interval.
3. **Planted proofs.** 20 human-labelled OPC proofs (10 valid, 10 invalid) are hidden, blind, in both the grading queue and Claude's adjudication queue. This measures how well the grader and Claude each agree with the human labels.

### 6. Cost

The token volume below is computed from the design. The throughput is a guess [SPEC].

| Item | Tokens |
|---|---|
| Generation at b1 | ≤ 12.8M (100 × 8 × 16k) |
| Continuation of truncated attempts to b2 | ≤ 32k each |
| Grading | ≈ 2.4M output tokens (1,200 proofs × 2 readings × ~1k) |

At an assumed batched throughput of 2–4k tokens per second per GPU, the total is roughly **4–10 GPU-hours**.

- Hard stop: 12 GPU-hours, below the 16 GPU-hour per-experiment cap.
- A 10-row dry run measures throughput first. If the projected cost exceeds 12 GPU-hours, the problem count is reduced to 60 (S1 only) before the main run.

### 7. Ledger effect and next stage

| Outcome | Ledger change | What follows |
|---|---|---|
| Corrected mixedness ≤ 0.04 with a tight interval | C-0109 supported in its two-attempt scope only | Part P moves to training or budget methods (thread T06's shortness reward). |
| Corrected mixedness ≥ 0.08 | C-0109 falsified | Proposal 3 is unlocked. |
| Recorded value far above corrected | C-0113 gains support | Every mixedness number in the project's ledger is re-read through the correction. |
| Shortfall and R4 at 0 with R4 powered | C-0107 falsified in its accuracy form; C-0104 survives | A completion-aware budget pilot goes to S3/S4. |
| Shortfall > 0 and R4 < 0 | C-0104 falsified, since late completions are worse | The *restart* policy becomes a pilot candidate against the *continue* baseline and against short-m@k without voting. |
| R6 < 0.3 | C-0112 falsified | — |

If the truncation rate is under 10%, the R3/R4 readouts become infeasible rather than falsifying anything, and C-0104/C-0107 lose their practical relevance.

---

## Proposal 2: grader audit on stored verdicts, "GAUDIT" (0 GPU)

### 1. Targets

- C-0111 (the offline grader errs differently by proof length).
- The new C-0113 (proof-specific versus problem-specific false accepts), which supplies the R1 correction for Proposal 1.
- Partly C-0110 (broad grading or accounting artifacts).

### 2. What is measured

The data are the stored IND-1 verdicts: one whole-proof reading by gpt-oss-120b at medium effort.
- OPC sets S1, S2test, S3 and S4: about 3,262 proofs in total [OBS:host/PROOF.md].
- The proof texts are in sel_items.json; the verdict rows are `results/proof/sel_*_judge1.jsonl`.
- The S1 and S3 low-effort verdicts and the OPC-R1-8B verdicts serve as secondary graders.

Measurements:
- False-accept rate among human-invalid proofs, by proof-length tercile within each problem, and the false-reject rate among valid proofs.
- ρ_f, estimated by a one-way random-effects intra-class correlation (ICC) over problems with at least 2 invalid proofs.
- The same two quantities for the low-effort grader and for OPC-R1-8B, to see whether the pattern is specific to one grader.

### 3. Predictions

| Hypothesis | False-accept gap, shortest vs longest tercile | ρ_f |
|---|---|---|
| C-0111 | **≥ 10 points** | unrestricted |
| Null for C-0111 | < 5 points | unrestricted |
| C-0113 (proof-specific errors) | unrestricted | **< 0.3**, so the mixedness inflation is close to its full size |
| Problem-specific grader errors | unrestricted | **> 0.5**, so the inflation is small |

### 4. Setup and power

CPU minutes only. Using the recorded random-pick accuracies, roughly 1,700 proofs are invalid, which is about 570 per tercile. At a false-accept rate near 0.15, a pooled MDE ≈ 2.8 × √(2 × 0.15 × 0.85 / 570) ≈ **6 points** [INFER]. That can tell a 10-point gap from a 5-point one. Clustering by problem will widen it, so the clustered bootstrap is reported.

### 5. Known-answer check

Flip verdicts in the shortest tercile at a planted rate of +10 points; the pipeline must recover the gap within its interval. Plant ρ_f = 0.6 by drawing f_i from a Beta distribution; the pipeline must recover it.

### 6. Cost

0 GPU-hours.

### 7. Ledger effect

| Outcome | Ledger change |
|---|---|
| Gap ≥ 10 points | C-0111 supported for other models' proofs only. Proposal 1's arm comparisons must then stratify by length. |
| Gap < 5 points with a narrow interval | C-0111 falsified on OPC. This does not transfer to our generators, which Proposal 1's adjudication checks. |

The ρ_f estimate becomes a fixed input to Proposal 1's R1 correction. Its next stage is S8 (analysis), which feeds Proposal 1.

---

## Proposal 3 (gated): prefix branching, "FORK"

**Gate.** Run this only if Proposal 1 finds at least 20 problems with between 2 and 6 valid proofs out of 8, using corrected labels.

### 1. Targets

C-0105 (an early route choice locks in success or failure) versus C-0106 (local errors accumulate at a constant rate per step).

### 2. What is measured

- On each mixed problem, take 4 of Proposal 1's own attempts as parent prefixes.
- Fork 4 continuations from each parent at fixed absolute thinking-token positions of 1k and 4k.
- The original completion of each parent counts as a fifth sibling, because it is also a draw from that prefix.

Readouts:
- The unbiased between-prefix sibling outcome covariance and the corresponding ICC, clustered by problem.
- Claude's blind annotation of whether each prefix already contains a material error.
- The step hazard h(s) with valid proofs censored, as repaired in §0.

### 3. Predictions

| Hypothesis | Sibling covariance at the 1k fork | Same, restricted to error-free prefixes | Continuation validity of error-free prefixes from 1k to 4k |
|---|---|---|---|
| C-0105 route lock-in | **> 0**; up to π(1−π)(q₁−q₀)², i.e. 0.25 on a mixed problem with p = 0.5 | **> 0** | flat |
| C-0106 local errors | ≈ 0 | **≈ 0** | **rises**, as (1−ε)^(M−s) |
| C-0108 difficulty only | 0 | 0 | flat |

### 4. Setup and power

20 problems × 4 parents × 2 forks × 4 continuations = **640 continuations**. With 80 clusters of size 5, nested in 20 problems, the ICC MDE is ≈ 0.2 [INFER]. Strong lock-in would give an ICC between 0.2 and 1; partial lock-in sits at the margin. The registered minimum covariance is set from Proposal 1's p̂ distribution before any continuation is run.

### 5. Known-answer check

The identical-prefix replay check from Proposal 1, plus a simulated route-locked population with known π, q₁ and q₀; the covariance must be recovered within its interval.

### 6. Cost

About 6.4M tokens, roughly 2–5 GPU-hours [SPEC], plus grading tokens.

### 7. Ledger effect

| Outcome | Ledger change | What follows |
|---|---|---|
| Covariance > 0 from error-free prefixes at 1k | C-0106 falsified as the sole mechanism | An S3 hypothesis on prefix-gated restarts using generation-side signals only. |
| Covariance ≈ 0 and error-free validity rising | C-0105 falsified | Methods that reduce the number of inference steps and Part B concision training. |
| Interval too wide | Imprecise, with no change of status | — |

---

## Why the top proposal beats the others

Proposal 1 is the only measurement that bears on six of the nine hypotheses at once, and it is the first data on our own generators' proofs. The directives ask for exactly this: fresh, fully logged generation rather than more stored-row analysis. The coupled-cap continuation reuses the screen's own trajectories, so for one extra cap's worth of tokens it adds the one discriminating contrast between C-0104 and C-0107 (late versus early completion validity). It also makes C-0107 testable in its accuracy form, which resolves one of Codex's fatal points.

Proposal 2 costs nothing and should run alongside Proposal 1. Its value is mainly as an input: it fixes ρ_f, on which the reading of Proposal 1's mixedness depends. Its proofs come from other models, so it cannot settle anything about our generators by itself.

Proposal 3 has the highest method relevance (route lock-in versus local error), but it is worth nothing unless Proposal 1 finds enough mixed problems. That condition is exactly what Proposal 1 measures.

## Parking lot

- **gpt-oss-20b as a second screen arm**, per the 12-03 directive on smaller models. It has 3.6B active parameters against 5.1B for gpt-oss-120b, so it is only modestly cheaper per token. Add it only if the dry run leaves room under the 12 GPU-hour cap.
- **Contamination.** The OPC problems are public competition problems. Contamination with gpt-oss training data cannot be ruled out. Problems from IMO-ProofBench (arXiv:2511.01846, verified in an earlier session) are a check if the screen's results look suspiciously strong.

Sources (verified this session):
- arXiv:2506.21621, "The Open Proof Corpus: A Large-Scale Study of LLM-Generated Mathematical Proofs": https://arxiv.org/abs/2506.21621
- arXiv:2510.13888, "Reliable Fine-Grained Evaluation of Natural Language Math Proofs": https://arxiv.org/abs/2510.13888v1
- arXiv:2506.22058, "Lost at the Beginning of Reasoning": https://arxiv.org/abs/2506.22058v3