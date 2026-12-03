# S3 Synthesis — Iteration 6: competing hypotheses for the headroom–conversion gap

**Target (focus C-0029, C-0034, C-0035, C-0042).** E-0035 shows that the hindsight oracle beats fixed comparators by more than 2 U on all three families, priced with recorded labels and recorded tokens [OBS:E-0035]. No observable-signal policy in the record has yet produced a comparable, audited, fully priced gain. Both candidates try to explain that gap. This synthesis merges what they said. It is not a third opinion. Where I add a reconciling inference of my own, it is marked "synthesizer note".

---

## 1. Convergent

**1.1 The phenomenon and its scope.** Both candidates make three points:
- E-0035 establishes hindsight headroom.
- It does not establish that observable signals can identify the useful attempts.
- It does not establish that every eligible signal fails.

C-0042 keeps its recorded-label, recorded-token scope [OBS:E-0035] [OBS:knowledge/claims.jsonl].

B's per-family headroom, from E-0035's printed values [OBS:E-0035]:

| Family | K=2 | K=3 |
|---|---|---|
| Euler | +7.14 U | +14.30 U |
| OR | +2.85 U | +3.89 U |
| MathConstruct | +6.45 U | +12.32 U |

B's derived quantities, whose arithmetic R1 checked [INFER from OBS:E-0035]:

| Family | Mean cost c̄ | q = P(Y₁=0) | Rescue mass a |
|---|---|---|---|
| Euler | 5.28 U | 0.485 | 0.076 |
| OR | 0.62 U | 0.170 | 0.028 |
| MathConstruct | 2.59 U | 0.198 | 0.067 |

**Correction, required by both reviews.** B said that "every observable-signal policy converted about 2 U or less". That statement is incomplete. C-0032 also records OWN-EF-GJ − ONE = **+2.33 [+1.06, +3.73] U** on MathConstruct (OWN-EF seed pairs 7/8, 9/10, 11/12) [OBS:C-0032]:
- That result is pre-loop and unaudited.
- Its seeds overlap the E-0035 MathConstruct panel (seeds 1–12).
- Structurally it is a token gate followed by a code-running judge.

The gap still holds (2.33 against 6.45 U), but whether it is structural must be judged against the complete record. The other conversion numbers B listed are unchanged [OBS:C-0032] [OBS:C-0015] [OBS:C-0016]:
- PROV2 on Euler: +0.88 to +1.93.
- GATE-J: +2.17 [−0.21, +4.69].
- JUDGE-MC2: −1.70 [−4.05, +0.64].
- CONF-TAIL − PROV2: −0.87 [−3.34, +1.53].
- P-PHP: about +1.

**1.2 Shared mathematical frame.** Let:
- Yⱼ be correctness of attempt j, and c₂ = 0.5·T₂/1000 the price of attempt two;
- g be an acquisition gate measurable with respect to 𝓕₁, the information available before paying for attempt two;
- J be the answer selected after acquisition.

Then:
- matched-cost selection value: W = 100·E[Y_J − Y₁];
- fully priced gain over ONE: ΔU = G = E[g·{100(Y_J − Y₁) − c₂}].

Every purchased attempt is charged, including discarded ones. Per R2, any paid selection or verification stage must also enter the charge. [OBS:candidates/A.md] [OBS:candidates/B.md] [OBS:reviews/R2.md] [INFER]

**1.3 The "difficulty-only" hypothesis (A-H1 ≡ B-H2).** Both candidates propose that trace features identify problem difficulty pᵢ but not which attempt within the problem is correct. Under that premise every trace-only K=2 rule has E[W] = 0 and E[G] = −E[g·c₂] ≤ 0, even though pooled discrimination is positive.

Both cite the same evidence pattern. Pooled free-signal AUROC is 0.77–0.83, against within-pair rates of 0.33–0.62 [OBS:C-0032]. Both name Euler provenance as the main counter-evidence:
- B: at multiplicity m=1, 8.3% vs 2.1% right; +0.016 nats beyond agreement [OBS:E-0018].
- A: incremental provenance prediction [OBS:E-0017/E-0018].

