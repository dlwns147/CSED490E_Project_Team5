# E-0194 — Grader-artifact audit of the 25 proved-true geometry "errors"

**prediction not met** · audit ✗ failed · 0 GPU-h (measured)

- Tests **C-0349** (hypothesis, now hypothesized): A sizeable share of the 25 true geometry translations that E-0187 labelled wrong are faithful to the source under the source-licensed point mapping, because the structural grader rejects equivalent restatements such as split conjunctions or symmetric predicates, so the lattice veto's blind spot is partly a grading artifact.

## 1. What the idea changes

_No concept diagram (the S1/S6 synthesis writes one in a `concept` block)._

## 2. Prediction vs result

- **not met** [win] — n_equivalent_of_25 (audit) = 2, predicted > 4.5 · At least 5 certified equivalents means grading artifacts are a material share of the blind spot.

![n_equivalent_of_25](figures/prediction-1.svg)

- **met** [win] — n_fixture_pass_of_2 (audit) = 2, predicted > 1.5 · Both planted fixtures (split-conjunction restatement equivalent; swapped point role separated) must come out right, or the pipeline is not valid.

![n_fixture_pass_of_2](figures/prediction-2.svg)

- **not met** [kill] — n_equivalent_plus_unresolved (audit) = 12, predicted < 4.5 · Even counting every unresolved case as equivalent, fewer than 5 means the grader-artifact account cannot reach the bar.

![n_equivalent_plus_unresolved](figures/prediction-3.svg)

## 3. Figures from the run

### How many of the 25 proved-true wrong translations are equivalent to their reference

![How many of the 25 proved-true wrong translations are equivalent to their reference](results/figures/audit_status.png)

z3 queries q1 (reference hypotheses without candidate hypotheses), q2 (the reverse), q3 (both hypotheses, conclusions differ); equivalent = all three unsatisfiable on both routes; separated = some query has a certified model. One deterministic run. The 2 planted fixtures (not shown) both came out as designed. **How to read:** 2 of 25 are equivalent (below the 5 needed for the win row); 13 are separated by a certified witness; 10 stay unresolved, 9 of them because the candidate uses different point names from the reference (no identity mapping), 1 because of a solver timeout. Equivalent plus unresolved = 12, so the kill row (at most 4) is not met either.

## Ruled out on the way

- C-0348 (killed): For Euclidean geometry translations that survive the countermodel veto, rejecting a survivor whose premises are satisfiable but provably exclude every configuration that satisfies an explicit guard extracted from the source statement (for example two named points being distinct) catches wrong-but-true translations that the ordinary inconsistency screen misses, without rejecting faithful references.
  - G-0062: engine KILL verdict of E-0195: kill condition met: n_fires_plus_unresolved_of_25 guard_veto = 1 (< 2.5: met)
  - G-0066: killed at iter 472 by both voters: The source-guard veto is confirmed dead (1 catch in 25, no change in replay); redesign the failed grader audit E-0194 that tests whether some 'wrong' geometry labels are grading artifacts (C-0349), CPU only.

## Model usage

- Running and auditing: Claude 2 calls · ≈$0.10 · 66.1k tok | Codex 2 calls (6.2-sol 2) · 91.1k fresh of 721.3k tok
- The iteration that designed it (shared with any other experiment it designed): Claude 1 calls · ≈$0.67 · 931.2k tok | Codex –

_Tokens and calls; ≈$ is an API-equivalent estimate, not a bill._

---
_Built by the engine from `prereg.md`, `results/metrics.json`, `results/figures.yaml`, `concept.mmd` and `audit.json`. Raw report: [exec_report.md](exec_report.md)._
