# Synthesis: iteration 2, S1 (Diagnose)

**Inputs read:** `candidates/A.md`, `candidates/B.md`, `reviews/R1.md`, `reviews/R2.md`, CHARTER, directives, STATE, `knowledge/*`, `prev/`, `context/`. I found no `check_feedback.md`. I ran no measurement and no search. Every number below is quoted, with its tag, from a candidate or a review.

**Review verdicts:**
- R1 prefers A. It names one fatal flaw: the premise of A's Proposal 1.
- R2 prefers B. It names four fatal flaws, all in A: the ceiling, the decomposition, the lemma-to-C-0027 inference and the proof power claim.
- Neither review suspects fabrication.

---

## 1. Convergent (both candidates; agreement is not evidence)

1. **The top proposal is the same.** Both put first a 0-GPU-h audit of selection/decision headroom on stored computation rows. It targets C-0025 first and C-0029 conditionally, and handles C-0024 inside the audit. [INFER] (A Proposal 1; B Proposal 1)
2. **Headroom is defined as a hindsight bound against a baseline, not as a policy.**
   - A uses a perfect "attempt 1 is wrong" oracle: (1 − pass@1)·(100r − 0.5t).
   - B uses the pathwise bound B_i = max_{a∈𝒜_i} u_i(a) − u_i(b_i), with E[u(π) − u(b)] ≤ E[B_i]. [INFER]
3. **The same three competing explanations.**
   - (i) There is no useful headroom in the class (A H0; B "no practically useful headroom").
   - (ii) Headroom exists, but the available signals cannot claim it (A H1; B "provenance redundant with agreement").
   - (iii) A signal carries decision-relevant instance information (A H2; B "provenance supplies decision-relevant information"). [INFER]
4. **Power and population rules.**
   - Paired, problem-clustered MDE = 2.80·s_D/√n.
   - Uncertainty includes the choice of policy parameters (A: τ, K; B: frozen classes).
   - Selected subsets are not populations.
   - Continuation seeds stay in their problem cluster. [INFER]
5. **The second proposal is the same.** Both target C-0026 and separate tactic/execution limits from missing structural reasoning on G1 **dev**. Stage A of each is a Lean replay on Slurm CPU at 0 GPU-h, with a known-answer check. [INFER] (A Proposal 2; B Proposal 2)
6. **The third proposal is the same.**
   - Both target C-0028.
   - A stored-trace preflight comes first.
   - Any prospective continuation run is conditional on feasibility and power, within the 16 GPU-h cap.
   - G1 and G2 are reported separately: A says σ̂ = 0 G2 strata are uninformative; B says do not pool. [INFER]
7. **Proposal 3 ranks last.** Both rank it last because its power and generation cost are unknown or likely infeasible. [INFER]
8. **No graveyard item is revived.** A explicitly keeps G-0005 (it uses BB, not ZIBB) and G-0011. B explicitly keeps G-0007, G-0010 and G-0011. A's claim to meet G-0010's `revive_if` was dropped; see §4. [INFER]

## 2. Divergent (one candidate only; survived review, possibly with the reviewers' corrections)

**From A**
- **A1. The ledger is missing the pre-E-0001 confidence/judge record.** (Verified by R1; R2 says it "merits reconciliation".)
  - CONF-E2 measured DeepConf tail confidence [FACT:arXiv:2508.15260]. It picks the right attempt in 0.70–0.79 of Euler one-right pairs, and in 0.45 on MathConstruct (lowest-group confidence: 0.33).
  - CONF-TAIL − PROV2 utility is −0.87 [−3.34, +1.53].
  - Pooled free-signal AUROC is 0.77–0.83, against within-pair rates of 0.33–0.62, so a pooled AUROC mostly measures difficulty. [OBS: PREREG_DIFF CONF-E2, selection map]
  - GATE-J is +2.17 [−0.21, +4.69] U over ONE (offline). JUDGE-MC2 is −1.70 [−4.05, +0.64]. DIFF-T phase 1 gives OEIS pass@2 − pass@1 = 3.8. [OBS: PREREG_DIFF]
  - *Qualification from R2:* C-0029's text does not assert that logits were never measured. A's correction applies to iteration-1 P5 ("Answer-token logits have never been measured", per R1 at iterations/0001-S2/claude.md:156), not to C-0029's statement.