Merged form, with scope set by the reviews:
- **A's joint-independence premise is adopted.** The whole feature vector must be independent of the correctness vector given the problem; marginal Xⱼ ⊥ Yⱼ | pᵢ is not enough (R2).
- **The hypothesis covers only signals not fixed by the failure type**, such as log tokens and tool calls. Finish reason and empty or unsubmitted finals are near-deterministic markers of a wrong answer, so the premise is false a priori for them (R1).

**1.4 Hindsight and information timing (A-H2 ~ B-H1).** Both candidates locate part of the gap in information the oracle uses but a causal policy cannot have when it decides whether to buy attempt two:
- **A (general bound).** Let V = 100(1−Y₁)Y₂ − c₂. Any 𝓕₁-measurable gate achieves at most A_early = E[(E[V|𝓕₁])₊] ≤ E[V₊] = H₂, by conditional Jensen.
- **B (extreme case).** Even a perfect verifier of attempt one must pay c₂ before seeing Y₂. The cost O₂ − CPV₂ = E[(1−Y₁)(1−Y₂)c₂] is avoided only by the oracle. If c₂ does not depend on Y₁, this is ≈ 2.2 / 0.1 / 0.3 U on Euler / OR / MathConstruct [INFER from OBS:E-0035; R1 checked the arithmetic].

Both reviews and A agree that a poorly fitting gate gives a **lower** bound on achievable value, not a ceiling [OBS:candidates/A.md] [OBS:reviews/R1.md] [OBS:reviews/R2.md].

**1.5 Evaluation and cost artifacts (A-H5 ≡ B-H5).** Both propose that recorded correctness, or omitted cost, inflates apparent headroom, concentrated in discordant pairs. Both cite:
- the MathConstruct rows graded right with empty boxed text — 43 rows, per B, confirmed by R1 [OBS:E-0035];
- the earlier evaluation defects: the MathConstruct checker fix moved verifier AUROC from 0.44 to 0.83 [OBS:E-0004], and OR had 20/40 defects [OBS:E-0006].

Both say a grading audit must precede attributing any gain (rule 14).

**1.6 Stored-row constraints.** Both candidates make the same three points:
- The E-0035 panels store no logprobs [OBS:~/SJ/POSTECH/nlp/poc/tir_submit.py:147].
- Tool outputs are cut to 300 characters per call [OBS:poc/tir_submit.py:190].
- Confidence results in C-0032 come from other panels, and rule 16 forbids carrying them over to this population.

**1.7 Next measurement.** Both candidates recommend a **0-GPU contrast on stored rows: within-problem (within-pair) selection on the E-0035 panels**, gated by a computed MDE before any confirmatory reading.

---

## 2. Divergent (kept, with the review repairs applied)

### From A

- **A-H3, shared erroneous lineage.** Attempts that share an execution lineage inherit a latent state Z. Then Cov(Y₁,Y₂ | i) = Var(q_iZ | i) > 0, and wrong-answer collisions exceed the independent-lineage rate by Σ_{a wrong} Var(w_iZa | i) [SPEC/INFER]. Review limits:
  - It cannot be tested on the E-0035 panels, which are independent S0 seeds; it needs new generation (R1).
  - It bears mainly on agreement selectors at K ≥ 3 (ASC-2), not on the K=2 gap (R1).
  - It needs a stated effect size before any power gate (R2).
  - Its only evidence is E-0019's selected OEIS panel, which identifies no lineage [OBS:C-0019].
- **A-H4, censored provenance.** Recorded support is P = S·B, with B ~ Bernoulli(q) independent within a stratum. Then Cov(P,Y) = q·Cov(S,Y): the support–correctness covariance shrinks in proportion to the retention probability. **R1 correction:** A said latent support is unidentified without complete logs, which is too strong. The producer stores the executed `codes`, cut to 3,000 characters per call [OBS:poc/tir_submit.py:147,190]. Re-running them on CPU gives a partial check, limited by that cut and by session-state dependence.
- **A-H6, drift between execution states.** Features may identify a stronger seed block, recipe or continuation state rather than a better attempt. If P(Y=1 | i,b,X) = p_ib, selection value within a matched state (i,b) is zero, while selection across states can gain 100(p_iB − p_iA). **R2 repair:** the prediction is kept as "the value disappears within matched states". "Fails on held-out states" becomes a separate hypothesis, because a state-identifying feature can transfer. This links to C-0038, which is still open.
- **A's reading rules.** Correcting a fixed policy, Δ̃U − ΔU = 100·E[e_π − e_b] + 0.5·E[m_π − m_b], differs from re-maximising the oracle after correction, which must be recomputed. An unweighted defect fraction cannot bound the correction (R2 endorsed both).

