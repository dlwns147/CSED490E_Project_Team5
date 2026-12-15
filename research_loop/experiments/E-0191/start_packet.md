# Start packet — E-0191 (engine-written; read this first)

Open a file only for what you need next (grep, or Read with offset / limit at the lines below); do not read whole logs (tail / grep them).

## Prereg, operative lines

- Type: discriminative
- Target claims: C-0345
- Code change: new
- Depends on: none
- Actions: win → size one fresh live confirmation; kill → drop this phase rule.
- Retry because: none.
- Rival mechanism: Final-channel entry predicts completion but supplies no extra valid proofs per token over equal-cost random extension or the uninterrupted frontier.
- Threshold basis: Positive paired advantage against both rivals is required to justify adding phase-dependent control. Use the development estimate of plausible gain and paired noise to determine whether the held-out comparison can resolve it.
- Size: 140 development and 140 held-out problems, one archived first draw each. Before opening held-out outcomes, estimate each contrast’s paired spread by a problem bootstrap; report MDE ≈ 2.80·s_D/√140. Stop at feasibility or a justified upper bound if the plausible gain is smaller.
- Inputs: E-0163/results/raw_merged, E-0163/results/manifest.json, E-0163/results/per_unit.jsonl, E-0163/results/summary.json, E-0163/results/dry_replay.json, E-0163/code/e0163.py, E-0163/code/analyze.py
- Start from: none.
- One-item command: none.
- Expected fields: Problem and split, phase at cutoff, first complete submission position, finish reason, replay eligibility, grader state, arm tokens and validity bounds.
```predictions
- claim: C-0345
  role: win
  metric: worst_rival_valid_gain_lcb_pp
  group: writeout
  direction: above
  threshold: 0
  why: "Both equal-cost validity contrasts clear zero."
  p: 0.15
- claim: C-0345
  role: kill
  metric: worst_rival_valid_gain_ucb_pp
  group: writeout
  direction: below
  threshold: 0
  why: "At least one rival excludes a positive gain."
  p: 0.25
```
