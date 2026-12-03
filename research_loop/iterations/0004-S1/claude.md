# S1, iteration 4: Claude's independent proposals

**Scope.** Directive 2026-12-02 says the S1 synthesis must lock two minimal, executable preregs that use 0 GPU-h, and it defers everything else. This output therefore has two fully specified proposals plus a one-line deferred item. I did not read the other agent's iteration-4 output.

**What I did this session (read-only).**
- Read the ledger, the E-0027 prereg, the computation record (PREREG_DIFF), `poc/asc2_offline.py` and `poc/tir_score.py`.
- A read-only sub-agent inventoried the KIT-G dev proof rows.
- I measured nothing and computed no outcome means.

**Inventory facts that change the design** (all are file reads):

1. **Stored computation rows are on gpu-server only.**
   - The local `results/x44` has no `tirsub3_S0_*`, PHP, OWN-EF or OEIS-REF rows. [OBS:~/SJ/POSTECH/nlp/results/x44 listing]
   - So the computation prereg must run as a gpu-server CPU job. [OBS:context/code_pointers.md]
2. **Utility charges generated tokens only.**
   - The code is `U = 100·a − 0.5·t/1000`, with `t = out_tokens`. Prompt tokens are never charged. [OBS:poc/tir_score.py:7-8]
   - Comparators must use the same convention, or the contrasts are not comparable.
3. **ASC-2 is defined as follows** [OBS:docs/prereg/PREREG_DIFF.md:2460, 2468; poc/asc2_offline.py:13-19]:
   - Run attempts 1 and 2. Stop if they agree; otherwise run attempt 3.
   - The answer is the last non-empty answer.
   - So ASC-2 belongs to the prefix class with K = 3, not K = 2.
4. **Which family has which comparator.**
   - PHP is stored for OR (E-0026, PHP-OR-R), Euler (`php_eul_s73`, base = S0 seed 5) and MathConstraint (s75). [OBS:PREREG_DIFF.md:2420-2423, poc/asc2_offline.py:46]
   - MathConstruct (mcong) and OEIS-REF have no PHP, so ASC-2 is their only comparator.
5. **Seed coverage.** [OBS:PREREG_DIFF.md:1642, 1923-1989, 2104, 2741]
   - MathConstruct: OWN-EF on mcong has seeds 1–12, on 276 instances of about 95 problems (cluster by problem).
   - OEIS-REF: 55 sequences, seeds 4–6.
6. **PHP-OR stored cost is incomplete.** It excludes discarded failed-attempt work. [OBS:knowledge/claims.jsonl C-0031]
7. **KIT-G G1 dev and its Lean limits.** [OBS:host/proof/kit_gen/dev.jsonl; poc/run_lean.py; results/proof/lean_goedel_kitg_dev.jsonl via sub-agent inventory]
   - 60 statements: 15 per tier (1e3, 1e4, 1e6, 1e9), 3 of each kind.
   - **Every header sets `maxHeartbeats 0` (unlimited).** No `maxRecDepth` is set anywhere, so Lean's default of 512 applies. Toolchain is Lean v4.15.0.
   - Wall limits: 1800 s per batch, falling back to 180 s per attempt.
   - **Heartbeats are therefore not a resource coordinate.** Earlier designs (C-0026 notes, iteration-3 shortlist) assumed recursion, heartbeat and wall-time coordinates; that is wrong.
8. **G1 ≥ 1e4 stored attempts** [OBS:results/proof/lean_goedel_kitg_dev.jsonl lines 121–480]:
   - 360 attempts: 91 truncated, 269 complete.
   - 209 complete attempts carry a maxRecDepth error; for 184 it is the only error (by tier 1e4/1e6/1e9: 69/61/54).
   - Zero heartbeat, timeout, memory or stack errors.
   - 54 complete attempts fail with "`rfl` failed, the left-hand side" (mostly the digit kinds).
   - Bodies: 266/269 use `rfl`, 264 use `Finset.filter/range/card`, 0 use `native_decide`, 0 contain `set_option`.