- **A2. Per-family oracle references.** R1 verified the arithmetic. R2 disputes that they are bounds (Conflict K1).
  - Euler: +5.4 over ONE (pass@1 45.6, r = 0.145, t = 9.30k).
  - MathConstruct: +5.9 over ONE (pass@1 79.7, r = 0.32, t = 5.35k).
  - OEIS: +3.1 over ONE (pass@1 52.4, r = 0.08, t = 2.94k).
  - OR: unknown. [INFER from OBS]
  - *Corrections from the reviews:*
    - R1 re-bases MathConstruct on OWN-EF-GJ, giving ≈ +3.6 [INFER: 5.9 − 2.3, using OWN-E pass@k].
    - R2 notes that the OEIS figures come from before the OEIS-REF prompt correction and cannot support conclusions on the corrected population [OBS: PREREG_DIFF OEIS-REF].
- **A3. Planted-signal known-answer check.** Add s = Y + N(0, σ²), with σ set so the within-pair rate is 0.80. The estimator and the replay must recover the planted effect. [INFER]
- **A4. A replay-accounting check (accounting only).** The pipeline must reproduce the recorded gains of PROV2, CONF-TAIL, GATE-J, JUDGE and P-PHP within their CIs. *R2:* passing this does not validate any mechanism; it checks accounting only.
- **A5. C-0024 is mostly answered by E-0026, the corrected-policy run.** What remains is one accounting step, ΔU_rescore − ΔU_rerun. *R1/R2:* the "bounded by 107" claim is dropped (§4), and the subtraction needs matched old/new trajectories and controls for generation randomness.
- **A6. C-0026 stage A interventions.**
  - A1: a tactic capacity curve, N* for `decide`, `decide +kernel`, `rfl` and raised `maxRecDepth` on the 9 periodic templates at N ∈ {10³ … 10⁵}.
  - A2: Claude labels route and first error on 480 + 480 dev attempts, with a blind audit of 40.
  - A3: a tactic swap on enumeration-route attempts at 10⁴ that failed on resources.
  - *R1:* A3 confounds two causes and should run after B's unchanged-artifact ladder. *R2:* the tactic swap is unique value.
  - Facts A1 must reproduce: `decide +kernel` proves 9/9 at 10⁴ and 0/9 at 10⁶; Goedel proves 6/9 periodic at 10³ and 0 at ≥ 10⁴; recursion depth is the commonest error (236 unhinted, 232 hinted); gpt-oss fails at the period lemma 0/36 [OBS: BRIEF, E-0002, METHOD-HINT, CODEX-SIM; verified by R1].
- **A7. C-0026 stage B: a supplied general period lemma** prepended to the 27 periodic dev statements at 10⁴, 10⁶ and 10⁹. It separates H_lemma from H_apply; for H_apply see [FACT:arXiv:2504.03048] (R2: its LEGO-Prover findings do not set numerical predictions for Goedel).
  - R1: it is the only design in either candidate that discriminates C-0026 at ≥ 10⁶.
  - It survives **only for C-0026**. The C-0027 and G-0010 inferences are dropped (§4).
  - It runs only after a clustered power gate passes (Conflict K4).
  - The lemma is never sent to the teammate.
- **A8. C-0028 stage-0 instruments.**
  - Success hazard by length.
  - A grep for the `</think>` marker.
  - Tail n-gram repetition in the last 2k tokens, truncated vs finished.
  - AUROC for predicting truncation from the first 4k tokens.
  - Feasibility gates: at least 40 truncated attempts in strata with σ̂ > 0; a statement-clustered MDE on the ratio below 0.5; Goedel's `max_position_embeddings` allowing 32k.
  - *R1:* H_cens must be predicted from the stage-0 hazard by length, not from the ratio thresholds 1 and 0.3.

**From B**
- **B1. The comparator must be in the same feasible action class,** and two classes are frozen:
  - (a) static selection from a stored pool, charging the whole pool;
  - (b) stopping at a stored prefix, charging all work up to it.
  - No information obtained after the stopping decision may enter it. Both reviews value this rule.
- **B2. Completeness of costs.** Every stage is charged, including failed attempts, retries and information acquisition. Missing logits are missing evidence. *R2:* the existing OR utilities exclude discarded failed-attempt work [OBS: C-0031], so they do not automatically meet B's requirement.
- **B3. Synthetic stored-pool known-answer check:** identical answers; a unique correct candidate; a known prefix cost; future provenance blocked from prefix decisions.
- **B4. An unchanged-artifact resource ladder for C-0026.**
  - Resource model: Y_i(H) = V_i·1{h_i ≤ H}, h(N) = aN^p, N*(H) = (H/a)^{1/p}.
  - Known-answer check: a resource-limited valid proof recovers; a type-invalid artifact never validates.
  - Truncated or no-body outputs are excluded from the primary estimand.
  - *R2:* use separate coordinates for recursion depth, heartbeats and wall time. *R1:* instantiate the model quantitatively, for example from BRIEF timings.
