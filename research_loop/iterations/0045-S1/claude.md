# S1 — Diagnose: what does a hint actually change in Euler second attempts? (iteration 45, main thread)

**Summary.** The three focus claims all ask whether Progressive-Hint Prompting (PHP) really helps on Project Euler, or whether its recorded gain comes from different run conditions or from evaluation errors. They are C-0085 (open question: how a hinted second attempt differs from a fresh one), C-0088 (hypothesis: the historical hinted-versus-fresh difference comes entirely from different execution conditions) and C-0048 (hypothesis: grading or cost errors inflate apparent headroom).

The last several S1 iterations failed for one reason: the primary endpoint, the population accuracy difference, cannot be measured precisely enough at n = 170. I show below that this is structural. Under the simplest adoption model, that accuracy difference is about 1–4 points, while its minimum detectable effect (MDE) is about 4–6 points. The difference is small because adoption gains on problems whose first attempt was right and losses on problems whose first attempt was wrong largely cancel.

The proposal therefore changes the primary endpoint. It becomes a **gold-free answer-match contrast**: does a hinted attempt return the first attempt's answer more often than a fresh attempt does? This is computed separately for first attempts that submitted a wrong answer. It separates "no hint effect" (C-0088's strong form), "blind adoption", "selective preservation" and "rescue by excluding the wrong answer" with a much larger effect-to-MDE ratio. It also gives a quantitative, falsifiable model whose second prediction (accuracy per stratum) can be checked against held-out problems.

I am fairly confident in the algebra. The power numbers are planning scenarios that a zero-GPU step, run before launch, must recompute from stored seeds. I could not read the stored rows from this host: they sit on the gpu-server NAS (network storage).

---

## 0. Shared notation and the model all three proposals test

Notation:

- For each Euler problem *i*, *p_i* is the probability that a fresh gpt-oss-120b attempt is correct under a reader that requires a submitted answer.
- *s_i* is the probability that a wrong fresh attempt still submits an answer.
- A stored first attempt A1 falls into one of three strata:
  - **C**: submitted and correct, probability *p_i*;
  - **W**: submitted and wrong, probability (1−*p_i*)·*s_i*;
  - **N**: no parsable submitted answer, probability (1−*p_i*)(1−*s_i*).
- Two newly generated single-round second attempts are compared:
  - **F**: original prompt (fresh);
  - **H**: original prompt plus the frozen PHP hint sentence carrying A1's answer. H exists only when A1 submitted an answer.
- f_z = P(Y_F = 1 | z) is the fresh-attempt accuracy in stratum z.
- m^F_z = P(answer_F = A1 | z) is the rate at which a fresh attempt reproduces A1's answer by chance.

**Two-component model (M1, blind adoption + fresh recomputation).** With probability α the hinted attempt outputs A1's answer. Otherwise it is an independent draw from the fresh law. Then [INFER]:

| Quantity | M1 prediction |
|---|---|
| Answer match, stratum z ∈ {C, W} | P(answer_H = A1 \| z) = α + (1−α)·m^F_z |
| Accuracy contrast in C | Δ_C = E[Y_H − Y_F \| C] = α(1 − f_C) > 0 |
| Accuracy contrast in W | Δ_W = −α·f_W < 0 |
| Population contrast (N contributes 0) | Δa = P(C)Δ_C + P(W)Δ_W = α·E[p(1−p)(1−s)] |
| Hinted round vs keeping A1, over C ∪ W | −(1−α)·E[p(1−p)(1−s)] ≤ 0 |

Derivation of the population line: P(C)(1−f_C) = E[p] − E[p²] = E[p(1−p)], and P(W)·f_W = E[p(1−p)s].

The last row matters for C-0085. Under blind adoption, a single hinted round **cannot beat keeping the first answer on first attempts that submitted something**. Any gain over the single-attempt baseline (ONE) must come from the N stratum, or from mechanisms outside M1. [INFER]

**Competing hypotheses, stated as departures from M1:**

| Label | Hypothesis | Signature |
|---|---|---|
| M0 | C-0088's strong form: the hint does not change the answer law, given the problem | α = 0 in every stratum; Δ_C = Δ_W = 0; equal submission rates |
| M1 | Blind adoption (above) | α_C = α_W = α > 0 |
| M2 | Selective preservation: adoption depends on whether A1 is right | α_C > α_W |
| M3 | Rescue by exclusion: the hint pushes the model away from a wrong answer | α_W < 0, i.e. P(answer_H = A1 \| W) < m^F_W, and Δ_W > 0 |
| M4 | Termination: hints make otherwise-unsubmitted attempts submit | P(H submits \| z) > α + (1−α)·σ_F(z), where σ_F is F's submission rate and adopted answers count as submitted |
| C-0048 | Evaluation distortion | Recorded and validated stratum contrasts differ; defects concentrate in arm-discordant problems |

