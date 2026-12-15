# E-0186 exec report - premise-first versus reseeded counterexample search

**Outcome.** CPU only, 0 GPU-h. The room kill row is met: the reseeded generator at 5 CPU s per candidate already gains 9.1 of the 10.2-theorem optimistic bound, leaving 1.08 theorems (< 3). The rate rows are imprecise: on the 48 low-p_A candidates (15 clusters) the mean paired log2 rate ratio (premise-first over generator) is 1.18 [0.44, 2.04] (median ratio 1.91x), straddling the 1.0 margin; the mechanism slope is 0.28 [0.01, 0.55] (predicted about -1 by the claim, 0 by the rival). Per the decision table the room kill row decides: C-0327 killed (scoped to this panel and the 3x3 universe).

## What was run
- Code (code/): rate_run.py (new driver: one `process_time` wrapper per run covering generation, setup/ordering, search and validation; 5 s cap; a witness completed after the cap is not accepted), indep_eval.py (set-based evaluator written separately), gates.py, stageA.py, rates.py, theorem_level.py, finalize186.py. Reused with citation from E-0184 (copied unchanged): witness_search.py (rebuild, exact_search, order_symbols), stage1.py (frozen subsets), fp/ (E-0177 dsl/process/selectlib). E-0177 and E-0184 results read only; the exact search stayed pure Python (z3 is not installed and the prereg does not allow changing it). Arm definitions are the registered ones: primary arm premise-first, baseline reseeded generator (streamed 1000-instance chunks), exact solver as secondary.
- Gates (results/gates.json, all passed before arm results were read): independent evaluator vs dsl.eval_stmt, 560,000 random evaluations, 0 disagreements; fixtures F1, F2, F4 parsed and F3 did not (its goal equals a premise, so the guard rejects it); replaced by goal |M|+|E| >= |E|+|E| and logged before any arm data; all four match exhaustive independent enumeration and the exact search; generator first-witness frequency over 200 fresh seeds matches 1-(1-q)^3002 for F4 (q = 0.0051) and F2 (q = 0.544) (both 1.0, a weak test because both are near 1); the 12 fit references are not refutable.
- Stage A: 280 distinct candidates rebuilt with 0 replay mismatches; exact search at 60 s: 160 refutable, 108 not refutable, 12 unresolved; identical verdicts to E-0184's cached ones (0 differences); every witness validated by dsl.eval_stmt and the independent evaluator.
- Grade audit (registered disposition): one validated witness against a faithful-graded class (E67-T053|46da9f7b74f79b9a). Hand read: `matching(Mat,Mat)` replaces `matching(Gr,Mat)`; with Gr empty and Mat = Sub = one edge the premises hold and the goal fails; not equivalent to the reference. Regraded unfaithful and logged (results/regrade.json) before any selection was scored.
- Rates: 160 exact-refutable units, 48 with p_A < 0.03, 29 distinct cluster labels among all units. Pilot s_D from the first 12 low units = 2.29, planning MDE 0.93 > 0.7, so seeds went from 20 to 60. Equal CPU: both randomized arms ran under the identical timer and 5 s cap; total CPU exposure (found time or cap) generator 2859 s, premise-first 2711 s; 0 invalid witnesses.
- Theorem level: repaired optimistic bound with faithful ties, no faithful-graded candidate removed: [10, 9, 10, 8, 14] per subset, mean 10.2 of 111 (losses 0); brute force over removal subsets on 555 theorem-subsets (at most 12 removable classes) agrees in all but 0. Base faithful selection rate 0.436, optimistic 0.528. Mapping with 400 Monte Carlo draws per budget (budgets 0.05 / 0.5 / 5 s): expected theorems gained generator 1.95 / 6.55 / 9.12, premise-first 4.50 / 6.84 / 8.56, exact solver 1.60 / 2.60 / 8.20; concrete submitted keys for the first Monte Carlo draw are in results/theorem_level.json.

## Registered rows
| row | value | status |
|---|---|---|
| win: log2 ratio lower95 (low p_A) above 1 | 0.439 | not met |
| win: room above generator at 5 s above 3 | 1.08 | not met |
| kill: log2 ratio upper95 below 1 | 2.042 | not met |
| kill: room above generator at 5 s below 3 | 1.08 | met |
| kill: optimistic bound below 3 | 10.2 | not met |
| mechanism: slope below -0.5 (not used for the verdict) | 0.28 | not met |
Recovery fraction at 0.05 / 0.5 / 5 s (all units; low-p_A units): generator 0.61 / 0.88 / 0.98 (0.45 / 0.69 / 0.94); premise-first 0.73 / 0.90 / 0.97 (0.45 / 0.76 / 0.91); exact solver (single run) 0.49 / 0.69 / 0.96. The missed-candidate stratum (E-0184) is not separated here and would be biased toward the non-generator arms. 12 candidates are unresolved at the 60 s cap.

## Gaps
No claim of a population effect: 111-theorem quantities are derived from candidate recovery rates for this finite panel. Hand adjudication was limited to the one regraded witness; submitted-key conflicts within classes were not found (mixed classes 0 in the E-0177 audit).

```exec-report
status: done
gpu_h_used: 0.0
results_dir: experiments/E-0186/results
sanity_test_passed: true
smoke_passed: true
infeasible: false
deviations:
  - {what: "F3 fixture rejected by the guard (goal equals a premise) and replaced by the nearest expressible fixture before any arm data was read", registered: "swap logged", ran: "F3 with goal |M|+|E| >= |E|+|E|", affects_decision: false}
  - {what: "metrics log2_rate_ratio_lower95_lowpA, log2_rate_ratio_upper95_lowpA, room_above_gen_5s_theorems, optimistic_gain_bound_theorems and log2_rate_ratio_slope_vs_log2_pA are single derived numbers (one bootstrap bound or a theorem-level mean over 5 subsets), so they have fewer per-unit rows than the Size of 20 seeds; the 160 candidate-level log2 ratios are in per_unit.jsonl", registered: "one value per derived quantity", ran: "same", affects_decision: false}
  - {what: "Seeds raised from 20 to 60 by the registered pilot rule (planning MDE above 0.7)", registered: "pilot rule", ran: "60 seeds", affects_decision: false}
  - {what: "Exact-solver recovery at the three budgets uses the single stage-A 60 s run time to first witness, not separate capped runs", registered: "solver run once per candidate", ran: "one run", affects_decision: false}
changed_files_outside_experiment: []
summary: "Room above generator at 5 s = 1.08 < 3 (kill row met); low-p_A log2 ratio 1.18 [0.44, 2.04] straddles 1; slope 0.28; bound 10.2."
```
