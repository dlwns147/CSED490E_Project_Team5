# E-0140 OWNADJ-5 exec report

E-0140 redesigns the scoring for the PI adjudication of the strict judge's 45 accepted own proofs and reuses the unchanged E-0137 packet (16 blind proofs). The tooling and self-test ran and passed. The PI has not labelled anything (`experiments/E-0137/results/labels.csv` does not exist), so the branch is PENDING and no label-dependent endpoint is measured. `key.json` was never opened.

## What ran
- `code/ownadj5.py` (from E-0137 `ownadj4.py`: `join`, `exact_ub`, `select` with seed 20261204 kept; `score_core` branch logic replaced; `mark-sent`, `packet2`, `selftest` added; -1000 sentinel removed; unread counter fixed (CANNOT-DECIDE counted once, in its own bucket); `no_leak` is a real assertion that raises).
- Job `nlp_ownadj5` via `rloop job --exp E-0140 --gpus 0` (srun CPU, rc 0, about 5 s, 0 GPU-h; `results/jobs.jsonl`). It ran `selftest` and `score` (`code/run_all.sh`). It was run three times under the same name (two test fixes, see below).
- The engine's one-item pre-run failure (literal `<this E-id>` placeholder) is an engine bug; the self-test was run directly instead.

## Self-test (results/selftest.json): all_passed = true
- n_accepted 45, n_rejected 28 (old parser 44), flags_in_A45 9 of 9, flags and draws disjoint.
- packet_reconstruction_equal = true: the 16 proof-text hashes rebuilt from bank, judge, audit labels and seed equal those in `blind_items.json` (key not opened); problems equal too.
- no_leak: 16 rows checked, only item_id/problem/proof_text, ids match `P[0-9a-f]{6}`, no pid in id, problem or proof text; no leaks.
- nfinal_table (closed form and `exact_ub` agree, boundary n passes and n-1 fails): v=9:10, 8:11, 7:13, 6:16, 5:19, 4:25, 3:33, v<=2: impossible (null). Matches the prereg table.
- branch_checks: 20 synthetic cases all correct (K_lo=7 SHORTFALL; 5V/4I flags + 3 unflagged I SHORTFALL with flag_failure true and flags_invalid 4; K_lo 6/K_hi 7 LABEL-DEPENDENT; 9V + 10 reads ADEQUATE B=6; 9 reads STAGE2-DUE; one flag CANNOT-DECIDE UNRESOLVED-BOUND; incomplete or partially unread stage 2 STAGE2-DUE with B null; no labels PENDING (INFEASIBLE at 73 h, PENDING at 71 h); counter test).
- type1_sim (7 planted invalid, perfect labeller, 2,000 draws per case, stage 2 completed when due): false-refutation rate 0.086 to 0.0975 over five spreads (allowed 0.10 + 3 MC sigma = 0.120). power_sim (2 planted invalid): all flagged ADEQUATE 1.000 (needs >= 0.90); uniform placement 0.6075; all unflagged 0.519 (descriptive).
- `results/packet_manifest.json`: SHA-256 of the five E-0137 packet files and archived selftest, recorded at run time (2026-12-03T19:03Z).

## Score now (results/score.json)
branch PENDING; counts INVALID 0, BORDERLINE 0, VALID 0, CANNOT-DECIDE 0, unread 16; K_lo, K_hi, v, n_final, B, interval all null; c0232 entries null. `mark-sent` has NOT been run (I do not know the packet was delivered); the 72 h INFEASIBLE clock starts when someone runs `ownadj5.py mark-sent`, and until then the branch cannot become INFEASIBLE.

## Metrics and precheck
Prereg: omit metric rows while PENDING. The engine precheck rejects `{}`: "results/metrics.json lacks the predicted metric(s): adequacy_bound_B, confirmed_invalid_total, confirmed_valid_flagged". It accepts null values. `metrics.json` therefore holds null for the three metrics (no sentinels); a null means not measured. This deviates from "omit keys" but follows "unavailable values are null". After precheck on this form: "OK: results/metrics.json and figures.yaml pass the engine's checks".

## Deviations
1. Null metric rows instead of omitted keys while PENDING (above).
2. `mark-sent` not run.
3. Two test-case bugs fixed during the run (one case planted 7 BORDERLINE flags, which correctly gave K_hi = 7; one case expected a fixed B); the final run is the one reported. No method change.
4. Stage-2 ids use a fresh seeded id set and a key2 file at `nlp_data/rloop_raw/E-0140/key2.json` (mode 600, created by `packet2` only after labels exist); the sealed E-0137 reserve ids are not used. Not run now.
5. Self-test check 8 (no files outside Inputs read) asserted by code structure, not traced.

## PI action and next commands
Label the 16 proofs in `experiments/E-0137/results/packet/blind_items.json` (readable copy `items_readable.md`), filling `labels_template.csv`, and save it as `experiments/E-0137/results/labels.csv` (labels INVALID | BORDERLINE | VALID | CANNOT-DECIDE | empty = unread). Then run `ownadj5.py score` (opens the key only now). If the branch is STAGE2-DUE, `ownadj5.py packet2 --out <dir>` builds the stage-2 packet; labels go in `experiments/E-0140/results/labels_stage2.csv`.
