# E-0180 — failure classes of non-thinking translation draws on stored development data

**prediction not checked** · audit ✗ failed · 0 GPU-h (measured)

- Tests **C-0320** (hypothesis, now parked): For Qwen3-4B formal translations of true theorems under the original wording, wrong guard-passed draws spread over at least five effective meaning classes per theorem, so the faithful class is the strict plurality among guard-passed draws on most theorems that have a faithful draw, and its plurality rate keeps rising as draws increase from 8 to 32.
- Tests **C-0322** (solution, now parked): For Qwen3-4B translating synthetic bipartite-graph theorems under a free countermodel veto, a first-survivor policy that uses non-thinking draws with a retry cap locked on development theorems reaches the faithful, Lean-proved accuracy of the best thinking-mode retry mixture within 6 percentage points at no more than half its total tokens on held-out theorems.

## 1. What the idea changes

```mermaid
flowchart LR
  D[stored E-0179 dev draws: 1,728] --> G[guard error classes]
  D --> S[unfaithful survivors vs reference]
  S --> C[premise-level diff classes]
  G --> T{top-class share}
  C --> T
  T -->|"concentrated: repair arm (changed question)"| R[design repaired non-thinking arm]
  T -->|diffuse| K[close C-0322, keep thinking]
```

## 2. Prediction vs result

- **no data** — guard_top_class_share (nothink) = –, predicted < 0.7 · One guard error class (for example the goal type error) holding at least 70% of the 622 non-thinking guard failures would point to a mechanical, repairable cause.
- **no data** — survivor_top_class_share (nothink) = –, predicted < 0.7 · One omission class (for example the missing ambient graph) holding at least 70% of the 108 unfaithful survivors would mean the wrong meanings are one repairable mistake rather than diffuse binding errors.
- **no data** — survivor_top_class_share (nothink) = –, predicted < 0.4 · A top-class share of at most 40% means wrong meanings are diffuse, so repeated drawing cannot help and reasoning tokens are the likely cause.
## 3. Figures from the run

_None listed in `results/figures.yaml`._

## Ruled out on the way