### From B

- **B-H3, inverted-U acquisition value.** Assume a selector with within-pair accuracy r and acquisition cost c_A. Buying attempt two on problem i is then worth 100·pᵢ(1−pᵢ)(2r−1) − c_A, which is inverted-U in pᵢ, while difficulty is U-shaped [OBS:E-0012]. Monotone difficulty gates therefore spend on unrescuable p≈0 problems. B's break-even bands, checked by R1:
  - p ∈ (0.09, 0.91) for MathConstruct GATE-J (r ≈ 0.76, c_A ≈ 4.2 U);
  - p ∈ (0.27, 0.73) for a judge on Euler (c_A ≈ 10 U);
  - supporting record: GATE-J bought on 57% of first attempts at 2.07× ONE's tokens [OBS:PREREG_DIFF.md L1896].

  Review caveats:
  - The expression assumes conditionally independent attempts, symmetric selection accuracy and the stated cost model (R2).
  - "Rescue rate" must be kept separate from unconditional rescue mass (R2).
  - The mechanism is published. arXiv:2611.06372, "Give Up to Get More: Priors, Not Policies, Govern Test-Time Compute Allocation", states an inverted-U optimal static allocation and that the best rule captures at most 13% on hard workloads, even given true pass rates [FACT:arXiv:2611.06372]. This is in the abstract and introduction; B's "conclusion section" location is unconfirmed (R1). That paper assumes **no verifier**, so it is an analogue (R1). Its "13%" concerns the best published difficulty-proportional rule, not arbitrary allocation (R2).
  - The project already derived the same inverted-U marginal value in E-0012, so there is a duplication risk (R1).
  - E-0012's U-shaped plain beta-binomial stands, but ZIBB vs BB is not distinguishable [OBS:C-0012].
- **B-H4, visible vs silent errors.**
  - A wrong attempt is **visible (V)**: unsubmitted, empty or unparseable final, truncated, or unprinted by its own code.
  - Or it is **silent (S)**: a normal-length, executed, printed, submitted wrong answer.

  Traces separate V from correct attempts; S attempts are indistinguishable from correct ones. With v = P(V | Y₁=0), trace-gate TPR ≤ v + f(1−v), and G ≤ v·q·(100ρ_V − c̄_V) plus a false-positive term. Evidence:
  - On Euler, uncomputed answers are 24% right vs 74% for computed ones; on OR only 3.7% of answers are uncomputed [OBS:E-0017].
  - SUBMIT-F cut unparseable finals from 56 to 18 [OBS:PREREG_DIFF.md L1924].

  Required repairs:
  - **Attribution fix.** The quote "errors sit in the encoding of the statement" [L2141] is about **MathConstraint and OR**, not MathConstruct (R1, R2).
  - **Circular test removed.** B's M2 defined strata by whether the *wrong member* is visible, then tested signals within them. R2 rates this fatal: conditioning on the wrong member can manufacture discrimination. R1 adds that finish and provenance define V, so they pick correctly by construction. The repaired test has two parts. Strata must be defined from both members' features without reference to correctness. The silent-error claim is tested only with signals outside the V definition, such as log tokens and calls, on pairs where neither member is visibly failed [SPEC; repair per R1/R2].
  - **Threshold dropped.** "≥ 0.8 in V" was asserted, not derived (R1, R2).
  - **Contamination.** V labels inherit the over-count of "unprinted" answers caused by the 300-character cut (B; ties to A-H4).
- **B-H6, confident-wrong latent mode.** Each attempt is drawn from a compute mode or a recall/shortcut mode. Shortcut attempts make fewer calls, are more confident, and are more often wrong, so naive effort and confidence signals point the wrong way within a problem.
  - For: lowest-group confidence picks the right attempt in 0.33 of pairs on Euler (24 pairs) and MathConstruct (42 pairs); answer-token logprob AUROC is 0.437 and 0.378 [OBS:C-0032, PREREG_DIFF.md L1907].
  - Against: Euler tail confidence is 0.70–0.79, and "shorter is right" is 0.53–0.62, not reversed [OBS:C-0032, L1874–1880]. These are small samples from other panels (rule 16).
  - Review limits: on stored rows only the "more calls = right" prediction is testable; the logprob component needs new generation (R1). B's prose joined the falsifiers with "or" and its claim with "and" (R2). Because the mechanism predicts both components, failure of either contradicts it, so "or" is used below [INFER].
  - DeepConf, which defines tail confidence, is arXiv:2508.15260, "Deep Think with Confidence" [FACT:arXiv:2508.15260].