**Planning numbers** (to be recomputed in step 0 of Proposal 1):

- Stored first attempts split about P(C) ≈ 0.515, P(W) ≈ 0.253, P(N) ≈ 0.232. This comes from 1,020 attempts with 783 submitted and 51.5% recorded ONE accuracy [OBS:experiment/results/inventory.json] [OBS:experiment/results/report.json]. It is approximate, because the recorded ONE reader also credits some unsubmitted answers [OBS:prev/synthesis.md].
- E[p(1−p)] has not been measured on Euler. I bracket it at 0.06–0.15 [SPEC].
- Then (1−s) ≈ 0.232/0.485 ≈ 0.48, and M1 with α = 0.5 predicts Δa ≈ 1.4–3.6 accuracy points [INFER].
- The population-accuracy MDE ≈ 2.80·√(2E[p(1−p)]/(m·170)). With m = 4 first-attempt blocks it is **3.7–5.9 points** [INFER].
- So population Δa is underpowered under rule 11 and can only be a descriptive endpoint. This is why the earlier contracts kept failing admission.

---

## Proposal 1 (top): MATCH-2, a fresh matched panel with hinted and fresh second attempts and an answer-match primary endpoint

**Part A (answering). Standard no-check setting:** no gold labels or model judgment select answers at answer time. Gold labels are used offline only, to define strata and measure accuracy.

### 1. Targets
- C-0088: tests its strong form (M0) directly.
- C-0085: separates adoption, preservation, rescue and termination.
- C-0048: measures the cost-accounting and label-validity part on fully logged fresh outputs.
- It also tests the revival condition of graveyard entry G-0006 (hint adoption as an adoption-only mixture mechanism). That entry may return only if "a two-component model (adoption + recomputation) predicts held-out outcomes within 8 points". M1 is that model, so this experiment measures the condition rather than assuming it. I am **not** re-proposing G-0006 now.

### 2. What is measured
For every first attempt that submitted an answer (strata C and W), per pair:
- whether answer_H equals A1, and whether answer_F equals A1 (normalized equality);
- correctness of H and F under a common submission-required reader;
- submission and finish records, truncation, tool calls and **untruncated** tool outputs;
- token identities, top-1 log probabilities and fully charged tokens, including any failed-and-retried call. `tir_submit.py:180–184` currently drops the failed try's tokens [OBS:prev/synthesis.md], so the instrumented run must charge them.

Endpoints:
- **Primary:** Δmatch_W = P(answer_H = A1 | W) − m^F_W. This is gold-free apart from the stratum label.
- **Secondary:**
  - P(answer_H = A1 | C) compared with its M1 prediction α̂_W + (1−α̂_W)·f̂_C, which separates M1 from M2;
  - Δ_C and Δ_W compared with their M1 predictions;
  - the submission excess for M4;
  - held-out prediction error of M1: fit α on a random half of problems, predict the other half's Δ_C and Δ_W;
  - population Δa, descriptive only, because it is underpowered.
- **Cost:**
  - each arm's (accuracy, charged tokens) point next to the stored ONE point, which is 51.5% at 10.50k tokens on six rotations [OBS:experiment/results/report.json];
  - U = 100·acc − 0.5·ktok as a secondary summary;
  - active-parameter × token cost. It is proportional to tokens here because every arm uses the same model.
- A single hinted round is **not** complete PHP and will not be labelled as the PHP baseline.

### 3. Predicted outcomes

| Hypothesis | Δmatch_W (primary) | P(answer_H = A1 \| C) vs M1 prediction | Δ_C / Δ_W | Submission excess | Held-out M1 error |
|---|---|---|---|---|---|
| M0 / C-0088 strong form | 0 | equal (α = 0) | 0 / 0 | 0 | — |
| M1 blind adoption | α(1−m^F_W) > 0; ≈ 0.18–0.27 if α = 0.3 and m^F_W ∈ [0.1, 0.4] [SPEC] | equal | +α(1−f_C) / −α·f_W; ≈ +10 / −10 points at α = 0.5 [INFER] | 0 | ≤ 8 points |
| M2 preservation | > 0 | **above** | Δ_C above its M1 prediction | 0 | > 8 points in C |
| M3 rescue by exclusion | **< 0** | at or below | Δ_W **> 0** | any | > 8 points in W |
| M4 termination | any | any | both shifted up | **> 0** | — |
| C-0048 distortion | unchanged (gold-free) | unchanged | recorded ≠ validated | — | — |

