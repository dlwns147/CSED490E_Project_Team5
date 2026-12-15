# E-0181 — is non-thinking translation failure a grader artifact, one repairable class, or diffuse?

**prediction not met** · audit ✗ failed · 0 GPU-h (measured)

- Tests **C-0322** (solution, now parked): For Qwen3-4B translating synthetic bipartite-graph theorems under a free countermodel veto, a first-survivor policy that uses non-thinking draws with a retry cap locked on development theorems reaches the faithful, Lean-proved accuracy of the best thinking-mode retry mixture within 6 percentage points at no more than half its total tokens on held-out theorems.

## 1. What the idea changes

```mermaid
flowchart LR
  D["stored E-0179 draws"] --> S["108 non-thinking survivors"]
  S --> E["semantic equivalence on small graphs (changed)"]
  E -->|equivalent| F["f_now: corrected precision"]
  E -->|not equivalent| C["class by premise and conclusion change"]
  C --> T["f_ceiling: one class repaired"]
  F --> R{"vs f_req from tokens"}
  T --> R
  R -->|f_now reaches| A["re-grade; bigger held-out test"]
  R -->|only ceiling reaches| P["repaired arm on fresh dev"]
  R -->|neither| K["kill C-0322"]
```

## 2. Prediction vs result

- **not met** [win] — ceiling_precision_minus_req_point (nothink) = -0.5465, predicted > 0.0 · The point estimate of the one-class-repair precision ceiling (equivalent survivors plus the largest non-equivalent class, divided by all survivors) is at least the required precision, so a repaired arm is worth one small test.

![ceiling_precision_minus_req_point](figures/prediction-1.svg)

- **met** [kill] — ceiling_precision_minus_req_upper95 (nothink) = -0.5465, predicted < 0.0 · The upper 95% bound of the ceiling is below the required precision, so no single-class repair can meet C-0322's target and the idea is dead.

![ceiling_precision_minus_req_upper95](figures/prediction-2.svg)

- **not met** — equiv_precision_minus_req_point (nothink) = -1.547, predicted > 0.0 · Corrected survivor precision already reaches the requirement under semantic equivalence, so the stored zero was a grading artifact.

![equiv_precision_minus_req_point](figures/prediction-3.svg)

## 3. Figures from the run

_None listed in `results/figures.yaml`._

## Ruled out on the way

- C-0305 (parked): When two countermodel-surviving formal translations of an English theorem disagree on whether the premises or the conclusion hold for a concrete small bipartite graph, asking the translating model that one question from the English source alone, and switching only if the answer supports the challenger, submits more faithful Lean-verified statements than a direct source-to-candidates comparison with the same token allowance.
- C-0306 (parked): Among translations of an English theorem not refuted by small bipartite-graph countermodels, preferring the first whose every premise has a deletion countermodel (falling back to the first survivor) submits more faithful Lean-verified statements than taking the first survivor, on identical samples and model tokens.
- C-0314 (killed): On bipartite-graph matching lemmas with theorem structures held out from training, fine-tuning Qwen3-4B on its own translations that survive a small-graph countermodel search gives a higher one-shot rate of faithful, Lean-proved statements than identically budgeted fine-tuning on its structurally valid translations, and lies above the accuracy-tokens frontier of untrained one-shot and first-survivor sampling.
- C-0315 (refuted): When Qwen3-4B's translation of a matching lemma is first disproved by a small graph, one repair turn that shows the model that graph yields more faithful, Lean-proved submissions than a fresh draw under the same total token cap; this uses an answer-time countermodel search and is a with-check secondary method.
- C-0321 (killed): On candidate Lean translations of plane-geometry theorems in one typed fragment, a sampler that reserves part of a fixed draw budget for admissible boundary configurations (permitted collinearity, point-order changes) finds certified counterexamples to unfaithful translations in more cases than ordinary constructive sampling under the same exact evaluator and the same processor-time budget.
  - G-0052: E-0168 could not pass its power gate, only 2 of 12 development theorems had an eligible pair, and after hand correction of the grader direct comparison was right on both pairs, so no gain over it can be sized.
  - G-0053: On 64 unseen synthetic bipartite-graph theorems the rule gave 0 rescues and 0 regressions (one-sided 95% upper bound 0.046), and 174 of 175 survivors passed the witness test, leaving the rule almost nothing to choose between.
  - G-0060: In the audited E-0188 bound over 128 synthetic matching theorems x 2 wordings x 4 replicates, the repair-favouring gain was -1.17 points with a 95 percent upper end of +0.98, below the registered +7-point threshold, and under current labels the fresh draw was both cheaper (8,090 versus 8,239 tokens) and more accurate (34.5 versus 30.5 percent).
  - G-0061: C-0328 measured a paired gap of 0.000 between the samplers on 46 unfaithful translations, and the audited E-0187 showed that real-arithmetic search certifies no counterexample for any of the 27 errors the lattice missed, leaving at most 2 of 46 (4.3 points) for any sampler to gain, below the registered 10-point worthwhile gain.
  - G-0065: engine KILL verdict of E-0171: kill condition met: gain_vs_valid_ci_high veto_student = 0.06641 (< 0.1: met)
  - G-0068: killed at iter 490 by both voters: Two preregistered experiments are queued: agreement stopping against first-survivor and fixed-cap voting at matched tokens, and a CPU test of whether wrong-survivor dispersion predicts early wrong agreement. Results should be analyzed next.

## Model usage

- Running and auditing: Claude 3 calls · ≈$0.00 · 0 tok | Codex 1 calls (6.2-sol 1) · 50.3k fresh of 377.8k tok
- The iteration that designed it (shared with any other experiment it designed): Claude 1 calls · ≈$0.82 · 1.89M tok | Codex –

_Tokens and calls; ≈$ is an API-equivalent estimate, not a bill._

---
_Built by the engine from `prereg.md`, `results/metrics.json`, `results/figures.yaml`, `concept.mmd` and `audit.json`. Raw report: [exec_report.md](exec_report.md)._