- **B5. A dependency-validity screen for C-0027** on existing obligation contexts. Unresolved cases stay unknown; no hole filling.
- **B6. Utility break-even for C-0028.** With T_i the position of the first accepted completion, ΔU = 100·P(L < T ≤ L′) − 0.5·E[Δktok]. Positive utility requires P(L < T ≤ L′) > 0.005·E[Δktok].
  - The three hypotheses are: censors useful completions; censors valid but expensive ones (Δacc > 0, ΔU ≤ 0); extends unsuccessful reasoning.
  - Plumbing check: truncate a stored accepted proof, restore its recorded suffix, re-check.
  - *R2:* the protocol must preserve earlier accepted completions and define the checker's evaluation points.
- **B7. Keep the three outcomes apart** (infeasible / falsified / imprecise) and account explicitly for uncovered families, including AIME.

**From review R1 (in neither candidate; it bears on everything in Proposal 1)**
- The record has a prospective, replicated gate-plus-selector policy, **OWN-EF-GJ on MathConstruct**: buy a second attempt if the first used more than 7,536 generated tokens, then let a code-running judge pick. Its utility over ONE [OBS: PREREG_DIFF lines 1974–2106]:
  - seeds 7/8: +3.31 [+1.36, +5.51];
  - seeds 9/10: +2.34 [+0.65, +4.20];
  - seeds 11/12: +1.34 [−0.16, +3.01];
  - pooled: **+2.33 [+1.06, +3.73]**.
- Other rows in the same window:
  - GJ-7536 − ONE on MathConstraint: +0.88 [+0.03, +1.65].
  - PROV-CONF − PROV2 on Euler: −0.15 [−1.18, +0.88].
  - The answer's own token log-probabilities are anti-informative: AUROC 0.437 / 0.378 (line 1735).
- GATE-JP's registered rationale is the whether/which split: a difficulty signal decides whether to buy, an instance signal decides which to keep.
- s_D can be computed from stored CIs: GATE-JP pooled SE ≈ 0.68, so MDE ≈ 1.9 U.
- The MathConstruct rows still need a grader audit (rule 14; E-0004).

## 3. Conflicts (not resolved here)

| # | Conflict | A says | B says | Cheapest resolving action | Cost |
|---|---|---|---|---|---|
| K1 | Is A's oracle an upper bound for the gate-plus-selector class? | (1−pass@1)(100r − 0.5t) is the ceiling | Only the same-class pathwise max over supported actions bounds a policy. R2: A's oracle buys attempt 2 even when the problem is unrecoverable, and uses unconditional t | Compute both quantities per problem on the same stored rows. Report E[B_i], A's oracle, and t conditional on Y₁ = 0 | 0 GPU-h, < 1 CPU-h (inside the prereg) |
| K2 | May the C-0026 diagnostic change artifacts? | Tactic swap (A3) and a supplied lemma (stage B) | Replay unchanged artifacts only; no tactic changes or new lemmas | Run B's unchanged ladder on the 10⁴ enumeration artifacts first. Run A3 only on artifacts the ladder does not recover; the order separates the two causes | Slurm CPU only |
| K3 | Is exact continuation from a stored 16k prefix feasible? | It is the exact counterfactual for the same trajectory | Only if tokenization, model configuration and session provenance support it; otherwise a fresh paired design | Check whether stored rows keep token ids or only detokenized text; grep for `</think>` and the chat template; read `max_position_embeddings` | ~0 (a grep and a config read) |
| K4 | Is the supplied-lemma stage powered? | MDE ≈ 0.25 at n = 27 | No prospective GPU run passes the gate yet. R1: with 9 template clusters, MDE ≈ 0.43 > 0.3. R2: tier-specific claims are not powered | Compute the clustered MDE (by template/kind) from per-statement outcomes stored in E-0002/METHOD-HINT; add templates if it is above 0.3 | 0 GPU-h, minutes of CPU |
| K5 | Is C-0024 resolved by E-0026? | Largely; one accounting step remains | It stays an identification problem; corrected final scores need not reproduce trajectories | On stored OR rows, count the problems whose hint, round count or stop changes between the old and new reader under matched seeds. Report the rescore − rerun difference only on matched trajectories | 0 GPU-h, < 1 CPU-h |
| K6 | Do arXiv:2506.15707 and 2506.12721 verify? (The reviews disagree; A cited them as "seen in search, not checked".) | — | R1: not located / ID unconfirmed. R2: exact titles found | The engine's automatic citation check on the refs block below | ~0 |

