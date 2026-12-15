# E-0166 exec report - paired break certification (preflight stop)

**Outcome.** Infeasible as written, stopped after preflight; no model call, 0 GPU-h, no arm run. The owner's decision margins are recorded (process/directives.md, 12-05 11:5x KST: false-certification reduction >= 10 points, balanced-accuracy gain >= 5, valid-closure loss <= 10, minimum valid-closure rate 30%, matched resources = equal total tokens per pair, Lean CPU seconds beside tokens), but the pair supply the design needs does not exist.

## Preflight inventory (results/preflight.json, code/preflight.py via the job command)
The design needs, on one theorem and by exact ID: a faithfully mapped Lean statement, an independently adjudicated valid natural-language source proof, and a cached strict-judge decision.
- OPC (human-labelled proofs): 976 problems, 616 with a human-valid proof (4,934 proof rows; labels 1,990 valid, 2,741 invalid, 203 none). Lean statements: none for these IDs.
- miniF2F v2 Lean repo: 489 formal statements; exact-ID overlap with OPC problems 0 (also 0 of the 710 selected problems in sel_items.json).
- Teammate matching lemmas (5) and our E-0169 pool (123 theorems): Lean statements with machine-found, Lean-checked proofs, but no natural-language source proof and no independent human adjudication for any of them.
- E-0137 PI labels of the strict judge's accepted proofs: pending, no label file.
- Cost envelope: the margins are signed, but the offline token budget in numbers, the expert-time limit and the Lean CPU limit are not recorded; the prereg says to stop after preflight without them.
- Power: no development paired data exist, so s_D cannot be estimated; with d = 0.10 and s_D 0.3 / 0.4 / 0.5 the requirement is n = 71 / 126 / 196 pairs (d = 0.15: 32 / 56 for s_D 0.3 / 0.4).

## Exact change that would make it runnable
(1) A theorem set of at least about 130 theorems (n depends on measured s_D) with a Lean statement whose faithfulness to the English is audited, and a natural-language source proof adjudicated valid by an independent human reviewer; either extend the E-0169 matching pool with written proofs, or provide an exact ID map between OPC proofs and a formal benchmark (miniF2F has none; PutnamBench or ProofNet statements would need to be added to the disk). (2) An editor who removes one necessary inference and a separate human reviewer for the randomized valid and broken texts. (3) The owner's numeric offline token, expert-time and Lean-CPU limits. (4) Development pairs (a handful) to estimate s_D. No substitute design was run.
Raw data: none generated (nothing is under nlp_data/rloop_raw/E-0166); no results/raw folder or symlink was created.

```exec-report
status: done
gpu_h_used: 0.0
results_dir: experiments/E-0166/results
sanity_test_passed: false
smoke_passed: false
infeasible: true
deviations:
  - {what: "Not run: preflight found no exact-ID overlap between Lean statements, human-adjudicated valid proofs and judge decisions, no independent reviewer or editor, and no numeric expert-time or Lean-CPU limits", registered: "construct and adjudicate pairs, run the preserving and unrestricted arms, compute joint slacks", ran: "preflight inventory only", affects_decision: false}
  - {what: "metrics.json holds null for joint_win_lower_slack and joint_kill_slack (decision metrics withheld when feasibility fails, as registered)", registered: "withhold both decision metrics if feasibility fails", ran: "same", affects_decision: false}
changed_files_outside_experiment: []
summary: "Infeasible after preflight: no theorem set with Lean statement, human-adjudicated valid proof and judge decision on the same ID (miniF2F-OPC overlap 0; matching pool has no adjudicated NL proofs); margins recorded, cost limits and s_D missing."
```
