# E-0171 — countermodel-veto self-training versus valid-sample self-training

**KILL (engine)** · audit ✓ passed · 3.63 GPU-h (measured)

A small model translates theorems into formal statements. We fine-tune one copy on its own well-formed translations and another on those that no small graph disproves, then ask which gives more faithful statements in a single try on new kinds of theorem.

- Tests **C-0314** (solution, now killed): On bipartite-graph matching lemmas with theorem structures held out from training, fine-tuning Qwen3-4B on its own translations that survive a small-graph countermodel search gives a higher one-shot rate of faithful, Lean-proved statements than identically budgeted fine-tuning on its structurally valid translations, and lies above the accuracy-tokens frontier of untrained one-shot and first-survivor sampling.

## 1. What the idea changes

_No concept diagram (the S1/S6 synthesis writes one in a `concept` block)._

## 2. Prediction vs result

- **not met** [win] — gain_vs_valid (veto_student) = 0.02148, predicted > 0.1 · The veto adds a gain large enough to justify it.

![gain_vs_valid](figures/prediction-1.svg)

- **not met** [win] — gain_vs_valid_ci_low (veto_student) = -0.02148, predicted > 0.0 · The gain over valid-sample training is resolved.

![gain_vs_valid_ci_low](figures/prediction-2.svg)

- **not met** [win] — frontier_gain_ci_low (veto_student) = -0.0428, predicted > 0.0 · The student lies above the measured frontier at its token count.

![frontier_gain_ci_low](figures/prediction-3.svg)

- **met** [kill] — gain_vs_valid_ci_high (veto_student) = 0.06641, predicted < 0.1 · A worthwhile veto-specific gain is excluded.

![gain_vs_valid_ci_high](figures/prediction-4.svg)

- **not met** [kill] — frontier_gain_ci_high (veto_student) = 0.05387, predicted < 0.0 · The student loses to sampling the untrained model.

![frontier_gain_ci_high](figures/prediction-5.svg)

## 3. Figures from the run

### Accuracy versus tokens on the evaluation theorems

![Accuracy versus tokens on the evaluation theorems](results/figures/accuracy_tokens.png)

Mean over 128 theorems (2 wordings x 2 draws for one-shot arms; untrained first-survivor streams of up to 8 samples). First-survivor sampling uses one answer-time check: the countermodel veto applied to the candidate statement alone (no reference, no Lean). Dark line = the registered frontier: upper convex hull of the untrained points with the zero-token policy (0 tokens, 0 success), as in the primary analysis. Student markers are point estimates without intervals; intervals are in results/summary_eval.json. **How to read:** A student marker above the dark line is above the matched-cost frontier at its token count (point estimate only).

### Survival versus faithfulness per arm

![Survival versus faithfulness per arm](results/figures/survival_vs_faithful.png)

One-shot outputs of the evaluation theorems, 4 per theorem (2 wordings x 2 draws). **How to read:** Reward hacking would show the survivor student with higher survival but no higher faithful rate.

### Training loss of the two students

![Training loss of the two students](results/figures/train_loss.png)

One training seed per arm; loss on target tokens of the self-generated translations. **How to read:** Both arms see the same number of examples and steps; differing curves reflect the different target sets.

## Ruled out on the way

- C-0305 (parked): When two countermodel-surviving formal translations of an English theorem disagree on whether the premises or the conclusion hold for a concrete small bipartite graph, asking the translating model that one question from the English source alone, and switching only if the answer supports the challenger, submits more faithful Lean-verified statements than a direct source-to-candidates comparison with the same token allowance.
- C-0306 (parked): Among translations of an English theorem not refuted by small bipartite-graph countermodels, preferring the first whose every premise has a deletion countermodel (falling back to the first survivor) submits more faithful Lean-verified statements than taking the first survivor, on identical samples and model tokens.
- C-0315 (refuted): When Qwen3-4B's translation of a matching lemma is first disproved by a small graph, one repair turn that shows the model that graph yields more faithful, Lean-proved submissions than a fresh draw under the same total token cap; this uses an answer-time countermodel search and is a with-check secondary method.
- C-0321 (killed): On candidate Lean translations of plane-geometry theorems in one typed fragment, a sampler that reserves part of a fixed draw budget for admissible boundary configurations (permitted collinearity, point-order changes) finds certified counterexamples to unfaithful translations in more cases than ordinary constructive sampling under the same exact evaluator and the same processor-time budget.
- C-0322 (parked): For Qwen3-4B translating synthetic bipartite-graph theorems under a free countermodel veto, a first-survivor policy that uses non-thinking draws with a retry cap locked on development theorems reaches the faithful, Lean-proved accuracy of the best thinking-mode retry mixture within 6 percentage points at no more than half its total tokens on held-out theorems.
  - G-0052: E-0168 could not pass its power gate, only 2 of 12 development theorems had an eligible pair, and after hand correction of the grader direct comparison was right on both pairs, so no gain over it can be sized.
  - G-0053: On 64 unseen synthetic bipartite-graph theorems the rule gave 0 rescues and 0 regressions (one-sided 95% upper bound 0.046), and 174 of 175 survivors passed the witness test, leaving the rule almost nothing to choose between.
  - G-0060: In the audited E-0188 bound over 128 synthetic matching theorems x 2 wordings x 4 replicates, the repair-favouring gain was -1.17 points with a 95 percent upper end of +0.98, below the registered +7-point threshold, and under current labels the fresh draw was both cheaper (8,090 versus 8,239 tokens) and more accurate (34.5 versus 30.5 percent).
  - G-0061: C-0328 measured a paired gap of 0.000 between the samplers on 46 unfaithful translations, and the audited E-0187 showed that real-arithmetic search certifies no counterexample for any of the 27 errors the lattice missed, leaving at most 2 of 46 (4.3 points) for any sampler to gain, below the registered 10-point worthwhile gain.
  - G-0068: killed at iter 490 by both voters: Two preregistered experiments are queued: agreement stopping against first-survivor and fixed-cap voting at matched tokens, and a CPU test of whether wrong-survivor dispersion predicts early wrong agreement. Results should be analyzed next.

## Model usage

- Running and auditing: Claude 3 calls · ≈$0.00 · 0 tok | Codex 3 calls (6.2-sol 2 · 6-luna 1) · 146.2k fresh of 1.05M tok
- The iteration that designed it (shared with any other experiment it designed): Claude 2 calls · ≈$2.21 · 2.18M tok | Codex 2 calls (6.2-sol 2) · 109.3k fresh of 868.4k tok

_Tokens and calls; ≈$ is an API-equivalent estimate, not a bill._

---
_Built by the engine from `prereg.md`, `results/metrics.json`, `results/figures.yaml`, `concept.mmd` and `audit.json`. Raw report: [exec_report.md](exec_report.md)._
