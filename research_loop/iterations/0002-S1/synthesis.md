# Synthesis: iteration 2, S1 (Diagnose), second attempt

**Inputs read:** `candidates/A.md`, `candidates/B.md`, `reviews/R1.md`, `reviews/R2.md`, `check_feedback.md`, CHARTER, directives, STATE, `knowledge/*`, `prev/`, `context/`. I also read the rejected synthesis (`host/rloop/iterations/0002-S1/synthesis_rejected0.md`) so that I could fix it.

**What I checked myself this session:**
- I fetched the five arXiv abstract pages cited below. All five resolve, and the titles are given verbatim.
- I read the comparator definitions in `docs/prereg/PREREG_DIFF.md` (PROV2 line 1434; GATE-JP lines 1977–1981; MCST line 1998) and `E-0026/prereg.md` and `audit.json`.

I ran no measurement. Every result number is quoted from a candidate, a review or the cited record line. Design constants that I set are marked **[SPEC-design]**.

**Review verdicts.**
- R1 prefers A. It names one fatal flaw: the premise of A's Proposal 1.
- R2 prefers B. It names four fatal flaws, all in A.
- Neither review suspects fabrication.

### How the six check-feedback issues are fixed

| # | Issue | Fix (location) |
|---|---|---|
| 1 | The MDE borrowed (baseline − ONE) variability | Each contrast now has its own uncertainty: H (headroom), G (cross-fitted policy) and O (A's oracle) per family and class. s_D (the SD of per-problem differences) is kept separate from SE (the bootstrap SD of the mean) and from the design effect. MDE = 2.80·SE. These are computed blind to the means (prereg, Metrics; step 2). |
| 2 | Low power was read as absence of benefit | A useful effect δ_U = 2.0 U is fixed in advance and justified. Every negative conclusion needs an exclusion bound (UCL < δ_U); everything else is "imprecise". Log-loss is descriptive only (prereg, Decision rule; C-0033–C-0035). |
| 3 | ONE was listed as a class-S comparator | There is now a comparator table for each family and class, with the costs each one is charged. A support check marks unsupported comparators infeasible (prereg, Design). |
| 4 | The cross-fitted policy was underspecified | The prereg now freezes the features, correctness model, gate, selector, grid, fold hash and inner selection. Fitting and selection are repeated inside every bootstrap replicate (prereg, Design and Pseudocode). |
| 5 | C-0024 rescore − rerun was not identified | A coupling argument identifies the reader effect as exactly 0 off the divergence set D. It is unidentified on D, where it gets Manski bounds. Rerun − rescore is descriptive only (step 0c; C-0024 update). |
| 6 | Citations were not verified this session | All five were fetched this session, and the titles are verbatim (refs block). |

---

## 1. Convergent (both candidates; agreement is not evidence)

1. **The top proposal is the same.** Both put first a 0-GPU-h audit of selection and decision headroom on stored computation rows. It targets C-0025 first and C-0029 conditionally, and handles C-0024 inside the audit. [INFER] (A P1; B P1)
2. **Headroom is defined as a hindsight bound against a baseline, not as a policy.**
   - A: the perfect "attempt 1 is wrong" oracle, (1 − pass@1)·(100r − 0.5t).
   - B: the pathwise bound B_i = max_{a∈𝒜_i} u_i(a) − u_i(b_i), with E[u(π) − u(b)] ≤ E[B_i]. [INFER]
3. **The same three competing explanations.** [INFER]
   - (i) The class has no useful headroom.
   - (ii) Headroom exists, but the available signals cannot claim it (A H1; B "provenance redundant with agreement").
   - (iii) Some signal carries decision-relevant instance information.
4. **Power and population rules.** Both use a paired, problem-clustered MDE = 2.80·s_D/√n. Both put the choice of policy parameters inside the uncertainty. Both say that selected subsets are not populations and that continuation seeds stay in their problem cluster. [INFER]
5. **The second proposal is the same.** It targets C-0026 by separating tactic or execution limits from missing structural reasoning on G1 **dev**. Stage A of both is a Lean replay on Slurm CPU at 0 GPU-h, with a known-answer check. [INFER]
6. **The third proposal is the same.** It targets C-0028. A stored-trace preflight comes first, and any continuation run depends on feasibility and power within the 16 GPU-h cap. G1 and G2 are reported separately. [INFER]
7. **Proposal 3 ranks last in both.** [INFER]
8. **No graveyard item is revived.** A keeps G-0005 (it uses BB, not ZIBB) and G-0011. B keeps G-0007, G-0010 and G-0011. A's own G-0010 revival claim is dropped (§4). [INFER]

## 2. Divergent (one candidate only; survived review, possibly with the reviewers' corrections)

**From A**

- **A1. The pre-E-0001 confidence and judge record is missing from the ledger.** R1 verified it. R2 says it "merits reconciliation".
  - CONF-E2 measured DeepConf tail confidence [FACT:arXiv:2508.15260]. It picks the right attempt in 0.70–0.79 of Euler one-right pairs, and in 0.45 on MathConstruct (lowest-group confidence: 0.33).
  - CONF-TAIL − PROV2 = −0.87 [−3.34, +1.53] U.
  - Pooled free-signal AUROC is 0.77–0.83, against within-pair rates of 0.33–0.62.
  - GATE-J is +2.17 [−0.21, +4.69] U over ONE (offline). JUDGE-MC2 is −1.70 [−4.05, +0.64]. DIFF-T phase 1 gives OEIS pass@2 − pass@1 = 3.8. [OBS: PREREG_DIFF CONF-E2, selection map]
  - *R2's qualification:* this corrects iteration-1 P5, not the text of C-0029.
- **A2. Per-family oracle references** (R1 verified the arithmetic; R2 disputes that they are bounds, see K1). [INFER from OBS]
  - Euler: +5.4 over ONE.
  - MathConstruct: +5.9 over ONE.
  - OEIS: +3.1 over ONE.
  - OR: unknown.
  - *R1:* MathConstruct re-based on OWN-EF-GJ is ≈ +3.6.
  - *R2:* the OEIS figures predate OEIS-REF.
- **A3. Planted-signal known-answer check:** s = Y + N(0, σ²), with σ set so the within-pair rate is 0.80.
- **A4. Replay-accounting check:** reproduce the recorded ΔU of the earlier policies. *R2:* this checks accounting only.
- **A5. C-0024 is mostly answered by E-0026.** *R1/R2:* the "bounded by 107" claim is dropped, and identification needs more (§3 K5; step 0c of the prereg).
- **A6. C-0026 stage A** (A1 is the tactic capacity curve, A2 the route labels with a blind audit of 40, A3 the tactic swap).
  - *R1:* A3 confounds two causes and must follow B's ladder.
  - Facts it must reproduce: `decide +kernel` proves 9/9 at 10⁴ and 0/9 at 10⁶; Goedel proves 6/9 periodic at 10³ and 0 at ≥ 10⁴; recursion depth errors 236 / 232; gpt-oss fails at the period lemma 0/36. [OBS: BRIEF, E-0002; verified by R1]
- **A7. C-0026 stage B: a supplied general period lemma.** It separates H_lemma from H_apply. For H_apply see [FACT:arXiv:2504.03048]; R2 notes that this paper sets no numerical prediction for Goedel.
  - It survives **for C-0026 only**.
  - It runs only after its clustered power gate passes (K4).
  - The lemma is never sent to the teammate.
- **A8. C-0028 stage-0 instruments.** Hazard of success by length, a `</think>` grep, tail repetition, and truncation AUROC from the first 4k tokens.
  - Feasibility gates: at least 40 truncated attempts in strata with σ̂ > 0, and `max_position_embeddings` large enough for 32k.
  - *R1:* H_cens must be predicted from the stage-0 hazard by length.

**From B**

- **B1. The comparator must belong to the same feasible action class.** Two classes are frozen: static selection, charged for the whole pool; and prefix stopping, charged for everything up to the prefix. No information from after a stopping decision may enter it. Both reviews value this.
- **B2. Complete costs.** Every stage, failed attempt, retry and information purchase is charged. *R2:* the OR utilities exclude discarded failed-attempt work [OBS: C-0031; E-0026 audit.json: "php_or_r.py:46-53 omits partial failed-attempt costs"].
- **B3. Synthetic stored-pool known-answer check.**
- **B4. An unchanged-artifact resource ladder for C-0026:** Y_i(H) = V_i·1{h_i ≤ H}, h(N) = aN^p.
  - *R2:* use separate coordinates for recursion, heartbeats and wall time.
  - *R1:* instantiate the model quantitatively.
- **B5. A dependency-validity screen for C-0027.** Unresolved cases stay unknown.
- **B6. Utility break-even for C-0028:** P(L < T ≤ L′) > 0.005·E[Δktok], with a suffix-restoration plumbing check.
  - *R2:* the protocol must preserve earlier accepted completions.
- **B7. Keep the three outcomes apart** (infeasible / falsified / imprecise), and account explicitly for uncovered families.

**From R1 (in neither candidate; it bears on Proposal 1)**

- **OWN-EF-GJ on MathConstruct.** One OWN-EF attempt; if it used more than 7,536 generated tokens, a second attempt, and a code-running judge picks between the two. Its utility over ONE: [OBS: PREREG_DIFF 1977–1981]
  - seeds 7/8: +3.31 [+1.36, +5.51];
  - seeds 9/10: +2.34 [+0.65, +4.20];
  - seeds 11/12: +1.34 [−0.16, +3.01];
  - pooled: **+2.33 [+1.06, +3.73]**.
- GJ-7536 − ONE on MathConstraint: +0.88 [+0.03, +1.65].
- PROV-CONF − PROV2 on Euler: −0.15 [−1.18, +0.88].
- The answer's own token log-probabilities are anti-informative: AUROC 0.437 / 0.378.
- GATE-JP's registered rationale is the whether/which split: a difficulty signal decides whether to buy a second attempt, and an instance signal decides which to keep.
- The GATE-JP pooled SE ≈ 0.68 gives 2.80·SE ≈ 1.9 U. *Note: this is an SE of the GJ − ONE contrast, so it is not used as the MDE of any E-0027 contrast (fix 1). It is one anchor for δ_U (fix 2).*
- The MathConstruct rows still need a grader audit (rule 14; E-0004).

## 3. Conflicts (not resolved here)

| # | Conflict | A | B / reviews | Cheapest resolving action | Cost |
|---|---|---|---|---|---|
| K1 | Is A's oracle an upper bound for the class? | (1−pass@1)(100r − 0.5t) is the ceiling | R2: it buys attempt 2 even when the problem is unrecoverable, and uses unconditional t. Only the same-class pathwise max is a bound | Compute B_i, A's oracle and t given Y₁ = 0 per problem on the same rows (prereg contrast O) | 0 GPU-h, < 1 CPU-h |
| K2 | May the C-0026 diagnostic change artifacts? | Tactic swap and supplied lemma | Unchanged artifacts only | Run B's ladder at ≤ 10⁴ first, then A3 only on unrecovered artifacts | Slurm CPU |
| K3 | Is exact continuation from a 16k prefix feasible? | It is the exact counterfactual | Only if tokenization and provenance support it | Check stored token ids vs text, `</think>`, the chat template and `max_position_embeddings` | ~0 |
| K4 | Is stage B powered? | MDE 0.25 at n = 27 | R1: ≈ 0.43 with 9 template clusters. R2: tier-specific claims are not powered | Compute the template-clustered MDE from stored per-statement outcomes; add templates if it is above 0.3 | minutes of CPU |
| K5 | Is C-0024 resolved by E-0026? | Largely | R2: the trajectory effect is unidentified without controls for randomness | Divergence-set coupling (prereg step 0c): identified as 0 off D, Manski bounds on D. An A/A same-reader rerun would identify the effect on D | 0 GPU-h, < 1 CPU-h (the A/A rerun needs GPU and is not registered) |
| K6 | Do arXiv:2506.15707 and 2506.12721 verify? | "seen in search, not checked" | R1: not located. R2: exact titles found | **Done this session.** Both abstract pages resolve, with the titles in the refs block. R2's titles are correct | done |

## 4. Dropped

| Item | Source | Reason (review) |
|---|---|---|
| "About 15 selectors tie PHP" and "everything ties = small instance part" | A P1 | **R1 fatal:** contradicted by OWN-EF-GJ +2.33 [+1.06, +3.73]. **R2 fatal:** the attribution is not identified |
| The "exact" difficulty/instance decomposition as a mechanism, and calling it new | A P1 | **R2 fatal** (pooled w ≠ conditional rates; conditional logit ≠ within-pair rate; LOO p̂ does not give conditional independence). **R1:** it is rediscovery of GATE-JP's rationale |
| Within-pair thresholds 0.6/0.7 and the "≥ 50% instance part" criterion | A P1 | R2: not derived |
| MathConstruct baseline = ONE, and the MathConstruct prior H1 | A P1 | R1: must be re-based on OWN-EF-GJ |
| "≈ +1 U difficulty part" on Euler from Beta(0.66, 0.27) | A P1 | R1: those are ZIBB component parameters used without the zero atom |
| MDE 4.7 as the oracle-vs-PROV2 MDE | A P1 | R1: it is the P-PHP − PHP MDE, mis-tagged |
| "Trajectory component bounded by 107" | A step 0 | R1/R2: 107 counts two-round PHP problems |
| "Selection closed as a §7 route" under H0 | A P1 | R2: a bound closes only the frozen class and population |
| Stage B as evidence for C-0027, for G-0010's `revive_if`, or as a bound on decomposition | A P2 | **R2 fatal** |
| "Stage B is powered (MDE 0.25)" | A P2 | R1/R2 → K4 |
| "Every 16k proof arm has U < 0" | A P2 | R2: does not follow from the cap |
| Ratio thresholds 1 and 0.3 for H_cens/H_doom | A P3 | R1: assumes flat σ(T) |
| Known-answer check "continue a finished attempt" | A P3 | R2: suffix restoration is the valid check |
| The ≥ 10⁶ arm of the unchanged ladder | B P2 | R1: both hypotheses predict zero there |
| Static MathConstruct judge as a *new* measurement | B P1 | R1: already answered (JUDGE-MC2). Kept only as a comparator and replay check |
| "s_D has not been established" | B | R1: the record allows estimates. Kept as a corrected statement |
| *(from the rejected synthesis)* ONE as a class-S comparator; MDE from baseline − ONE variability; log-loss CI ∋ 0 used as evidence of no signal | synthesis v0 | check_feedback items 1–3 |

## 5. Ranked shortlist (S1 experiments)

0. **Ledger reconciliation (precondition, not an experiment).** Import CONF-E2, the selection map, GATE-J, JUDGE-MC2, DIFF-T and SUBMIT-F (A), plus GATE-JP/JP3, MCST and PROV-CONF (R1), as an `observed` claim (C-0032).
   - *Why:* C-0025 and C-0029 were written without these rows.
1. **E-0027: same-class headroom and signal-conversion audit on stored computation rows** (prereg below).
   - Cost: 0 GPU-h, ≤ 8 CPU-h.
   - It covers C-0024, C-0025 and C-0029, using comparators re-based on the strongest supported same-class policies.
   - *Why first:* it gives the highest information per unit cost, and it decides whether selection is a live route before any generation.
2. **C-0026 G1, execution vs structure.**
   - Order: B's ladder (≤ 10⁴, separate resource coordinates) → A1 → A2 → A3 on unrecovered artifacts.
   - Stage B runs only if the K4 clustered MDE is below 0.3.
   - Cost: Slurm CPU, then ≤ 1 GPU-h.
   - *Why second:* it is sharp but covers one family, and it sets the teammate boundary.
3. **C-0028 cap censoring: stored-trace preflight only** (K3 plus A's feasibility gates, with the hazard-based H_cens and B's break-even condition).
   - *Why third:* it is likely infeasible for lack of cases, and on G2 both hypotheses predict about 0.

## 6. Knowledge updates

```claims-jsonl
{"op":"add","id":"C-0032","kind":"observation","statement":"The pre-E-0001 computation record (PREREG_DIFF: CONF-E2, selection map, GATE-J, JUDGE-MC2, DIFF-T phase 1, SUBMIT-F, GATE-JP/JP3, MCST, PROV-CONF) contains measured confidence and selection results absent from claims.jsonl: DeepConf tail confidence picks the right attempt in 0.70-0.79 of Euler one-right pairs and 0.45 on MathConstruct; CONF-TAIL - PROV2 U = -0.87 [-3.34, +1.53]; pooled free-signal AUROC 0.77-0.83 against within-pair rates 0.33-0.62; GATE-J +2.17 [-0.21, +4.69] U over ONE offline; JUDGE-MC2 -1.70 [-4.05, +0.64]; OWN-EF-GJ - ONE pooled +2.33 [+1.06, +3.73] on MathConstruct (seed pairs 7/8, 9/10, 11/12); GJ-7536 - ONE +0.88 [+0.03, +1.65] on MathConstraint; PROV-CONF - PROV2 -0.15 [-1.18, +0.88] on Euler; answer-token logprob AUROC 0.437/0.378.","status":"observed","evidence":[{"type":"log","ref":"~/SJ/POSTECH/nlp/docs/prereg/PREREG_DIFF.md"},{"type":"log","ref":"candidates/A.md"},{"type":"log","ref":"reviews/R1.md"}],"parents":["C-0025","C-0029"],"predictions":[],"falsified_by":"Re-reading the cited PREREG_DIFF sections does not reproduce these values.","source":"A","notes":"Pre-loop rows, not audited E-ids. GATE-JP/JP3, MCST and PROV-CONF were added by review R1. MathConstruct rows need a grader audit (rule 14, E-0004) before use. Corrects iteration-1 P5, not C-0029's text (R2)."}
{"op":"add","id":"C-0033","kind":"hypothesis","statement":"For a frozen action class c (static S_K or prefix P_K, K<=3) and a correctly evaluated computation family f, the same-class hindsight utility headroom over the strongest supported same-class comparator is smaller than the prespecified useful effect delta_U = 2.0 U.","status":"hypothesized","evidence":[],"parents":["C-0025"],"predictions":["Upper 95% limit of mean B_i^c (problem-clustered bootstrap, 10,000 resamples) < 2.0 U"],"falsified_by":"Lower 95% limit of mean B_i^c > 2.0 U for that (f, c). An interval containing 2.0 U is reported as imprecise, not as support.","source":"both"}
{"op":"add","id":"C-0034","kind":"hypothesis","statement":"Where same-class headroom is established above delta_U = 2.0 U, the frozen cross-fitted free-signal policy family (provenance, log tokens, finish reason, tail confidence where stored, agreement; logistic correctness model; noisy-OR or plurality selector; tau grid) does not convert a useful part of it into held-out utility over the comparator.","status":"hypothesized","evidence":[],"parents":["C-0025","C-0029"],"predictions":["Lower 95% limit of mean B_i^c > 2.0 U AND upper 95% limit of held-out (pi_hat - comparator) < 2.0 U, with fitting and selection repeated in every bootstrap replicate"],"falsified_by":"Held-out (pi_hat - comparator) lower 95% limit > 0 with point estimate >= 2.0 U. Any interval that neither excludes 2.0 U from above nor meets this is imprecise; held-out log-loss is descriptive and does not enter this rule.","source":"both"}
{"op":"add","id":"C-0035","kind":"hypothesis","statement":"Some free trace signal carries within-problem information that converts a useful part of same-class headroom into held-out utility over the strongest supported same-class comparator.","status":"hypothesized","evidence":[],"parents":["C-0025","C-0029"],"predictions":["On >= 2 families: held-out (pi_hat - comparator) lower 95% limit > 0 and point estimate >= 2.0 U, selection inside the bootstrap"],"falsified_by":"On every covered family the held-out upper 95% limit < 2.0 U.","source":"both"}
{"op":"add","id":"C-0036","kind":"hypothesis","statement":"Part of the G1 10^3 -> 10^4 failure boundary is an execution-resource limit: unchanged complete dev artifacts that failed on a resource error are accepted when only the binding resource limit is raised, following h(N) = a N^p per resource coordinate.","status":"hypothesized","evidence":[],"parents":["C-0026"],"predictions":[">= 1 recovery among resource-failure enumeration artifacts at 10^4; recovered boundary moves by r^(1/p) when the binding limit is multiplied by r, with (a, p) fitted on separate dev instances"],"falsified_by":"Zero recoveries across the frozen ladder with the known-answer check (resource-limited valid proof recovers) passing.","source":"both"}
{"op":"add","id":"C-0037","kind":"hypothesis","statement":"The G1 failures at >= 10^4 are structural: failing artifacts are invalid (V_i = 0), so raising execution resources recovers none of them, and the missing piece is a general size-parameter lemma (e.g. the period-counting lemma).","status":"hypothesized","evidence":[],"parents":["C-0026"],"predictions":["Zero ladder recoveries outside resource-failure strata; if the supplied-lemma stage passes its clustered power gate, statement success >= 0.4 at every N (H_lemma) vs <= 0.1 with lemma referenced in < 50% of attempts (H_apply)"],"falsified_by":"Unchanged artifacts recover under raised limits in the strata labelled structural, or the supplied-lemma stage shows success <= 0.1 with the lemma referenced (H_apply).","source":"both"}
{"op":"update","id":"C-0024","status":"open","notes":"Partial identification (E-0027 step 0c): applying the old and new OR readers to every stored PHP round defines the divergence set D (some round's extracted answer differs). Off D both readers induce the same prompts, so the stored trajectory is a valid draw under both policies and the reader-induced trajectory effect is exactly 0. On D it is unidentified from stored rows and receives Manski bounds. Rerun (E-0026) - rescore is reported descriptively only, because the rerun also differs by fresh sampling randomness; an A/A same-reader rerun (GPU, not registered) would identify it on D. The '107' bound is withdrawn. E-0026 costs exclude discarded failed-attempt work (C-0031)."}
{"op":"update","id":"C-0025","status":"open","notes":"Re-based on supported same-class comparators, including OWN-EF-GJ (C-0032, after a grader audit). Answered per (family, frozen class, population) only, with delta_U = 2.0 U and exclusion bounds; otherwise imprecise. A's perfect-flag oracle is reported but is not a bound (R2). Tested by E-0027 via C-0033 to C-0035."}
{"op":"update","id":"C-0026","status":"open","notes":"S1 design order: unchanged-artifact ladder at <= 10^4 with separate recursion/heartbeat/wall-time coordinates (B), then tactic curve, route labels and tactic swap on unrecovered artifacts (A), then the supplied-lemma stage only if its template-clustered MDE (R1: ~0.43 with 9 clusters) is below 0.3. The >= 10^6 ladder arm is dropped. Hypotheses C-0036, C-0037."}
{"op":"update","id":"C-0027","status":"open","notes":"A supplied-lemma result cannot establish matched-cost residual ease or meet G-0010's revive_if (R2). S1 contributes only B's dependency-validity screen; unresolved cases stay unknown."}
{"op":"update","id":"C-0028","status":"open","notes":"Stored-trace preflight first: continuation feasibility (token ids vs text, </think>, max_position_embeddings), >= 40 truncated attempts in sigma>0 strata, hazard-by-length H_cens (R1), break-even P(L<T<=L') > 0.005*E[delta ktok] (B), suffix-restoration plumbing check. Prospective run only if the gates pass; G1 and G2 reported separately."}
{"op":"update","id":"C-0029","status":"open","notes":"Confidence/logit signals were measured before E-0001 (C-0032). Tested in E-0027 through C-0034/C-0035 under delta_U = 2.0 U with exclusion bounds; incremental log-loss of provenance beyond agreement is descriptive only. G-0007 remains binding."}
```

```refs-jsonl
{"id":"arXiv:2508.15260","title":"Deep Think with Confidence"}
{"id":"arXiv:2506.15707","title":"Every Rollout Counts: Optimal Resource Allocation for Efficient Test-Time Scaling"}
{"id":"arXiv:2506.12721","title":"Strategic Scaling of Test-Time Compute: A Bandit Learning Approach"}
{"id":"arXiv:2504.03048","title":"LLM Library Learning Fails: A LEGO-Prover Case Study"}
{"id":"arXiv:2611.06372","title":"Give Up to Get More: Priors, Not Policies, Govern Test-Time Compute Allocation"}
```

```matrix-csv
arXiv:2508.15260,"Deep Think with Confidence","Parallel reasoning traces on math benchmarks (e.g. AIME 2025)","Model-internal token confidence tracks trace quality","Filter or stop low-confidence traces during or after generation (DeepConf)","Method paper; abstract read this session","Our record: tail confidence selects in 0.45 of MathConstruct one-right pairs; CONF-TAIL - PROV2 = -0.87 [-3.34,+1.53] U on Euler (C-0032)","Signal in E-0027's policy family; measured comparator for C-0029"
arXiv:2506.15707,"Every Rollout Counts: Optimal Resource Allocation for Efficient Test-Time Scaling","Test-time search on MATH500, AIME2024/2025","Rollout budget is the binding resource; solution-level allocation is inefficient","Direction-level rollout allocation (DORA)","Method paper; abstract read this session","Unknown on our families; not checked beyond the abstract","Closest-work candidate for any S3 allocation hypothesis after E-0027"
arXiv:2506.12721,"Strategic Scaling of Test-Time Compute: A Bandit Learning Approach","Test-time compute allocation on MATH-500, AIME25, LiveCodeBench","Query difficulty can be estimated on the fly","Bandit allocation of compute across queries, with efficiency proofs vs uniform allocation","Method + theory; abstract read this session","Unknown on our families; not checked beyond the abstract","Prior art for the difficulty-gate ('whether') half of E-0027's P_K class"
arXiv:2611.06372,"Give Up to Get More: Priors, Not Policies, Govern Test-Time Compute Allocation","Repeated-attempt LLM budgets","Gains come from information (verifier plus prior), not the allocation policy","Thompson Sampling with a verifier and a related-model prior; survey of 221 allocation papers","Method + survey; abstract read this session","No tested policy beats round-robin without such a prior (per abstract)","Directly bears on C-0034 vs C-0035 (signal information vs policy)"
arXiv:2504.03048,"LLM Library Learning Fails: A LEGO-Prover Case Study","Lemma-library learning in formal proving","Learned lemmas are reused","Case study finding no direct or soft reuse; no gain over prompting at matched cost","Empirical case study; abstract read this session","Sets no numerical prediction for Goedel (R2)","Prior for H_apply in C-0037 / stage B"
```

~~~prereg
# Preregistration — E-0027: Same-class decision headroom and signal conversion on stored computation pools

- Type: diagnostic
- Target claims: C-0025, C-0029, C-0024; hypotheses C-0033, C-0034, C-0035
- Question (one sentence): For each frozen action class and correctly evaluated computation family, does the same-class hindsight utility headroom over the strongest supported same-class comparator exceed a prespecified useful effect, and does a frozen cross-fitted free-signal policy convert it into held-out utility?

## Hypotheses under test & predictions
| Hypothesis (claim id) | Predicted outcome if true | Predicted outcome if false |
|---|---|---|
| No useful headroom (C-0033) | UCL95(mean B_i^c) < δ_U = 2.0 U | LCL95(mean B_i^c) > 2.0 U |
| Headroom that the signal policy family cannot convert (C-0034) | LCL95(B^c) > 2.0 U and UCL95(G^c) < 2.0 U | LCL95(G^c) > 0 and Ĝ^c ≥ 2.0 U |
| Signals convert headroom (C-0035) | On ≥ 2 families, LCL95(G^c) > 0 and Ĝ^c ≥ 2.0 U | UCL95(G^c) < 2.0 U on every covered family |

Any other interval configuration is **imprecise**: it is reported, with n_required = (2.80·s_D/δ_U)², and no claim changes.

**Useful effect δ_U = 2.0 U (fixed now, before any row is read)** [SPEC-design, justified]:
1. B_i^c is a pathwise upper bound for every policy in class c: E[u(π) − u(b)] ≤ E[B_i] (B). So UCL(B) < δ_U excludes a useful gain for the whole class on this population, not only for the policies tried.
2. 2.0 U is about the one replicated prospective in-house gain (OWN-EF-GJ +2.33). It is above the ≈ +1 U effects the record could not confirm (P-PHP; C-0015/16). A smaller gain would be incremental under CHARTER §3.
3. The only stored-row anchors for a prospective policy-vs-baseline test are 2.80·SE ≈ 1.9 U (MathConstruct, GJ − ONE; R1) and an MDE of 4.7 U (Euler, P-PHP − PHP at n = 170). A gain below 2.0 U could not be confirmed by a §7 PoC on any family. Families whose prospective-PoC anchor exceeds 2.0 U (Euler) are flagged "useful headroom not confirmable at current n", whatever E-0027 shows.

δ_U is not derived from E-0027's own variances, so low power in E-0027 cannot move it.

Reference values only, never thresholds (A, verified by R1): perfect-flag oracle over ONE: Euler +5.4; MathConstruct +5.9 (≈ +3.6 over OWN-EF-GJ); OEIS +3.1 (before OEIS-REF; not used for the corrected population).

## Design
- **Manipulated variable:** the decision rule replayed on fixed stored trajectories.
- **Action classes** (u = 100·y − 0.5·ktok; every token generated by the policy's own steps is charged):
  - **S_K (static), K ∈ {2, 3}:** K independent attempts are always generated. The policy outputs one of their answers.
    - Charged: Σ_{j≤K} t_j plus any selector tokens (for example a judge).
    - Hindsight action set 𝒜^S_i = {answer of j}, each with cost Σ_{j≤K} t_j and no selector cost. So B^S_i is an upper bound for every paid or free S_K selector.
  - **P_K (prefix), K ≤ 3, over independent attempts:** after attempt k, the policy either stops and outputs an answer from attempts 1..k, or buys attempt k+1. Decisions use only information produced up to k (B1).
    - Charged: Σ_{j≤k_stop} t_j plus gate and selector tokens.
    - 𝒜^P_i = {(k, j): j ≤ k ≤ K}, with cost Σ_{l≤k} t_l. The utility oracle can stop at k = 1, so it never pays for unrecoverable problems (fixes R2's objection to A's oracle).
  - **P^PHP_K (OR only):** the same prefix rule over the rounds of one stored PHP chain. Round r+1 depends on round r's hint, so these are not independent attempts. 𝒜 = {stop after round k, output round j ≤ k}. Comparators in P^PHP are compared only within P^PHP.
- **Comparators per family and class.** Every comparator is charged exactly as its class says. Cross-class contrasts (for example S_K-best vs ONE) are descriptive only.

  | Family | S_K comparators | P_K comparators |
  |---|---|---|
  | OR | PL-K (plurality over K independent base seeds 1/2/5; ties → lowest index) | P^IND: ONE (base attempt), ASC-2 (independent stop-at-agreement). P^PHP: ONE (round 1), PHP (its own stopping rule) |
  | Euler | PL-2 (≡ attempt 1 at cost 2), CONF-TAIL, CONF-MEAN, JUDGE (judge tokens charged); MAJ3 in S_3 | ONE; PROV2 (attempt 2 iff attempt 1's answer was never printed by a tool run; keep attempt 2 unless it is flagged too) [OBS: PREREG_DIFF 1434]; RAND2 |
  | MathConstruct | PL-2, JUDGE-MC2 (static judge, judge tokens charged) | ONE; OWN-EF-GJ (attempt 2 iff t₁ > 7,536; code-running judge tokens charged; both orders averaged) [OBS: PREREG_DIFF 1977] |
  | MathConstraint | PL-2, only if two independent stored seeds exist | ONE; GJ-7536 [OBS: PREREG_DIFF 1998] |
  | OEIS (post-OEIS-REF population) | PL-K, only if ≥ 2 independent post-REF seeds exist | ONE tool attempt |
  | AIME | no stored pools known → "no coverage" | "no coverage" |

  The "strongest" comparator in a cell is the supported comparator with the highest stored-row mean U, named in the report.
- **Comparator support check (step 0d, before any headroom number).** Each comparator in each cell must pass three checks:
  - (i) every trajectory it uses is stored, including judge outputs and judge tokens, and per-round PHP texts;
  - (ii) each decision uses only information available in that class at that prefix (for example GJ's gate reads t₁, and the judge sees both attempts only after attempt 2 is bought);
  - (iii) all its tokens are stored, including discarded attempts and failed-attempt work.

  A comparator that fails is marked **infeasible** for that cell, and the next supported comparator in the table is used and named. A cell with no supported comparator is **infeasible**. OR rows whose discarded failed-attempt work cannot be re-charged from stored rows (C-0031; E-0026 audit) are **incomplete-cost**: accuracy is reported, U is not decided.
- **Seeds and ordering.** Only independent seeds are used; seeds continuing the same sessions are one cluster, not replications. With m ≥ K stored independent seeds, u_i is averaged over all ordered K-tuples, so no single attempt order is privileged (as in GATE-JP). A family with fewer than K independent seeds is infeasible for K.
- **Frozen cross-fitted policy family Π^c** (C-0034/C-0035):
  - *Features of attempt j*, available once j is generated: prov_j ∈ {0, 1}; log t_j; finish_j ∈ {stop, length}; tailconf_j (in a separate policy family Π^c_conf, only on seeds that stored logprobs: Euler 14–17, MathConstruct 5–8); agree_j = number of other bought attempts with the same answer (0 at k = 1).
  - *Correctness model:* logistic regression P(Y_ij = 1 | x_ij), L2 with C = 1.0, features standardized on the training folds, one model per family pooled over j.
  - *Selector* (both classes): noisy-OR answer score a(v) = 1 − Π_{j: ans_j = v}(1 − p̂_ij), take the argmax (ties → earliest); or plurality (ties → highest p̂).
  - *Gate* (P_K only): after attempt k < K, buy attempt k+1 iff max_v a(v) < τ.
  - *Grid:* S_K uses K ∈ {2, 3} × selector ∈ {noisy-OR, plurality}. P_K uses K ∈ {2, 3} × τ ∈ {0.0, 0.1, …, 1.0} × selector, 44 configurations. τ = 0.0 never buys (= ONE) and τ = 1.0 always buys.
  - *Fitting:* problems go to 5 folds by sha256(problem_id ∥ "E-0027") mod 5. For each held-out fold v:
    - fit the model on the other 4 folds;
    - choose the configuration that maximizes mean U on those 4 folds, using the training-fitted model;
    - apply it unchanged to fold v.

    G^c_i = u_i(π̂) − u_i(comparator), on the held-out fold only.
  - *Calibration vs evaluation:* there is no separate tuning set; cross-fitting is the only fit/evaluate split. Power quantities come from step 2, blind to means.
  - *Selection inside uncertainty:* in each of 2,000 problem-cluster bootstrap replicates, the resampled clusters keep their hash folds (duplicates stay together), and the model fit, configuration choice and held-out evaluation are all re-run. The CI is the percentile interval of these 2,000 replicate means.
- **Controlled variables.** Frozen trajectories, grader and reader versions, population IDs, cost accounting, feature list and grid.
- **Model / data.**
  - Stored gpt-oss rows: NAS `/NAS/SJ/POSTECH/nlp/results/x44` and `results/`.
  - OR: E-0026 (seeds 1/2/5 plus PHP chains under the old and new readers).
  - Euler: CONF-E2 seeds 14–17 and the E-0017/E-0018 rows.
  - MathConstruct: OWN-EF seeds 7–12.
  - MathConstraint: MCST rows.
  - OEIS: OEIS-REF rows.
- **Known-answer / sanity tests.** If any test fails, the run is "infeasible as designed".
  1. Synthetic pools (B3):
     - identical answers give B_i = the cost difference only;
     - a unique correct candidate gives the exact oracle;
     - a known prefix cost is charged exactly;
     - a planted future-only feature has zero effect on P_K decisions.
  2. Planted signal (A3): s = Y + N(0, σ²), with σ set so the within-pair rate is 0.80, added as an extra feature. The full cross-fit plus bootstrap pipeline must give an LCL95(G) above the no-signal pipeline's Ĝ.
  3. Replay accounting (A4): the pipeline must reproduce the recorded ΔU of PROV2, CONF-TAIL, GATE-J, JUDGE-MC2, P-PHP and OWN-EF-GJ within their recorded CIs. This checks accounting only.

## Metrics
- **Contrasts**, per family f and class c, with D_i defined per problem after averaging over seed orderings:
  - **H:** D_i = B_i^c = max_{a∈𝒜_i^c} u_i(a) − u_i(b^c) (primary).
  - **G:** D_i = held-out u_i(π̂) − u_i(b^c) (primary for C-0034/C-0035).
  - **O:** A's oracle (1 − pass@1)·(100r − 0.5·t̄₂|Y₁=0) − b^c, with t₂ conditional on Y₁ = 0 (secondary; resolves K1).
- **Uncertainty, reported separately for each contrast (fix 1):**
  - s_D = SD of D_i across problems;
  - SE = SD of the mean over problem-cluster bootstrap replicates (10,000 for H and O; 2,000 with refitting for G);
  - deff = (SE·√n / s_D)²;
  - MDE_contrast = 2.80·SE. This equals 2.80·s_D/√n only when deff = 1, and both are reported.
  - Sensitivity check: re-cluster by generator family where the benchmark defines one (MathConstruct, MathConstraint).
- **Step 2, power gate, blind to means:** the script writes s_D, SE, deff and MDE for every (f, c, contrast) to `power.json`, withholding every mean. Codex reviews `power.json` before step 3 unmasks the means. A cell with MDE_H > δ_U or MDE_G > δ_U is pre-declared **underpowered**. Its intervals are still read under the decision rule, because exclusion bounds stay valid, but an inconclusive result there is attributed to design, not to the hypothesis.
- **Secondary (descriptive only, never in a decision rule):**
  - within-pair rates per signal;
  - held-out incremental log-loss of provenance given agreement, among competing candidates;
  - trace slices on the problems that contribute headroom (tokens, finish reasons, truncation, provenance, tail confidence, failure kinds).
- **Step 0c (C-0024, OR):**
  - Apply both readers to every stored round of the old PHP chains. D = {problems where some round's extracted answer differs}; report |D|/n.
  - *Off D:* both readers induce the same prompts, so the stored chain is a valid draw under both policies. The reader-induced trajectory effect is exactly 0 there, and rescore = new-policy outcome.
  - *On D:* the effect is unidentified. Report Manski bounds, with u on D ∈ [−0.5·k_cap, 100 − 0.5·k_prefix(D)].
  - E-0026 rerun − rescore is reported descriptively only; no claim is made from it. An A/A same-reader rerun would identify the effect on D; it needs GPU and is not registered here.
  - If per-round texts are not stored, step 0c is infeasible.
- **Evaluation first (rule 14):**
  - Step 0a: Claude labels 40 sampled MathConstruct disagreements (the OWN-EF-GJ choice vs the other attempt) for grader and statement validity.
  - Step 0b: Claude labels 20 OR disagreements under the E-0026 reader.
  - Codex audits both label sets read-only.
  - More than 25% defects in a family → that family is "grader-invalid" and is not interpreted.

## Decision rule (outcome → next action)
| Outcome (per family f, class c) | Interpretation | Claim status change | Next stage |
|---|---|---|---|
| UCL95(H) < 2.0 U | No useful in-class gain on this population and class | C-0033 noted for (f, c); C-0025 answered "no" for (f, c) only | If true for every covered (f, c): S2 on generation-side gaps |
| LCL95(H) > 2.0 U and UCL95(G) < 2.0 U | Useful headroom that the frozen free-signal family does not convert (not "no signal can") | C-0034 noted for (f, c); C-0029 re-scoped to a costed instance signal | S2: a signal with within-problem information at a cost below the headroom (closest work: arXiv:2611.06372) |
| LCL95(G) > 0 and Ĝ ≥ 2.0 U, on ≥ 2 families | Candidate route (stored replay, exploratory) | C-0035 noted; no `supported` status | S3 hypothesis with a model, then an S6 prospective PoC with its own contrast-specific MDE |
| Any other configuration | Imprecise | none; report n_required = (2.80·s_D/2.0)² | none from this cell |
| Known-answer failure, missing rows, unsupported comparator | Infeasible as designed (per cell) | none | repair coverage and re-register |
| Grader audit > 25% defects | Family not evaluable | none for that family | grader repair first |
| Cell flagged incomplete-cost (OR) | U not decidable | none on U | re-charge costs, then re-run that cell |

## Budget
- Max GPU-hours: 0
- Max CPU: 8 CPU-h on gpu-server (A's estimate is ≈ 3 CPU-h). If the row inventory implies more, stop and re-estimate before continuing.
- Max wall-clock: 24 h, including the 0a/0b labelling, Codex's review of `power.json`, and the audit.

## Pseudocode
```
freeze(populations, grader/reader versions, cost accounting, features, grid, delta_U=2.0, fold_hash)
assert synthetic_known_answers() and planted_signal_recovered() and replay_matches_recorded_CIs()
for fam in [OR, Euler, MathConstruct, MathConstraint, OEIS_REF, AIME]:
    rows = load_stored(fam); if missing: report(fam, "no coverage"); continue
    if fam in {MathConstruct, OR}:
        if label_disagreements(rows, n=40 if MC else 20).defect_rate > 0.25: report("grader-invalid"); continue
    for cls in [S2, S3, P2, P3] + ([PPHP] if fam == OR else []):
        comps = [c for c in COMPARATORS[fam][cls] if supported(c, rows, cls)]   # step 0d
        if not comps: report(cls, "infeasible"); continue
        b = argmax_meanU(comps); if incomplete_cost(b): flag("incomplete-cost")
        D_H = per_problem(avg_over_orderings(max_action_u(rows, cls) - u(b)))
        D_O = per_problem(A_oracle_cond_t(rows) - u(b))
        D_G = crossfit_heldout(rows, cls, grid, folds=hash5) - u(b)   # per problem
        power[fam,cls] = {k: (sd(D), boot_se(D, refit=(k=='G')), deff, 2.80*se) for k in H,O,G}  # means masked
write(power.json); wait_for_codex_review()
for each cell: ci_H = boot(D_H,10000); ci_G = boot_refit_select(rows, cls, 2000); ci_O = boot(D_O,10000)
              classify(ci_H, ci_G, delta_U=2.0) -> decision row; mark underpowered flags from power.json
OR_step0c: D = {i: exists round r, reader_old(text_ir) != reader_new(text_ir)}
           report |D|/n, effect=0 off D, Manski bounds on D, rerun-rescore descriptive
slice_traces(headroom problems); descriptive within-pair rates, incremental log-loss
```
~~~

---

The synthesis is done and fixes all six issues the checker raised. The biggest change is that E-0027 (the top-ranked, 0-GPU-h audit of selection headroom on stored computation rows) now has a fixed useful-effect threshold of 2.0 U. A negative conclusion now needs a confidence interval that excludes that threshold; anything else is reported as imprecise.

- **Citations:** all five cited arXiv papers were fetched this session and their exact titles confirmed. That settles the reviewers' disagreement over 2506.15707 and 2506.12721: both exist, with the titles R2 gave.
- **Comparators:** each family and action class now has its own comparator list with the costs it is charged. ONE no longer appears as a comparator in the static class. Any comparator whose trajectories or costs aren't fully stored is marked infeasible. OR utility stays undecided until the discarded failed-attempt work can be re-charged.
- **Power:** the uncertainty is now computed per contrast (headroom, learned policy, A's oracle), keeping the per-problem SD separate from the bootstrap SE. Codex reviews these before any mean is shown.
- **Learned policy:** the cross-fitted policy is fully specified: features, model, gate, selector, a 44-configuration grid, a fixed fold hash, and refitting plus reselection inside every one of 2,000 bootstrap replicates.
- **C-0024:** it is now partly identified. On problems where the old and new OR readers extract the same answer at every round, the reader's effect on the trajectory is exactly zero. On the rest it is unidentified and gets worst/best-case bounds. The E-0026 rerun-minus-rescore difference is reported only descriptively.

Two choices are mine rather than either candidate's, so the decide phase may want to revisit them: the 2.0 U threshold (justified in the prereg), and the rule that marks a family "grader-invalid" when more than 25% of sampled disagreements are grader or statement defects.