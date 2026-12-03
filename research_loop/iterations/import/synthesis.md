# Synthesis — import (iteration 0, 2026-12-02)

The project adopted this loop after about 20 collaboration cycles (host/collab). The 23 completed experiments since PHP-OR were imported verbatim as E-0001..E-0023. E-0024 (NUMHINT) is executing. Codex audited all of them, read-only.

**Audit outcome:** 17 pass. 6 blocking:
- E-0001: the OR row only.
- E-0005: the OR "upper bound" is not a bound; a repair count was misreported.
- E-0010: 1/11 families are statement-valid, not 2/11.
- E-0012: the registered refit bootstrap was not run.
- E-0019: error vectors were counted in agreement.
- E-0023: labels mixed standalone truth and contextual entailment.

**Corrections done** (docs/prereg/PREREG_DIFF.md, "Import audit of the record and corrections"):
- THEORY-ZIBB under the refit bootstrap: both ZIBB and BB cover the observed zero counts. "Zero mass refuted" is withdrawn.
- SPEC-AGG re-scored: agreement difference +14.5 [+1.8, +27.3].
- OR-REGRADE reconciled: 23/56 repairs are the artifact.
- CPS-ORACLE: 1/11.

**Pending:**
- E-0026 PHP-OR-R: OR baseline under a gold-independent reader, after E-0025 was stopped at pre-flight for gold dependence.
- E-0023 re-labelling of 70 obligations.
- E-0024 NUMHINT Lean checks.

**Where the project stands (claims.jsonl, graveyard.jsonl):**
- The positive findings are about evaluation validity:
  - the OR grader and gold labels;
  - MathConstruct checker/statement mismatches;
  - omitted definitions in fresh OEIS.
- No method has yet beaten its measured baseline under a registered rule.
- Inference-time levers that are closed: hints, menus, runtime, operators, CP-SAT, recombination, single-hole repair (graveyard G-0001..G-0010).
- Most promising open directions, from the gap maps host/collab/reviews/gap_g1..g3:
  1. Evaluation-dependent method gains, i.e. how grading and specification defects change rankings.
  2. Incremental correctness information in execution provenance beyond agreement.
  3. The truth and burden of failing proof obligations. Most are false and numerically refutable; whether giving the prover numeric facts (E-0024) helps is pending.
