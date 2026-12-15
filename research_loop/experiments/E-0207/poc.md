# E-0207 — Grader-artifact audit of 25 proved-true wrong geometry translations (redesign of E-0194)

**prediction not checked** · not run yet

- Tests **C-0349** (hypothesis, now hypothesized): A sizeable share of the 25 true geometry translations that E-0187 labelled wrong are faithful to the source under the source-licensed point mapping, because the structural grader rejects equivalent restatements such as split conjunctions or symmetric predicates, so the lattice veto's blind spot is partly a grading artifact.

## 1. What the idea changes

```mermaid
flowchart LR
  U[25 proved-true wrong translations] --> M["positional point mapping (changed)"]
  M --> Q1[hypotheses both ways]
  M --> Q3["conclusions unconditional (changed)"]
  Q1 --> C{certified?}
  Q3 --> C
  C -->|all unsat| EQ[equivalent: artifact]
  C -->|witness| SEP[separated: real error]
  C -->|timeout| UN[unresolved]
```

## 2. Prediction vs result

- **no data** [win] — n_equivalent_of_25 (audit) = –, predicted < 4.5 · At least 5 of the 25 are certified equivalent to the reference, so grader artifacts explain a sizeable share.
- **no data** [win] — n_fixture_pass_of_4 (audit) = –, predicted < 3.5 · All four known-answer fixtures give the planted status; otherwise the run is infeasible.
- **no data** [kill] — n_equivalent_plus_unresolved_of_25 (audit) = –, predicted < 4.5 · Fewer than 5 cases are equivalent or unresolved, so artifacts cannot account for 5 cases.
## 3. Figures from the run

_None listed in `results/figures.yaml`._

## Ruled out on the way

- C-0348 (killed): For Euclidean geometry translations that survive the countermodel veto, rejecting a survivor whose premises are satisfiable but provably exclude every configuration that satisfies an explicit guard extracted from the source statement (for example two named points being distinct) catches wrong-but-true translations that the ordinary inconsistency screen misses, without rejecting faithful references.
  - G-0062: engine KILL verdict of E-0195: kill condition met: n_fires_plus_unresolved_of_25 guard_veto = 1 (< 2.5: met)
  - G-0066: killed at iter 472 by both voters: The source-guard veto is confirmed dead (1 catch in 25, no change in replay); redesign the failed grader audit E-0194 that tests whether some 'wrong' geometry labels are grading artifacts (C-0349), CPU only.

## Model usage

- Running and auditing: Claude – | Codex –
- The iteration that designed it (shared with any other experiment it designed): Claude 1 calls · ≈$0.43 · 551.6k tok | Codex –

_Tokens and calls; ≈$ is an API-equivalent estimate, not a bill._

---
_Built by the engine from `prereg.md`, `results/metrics.json`, `results/figures.yaml`, `concept.mmd` and `audit.json`. Raw report: [exec_report.md](exec_report.md)._
