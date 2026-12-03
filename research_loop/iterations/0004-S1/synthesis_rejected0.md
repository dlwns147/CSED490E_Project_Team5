# Synthesis — iteration 4, S1 (Diagnose)

**Status.** Both candidates follow the 2026-12-02 operator directive and propose the same two 0-GPU diagnostics. They are (I) priced hindsight headroom on stored computation rows and (II) an unchanged-artifact resource ladder on G1 dev. The reviews split on the preferred base (R1 prefers B, R2 prefers A). Each finds fixable flaws in both candidates and fatal-as-written flaws in both proof designs. [OBS:reviews/R1.md] [OBS:reviews/R2.md]

This synthesis merges the surviving parts into one lockable preregistration with two independently decided parts (see the note before the prereg block).

**What I checked as synthesizer (file reads only; no outcomes measured):**
- `poc/asc2_offline.py` and `poc/php_or_r.py:13,17-93`: the E-0026 ASC-2 rule, `SEED=73`, and the `cgrade` OR reader.
- `poc/run_lean.py:61-136`: `check` does not verify axioms; the timeout fallback of `check_batch` drops the axiom check.
- `host/proof/kit_gen/dev.jsonl`: the header shows `maxHeartbeats 0`.
- One stored G1 row in `results/proof/lean_goedel_kitg_dev.jsonl`: fields `name, sample, text, body, out_tokens, finish, ok, ok_native, errors`; errors are truncated first lines.
- `PREREG_DIFF.md:1702-1709, 2459-2473, 2786-2795`.

Where I filled a gap that neither candidate closed, the text is marked **[synthesis fill-in]** so the checker can contest it.

---

## 1. Convergent

Agreement is recorded here as shared proposals, not as evidence.

1. **Two diagnostics, computation first.** Both rank priced hindsight headroom (C-0025, C-0033) first and the G1 dev ladder (C-0036 vs C-0037) second. Both defer C-0034/C-0035 conversion, C-0024 and the donor and static-W items. [OBS:candidates/A.md] [OBS:candidates/B.md]
2. **The same prefix-priced oracle.**
   - A's O^P_K = max_{k≤K}[100·max_{j≤k} y_j − 0.5·Σ_{l≤k} t_l] is B's O_iK.
   - A's static O^S_K is B's static-pool oracle.
   - Both state that per-attempt pricing makes discarded attempts free. B's wording of why is the cleanest (R2).
   - For every feasible policy π restricted to the same acquisition path, U_i(π) ≤ O_iK. [OBS:candidates/A.md §1.1] [OBS:candidates/B.md] [INFER]
3. **Comparator facts.**
   - ASC-2 (stop if attempts 1 and 2 agree, else buy a third; answer = last non-empty) is a K = 3 prefix policy.
   - PHP uses hinted acquisitions, so independent seeds cannot supply its counterfactual continuations.
   - [OBS:poc/asc2_offline.py:11-18] [OBS:poc/php_or_r.py:78-81] [OBS:candidates/A.md item 3] [OBS:candidates/B.md]
4. **Shared design elements.**
   - Average over all ordered seed tuples within a problem, and bootstrap problems, not tuples.
   - Use 10,000 paired problem-clustered resamples, with Holm correction on the directional tests against 2 U.
   - Read OR with `or_reader`.
   - Write a dedicated new driver; do not execute `asc2_offline.py` unchanged. [OBS:candidates/A.md §1.4] [OBS:candidates/B.md]
5. **Rule-11 preflight.** Before any mean is interpreted, report n, s_D, the cluster SE and MDE ≈ 2.80·s_D/√n. Underpowered cells cannot support absence of headroom. [OBS:candidates/A.md §1.4] [OBS:candidates/B.md]
6. **The proof diagnostic changes limits only.**
   - Body bytes are preserved; there is no repair, lemma, tactic swap or generation.
   - Acceptance needs a standard-axiom check.
   - Controls: a planted resource-limited valid proof recovers, its wrong-count twin stays rejected, and previously accepted dev proofs re-accept.
   - Truncated bodies are excluded. [OBS:candidates/A.md §2] [OBS:candidates/B.md]
7. **Three-outcome reading of the ladder.**
   - A recovery supports a local resource explanation for that artifact.
   - Zero recoveries after a complete run with passing controls falsify only the finite-ladder prediction. Invalidity, a missing lemma and "valid but beyond the ladder" are left unresolved.
   - Report existence at the artifact level only; there is no population rate.
   - With unchanged generation tokens, ΔU = 100·Δacc, and CPU is reported separately. [OBS:candidates/A.md §2.5-2.7] [OBS:candidates/B.md] [INFER]
8. **No graveyard item is revived.** A explicitly does not revive G-0005. [OBS:candidates/A.md Parking lot] [OBS:candidates/B.md]

## 2. Divergent (survived review, with the repairs the reviews require)

