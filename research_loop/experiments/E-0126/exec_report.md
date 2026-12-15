# E-0126 execution report — PGRADE: infeasible as written (known-answer test 1 fails)

**Summary.** The CPU preparation ran and drew a balanced sample of 450 labelled OPC proofs (225 valid / 225 invalid, from 109 problems, with no overlap with the manifest, sanity set or held-out pool). The sampler test and the feasibility-stop test pass. **Known-answer test 1 (planted-slope recovery) fails the preregistered criterion.**

| Planted slope | Share of estimates within ±0.2 | Required | Mean estimate | SD |
|---|---|---|---|---|
| 0 | 0.830 | ≥ 0.85 | 0.002 | 0.149 |
| +0.5 | 0.807 | ≥ 0.85 | +0.476 | 0.153 |
| −0.5 | 0.787 | ≥ 0.85 | −0.473 | 0.157 |

The estimator is unbiased, but its SD (about 0.15 at this sample size) makes the ±0.2 / 0.85 criterion unreachable. The prereg says a known-answer failure makes the run **infeasible as designed (not falsified)**. The GPU judging job was therefore cancelled after 22 s of running, so essentially no GPU time was used, and no judge results exist.

## The exact change that would make it runnable (for the owner)
Choose one:
- **Bigger sample.** About 1.4× more invalid proofs: n with SD ≤ 0.12, so that P(|error| ≤ 0.2) ≥ 0.85 at a normal SD. The available pool limits this; only 225 invalid proofs fit the 450 cap.
- **Criterion matched to the decision.** Relax it to the precision the decision needs, for example detect a slope of 0.5 with a one-sided test.

## Deviations
- The executor agent submitted the GPU job despite the failed test. The main session cancelled it while it was running (22 s, image load and start-up only).
- `sel_items.json` has no `uncertain` field; it carries 0/1 labels only.