9. **Existing controls.**
   - 28 accepted G1 dev proofs exist, all at 1e3, on 6 statements, all `rfl`/`decide`.
   - Brute force proves 9/15 statements at 1e4; the digit kinds time out. [OBS:host/PROOF.md:601-603; host/proof/kit_gen/brute_dev_1e4.jsonl]
   - `set_option maxRecDepth 100000 in rfl` has already succeeded on a kit_fin statement. [OBS:host/PROOF.md:520,572]

---

## Proposal 1 (rank 1): priced, same-class hindsight headroom per family and K, with a power window computed before the run

**Target.** C-0033 (decides it per family, class and K), C-0025; it gates C-0034/C-0035, which stay deferred under the directive.

### 1.1 What is measured

For problem i and an ordered tuple σ of K distinct eligible seeds, let u_j = 100·y_j − 0.5·t_j/1000, where t is generated tokens (the project convention). Three hindsight values:

- **O^hi_K = max_{j≤K} u_j.** This is the directive's B_K, computed exactly as written. It is a clairvoyant bound: it pays only for the chosen attempt.
- **O^P_K = max_{k≤K} [100·max_{j≤k} y_j − 0.5·Σ_{l≤k} t_l/1000].** The prefix-class oracle: stop at k and pay for k attempts.
- **O^S_K = 100·max_{j≤K} y_j − 0.5·Σ_{l≤K} t_l/1000.** The static-class oracle.

Pathwise, O^S ≤ O^P ≤ O^hi. Each value is averaged over all ordered K-tuples from the m eligible seeds; the result is a U-statistic, and no single order is privileged.

**Contrast:** D_i^{x,b} = Ō^x_{K,i} − ū_i(b), for x ∈ {hi, P, S} and comparator b ∈ {PHP where stored, ASC-2}. ASC-2 is averaged over all ordered triples.

**Why three versions** [INFER]:
- O^hi is not a same-class quantity, because no policy in either class pays only for its chosen attempt.
- An upper confidence limit below 2 on B^hi excludes useful headroom for every policy that selects among ≤ K independent attempts. That is the strongest available support for C-0033.
- But a lower confidence limit above 2 on B^hi does **not** falsify C-0033. Falsification requires LCL(B^P_K) > 2 for P_K, or LCL(B^S_K) > 2 for S_K.

**Decomposition identity, reported per cell** [INFER]:
- B_b = B_ONE − (ū_b − ū_ONE). Headroom over any comparator equals headroom over one attempt minus the comparator's own recorded gain.
- Each B is split into a correctness part, 100·E[y_oracle − y_b], and a cost part, 0.5·E[t_b − t_oracle]/1000.
- A headroom made only of cost is stopping value, which needs a "first attempt is right" detector. A headroom made of correctness is selection value. These lead to different gaps in S2.

### 1.2 Mathematical model with derived, falsifiable predictions

**(a) Exchangeable-attempt model.**
- Assumption: given problem i, attempts are i.i.d. draws from an answer law π_i, with correct mass p_i and collision probability s_i = Σ_v π_iv². Empty answers never collide.
- ASC-2's accuracy (last non-empty answer) is p² + p(1 − s): it is right if X₁ = X₂ = c, or if X₁ ≠ X₂ and X₃ = c.
- The accuracy part of the hindsight headroom over ASC-2 then follows:

  - K = 2: A₂(p, s) = 2p − p² − p² − p(1 − s) = **p(1 − 2p + s)**
  - K = 3: A₃(p, s) = 3p − 3p² + p³ − p² − p(1 − s) = **2p − 4p² + p³ + ps**

  [INFER, derived here]

- Reading: selection headroom concentrates where the problem is solvable sometimes (0 < p < 1) and the wrong answers are concentrated (high s). Those are the problems where agreement stops on a wrong mode.