## 4. Dropped

| Item | Source | Reason (review) |
|---|---|---|
| Premise "about 15 selectors tie PHP", and the explanation "everything ties PHP = small instance part" | A P1 | **Fatal (R1):** contradicted by OWN-EF-GJ +2.33 [+1.06, +3.73]. **Fatal (R2):** the attribution is not identified |
| The "exact" difficulty/instance decomposition as a mechanism, and calling it new | A P1 | **R2 fatal:** pooled w ≠ conditional rates, conditional logit ≠ within-pair rate, LOO p̂ does not give conditional independence. **R1:** the "difficulty part" contains instance information through w, and the split is GATE-JP's registered rationale (rediscovery) |
| Within-pair thresholds 0.6/0.7 and the "≥ 50% instance part" criterion | A P1 | R2: not derived from the model |
| MathConstruct baseline = ONE, and the MathConstruct prior H1 | A P1 | R1: the baseline must be re-based on OWN-EF-GJ |
| "≈ +1 U difficulty part" on Euler, from Beta(0.66, 0.27) | A P1 | R1: those are ZIBB component parameters (π0 = 0.26) used without the zero atom, contradicting A's "plain BB" |
| MDE 4.7 as the oracle-vs-PROV2 MDE | A P1 | R1: it is P-PHP − PHP's MDE (E-0015/16), mis-tagged as E-0017 |
| "The trajectory component is bounded by 107" | A step 0 | R1/R2: 107 is the number of two-round PHP problems, not the number of changed trajectories |
| Under H0, "selection is closed as a §7 route on these families" | A P1 | R2: a bound below threshold closes only the frozen class and population. Re-scoped in the prereg |
| Stage B as evidence for C-0027, as meeting G-0010's `revive_if`, or as an "upper bound on what decomposition can buy" | A P2 | **R2 fatal:** solving with a free lemma does not show a true residual is easier at matched cost, and there is no dominance argument for a bound |
| "Stage B is powered (MDE 0.25)" | A P2 | R1/R2: not clustered, and not tier-specific. Now Conflict K4 |
| "Every 16k proof arm has U < 0" | A P2 | R2: does not follow from the cap; utility depends on charged tokens and the success denominator |
| H_cens/H_doom ratio thresholds 1 and 0.3 | A P3 | R1: assumes flat σ(T); replaced by a hazard-based prediction |
| Known-answer "continue an already finished attempt" | A P3 | R2: B's suffix-restoration check is the valid plumbing test |
| The ≥ 10⁶ arm of the unchanged-artifact ladder | B P2 | R1: both hypotheses predict zero recoveries there (worthless under the stage rule) |
| Static judge selection on MathConstruct as a *new* measurement | B P1 | R1: already answered (JUDGE − ONE −1.70, n.s., plus the τ-curve). Kept only as a replay check |
| "s_D has not been established" | B shared | R1: computable from stored CIs (GATE-JP SE ≈ 0.68 → MDE ≈ 1.9 U). Corrected, not removed |

## 5. Ranked shortlist (S1 experiments)

0. **Ledger reconciliation (not an experiment; precondition).** Import CONF-E2, the selection map, GATE-J, JUDGE-MC2, DIFF-T, SUBMIT-F (A) and GATE-JP/GATE-JP3, MCST, PROV-CONF (R1) as `observed` claims. These rows were not audited as E-ids. *Why:* C-0025 and C-0029 were written without them, and rediscovery is a listed process failure.
1. **E-0027: same-class headroom audit on stored computation rows** (merged P1; the prereg is below).
   - Cost: 0 GPU-h, ≈ 3 CPU-h.
   - Covers C-0024, C-0025 and C-0029 on every family with stored pools.
   - It is re-based on the strongest measured baseline per family (including OWN-EF-GJ) and resolves K1 and K5.
   - *Why first:* highest information per cost; it decides whether selection is a live route before any generation.
2. **C-0026 G1 execution vs structure** (merged P2).
   - Order: B's unchanged-artifact ladder (≤ 10⁴, separate resource coordinates) → A1 tactic curve → A2 route labels → A3 swap on unrecovered artifacts.
   - Then A's supplied-lemma stage only if the clustered MDE (K4) is below the predicted H_lemma − H_apply gap.
   - Cost: Slurm CPU, then ≤ 1 GPU-h.
   - *Why second:* sharp for one family, sets the teammate boundary, and its GPU step is still gated.
