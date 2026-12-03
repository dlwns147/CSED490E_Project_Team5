# Phase B: blind review, iteration 5, S1 (diagnose)

Before judging, I checked both candidates against the record. These figures hold up:
- **E-0035 results:** `host/rloop/experiments/E-0035/results.md`.
- **The selection-map and pooled-vs-within-pair sections:** `docs/prereg/PREREG_DIFF.md`, around l.1870–1910.
- **E-0017 results.**
- **The `poc/tir_submit.py` return schema.**
- **E-0036's existence.**

I list the failed checks where they apply.

---

## Candidate A: one proposal (static selection value W and gated continuation G at K=2)

### 1. Fatal flaws
- **The distinction the proposal is built around does not exist against ONE at K=2.** A says its purpose is to separate "answer-selection value from stopping value", and its hypothesis table has a row "useful stopping without useful selection (W<2, G≥2)". [OBS:candidates/A.md]
  - The comparator at K=2 is ONE, which never pays for attempt 2. So a K=2 policy cannot save any cost relative to ONE. [INFER]
  - Its gain over ONE breaks down exactly as Gain = π_C·[100(a·r₀₁ − b(1−r₁₀)) − c_C]. Here a and b are the rescue rate (attempt 1 wrong, attempt 2 right) and the harm rate (the reverse) on the problems C where the policy buys attempt 2. r₀₁ and r₁₀ are how often the selector keeps the right attempt in each case, and c_C is the price of attempt 2. [INFER]
  - Nothing in that sum is pure "stopping value". G > 0 requires the selector to beat chance on 01/10 pairs inside the gated set.
  - Assume exchangeable seeds and a signal that carries only difficulty, as B's lemma does. Then a = b on every problem, and every (gate, selector) policy has gain ≤ 0. [INFER; I checked the derivation]
  - So the reading "G ≥ 2 with W < 2 means useful stopping" is wrong. What it actually means is that **selection value is concentrated where the gate fires**. W is averaged over all pairs; G is not.
  - The W and G measurements can still be used. A's ledger mapping, though ("Positive G without W evidence must not promote C-0035"), would block exactly the case that does identify within-problem information.
  - A has carried over C-0035's note ("positive combined stopping-and-selection utility does not identify within-problem information"). That note does not hold against ONE at K=2. A should have caught this.

### 2. Evidence problems
- None found. A's OBS claims about `tir_submit.py` are correct:
  - the returned record has `out_tokens`, `finish`, `outs`, `subs`, `tool_tokens`, `prefill_tokens` and `spec_tokens` (l.147, l.190);
  - it has no logprobs.
- The E-0035 populations and readers match the prereg (l.31). The claim that E-0036 exists is correct.

### 3. Fixable weaknesses
- **The detectable effect is not stated.** Rule 11 asks for the detectable effect before any run. A defers it to a "disjoint calibration partition", which also shrinks the confirmatory n.
  - This is honest, but under the 12-02 directive ("a prereg that cannot be executed as written is a fatal flaw"), A ends this S1 without a computed gate.
  - The cheapest fix: compute s_D for a fixed, label-free policy contrast now. For example, use PROV2-style replacement against ONE on the E-0035 rows, which has no fitted parts.
- **The features are not frozen.** The "execution-support provenance ... one frozen extractor" is not named. B names `host/collab/data/provx.py`. "Claude must verify the selected files' actual schema before locking" leaves the design one step short of lockable.
- **The answer-empty feature can leak grader behaviour on MathConstruct.** E-0035 reports 43 graded-right rows with empty stored boxed text (results.md). On that family the feature partly encodes how the grader behaves, not the trace. A does not mention this.
- **The fitting machinery is heavy for a first diagnostic.** It uses nested 5×5 cross-fitting × 20,000 cluster-bootstrap refits × 6 endpoints, with unknown CPU cost.
  - The record's main signal (E-0017: provenance adds +0.057 nats only on Euler, about 0 elsewhere) suggests most cells will come out imprecise or null. A simpler, frozen rule would answer the first-order question.
- **The token accounting goes beyond the project's own U convention.** A demands all-stage accounting, including prefill tokens. The record's U figures use generated tokens; for example CONF-E2's ONE 45.6% @ 9.30k gives 40.94. Rule 10 asks that every *stage* be charged (spec check, judge), not prefill.
  - If prefill counts, every earlier baseline would have to be re-priced too. A should say which convention it means.

### 4. Unique value (keep in the synthesis)
- **A future-information known-answer test:** changing X₂ must never change whether attempt 2 is bought.
- **Accounting checks:** buying an unused second answer is still charged in full. Report E-0035-compatible and all-stage contrasts separately (spec, judge and tool tokens are stored separately).
- **Nested cross-fitting for continuation targets,** so that labels used to train the correctness model do not leak into the targets.
- **Explicit refusal to call the power gate passed** without a computed s_D. This is the right attitude under rule 11.
- **A check that G-0007's revive_if condition is not met.** B does not do this.

---

## Candidate B: P1 rescue identification (0 GPU), P2 rule-14 audit of rescue events (0 GPU), P3 in-trace confidence timing (6–8 GPU-h)

### 1. Fatal flaws
- None.

### 2. Evidence problems
I recomputed the derived numbers from E-0035 and they hold:
- **K=3 gap against ONE:** O₃ − ONE = 56.07−46.22 = 9.85, 86.39−82.38 = 4.01 and 86.45−77.61 = 8.84.
- **ONE against ASC-2:** +4.45 (Euler), −0.12 (OR) and +3.47 (MathConstruct).
- **Static break-even accuracy r:** 0.979 / 0.952 / 0.843.
  - These use c̄ = U lost to attempt-1 tokens = 5.28 / 0.62 / 2.59, and P₀₁ = 7.6 / 2.9 / 6.7 points.