- **B's discrimination tools R1 rated useful:**
  - M3: G_band(r) from a leave-pair-out p̂.
  - M4: an exact count of **discordant pairs with the same normalised answer**, a cheap test of whether grades are a function of the answer.
  - B's H5 attenuation, r_obs = 0.5 + (1−2δ_d)(r* − 0.5), is kept only conditionally: it needs an explicit noise model, since defects can create, remove or reverse discordance (R2).

---

## 3. Conflicts (not resolved by argument)

| # | Conflict | Positions | Cheapest resolving action and cost |
|---|---|---|---|
| K1 | Can the causal ceiling be computed now? | **A:** testing the ceiling needs a justified information model or a finite, prespecified partition of 𝓕₁. **B:** computes CPV₂ − ONE ≈ 5.0 / 2.7 / 6.2 U directly. **R2:** B's CPV is the value of an always-continue policy, not a ceiling (rated fatal). **R1:** it is an accounting identity to adopt as the estimand correction. | Compute exactly from stored rows: O₂ − CPV₂ = E[(1−Y₁)(1−Y₂)c₂], CPV₂, CPV₃ − ASC-2, and the 𝓕₁ ceiling for one prespecified finite partition. **0 GPU-h, CPU-minutes.** *Synthesizer note [INFER]:* the two positions apply to different 𝓕₁. If 𝓕₁ = σ(Y₁) alone, pooled per family, the optimal gate is constant on {Y₁=0}, so the ceiling equals max(0, CPV₂ − ONE). With any richer 𝓕₁ it lies between that value and H₂. B's numbers are therefore a lower bound on the perfect-verifier ceiling, not proof that the rest is unreachable. |
| K2 | Is "difficulty-only" universal at K=2? | **B:** "no trace-only policy can work at K=2". **A:** Euler evidence prevents a blanket conclusion; the premise must be joint, not marginal. | Per-signal within-pair rates on the E-0035 panels, restricted to the in-scope signals (M2). **0 GPU-h.** The universal form is dropped (§4); the scoped form is tested. |
| K3 | Which measurement comes first? | **A:** one frozen recorded signal against an agreement-only comparator, stratified by execution state and support retention. **B:** M2 over all stored free signals stratified V/S, plus M1. **R1** prefers B; **R2** prefers A. | Preflight counts per family: mixed-outcome problems, different-answer discordant pairs, feature-defined stratum sizes. Then a calibration-split estimate of s_D for each contrast. **0 GPU-h, CPU-minutes.** No vote decides this. |
| K4 | Power | **B:** illustrative MDE ≈ 0.16 (Euler, about 50 mixed problems) and ≈ 0.065 (OR, about 300), with s_D ≈ 0.4 assumed [SPEC]. **A:** MDE unknown; oracle variance cannot stand in. | The same preflight as K3, with a multiplicity adjustment over the signals tested. B's numbers stay illustrations, not a passed gate (R2). |
| K5 | Euler audit priority | **B:** H5 low on Euler (exact-number grading). **A:** high as a validity concern on every family. | Include Euler in the blinded audit sample (prior synthesis already refused to exempt Euler). Within B's estimated **~8 h of Claude labelling, 0 GPU-h**. |
| K6 | Prior on difficulty-only for MathConstruct | **B:** medium, while citing "shorter is right" at 0.621 on 248 pairs as evidence against. **R1:** that interval probably excludes 0.5, but it was measured on OWN-E, a different panel. | Recompute the rate on the E-0035 MathConstruct panel inside M2. **0 GPU-h.** |

---

## 4. Dropped

