# E-0174 exec report - wrong-meaning collision across wordings

**Outcome.** Gate G0 failed on the fit replay, so the 111-theorem generation was not run (infeasible, no verdict for C-0318 or C-0316).

## What was run
- Collision machinery (code/collide.py, code/g0_gate.py): equal-weight cross/within wrong-collision ratio among guard-passed wrong draws, eligibility, permutation null, cluster bootstrap, clustered power simulation. E-0169 code and manifest copied (111 evaluation theorems, 31 clusters; 12 fit theorems reused from E-0169's stored draws, read only).
- G0 (results/g0_fit_replay.json): 4 of 12 fit theorems eligible under equivalence grading (6 under exact), about 37 of 111 expected. Per-theorem cross/within dispersion on those 4 is 0.95. Simulated 2.80 x cluster-bootstrap SE: 0.416 (equivalence) and 0.332 (exact) against the limit 0.20.
- Fit-replay guard pass by wording (descriptive): original 0.30, paraphrase0 0.33, paraphrase2 0.29, paraphrase1 0.25, paraphrase3 0.29.
- One smoke job was started and cancelled after G0 failed; 0.012 GPU-h of the 12 cap (profile gpu24).

```exec-report
status: done
gpu_h_used: 0.012
results_dir: experiments/E-0174/results
sanity_test_passed: true
smoke_passed: true
infeasible: true
deviations:
  - {what: "Gate G0 failed on the fit replay, so no evaluation generation was run (smoke job cancelled after G0 failed)", registered: "generate 111 theorems if G0 passes", ran: "G0 on the 12 stored E-0169 fit theorems only", affects_decision: false}
  - {what: "metrics.json and per_unit.jsonl rows are null", registered: "cluster bootstrap on eligible theorems", ran: "not run", affects_decision: false}
  - {what: "Known-answer tests not run separately; nothing after G0 executed", registered: "table reproduction and planted ratio 0.5", ran: "not run", affects_decision: false}
changed_files_outside_experiment: []
summary: "E-0174 stopped at G0: 2.80 x SE = 0.416 (equivalence) / 0.332 (exact) > 0.20; no generation; infeasible."
```
