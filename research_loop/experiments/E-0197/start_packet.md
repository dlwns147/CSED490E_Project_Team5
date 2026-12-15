# Start packet — E-0197 (engine-written; read this first)

Open a file only for what you need next (grep, or Read with offset / limit at the lines below); do not read whole logs (tail / grep them).

## Prereg, operative lines

- Type: discriminative
- Target claims: C-0357
- Code change: new
- Depends on: none
- Retry because: The rejected C-0352 design required precision at a 0.4-point band edge. This pilot fixes the loss and sizes for a 1.4-point contrast.
- Actions: win → advance SGD to independent frontier confirmation only if the pilot beats the measured frontier; kill → drop the low-forecast rule for screening SGD in this setting.
- Rival mechanism: Equal forward divergence buys equal reward, so \(B=D_A-.65D_S>0\) when SGD gains reward. The geometry forecast predicts \(B<0\).
- Threshold basis: .65 bisects .30 and 1. A 35% reward deficit is the pilot threshold for prioritizing an optimizer. At a planning SGD gain of .04, either prediction lies .014 from the boundary.
- Size: Freeze 48 fit, 32 calibration, 24 sizing and 160 evaluation problems by disjoint generator families. Size using 8 fresh draws per mechanism policy per sizing problem. Select the smallest of 2, 4 or 8 draws per policy that passes. Resample families and draws to project paired SD and throughput. Before evaluation require \(2.80s_D/\sqrt{160}\), tightened for simultaneous bounds and using the upper sizing SD estimate, ≤.014 for B and ≤.02 for \(D_S-.02\). Use family-cluster variance on the 160-problem mean scale. Check that projected KL intervals fit the match tolerance and that the run fits budget. Otherwise stop as infeasible.
- Inputs: `~/SJ/POSTECH/nlp_data/construct/instances.jsonl`, `~/SJ/POSTECH/nlp_data/construct/mathconstruct`. Materialize `Qwen/Qwen3-4B@1cfa9a7208912126459214e8b04321603b3df60c`.
- Start from: none
- One-item command: none
- Expected fields: problem, family, split, seed, policy, tokens, sequence log densities, conditional KL, finish/cap/error, reward, offline grade, usage and job/update provenance.
```predictions
- claim: C-0357
  role: win
  metric: gap_win_lcb
  group: mathconstruct
  direction: above
  threshold: 0
  why: "A valid comparison bounds the AdamW gain below 65% of the SGD gain."
  p: 0.30
- claim: C-0357
  role: kill
  metric: gap_kill_lcb
  group: mathconstruct
  direction: above
  threshold: 0
  why: "A valid comparison bounds the AdamW gain above 65% of the SGD gain."
  p: 0.20
```
