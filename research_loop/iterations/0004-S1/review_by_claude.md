# Phase B blind review, iteration 4 (S1)

**What I checked (read-only, no measurement of outcomes):**
- `CHARTER.md`, `process/directives.md`, the ledger, the graveyard and `prev/`.
- Several of the candidates' file claims, against the stored files:
  - `results/proof/lean_goedel_kitg_dev.jsonl` (960 rows) and `host/proof/kit_gen/dev.jsonl` (120 rows);
  - `poc/asc2_offline.py` and `poc/tir_score.py`;
  - `docs/prereg/PREREG_DIFF.md` at lines 2418–2473, 2790–2793, 1642 and 1703–1707;
  - `host/PROOF.md` at lines 515–605;
  - `host/rloop/experiments/E-0027/prereg.md` at lines 20–25.
- I also redid A's power-window arithmetic by hand.

Neither candidate cites a paper, so no citation could be checked for fabrication.

**Results of the checks** [OBS: the files named]:
- **G1 ≥ 1e4 dev attempts:** 360 in total and 91 truncated (`finish = length`). 209 rows contain "maximum recursion depth", and 54 contain "rfl … failed".
- **No other resource errors:** zero G1 ≥ 1e4 rows match heartbeat or timeout.
- **Headers:** all 120 dev headers contain `set_option maxHeartbeats 0`.
- **Proof bodies:** all 269 complete G1 ≥ 1e4 bodies contain `have`. One example is row 167, which opens with `have h₂ : S = Finset.filter … (Finset.Iio 10000)`.
- **A's row-count and file citations are accurate.** This covers 360/91/209/54, the ASC-2 rule, the E-0026 OR row (83.78%, 2.54k tokens, U 82.51), Euler ASC-2 − PHP at −5.79 to −6.98 U, and maxRecDepth 100000 being needed on amc12_2001_p5.
- **A's power-window table reproduces** from its own formula at M = 110. The values are 1.34/3.00, 0.47/8.61, 0.61/6.51, 0.31/12.8 and 0.21/19.5.

---

## Candidate A

### Fatal flaws
1. **The known-answer check fails a correct pipeline (as written; a one-line fix).**
   - Under A's planted data, D_i = 100·Bern(0.03) + N(0,1), so Var(D) = 10⁴·0.03·0.97 + 1 = 292. At n = 2,596 that gives SE = 0.335. [INFER]
   - A's falsification rule is one-sided (p_fal < 0.05). With it, P(LCL > 2) = Φ(1/0.335 − 1.645) ≈ 0.91. With a two-sided percentile interval it is ≈ 0.85.
   - Both fall outside A's required 0.80 ± 0.04. Over 1,000 synthetic datasets the Monte Carlo SE is about 0.01, so the check would almost surely fail.
   - A's own rule then declares the computation prereg "infeasible as designed".
   - The 0.80 figure only comes out if you use the Bhatia–Davis variance bound (M·μ) together with a two-sided z of 1.96. That matches neither the planted data nor the decision rule.
   - **Fix:** derive the target from the planted data's variance and the rule's sidedness, or drop the power-equality clause and keep the coverage check.
2. **Proposal 2's discriminating stratum is empty as frozen.**
   - A's route rule defines ENUM as "no `have`/`calc`/induction", and the predicted recoverable set R̂ is defined only over ENUM artifacts.
   - Every complete G1 ≥ 1e4 body contains `have` (269/269). The statement form `∀ n, n ∈ S ↔ …` almost forces an `S = Finset.filter …` step. [OBS: grep count] [INFER]
   - So R̂ is empty and the calibrated scaling prediction (Stage A to Stage B) cannot be contradicted.
   - The table row "R-only, STRUCT/MIXED: accept iff the binding step is enumeration" is not operationalised.
   - **Fix:** classify by the closing step after the S-characterisation, or by the elaborated term. Re-check the count before freezing.

### Evidence problems
- **"Valid by construction"** (§2.2, tagged INFER) does not follow.
  - A body's validity also depends on its own `S = filter …` transcription: range bound, predicate and decidability.
  - The 54 "rfl failed" attempts show that non-resource failures do occur.
  - So V_i = 0 is possible for enumeration-style bodies too, and A's claim that only STRUCT/MIXED bodies can be invalid is wrong. This actually makes the ladder more discriminating than A thinks.