| Item | Source | Reason |
|---|---|---|
| B-H1 as a *competing hypothesis*, with its falsifier "CPV > 4 U on all families" | B | R1: an accounting identity, and B's own OR estimate (≈ 2.7 U) already fails the falsifier. R2 (fatal): an always-continue value labelled as the ceiling. Its arithmetic survives as estimand bounds (§1.4, K1). |
| "OR leaves the K=2 conversion agenda" | B | R2: does not follow, because the true ceiling can exceed always-continue (K1). |
| B-H2's universal impossibility, and "C-0035 false for traces, C-0034 structurally true" | B | R2 (fatal): marginal independence does not give the joint cancellation, and a null for the listed signals does not falsify C-0035's broader scoped claim. R1: false a priori for finish and empty-final. The scoped form survives in §1.3. |
| M2 stratified by the wrong member's visibility | B | R2 (fatal): outcome-dependent conditioning manufactures discrimination. R1: circular for the V-defining signals. Replaced by the feature-defined repair (§2). |
| "≥ 0.8 within V" threshold | B | Not derived from the model (R1, R2). |
| B's numeric MDEs as a gate | B | Assumed variance; illustrations only (R2; rule 11). |
| "Errors sit in the encoding of the statement" as MathConstruct evidence | B | Misattributed; L2141 concerns MathConstraint and OR (R1, R2). |
| The "conclusion section" locator for arXiv:2611.06372 | B | Unconfirmed; the content is in the abstract and introduction (R1). The citation itself is verified and kept. |
| "Without complete logs, latent support remains unidentified" | A | Too strong; re-running the stored `codes` on CPU gives a partial check (R1). |
| A-H6 "fails on held-out states" as part of the core prediction | A | Does not follow from within-state independence (R2); kept only as an additional hypothesis. |
| A's recommended measurement as stated | A | Underspecified: no signal, tie rule or strata named (R1, R2). At K=2, "beyond agreement" reduces to selection on different-answer pairs, and a provenance static-W arm would repeat parked C-0043 (R1). Merged into the §5 measurement. |
| Non-predictive cells in A's table ("Unrestricted", "Null persists") as discriminating outcomes | A | They predict nothing a measurement could contradict (R1). Kept in §5's table only as "—". |

No graveyard item is revived; G-0007 stays binding because no mechanism here predicts ≥ 5 U for P-PHP. No fabricated citations were found by either review.

---

## 5. Ranked shortlist

### Hypotheses (ranked by discriminability on stored rows × prior × bearing on the target)

1. **H-a, difficulty-only (C-0044, both).** It is the null every conversion claim must beat. 0-GPU testable. Prior medium overall, lower on Euler.
2. **H-d, visible vs silent errors (C-0047, B).** High prior (B). It gives a computable bound on trace-only conversion once the stratification is repaired.
3. **H-e, evaluation and cost artifacts (C-0048, both).** A mandatory gate under rule 14. High as a validity concern; unknown as a full explanation.
4. **H-b, information timing (C-0045, both).** M1 settles its accounting part exactly at no GPU cost and resets the estimand for every later contrast.
5. **H-c, inverted-U band (C-0046, B).** Medium–high prior, with a known novelty and duplication risk (arXiv:2611.06372; E-0012).
6. **H-h, execution-state drift (C-0051, A).** Testable with seed blocks; tied to open C-0038.
7. **H-g, censored provenance (C-0050, A).** Partial CPU check available; the mechanism exists, its size is unmeasured.
8. **H-f, confident-wrong mode (C-0049, B).** Low–medium prior. Only "more calls = right" is testable on stored rows.
9. **H-i, shared lineage (C-0052, A).** Needs new generation and bears weakly on the K=2 gap.

### Discrimination table

Cells are conditional predictions, not observations. "—" means the hypothesis makes no prediction for that measurement.

The candidate measurements:
- **M1** exact ceiling decomposition (O_K − CPV_K, plus a prespecified 𝓕₁-partition ceiling). 0 GPU.
- **M2** per-signal within-pair selection rate on different-answer discordant pairs, with feature-defined strata and in-scope signals. 0 GPU.
- **M3** G_band(r), plus conditional rescue rate against leave-pair-out p̂. 0 GPU.
- **M4** blinded validity audit, same-answer discordant count, and cost reconciliation. 0 GPU, ~8 h labelling.
- **M5** selection value within vs across matched seed blocks. 0 GPU.
- **M6** CPU re-execution of stored `codes` for recorded-unsupported answers. 0 GPU.
- **M7** new S0 attempts with logprobs stored. ≈ 4–8 GPU-h [SPEC].
- **M8** same-lineage vs independent-lineage regeneration. GPU, cost unknown.