The primary endpoint is valuable because M0, M1/M2 and M3 predict three different signs, and because it does not depend on gold labels being right. Only the stratum assignment does, and Proposal 3 audits that.

### 4. Smallest setup
- **Problems and first attempts:** all 170 Euler problems (120 "euler" plus 50 "eulert", pe943–pe992) [OBS:experiment/results/manifest.json]. A1 answers and submission status come from stored S0 seeds {5, 1, 2, 3} (m = 4 blocks), or all six seeds if the admission step requires it.
  - The hint needs only A1's answer value, which is stored. The 300-character output truncation does not matter for this design.
  - Interpretation is limited to that stored first-attempt distribution.
- **Arms:**
  - F: m fresh attempts per problem, about 680;
  - H: one per submitted A1, about 524;
  - about 1,200 attempts in total at m = 4.
  - N-stratum first attempts get F only. H is undefined there by design.
- **Matching:**
  - one vLLM server configuration, with the same checkpoint, reasoning effort ("medium", as in the stored S0 files), sampling settings and tool sandbox;
  - F and H calls interleaved in random order and reset sessions;
  - H prompt bytes equal F prompt bytes plus the frozen hint sentence from `poc/php_eul.py`.
- **Step 0, admission (zero GPU, minutes on gpu-server CPU):**
  - Compute the unbiased estimate of E[p(1−p)] = mean_i k_i(6−k_i)/30 from stored seeds 1–6, where k_i is the number of correct seeds out of six.
  - Compute the W-stratum size and per-problem clustering.
  - Simulate M0 panels with the problem-clustered paired bootstrap.
  - **Launch rule:** use the smallest m ∈ {4, 6} whose computed MDE for Δmatch_W is ≤ 0.18 under the fully dependent-repetition scenario.
  - If neither m qualifies, the PoC is underpowered: redesign it, do not run it.
  - Planning value, not a measurement: with s_D ≈ 0.61 and 172 W instances over about 70 problems, MDE_W ≈ 0.13 if instances are independent and 0.20 if fully dependent [INFER]. So m = 6 may be needed.
- **Evaluation-first rule:**
  - Claude, not Codex, labels all problems where H and F disagree on recorded correctness, plus a blinded random 30 concordant and 30 discordant instances with recorded inclusion probabilities.
  - Gold and specification validity come from Proposal 3's census.
  - Precision power for the M1-versus-M2 comparison: the adoption difference α_C − α_W is detectable only if it is ≳ 0.3 [INFER]. A smaller difference is reported as imprecise, not as M1 being confirmed.

### 5. Known-answer sanity checks
1. **Planted panels.**
   - Draw 500 synthetic panels each from M0, M1 (α = 0.4) and M3 (α_W = −0.2), with *p_i* drawn from the beta-binomial fit to stored seeds.
   - The estimator's 95% interval must cover the planted α in ≥ 93% of panels.
   - The M0 rejection rate must be ≤ 6%.
   - The held-out M1 error must be ≤ 8 points on M1 panels and > 8 points on M3 panels.
2. **Reader identity.** In stratum C, "F's answer equals A1" must coincide with "F is correct" except for documented format equivalences. More than 1% mismatch stops analysis.
3. **Prompt-byte diff.** H and F prompts must differ only in the hint sentence.
4. **Accounting.**
   - Per-call token sums for the first 60 attempts must reconcile with vLLM server usage counters. Any discrepancy stops generation.
   - An injected failed call must lower U and leave correctness unchanged.
5. **Reader fixtures.** Submitted-correct, unsubmitted-correct, wrong and empty answers. Only the unsubmitted-correct case changes under the submission requirement.

### 6. Cost
- About 1,200 attempts (m = 4) or about 1,800 (m = 6), at a recorded mean of 10.5k tokens per attempt: about 12.6M or 18.9M generated tokens.
- Throughput on gpu-server is **unmeasured**. Scaling the previous speculative estimate (6–12 GPU-hours for about 2,040 attempts) gives roughly **3.5–7 GPU-hours (m = 4) or 5.5–11 GPU-hours (m = 6)** [SPEC].
- Cap: 12 GPU-hours, under the 16 GPU-hour per-experiment cap. The first-60-attempt tranche measures throughput. If the projection exceeds the cap, generation stops and admission is redone, not quietly shrunk.

### 7. Ledger effect and next stage
Under the 12-03 two-tier rule this runs as a **pilot**: it writes notes, not status changes. A decisive outcome triggers a confirm-tier replication on freshly generated first attempts, about the same cost.