- **The Euler plausible-magnitude anchor is the wrong quantity.**
  - The +5.4 U "perfect-flag oracle over ONE" (E-0027 prereg:23) is not the prefix-hindsight oracle O^P_K.
  - The record's own pass@k table (PREREG_DIFF:1703–1707) gives pass@1 → pass@3 as 45.1 → 60.8 on Euler dev and 72.4 → 86.3 on mcong, at 8.3 and 5.3 ktok per attempt.
  - That implies hindsight headroom far above +5.4, so "Euler expected imprecise" is probably wrong. Euler is likely to land on the falsification side. [INFER: different configuration and sample counts from S0, so this is an order-of-magnitude argument only]
  - It is tagged SPEC and changes no decision rule, but it misleads the "status set before the run" column.

### Fixable weaknesses
- **The ASC-2 closed form ignores the empty-answer fallback.**
  - The corrected `asc2_offline.py` returns the last non-empty answer. If X₃ is empty, the answer falls back to X₂ (or X₁).
  - This adds a term e·p·(1 − p + e) to accuracy, where e is the empty-answer rate. [INFER, derived]
  - If half B's prediction uses the closed form, a family with many empties (e.g. Euler timeouts) would produce a spurious "seeds not exchangeable" result and a spurious new claim.
  - If instead half B evaluates the rule directly on triples, the "model" adds nothing: the test reduces to a homogeneity test between seed halves. That is still useful, but it is not a derived prediction under rule 12.
  - **Fix:** include e, or describe the test honestly as homogeneity between seed blocks.
- **Cross-class comparators.**
  - For K = 2, ASC-2 is a K = 3 policy.
  - PHP is a hinted acquisition path, so it is not the same class as an oracle over independent attempts.
  - A's support rule ("any b with p_sup < 0.05") can support C-0033 through a cross-class comparator. C-0033 is explicitly about the same class.
  - **Fix:** label these contrasts as cross-recipe and let only same-class comparators decide C-0033. B makes this point.
- **No multiplicity control across cells.** Holm is applied only within each (family, K, x, direction), but there are about 4 families × 2 K × 3 x of decision cells. State the decision family, or report the cross-family results as descriptive.
- **The MathConstruct decision cell uses n = 276 with deff = 1**, while clustering is by 95 problems. The pre-run window should use the cluster row. The masked step corrects this later, but the a priori label is optimistic.
- **The exact-case test (W, W, R)** gives "ASC-2 accuracy 0" only if the two wrong answers are the same value. The test should say so.
- **Budget.** The 120 CPU-h proof cap and Stage A's extrapolation from N ≤ 8,000 to 1e6 go beyond "minimal" in the directive. If the Stage A prediction intervals are uninformative at 1e6, Stage A's cost buys little.

### Unique value (should survive)
- **Inventory corrections that change the proof design:**
  - maxHeartbeats is unlimited, so heartbeats are not a resource coordinate;
  - there are zero timeout or heartbeat failures;
  - 184 attempts fail on recursion depth only (69/61/54 by tier);
  - the brute-force route is `decide +kernel`.
- **Three oracles with the pathwise ordering O^S ≤ O^P ≤ O^hi.** A computes the directive's literal B_K (O^hi) but uses it only for the support direction, which is correct. [INFER]
- **Bookkeeping that keeps the result interpretable:**
  - the identity B_b = B_ONE − (ū_b − ū_ONE);
  - the split into a correctness part and a cost part, which separates a stopping-detector gap from a selection-signal gap.
- **OR-PHP's incomplete cost makes B vs PHP a lower bound,** so that contrast may enter only the falsification direction. The logic is correct.
- **Inference rules:**
  - intersection-union falsification over comparators;
  - decision bounds adjusted for grader defects (q_U·C₊ and q_U′·C₋);
  - a masked `power.json` reviewed before means are unmasked;
  - an a priori power window (rule 11).
- **Controls with specific targets:**
  - an accounting replay against the stored E-0026 and Euler rows;
  - a brute-force cross-check;
  - body sha256 checks;
  - `#print axioms` excluding `ofReduceBool`;
  - a planted Lean control (N₀ = 20,000, c = 2,857, arithmetic verified) with a c + 1 negative.
- **Error-unmasking transition strata** for the proof ladder.

---

## Candidate B

### Fatal flaws
1. **The proof ladder cannot discriminate as specified.**
   - B multiplies each of recursion, heartbeats and wall time by ×2/4/8, plus a joint ×8.
   - Heartbeats are unlimited in every header (`maxHeartbeats 0`), so that coordinate is vacuous. [OBS: dev.jsonl]
   - No eligible artifact failed on time or heartbeats (0 rows). [OBS]
   - The only real coordinate, maxRecDepth, tops out at 8 × 512 = 4,096. A `rfl` over a range of about 10⁴ in this project already needed maxRecDepth 100000. [OBS: PROOF.md:520]
   - So C-0036, structural invalidity and "valid but beyond the ladder" all predict zero recoveries at 1e4. Under the stage rule, an experiment where every hypothesis predicts the same outcome is worthless.
   - **Budget is also infeasible:** about 209 artifacts × 10 settings × up to 1,800 s is far above the 8 CPU-h ceiling. By B's own rule the full ladder is infeasible before it starts.

