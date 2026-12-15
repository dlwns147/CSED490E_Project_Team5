# Preregistration — Grader-artifact audit of 25 proved-true wrong geometry translations (redesign of E-0194)

**In plain words:** For each of the 25 translations that E-0187 proved true but labelled wrong, z3 checks whether it says the same thing as its reference. Hypotheses are compared both ways. Conclusions are compared with no hypotheses assumed. CPU only.

- Type: discriminative
- Target claims: C-0349
- Code change: small
- Depends on: none
- Actions: win → re-grade every geometry rate built on E-0187's wrong labels and report artifact share; kill → close C-0349, tag the 18 non-vacuous cases by error type, return to Part P formal.
- Retry because: E-0194 was infeasible. Nine cases copied prompt-example names and got no mapping, and its conclusion query ran under the hypotheses, so it could not separate two true conclusions. Both are repaired below.
- Rival mechanism: The cases are real meaning errors (wrong lengths, angles or point roles). That predicts a certified witness on the unconditional conclusion query for at least 21 of 25 cases. The artifact claim predicts at least 5 cases with all queries unsat on both routes.
- Threshold basis: The panel is a deterministic census, so there is no sampling noise. Five of 25 (20%) is the smallest share that would force a re-grade of E-0187's labels. Kill is below 5 certified-or-unresolved, so a solver timeout alone cannot kill.
- Size: 25 fixed case IDs (final E-0187 per_candidate.jsonl, status proved) and 4 fixtures. Solver seeds are fixed, so there is no seed noise. Units per arm: 25
- Inputs: `E-0187/results/per_candidate.jsonl`, `E-0194/results/units.jsonl`, `E-0178/inputs/manifest.json`, `E-0178/inputs/audit.json`, `E-0187/code/prove_real.py`, `E-0178/code/geo_fragment.py`, `E-0194/code/audit_equiv.py`, `~/venvs/z3`
- Start from: `E-0194/code/audit_equiv.py`. Change the conclusion query to run without hypotheses and add the positional mapping and the fixtures.
- One-item command: `python -m rloop --root $PWD job --exp E-0204b --smoke --profile cpu --name audit_smoke -- ~/venvs/z3/bin/python experiments/E-0194/code/audit_equiv.py --units experiments/E-0194/results/units.jsonl --only G01-2e4a5b561e,FXE1,FXS1`
- Expected fields: `unit_id`, `mapping` (identity | positional), `q1`, `q2`, `q3u` (unconditional), `q3h` (under hypotheses), `route_A`, `route_B`, `status` (equivalent | separated | unresolved | modulo_hyp_only), `solver_s`

**Frozen rules.** Domain D means all named points are pairwise distinct and every predicate is well defined. Mapping is identity when the name sets match, otherwise positional (candidate declared order to reference declared order); no hand adjudication. Queries: q1 = D ∧ H_ref ∧ ¬H_cand; q2 = D ∧ H_cand ∧ ¬H_ref; q3u = D ∧ (Q_ref xor Q_cand) with no hypotheses. Routes A and B as in E-0187; 120 s per query, one retry at 240 s on unknown. Equivalent only if q1, q2 and q3u are unsat on both routes. Separated needs a certified witness (exact evaluation). Equivalent under q1, q2 and q3h but not q3u is `modulo_hyp_only` (reported, not counted for the win). Sensitivity: unresolved-mapping cases are re-run over all name permutations with a numeric prune, reported separately.

**Fixtures (4):** FXE1 split conjunction, equivalent. FXS1 swapped point role, separated. FXM1 renamed points under the positional mapping, equivalent. FXH1 conclusions equal only given the hypotheses, must give `modulo_hyp_only`.

**Primary diagnostic:** n_equivalent_of_25, with the per-case status table and solver seconds. Budget about 1 CPU-hour, 0 GPU-hours.

| Outcome | Interpretation | Claim change | Next |
|---|---|---|---|
| ≥5 equivalent and fixtures 4/4 | Artifacts explain a sizeable share | C-0349 toward supported (needs reviewer) | Re-grade E-0187 labels |
| equivalent + unresolved < 5 | Labels mostly real errors | C-0349 killed | Error-type tagging |
| otherwise | Imprecise, not a kill | C-0349 stays open | Fix mapping or solver limits once |
| fixtures < 4/4 | Infeasible | none | Repair code |

```predictions
- claim: C-0349
  role: win
  metric: n_equivalent_of_25
  group: audit
  direction: above
  threshold: 4.5
  why: "At least 5 of the 25 are certified equivalent to the reference, so grader artifacts explain a sizeable share."
  p: 0.12
- claim: C-0349
  role: win
  metric: n_fixture_pass_of_4
  group: audit
  direction: above
  threshold: 3.5
  why: "All four known-answer fixtures give the planted status; otherwise the run is infeasible."
  p: 0.85
- claim: C-0349
  role: kill
  metric: n_equivalent_plus_unresolved_of_25
  group: audit
  direction: below
  threshold: 4.5
  why: "Fewer than 5 cases are equivalent or unresolved, so artifacts cannot account for 5 cases."
  p: 0.55
```