| Hyp. | M1 | M2 | M3 | M4 | M5 | M6 | M7 | M8 |
|---|---|---|---|---|---|---|---|---|
| H-a difficulty | no constraint | 0.5 for every in-scope signal, all strata | trace G ≈ −π·c̄ | not enriched | null within and across states | no restoration | tail conf. ≈ 0.5 on OR/MC | — |
| H-b timing | O₂−CPV₂ ≈ 2.2 Euler, ≤ 0.4 OR/MC; A_early(𝓕₁ ∌ Y₁) < 2 < H₂ | terminal selection > 0.5 | — | gap persists after correction | gap persists within state | — | — | — |
| H-c band | — | any | rescue rate inverted-U in p̂; G_band(0.76) < 2 on ≥ 1 family | — | — | — | — | — |
| H-d vis./silent | — | V-indicator > 0.5 on V-mixed pairs; non-V signals ≈ 0.5 on neither-V pairs | — | silent errors confirmed genuine | — | some "unprinted" reclassified | conf. ≈ 0.5 on silent pairs | — |
| H-e artifacts | apparent gap may shrink | attenuated toward 0.5 | — | same-answer discordant > 0; δ_d ≫ δ_c; correction removes margin | — | — | — | — |
| H-f conf.-wrong | — | "more calls = right" > 0.5, mainly silent pairs | — | — | — | — | lowest-group and answer logprob < 0.5 | — |
| H-g censoring | — | provenance contrast weakened | — | — | effect follows retention | support found in some recorded negatives; cov. ∝ q | — | — |
| H-h drift | — | pooled may mislead | — | — | cross-state gain vanishes within state | — | — | — |
| H-i lineage | — | may stay weak despite agreement | — | wrong collisions persist | — | — | — | shared-state wrong-collision excess > 0 |

**Best measurement per GPU-hour: M2, computed in the same pass as M1** (both candidates converge on stored-row within-pair selection; B names it explicitly). It costs 0 GPU-h and separates H-a, H-d, H-e, H-f and H-h, and M1 settles H-b's accounting component. Conditions:
- Restrict to different-answer discordant pairs (R1).
- Use only feature-defined strata (R2).
- Count a provenance rate only as a component diagnostic, not as a rerun of parked C-0043.
- Report accuracy, total charged ktokens, U, finish reasons, generation truncation, tool-output truncation, provenance and failure kinds. Logprobs are unavailable on these panels and must not be borrowed from others.

**Gate before running (rule 11).** The preflight counts and calibration-split s_D for each signal contrast (K3/K4) come first, with a multiplicity adjustment. If MDE > the plausible effect for a cell, that cell is reported as underpowered and redesigned, never run as a null. Outcomes are labelled under rule 15: infeasible (missing fields or strata), falsified (powered CI contradicts), or imprecise (CI spans both readings).

**M4 runs alongside as the rule-14 gate.** It labels rather than discriminates mechanisms, but no gain is attributed without it. M7 and M8 are deferred unless M2 leaves H-d vs H-f open on silent pairs, or K≥3 agreement becomes the target.

---

## 6. Knowledge updates

