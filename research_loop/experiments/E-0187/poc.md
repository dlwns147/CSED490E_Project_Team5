# E-0187 — Can any sampler catch the 27 geometry errors that lattice search misses? (real-arithmetic prover test)

**PROMOTE (engine)** · audit ✓ passed · 0 GPU-h (measured)

- Tests **C-0329** (hypothesis, now supported): The 27 unfaithful geometry translations that integer-lattice countermodel search misses are mostly true theorems that differ from the reference, so a symbolic prover proves them and no real-valued search finds a witness, which caps the veto's recall in this fragment near 41 percent for any sampler.

## 1. What the idea changes

```mermaid
flowchart LR
  S[27 lattice-missed unfaithful translations] --> P["real-arithmetic prover (changed)"]
  P -->|unsat| T[proved true, some vacuous]
  P -->|sat| W[certified real witness]
  P -->|timeout| U[unknown]
  T --> R[recall ceiling about 50 percent]
  W --> K[lattice was the limit]
```

## 2. Prediction vs result

- **met** [win] — n_proved_true (real_prover) = 25, predicted > 22.5 · At least 23 of the 27 lattice-missed errors are provably true (the claim's derived threshold), capping recall at about 50 percent.

![n_proved_true](figures/prediction-1.svg)

- **met** [win] — n_refs_proved (real_prover) = 40, predicted > 33.5 · The prover is calibrated: it proves at least 34 of the 40 true references, so unproved items are not just prover weakness.

![n_refs_proved](figures/prediction-2.svg)

- **met** [win] — n_soundness_violations (real_prover) = 0, predicted < 0.5 · The encoding agrees with E-0178's exact evaluator: no proof of a statement that has a lattice witness and no witness against a faithful translation.

![n_soundness_violations](figures/prediction-3.svg)

- **met** — n_real_witness (real_prover) = 0, predicted < 0.5 · Shown only: the claim says real-valued search certifies none (not a win row, since 1 to 2 witnesses would not change the action).

![n_real_witness](figures/prediction-4.svg)

- **not met** [kill] — n_real_witness (real_prover) = 0, predicted > 4.5 · At least 5 of 27 (10.9 points of 46) have a certified real counterexample, so the lattice, not the veto, was the limit.

![n_real_witness](figures/prediction-5.svg)

## 3. Figures from the run

### Real-arithmetic solver outcome for every statement group

![Real-arithmetic solver outcome for every statement group](results/figures/status_by_group.png)

z3 5.5.0, two routes (default solver seed 1 and tseitin-cnf + nlsat seed 2, different coordinate frames), 120 s per query; proved = both routes find hypotheses + negated goal unsatisfiable; witness = both routes find a model and it is certified exactly. One deterministic run, no seeds. **How to read:** Top bar: of the 27 wrong translations the integer-lattice search missed, 25 are proved true over the reals (4 of them have contradictory hypotheses), 0 have a certified real witness (counterexample) and 2 stay undecided (timeouts), so a real counterexample is not ruled out for those 2. The control bars: every lattice-detected error and planted fixture gets a certified witness, every reference is proved, and the faithful translations get 0 certified witnesses with 4 undecided. Because the 2 undecided targets could still be catchable, the recall ceiling for any countermodel search is the reported upper bound (19 + 0 + 2)/46 = 45.7%, not the 41.3% lattice baseline.

### The 27 lattice-missed translations by kind of error

![The 27 lattice-missed translations by kind of error](results/figures/target_by_subtype.png)

Kinds assigned by code: copy of the in-prompt example; goal differs from the reference goal (symmetry-normalised); otherwise hypotheses differ. Same solver settings as the first figure. **How to read:** Every kind is almost entirely proved true; the two undecided items are one example copy and one changed-goal item.

## Ruled out on the way

- C-0305 (parked): When two countermodel-surviving formal translations of an English theorem disagree on whether the premises or the conclusion hold for a concrete small bipartite graph, asking the translating model that one question from the English source alone, and switching only if the answer supports the challenger, submits more faithful Lean-verified statements than a direct source-to-candidates comparison with the same token allowance.
- C-0306 (parked): Among translations of an English theorem not refuted by small bipartite-graph countermodels, preferring the first whose every premise has a deletion countermodel (falling back to the first survivor) submits more faithful Lean-verified statements than taking the first survivor, on identical samples and model tokens.
- C-0314 (killed): On bipartite-graph matching lemmas with theorem structures held out from training, fine-tuning Qwen3-4B on its own translations that survive a small-graph countermodel search gives a higher one-shot rate of faithful, Lean-proved statements than identically budgeted fine-tuning on its structurally valid translations, and lies above the accuracy-tokens frontier of untrained one-shot and first-survivor sampling.
- C-0315 (refuted): When Qwen3-4B's translation of a matching lemma is first disproved by a small graph, one repair turn that shows the model that graph yields more faithful, Lean-proved submissions than a fresh draw under the same total token cap; this uses an answer-time countermodel search and is a with-check secondary method.
- C-0321 (killed): On candidate Lean translations of plane-geometry theorems in one typed fragment, a sampler that reserves part of a fixed draw budget for admissible boundary configurations (permitted collinearity, point-order changes) finds certified counterexamples to unfaithful translations in more cases than ordinary constructive sampling under the same exact evaluator and the same processor-time budget.
- C-0322 (parked): For Qwen3-4B translating synthetic bipartite-graph theorems under a free countermodel veto, a first-survivor policy that uses non-thinking draws with a retry cap locked on development theorems reaches the faithful, Lean-proved accuracy of the best thinking-mode retry mixture within 6 percentage points at no more than half its total tokens on held-out theorems.
  - G-0052: E-0168 could not pass its power gate, only 2 of 12 development theorems had an eligible pair, and after hand correction of the grader direct comparison was right on both pairs, so no gain over it can be sized.
  - G-0053: On 64 unseen synthetic bipartite-graph theorems the rule gave 0 rescues and 0 regressions (one-sided 95% upper bound 0.046), and 174 of 175 survivors passed the witness test, leaving the rule almost nothing to choose between.
  - G-0060: In the audited E-0188 bound over 128 synthetic matching theorems x 2 wordings x 4 replicates, the repair-favouring gain was -1.17 points with a 95 percent upper end of +0.98, below the registered +7-point threshold, and under current labels the fresh draw was both cheaper (8,090 versus 8,239 tokens) and more accurate (34.5 versus 30.5 percent).
  - G-0061: C-0328 measured a paired gap of 0.000 between the samplers on 46 unfaithful translations, and the audited E-0187 showed that real-arithmetic search certifies no counterexample for any of the 27 errors the lattice missed, leaving at most 2 of 46 (4.3 points) for any sampler to gain, below the registered 10-point worthwhile gain.
  - G-0065: engine KILL verdict of E-0171: kill condition met: gain_vs_valid_ci_high veto_student = 0.06641 (< 0.1: met)
  - G-0068: killed at iter 490 by both voters: Two preregistered experiments are queued: agreement stopping against first-survivor and fixed-cap voting at matched tokens, and a CPU test of whether wrong-survivor dispersion predicts early wrong agreement. Results should be analyzed next.

## Model usage

- Running and auditing: Claude 2 calls · ≈$0.00 · 0 tok | Codex 2 calls (6.2-sol 2) · 76.6k fresh of 556.4k tok
- The iteration that designed it (shared with any other experiment it designed): Claude 1 calls · ≈$1.02 · 2.43M tok | Codex –

_Tokens and calls; ≈$ is an API-equivalent estimate, not a bill._

---
_Built by the engine from `prereg.md`, `results/metrics.json`, `results/figures.yaml`, `concept.mmd` and `audit.json`. Raw report: [exec_report.md](exec_report.md)._
