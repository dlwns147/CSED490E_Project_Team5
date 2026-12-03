# Synthesis — iteration 6, Stage S3 (competing hypotheses)

This revision fixes all five issues in `check_feedback.md`:

- **A's sign convention restored (C-0048).** In A, plain Y is validated correctness and a tilde marks the recorded value. The correction identity therefore gives recorded ΔU minus corrected ΔU.
- **B's hindsight identity carries the positive-part term (C-0045).** The approximation (q−a)·c̄ now requires that the mean cost of the second attempt on double-failure rows equals c̄. Independence of c₂ from Y₁ is not enough.
- **B's rescue-rate prediction corrected (C-0046).** Only the unconditional rescue mass is inverted-U. P(Y₂=1 | Y₁=0, p) = p rises with p.
- **A's assumptions restored (C-0044).** These are conditional exchangeability with equal conditional success probabilities, plus joint feature–correctness independence. The conclusion is limited to the declared feature set.
- **A's falsifier limited (C-0050).** It now counts only demonstrably complete, faithful replays or logs. An unsuccessful or incomplete replay leaves censoring unidentified.

**Notation (A's frame, used throughout).**
- Yⱼ is the validated correctness of attempt j.
- c₂ = 0.5·T₂/1000, where T₂ is all-stage generated tokens; every purchased attempt is charged.
- 𝓕₁ is the information available before attempt two is bought.
- V = 100(1−Y₁)Y₂ − c₂.
- H₂ = O₂ − ONE = E[V₊] = E[(1−Y₁)Y₂(100−c₂)₊]. This matches `headroom.py`'s prefix hindsight oracle. [OBS:candidates/A.md] [OBS:reviews/R1.md] [OBS:prev/synthesis.md]

A's utility equation holds as written for selection on free stored features. Any paid selection or verification stage must be added to the acquisition charge (R2). [OBS:reviews/R2.md]

---

## 1. Convergent

Both candidates support the points below. Their agreement is not evidence.

**1. Target framing.**
- E-0035 / C-0042 establish priced hindsight headroom, using recorded labels and recorded tokens. They do not establish that observable signals can identify the useful attempts. [OBS:E-0035] [OBS:knowledge/claims.jsonl]
- B's printed E-0035 headroom values:

  | Family | K=2 | K=3 |
  |---|---|---|
  | Euler | +7.14 U | +14.30 U |
  | OR | +2.85 U | +3.89 U |
  | MathConstruct | +6.45 U | +12.32 U |

  [OBS:E-0035 via candidates/B.md]
- The conversion record is corrected per R1/R2 (see Dropped). It includes:
  - PROV2: +0.88 to +1.93 U on Euler.
  - GATE-J: +2.17 [−0.21, +4.69] U.
  - JUDGE-MC2: −1.70 [−4.05, +0.64] U.
  - CONF-TAIL − PROV2: −0.87 [−3.34, +1.53] U.
  - OWN-EF-GJ − ONE: **+2.33 [+1.06, +3.73] U** on MathConstruct, OWN-EF seed pairs 7–12. These seeds overlap the E-0035 MathConstruct panel (seeds 1–12).

  [OBS:C-0032] [OBS:reviews/R1.md] [OBS:reviews/R2.md]
- A adds that the record does not show every eligible signal failing either. [OBS:candidates/A.md]

**2. A "difficulty-only" mechanism** (A-H1 ≈ B-H2; merged as C-0044).
- Stored trace features track problem difficulty pᵢ rather than which attempt is correct. Pooled discrimination can then coexist with chance-level within-problem selection, so E[W] = 0 and E[ΔU] = −E[g·c₂] ≤ 0 for rules restricted to those features.
- Both cite the pooled-versus-paired gap in C-0032 (pooled AUROC 0.77–0.83 against within-pair rates 0.33–0.62).
- Both cite Euler provenance (E-0017/E-0018) as evidence against a universal version. [OBS:C-0032] [OBS:E-0017] [OBS:E-0018] [INFER]
- The assumptions are A's, as R2 requires (see C-0044).

**3. An evaluation/cost-artifact mechanism** (A-H5 ≈ B-H5; merged as C-0048).
- Recorded correctness or cost can differ from the valid quantities. Hindsight maximisation can then preferentially select misgraded or undercharged attempts.
- Both cite the 43 MathConstruct rows graded right with empty boxed text, whose bias direction the E-0035 audit leaves unresolved. [OBS:E-0035]
- Both cite the earlier OR and MathConstruct grading defects. [OBS:E-0004] [OBS:E-0006]
- Rule 14 makes this a gate before any gain is attributed.

**4. Hindsight versus decision-time information** (A-H2 general bound; B-H1 specific decomposition).
- Both note that the oracle uses Y₂, which no policy has when it decides whether to buy attempt two. Part of H₂ is therefore not a target any 𝓕₁-measurable policy can reach. [OBS:candidates/A.md] [OBS:candidates/B.md] [INFER]
- Their formal claims differ and stay separate: C-0045 and C-0047.

**5. The 300-character truncation of stored tool output** limits provenance-based measurements. "Answer not printed" is over-counted. [OBS:~/SJ/POSTECH/nlp/poc/tir_submit.py]

**6. No logprobs are stored on the E-0035 panels.** Confidence values in C-0032 come from other panels and cannot be carried over (rule 16). [OBS:poc/tir_submit.py:147 via candidates/B.md, reviews/R1.md] [OBS:candidates/A.md]

**7. Highest-value next measurement.**
- Both name a **0-GPU, within-problem selection contrast on stored same-problem E-0035 pairs**.
- It reports finish reasons, generation truncation, tool-output truncation, execution provenance, failure kinds and fully charged tokens.
- Its detectable effect is **unknown until computed in a preflight**: A requires a contrast-specific s_D; B requires counting mixed-outcome problems first.
- Both propose no method change and no graveyard revival. C-0042 is unchanged; C-0034, C-0035 and C-0043 stay parked. [OBS:candidates/A.md] [OBS:candidates/B.md]

---

## 2. Divergent (single-candidate points that survived review)

### From A

**A1 — Information-timing bound (C-0047).**
- The best gate using only 𝓕₁ earns at most A_early = E[(E[V|𝓕₁])₊] ≤ E[V₊] = H₂, by conditional Jensen.
- The mechanism predicts H₂ > 2 but A_early < 2, with positive terminal matched-cost selection value. The 2-U threshold is the project's useful-effect criterion, not a measurement.
- A fitted gate that performs poorly gives only a **lower** bound on A_early. Testing the ceiling needs a justified information model or a finite, prespecified information partition. [OBS:candidates/A.md] [INFER]
- Both reviews keep this logic as A's distinctive value.
- R1 adds that the most generous case, where 𝓕₁ contains Y₁, can be computed now from stored rows. That is B's decomposition (A1 and B1 are complementary). [OBS:reviews/R1.md] [OBS:reviews/R2.md]

**A2 — Censored provenance (C-0050).**
- Model: latent support S, recorded support P = S·B, with B ~ Bernoulli(q) independent of correctness and support within a stratum. Then Cov(P,Y) = q·Cov(S,Y). [OBS:candidates/A.md] [INFER]
- The producer stores the executed `codes` for each call (up to 3,000 characters each) next to the 300-character `outs`. Re-running them on CPU is therefore a cheaper **partial** check (R1). [OBS:reviews/R1.md]
- The check is partial because longer code is truncated and calls depend on session state. Only a demonstrably complete, faithful replay identifies latent support. An unsuccessful or incomplete replay leaves censoring unidentified. [OBS:reviews/R1.md] [OBS:check_feedback.md]

**A3 — Recipe or session drift (C-0051).**
- Model: P(Y=1 | i, b, X) = p_ib, where b is the execution state.
- Within a state, trace selection has zero expected advantage. Across states, a feature that identifies the stronger state can gain 100(p_iB − p_iA) accuracy points before costs.
- This connects to C-0038, which is still open. [OBS:candidates/A.md] [OBS:knowledge/claims.jsonl]
- Per R2, the prediction is only that selection value **disappears within matched states**. A's "fails on held-out states" does not follow and is kept as a separate, unregistered additional hypothesis. [OBS:reviews/R2.md]

**A4 — Shared reasoning lineage (C-0052).**
- Model: Cov(Y₁,Y₂ | i) = Var(q_iZ | i) > 0, and the excess wrong-answer collision is Σ_wrong a Var(w_iZa | i). [OBS:candidates/A.md] [INFER]
- The evidence is weak. E-0019 is a selected OEIS panel and does not identify lineage. [OBS:C-0019]
- Testing it needs new generation, because the E-0035 panels are independent S0 seeds (R1). It bears mainly on agreement selectors at K≥3, not on the K=2 gap (R1). It also lacks a meaningful magnitude (R2). [OBS:reviews/R1.md] [OBS:reviews/R2.md]

**A5 — Artifact correction identity, in A's own sign convention** (part of C-0048).
- e_π = Ỹ_π − Y_π is recorded minus validated correctness; m_π is the ktokens omitted from the recorded cost.
- Recorded minus corrected ΔU: \(\widetilde{\Delta U}-\Delta U = 100E[e_\pi-e_b] + 0.5E[m_\pi-m_b]\).
- The artifact explanation predicts this quantity is **positive**, concentrated in the disagreements that contribute to the result, and large enough to remove the useful-effect margin.
- Oracle choices must be recomputed after correction, since the fixed-policy identity does not apply to a changed maximiser. An unweighted defect fraction cannot establish the correction. [OBS:candidates/A.md] [OBS:reviews/R2.md]

**A6 — The joint-independence caveat.** The difficulty-only conclusion needs joint independence between the feature vector and the correctness vector, not marginal independence (endorsed by R2). [OBS:candidates/A.md] [OBS:reviews/R2.md]

### From B

**B1 — Decomposition of the K=2 hindsight headroom (C-0045), corrected per R1, R2 and the feedback.**
- AC₂ is the value of the **always-continue** policy: with a perfect verifier of attempt 1, buy attempt 2 if and only if Y₁ = 0. AC₂ − ONE = E[(1−Y₁)(100Y₂ − c₂)].
- AC₂ is a feasible policy whenever 𝓕₁ contains Y₁, so it is a **lower bound** on the best such policy, not a causal ceiling (R2). The best such policy is E[(E[V|𝓕₁])₊].
- Exact identity, with the positive part kept: O₂ − AC₂ = E[(1−Y₁)(1−Y₂)c₂] + E[(1−Y₁)Y₂(c₂−100)₊].
  - The second term vanishes only if no rescued second attempt costs more than 100 U (T₂ > 200 ktok). This must be verified on stored rows, not assumed. [OBS:prev/synthesis.md §4] [OBS:reviews/R2.md] [INFER]
  - O₂ − AC₂ is therefore an **upper bound** on the hindsight-only part of the K=2 headroom for any policy whose 𝓕₁ contains Y₁. [INFER from OBS:reviews/R2.md]
- B's magnitudes are q = P(Y₁=0), a = P(Y₁=0, Y₂=1), and c̄ = pass@1 − U(ONE). The first term is ≈ (q−a)·c̄ **only if** the mean c₂ on double-failure rows equals c̄; independence of c₂ from Y₁ alone does not justify this. [OBS:check_feedback.md] [INFER]
- Under that assumption:

  | Family | ≈ (q−a)·c̄ | ≈ AC₂ − ONE (also needs E[c₂ \| Y₁=0] = c̄) |
  |---|---|---|
  | Euler | 2.2 U | 5.0 U |
  | OR | 0.1 U | 2.7 U |
  | MathConstruct | 0.3 U | 6.2 U |

  R1 checked the arithmetic. B notes that if wrong attempts run longer, the unreachable part is larger. [OBS:candidates/B.md] [OBS:reviews/R1.md]
- R1: this is an estimand correction that every later policy contrast should be measured against, not a competing hypothesis. It is recorded as a hypothesis only about B's **magnitude approximation**. [OBS:reviews/R1.md]

**B2 — Difficulty band (C-0046), assumptions per R2.**
- Assumptions: conditionally independent attempts with success probability pᵢ, a selector with symmetric within-pair accuracy r, and acquisition cost c_A.
- The value of buying attempt 2 on problem i is then 100·pᵢ(1−pᵢ)(2r−1) − c_A, which is inverted-U in p. Problem difficulty is U-shaped (plain beta-binomial fit with b ≈ 0.1–0.3 in E-0012). Gates that use difficulty only are bounded by G_band(r) = E[(100p(1−p)(2r−1) − c_A)₊]. [OBS:E-0012] [INFER]
- Break-even bands (checked by R1):
  - p ∈ (0.09, 0.91) at r ≈ 0.76, c_A ≈ 4.2 U (MathConstruct GATE-J);
  - p ∈ (0.27, 0.73) at c_A ≈ 10 U (Euler judge).
- Rescue-rate prediction, corrected:
  - The **unconditional rescue mass** P(Y₁=0, Y₂=1 | p̂) = p(1−p) among acquisitions is inverted-U in a leave-pair-out p̂.
  - Under the stated model, P(Y₂=1 | Y₁=0, p̂) = p increases with p. [OBS:check_feedback.md] [OBS:reviews/R2.md] [INFER]
- Supporting record: GATE-J bought on 57% of first attempts at 2.07× ONE's tokens, for +2.17 U. [OBS:PREREG_DIFF.md L1896 via reviews/R1.md]
- Correlated attempts, a gate-dependent selector or heterogeneous costs change the bound (R2). [OBS:reviews/R2.md]
- Published analogue [FACT:arXiv:2611.06372]:
  - The optimal static allocation is inverted-U in difficulty. The "at most 13%" figure applies to the best published difficulty-proportional rule on the studied hard workloads. It is not a bound on arbitrary optimal allocation (R2).
  - The paper assumes no verifier, so it is an analogue to our r ≈ 0.76 setting, not a transfer (R1).
  - The statements are confirmed in the abstract and introduction; B's "conclusion section" location is not confirmed (R1).
- Novelty: the project already derived the same inverted-U marginal value in E-0012 ("(1 − p)·p·100 vs 0.5·t̄, maximised near p ≈ 0.5") (R1). [OBS:reviews/R1.md]
- The U-shape caveat stands. C-0012 / G-0005 say the zero-inflated and plain beta-binomial models cannot be told apart, but the U-shape of the plain fit holds (R1). [OBS:knowledge/claims.jsonl]

**B3 — Visible versus silent wrong attempts (C-0049).**
- Visible errors: not submitted, empty or unparseable final, truncated, or answer not printed by the attempt's own code. Silent errors: a normal, executed, printed, submitted wrong answer.
- Trace features separate only visible errors from correct attempts. With v = P(visible | Y₁=0), any trace gate has TPR ≤ v + f(1−v), and G ≤ v·q·(100ρ_V − c̄_V) plus a false-positive term. [OBS:candidates/B.md] [INFER]
- Evidence: on Euler, uncomputed answers are 24% right against 74% for computed ones; on OR, 3.7% of answers are uncomputed. [OBS:E-0017] SUBMIT-F reduced unparseable finals from 56 to 18. [OBS:PREREG_DIFF.md L1924]
- R1 and R2 both kept this mechanism.
- Changes: the ≥ 0.8 visible-stratum threshold is removed (not derived; R1, R2), and the L2141 evidence is removed (misattributed). The V/S-stratified test needs repair (see Conflicts). The 3.7% uncomputed fraction alone does not bound the visible union (R2).

**B4 — Confident-shortcut mode (C-0053).**
- Wrong attempts arise partly from a recall or shortcut mode with fewer tool calls and higher answer confidence. Within a problem, effort and confidence signals then point the wrong way.
- Evidence for: lowest-group confidence picks the right attempt in 0.33 of Euler pairs (24) and MathConstruct pairs (42); answer-token logprob AUROC is 0.437 / 0.378. [OBS:C-0032]
- Evidence against: Euler tail confidence is 0.70–0.79; "shorter is right" is 0.53–0.62. These come from other panels (rule 16). [OBS:PREREG_DIFF.md L1874–1881, L1905–1907 via reviews/R1.md]
- On stored rows, only the "more calls = right" component is testable. The confidence component needs a same-population logprob panel, which requires new GPU generation (R1).
- B's prose joins the two falsifiers with "or" and its claims block with "and" (R2). The ledger keeps B's prose ("or") and records the inconsistency.

**B5 — Same-answer discordant pairs** (part of C-0048).
- A discordant pair whose two answers normalise to the same value would be graded differently for the same answer. Counting such pairs is a cheap, exact test of whether grades are a function of the answer, aimed at the 43 empty-boxed MathConstruct rows (R1).
- B's attenuation, r_obs = 0.5 + (1−2δ_d)(r* − 0.5), holds only under a pure label-swap noise model. Defects that introduce, remove or reverse discordance break it (R2). [OBS:candidates/B.md] [OBS:reviews/R1.md] [OBS:reviews/R2.md] [INFER]

**B6 — Exact stored-row decomposition (M1)** can be computed in the same CPU pass as the selection contrast (R1). [OBS:reviews/R1.md]

---

## 3. Conflicts (not resolved here)

| # | Conflict | Positions | Cheapest resolving action and cost |
|---|---|---|---|
| 1 | Exact form of the primary measurement | A: "validated matched-cost selection value beyond agreement" on stored pairs, with one already-recorded signal and an agreement-only comparator; signal and strata unnamed. B: per-signal within-discordant-pair rates (finish, log tokens, calls, provenance), V/S-stratified, with M1. R1: at K=2, "beyond agreement" reduces to selection on pairs whose answers differ. | CPU preflight on the E-0035 rows: count mixed-outcome problems and differing-answer discordant pairs per family, and compute each candidate contrast's calibration s_D and MDE ≈ 2.80·s_D/√n. Keep only contrasts whose MDE is below the stated plausible effect. **0 GPU-h, CPU-minutes** (B's estimate). |
| 2 | Whether provenance is among the signals tested | A: do not rerun the parked PROV2 rule. B lists provenance among the M2 signals. R1: a provenance static-W arm repeats parked C-0043. | Check the C-0043 record and `prereg_locks.jsonl` for whether PROV2 within-pair selection on the E-0035 panels is already registered or measured. **Record lookup, minutes, 0 GPU-h.** |
| 3 | V/S stratification (B's test) | B stratifies by the wrong member's visible-failure features. R1: within V, only signals outside the V definition (log tokens, calls) can test the mechanism. R2: conditioning on the wrong member's features can manufacture discrimination; the objection plausibly reaches correlated features such as length and truncation. [INFER] | Synthetic null fixture: features correlated with each other but jointly independent of correctness within a problem; apply the stratified test and see whether it rejects 0.5. **CPU-minutes, 0 GPU-h.** |
| 4 | Prior for artifacts on Euler | B: low for Euler (exact-number graded). A: unknown across families. The previous synthesis dropped the Euler exemption. | Include Euler in the blinded, contribution-weighted audit Claude would run. **Within B's ≈8 h labelling estimate, 0 GPU-h.** |
| 5 | Whether provenance censoring can be identified | A: latent support stays unidentified without complete logs. R1: partial CPU replay of the stored `codes` is possible. | Claude replays a sample of recorded-negative rows and records how many replays are demonstrably complete and faithful. Only those rows identify missed support. **CPU, under 1 h, 0 GPU-h.** |
| 6 | Preferred candidate | R1 prefers B (numbers, concrete 0-GPU measurement). R2 prefers A (better-scoped mathematics; B's ceiling and M2 need repair). | No vote decides validity. Conflicts 1 and 3 are the substantive questions. |

---

## 4. Dropped or corrected

| Item | Disposition and reason |
|---|---|
| B-H1 calling AC₂ a "causal ceiling" | **Corrected (R2, fatal as stated):** AC₂ is one policy's value and a lower bound on the best 𝓕₁-measurable policy. O₂ − AC₂ upper-bounds the hindsight-only part. |
| B-H1 "OR leaves the K=2 conversion agenda" and "gate TPR ≥ 0.74 at zero false positives" | **Dropped (R2):** both rest on treating AC₂ as a ceiling. |
| B-H1 falsifier "CPV above ≈4 U on all three families" | **Dropped (R1, R2):** B's own OR estimate already fails it, and it tests an absolute threshold rather than the size of the accounting effect. Replaced by the cost-assumption falsifier in C-0045. |
| B-H1 unqualified O₂ − CPV₂ = E[(1−Y₁)(1−Y₂)c₂], and "(q−a)c̄ if c₂ does not depend on Y₁" | **Corrected (R2, previous synthesis §4, check feedback):** positive-part term kept; the approximation needs the mean c₂ on double failures to equal c̄. |
| B-H2 universal impossibility for trace policies; "C-0035 false for traces, C-0034 structurally true" | **Dropped (R2, fatal):** marginal independence does not give joint independence, and a null on the listed signals cannot falsify C-0035's broader scope. H2 is limited to signals not fixed by failure type (R1). |
| B's M2 V-stratum as a discriminator; the ≥ 0.8 threshold | **Dropped as specified (R2 fatal, R1 circular):** stratification must be repaired first (Conflict 3). The threshold was not derived. |
| B's L2141 quote as MathConstruct evidence | **Dropped (R1, R2):** the passage concerns MathConstraint and OR certificate/encoding work. |
| B's "every observable-signal policy converted ≈2 U or less" | **Corrected (R1, R2):** OWN-EF-GJ − ONE = +2.33 [+1.06, +3.73] U is restored. It is unaudited. The gap to 6.45 U still stands. |
| B's location "conclusion section" for arXiv:2611.06372 | **Corrected (R1):** the statements are confirmed in the abstract and introduction. |
| B's MDE values (s_D ≈ 0.4; MDE ≈ 0.16 Euler, ≈ 0.065 OR) | **Kept only as illustrations [SPEC] (R1, R2):** the variance and cluster counts are assumptions, so these are not a passed gate. |
| B-H3 "rescue rate among acquisitions is inverted-U" | **Corrected (R2, check feedback):** the unconditional rescue mass is inverted-U; the conditional success p is not. |
| A-H6 "fails on held-out states" | **Moved (R2):** kept as a separate, unregistered hypothesis. |
| A's latent-support falsifier "complete paired logs" | **Limited (R1, check feedback):** only demonstrably complete, faithful replays or logs count. |
| A's discrimination-table cells "Unrestricted", "Null persists", "Gap persists" | **Kept, marked as non-predictions (R1):** only cells with values a measurement could contradict count as discriminating. |
| Any PROV2 or P-PHP revival | **Excluded:** G-0007's revive_if is not met, and C-0043 stays parked. [OBS:knowledge/graveyard.jsonl] |

---

## 5. Ranked shortlist

**Hypotheses:**

1. **C-0044, difficulty-only (both).** Testable now at 0 GPU with the within-discordant-pair rate. It decides whether stored trace features carry any within-problem information, which is the precondition for C-0035.
2. **C-0048, evaluation/cost artifacts (both).** The rule-14 gate: the 43 empty-boxed MathConstruct rows and the same-answer-discordant count must come before any attribution.
3. **C-0045, hindsight decomposition (B, corrected).** An exact 0-GPU identity that bounds what any perfect-verifier policy can reach and re-targets every later contrast. Its only empirical content is the cost assumption.
4. **C-0049, visible vs silent errors (B).** High prior plausibility, and it ties the "errors sit in the encoding" findings to a computable ceiling on trace-only conversion. Blocked until Conflict 3 is resolved.
5. **C-0046, difficulty band (B).** Computable from stored rows. The mechanism is already published (arXiv:2611.06372) and derived in-house (E-0012), so its value is diagnostic, not novel.
6. **C-0051, recipe/session drift (A).** Testable on stored seed blocks and tied to the open C-0038. It separates between-state from within-state value.
7. **C-0047, information timing (A).** The right logic for reading any negative gate result. Its ceiling needs an information model, so stored rows give only lower bounds.
8. **C-0050, censored provenance (A).** Real limitation (300 characters), but identification depends on how many replays are complete.
9. **C-0053, confident-shortcut mode (B).** Only the calls component is testable without GPU, and the evidence is mixed across panels.
10. **C-0052, shared lineage (A).** Needs new generation and bears mainly on K≥3 agreement.

**Measurement with the highest discriminative power per GPU-hour.** A 0-GPU, unstratified, within-problem selection rate per declared stored signal, with its sign, on stored differing-answer discordant pairs of the E-0035 panels, together with the exact M1 decomposition in the same CPU pass.
- This is the shared core of A's matched-cost selection proposal and B's M2+M1. [OBS:candidates/A.md] [OBS:candidates/B.md] [OBS:reviews/R1.md]
- It must first clear the rule-11 preflight in Conflict 1. Which signals are included waits on Conflict 2; V/S strata wait on Conflict 3.
- An underpowered cell is reported as infeasible or imprecise, never as a null.

### Discrimination table

Cells are the candidates' conditional predictions; "—" means no prediction.

**Measurements:**
- **M1:** exact O₂ − AC₂ decomposition. 0 GPU.
- **M2:** unstratified within-discordant-pair rate per signal. 0 GPU.
- **M2s:** V/S-stratified M2. 0 GPU; needs repair first.
- **M3:** rescue mass against p̂, and G_band. 0 GPU.
- **M4:** same-answer discordant count plus weighted blinded audit. 0 GPU; ≈8 h Claude labelling.
- **M5:** new attempts with logprobs stored. ≈4–8 GPU-h [SPEC, B].
- **M6:** within-state versus cross-state selection, matched on execution state or lineage. Stored seed blocks for C-0051; new generation for C-0052.
- **M7:** replay of the stored code for recorded negatives. CPU.

| Hypothesis | M1 | M2 | M2s | M3 | M4 | M5 | M6 | M7 |
|---|---|---|---|---|---|---|---|---|
| C-0044 difficulty-only | — | 0.5 for declared signals; W=0 | 0.5 in both | trace G ≈ −π·c̄ | not enriched | tail confidence ≈0.5 on OR/MathConstruct | null persists within state | no restoration under the joint null |
| C-0045 hindsight decomposition | ≈2.2 / 0.1 / 0.3 U if mean double-failure c₂ = c̄; positive-part term = 0 if rescue costs ≤ 100 U | — | — | — | — | — | — | — |
| C-0046 band | — | any | — | rescue mass inverted-U in p̂; G_band(0.76) < 2 on ≥ 1 family | — | — | — | — |
| C-0047 timing | H₂ > 2 | terminal W > 0 | — | — | gap persists | — | gap persists within state | — |
| C-0048 artifacts | changes after correction | attenuated toward 0.5 (pure-swap model) | attenuated in both | — | same-answer discordant > 0; δ_d ≫ δ_c; recorded − corrected ΔU removes the margin | — | no required lineage effect | — |
| C-0049 visible/silent | — | v-weighted mixture | silent ≈0.5 (non-defining signals) | — | silent errors genuine | confidence ≈0.5 in silent stratum | — | — |
| C-0050 censoring | — | weakened provenance contrast | — | — | not sufficient alone | — | effect follows retention | complete replays find missed support among recorded negatives |
| C-0051 drift | — | pooled value may mislead | — | — | drift persists | — | value vanishes within matched state | — |
| C-0052 lineage | — | may remain weak despite agreement | — | — | wrong collisions persist | — | excess wrong collisions within shared lineage | — |
| C-0053 shortcut | — | more calls = right > 0.5 | mainly in silent stratum | — | — | lowest-group and answer logprob < 0.5 | — | — |

[OBS:candidates/A.md] [OBS:candidates/B.md] [INFER]

**Parking lot:** K=3 agreement as the only within-problem information if C-0044 holds; this is an S4 question (B).

---

## 6. Knowledge updates

No experiment was run and no labels were produced. All new claims are `hypothesized`. C-0029 stays open; C-0034, C-0035 and C-0043 stay parked; C-0042 is unchanged. Their existing notes are not overwritten.

```claims-jsonl
{"op":"add","id":"C-0044","kind":"hypothesis","statement":"Difficulty-only: for a declared stored feature set X (scoped per R1 to features not fixed by failure type, e.g. log tokens and tool calls), attempts within a problem are conditionally exchangeable with equal conditional success probability p_i, and the joint feature vector (X_1,X_2) is independent of the correctness vector (Y_1,Y_2) given problem i, so pooled predictive performance reflects difficulty only.","status":"hypothesized","evidence":[{"type":"log","ref":"~/SJ/POSTECH/nlp/docs/prereg/PREREG_DIFF.md"},{"type":"experiment","ref":"E-0017"},{"type":"experiment","ref":"E-0018"}],"parents":["C-0029","C-0034","C-0035"],"predictions":["On randomly oriented correctness-discordant pairs, any selector using only X picks the correct member with probability 1/2; E[W]=0 and E[Delta U]=-E[g c2]<=0 for every X-only gate/selector, despite pooled AUROC > 0.5","The conclusion requires both conditional exchangeability (equal conditional success probabilities) and joint feature-correctness independence; joint independence alone does not exclude positional or execution-state advantages, and the result is limited to the declared feature set"],"falsified_by":"The problem-clustered within-discordant-pair CI for a declared signal excludes 0.5 on a family with validated labels (B), or a powered problem-separated evaluation establishes positive matched-cost selection value after controlling agreement and recipe/session differences (A).","source":"both"}
{"op":"add","id":"C-0045","kind":"hypothesis","statement":"K=2 hindsight decomposition of E-0035 headroom: O_2-ONE=E[(1-Y1)Y2(100-c2)_+]; the always-continue perfect-verifier policy AC_2 (buy attempt 2 iff Y1=0) has AC_2-ONE=E[(1-Y1)(100Y2-c2)], a lower bound on the best F1-measurable policy when F1 contains Y1 (not a causal ceiling); O_2-AC_2=E[(1-Y1)(1-Y2)c2]+E[(1-Y1)Y2(c2-100)_+] upper-bounds the hindsight-only part, and B approximates its first term by (q-a)*c_bar.","status":"hypothesized","evidence":[{"type":"experiment","ref":"E-0035"}],"parents":["C-0042"],"predictions":["If the mean c2 on double-failure rows equals c_bar, exact stored-row E[(1-Y1)(1-Y2)c2] is about 2.2 U (Euler), 0.1 U (OR), 0.3 U (MathConstruct); larger where double failures run longer","The positive-part term E[(1-Y1)Y2(c2-100)_+] is zero only if no rescued second attempt exceeds 100 U (200 ktok); this must be verified on stored rows, not assumed"],"falsified_by":"The identity itself is not falsifiable; B's magnitude approximation fails if the exact stored-row mean c2 on double failures differs from c_bar beyond its problem-clustered CI, or the positive-part term is nonzero.","source":"B"}
{"op":"add","id":"C-0046","kind":"hypothesis","statement":"Under conditionally independent attempts with success p_i, a selector with symmetric within-pair accuracy r and acquisition cost c_A, the value of buying attempt 2 is 100 p_i(1-p_i)(2r-1)-c_A, inverted-U in p_i; with U-shaped difficulty (plain BB fit, E-0012) difficulty-based gates are bounded by G_band(r)=E[(100 p(1-p)(2r-1)-c_A)_+]. Correlation, gate-dependent selector accuracy or heterogeneous costs change the bound.","status":"hypothesized","evidence":[{"type":"experiment","ref":"E-0012"},{"type":"citation","ref":"arXiv:2611.06372"},{"type":"log","ref":"~/SJ/POSTECH/nlp/docs/prereg/PREREG_DIFF.md"}],"parents":["C-0035","C-0042"],"predictions":["Unconditional rescue mass P(Y1=0,Y2=1 | p_hat) among acquisitions is inverted-U in leave-pair-out p_hat, while conditional second-attempt success P(Y2=1 | Y1=0, p_hat) increases with p (equals p under the model)","Break-even bands p in (0.09,0.91) at r~0.76, c_A~4.2 U (MathConstruct GATE-J) and p in (0.27,0.73) at c_A~10 U (Euler judge); G_band(0.76) < 2 U on at least one family"],"falsified_by":"Unconditional rescue mass is monotone in p_hat, or stored-row G_band(r) exceeds observed GATE-J by several U with the excess in low-p_hat problems.","source":"B"}
{"op":"add","id":"C-0047","kind":"hypothesis","statement":"Decision-relevant information arrives mainly after the acquisition decision: terminal traces distinguish good answers, but information available before buying attempt 2 (F1) poorly predicts whether it pays.","status":"hypothesized","evidence":[{"type":"experiment","ref":"E-0035"}],"parents":["C-0029","C-0042"],"predictions":["With V=100(1-Y1)Y2-c2, A_early=E[(E[V|F1])_+] <= E[V_+]=H_2 (conditional Jensen); the mechanism predicts H_2>2 but A_early<2, with positive terminal matched-cost selection value","A fitted gate gives only a lower bound on A_early; testing the ceiling needs a justified information model or a finite prespecified information partition"],"falsified_by":"A valid F1-measurable gate achieves >= 2 U over ONE, or a powered terminal-selection contrast excludes meaningful terminal information.","source":"A"}
{"op":"add","id":"C-0048","kind":"hypothesis","statement":"Recorded correctness or recorded cost differs from specification-valid correctness or full cost, and hindsight maximisation preferentially selects misgraded or undercharged attempts, so discordant pairs are enriched for grader/gold defects or answer-independent grades and apparent convertible headroom is inflated.","status":"hypothesized","evidence":[{"type":"experiment","ref":"E-0035"},{"type":"experiment","ref":"E-0004"},{"type":"experiment","ref":"E-0006"}],"parents":["C-0042"],"predictions":["A's convention (Y validated, tilde recorded, e_pi = recorded minus validated correctness, m_pi = ktokens omitted from recorded cost): recorded minus corrected Delta U = 100E[e_pi-e_b]+0.5E[m_pi-m_b] is positive, concentrated in contributing disagreements, and large enough to remove the useful-effect margin; oracle choices are recomputed after correction","Same-normalised-answer discordant pairs, or discordant pairs whose recorded-right member has an empty final, exist, and a blinded audit finds a higher defect rate in discordant than concordant pairs (B); under a pure label-swap model, within-pair rates attenuate as r_obs=0.5+(1-2 delta_d)(r*-0.5)"],"falsified_by":"A valid contribution-weighted audit with reconciled accounting bounds the correction below the margin, leaving corrected headroom above 2 U (A); or zero same-answer discordant pairs and a discordant defect rate <= the concordant rate (B). An unweighted defect fraction cannot establish the correction.","source":"both"}
{"op":"add","id":"C-0049","kind":"hypothesis","statement":"Wrong attempts are visible (not submitted, empty/unparseable final, truncated, or answer not printed by own code) or silent (normal, executed, printed, submitted wrong answer); trace features separate only visible failures from correct attempts, so trace-only conversion is bounded by the visible fraction v of first-attempt errors (TPR <= v+f(1-v)).","status":"hypothesized","evidence":[{"type":"experiment","ref":"E-0017"},{"type":"log","ref":"~/SJ/POSTECH/nlp/docs/prereg/PREREG_DIFF.md"}],"parents":["C-0029","C-0035"],"predictions":["In discordant pairs whose wrong member is silent, signals outside the visible-failure definition (log tokens, calls) pick the right member at 0.5","The pooled within-pair rate is a v-weighted mixture of the stratum rates"],"falsified_by":"The silent-stratum within-pair CI excludes 0.5 for a non-defining signal, or the visible stratum is ~0.5 for non-defining signals, evaluated only after the stratification is repaired so it does not manufacture discrimination (R2); visible labels inherit the 300-character truncation bias.","source":"B"}
{"op":"add","id":"C-0050","kind":"hypothesis","statement":"Stored provenance is a censored measurement of execution support: an answer printed by code may be absent from the retained 300-character output prefix, so recorded absence of support mixes unsupported answers with logging false negatives.","status":"hypothesized","evidence":[{"type":"log","ref":"~/SJ/POSTECH/nlp/poc/tir_submit.py"}],"parents":["C-0029","C-0035"],"predictions":["With latent support S, recorded P=S*B, B~Bernoulli(q) independent of correctness and support within a stratum: Cov(P,Y)=q*Cov(S,Y), so support-correctness covariance attenuates with retention","Demonstrably complete, faithful replays or logs reveal support among some recorded negatives; provenance effects are stronger where retention is complete"],"falsified_by":"Demonstrably complete, faithful replays or logs of recorded negatives show no missed support, or a powered validation sample contradicts the attenuation model. Replay of stored codes (3,000-char limit, session-dependent) is a partial check; unsuccessful or incomplete replay leaves latent support and censoring unidentified.","source":"A"}
{"op":"add","id":"C-0051","kind":"hypothesis","statement":"Apparent trace-signal value comes from features that identify a stronger seed block, recipe or continuation state b rather than an attempt-specific correctness advantage: P(Y=1|i,b,X)=p_ib.","status":"hypothesized","evidence":[{"type":"log","ref":"~/SJ/POSTECH/nlp/docs/prereg/PREREG_DIFF.md"}],"parents":["C-0029","C-0038"],"predictions":["Within matched (i,b) trace selection has zero expected correctness advantage; across states a state-identifying feature can gain 100(p_iB-p_iA) accuracy points before costs; selection value that appears across states vanishes within matched states"],"falsified_by":"Positive, validated within-state selection value. Equality of one symmetrized statistic does not establish exchangeability. Failure to transfer to held-out states is a separate hypothesis (R2), not part of this claim.","source":"A"}
{"op":"add","id":"C-0052","kind":"hypothesis","statement":"Attempts sharing an execution lineage inherit a latent reasoning state Z whose erroneous values concentrate mass on the same wrong answer, making agreement misleading.","status":"hypothesized","evidence":[{"type":"experiment","ref":"E-0019"}],"parents":["C-0029"],"predictions":["Cov(Y1,Y2|i)=Var(q_iZ|i)>0 and wrong-answer collision exceeds the independent-state rate by sum over wrong a of Var(w_iZa|i): same-lineage pairs show excess wrong agreement over matched independent-lineage pairs beyond difficulty"],"falsified_by":"Adequately powered, provenance-matched comparisons exclude the prespecified covariance and wrong-collision excess; agreement frequency alone cannot test it. Requires new generation (E-0035 panels are independent S0 seeds, R1); the magnitude is not yet specified (R2).","source":"A"}
{"op":"add","id":"C-0053","kind":"hypothesis","statement":"Wrong attempts arise partly from a latent confident shortcut mode (fewer tool calls, higher answer confidence), making effort and confidence signals anti-informative within problems.","status":"hypothesized","evidence":[{"type":"log","ref":"~/SJ/POSTECH/nlp/docs/prereg/PREREG_DIFF.md"}],"parents":["C-0029","C-0035"],"predictions":["Within discordant pairs the wrong member has fewer calls and higher answer confidence; 'more calls = right' within-pair rate > 0.5, concentrated in the silent stratum"],"falsified_by":"Within-pair 'more calls = right' rate <= 0.5 on stored rows, or lowest-group confidence >= 0.5 on a same-population logprob panel (B's prose uses 'or'; its claims block used 'and', flagged by R2). The confidence component needs new GPU generation (R1).","source":"B"}
```

```refs-jsonl
{"id":"arXiv:2611.06372","title":"Give Up to Get More: Priors, Not Policies, Govern Test-Time Compute Allocation"}
```