```claims-jsonl
{"op":"add","id":"C-0044","kind":"hypothesis","statement":"Difficulty-only signals: for stored free trace signals not defined by the failure type (log tokens, tool calls; provenance only where it does not define a stratum), the joint feature vector of a K=2 attempt pair is independent of the correctness vector given the problem, so pooled discrimination reflects difficulty and every trace-only K=2 gate/selector has E[W]=0 and E[G]=-E[g*c2]<=0.","status":"hypothesized","evidence":[{"type":"log","ref":"~/SJ/POSTECH/nlp/docs/prereg/PREREG_DIFF.md"}],"parents":["C-0029","C-0032","C-0034","C-0035"],"predictions":["Problem-clustered within-pair selection rate = 0.5 for each in-scope signal on different-answer discordant pairs of the E-0035 panels, in every feature-defined stratum","Any K=2 trace-only gate realises G approximately -pi*c_bar_acquired"],"falsified_by":"A powered problem-clustered within-pair CI for an in-scope signal excludes 0.5 on that family, with validated labels and execution state controlled. A null for the listed signals does not falsify C-0035's broader claim; finish/empty-final are out of scope (a priori dependent).","source":"both"}
{"op":"add","id":"C-0045","kind":"hypothesis","statement":"Information timing: part of E-0035 hindsight headroom uses information unavailable before paying for attempt two; with V=100(1-Y1)Y2-c2, any F1-measurable gate gains at most A_early=E[(E[V|F1])_+] <= E[V_+]=H_2, and the oracle avoids c2 on double failures by hindsight.","status":"hypothesized","evidence":[{"type":"experiment","ref":"E-0035"}],"parents":["C-0042"],"predictions":["Exact stored-row O_2 - CPV_2 = E[(1-Y1)(1-Y2)c2], approximately 2.2 U Euler and <= 0.4 U OR/MathConstruct if c2 does not depend on Y1 (B, from rounded E-0035 values)","CPV_2 - ONE (approx. 5.0/2.7/6.2 U) is a lower bound on the perfect-verifier causal ceiling, which is itself bounded by H_2","For F1 excluding Y1 (stored-trace information), A_early < 2 < H_2 while terminal matched-cost selection value is positive (A)"],"falsified_by":"A valid F1-measurable gate with F1 excluding Y1 achieves >= 2 U over ONE, or a powered terminal-selection contrast excludes meaningful terminal information. B's accounting component is an identity to be computed, not falsified.","source":"both"}
{"op":"add","id":"C-0046","kind":"hypothesis","statement":"Under conditionally independent attempts, symmetric within-pair selector accuracy r and acquisition cost c_A, acquisition value 100 p(1-p)(2r-1) - c_A is inverted-U in problem solve rate p while difficulty is U-shaped, so difficulty-based gates spend on unrescuable problems and are bounded by G_band(r)=E[(100 p(1-p)(2r-1)-c_A)^+].","status":"hypothesized","evidence":[{"type":"experiment","ref":"E-0012"},{"type":"citation","ref":"arXiv:2611.06372"}],"parents":["C-0035","C-0042"],"predictions":["Break-even bands p in (0.09,0.91) for MathConstruct GATE-J (r~0.76, c_A~4.2 U) and p in (0.27,0.73) for an Euler judge (c_A~10 U)","Success conditional on first failure among acquisitions is inverted-U in leave-pair-out p_hat; G_band(0.76) < 2 U on at least one family"],"falsified_by":"Conditional rescue rate monotone in p_hat, or G_band on stored rows exceeds observed GATE-J by several U with the excess in low-p_hat problems.","source":"B"}
{"op":"add","id":"C-0047","kind":"hypothesis","statement":"Trace signals separate only visibly failed attempts (unsubmitted, empty/unparseable, truncated, unprinted) from correct ones; silent wrong attempts are trace-indistinguishable from correct ones, so trace-only conversion is bounded by v*q*(100*rho_V - c_bar_V) plus a false-positive term, with v the visible fraction of first-attempt errors.","status":"hypothesized","evidence":[{"type":"experiment","ref":"E-0017"}],"parents":["C-0029","C-0035"],"predictions":["With strata defined from both members' features without reference to correctness: signals outside the V definition (log tokens, calls) select at about 0.5 on discordant pairs where neither member is visibly failed","OR shows the smallest visible stratum and least trace conversion"],"falsified_by":"A powered CI for a signal outside the V definition excludes 0.5 on discordant pairs where neither member is visibly failed. V labels inherit the 300-character output truncation and must be reported with that bias.","source":"B"}
{"op":"add","id":"C-0048","kind":"hypothesis","statement":"Evaluation and cost artifacts (recorded correctness differing from specification-valid correctness, grades not a function of the answer, or unequally omitted costs) concentrate in discordant pairs and inflate apparent convertible headroom; the oracle must be recomputed after correction.","status":"hypothesized","evidence":[{"type":"experiment","ref":"E-0004"},{"type":"experiment","ref":"E-0006"},{"type":"experiment","ref":"E-0035"}],"parents":["C-0042"],"predictions":["Discordant pairs with identical normalised answers exist, or the blinded audit defect rate is higher in discordant than concordant pairs (B)","For a frozen contrast, corrected minus recorded Delta U = 100E[e_pi-e_b]+0.5E[m_pi-m_b], large enough to remove the 2.0 U margin in affected cells (A)"],"falsified_by":"Zero same-answer discordant pairs and discordant defect rate <= concordant rate; and a contribution-weighted audit with reconciled accounting bounds the correction below the margin, leaving corrected headroom > 2 U. Unweighted defect fractions cannot decide this.","source":"both"}
{"op":"add","id":"C-0049","kind":"hypothesis","statement":"Wrong attempts arise partly from a latent confident shortcut mode (fewer tool calls, higher answer confidence), making effort and confidence signals anti-informative within problems.","status":"hypothesized","evidence":[{"type":"log","ref":"~/SJ/POSTECH/nlp/docs/prereg/PREREG_DIFF.md"}],"parents":["C-0029","C-0035"],"predictions":["On discordant pairs of the E-0035 panels, more calls = right at a rate > 0.5, concentrated where neither member is visibly failed","On a logprob-stored panel of the same population, lowest-group confidence selects at < 0.5"],"falsified_by":"Within-pair rate of more-calls-right <= 0.5 on stored rows, or lowest-group confidence >= 0.5 on a logprob-stored panel of the same population (the latter requires new generation).","source":"B"}
{"op":"add","id":"C-0050","kind":"hypothesis","statement":"Stored provenance is a censored measurement of execution support: recorded support P=S*B with retention B~Bernoulli(q) independent within a stratum, so Cov(P,Y)=q*Cov(S,Y) and provenance effects are attenuated where tool output was truncated.","status":"hypothesized","evidence":[{"type":"log","ref":"~/SJ/POSTECH/nlp/poc/tir_submit.py"}],"parents":["C-0017","C-0029"],"predictions":["CPU re-execution of stored codes reveals support among some recorded-unsupported answers","Support-correctness covariance is larger where retention is complete"],"falsified_by":"Re-execution of stored codes finds no missed support, or a powered validation sample contradicts the attenuation model. Partial only: codes are stored cut to 3,000 characters and depend on session state.","source":"A"}
{"op":"add","id":"C-0051","kind":"hypothesis","statement":"Apparent signal value comes from execution-state drift: features identify a stronger seed block, recipe or continuation state rather than an attempt-specific correctness advantage, so with P(Y=1|i,b,X)=p_ib selection value is zero within matched state (i,b).","status":"hypothesized","evidence":[],"parents":["C-0032","C-0038"],"predictions":["Selection value positive across states vanishes within matched seed blocks"],"falsified_by":"Positive, validated within-state selection value on matched seed blocks. Failure to transfer to held-out states is a separate hypothesis, not implied by this one.","source":"A"}
{"op":"add","id":"C-0052","kind":"hypothesis","statement":"Attempts sharing an execution lineage inherit a latent reasoning state Z, so Cov(Y1,Y2|i)=Var(q_iZ|i)>0 and wrong-answer collisions exceed independent-lineage collisions by sum over wrong a of Var(w_iZa|i), making agreement misleading.","status":"hypothesized","evidence":[{"type":"experiment","ref":"E-0019"}],"parents":["C-0029"],"predictions":["Same-lineage pairs show excess wrong-answer agreement over matched independent-lineage pairs beyond problem difficulty"],"falsified_by":"Adequately powered provenance-matched comparisons exclude a prespecified positive covariance and wrong-collision excess. Not testable on the E-0035 independent-seed panels; requires new generation and a stated effect size; bears mainly on K>=3 agreement selectors.","source":"A"}
{"op":"update","id":"C-0029","status":"open","notes":"Iter 6 S3: competing explanations C-0044..C-0052. At K=2, 'beyond agreement' reduces to selection on different-answer pairs (R1). OWN-EF-GJ - ONE +2.33 [+1.06,+3.73] on MathConstruct (C-0032, unaudited, overlapping seeds) belongs in any statement of the conversion record. G-0007 remains binding."}
```

```refs-jsonl
{"id":"arXiv:2611.06372","title":"Give Up to Get More: Priors, Not Policies, Govern Test-Time Compute Allocation"}
{"id":"arXiv:2508.15260","title":"Deep Think with Confidence"}
```

No claim is promoted to supported or refuted, no graveyard entry is added or revived, and no experiment, label or measurement was produced in this synthesis.

## Parking lot
- K=3 agreement as the only within-problem information if H-a holds (ASC-2 already uses it). This is a later-stage question (B).