# E-0178 — boundary-stratified versus ordinary counterexample sampling for geometry translations

**prediction not met** · audit ✗ failed · 0 GPU-h (measured)

- Tests **C-0321** (solution, now killed): On candidate Lean translations of plane-geometry theorems in one typed fragment, a sampler that reserves part of a fixed draw budget for admissible boundary configurations (permitted collinearity, point-order changes) finds certified counterexamples to unfaithful translations in more cases than ordinary constructive sampling under the same exact evaluator and the same processor-time budget.

## 1. What the idea changes

_No concept diagram (the S1/S6 synthesis writes one in a `concept` block)._

## 2. Prediction vs result

- **not met** [win] — witness_found_rate (boundary vs ordinary) = 0, predicted > 0.25 · At least 25 points more real unfaithful translations get a certified witness, which is the paired MDE at n of 20 and would change how builders spend veto budget.

![witness_found_rate](figures/prediction-1.svg)

- **met** [kill] — witness_found_rate (boundary vs ordinary) = 0, predicted < 0.1 · A gain under 10 points means ordinary sampling is already close to sufficient.

![witness_found_rate](figures/prediction-2.svg)

## 3. Figures from the run

### Certified witnesses per sampler on real unfaithful translations

![Certified witnesses per sampler on real unfaithful translations](results/figures/found_rates.png)

Mean over candidates of the fraction of 5 seeds (12 CPU seconds each) with a certified witness; bars with 95% candidate bootstrap whiskers; right group = candidates that have a countermodel by any search. **How to read:** Compare the blue boundary bar with the gold ordinary bar (primary comparator, unfiltered constructive sampling) in each group; the grey bar is ordinary sampling with a collinearity filter (secondary).

## Ruled out on the way

- C-0305 (parked): When two countermodel-surviving formal translations of an English theorem disagree on whether the premises or the conclusion hold for a concrete small bipartite graph, asking the translating model that one question from the English source alone, and switching only if the answer supports the challenger, submits more faithful Lean-verified statements than a direct source-to-candidates comparison with the same token allowance.
- C-0306 (parked): Among translations of an English theorem not refuted by small bipartite-graph countermodels, preferring the first whose every premise has a deletion countermodel (falling back to the first survivor) submits more faithful Lean-verified statements than taking the first survivor, on identical samples and model tokens.
- C-0314 (killed): On bipartite-graph matching lemmas with theorem structures held out from training, fine-tuning Qwen3-4B on its own translations that survive a small-graph countermodel search gives a higher one-shot rate of faithful, Lean-proved statements than identically budgeted fine-tuning on its structurally valid translations, and lies above the accuracy-tokens frontier of untrained one-shot and first-survivor sampling.
- C-0315 (refuted): When Qwen3-4B's translation of a matching lemma is first disproved by a small graph, one repair turn that shows the model that graph yields more faithful, Lean-proved submissions than a fresh draw under the same total token cap; this uses an answer-time countermodel search and is a with-check secondary method.
- C-0322 (parked): For Qwen3-4B translating synthetic bipartite-graph theorems under a free countermodel veto, a first-survivor policy that uses non-thinking draws with a retry cap locked on development theorems reaches the faithful, Lean-proved accuracy of the best thinking-mode retry mixture within 6 percentage points at no more than half its total tokens on held-out theorems.
  - G-0052: E-0168 could not pass its power gate, only 2 of 12 development theorems had an eligible pair, and after hand correction of the grader direct comparison was right on both pairs, so no gain over it can be sized.
  - G-0053: On 64 unseen synthetic bipartite-graph theorems the rule gave 0 rescues and 0 regressions (one-sided 95% upper bound 0.046), and 174 of 175 survivors passed the witness test, leaving the rule almost nothing to choose between.
  - G-0060: In the audited E-0188 bound over 128 synthetic matching theorems x 2 wordings x 4 replicates, the repair-favouring gain was -1.17 points with a 95 percent upper end of +0.98, below the registered +7-point threshold, and under current labels the fresh draw was both cheaper (8,090 versus 8,239 tokens) and more accurate (34.5 versus 30.5 percent).
  - G-0065: engine KILL verdict of E-0171: kill condition met: gain_vs_valid_ci_high veto_student = 0.06641 (< 0.1: met)

## Model usage

- Running and auditing: Claude 3 calls · ≈$0.00 · 0 tok | Codex 1 calls (6.2-sol 1) · 59.0k fresh of 512.3k tok
- The iteration that designed it (shared with any other experiment it designed): Claude 2 calls · ≈$1.03 · 1.69M tok | Codex 2 calls (6.2-sol 2) · 108.5k fresh of 809.2k tok

_Tokens and calls; ≈$ is an API-equivalent estimate, not a bill._

---
_Built by the engine from `prereg.md`, `results/metrics.json`, `results/figures.yaml`, `concept.mmd` and `audit.json`. Raw report: [exec_report.md](exec_report.md)._