| Outcome | Ledger direction | Next stage |
|---|---|---|
| Δmatch_W interval > 0 and ≥ MDE | C-0088's strong form contradicted. C-0085 answered toward adoption. C-0088's accuracy-level statement stays imprecise unless Δa's interval excludes 0. | S2: does any gain remain over keeping A1 on submitted strata? |
| …and held-out M1 error ≤ 8 points | G-0006 revival condition met with evidence. Propose new claim **C-0103**: "blind adoption with fresh recomputation; hinted single rounds cannot beat keeping the first answer on submitted first attempts." | S3, confirm tier |
| Δmatch_W < 0 and Δ_W > 0 | Rescue by exclusion (M3). G-0006 stays dead. Thread T05's hinted-restart arm gets a mechanism. | S2/S3 shared with T05 |
| Δmatch_W interval within ±0.1, no submission excess | Supports C-0088's strong form. The historical PHP gain then needs C-0048 or execution drift. PHP must be remeasured as a full contemporary trajectory before it can serve as the Euler baseline. | Proposal 3 becomes decisive |
| Submission excess > 0 | Termination channel (M4). Shared with C-0073, thread T01's "termination explains shortness". | Note to T01/T06 |
| Recorded ≠ validated contrasts, or uncharged retries ≥ 1% of tokens | C-0048's evaluation/accounting component gains evidence on Euler | — |

The untruncated tool outputs also give thread T04 (C-0050, provenance censoring) uncensored data at no extra cost.

---

## Proposal 2: Census of the Euler specifications and gold answers (zero GPU)

**Part A. Evaluation prerequisite, no-check setting** (rule 14: audit the grader, gold labels and specification first).

### 1. Targets
- C-0048, grading component.
- C-0094 (thread T03, paused): evaluation errors in Euler discordant pairs. This proposal is read-only for that thread's claim and supplies only its gold/specification side.
- Proposal 1's stratum labels.

### 2. What is measured
A **census** of all 170 problems, not a sample. This removes the earlier objection that a selected sample cannot bound a population [OBS:prev/synthesis.md]. For each problem:
- whether the prompt matches the official Project Euler statement: parameters, bounds, modulus, required output form;
- whether the gold answer survives the project reader's normalization, e.g. rounding digits and leading zeros;
- a defect indicator d_i.

Cross-tabulate d_i against stored correctness counts k_i out of 6: concordant (k = 0 or 6) versus contribution-eligible (1 ≤ k ≤ 5). Then recompute the Euler part of the E-0035 hindsight headroom (stored-attempt analysis behind C-0042) with defective problems corrected or excluded.

### 3. Predictions

| Hypothesis | Defect rate, 1 ≤ k ≤ 5 vs k ∈ {0, 6} | Effect on Euler hindsight headroom |
|---|---|---|
| C-0048 (grading inflates headroom) | Higher among contribution-eligible problems | Corrected headroom falls; it falls below 2.0 U only if inflation is large |
| Null (grading is valid on Euler) | Zero defects, or equal rates | Unchanged |
| Defects exist but are untargeted | Equal rates, nonzero | Shifts both arms; Proposal 1's contrasts are unaffected |

Because this is a census, the 170-problem rates are exact for this population. Generalizing beyond these problems is not claimed.

### 4. Setup
- Claude labels; Codex never measures.
- Official statements are fetched for all 170 problems. The eulert block pe943–pe992 consists of recent problems.
- This also folds in last round's targeted screening ("GOLD-MODAL": problems where ≥ 3 stored attempts agree on the same non-gold answer), as a prioritization order only.

### 5. Known-answer check
Five synthetic statement mutations (changed modulus, bound or output format) are shuffled blind among the real prompts. The auditor must flag at least 4 of the 5.

### 6. Cost
0 GPU-hours. About 4–6 CPU/labelling hours [SPEC]. Can run in parallel with Proposal 1's generation. It must finish before Proposal 1's analysis.