3. **C-0028 cap censoring, stored-trace preflight only** (merged P3).
   - Run K3 and A's feasibility gates first.
   - The hazard-based H_cens prediction and B's break-even inequality fix the endpoint.
   - A prospective continuation run happens only if the gates pass.
   - *Why third:* likely infeasible for lack of cases, and on G2 both hypotheses predict about 0.

## 6. Knowledge updates

```claims-jsonl
{"op":"add","id":"C-0032","kind":"observation","statement":"The pre-E-0001 computation record (PREREG_DIFF: CONF-E2, selection map, GATE-J, JUDGE-MC2, DIFF-T phase 1, SUBMIT-F) contains measured confidence and selection results absent from claims.jsonl: DeepConf tail confidence picks the right attempt in 0.70-0.79 of Euler one-right pairs and 0.45 on MathConstruct; CONF-TAIL - PROV2 U = -0.87 [-3.34, +1.53]; pooled free-signal AUROC 0.77-0.83 against within-pair rates 0.33-0.62; GATE-J +2.17 [-0.21, +4.69] U over ONE offline; JUDGE-MC2 -1.70 [-4.05, +0.64].","status":"observed","evidence":[{"type":"log","ref":"~/SJ/POSTECH/nlp/docs/prereg/PREREG_DIFF.md"},{"type":"file","ref":"candidates/A.md"},{"type":"file","ref":"reviews/R1.md"}],"parents":["C-0025","C-0029"],"predictions":[],"falsified_by":"Re-reading the cited PREREG_DIFF sections does not reproduce these values.","source":"A","notes":"Pre-loop rows, not audited E-ids. R1 verified CONF-E2 (lines 1873, 1885) and extends the import to GATE-JP/GATE-JP3, MCST, PROV-CONF: OWN-EF-GJ - ONE pooled +2.33 [+1.06, +3.73] on MathConstruct (seed pairs 7/8, 9/10, 11/12); GJ-7536 - ONE +0.88 [+0.03, +1.65] on MathConstraint; PROV-CONF - PROV2 -0.15 [-1.18, +0.88] on Euler; answer-token logprob AUROC 0.437/0.378. MathConstruct rows need a grader audit (rule 14, E-0004) before use. Corrects iteration-1 P5, not C-0029's text (R2)."}
{"op":"add","id":"C-0033","kind":"hypothesis","statement":"For a frozen action class (static selection from a stored pool, or prefix-stopping gate with K <= 3) on a correctly evaluated computation family, the same-class hindsight utility headroom over that family's strongest measured same-class baseline is below the family's prospective MDE.","status":"hypothesized","evidence":[],"parents":["C-0025"],"predictions":["Upper 95% limit of mean B_i (problem-clustered bootstrap) < MDE_f = 2.80*s_D/sqrt(n_f)"],"falsified_by":"Lower 95% limit of mean B_i > MDE_f for that class and family.","source":"both"}
{"op":"add","id":"C-0034","kind":"hypothesis","statement":"Where same-class headroom exceeds the MDE, free trace signals (provenance, tail confidence, tokens, agreement) do not convert it: held-out cross-fitted signal policies stay within MDE of the baseline and provenance adds no held-out proper-score gain beyond agreement among competing candidates.","status":"hypothesized","evidence":[],"parents":["C-0025","C-0029"],"predictions":["mean B_i lower 95% limit > MDE_f AND best cross-fitted signal policy - baseline < MDE_f AND held-out incremental log-loss gain of provenance given agreement CI includes 0"],"falsified_by":"Cross-fitted signal policy - baseline >= MDE_f with paired CI excluding 0 on that family.","source":"both"}
{"op":"add","id":"C-0035","kind":"hypothesis","statement":"Some free trace signal carries within-problem (instance) information that converts a detectable part of same-class headroom into held-out utility over the strongest measured baseline.","status":"hypothesized","evidence":[],"parents":["C-0025","C-0029"],"predictions":["On >= 2 families: cross-fitted signal policy - strongest baseline >= MDE_f, paired clustered CI excluding 0, with tau and K selection inside the bootstrap"],"falsified_by":"On every covered family the cross-fitted policy - baseline upper 95% limit < MDE_f.","source":"both"}
{"op":"add","id":"C-0036","kind":"hypothesis","statement":"Part of the G1 10^3 -> 10^4 failure boundary is an execution-resource limit: unchanged complete dev artifacts that failed on a resource error are accepted when only the binding resource limit is raised, following h(N) = a N^p per resource coordinate.","status":"hypothesized","evidence":[],"parents":["C-0026"],"predictions":[">= 1 recovery among resource-failure enumeration artifacts at 10^4; recovered boundary moves by r^(1/p) when the binding limit is multiplied by r, with (a, p) fitted on separate dev instances"],"falsified_by":"Zero recoveries across the frozen ladder with the known-answer check (resource-limited valid proof recovers) passing.","source":"both"}
{"op":"add","id":"C-0037","kind":"hypothesis","statement":"The G1 failures at >= 10^4 are structural: failing artifacts are invalid (V_i = 0), so raising execution resources recovers none of them, and the missing piece is a general size-parameter lemma (e.g. the period-counting lemma).","status":"hypothesized","evidence":[],"parents":["C-0026"],"predictions":["Zero ladder recoveries outside resource-failure strata; if the supplied-lemma stage passes its clustered power gate, statement success >= 0.4 at every N (H_lemma) vs <= 0.1 with lemma referenced in < 50% of attempts (H_apply)"],"falsified_by":"Unchanged artifacts recover under raised limits in the strata labelled structural, or the supplied-lemma stage shows success <= 0.1 with the lemma referenced (H_apply).","source":"both"}
{"op":"update","id":"C-0024","status":"open","notes":"A: E-0026 is the corrected-policy run C-0024 asks for. Remaining: identify the trajectory component on matched old/new OR trajectories with controls for generation randomness (B, R2). The '107' bound is withdrawn (it counts two-round PHP problems). Handled as step 0c of E-0027."}
{"op":"update","id":"C-0025","status":"open","notes":"Must be re-based on the record's strongest measured same-class baselines, including OWN-EF-GJ (+2.33 [+1.06, +3.73] U over ONE on MathConstruct, R1) after a grader audit. Answers are per frozen action class and population only. A's perfect-flag oracle is reported but is not treated as a bound (R2). Tested by E-0027 via C-0033 to C-0035."}
{"op":"update","id":"C-0026","status":"open","notes":"S1 design order: unchanged-artifact resource ladder at <= 10^4 with separate recursion/heartbeat/wall-time coordinates (B), then tactic capacity curve, route labels and tactic swap on unrecovered artifacts (A), then supplied-lemma stage only if its template-clustered MDE (R1: ~0.43 with 9 clusters) is below the predicted gap. The >= 10^6 arm of the ladder is dropped as non-discriminating. Hypotheses C-0036, C-0037."}
{"op":"update","id":"C-0027","status":"open","notes":"A supplied-lemma result cannot establish matched-cost residual ease or meet G-0010's revive_if (R2). S1 contributes only B's dependency-validity screen on existing obligation contexts; unresolved cases stay unknown."}
{"op":"update","id":"C-0028","status":"open","notes":"Stored-trace preflight first: continuation feasibility (token ids vs text, </think> marker, max_position_embeddings), >= 40 truncated attempts in sigma>0 strata, hazard-by-length H_cens prediction (R1), break-even P(L<T<=L') > 0.005*E[delta ktok] (B), suffix-restoration plumbing check. Prospective run only if gates pass; G1 and G2 reported separately."}
{"op":"update","id":"C-0029","status":"open","notes":"Confidence/logit signals were already measured before E-0001 (C-0032): within-pair rates 0.70-0.79 Euler, 0.45 MathConstruct; answer-token logprob AUROC 0.437/0.378 (R1). Investigated in E-0027 only conditional on C-0033 failing on a family. G-0007 remains binding."}
```