- C-0302 (parked): For Qwen3-4B formal translations of true theorems, taking the most common meaning class among those not dominated in logical strength (weaker-or-equal hypotheses and stronger-or-equal conclusion, certified in Lean, at least one strict) among Lean-proved candidates selects a faithful statement more often than taking the most common class among the same proved candidates, with no extra model tokens.
- C-0303 (parked): For Qwen3-4B formal translation at equal total model tokens, sampling across audited meaning-preserving paraphrases of the English theorem yields a faithful, Lean-proved selection more often than resampling the original wording, under the same proof-filtered plurality selector and Lean budget.
- C-0305 (parked): When two countermodel-surviving formal translations of an English theorem disagree on whether the premises or the conclusion hold for a concrete small bipartite graph, asking the translating model that one question from the English source alone, and switching only if the answer supports the challenger, submits more faithful Lean-verified statements than a direct source-to-candidates comparison with the same token allowance.
- C-0306 (parked): Among translations of an English theorem not refuted by small bipartite-graph countermodels, preferring the first whose every premise has a deletion countermodel (falling back to the first survivor) submits more faithful Lean-verified statements than taking the first survivor, on identical samples and model tokens.
- C-0314 (killed): On bipartite-graph matching lemmas with theorem structures held out from training, fine-tuning Qwen3-4B on its own translations that survive a small-graph countermodel search gives a higher one-shot rate of faithful, Lean-proved statements than identically budgeted fine-tuning on its structurally valid translations, and lies above the accuracy-tokens frontier of untrained one-shot and first-survivor sampling.
- C-0315 (refuted): When Qwen3-4B's translation of a matching lemma is first disproved by a small graph, one repair turn that shows the model that graph yields more faithful, Lean-proved submissions than a fresh draw under the same total token cap; this uses an answer-time countermodel search and is a with-check secondary method.
- C-0316 (parked): For Qwen3-4B formal translations of true theorems under the original wording, the most common wrong meaning class among guard-passed draws is at least as large as the faithful class on at least half of the theorems that have a faithful guard-passed draw among 16 original draws.
- C-0317 (parked): For Qwen3-4B formal translation at equal total model tokens, scoring each Lean-proved meaning class by the number of distinct phrasings (original plus four audited paraphrases) in which it appears, with ties broken by pooled count, selects a faithful statement more often than original-wording resampling under proof-filtered plurality.
- C-0318 (parked): For Qwen3-4B formal translations of true theorems, two wrong guard-passed draws from different rendered wordings of the English theorem land in the same meaning class at most 0.60 times as often as two wrong draws from the same wording, beyond what shuffling wording labels within a theorem produces.
- C-0319 (parked): For Qwen3-4B formal translations of true theorems with the English wording fixed, giving the translator different frozen source-only symbol-hint lists decorrelates wrong guard-passed meaning classes more than giving different English wordings does, measured as a larger drop of the cross-variant collision rate below the within-variant rate on the same theorems.
- C-0321 (killed): On candidate Lean translations of plane-geometry theorems in one typed fragment, a sampler that reserves part of a fixed draw budget for admissible boundary configurations (permitted collinearity, point-order changes) finds certified counterexamples to unfaithful translations in more cases than ordinary constructive sampling under the same exact evaluator and the same processor-time budget.
- C-0326 (parked): For Qwen3-4B Lean translations of true theorems in the E-0177 pool (111 theorems, 32 draws each), removing each draw whose candidate-only finite-model witnesses refute it (all hypotheses hold and the goal fails) before the plurality vote raises 8-draw faithful-selection success over the plain vote at zero extra model tokens, and plurality over the surviving classes adds to the first-surviving-draw rule under the same veto.
- C-0327 (parked): For Qwen3-4B Lean translations of true theorems in the E-0177 pool (111 theorems, 32 draws each, 3x3 bipartite finite-model universe), a premise-conditioned witness search (premise-ordered exact search, or premise-first construction) verifies refuting witnesses for wrong candidates that the existing 3000-instance mixed generator fails to refute, and at the same CPU cost per candidate the extra witnesses raise the net number of theorems whose submitted 8-draw translation is faithful under a fixed vetoed-plurality selector.
  - G-0052: E-0168 could not pass its power gate, only 2 of 12 development theorems had an eligible pair, and after hand correction of the grader direct comparison was right on both pairs, so no gain over it can be sized.
  - G-0053: On 64 unseen synthetic bipartite-graph theorems the rule gave 0 rescues and 0 regressions (one-sided 95% upper bound 0.046), and 174 of 175 survivors passed the witness test, leaving the rule almost nothing to choose between.
  - G-0054: It cannot run without a reviewer retry_ok, and whether wrong meanings decorrelate across wordings, the premise of the vote, is untested.
  - G-0055: On 111 theorems with 32 draws each the cross-fitted wrong-beats-faithful rate was 0.40 with a 95% interval of 0.28 to 0.55 under exact keys, straddling the 0.5 threshold, and the idea had used its two runs without a promote or kill verdict.
  - G-0060: In the audited E-0188 bound over 128 synthetic matching theorems x 2 wordings x 4 replicates, the repair-favouring gain was -1.17 points with a 95 percent upper end of +0.98, below the registered +7-point threshold, and under current labels the fresh draw was both cheaper (8,090 versus 8,239 tokens) and more accurate (34.5 versus 30.5 percent).
  - G-0061: C-0328 measured a paired gap of 0.000 between the samplers on 46 unfaithful translations, and the audited E-0187 showed that real-arithmetic search certifies no counterexample for any of the 27 errors the lattice missed, leaving at most 2 of 46 (4.3 points) for any sampler to gain, below the registered 10-point worthwhile gain.
  - G-0065: engine KILL verdict of E-0171: kill condition met: gain_vs_valid_ci_high veto_student = 0.06641 (< 0.1: met)
  - G-0068: killed at iter 490 by both voters: Two preregistered experiments are queued: agreement stopping against first-survivor and fixed-cap voting at matched tokens, and a CPU test of whether wrong-survivor dispersion predicts early wrong agreement. Results should be analyzed next.

## Model usage

- Running and auditing: Claude – | Codex –
- The iteration that designed it (shared with any other experiment it designed): Claude 1 calls · ≈$0.68 · 1.54M tok | Codex –

_Tokens and calls; ≈$ is an API-equivalent estimate, not a bill._

---
_Built by the engine from `prereg.md`, `results/metrics.json`, `results/figures.yaml`, `concept.mmd` and `audit.json`. Raw report: [exec_report.md](exec_report.md)._
