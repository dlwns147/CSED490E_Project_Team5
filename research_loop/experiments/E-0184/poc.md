# E-0184 — can better refutation coverage change any faithful translation selection?

**prediction not met** · audit ✗ failed · 0 GPU-h (measured)

- Tests **C-0327** (solution, now parked): For Qwen3-4B Lean translations of true theorems in the E-0177 pool (111 theorems, 32 draws each, 3x3 bipartite finite-model universe), a premise-conditioned witness search (premise-ordered exact search, or premise-first construction) verifies refuting witnesses for wrong candidates that the existing 3000-instance mixed generator fails to refute, and at the same CPU cost per candidate the extra witnesses raise the net number of theorems whose submitted 8-draw translation is faithful under a fixed vetoed-plurality selector.

## 1. What the idea changes

```mermaid
flowchart LR
  S[stored E-0177 candidates] --> R[rebuild candidate-only ensembles and verify stored flag]
  R --> X[exact premise-ordered search on all candidates]
  X --> B["optimistic bound on theorems that could gain"]
  B -->|"bound below 3"| K[kill C-0327]
  B -->|"3 to 8"| H[hold]
  B -->|"9 or more"| T["equal-CPU test (changed): existing reseeded vs solver vs premise-first"]
  T --> N[net faithful selection at 8 draws]
```

## 2. Prediction vs result

- **not met** [kill] — optimistic_gain_bound_theorems (existing_generator) = 9.6, predicted < 3.0 · even if every refutable or unresolved wrong candidate were removed, fewer than 3 of 111 theorems could change from an unfaithful to a faithful submitted translation (mean over 5 frozen 8-draw subsets); no generator can then change 3 theorems favourably on this panel in the 3x3 universe

![optimistic_gain_bound_theorems](figures/prediction-1.svg)

- **not met** [win] — net_faithful_selection_gain_8draws (premise_conditioned vs existing_veto) = 0.003604, predicted > 0.03 · Stage 2 only: paired net faithful-selection gain at 8 draws of the premise-conditioned witness source over the existing-generator veto, at equal per-candidate CPU including failed searches, is at least 0.03 with the cluster-bootstrap 95% lower bound above 0; a wrong-to-wrong change counts as zero

![net_faithful_selection_gain_8draws](figures/prediction-2.svg)

- **no data** [kill] — net_faithful_selection_gain_upper_ci (premise_conditioned vs existing_veto) = –, predicted < 0.03 · Stage 2 only: the upper end of the paired cluster-bootstrap 95% interval for the net faithful-selection gain is below 0.03, which is the ledger falsifier read on signed gain; exactly zero changes is registered as zero

![net_faithful_selection_gain_upper_ci](figures/prediction-3.svg)

## 3. Figures from the run

### Optimistic bound and stage 2 net gain

![Optimistic bound and stage 2 net gain](results/figures/bound_and_gain.png)

111 theorems, five frozen 8-draw subsets, equal CPU time T_c per candidate. **How to read:** Left, every subset has a bound of 6 to 14 theorems (mean 9.6). Right, net gain over the existing veto: solver 0.004 [0.000, 0.009], reseeded 0.016 [0.007, 0.026], premise-first 0.022 [0.009, 0.038]; the dashed line is the 0.03 margin.

## Ruled out on the way

- C-0302 (parked): For Qwen3-4B formal translations of true theorems, taking the most common meaning class among those not dominated in logical strength (weaker-or-equal hypotheses and stronger-or-equal conclusion, certified in Lean, at least one strict) among Lean-proved candidates selects a faithful statement more often than taking the most common class among the same proved candidates, with no extra model tokens.
- C-0303 (parked): For Qwen3-4B formal translation at equal total model tokens, sampling across audited meaning-preserving paraphrases of the English theorem yields a faithful, Lean-proved selection more often than resampling the original wording, under the same proof-filtered plurality selector and Lean budget.
- C-0316 (parked): For Qwen3-4B formal translations of true theorems under the original wording, the most common wrong meaning class among guard-passed draws is at least as large as the faithful class on at least half of the theorems that have a faithful guard-passed draw among 16 original draws.
- C-0317 (parked): For Qwen3-4B formal translation at equal total model tokens, scoring each Lean-proved meaning class by the number of distinct phrasings (original plus four audited paraphrases) in which it appears, with ties broken by pooled count, selects a faithful statement more often than original-wording resampling under proof-filtered plurality.
- C-0318 (parked): For Qwen3-4B formal translations of true theorems, two wrong guard-passed draws from different rendered wordings of the English theorem land in the same meaning class at most 0.60 times as often as two wrong draws from the same wording, beyond what shuffling wording labels within a theorem produces.
- C-0319 (parked): For Qwen3-4B formal translations of true theorems with the English wording fixed, giving the translator different frozen source-only symbol-hint lists decorrelates wrong guard-passed meaning classes more than giving different English wordings does, measured as a larger drop of the cross-variant collision rate below the within-variant rate on the same theorems.
- C-0320 (parked): For Qwen3-4B formal translations of true theorems under the original wording, wrong guard-passed draws spread over at least five effective meaning classes per theorem, so the faithful class is the strict plurality among guard-passed draws on most theorems that have a faithful draw, and its plurality rate keeps rising as draws increase from 8 to 32.
- C-0326 (parked): For Qwen3-4B Lean translations of true theorems in the E-0177 pool (111 theorems, 32 draws each), removing each draw whose candidate-only finite-model witnesses refute it (all hypotheses hold and the goal fails) before the plurality vote raises 8-draw faithful-selection success over the plain vote at zero extra model tokens, and plurality over the surviving classes adds to the first-surviving-draw rule under the same veto.
  - G-0054: It cannot run without a reviewer retry_ok, and whether wrong meanings decorrelate across wordings, the premise of the vote, is untested.
  - G-0055: On 111 theorems with 32 draws each the cross-fitted wrong-beats-faithful rate was 0.40 with a 95% interval of 0.28 to 0.55 under exact keys, straddling the 0.5 threshold, and the idea had used its two runs without a promote or kill verdict.
  - G-0056: Plurality success rose only 0.016 (exact keys) and 0.037 (finite-model classes) from 8 to 32 draws, with interval upper ends of 0.080 and 0.099, and the median effective number of wrong classes was about 2; the locked prereg had only a win row, which was not met, and the idea had used its two runs.

## Model usage

- Running and auditing: Claude 1 calls · ≈$0.00 · 0 tok | Codex 1 calls (6.2-sol 1) · 61.6k fresh of 545.2k tok
- The iteration that designed it (shared with any other experiment it designed): Claude 2 calls · ≈$1.31 · 2.56M tok | Codex 1 calls (6.2-sol 1) · 61.2k fresh of 437.7k tok

_Tokens and calls; ≈$ is an API-equivalent estimate, not a bill._

---
_Built by the engine from `prereg.md`, `results/metrics.json`, `results/figures.yaml`, `concept.mmd` and `audit.json`. Raw report: [exec_report.md](exec_report.md)._
