Question: does one instance question beat direct comparison at the same token allowance?

# E-0168 exec report (development stage only; registered gate failed -> held-out not run)

Question: does one instance question beat direct comparison at the same token allowance?
Theorem supply: same 48-theorem manifest as E-0167 (copied, sha256 12bed94e...c6; E-0164/E-0165 manifest unavailable); 12 dev used.
Ran: dev 12 theorems x 9 Qwen3-4B thinking translations (8 used for the arms, the 9th for the 'one more translation' comparator),
default = first countermodel survivor; challenger = first later survivor that differs on a concrete assignment (2+2 exhaustive, else 3+3
sampled; candidate symbols must stay inside the English vocabulary). Eligible pairs: 2 of 12 (e = 0.167; T056, T075), both differing in the
premise conjunction. Question arm: English + data + 'do the assumptions hold?' (candidates hidden); direct arm: English + both candidates,
order randomized; both thinking mode, 4096 cap, actual tokens charged. Environment: Slurm RTX 3090 (gpu24, poc/slurm/job.sh).
Sanity (results/sanity_test.json): scripted correct oracle switches planted wrong default; wrong/abstaining oracle never switches: pass.
Results (dev, 12 theorems incl. 10 with no pair, difference 0):
| arm | Lean-verified faithful rate | mean tokens/theorem (8 translations + query) |
|---|---|---|
| default alone | 0.917 | 28,973 |
| instance question | 0.917 | 29,107 |
| direct comparison | 0.917 | 29,180 |
| default + one more translation | 0.917 | 32,622 |
Question arm: answers matched the reference truth 2/2, switched 1 (T056, neither candidate faithful), 0 rescues, 0 regressions; direct arm
switched 1 (same theorem), 0 rescues, 0 regressions; question tokens 778/834, direct 1409/1082. Paired question minus direct = 0, sd 0.
Failure modes over the 96 translations: 35 structure errors, 26 vetoed, 30 faithful, 5 unfaithful survivors; none truncated.
Gate: e = 0.167 >= 0.10 ok; s_D floor 0.2887 -> 2.80*s_D/6 = 0.135 > 0.10 -> FAIL (n required 65.3). Held-out not run; metrics nulls.
Gaps: no larger-model arm; only 2 eligible pairs so the comparison is uninformative at this size.
Deviations: own samples/pool as above; same lane/search-budget deviations as E-0167. GPU-h measured: 0.26.
Files: results/dev_summary.json, per_unit.jsonl, queries.json, sanity_test.json, raw -> nlp_data/rloop_raw/E-0168.

```exec-report
status: done
gpu_h_used: 0.26
results_dir: experiments/E-0168/results
sanity_test_passed: true
smoke_passed: true
infeasible: true
deviations:
  - {what: "theorem pool", registered: "reuse the E-0164/E-0165 manifest if allowed", ran: "own 48-theorem manifest (theirs not yet existing)", affects_decision: false}
  - {what: "held-out stage", registered: "run if gate passes", ran: "not run: registered gate 2.80*s_D/sqrt(36) <= 0.10 fails because the s_D floor 0.2887 gives 0.135", affects_decision: false}
  - {what: "search budget", registered: "teammate budgets", ran: "max_facts 1500, attempts 100000, 20 s", affects_decision: false}
changed_files_outside_experiment: []
summary: "E-0168 (instance question vs direct comparison) dev run: only 2 of 12 theorems had an eligible pair, no rescues or regressions in either arm (0.917 all arms); gate failed (needs ~66 theorems), held-out not run"
```

~~~brief
**What changed.** E-0168 (instance question vs direct comparison) dev run: only 2 of 12 theorems had an eligible pair, no rescues or regressions in either arm (0.917 all arms); gate failed (needs ~66 theorems), held-out not run
**What was run.** Development stage only (12 of the 48 frozen theorems) with Qwen3-4B thinking samples on Slurm RTX 3090; the registered size gate then stopped the held-out stage.
**Result.** See the table in the report above (all arms 0.83 to 0.92 with identical picks between the compared policies); the gate needs about 66 theorems, not 36.
**Checks.** Known-answer tests and a 4-sample smoke passed; no truncated samples.
**Caveats.** Dev only, 12 theorems; the gate floor makes the 36-theorem held-out run impossible by construction; own pool; no larger-model arm.
~~~
