# Preregistration — E-0178: boundary-stratified versus ordinary counterexample sampling for geometry translations

**In plain words:** A model writes a formal version of a plane-geometry theorem, and a cheap search tries to disprove it with a concrete figure. Ordinary random figures can miss errors that appear only in special positions, such as three points becoming collinear. We test whether spending part of the same search budget on such special positions finds more real errors. A win tells builders to reserve draws for them; a kill says ordinary sampling is enough.

- Type: poc
- Target claims: C-0321
- Code change: new
- Depends on: none
- Actions: win → build the end-to-end accuracy-and-tokens comparison (veto then Lean) on the geometry fragment; kill → keep ordinary sampling, drop the boundary idea, and return the geometry route to the PI as a plain-veto replication of arXiv:2610.20573.
- Retry because: none
- Rival mechanism: ordinary constructive sampling already covers the failure regions, so both samplers certify the same witnesses on the same real errors (difference near 0). The boundary idea predicts the extra witnesses come from errors confined to equality or ordering cases, a specific subset of items.
- Threshold basis: with n ≥ 20 paired errors and a paired difference SD of about 0.4 (a guess: each error is found or missed by each sampler), MDE ≈ 2.80·0.4/√20 ≈ 0.25. So the win margin is 25 points; the kill margin of 10 points is below it, and between them the result is HOLD (imprecise). A 25-point gain would change what a builder spends the veto budget on.
- Size: independent units are real unfaithful translations (at least 20 required, from Qwen3-4B on about 40 hand-written theorems), plus 20 hand-verified faithful translations for false-rejection. Stage 1 runs on CPU only and stops if fewer than 20 real unfaithful candidates exist; that outcome is called infeasible, not falsified.
- Inputs: none (all theorems, the typed fragment, samplers and Lean glue are built inside this experiment; Qwen3-4B served as in `experiment/code/gen.py`; stage-2 Lean glue reuses `experiment/code/teammate_d5cb40a/lean_env.py`).
- Start from: `experiment/code/gen.py` (generation driver, new geometry prompt and schema); `experiment/code/grading.py` for grade bookkeeping.
- One-item command: none (new code; the executor smokes on 1–2 theorems first and checks the known-answer fixture before the full run).
- Expected fields: per candidate `{theorem_id, sampler, draws, cpu_seconds, witness_certified, grade}`.
- Question (one sentence): At equal processor time, does a sampler that reserves draws for admissible boundary configurations certify witnesses for more real unfaithful geometry translations than ordinary constructive sampling?

## Machine-readable predictions
```predictions
- claim: C-0321
  role: win
  metric: witness_found_rate
  group: boundary
  vs: ordinary
  direction: above
  threshold: 0.25
  why: "At least 25 points more real unfaithful translations get a certified witness, which is the paired MDE at n of 20 and would change how builders spend veto budget."
  p: 0.3
- claim: C-0321
  role: kill
  metric: witness_found_rate
  group: boundary
  vs: ordinary
  direction: below
  threshold: 0.10
  why: "A gain under 10 points means ordinary sampling is already close to sufficient."
  p: 0.45
```

## Hypotheses under test & predictions
| Hypothesis (claim id) | Predicted outcome if true | Predicted outcome if false |
|---|---|---|
| C-0321 boundary sampling finds more | witness rate gap ≥ 0.25, extra items are boundary-only errors | gap < 0.10, same items found |

## Design
- Manipulated variable: share of draws reserved for admissible boundary strata (0 versus 30% of the budget).
- Controlled variables: exact evaluator, fragment, candidate set, CPU-time budget (including certification), no change to guard or Lean.
- Strongest simple baseline: ordinary constructive sampling with the same budget; also report the symbolic-search result on the same fragment if available.
- Model / data: Qwen3-4B translations of about 40 hand-written theorems; real errors hand-audited by Claude, with disagreements between grade and audit listed; planted-error fixtures kept separate.
- Seeds / independent items: at least 20 real unfaithful candidates; five sampler seeds per candidate; the unit of resampling is the candidate.
- Known-answer / sanity test: a planted missing-nondegeneracy fixture confined to a boundary configuration must be found by the boundary sampler in at least 95% of seeds and by the ordinary sampler in at most 5% (tolerance ±5 points); 20 faithful translations must be rejected 0 times.

## Metrics
- Primary: witness_found_rate per sampler on real errors, with a paired candidate-clustered bootstrap.
- Secondary: CPU seconds to first witness, false rejections of faithful translations, candidates proved true but unfaithful (reported apart from "no witness found").

## Decision rule (outcome → next action)
| Outcome | Interpretation | Claim status change | Next stage |
|---|---|---|---|
| gap ≥ 0.25 and no false rejection | boundary sampling helps | stays hypothesized, PROMOTE | end-to-end comparison |
| gap < 0.10 | ordinary sampling suffices | KILL C-0321 | return the geometry route |
| 0.10 ≤ gap < 0.25 | imprecise | none | one redesign at more candidates |
| fewer than 20 real errors | infeasible | none | rescope the theorem set |

## Budget
- Max GPU-hours: 1.5
- Max wall-clock: 6 hours (CPU-heavy)

## Pseudocode
```
theorems = hand_written_geometry(40); cands = qwen3_4b_translate(theorems, k=4)
audit = claude_hand_audit(cands)            # faithful / unfaithful
for c in cands: for s in {ordinary, boundary}: for seed in 5:
    found = certify_witness(c, sampler=s, budget_cpu=B)
report paired difference per candidate; fixtures and faithful set reported separately
```
