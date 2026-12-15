# Start packet — E-0194 (engine-written; read this first)

Open a file only for what you need next (grep, or Read with offset / limit at the lines below); do not read whole logs (tail / grep them).

## Prereg, operative lines

- Type: discriminative
- Target claims: C-0349
- Code change: new
- Depends on: none
- Actions: win → regrade the E-0187 wrong labels and C-0329's counts before crediting any method, and tell the T18/T20 threads; kill → the 25 stand as genuine errors, keep the labels, run the guard veto on them.
- Retry because: none (the earlier draft of this audit was never queued)
- Rival mechanism: All cases are genuine drifts, so a certified witness separates candidate from reference on the shared domain (at most 4 equivalent). The artifact account predicts at least 5 equivalent on the same cases.
- Threshold basis: n = 25 fixed cases, so the comparison is a count. A rate of 0.2 has SE ≈ 0.08 and MDE ≈ 2.80·0.08 ≈ 0.22, about 5 to 6 cases. Regrading labels is only worth the work at 5 or more, because a smaller share would not change any rate in the thread.
- Size: 25 selected cases, 17 theorem clusters, no population claim. Solver noise is the unresolved count (E-0187 left 2 of 27 undecided). Units per arm: 25
- Inputs: `E-0187/results/per_candidate.jsonl`, `E-0187/results/units.jsonl`, `E-0187/code/prove_real.py`, `E-0187/code/geo_fragment.py`, `E-0178/inputs/manifest.json`, `E-0178/inputs/audit.json`
- Start from: `E-0187/code/prove_real.py` (reuse encode, two routes, certify_model); add three directional queries.
- One-item command: none (new code; the smoke step runs G01-2e4a5b561e and the 2 fixtures)
- Expected fields: `unit_id`, `theorem_id`, `mapping` (identity or unresolved_mapping), `q1_ref_not_cand`, `q2_cand_not_ref`, `q3_conclusion_xor`, `status` (equivalent | separated | unresolved)
```predictions
- claim: C-0349
  role: win
  metric: n_equivalent_of_25
  group: audit
  direction: above
  threshold: 4.5
  why: "At least 5 certified equivalents means grading artifacts are a material share of the blind spot."
  p: 0.1
- claim: C-0349
  role: win
  metric: n_fixture_pass_of_2
  group: audit
  direction: above
  threshold: 1.5
  why: "Both planted fixtures (split-conjunction restatement equivalent; swapped point role separated) must come out right, or the pipeline is not valid."
  p: 0.85
- claim: C-0349
  role: kill
  metric: n_equivalent_plus_unresolved
  group: audit
  direction: below
  threshold: 4.5
  why: "Even counting every unresolved case as equivalent, fewer than 5 means the grader-artifact account cannot reach the bar."
  p: 0.55
```