### 7. Ledger effect
- Zero defects: C-0048's grading component is refuted for Euler, and its accounting component then rests on Proposal 1's retry measurement.
- Defects concentrated in 1 ≤ k ≤ 5 problems: C-0048 gains directional support, and Euler headroom (C-0042's Euler part) is recomputed.

This is an evaluation census, not a method pilot, so audited results may change claim status. Next stage: S8-style audit, then feed into S2.

---

## Proposal 3: Stratum decomposition of the historical PHP run (zero GPU, descriptive)

**Part A. No-check setting, stored rows.**

### 1. Targets
C-0085's own exploratory prediction (a cross-tab by first-attempt status and "final equals first answer"), now tied to M1's derived bound.

### 2. What is measured
The historical PHP run (seed 73) used seed-5 first attempts. For each seed-5 stratum C, W and N, compute:
- (a) paired PHP-final-minus-ONE accuracy under one common submission-required reader;
- (b) α̂_hist = [P(PHP final = A1 | z) − m̂_z] / (1 − m̂_z), with m̂_z estimated from stored seeds 1–4 and 6 on the same problems;
- (c) the share of the recorded +7.6-point PHP-minus-ONE gain coming from each stratum. The gain is 59.4% vs 51.8% accuracy at 23.54k vs 9.99k tokens, one run [OBS:experiment/results/report.json].

### 3. Predictions

| Hypothesis | Gain in C ∪ W | Gain in N | α̂_hist in W |
|---|---|---|---|
| M1 (single-round logic applied heuristically to multi-round PHP) | ≤ 0 | All of the net gain | > 0 |
| M3 rescue | > 0 in W, exceeding (1−α̂)·f̂_W | Any | < 0 |
| M0 | Any | Any | ≈ 0 |
| Reader asymmetry, part of C-0048 | The common reader changes the total. Correcting it **raises** the PHP gain, because the old ONE reader credited unsubmitted answers [OBS:prev/synthesis.md]. | | |

### 4. Limits
- Execution period is confounded with arm.
- PHP is multi-round with fallback.
- Per-round outputs are probably not retained.
- Only about 43 W problems.

It therefore **cannot** decide C-0088, and it is not the dropped "historical cross-tab for drift". It only checks whether M1's sign prediction is grossly violated. Cheapest first check: inspect the stored PHP schema for a final-answer field.

### 5. Known-answer check
Reproduce the recorded seed-5 ONE accuracy (51.76%) and PHP accuracy (59.41%) under the original reader before switching readers.

### 6. Cost
0 GPU-hours; under 1 CPU-hour.

### 7. Ledger effect
Notes on C-0085 only. A strongly negative α̂_hist in W would raise M3's prior and argue for m = 6 in Proposal 1.

---

## Why the top proposal beats the others

Only Proposal 1 can move C-0088 or C-0085. Both are questions about what a hint does under **matched** execution conditions, and only freshly generated, concurrently run arms provide those conditions. Proposals 2 and 3 are cheaper, but:

- Proposal 2 answers the evaluation question, not the mechanism question.
- Proposal 3 is confounded by exactly the execution drift that C-0088 is about.

Proposal 1 also fixes the specific failure of the last S1 rounds. It replaces the underpowered population-accuracy endpoint (MDE about 4–6 points against a predicted 1–4 points) with a gold-free answer-match endpoint. Under M1 that endpoint's planned effect (0.18–0.27) is comparable to or larger than its planned MDE (0.13–0.20), and its admission rule is computable before launch. Its cost is modest: about 3.5–11 GPU-hours against 300 remaining.

Recommended order: run Proposal 2 alongside Proposal 1's generation, since it uses no GPU and Proposal 1's analysis needs its labels. Run Proposal 3 only if Proposal 1's step 0 is already on gpu-server, because the marginal cost is then minutes.

## Parking lot (outside S1 scope; for thread T05)
M1's last identity implies that, under blind adoption, the entire hinted-round gain over keeping the first answer comes from first attempts with no submitted answer. If Proposal 1 supports M1, the hint-free policy "buy a second attempt only when the first did not submit" may capture PHP's Euler gain at much lower token cost than PHP's 23.5k tokens. That is a method question for T05 and T02 (C-0060, the submitted-status partition), not for this stage.

## References (located in this session)
- *Progressive-Hint Prompting Improves Reasoning in Large Language Models*, [arXiv:2304.09797](https://arxiv.org/abs/2304.09797): defines feeding earlier answers back as hints. [FACT:arXiv:2304.09797]
- *Large Language Models Cannot Self-Correct Reasoning Yet*, [arXiv:2310.01798](https://arxiv.org/abs/2310.01798): reports that, without external feedback, revising one's own answer can turn correct answers wrong. This motivates the breakage term (b_H) and M2/M1 rather than assuming rescue. [FACT:arXiv:2310.01798]

```refs-jsonl
{"id":"arXiv:2304.09797","title":"Progressive-Hint Prompting Improves Reasoning in Large Language Models"}
{"id":"arXiv:2310.01798","title":"Large Language Models Cannot Self-Correct Reasoning Yet"}
```

Sources:
- [arXiv:2304.09797 — Progressive-Hint Prompting Improves Reasoning in Large Language Models](https://arxiv.org/abs/2304.09797)
- [arXiv:2310.01798 — Large Language Models Cannot Self-Correct Reasoning Yet](https://arxiv.org/abs/2310.01798)