**Falsifiable prediction (seed-split test).**
- Estimate E[A_K(p_i, s_i)] with unbiased U-statistics on seed half B.
- It must match the measured accuracy part of B^S_K vs ASC-2 on the disjoint seed half A.
- Splits: Euler A = {1,2,3}, B = {4,5,6}. MathConstruct A = {1..6}, B = {7..12}. OR (3 seeds) and OEIS-REF (3 seeds) cannot be split.
- If the paired, problem-clustered 95% CI of (measured − predicted) excludes 0, seeds are **not exchangeable**, and ordering-averaged headroom is not a population quantity (rule 16).
- This tests the assumption that every headroom number rests on. Its result is reported before any C-0033 reading.

**(b) Power window derived before the run** (rule 11):
- If D_i ∈ [0, M] (which holds pathwise for an in-class comparator, e.g. B^P_3 vs ASC-2), then s_D² ≤ μ(M − μ) ≤ Mμ.
- Detecting the falsification direction at 80% power needs μ − 2 ≥ 2.80·√(Mμ/n). Detecting support needs 2 − μ ≥ 2.80·√(Mμ/n).
- With M = 110 (100 plus the token spread; the masked step replaces it with each family's measured M), the decidable windows are below. Hand-computed from the formula; Codex should recheck them. [INFER]

| Family | n (cluster unit) | Support decidable if μ ≤ | Falsification decidable if μ ≥ | Status set before the run |
|---|---|---|---|---|
| OR | 2,596 problems | 1.34 | 3.00 | decision cell |
| Euler | 170 | 0.47 | 8.61 | decision cell; imprecise expected (see below) |
| MathConstruct | 276 instances, deff = 1 | 0.61 | 6.51 | decision cell |
| MathConstruct | 95 problem clusters, worst case | 0.31 | 12.8 | — |
| OEIS-REF | 55 | 0.21 | 19.5 | **diagnostic only, no claim decision** |

**Plausible magnitudes** [SPEC, from recorded anchors]:
- Euler:
  - The perfect-flag oracle over ONE is +5.4 U (an E-0027 reference value checked by R1, not an audited E-id), and PHP − ONE is about +0.9 U on the point. [OBS:host/rloop/experiments/E-0027/prereg.md:23; PREREG_DIFF.md:2465]
  - By the identity, B_PHP ≈ 4.5, which lies inside the imprecise band.
  - ASC-2 is about 6 U below PHP on Euler (every interval below 0), so B_ASC-2 ≈ 10, which may reach the 8.6 threshold. [OBS:PREREG_DIFF.md:2472]
  - The headroom over the strongest comparator is min_b B_b, so **Euler is expected to come out imprecise.** That is stated now and attributed to design, not to the hypothesis.
- OEIS-REF: plausible headroom (pass@3 − plurality gap ≈ 5 points, plus cost) is far below 19.5. It runs at no cost but is excluded from decisions.
- **Only OR is decidable in both directions.**

### 1.3 Predicted outcomes under the competing hypotheses

| Quantity | C-0033 true (headroom < 2 U) | C-0033 false (≥ 2 U) | Seeds not exchangeable |
|---|---|---|---|
| OR B^P_K vs ASC-2 | UCL < 2 (decidable if μ ≤ 1.34) | LCL > 2 (decidable if μ ≥ 3.0) | — (not testable on OR) |
| OR B^hi_K | UCL < 2 then excludes both classes | uninformative | — |
| Euler / MathConstruct B^P | UCL < 2 only if μ < ~0.5 | LCL > 2 only if μ > 8.6 / 6.5 | seed-split CI excludes 0 |
| Cost vs correctness parts | small on both | stopping-dominated → "detector" gap; selection-dominated → "signal" gap | — |
| B^P_3 − B^P_2 | ≤ B^P_2 − B^P_1 for the accuracy part (concavity) | same | can be violated only by a code bug, so it is a sanity check |

### 1.4 Smallest setup (frozen row manifest)

**Code path.** New `poc/headroom_k.py`, written by Claude in S7. It imports `tir_score`, `tir_native`, `run_compute`, `or_reader`, `vsimpl_or`, the MathConstruct official grader, and the SPEC-AGG vector-equality convention. Known-answer tests live in `poc/tests/test_headroom_k.py`. It runs through `python -m rloop job --` as a gpu-server CPU job.

**Families and stored rows** (all under `/NAS/SJ/POSTECH/nlp/results/x44`):

| Family | Attempts | PHP | Grader / equality |
|---|---|---|---|
| OR | `tirsub3_S0_{set}_medium_s{1,2,5}` | E-0026 PHP-OR-R rows | `or_reader` for every attempt and round; equality is `vsimpl_or.same` on reader values |
| Euler | `tirsub3_S0_{euler,eulert}_medium_s{1..6}` | `agg/php_eul_s73_*` | `RC.norm` string equality |
| MathConstruct | OWN-EF mcong seeds 1–12 | none | official checker after E-0004; equality on the parser's canonical object; unparseable never agrees |
| OEIS-REF | `agg/oeisref_REF_s{4,5,6}` | none | exact equality of the pred vector; empty or error vectors never agree |

**Manifest step (step 0, outcome columns masked):**
- Eligible problem: present in every eligible seed (and in PHP where used), with a non-error row.
- Eligible seed: its config fingerprint (model, effort, prompt hash, tool cap, script) equals the family's modal fingerprint. Ties go to the lower seed numbers.
- A family with fewer than K eligible seeds is infeasible for that K.
- Write `manifest.json`: ids, seeds, file sha256s, and the count of attempts with error status or `out_tokens = 0`. If those are above 1% of a family's attempts, flag the cell as **cost-uncertain**.
- Hash the manifest before any y is read.

**Comparators (fixed now).**
- ASC-2 uses the last non-empty answer as the primary rule (as in E-0026); plurality is descriptive only.
- PHP is used where stored.
- OR-PHP cost is incomplete, which can only overstate PHP's U, so B vs PHP-OR is a **lower bound**. OR-PHP may therefore enter the falsification direction only, never support. [INFER from C-0031]

**Inference.**
- Percentile bootstrap, 10,000 resamples. Cluster by problem; MathConstruct by problem cluster. RNG seed 20261202.
- One-sided p-values: p_sup = (1 + #{B* ≥ 2})/(R + 1) and p_fal = (1 + #{B* ≤ 2})/(R + 1).
- Holm across comparators within each (family, K, x, direction), as the directive asks.
- C-0033 is scoped to the strongest comparator, i.e. min_b. Hence:
  - **support** if any eligible b has Holm-adjusted p_sup < 0.05;
  - **falsified** if every supported b has Holm-adjusted p_fal < 0.05. This is an intersection-union rule; Holm only makes it more conservative.
- Each K is evaluated separately and never tuned.

**Masked power step.**
- Before any mean is shown, write `power.json` per cell: n, cluster count, s_D (SD of centred D), cluster SE, deff, the measured M, and MDE = 2.80·SE.
- Codex reviews it read-only; only then are means unmasked.

**Evaluation first (rule 14), after the means are computed and before they are interpreted.**
- Per decision family, Claude labels a hash-frozen sample (sha256(id ∥ "E-hk") order) for gold, grader or specification defects:
  - 30 headroom contributors (D_i^P ≥ 50 vs the strongest comparator);
  - 10 "comparator right, all K attempts wrong" problems.
- Codex audits the labels read-only.
- Let q_U be the Clopper–Pearson upper 95% bound on the defect rate. Let C₊ = n⁻¹Σ_{D_i ≥ 50} D_i, and let C₋ and q_U′ be the same quantities on the "comparator right, all attempts wrong" sample.
- A decision must survive the adjusted bounds: falsification needs LCL − q_U·C₊ > 2; support needs UCL + q_U′·C₋ < 2.
- A defect rate above 25% makes the family not evaluable.

**Traces (rule 13), per headroom contributor:**
- finish reason and length truncation;
- token quantiles;
- execution provenance (answer printed by the session's own code);
- failure kind;
- the answer-mode structure (p̂_i, ŝ_i).

### 1.5 Known-answer and sanity checks (any failure means "infeasible as designed")

1. **Planted 3.0 U (the directive's test).**
   - Generate 1,000 synthetic datasets at each family's n with D_i = 100·Bernoulli(0.03) + N(0, 1). The planted mean is 3.0.
   - Requirements:
     - the frozen pipeline's 95% interval covers 3.0 in ≥ 92% of datasets for n ≥ 170;
     - the directive's single fixed-seed dataset recovers 3.0 inside its interval;
     - at OR's n, P(LCL > 2) = 0.80 ± 0.04, which checks the power window empirically.
2. **End-to-end exact cases.** Synthetic jsonl rows in the stored schema, zero tokens, m = 3, run through the real loader. Hand values are written into the test before any real row is read.
   - Answers (W, W, R): ASC-2 accuracy = 0 over all 6 orders; B^P_3 = 100; B^P_2 = 66.67.
   - Answers (R, R, R): every B = 0.
   - An independent brute-force implementation that enumerates the action set must agree with the vectorized code to 1e-9.
3. **Invariants.**
   - O^S ≤ O^P ≤ O^hi pathwise.
   - D^P_3 vs ASC-2 ≥ 0 on every problem.
   - K = 1 with comparator ONE gives B ≡ 0.
4. **Accounting replay.** Reproduce the recorded rows from stored data:
   - OR: E-0026's ASC-2 row (83.78%, 2.54k tokens, U 82.51) to ±0.01. [OBS:PREREG_DIFF.md:2792]
   - Euler: the corrected ASC-2 − PHP rows to ±0.05 U. [OBS:PREREG_DIFF.md:2469-2472]

### 1.6 Cost

0 GPU-h. At most 3 CPU-h on gpu-server (bootstrap over about 4 families × 2 K × 3 x × 2 b cells, plus the synthetic runs). About 8 h of wall time including labelling and the Codex reviews.

### 1.7 Effect on the ledger and next stage

| Outcome | Change | Next |
|---|---|---|
| OR (or another family) UCL(B^hi_K) < 2, adjusted | C-0033 supported, scoped to (family, K, both classes) after audit; C-0025 answered "no" for that cell | S2: generation-side gaps for that family |
| LCL(B^P_K) > 2 with a correctness-dominated split | C-0033 falsified for (family, P_K); C-0034/35 become eligible | S2, then the C-0034/35 conversion prereg |
| LCL(B^P_K) > 2 with a cost-dominated split | C-0033 falsified; C-0029 re-scoped to a stopping detector | S2: a "first attempt right" detector gap |
| Seed-split CI excludes 0 | Non-exchangeability observation (new claim); headroom reported per seed set only | S2 |
| Imprecise (Euler and MathConstruct expected) | None; report n_required = (2.80·s_D/Δ)² | No PoC on that family |
| Known-answer or replay failure | Infeasible | Repair and re-register |

---

## Proposal 2 (rank 2): G1 dev unchanged-artifact recursion-depth ladder, with a calibrated scaling prediction

**Target.** C-0036 vs C-0037; C-0026.

### 2.1 What is measured

For each stored complete G1 ≥ 1e4 dev attempt whose recorded error includes maxRecDepth, re-check the **byte-identical body** (verified by sha256) under a frozen ladder. The only change is one line inserted in the header: `set_option maxRecDepth D`.

**Ladder:** D ∈ {512 (replay), 4,096, 32,768, 262,144, 2,097,152}.

**Fixed at every rung:**
- the existing `maxHeartbeats 0`;
- wall time 1,800 s, matching the stored batch;
- Slurm `--mem=16G`;
- rungs 2–5 use a raised thread stack. The exact Lean v4.15.0 flag is to be confirmed with `lean --help` when freezing; otherwise `ulimit -s unlimited` in the wrapper.

**Per artifact, by rung:**
- Outcomes: accept, R (maxRecDepth), T (wall), S (stack overflow), M (out of memory), L (non-resource error, with its message).
- Acceptance additionally requires that `#print axioms` shows only {propext, Classical.choice, Quot.sound}: no `sorryAx` and no `ofReduceBool`.
- Rungs are climbed in ascending order. Stop at the first accept or the first L (terminal); otherwise the artifact is "beyond the ladder".

**Traces.** Error transitions R → {accept, L, T, S, M} are the main observation (error unmasking). Also recorded:
- wall time;
- peak RSS;
- out_tokens of the original generation;
- route class, from a frozen syntactic rule written before any check:
  - **ENUM**: the body is only `rfl` / `decide` / `simp` / `norm_num` over `Finset.filter/range/card`, with no `have` / `calc` / induction;
  - **STRUCT**: contains intermediate claims;
  - **MIXED**: otherwise.

### 2.2 Mathematical model with a derived, quantitative prediction

Y_i(D) = V_i·1{d_i ≤ D}, with required depth d(N) = a·N^p and wall time τ(N) = b·N^q, per route and kind.

**Stage A (calibration, done before Stage B, frozen to `predictions.json` with its sha256):**
- Take the 28 accepted 1e3 proof bodies and the brute.py route.
- Instantiate them on **synthetic** statements of the same kinds at N ∈ {1,000, 2,000, 4,000, 8,000}, with counts recomputed in Python. No dev or test statement is altered.
- Find the minimal passing D by bisection over the ladder, and measure τ.
- Fit (a, p) and (b, q) by least squares on the log–log scale, with 90% prediction intervals.

**Predicted recoverable set:** R̂ = {ENUM artifacts with d̂(N) ≤ 2,097,152 and τ̂(N) ≤ 1,800 s}.

Because τ grows like N^q, if q ≥ 0.5 and τ(1e4) is at least about 1 s, then τ̂(1e9) ≥ about 3×10² s at q = 0.5, and far beyond the wall limit at q ≈ 1. So the model predicts in advance **no enumeration recovery at 1e9 under either hypothesis**. 1e6 is decided by the calibration. [INFER]

**A priori point** [INFER]: a pure ENUM body (`rfl` / `decide`) on a true statement is valid by construction, since KIT-G counts are generator-correct (brute force confirms 9/15 at 1e4). So C-0037's claim "V_i = 0" can only hold for STRUCT/MIXED bodies, or for preprocessing that breaks decidability. The route classifier is therefore what makes the experiment discriminating.

### 2.3 Predictions table (strata frozen from the stored errors)

| Stratum (counts by tier 1e4/1e6/1e9) | C-0036 (resource, calibrated) | C-0037 (structural / invalid) | Valid but beyond the ladder |
|---|---|---|---|
| R-only, ENUM, gcd/divis/square (subset of 69/61/54) | accept at rung ≥ d̂(N) for artifacts in R̂; minimal passing D inside the 90% PI for ≥ 80% of recoveries | R → L, zero accepts | R/T/S at every rung |
| R-only, STRUCT/MIXED | accept iff the binding step is enumeration | R → L | R/T |
| R-only, digit kinds | same prediction under both (`Nat.digits` does not reduce; L or T) → **control, not a discriminator** | same | — |
| R + L (25 attempts) | accept only if the L error was downstream of R (an error cascade) | 0 | — |
| L-only (sample of 6 by hash, top rung only) | 0 accepts | 0 accepts | negative control |
| 1e9 R-only (rung 1 and top rung only) | 0 accepts (τ̂ beyond 1,800 s) | 0 | — |

### 2.4 Known-answer and sanity checks (any failure means infeasible)

1. **Positive (planted).** `(Finset.filter (fun n => n % 7 = 3) (Finset.range N₀)).card = c := by rfl`, where N₀ is chosen in Stage A so that rung 1 fails with maxRecDepth and some higher rung accepts. Example: N₀ = 20,000 gives c = 2,857.
2. **Negative.** The same statement with c + 1 is never accepted at any rung and ends in L.
3. **Replay.**
   - All 28 accepted 1e3 dev proofs are re-accepted at rung 1 (28/28).
   - Rung 1 reproduces maxRecDepth for ≥ 95% of the R-only artifacts. Otherwise the environment has drifted.
4. **Brute-force controls.** The 9 `brute_dev_1e4` rows marked ok must re-accept.
5. **Body bytes.** Before checking, the sha256 of each body must equal the stored sha256.

### 2.5 Statistics and utility

- These are existence and per-stratum observations on fixed dev statements; there is no population claim (rule 16).
- Report attempts and distinct statements, with exact Clopper–Pearson intervals at the statement level (n = 15 per tier; for 0/15 the upper bound is 0.18).
- Every recovered statement changes G1 dev accuracy by 1/60, so ΔU = +1.67 per statement with generation tokens unchanged. CPU-h is reported separately.
- **Raising limits is a diagnostic, not a proposed method:** as a method it would be threshold tuning, which is out of scope.

### 2.6 Cost

0 GPU-h, Slurm CPU only (`sbatch --wrap`, 1 CPU, through `python -m rloop job --`).

| Item | Budget |
|---|---|
| Stage A | ≤ 20 CPU-h (5 kinds × 4 N × ≤ 3 bisection checks × ≤ 1,800 s, worst case) |
| Stage B | 209 artifacts, deduplicated by body hash; ≤ 100 CPU-h |
| Hard cap | 120 CPU-h |

After the first 10% of the hash-ordered queue, project the total. If it exceeds the cap, stop and report **infeasible (budget)**, not falsified.

### 2.7 Effect on the ledger and next stage

| Outcome | Change | Next |
|---|---|---|
| ≥ 1 R-only artifact accepted (controls pass) | C-0036 local resource explanation supported after audit, scoped to (tier, kind, route); C-0037's invalidity claim refuted for those artifacts | S2 |
| Recoveries match R̂ and the PIs | Scaling model supported for the ENUM route; 1e6/1e9 placed beyond enumeration on fixed evidence → gap: a size-parameter counting lemma (C-0037's lemma component) | S2 (proof gap, teammate boundary) |
| R̂ non-empty but 0 recoveries, with R → L | C-0036's finite-ladder prediction falsified for ENUM; artifacts invalid | S2 |
| Recoveries outside the PIs | Scaling law h = aN^p falsified for that route | S1 redesign of the model |
| Mostly R/T/S at the top rung | Third outcome (valid but beyond the ladder): unresolved, not evidence for C-0037 | S1 only if the ladder can be justified higher |

---

## Deferred (directive 2026-12-02)

C-0024: OR reader-action divergence bounds. C-0034/C-0035 conversion. Static W and the donor control. These are not proposed this iteration.

## Parking lot

If manifest step 0 confirms that MathConstruct's 12 OWN-EF seeds share one config, G-0005's precondition "≥ 12 seeds on a family" is **partly** met. Its revive condition, that the refit bootstrap separates ZIBB from BB, is not shown. So G-0005 is not revived; I flag it only.

## Why the top proposal beats the others

1. **Reach.** Proposal 1 gates the whole computation-method line (C-0025, C-0029, C-0033–C-0035) on four families for at most 3 CPU-h. Proposal 2 informs one proof tier boundary for at most 120 CPU-h.
2. **Its outcomes are partly predictable before the run, and the design says so.** The power window shows that OR decides both ways, Euler and MathConstruct can only decide large effects, and OEIS-REF decides nothing. That stops another round of underpowered interpretation and points any later PoC at OR. The cost/correctness split then says whether the remaining computation gap is a stopping detector or a selection signal: a different S2 gap in each case.
3. **The seed-split exchangeability test is new and cheap.** It checks the assumption under every ordering-averaged headroom or pass@k number in this record.
4. **Proposal 2's 1e4 outcome is largely foreseeable.** Brute force already proves 9/15 at 1e4. Its information is in the calibrated 1e6/1e9 prediction and in the error-unmasking transitions, so it ranks second.