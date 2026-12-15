status: blocked

## What was run (fix round)
- `python experiments/E-0213/code/build_panel.py` (light CPU, no model output read) -> `results/panel_candidates.json`,
  `results/families.json`, `results/panel_build.json`. No `rloop job`, no GPU, no smoke, no sanity test, no training.

## Panel result (the fix asked for)
- Candidates: OptiBench clean ids with type in {linear-notable, linear-table}: 351. MAMO ComplexLP flow/transport
  (clean, no integer/TSP/diet wording): 60. Total 411.
- Continuity screen (text states integrality or counts of indivisible objects; regex in `build_panel.py`): dropped 33 OptiBench, 4 MAMO.
- Survivors: 374 (OptiBench 318, MAMO 56). The prereg minimum is 120 for the panel, and a separate dev slice is still needed.
- Families: frozen keyword map (first match wins, stored in `results/families.json`): 11 clusters (>= 8 required).
  Sizes: transport 113, production 75, blending 34, retail 31, other 31, diet 26, flow 25, investment 20, staffing 11, farming 6, advertising 2.
- Sensitivity subset (key not a whole number): only 5 survivors. Most survivors have whole-number keys, so the text screen
  cannot guarantee continuity; the 374 may still contain integer programs. The sensitivity subset is too small to report.
- Not done: the dev/panel split and the 30-70% frozen-accuracy screen. Both need Qwen3-4B generations.

## Why blocked (not infeasible)
The panel is buildable. The rest of the prereg needs a new pipeline that does not exist in the project, and I did not build it in this round:
the 128-instance template bank with exact primal/dual LP solutions, the dual and explicit-primal prompt builders, the reward code,
the rollout / agreement-reward / multi-step LoRA orchestration for 4 arms (OURS, TTRL-4, PRIMAL-LP, RLVR), and the deployment grading.
Only the one-step LoRA update (`experiments/E-0147/code/e0147_step.py`) is reusable as is.
Smallest fix: run this as split rounds, in this order:
1. template generator + reward code + fixture sanity tests (CPU) and the stage-0 premise run (Delta_X, Delta_W on the bank) as smoke;
2. dev-slice accuracy screen and panel freeze;
3. training and deployment arms.

## Deviations from the prereg
None. The panel follows the Amendment. The key-continuity concern above is recorded as a fact, not a change.

## Sanity test / smoke check
Not run.

## Changed files outside the experiment
None. Written: `code/build_panel.py`, `results/panel_candidates.json`, `results/families.json`, `results/panel_build.json`, this report.