```refs-jsonl
{"id":"arXiv:2508.15260","title":"Deep Think with Confidence"}
{"id":"arXiv:2506.15707","title":"Every Rollout Counts: Optimal Resource Allocation for Efficient Test-Time Scaling"}
{"id":"arXiv:2506.12721","title":"Strategic Scaling of Test-Time Compute: A Bandit Learning Approach"}
```

```matrix-csv
arXiv:2508.15260,"Deep Think with Confidence","Reasoning-trace selection/filtering at test time","Model token confidence over a trace tail or lowest group tracks trace correctness","Confidence-based trace filtering and selection","Method paper (located by A and R1; details not re-read here)","In our record tail confidence selects the right attempt in 0.45 of MathConstruct one-right pairs and CONF-TAIL - PROV2 = -0.87 [-3.34,+1.53] U on Euler (C-0032)","Measured baseline for the instance-signal arm of E-0027 (C-0029)"
```

~~~prereg
# Preregistration — E-0027: Same-class decision headroom and signal conversion on stored computation pools

- Type: diagnostic
- Target claims: C-0025, C-0029, C-0024; hypotheses C-0033, C-0034, C-0035
- Question (one sentence): For each frozen action class and correctly evaluated computation family, is the same-class hindsight utility headroom over the strongest measured same-class baseline larger than the family's prospective MDE, and if so, do free trace signals convert it into held-out utility?