- **φ\* = 1 − 2/H₂:** 0.72 / 0.30 / 0.69.
- **Within-pair rates and E-0017 figures:**
  - free signals 0.47–0.62;
  - tail confidence 0.70 / 0.79;
  - code-running judge 0.76;
  - E-0017's 24.1% vs 74.2%.
- **Citations:** both are in `refs.jsonl` as verified.

Three problems remain:
- **The detectable-effect estimate is not conservative.** B says s_D taken from E-0035's per-problem H₂(i) is "conservative, since |Gain_i| is bounded by the oracle's range". That is false.
  - H₂(i) ≥ 0 for each problem, because the oracle can always stop.
  - A policy contrast against ONE carries harm events (the b(1−r₁₀) term) and the cost of buying attempt 2 when no rescue follows. So Gain_i can be negative where H₂(i) = 0, and its variance can be larger than the oracle's.
  - The rule fixed in advance ("Euler MDE > 2.0 → diagnostic-only") is therefore computed from the wrong variance.
- **The "decisive number" relies on a selector P1 does not measure on its main population.** B says P1 has high expected information gain because r\* ≈ 0.7 sits "exactly where tail confidence lies (0.70–0.79)".
  - Tail confidence is stored only for tirdis2 Euler seeds 14–17. That is not the E-0035 population, and B marks it as secondary.
  - P1's main frozen selectors (PROV2-style, fewer tokens, submitted) have within-pair rates ≤ 0.62, below B's own r\* estimate.
  - So the main result is more predictable than B claims (C-0034 likely holds outside Euler). That lowers P1's real information gain, and the ranking argument leans on it.
- **The link between C-0043 and check (b) is mislabelled.** C-0043 is a lemma, true by derivation. Check (b) uses a gate made from other seeds' correctness, which satisfies x ⟂ y | problem by construction. So (b) tests only the exchangeability premise (C-0038). It says nothing about whether *real trace signals* carry only difficulty information. "Null check (b) passes → C-0043 supported" should read "C-0038 consistent at K=2". The real-signal premise is decided by A_g.

### 3. Fixable weaknesses
- **The multiplicity count is undefined.** P1 searches 5 gate signals × 9 quantiles × 3 selectors. "Simultaneous quantiles at 0.05/12" does not say which 12 endpoints. Γ_f and r\*_f are a max and a min over gates, so they are optimistic in-sample unless also cross-fitted; B half-concedes this with "in-sample only".
- **Token accounting:** P1 charges only out_tokens. This matches E-0035, and B states it as a limitation. A's separate all-stage contrast should be added.
- **P2's manifest misses a known suspect stratum:** E-0035's 43 MathConstruct graded-right rows with empty boxed text. Its known-answer test (≥ 9/10 on 10 planted items) cannot separate a 90% labeller from a 70% one. Use about 30 planted items.
- **P3 is fine as a third-ranked proposal but weakly grounded.** The H_early/H_late predictions are ad hoc rather than derived. It also needs a change to LPSession, which goes against "stored rows first". B itself makes it conditional on P1's result.
- **Expected outcomes by family:** E-0017 shows provenance adds information beyond difficulty only on Euler. So B should predict A_g > 0 on Euler only. "≥ 2 families" for C-0035 is then unlikely, and B should say so.

### 4. Unique value (keep in the synthesis)
- **The difficulty-only lemma** (correct, one-line proof). Against ONE at K=2, any capturable headroom must come from within-problem information. This turns "which signals identify headroom" into observables: gate asymmetry A_g = a − b, and the selector's r compared with a derived r\*_f. It also corrects the framing in C-0035's notes, which A inherited.
- **The exact gain decomposition** and the **gated break-even r\*_f**. This is a quantitative prediction the data can contradict, as rule 12 requires.
- **ONE beats ASC-2 on Euler and MathConstruct.** So C-0042's K=3 cells overstate the headroom against the strongest policy in the same class (9.85 / 4.01 / 8.84 U, not 14.30 / 3.89 / 12.32). This matters for how C-0033 and C-0042 are read.
- **P2, the rule-14 audit of rescue events,** with the break-even φ\* fixed in advance. OR (φ\* = 0.30) is the one family where grading defects, at the earlier 20/40 defect rate (E-0005/E-0006), could remove the headroom entirely. Rule 14 requires this audit before any gain is attributed.
- **A real-data null check that doubles as a C-0038 test,** and an exact-identity check on real rows.

---

## Head-to-head
B is more useful for the next step:
- Its lemma and exact decomposition show A's central "selection vs stopping" distinction to be ill-posed against ONE. They replace it with concrete measurements (A_g, r against r\*_f) that each hypothesis predicts differently.
- All of B's derived numbers check out against E-0035.
- B adds the rule-14 audit that A lacks, at 0 GPU-h.

B's detectable-effect estimate is wrong and must be recomputed from the contrast itself, using A's calibration-partition idea or a fixed label-free policy. The synthesis should also adopt A's future-information, accounting and nested-cross-fit checks.

```verdict
preferred: B
fatal:
  A: ["Core estimand 'stopping value vs selection value' is ill-posed against ONE at K=2: a K=2 policy saves no cost relative to ONE, so G>0 requires within-gate selection; the W<2,G>=2 row is misinterpreted and the ledger rule would block the case that identifies within-problem information"]
  B: []
fabrication_suspected:
  A: []
  B: []
```