### From A
- **A1. The oracle hierarchy.**
  - O^S ≤ O^P ≤ O^hi pathwise.
  - O^hi (the directive's literal B_K) is used only in the support direction, because O^hi ≥ O^P. R2 calls this "correct" and R1 retains it.
  - Two pieces of bookkeeping come with it:
    - the identity B_b = B_ONE − (ū_b − ū_ONE);
    - the split of each B into a correctness part and a cost part. A stopping-dominated split points to a stopping-detector gap; a selection-dominated split points to a selection-signal gap. [OBS:candidates/A.md §1.1] [OBS:reviews/R1.md] [OBS:reviews/R2.md]
- **A2. Inventory facts that change the proof design.** R2 re-checked them; R1 retains the heartbeat fact.
  - All 120 dev headers set `maxHeartbeats 0`, and no `maxRecDepth` is set, so Lean's default of 512 applies.
  - Among G1 ≥ 1e4 attempts: 360 in total, 91 truncated, 209 carrying maxRecDepth, 54 with "rfl failed", and 0 heartbeat or timeout errors.
  - Every complete body contains `have` (269/269).
  - The raised-depth precedent is `amc12_2001_p5` at maxRecDepth 100000. A attributed it to a kit_fin statement, which R1 corrected.
  - A's split of 184 recursion-only attempts (69/61/54 by tier) is A's count; R2 accepted it but did not re-count it.
  - [OBS:candidates/A.md items 7-9] [OBS:reviews/R2.md checks] [OBS:reviews/R1.md evidence 3]
- **A3. Concrete controls.**
  - Accounting replay of the E-0026 OR rows (ONE 82.82/1.17k/82.23; ASC-2 83.78/2.54k/82.51; PHP 83.78/2.37k/82.60) and of the corrected Euler ASC-2 − PHP rows (−5.79 to −6.98 U). R1 adds that the replay must use the historical fixed orders, separately from the averaged estimand.
  - Exact cases with hand values; R2 adds that the two W answers must be identical.
  - A brute-force cross-check of the vectorised code.
  - A planted Lean control (N₀ = 20,000, c = 2,857) with a c + 1 negative.
  - Body sha256 checks.
  - An axiom check that excludes `sorryAx` and `Lean.ofReduceBool`.
  - Error-transition strata.
  - [OBS:candidates/A.md §1.5, §2.4] [OBS:PREREG_DIFF.md:2791-2793, 2471-2472] [OBS:reviews/R2.md]
- **A4. A planning power window computed before the run.** R2 reproduced it from A's formula: decidable support/falsification windows OR 1.34/3.00, Euler 0.47/8.61, MathConstruct (95 clusters) 0.31/12.8, OEIS-REF 0.21/19.5. Repairs:
  - OEIS-REF is diagnostic only.
  - R1 notes that M = 110 is unverified and the window ignores Holm. R2 notes MathConstruct should use the cluster row.
  - The prereg recomputes the window with the multiplicity-adjusted z and the measured M in a masked `power.json`. [OBS:candidates/A.md §1.2(b)] [OBS:reviews/R1.md] [OBS:reviews/R2.md]
- **A5. OR-PHP cost.** OR-PHP's cost excludes discarded failed-attempt work (C-0031). So B vs PHP-OR is a lower bound, conditional on complete oracle costs (R1). PHP is cross-class, so this affects reporting only. [OBS:candidates/A.md §1.4] [OBS:reviews/R1.md]
- **A6. The exchangeable-answer-law model, repaired and descriptive only.**
  - A's closed form omitted the empty-answer fallback.
  - With per-attempt correct mass p, empty mass e, and collision s = Σ over non-empty v of π_v², ASC-2's accuracy is p² + p(1 − s) + e·p(1 − p + e). R2 derived the e term; I re-derived it here. [INFER]
  - A rejection rejects the **i.i.d. answer-law model**, not exchangeability (R1).
  - It is kept as a secondary seed-block test (R2: "honest" if relabelled), with no claim decision. [OBS:candidates/A.md §1.2(a)] [OBS:reviews/R1.md fatal 1] [OBS:reviews/R2.md]
- **A7. Masked `power.json` reviewed by Codex before unmasking, and an intersection-union falsification rule over comparators.** [OBS:candidates/A.md §1.4] [OBS:reviews/R2.md]
- **A8. Traces per headroom contributor:**
  - finish reason and truncation;
  - token quantiles;
  - execution provenance;
  - failure kind;
  - (p̂, ŝ). [OBS:candidates/A.md §1.4]
- **A9. Parking lot.** If manifest step 0 confirms that MathConstruct's 12 OWN-EF seeds share one configuration, G-0005's "≥ 12 seeds" precondition is only **partly** met. Not revived. [OBS:candidates/A.md]

### From B
- **B1. Only same-class comparators decide C-0033.**
  - A K = 2 version of ASC-2 must be named explicitly.
  - A PHP-path oracle would need PHP's stored hinted prefixes.
  - Both reviews adopt this (R1 fatal 2 against A; R2 fixable). [OBS:candidates/B.md] [OBS:reviews/R1.md] [OBS:reviews/R2.md]
- **B2. Missing acquisition costs make a comparison infeasible; never silently discard expensive failures.** Conflicting duplicate rows likewise make the affected comparison infeasible. [OBS:candidates/B.md]
- **B3. Deterministic accounting cases.**
  - Every candidate correct, first prefix 2 ktok, comparator 8 ktok: planted headroom exactly 3 U.
  - An all-wrong, positive-cost case that catches "discarded attempts are free" accounting.
  - R1 and R2 keep these alongside a stochastic, clustered check. [OBS:candidates/B.md] [OBS:reviews/R1.md fixable 4] [OBS:reviews/R2.md]
- **B4. Inference guards.**
  - Bonferroni simultaneous comparator intervals, with bounds [min_b L_b, min_b U_b] for B_*.
  - "A partial run cannot falsify."
  - Statement success is kept separate from attempt recovery. [OBS:candidates/B.md]
- **B5. Resolve the real proof source before submitting, and freeze effective limits.** If an internal option overrides an intervention, that coordinate is unmanipulable. R1 adds that coordinates set to 0 are inactive. [OBS:candidates/B.md] [OBS:reviews/R1.md fixable 2]

## 3. Conflicts (not resolved by argument)

| # | Conflict | Positions | Cheapest resolving action | Cost |
|---|---|---|---|---|
| 1 | Grading-defect adjustment | A: q_U·C₊ shift. R1: invalid (assumes defects are not concentrated on large contributions; intermediate items uncovered). R2: keeps it. B: worst-case bounds for unresolved labels; the sample does not estimate prevalence. | Prereg adopts the R1/B-valid worst case over the only problems a grade change can move. If that bound blocks a decision, label all of that problem set for that family. A's adjustment is reported as descriptive only. | 0 GPU-h; Claude labels 40 per family; full-set labelling only on demand |
| 2 | Euler/MathConstruct decidability | A: "Euler expected imprecise" (anchored on the +5.4 U perfect-flag value). R2: wrong anchor; the pass@k record (Euler 45.1→60.8 at 8.3k; mcong 72.4→86.3 at 5.3k) puts headroom far above 2 U, a different configuration and order of magnitude only. | Step 0c: compute the record-based expectation with the formula in the prereg before unmasking, and pre-declare each cell's eligibility. | Minutes, 0 GPU-h |
| 3 | Proof ladder: coordinates, endpoints, budget | A: maxRecDepth 512 → 2,097,152, raised stack, 120 CPU-h. B: ×2/4/8 on recursion, heartbeats and wall time plus a joint ×8, 8 CPU-h. R2: B's ladder cannot discriminate (heartbeats inactive; top rung 4,096 < 100,000) and does not fit in 8 CPU-h. R1: A conflates stack with depth. | Prereg uses A's depth ladder, with stack raised only as a separately labelled joint step (R1). Runtime is projected from the rung-1 replay of the first 10% of the hash-ordered queue. | ≤ ~5 CPU-h for the projection |
| 4 | Route-based scaling calibration (A's Stage A) | A: in the design. B: deferred. R1/R2: beyond the minimal core, and R2 shows the ENUM class is empty. | Deferred. The prereg keeps only a single-route d(N) fit from the planted control's N₀ scan, which the control needs anyway. | Within the control budget |
| 5 | Audit size | A: 40 per family (30 contributors + 10 "comparator right, all wrong"). B: ≤ 20 per cell from oracle–comparator disagreements. | Prereg: 40 per family, hash-sampled from the grade-sensitive set Q_f. Defects are problem-level, which covers both designs' frames. | 0 GPU-h |
| 6 | Preferred synthesis base | R1: B. R2: A. | Not resolved. Each element is merged on its review outcome. | — |
| 7 | Driver path | A: `poc/headroom_k.py` plus tests. B: `poc/headroom_priced.py`. | Use A's name (it comes with a named test file). Naming only. | — |

## 4. Dropped

| Item | Source | Review reason → replacement |
|---|---|---|
| ASC-2 closed form without the empty fallback; "seed-split CI excludes 0 ⇒ non-exchangeability (new claim)" | A | R1 fatal 1, R2 fixable → A6 repaired form, descriptive, relabelled as an i.i.d.-model test |
| Deciding C-0033 through cross-class comparators (ASC-2 at K = 2, PHP, static cells vs ASC-2) | A | R1 fatal 2, R2 fixable → same-class decision sets; cross-recipe contrasts reported only |
| q_U·C₊ / q_U′·C₋ as a decision bound | A | R1 fatal 3 → worst-case bound (Conflict 1); A's version kept as descriptive |
| "Enumeration bodies are valid by construction"; route-based reading of C-0036 vs C-0037 | A | R1 fatal 4, R2 evidence: the 54 "rfl failed" attempts and transcription errors show bodies can be invalid |
| ENUM class and recoverable set R̂ as frozen; Stage A calibration on 28 bodies | A | R2 fatal 2 (269/269 bodies contain `have`, so R̂ is empty), R1/R2 minimality → binding-step localisation at the replay; planted-only d(N) |
| Required P(LCL > 2) = 0.80 ± 0.04 in the planted check | A | R2 fatal 1 (a correct pipeline gives ≈ 0.91 one-sided) → coverage-only check |
| Unconditional "no enumeration recovery at 1e9" | A | R1 (its own ~300 s example is below 1,800 s) → 1e9 reduced ladder, descriptive |
| Clopper–Pearson population intervals on a finite census | A | R1 → counts only |
| Excluding error rows; 1% cost-uncertainty screen | A | R1 → error rows kept, graded wrong, charged; missing cost → accuracy-only |
| Deduplication by body hash alone | A | R1 → (statement name, header, body) |
| PROOF.md raised-depth attribution to a kit_fin statement | A | R1 → amc12_2001_p5 |
| Heartbeat and wall-time multiplier ladder ×2/4/8 plus joint ×8; 8 CPU-h proof ceiling | B | R2 fatal 1, R1 fixable 2 → A's depth ladder (Conflict 3) |
| "Expected local proof-results path absent" | B | R1, R2: the file exists (960 rows) |
| Deterministic planted case as the only known-answer check | B | R1, R2 → kept, supplemented with stochastic and clustered checks |
| Power deferred entirely to preflight; K = 2 comparator left undefined | B | R2 → A4 window plus the named K = 2 set |

No fabrication was found by either review, and no paper is cited by either candidate. [OBS:reviews/R1.md] [OBS:reviews/R2.md]

## 5. Ranked shortlist

1. **E-0029 Part I: priced same-class hindsight headroom, (family × K × class), 0 GPU-h, ≤ 8 CPU-h.**
   - Decides C-0033 per cell, gates C-0034/C-0035, and tells a stopping gap from a selection gap.
   - OR is the cell whose direction is genuinely uncertain (R2).
2. **E-0029 Part II: G1 dev unchanged-artifact maxRecDepth ladder with error unmasking, 0 GPU-h, ≤ 120 Slurm CPU-h.**
   - Discriminates C-0036 from the invalidity component of C-0037 at the artifact level.
   - It ranks second because the inactive heartbeat and timeout coordinates reduce it to one real coordinate, and its zero-recovery outcome is partly non-discriminating.
3. **Deferred (directive):**
   - C-0034/C-0035 conversion (only after Part I establishes headroom);
   - C-0024 reader-action bounds;
   - route-calibrated scaling (A's Stage A);
   - same-class comparators for static S_K cells.

## 6. Knowledge updates

```claims-jsonl
{"op":"add","id":"C-0038","kind":"observation","statement":"Stored KIT-G dev G1 Goedel attempts at N>=1e4: 360 attempts, 91 truncated (finish=length), 209 with a 'maximum recursion depth' error, 54 with 'rfl failed', 0 heartbeat or timeout errors; all 120 dev headers set maxHeartbeats 0 and none sets maxRecDepth (Lean default 512); all 269 complete bodies contain `have`. The only manipulable resource coordinate for unchanged artifacts is recursion depth (plus thread stack as a joint coordinate).","status":"observed","evidence":[{"type":"log","ref":"~/SJ/POSTECH/nlp/results/proof/lean_goedel_kitg_dev.jsonl"},{"type":"log","ref":"~/SJ/POSTECH/nlp/host/proof/kit_gen/dev.jsonl"},{"type":"log","ref":"reviews/R2.md"}],"parents":["C-0026"],"predictions":[],"falsified_by":"A recount of the same files gives different totals.","source":"A","notes":"Counts from A's inventory, re-checked by review R2. A's recursion-only split 184 (69/61/54 by tier) and the 28 accepted 1e3 proofs were not re-counted; the E-0029 manifest recomputes them. Stored error lists are truncated first lines."}
{"op":"add","id":"C-0039","kind":"hypothesis","statement":"Within a problem, stored independent attempts of a fixed configuration are i.i.d. draws from an answer law (correct mass p, empty mass e, non-empty collision s), so the accuracy part of prefix-oracle headroom over ASC-2 at K=3 equals E[1-(1-p)^3 - p^2 - p(1-s) - e p(1-p+e)].","status":"hypothesized","evidence":[],"parents":["C-0033"],"predictions":["On Euler (seed blocks 1-3 vs 4-6) and MathConstruct (1-6 vs 7-12), the problem-clustered 95% CI of (measured on block A - predicted from block-B U-statistics) contains 0"],"falsified_by":"That CI excludes 0 on a family; this rejects the i.i.d. answer-law model, not exchangeability.","source":"A","notes":"A's closed form repaired with the empty-answer term (R2, R1). Descriptive secondary in E-0029 Part I; it does not enter the C-0033 decision."}
{"op":"update","id":"C-0033","status":"hypothesized","source":"both","notes":"Tested by E-0029 Part I. Decided only for prefix cells P_2/P_3 against same-class sets fixed a priori: P_3 = {ONE, ASC-2}, P_2 = {ONE, LAST-2}. ASC-2 is a K=3 prefix policy. PHP (hinted path) and O^hi are cross-class or clairvoyant and are reported only; O^hi may support but never falsify. Static S_K cells have no same-class comparator in the frozen set and are not decided this iteration. Decisions use the Holm-across-cells IUT rule and must survive the worst-case grading bound."}
{"op":"update","id":"C-0025","status":"open","source":"both","notes":"Answered per (family, K, prefix class) by E-0029 Part I; OEIS-REF is diagnostic only (n=55). A falsification on Euler or MathConstruct may be foreseeable from the pass@k record (R2); it shows opportunity, not an implementable selector."}
{"op":"update","id":"C-0026","status":"open","source":"both","notes":"Heartbeats are unlimited and no timeout or heartbeat failures are stored (C-0038), so earlier designs over recursion, heartbeat and wall-time coordinates are void. E-0029 Part II uses a maxRecDepth ladder, with stack as a separately labelled joint step. The ENUM route classifier is dropped (empty class); route-calibrated scaling is deferred."}
{"op":"update","id":"C-0036","status":"hypothesized","source":"both","notes":"Tested by E-0029 Part II. The registered 1e4 existence prediction is decided on the 1e4 tier only; recoveries at 1e6/1e9 support local resource limitation without meeting that prediction (R1). A partial run cannot falsify. Scaling h=aN^p is tested only descriptively, on the planted single route."}
{"op":"update","id":"C-0037","status":"hypothesized","source":"both","notes":"Statement truth does not make a submitted rfl/simp body valid, and tactic failure does not establish semantic falsity (R1). Invalidity is read only from R->L error unmasking at a recovered depth; finite-ladder non-recovery with persistent R/T/S is unresolved. The missing-lemma component is outside E-0029."}
{"op":"update","id":"C-0034","status":"hypothesized","source":"both","notes":"Deferred by the 2026-12-02 directive until E-0029 Part I establishes headroom above 2.0 U in some prefix cell."}
{"op":"update","id":"C-0035","status":"hypothesized","source":"both","notes":"Deferred by the 2026-12-02 directive; the donor identification conflict remains open."}
{"op":"update","id":"C-0024","status":"open","source":"both","notes":"Deferred by the 2026-12-02 directive; no change to the iteration-3 scope."}
```

**Note on the single prereg block.** The directive asks to lock two fully specified 0-GPU preregs. The phase format allows exactly one `prereg` block. Both are therefore registered as **E-0029 with two parts**:
- Each part has its own manifest, known-answer tests, inference, decision rule and audit verdict.
- Infeasibility of one part does not change the interpretation of the other.
- If the engine supports two locks, split at "PART II" into E-0030 with no text change.

E-0029 supersedes the non-executable E-0028 draft. The E-0027 and E-0028 lock hashes are preserved and neither is executed.

~~~prereg
# Preregistration — E-0029: (I) priced same-class hindsight headroom; (II) G1 dev maxRecDepth ladder

- Type: diagnostic (Part I), discriminative (Part II)
- Target claims: Part I C-0033, C-0025 (C-0039 secondary); Part II C-0036, C-0037, C-0026
- Question: (I) For each correctly evaluated, fully charged computation family and prefix class P_K (K=2, K=3 separately), is the same-class hindsight headroom over the strongest frozen same-class comparator below or above 2.0 U? (II) Do unchanged, complete G1 dev artifacts (N>=1e4) that failed on maxRecDepth get accepted when only the recursion limit is raised?
- Supersedes the non-executable E-0028 draft. E-0027 and E-0028 hashes are preserved and not executed.
- Executor: Claude (code, runs, labels). Codex: read-only review of manifests, power.json and the audit.
- Parts are independent: each gets its own outcome label (supported/falsified/imprecise/infeasible).

# PART I — Priced same-class hindsight headroom

## Hypotheses under test & predictions
Notation:
- u_ij = 100*y_ij - 0.5*t_ij, with t = generated ktokens (out_tokens/1000). This is the project convention (poc/tir_score.py:6); prompt tokens are never charged, for any arm.
- Ordered tuple sigma = K distinct eligible seeds. Every quantity is averaged over all ordered tuples within a problem.
- O^P_K = max_{k<=K}[100*max_{j<=k} y_j - 0.5*sum_{l<=k} t_l]   (prefix oracle; decides C-0033)
- O^S_K = 100*max_{j<=K} y_j - 0.5*sum_{l<=K} t_l             (static oracle; descriptive)
- O^hi_K = max_{j<=K} u_j                                      (directive's literal B_K; support direction only)
- Pathwise: O^S <= O^P <= O^hi.
- For comparator b: D_i^{x,b} = mean_sigma O^x_{K,i} - mean_sigma u_i(b), and B^{x,b} = mean_i D_i^{x,b}.
- Model: any prefix policy pi on the same independent acquisitions has U_i(pi) <= O^P_{K,i}. So B^P vs the strongest same-class comparator bounds the useful improvement of every P_K policy.

| Hypothesis | Predicted if true | Predicted if false |
|---|---|---|
| C-0033 (per family f, class P_K) | UCL(B_*) < 2.0 U, where B_* = min_{b in C(P_K)} B^{P,b} | LCL(B_*) > 2.0 U |
| C-0039 (secondary, descriptive) | Seed-block CI of (measured - predicted accuracy part of B^{P,ASC-2}_3) contains 0 | CI excludes 0 (i.i.d. answer-law model rejected) |

Record-based expectation (step 0c, computed before unmasking; R2's argument):
- Euler and MathConstruct B_* are plausibly well above 2 U, so the informative uncertainty is concentrated in OR.

## Design
- Manipulated variable: the decision rule replayed on stored trajectories (oracles vs fixed comparators).
- Controlled variables: model (gpt-oss-120b, medium effort), stored rows, reader/grader versions, token convention, seed eligibility, K.

Comparators, fixed now:
- ONE = attempt 1 of the ordered tuple. [synthesis fill-in] Without ONE, a comparator worse than stopping at one attempt could define "strongest": Euler ASC-2 U 41.85 vs ONE 46.77 (PREREG_DIFF:2464).
- ASC-2 = attempts 1 and 2; stop if both are non-empty and equal; else attempt 3. Answer = attempt 2 on agreement, else the last non-empty answer, graded by that attempt's own grade (php_or_r.py:78-81). Plurality is descriptive only.
- LAST-2 = ASC-2 capped at two purchases: always buy 1 and 2; answer = last non-empty.
- PHP = stored rows where available: OR agg/php_or_r_{set}_s73.jsonl (E-0026); Euler agg/php_eul_s73_*.jsonl. Fields correct, tokens.

Same-class decision sets:
- C(P_3) = {ONE, ASC-2}
- C(P_2) = {ONE, LAST-2}
- Static S_K: no same-class comparator in the frozen set, so O^S is descriptive only.
- PHP and O^hi contrasts are cross-recipe: reported, never decisive. OR-PHP cost is incomplete (C-0031), so B vs PHP-OR is a lower bound.

Data (stored, gpu-server /NAS/SJ/POSTECH/nlp/results/x44 = T.R; Part I runs there as a CPU job via `python -m rloop job --`):

| Family | Attempt files (eligible seeds) | Correctness / equality | Cluster | Role |
|---|---|---|---|---|
| OR (2,596) | tirsub3_S0_{set}_medium_s{1,2,5}.jsonl, set in vsimpl_or.SETS | php_or_r.cgrade(set) (or_reader); equality vsimpl_or.same on reader preds | problem | decision |
| Euler (170) | tirsub3_S0_{euler,eulert}_medium_s{1..6}.jsonl | answer via ma_effort.ans + run_compute.norm; gold run_compute.problems; string equality | problem | decision |
| MathConstruct mcong (276 inst / ~95 problems) | tirsubf_OWN_mcong_medium_s{1..12}.jsonl | grader of E-0004's corrected analysis re-applied to stored finals; equality on the parser's canonical object; unparseable never agrees | problem (instance suffix stripped) | decision |
| OEIS-REF (55) | agg/oeisref_REF_s{4,5,6}.jsonl | stored correctness; exact equality of the pred vector; empty/error never agrees | sequence | diagnostic only |

Step 0a — manifest (no correctness field read):
- Eligible seed: its config fingerprint (model, effort, prompt hash, tool cap, script) equals the family's modal fingerprint.
- Eligible problem: a row exists in every eligible seed (and in PHP where used).
- Error rows are kept: graded wrong, charged their recorded out_tokens.
- A row with a missing (null) out_tokens makes that family's utility cells accuracy-only.
- Identical duplicates: keep the first. Conflicting duplicates: exclude the problem and list it; a cell is infeasible if >1% of its problems are excluded (B2).
- Fewer than K eligible seeds: that K is infeasible.
- Write manifest.json: ids, seeds, file sha256s, error/zero-token counts, exclusions. Hash it before any y is read.

Step 0b — known-answer and sanity tests (poc/tests/test_headroom_k.py; any failure = infeasible as designed):
1. Directive planted test, at each decision family's n and cluster count:
   - D_i = 100*Bern(0.03) + N(0,1); planted mean 3.0.
   - MathConstruct variant: Bern shared by all instances of a problem (clustering control).
   - One fixed-seed dataset (seed 20261202) must contain 3.0 in its 95% interval.
   - Over 1,000 datasets, coverage must lie in [0.90, 0.985] (the tolerance B proposed in iteration 3).
   - No power-equality clause.
2. Deterministic cases (B3), zero variance:
   - All attempts correct, attempt 1 = 2 ktok, comparator = 8 ktok: B^P vs comparator = 3.000.
   - All wrong, 2 ktok each, distinct answers: O^P_3 = -1, O^S_3 = -3, O^hi_3 = -1; B^P_3 vs ONE = 0; B^P_3 vs ASC-2 = 2.
3. Exact case, zero tokens, m = 3, answers (W, W, R) with the two W identical:
   - ASC-2 accuracy 0 in all 6 orders.
   - B^{P,ASC-2}_3 = 100; B^{P,ONE}_2 = 66.67 - 33.33 = 33.33.
   - Answers (R, R, R): every B = 0.
4. Invariants:
   - O^S <= O^P <= O^hi per problem.
   - D^{P,ASC-2}_3 >= 0 per problem.
   - K = 1 vs ONE gives B = 0.
   - An independent brute-force enumerator matches the vectorised code to 1e-9.
5. Historical accounting replay (fixed orders, separate from the averaged estimand):
   - OR order (1,2,5): ONE 82.82%/1.17k/82.23, ASC-2 83.78%/2.54k/82.51, PHP 83.78%/2.37k/82.60, to ±0.01.
   - Euler orders 5/6/1, 5/1/6, 6/5/1, 1/6/5: ASC-2(last) - PHP utility -5.79 to -6.98, to ±0.05 U.

Step 0c — record-based expectation (planning only, tagged INFER):
- From PREREG_DIFF:1703-1707, compute E[O^P_K - u_ONE] ≈ 100*(pass@K - pass@1) - 0.5*tbar*sum_{k=2..K}(k-1)*(pass@k - pass@{k-1}) for Euler and MathConstruct.
- Subtract (u_b - u_ONE) from the stored S0 rows to get the plausible mu per cell.
- OR has no pass@k row: its plausible mu is "unknown".

Step 1 — evaluation first (rule 14), before cell means are unmasked:
- Q_f = problems whose answers across all eligible seeds and comparators include >= 2 distinct non-empty values. Only these can change D_i under a gold or grader correction.
- Claude labels 40 problems per decision family, hash-ordered by sha256(id||"E-0029"), for gold, grader or specification defects; Codex audits the labels read-only.
- Audited defects are corrected in the analysis. A sample defect rate >25% makes the family not evaluable.
- Worst-case shift [synthesis fill-in implementing R1/B]:
  - q_U = Clopper-Pearson 95% upper bound on the defect rate in Q_f.
  - Delta_i = 200 + 0.5*T_iK (ktok).
  - Delta_f = (1/n) * sum of the ceil(q_U*|Q_f minus sample|) largest Delta_i among unaudited Q_f problems.
- A's q_U*C+ adjustment is reported as descriptive only.

Step 2 — masked power (Codex reviews before unmasking). power.json per cell (f, K, class, comparator):
- n, cluster count, s_D, cluster SE, deff, measured M, Delta_f;
- MDE_basic = 2.80*s_D/sqrt(n);
- MDE_adj = 3.24*SE (one-sided Holm over 6 cells, 80% power);
- decidable windows: support if mu <= 2 - Delta_f - MDE_adj; falsification if mu >= 2 + Delta_f + MDE_adj.

Planning windows from A's bound (M = 110, adjusted z, Delta_f = 0):
- OR support <= 1.25, falsification >= 3.19;
- Euler 0.39 / 10.4;
- MathConstruct (95 clusters) 0.25 / 15.8.

A cell whose step-0c plausible mu falls inside its undecidable band is declared diagnostic-only before unmasking.

- Seeds: OR 3, Euler 6, MathConstruct 12, OEIS-REF 3 (independent sampling seeds; no continuation seeds).

## Metrics
- Primary: B^{P,b} for b in C(P_K), and B_*, for (f, K) in {OR, Euler, MathConstruct} x {2, 3}.
- Secondary:
  - B^{P,PHP}, B^{P,ASC-2} at both K (directive pair, Holm over the two);
  - B^{S,.} and B^{hi,.};
  - correctness/cost split of each B;
  - accuracy, U and tokens of every arm;
  - per headroom contributor (D_i >= 50): finish reason, truncation, token quantiles, execution provenance, failure kind, (p_hat, s_hat, e_hat);
  - C-0039 seed-block test (Euler 1-3 vs 4-6; MathConstruct 1-6 vs 7-12; OR and OEIS cannot be split).

## Inference
- Percentile bootstrap, 10,000 problem-cluster resamples, RNG 20261202.
- One-sided p-values:
  - p_sup,b = (1 + #{B*_b >= 2 - Delta_f}) / (R+1)
  - p_fal,b = (1 + #{B*_b <= 2 + Delta_f}) / (R+1)
- Within a cell:
  - p_sup(cell) = Holm-adjusted min over b in C;
  - p_fal(cell) = max over b (intersection-union).
- Across the 6 decision cells: Holm per direction.
- Also reported: Bonferroni simultaneous comparator intervals and [min_b L_b, min_b U_b] for B_*.

## Decision rule (outcome → next action)
| Outcome (per decision cell) | Interpretation | Claim status change | Next stage |
|---|---|---|---|
| Adjusted p_sup < 0.05 (after Delta_f), cell eligible | Useful P_K headroom excluded for (f, K) | C-0033 supported for that scope after audit; C-0025 "no" for that cell | S2 |
| Adjusted p_fal < 0.05, correctness-dominated split | Selection opportunity exists | C-0033 refuted for (f, P_K) after audit; C-0034/35 become eligible | S2, then a conversion prereg |
| Adjusted p_fal < 0.05, cost-dominated split | Stopping opportunity exists | C-0033 refuted for (f, P_K); C-0029 re-scoped to a stopping detector | S2 |
| Decision only without Delta_f | Evaluation-limited | None | Label all of Q_f (0 GPU) |
| Neither, cell eligible | Imprecise; report n_required = (3.24*s_D/(mu - 2))^2 | None | S2 assessment; no PoC |
| Cell diagnostic-only (step 2) | Underpowered | None | No PoC on that cell |
| Known-answer, replay or manifest failure; defect rate >25% | Infeasible as designed / not evaluable | None | Repair and re-register |

## Budget
- Max GPU-hours: 0.
- CPU: <= 8 CPU-h on gpu-server. Max wall-clock: 24 h, including labelling and Codex reviews.

## Pseudocode
```
manifest = freeze_manifest(families, mask_correctness=True); sha256(manifest)
assert run_tests(planted, deterministic, exact, invariants, replay_fixed_orders)
expect = record_expectation(PREREG_DIFF[1703:1707])          # step 0c
for f in decision_families:
    Q = grade_sensitive_set(f); S = hash_sample(Q, 40, "E-0029")
    labels = claude_label(S); codex_audit(labels); apply_corrections(labels)
    Delta[f] = worst_case_shift(Q, S, labels)
power = masked_power(cells, Delta, expect); codex_review(power)   # before unmasking
for cell in cells:
    D = mean_over_ordered_tuples(oracle_P(cell) - comparator(cell, b)) for b in C(cell)
    boot = cluster_bootstrap(D, R=10000, seed=20261202)
decide(holm_across_cells(IUT_within_cell(boot, Delta)), power)
report(splits, cross_recipe, O_S, O_hi, traces, C0039_seed_block_test)
```

# PART II — G1 dev unchanged-artifact maxRecDepth ladder

## Hypotheses under test & predictions
Model: Y_i(D) = V_i * 1{d_i <= D} * 1{tau_i(D) <= W}
- V_i = artifact validity; d_i = required recursion depth; tau_i = wall time at depth D; W = wall limit.
- Raising D cannot repair V_i = 0.
- Acceptance is monotone in D at fixed stack and W.

Secondary quantitative check (descriptive):
- Fit d(N) = a*N^p on the planted control's N0 scan.
- Predict that close-step-binding 1e4 recoveries pass at the rung containing a_hat*(1e4)^p_hat, or the next rung up.

| Stratum (frozen from stored errors; recounted in the manifest) | C-0036 (resource) | C-0037 (invalid artifact) | Valid but beyond the ladder |
|---|---|---|---|
| 1e4, maxRecDepth-only | >= 1 accept | 0 accepts; R -> L once depth stops binding | R/T/S at the top rung |
| maxRecDepth + other error (A: 25 attempts) | Accept only if the other error is downstream of R | 0 | — |
| 1e6, maxRecDepth-only | Accept possible (local support only) | 0 | R/T/S |
| 1e9, maxRecDepth-only (rung 1 and top rung only) | Descriptive | 0 | R/T expected |
| Non-resource-only (6 by hash, top rung only) | 0 (negative control) | 0 | — |

## Design
- Manipulated variable: one header line `set_option maxRecDepth D`, with D in {512 (replay), 4096, 32768, 262144, 2097152}.
- Controlled variables:
  - theorem and body bytes (sha256 of the stored `body` field, checked before every run);
  - dev header otherwise unchanged (maxHeartbeats 0);
  - Lean v4.15.0 and the recorded Mathlib/lake manifest hash;
  - W = 1800 s per check (the stored batch limit);
  - Slurm `sbatch --wrap`, 1 CPU, --mem=16G, via `python -m rloop job --`;
  - default thread stack.
- Stack (R1): if a rung ends in S, re-run that rung with a raised stack (`lean --tstack`, if `lean --help` in v4.15.0 lists it; else `ulimit -s unlimited`). Record the result as a joint (D + stack) outcome, never as recursion-only.
- Driver: host/proof/kit_gen/resource_ladder.py [synthesis fill-in; B's path].
  - It writes header' + statement + body + `#print axioms <name>` and runs `lake env lean` with timeout W.
  - It does not use run_lean.check: check verifies no axioms, and check_batch's timeout fallback drops the axiom check.
- Accept iff:
  - no error line;
  - return code 0;
  - axioms ⊆ {propext, Classical.choice, Quot.sound} (no sorryAx, no Lean.ofReduceBool).
- Outcome per check:
  - accept;
  - R ("maximum recursion depth has been reached");
  - T (wall);
  - S (stack overflow or signal);
  - M (out of memory);
  - L (other error; message and line stored).
- Climbing: ascend the rungs; stop at the first accept or the first L. A recovered artifact gets one extra top-rung check (monotonicity).
- Binding step, frozen after the rung-1 replay and before rung 2 (R2 fix): CHAR if the first R error's line lies inside the proof block of a `have` whose type matches `S\s*=`; CLOSE otherwise.

Manifest:
- Source: results/proof/lean_goedel_kitg_dev.jsonl joined to host/proof/kit_gen/dev.jsonl.
- Include: G1, tier in {1e4, 1e6, 1e9}, finish != length, an error list containing maxRecDepth.
- Deduplicate on (name, header, body).
- Freeze (name, sample, body sha256, stored errors, tier, kind).
- Queue order: tier 1e4 first, then 1e6, then 1e9; sha256(name||sample||"E-0029") order within a tier.

Known-answer / sanity (any failure = infeasible):
1. Planted positive: `(Finset.filter (fun n => n % 7 = 3) (Finset.range N0)).card = c := by rfl` under the dev header.
   - N0 in {5000, 10000, 20000, 40000}, c = 714, 1429, 2857, 5714 (asserted in Python).
   - Requires at least one N0 where rung 1 gives R and a higher rung accepts.
   - The minimal passing D for each N0 is the d(N) fit.
2. Planted negative: c+1 is never accepted. At the positive's minimal passing rung it ends in L.
3. All stored accepted G1 dev proofs (A: 28, recounted) re-accept at rung 1.
4. The brute_dev_1e4 rows marked ok re-accept at rung 1.
5. Rung 1 reproduces R for >= 95% of maxRecDepth-only artifacts; otherwise the environment has drifted.
6. Body sha256 equals the stored bytes.

## Metrics
- Primary: accepted attempts and distinct statements per (tier, kind, stored stratum, binding step).
- Secondary:
  - error transitions R -> {accept, L, T, S, M} by rung;
  - minimal passing D;
  - wall time and peak RSS;
  - original out_tokens;
  - joint-stack recoveries, separately;
  - d(N) fit and its prediction.
- Each recovered statement changes G1 dev accuracy by 1/60 (ΔU = +1.67, generation tokens unchanged); CPU-h reported separately.
- Raising limits is a diagnostic, not a proposed method.
- No population intervals (finite census).

## Decision rule (outcome → next action)
| Outcome | Interpretation | Claim status change | Next stage |
|---|---|---|---|
| >= 1 recursion-only accept at 1e4, controls pass | Local resource limit for those artifacts | C-0036 1e4 existence component supported after audit; C-0037 invalidity refuted for those artifacts | S2 |
| Accepts only at 1e6/1e9 | Local resource limitation, but the registered 1e4 prediction is unmet | Notes only | S2 |
| 1e4 complete, 0 accepts, R -> L at the binding step | Artifacts invalid once depth stops binding | C-0036's finite-ladder 1e4 prediction refuted after audit; missing lemma not inferred | S2 |
| 0 accepts with R/T/S at the top rung | Valid-but-beyond-ladder not excluded; unresolved | None | S1 only with a justified higher ladder |
| Recoveries outside the d(N) prediction | Single-route scaling misfit | Descriptive note on C-0036 | — |
| Control failure, or budget stop before the 1e4 tier completes | Infeasible as designed / budget; a partial run cannot falsify | None | Repair and re-register |

## Budget
- Max GPU-hours: 0.
- CPU: hard cap 120 Slurm CPU-h; controls <= 10 CPU-h.
- After the first 10% of the queue, project the total. If the projection exceeds 120, finish the 1e4 tier only and report 1e6/1e9 as infeasible (budget). [synthesis fill-in]
- Max wall-clock: 72 h.
- After the jobs: clean up temp .lean files and Slurm outputs.

## Pseudocode
```
M = freeze_manifest(dev_rows, stored_attempts, dedup=("name","header","body")); sha256(M)
ctrl = planted_scan(N0s, rungs); assert ctrl.ok and negative_ok and replay_ok and brute_ok
for a in M.queue:                        # 1e4 -> 1e6 -> 1e9; 1e9 uses rungs {512, 2097152}
    assert sha256(a.body) == a.sha
    for D in ladder(a.tier):
        r = check(header_with(D), a.stmt, a.body, W=1800, axioms=True)
        if r.kind == "S": r = check(..., stack="raised"); r.joint = True
        log(a, D, r)
        if D == 512: a.binding = locate_first_R(r)   # frozen before rung 2
        if r.kind in ("accept", "L"): break
    if r.kind == "accept": log(a, "monotone", check(header_with(2097152), ...))
    if after_10pct and projected_cpu_h > 120: restrict_to_tier("1e4")
report(per_stratum_counts, transitions, dN_fit, cpu_h); cleanup_tmp()
```
~~~