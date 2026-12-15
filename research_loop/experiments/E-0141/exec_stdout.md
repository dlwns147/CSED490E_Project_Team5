Fix round for E-0141 after the engine restart (the stored failure was the engine's old one-item pre-run, rc 2, which had passed prose as arguments). The one-item command (first code span of the prereg line) was rerun under the same name `one_item` through `rloop job --gpus 0`: rc 0, 1.9 s, rows rebuild with matching prefill (pe112). Earlier failed `nlp_e0141_stage0` rows each have a later same-name rc 0.

State carried from fix round 2:

The six keys (`dU_k0275_point`, `dU_k0275_lo95` for HAZARD_minus_ONE and HAZARD_minus_CAL, `dU_k0275_hi95`, `accuracy_loss_points`, `accuracy_loss_lo95`) belong to Stage 1, which the registered Stage 0 rule stopped before any generation. They have no per-unit values because nothing was measured. The earlier ±1000 sentinels are removed: `turnstop_replay.py` now writes them as null (not measured), and the Stage 0 job was rerun under the same name (`nlp_e0141_stage0`, rc 0, 53.7 s, 0 GPU-h). Engine change F15 (installed) treats a null predicted metric as not measured: no verdict, no per-unit requirement. `python -m rloop precheck --exp E-0141` now passes.

Stage 0 numbers are unchanged: held-out HAZARD − ONE −0.177 U [−0.531, 0.000] at κ = 0.0275 (bar +1.0) → screening rejection (a resource decision, not a falsification). `per_unit.jsonl` (3,060 rows, 170 problems) reproduces the decision value exactly.

```exec-report
status: done
gpu_h_used: 0.0
results_dir: experiments/E-0141/results
sanity_test_passed: true
infeasible: false
deviations: ["stopped at Stage 0 (P0 failed); Stage 1 keys reported as null (not measured) instead of sentinels", "Stage 0 job rerun under the same name for the null change"]
changed_files_outside_experiment: []
summary: "Stage 0 screening rejection: HAZARD-ONE -0.177 U [-0.531, 0.000] (< +1.0); Stage 1 keys null (not measured); precheck passes"
```

~~~brief
**What changed.** E-0141's unmeasured Stage 1 values are now reported as not measured (null) instead of ±1000 placeholders, and the engine accepts that.
**Result.** Unchanged: a hazard-priced turn cap loses 0.18 utility units [−0.53, 0.00] to the uncapped attempt on held-out Euler problems; caps near 106 requests remove only 0.6% of re-sent input. Stopped at Stage 0 with no GPU use.
~~~
