status: done        # running | smoke_pending | done | failed | infeasible | blocked

# Report E-0224

**Outcome: HOLD-bound at the pilot. The main run was not launched.** The prereg says: "If the pilot's attainable gain is < 0.03, report
HOLD-bound before the main run." The pilot's attainable gain was −0.1375, with a hull-rebuilt 95% interval of [−0.200, −0.063]. The
attainable gain is the success of an oracle that picks the best of draws 1-8 per wording, charged at VERIFIER-PICK's cost, minus the
comparator hull. `scripts/score.py` → `verdict.json`: hold. Its rows show "no data" because no eval/main units exist; the pilot rows in
`results/per_unit.jsonl` carry `"split": "pilot"`. GPU-hours used: 1.28 of the 5 budgeted (log stamps, `code/gpuh.py`).

## Pilot numbers
40 fresh theorems (FP000-FP039) × 2 wordings. Values are per theorem and averaged over the 2 wordings. Tokens are mean charged tokens
per theorem: all generation, plus verifier / judge input tokens.

Source: `results/pilot/summary_pilot_qwen.json`. Decision panel = Qwen3-4B with 16 draws per wording.

| arm | success | tokens |
|---|---|---|
| VERIFIER-PICK-8 (ours) | 0.463 | 31.2k |
| ORACLE-8 (best draw of 1-8, at ours' cost; not an arm) | 0.475 | 31.2k |
| LLM-JUDGE-8 (Qwen3-4B yes/no) | 0.300 | 31.9k |
| LEAN-FIRST-16 (the hull at ours' cost, weight 1.0) | 0.613 | 31.0k |
| FIRST-SURVIVOR-16 | 0.575 | 29.8k |
| LEAN-FIRST-8 / FIRST-SURVIVOR-8 | 0.463 / 0.425 | 20.1k / 19.3k |
| GUARD-16 / GUARD-1 | 0.263 / 0.138 | 11.3k / 3.9k |
| MAJORITY-4 / -8 / -16 | 0.212 / 0.300 / 0.325 | 15.3k / 30.5k / 61.2k |

- gain_vs_hull (ours): −0.150, sd 0.282, 95% interval with the hull rebuilt [−0.221, −0.063].
- Paired discordance against LEAN-FIRST-16: ours succeeds alone on 1 theorem; LEAN-FIRST-16 succeeds alone on 12.
- Sizing (`results/sizing.json`): n_required 693 at MDE 0.03 (clipped to 600), hold_bound true. The launcher
  (`code/launch_main.sh`, job E-0224-launchmain) refused and exited 1 by design.
- Mixed pools: 30 of 80 pools (0.375), counting guard-passing draws 1-8 with at least one success and at least one failure.
- Accuracy on mixed pools: ours 0.967, oracle 1.0, LEAN-FIRST-8 0.967, FIRST-SURVIVOR-8 0.867, LLM-JUDGE-8 0.533, MAJORITY-8 0.533,
  GUARD-8 0.400.
- Verifier on fresh pools: within-pool AUROC 0.985, global AUROC 0.978, using success as the label over distinct guard-passing
  candidates of draws 1-8.
- Finish reasons: 1,276 stop and 4 length (truncated). Selector CPU: Lean 137 s, veto 105 s.

Secondary panel: gpt-oss-20b, 4 draws per wording (`results/pilot/summary_pilot_oss.json`).
- Ours 0.963 at 11.1k tokens. Oracle-4 0.975 at 11.1k. LEAN-FIRST-4 0.975 at 4.5k. FIRST-SURVIVOR-4 0.963 at 4.5k.
  MAJORITY-4 0.900 at 10.4k. GUARD-1 0.563 at 2.6k.
- gain_vs_hull −0.0125, interval [−0.038, 0.000]. Mixed pools 18/80. Within-pool AUROC 0.957.

## Milestones
- [x] Code written in `code/`:
  - common.py, build_train.py, fresh.py, verifier.py, lane.sh
  - gen_qwen.py, gen_oss.py, judge.py
  - feats.py + feats_worker.py: isolated answer-time features. Guard, fresh veto, the candidate's own Lean proof and checked-equivalence
    majority. Inputs are only the English and the draws; the directory listing and imports are audited.
  - offline_score.py: references are used only here. Lean is recomputed with a cache keyed by the candidate's canonical statement.
  - analyze.py, stage.sh, stage_finish.sh, finalize.sh, launch_main.sh, sub.py, selftest.py, gpuh.py
- [x] Sanity tests:
  - (0) `results/hash_check.json`: the 636 fresh theorems have 0 overlap with the training reference classes, the training candidate
    classes and the E-0171 manifest. PASS.
  - (1) Verifier on the held-out training slice (`results/verifier/heldout_auroc.json`, 262 rows, 49 theorems): global AUROC 0.937,
    within-pool AUROC 0.886 over 62 mixed pools.
  - (2) Smoke: 5 fresh theorems end to end in every arm (below).
  - (3) Per-unit rows only.
  - Self-test `results/selftest.json`: PASS. The isolated worker ran on stored E-0211 draws; with perfect scores ours equals the
    oracle; the hull fixtures, including the zero point, give the expected gains.
- [x] Smoke through the production scorer, FP000-FP004 (`results/smoke/`, `results/smoke_score.json`):
  - score.py ran, both rows had values, lock_ok was true, and isolation audits passed.
  - VERIFIER-PICK's charged cost (33.1k) is bracketed by MAJORITY-8 (32.4k), LLM-JUDGE (33.9k) and MAJORITY-16 (66.5k).
- [x] Pilot and sizing: done. HOLD-bound, see above.
- [ ] Full run: not launched (HOLD-bound rule).
- [x] verdict.json written by score.py: hold, no eval units.

## Training data and verifier
- Training rows (`results/train_summary.json`): 2,775 distinct guard-passing graded rows (1,595 faithful) on 548 theorems.
  - E-0171: 2,278 (Qwen3-4B base and students, gpt-oss-20b)
  - E-0206: 618
  - E-0209: 88
  - E-0211: 919
- Verifier: Qwen3-1.7B + LoRA r16 + a linear head (BCE), trained on 2,513 rows for 3 epochs in 485 s on 1 GPU. The adapter is in
  `nlp_data/rloop_raw/E-0224/verifier/adapter`. Its input is only the English wording and the candidate JSON.
- Fresh theorems (`results/fresh_manifest.json`, sha256 1c62dd1c...):
  - Generator: E-0171 theorems.py with spec seed 224 and 80,000 spec draws, giving 675 new classes; 636 were admitted (veto-free,
    Lean-proved reference).
  - Split: 40 pilot and 596 main.
  - Families: chain 346, pair-proj 122, tree-imgbound 90, tree-proj 48, tree-bound 30.

## Deviations from the prereg
None of these change what the win / kill rows compare.
- **Training-row sources:** E-0199 and E-0202 rows were not used, because they use a different statement language (the fp DSL) on
  other theorem sets. After deduplication the set has 2,775 rows, not "tens of thousands".
- **Fresh-theorem generator:** E-0171 `theorems.py` with a new seed (it extends E-0167 pool.py's families), not pool.py, because
  pool.py's 90-spec space is used up. Disjointness was enforced against both the reference and the candidate classes of the training
  rows.
- **Verifier backbone:** Qwen3-1.7B (the prereg allows 1.7B or 4B).
- **LLM-JUDGE:** Qwen3-4B with thinking off. It gives a Yes/No logprob score for each distinct guard-passing candidate among draws 1-8,
  charged prompt + output tokens. It ran on the Qwen panel only.
- **Charging and caps:**
  - The verifier and the judge score each distinct candidate text in a pool once, and it is charged once.
  - Comparator caps: K in {1,2,3,4,6,8,12,16} for guard / first-survivor / lean-first, and {4,8,16} for majority, plus the zero point.
- **GPU placement:** jobs requested RTX6000ADA,L40S. Slurm placed some of them on RTX A6000 nodes (n46). The logs name the GPU.

## Problems / notes
- Failed jobs in jobs.jsonl:
  - E-0224-buildtrain: a module import error, fixed and rerun as -r2 and -r3.
  - E-0224-launchmain: exited 1 on purpose (the HOLD-bound refusal).
- No jobs are left running. No files were changed outside `experiments/E-0224/`. Raw draws, scores and the adapter are in
  `~/SJ/POSTECH/nlp_data/rloop_raw/E-0224/`.
- To run the main stage anyway, which the prereg does not allow after HOLD-bound, the PI would run
  `bash experiments/E-0224/code/stage.sh main main <ids> none 4`.