### Evidence problems
- **"The expected local results path was absent here" is false.** `results/proof/lean_goedel_kitg_dev.jsonl` exists (8.8 MB, 960 rows). [OBS] B built the proof design without the inventory that would have exposed fatal flaw 1.
- **The computation manifest lists filenames "not inventoried".** The OBS tags support only that the names exist in scripts, not that the rows exist, are eligible, or carry costs. That is not lockable under the operator directive, which asks for a fully specified row manifest.

### Fixable weaknesses
- **K = 2 has no frozen comparator.** B correctly notes that full ASC-2 is K = 3 and that a capped K = 2 version "must be explicitly named and defined", but never defines it. The directive requires comparators fixed before any row is read.
- **No a priori detectable effect.** Power is deferred to the preflight ("actual power is unknown"). Rule 11 requires the MDE against the plausible effect before the run. B gives no expectation of which cells can decide anything, so another underpowered round is not prevented.
- **The known-answer check is deterministic** (every candidate correct, costs 2 vs 8 ktok). It has zero variance, so the interval is degenerate. It checks accounting but not the clustered bootstrap or coverage. It meets the directive in letter only.
- **No derived quantitative model on the computation side** (rule 12). The table restates C-0033's threshold. For the proof side, the scaling prediction is admitted to be untestable.
- **No grader-defect sensitivity rule** is turned into a decision bound. "Worst-case sensitivity bounds" is stated but not formalised.

### Unique value (should survive)
- **The pricing argument for the prefix oracle:** pricing attempts individually makes discarded attempts free. This is the cleanest statement of why the directive's literal B_K is not same-class.
- **The explicit same-class objection** to PHP (hinted path; independent seeds cannot supply its counterfactual continuations) and to K = 2 ASC-2.
- **"Partial run cannot falsify"** and "missing acquisition costs → infeasible, never silently dropped".
- **A deterministic all-wrong, positive-cost case** to catch accounting that treats discarded attempts as free. It belongs alongside A's stochastic check.

---

## Shared gap (both candidates)
- **Neither uses the recorded pass@k table** (PREREG_DIFF:1703–1707) to predict pre-run where C-0033 is foregone. Gains of +14 to +16 pass@3 points at 5–8 ktok per attempt suggest that Euler and MathConstruct hindsight headroom will exceed 2 U against ONE, and probably against PHP and OWN-EF-GJ too.
- **So the only truly uncertain cell is OR** (one attempt 82.8%, ASC-2 83.8%).
- **Cheapest check:** compute the expected O^P_K − comparator from those stored pass@k values before locking, and state which cells' decisions are already predictable. This also reinforces the earlier synthesis point that headroom above 2 U would show opportunity, not an implementable policy.

## Head-to-head
- **A is clearly more useful for the next step.**
  - Its inventory is verified and corrects the proof design.
  - Its power windows are computed and correct under its stated bound.
  - Its comparators, inference, replay targets and controls are concrete enough to lock after three small fixes: the planted-power target, the ENUM classifier, and labelling cross-class contrasts.
- **B's computation design is sound in concept but not lockable**: no K = 2 comparator, no inventory, power deferred. Its proof ladder cannot discriminate.
- **For the synthesis:** base it on A, and import B's same-class labelling and its deterministic cost-accounting case.

```verdict
preferred: A
fatal:
  A: ["planted known-answer requires P(LCL>2)=0.80±0.04 but the planted data give ~0.91 (one-sided) / ~0.85 (two-sided): a correct pipeline is declared infeasible (one-line fix)", "ENUM route class (no `have`) is empty: 269/269 complete G1>=1e4 bodies contain `have`, so R-hat is empty and the calibrated scaling prediction cannot be contradicted as frozen"]
  B: ["proof ladder cannot discriminate: heartbeats unlimited (maxHeartbeats 0 in all headers), zero timeout/heartbeat failures, maxRecDepth top rung 8x512=4096 is below the ~1e5 already needed for a 1e4-range rfl; all hypotheses predict zero recoveries, and 8 CPU-h cannot cover the ladder"]
fabrication_suspected:
  A: []
  B: []
```