# E-0195 — Source-guard veto screen with replay preflight, geometry

**KILL (engine)** · audit ✓ passed · 0 GPU-h (measured)

- Tests **C-0348** (solution, now killed): For Euclidean geometry translations that survive the countermodel veto, rejecting a survivor whose premises are satisfiable but provably exclude every configuration that satisfies an explicit guard extracted from the source statement (for example two named points being distinct) catches wrong-but-true translations that the ordinary inconsistency screen misses, without rejecting faithful references.

## 1. What the idea changes

_No concept diagram (the S1/S6 synthesis writes one in a `concept` block)._

## 2. Prediction vs result

- **not met** [win] — n_incremental_fires_of_25 (guard_veto) = 1, predicted > 4.5 · At least 5 fires on cases that ordinary vacuity misses means the guard adds reach.

![n_incremental_fires_of_25](figures/prediction-1.svg)

- **met** [win] — n_false_vetoes_of_40_refs (guard_veto) = 0, predicted < 1.5 · At most 1 of 40 references vetoed means faithful statements are spared.

![n_false_vetoes_of_40_refs](figures/prediction-2.svg)

- **met** [win] — n_fixture_pass_of_3 (guard_veto) = 3, predicted > 2.5 · Planted collinear-premise case fires, consistent control does not, entailed guard is dropped; otherwise the screen is infeasible, not informative.

![n_fixture_pass_of_3](figures/prediction-3.svg)

- **met** [kill] — n_fires_plus_unresolved_of_25 (guard_veto) = 1, predicted < 2.5 · Even if every unresolved case fired, fewer than 3 means no usable reach.

![n_fires_plus_unresolved_of_25](figures/prediction-4.svg)

- **not met** [kill] — n_false_vetoes_of_40_refs (guard_veto) = 0, predicted > 2.5 · Three or more vetoed references make the veto cost more faithful statements than it can help.

![n_false_vetoes_of_40_refs](figures/prediction-5.svg)

## 3. Figures from the run

### What each answer-time screen catches (left) and wrongly vetoes (middle, right)

![What each answer-time screen catches (left) and wrongly vetoes (middle, right)](results/figures/screens.png)

z3 5.5.0 real arithmetic, two solver routes, 120 s per query (one 240 s retry on unknown). Countermodel veto = E-0178 integer-lattice witness; vacuity screens = E-0187 contradictory hypotheses or conclusion true without hypotheses; source-guard veto = premises satisfiable (certified model) but unsatisfiable together with the non-degeneracy guards extracted from the English source (both routes). One deterministic run, no seeds. Left panel: the 25 lattice-missed wrong translations that E-0187 proved true. **How to read:** Left: the guard veto catches 1 of 25 (G40-96d88c8479, which writes B between A and D where the source puts D strictly between A and B); vacuity screens catch 6; together 7. Middle and right: no screen vetoes any of the 40 references or 53 faithful candidates. The registered win needed at least 5 guard catches outside the 6 vacuity cases.

## Model usage

- Running and auditing: Claude 1 calls · ≈$0.00 · 0 tok | Codex 1 calls (6.2-sol 1) · 54.2k fresh of 351.0k tok
- The iteration that designed it (shared with any other experiment it designed): Claude 1 calls · ≈$0.67 · 931.2k tok | Codex –

_Tokens and calls; ≈$ is an API-equivalent estimate, not a bill._

---
_Built by the engine from `prereg.md`, `results/metrics.json`, `results/figures.yaml`, `concept.mmd` and `audit.json`. Raw report: [exec_report.md](exec_report.md)._