## Hypotheses under test & predictions
| Hypothesis (claim id) | Predicted outcome if true | Predicted outcome if false |
|---|---|---|
| No useful headroom (C-0033) | Upper 95% limit of mean B_i^c < MDE_f for class c on family f | Lower 95% limit of mean B_i^c > MDE_f |
| Headroom, but signals cannot claim it (C-0034) | mean B_i^c lower limit > MDE_f; best cross-fitted signal policy − baseline < MDE_f; held-out incremental log-loss of provenance beyond agreement (among competing candidates) has a CI containing 0 | Cross-fitted policy − baseline ≥ MDE_f with paired CI excluding 0 |
| Signals convert headroom (C-0035) | On ≥ 2 families, cross-fitted policy − strongest baseline ≥ MDE_f, CI excluding 0 | Every family's upper limit < MDE_f |

Reference values, not thresholds [INFER from OBS, candidate A, verified by R1]:
- A's perfect-flag oracle over ONE: Euler +5.4; MathConstruct +5.9 (≈ +3.6 over OWN-EF-GJ, per R1); OEIS +3.1 (pre-OEIS-REF; not used for the corrected population).
- Known MDE anchor: MathConstruct GATE-JP pooled SE ≈ 0.68 → MDE ≈ 1.9 U (R1).
- Euler oracle − PROV2 ≈ +4.2 at K = 2.

## Design
- Manipulated variable: the decision rule replayed on fixed stored trajectories. There are two frozen action classes:
  - **S (static):** pick one answer from a stored K-pool, K ∈ {2, 3}; the whole pool is charged.
  - **P (prefix/gate):** after attempt k ≤ 3, stop or buy attempt k+1, using only information available at that prefix; then select from the bought set. All bought work is charged, including discarded attempts and judge/selector tokens.
- Controlled variables:
  - the trajectories, grader and reader (frozen before analysis);
  - the problem populations (frozen IDs);
  - the cost accounting, U = 100·acc − 0.5·ktok, with every stage charged;
  - no information from after a stopping decision may enter it (B1).
- Strongest simple baseline, per family. Each is a member of the same class it is compared against:
  - OR: PHP under the gold-independent reader (E-0026). Its failed-attempt work is re-charged; if it cannot be, the row is marked incomplete-cost.
  - Euler: PROV2.
  - MathConstruct: OWN-EF-GJ (class P), plus ONE and plurality (class S).
  - MathConstraint: GJ-7536.
  - OEIS: ONE tool attempt on the post-OEIS-REF population.
  - AIME: absent unless compatible stored pools exist; reported as "no coverage".
- Model / data:
  - Stored gpt-oss rows on the NAS (`/NAS/SJ/POSTECH/nlp/results/x44`) and in `results/`.
  - OR: E-0026, seeds 1/2/5.
  - Euler: CONF-E2 seeds 14–17 (logprobs stored) and the E-0017/E-0018 rows.
  - MathConstruct: OWN-EF seeds 7–12 (seeds 5–8 with logprobs); MathConstraint: GJ-7536 rows.
  - OEIS: OEIS-REF rows.
  - Signals: provenance, tail confidence (only where stored), token count, agreement multiplicity, finish reason.
- Seeds: every stored seed per family (≥ 3 where available). Seed pairs that continue the same sessions are treated as one cluster, not as replications. A family with fewer than 3 independent seeds is reported as imprecise by construction.
- Known-answer / sanity tests:
  1. Synthetic pools (B3): identical answers give B_i = cost difference only; a unique correct candidate gives the exact oracle value; a known prefix cost is charged exactly; a planted future-only signal must have zero effect on class-P decisions.
  2. Planted signal (A3): s = Y + N(0, σ²), σ set so the within-pair rate is 0.80. The cross-fitted policy must recover the planted gain within its CI.
  3. Replay accounting (A4): the pipeline must reproduce the recorded ΔU of PROV2, CONF-TAIL, GATE-J, JUDGE-MC2, P-PHP and OWN-EF-GJ within their recorded CIs. This is an accounting check only, not mechanism validation.
  If any test fails, stop: the run is "infeasible as designed".

## Metrics
- Primary:
  - mean B_i^c = mean over problems of max_{a ∈ 𝒜_i^c} u_i(a) − u_i(b_i), with a paired, problem-clustered bootstrap 95% CI (10,000 resamples), per family f and class c.
  - MDE_f = 2.80·s_D/√n_f, where s_D is the paired per-problem SD of (strongest baseline − ONE) from the clustered bootstrap on the stored rows, using calibration seeds separate from the evaluation seeds where they exist.
