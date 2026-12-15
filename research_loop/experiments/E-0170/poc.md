# E-0170 — premise-witness priority diagnostic on unseen theorems

**prediction not met** · audit ✓ passed · 0.778 GPU-h (measured)

A model writes several formal versions of an English theorem, and we discard those a small graph disproves. We ask whether preferring a version whose every assumption is needed ever rescues a theorem that simpler choices get wrong. No rescue would end this idea here; several would justify a properly sized test.

- Tests **C-0306** (solution, now parked): Among translations of an English theorem not refuted by small bipartite-graph countermodels, preferring the first whose every premise has a deletion countermodel (falling back to the first survivor) submits more faithful Lean-verified statements than taking the first survivor, on identical samples and model tokens.

## 1. What the idea changes

```mermaid
flowchart LR
  E[English theorem] --> S["8 translations"]
  S --> V[countermodel veto]
  V --> F[first survivor]
  V --> W["witness priority (tested)"]
  V --> C["symbol coverage (new)"]
  F --> B["token frontier (new)"]
  C --> B
  W --> G["name-preserving grade (changed)"]
  B --> G
  G --> L[Lean check]
```

## 2. Prediction vs result

- **met** — rescue_share_upper95 (premise_priority) = 0.04573, predicted < 0.05 · A net gain of 0.05 is excluded on this panel.

![rescue_share_upper95](figures/prediction-1.svg)

- **not met** — frontier_gain_ci_low (premise_priority) = 0, predicted > 0.0 · The rule is above the baseline frontier at matched tokens.

![frontier_gain_ci_low](figures/prediction-2.svg)

- **not met** — frontier_gain (premise_priority) = 0, predicted > 0.05 · The observed gain is large enough to follow up.

![frontier_gain](figures/prediction-3.svg)

- **not met** — residual_headroom_upper95 (symbol_coverage) = 0.07199, predicted < 0.05 · Symbol coverage leaves no worthwhile room for another survivor selector.

![residual_headroom_upper95](figures/prediction-4.svg)

## 3. Figures from the run

_None listed in `results/figures.yaml`._

## Ruled out on the way

- C-0305 (parked): When two countermodel-surviving formal translations of an English theorem disagree on whether the premises or the conclusion hold for a concrete small bipartite graph, asking the translating model that one question from the English source alone, and switching only if the answer supports the challenger, submits more faithful Lean-verified statements than a direct source-to-candidates comparison with the same token allowance.
- C-0314 (killed): On bipartite-graph matching lemmas with theorem structures held out from training, fine-tuning Qwen3-4B on its own translations that survive a small-graph countermodel search gives a higher one-shot rate of faithful, Lean-proved statements than identically budgeted fine-tuning on its structurally valid translations, and lies above the accuracy-tokens frontier of untrained one-shot and first-survivor sampling.
- C-0315 (refuted): When Qwen3-4B's translation of a matching lemma is first disproved by a small graph, one repair turn that shows the model that graph yields more faithful, Lean-proved submissions than a fresh draw under the same total token cap; this uses an answer-time countermodel search and is a with-check secondary method.
- C-0321 (killed): On candidate Lean translations of plane-geometry theorems in one typed fragment, a sampler that reserves part of a fixed draw budget for admissible boundary configurations (permitted collinearity, point-order changes) finds certified counterexamples to unfaithful translations in more cases than ordinary constructive sampling under the same exact evaluator and the same processor-time budget.
- C-0322 (parked): For Qwen3-4B translating synthetic bipartite-graph theorems under a free countermodel veto, a first-survivor policy that uses non-thinking draws with a retry cap locked on development theorems reaches the faithful, Lean-proved accuracy of the best thinking-mode retry mixture within 6 percentage points at no more than half its total tokens on held-out theorems.
  - G-0052: E-0168 could not pass its power gate, only 2 of 12 development theorems had an eligible pair, and after hand correction of the grader direct comparison was right on both pairs, so no gain over it can be sized.
  - G-0060: In the audited E-0188 bound over 128 synthetic matching theorems x 2 wordings x 4 replicates, the repair-favouring gain was -1.17 points with a 95 percent upper end of +0.98, below the registered +7-point threshold, and under current labels the fresh draw was both cheaper (8,090 versus 8,239 tokens) and more accurate (34.5 versus 30.5 percent).
  - G-0061: C-0328 measured a paired gap of 0.000 between the samplers on 46 unfaithful translations, and the audited E-0187 showed that real-arithmetic search certifies no counterexample for any of the 27 errors the lattice missed, leaving at most 2 of 46 (4.3 points) for any sampler to gain, below the registered 10-point worthwhile gain.
  - G-0065: engine KILL verdict of E-0171: kill condition met: gain_vs_valid_ci_high veto_student = 0.06641 (< 0.1: met)
  - G-0068: killed at iter 490 by both voters: Two preregistered experiments are queued: agreement stopping against first-survivor and fixed-cap voting at matched tokens, and a CPU test of whether wrong-survivor dispersion predicts early wrong agreement. Results should be analyzed next.

## Model usage

- Running and auditing: Claude 2 calls · ≈$0.00 · 0 tok | Codex 1 calls (6.2-sol 1) · 61.0k fresh of 540.4k tok
- The iteration that designed it (shared with any other experiment it designed): Claude 2 calls · ≈$3.01 · 5.59M tok | Codex 1 calls (6.2-sol 1) · 60.4k fresh of 393.0k tok

_Tokens and calls; ≈$ is an API-equivalent estimate, not a bill._

---
_Built by the engine from `prereg.md`, `results/metrics.json`, `results/figures.yaml`, `concept.mmd` and `audit.json`. Raw report: [exec_report.md](exec_report.md)._