- Secondary:
  - (a) A's perfect-flag oracle (1 − pass@1)·(100r − 0.5t), next to B_i, with t conditional on Y₁ = 0 (resolves K1).
  - (b) Cross-fitted (problem-grouped 5-fold) gate-plus-selector policies on the free signals: held-out ΔU against the baseline, with the choice of τ and K inside the bootstrap.
  - (c) Within-pair rate of each signal in one-right pairs.
  - (d) Held-out incremental log-loss of provenance given agreement, among competing candidates.
  - (e) Trace slices: tokens, finish reasons, truncation, provenance, tail confidence, failure kinds — on the problems that contribute headroom.
  - (f) Step 0c: the C-0024 matched-trajectory count and the rescore − rerun difference on OR.
- Evaluation first:
  - Step 0a: Claude labels 40 sampled MathConstruct disagreements (OWN-EF-GJ choice vs the alternative attempt) for grader and statement validity before any MathConstruct row is used; Codex audits the labels read-only.
  - Step 0b: likewise 20 OR disagreements under the E-0026 reader.
  - If more than 25% of the sampled disagreements are grader or statement defects, that family's row is reported as "grader-invalid", not interpreted.

## Decision rule (outcome → next action)
| Outcome | Interpretation | Claim status change | Next stage |
|---|---|---|---|
| Upper limit of B^c < MDE_f, for class c on family f | No detectable headroom for that class and population only | C-0033 noted per (f, c); C-0025 answered "no" for (f, c) only | If true on every covered family and both classes: S2 (generation-side gaps, per-attempt p) |
| B^c lower limit > MDE_f, but signal policy < MDE_f and (d) has a CI containing 0 | Headroom exists that no free signal claims | C-0034 noted for f; C-0029 re-scoped to a costed instance signal | S2 gap: a signal with positive within-pair information at a cost below the headroom |
| Cross-fitted policy ≥ MDE_f with CI excluding 0 on ≥ 2 families | Candidate route for a method | C-0035 noted; still exploratory (stored replay) | S3 hypothesis with a mathematical model, then an S6 prospective PoC registered with this MDE |
| CI straddles MDE_f | Imprecise | none | Report the n needed, (2.80·s_D/δ)²; no claim change |
| Known-answer test fails, rows missing, or costs incomplete | Infeasible as designed | none | Fix the pipeline or the coverage; re-register |
| A grader audit fails on a family | Family not evaluable | none for that family | Grader repair first (rule 14) |

## Budget
- Max GPU-hours: 0
- Max CPU: 8 CPU-h on gpu-server (A's estimate is ≈ 3 CPU-h). If the row inventory implies more, stop and re-estimate before continuing.
- Max wall-clock: 24 h, including the 0a/0b labelling and Codex's read-only audit.

## Pseudocode
```
freeze(populations, grader/reader versions, cost accounting, signal list, seeds->clusters)
assert known_answer_synthetic() and planted_signal_recovered() and replay_matches_recorded_CIs()
for fam in [OR, Euler, MathConstruct, MathConstraint, OEIS_REF, AIME?]:
    rows = load_stored(fam);  if missing: report("no coverage"); continue
    if fam in {MathConstruct, OR}: audit = label_disagreements(rows, n=40 or 20)
        if audit.defect_rate > 0.25: report("grader-invalid"); continue
    sD  = clustered_boot_sd(baseline(fam) - ONE, calib_seeds(fam));  MDE = 2.80*sD/sqrt(n(fam))
    for cls in [STATIC(K=2,3), PREFIX(K<=3)]:
        A_i = supported_actions(rows, cls)          # prefix actions see only prefix info
        B_i = max_a u(i,a) - u(i, baseline_in_class(fam, cls))
        ci_B = clustered_bootstrap(mean, B_i)
        oracle_A = (1-pass1)*(100*r - 0.5*t_given_Y1_wrong)       # K1, reported only
        if ci_B.low > MDE:
            pol = crossfit_grouped(signals, cls, grid=(tau,K), folds=5)
            ci_pol = clustered_bootstrap(heldout_dU(pol, baseline), include_selection=True)
            wp = within_pair_rates(signals); ll = incr_logloss(prov | agreement)
        classify(ci_B, ci_pol, ll, MDE) -> outcome row of decision table
OR_step0c: matched old/new trajectories -> count changed; rescore - rerun on matched only
slice_traces(headroom problems: tokens, finish, truncation, provenance, tail-conf, failure kind)
```
~~~