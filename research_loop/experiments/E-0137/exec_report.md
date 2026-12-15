# E-0137 OWNADJ-4 exec report

E-0137 prepares a blind adjudication packet of the strict judge's 45 accepted own gpt-oss-120b proofs, so the PI can say how many are invalid. The packet and the self-test were built and passed. The label-dependent endpoints (K, B, branch) are NOT measured: they need the PI's labels, which Claude must not supply.

## What ran
- Code: `code/ownadj4.py` (derived from E-0133 `ownadj.py`: `join`, `exact_ub`, `jeffreys`, `clopper` kept; adds `packet`, `stage2`, `selftest`, and `score` with the prereg branch logic; `gate` not called). `code/run_all.sh` runs selftest, the dry one-item packet, the real packet and an empty-label score.
- Job: `rloop job --exp E-0137 --gpus 0 --name nlp_ownadj4 -- srun ... bash code/run_all.sh` on Slurm CPU (job 1714824, rc 0, 62.9 s, 0 GPU-h; `results/jobs.jsonl`).
- Precheck: `python -m rloop precheck --exp E-0137` printed OK.

## Self-test (results/selftest.json): all_passed = true
- Join: 73 completed, 73 judge rows, all unique; repaired parser 45 accepted / 28 rejected; old parser 44 accepted.
- Selection: 9 flags (audit labels, arm high, stratum continued, valid 0, strict judge accepted) all inside the 45; unflagged stratum N_u = 36, permutation seed 20261204; stage 1 = 9 flags + first 7 (16 items), reserve = draws 8-10 (3 items, sealed in key only); F and draw disjoint.
- Bijection: 19 opaque ids (16 shown + 3 reserve) map one to one onto (pid, j); every shown proof text SHA-256 equals the bank hash; blind rows have only item_id, problem, proof_text.
- exact_ub(0,N,n) equals the closed form: N=36,n=7 -> 9; N=36,n=10 -> 6; N=45,n=7 -> 11. Coverage on planted strata (N=36, n in {7,10}, m in {0,2,5,9}, 2000 draws each): min 0.972 (>= 0.90).
- Branches on synthetic labels via the real `score_labels`: K=7 SHORTFALL (two variants); K=6 UNRESOLVED; 9 flags VALID and 0/7 sampled INVALID ADEQUATE with B=9; one flag CANNOT-DECIDE UNRESOLVED with B=10; BORDERLINE flag not counted as valid (UNRESOLVED); no labels INFEASIBLE; 4 VALID flags set the 5-valid kill flag correctly in its own check.
- One-item dry command: `results/one_item/` (1 item).

## Not measured (awaiting PI labels)
confirmed_invalid_total (K, win threshold > 6.5), confirmed_valid_flagged (V among flags, kill threshold > 4.5), K1/K2, B and the interval [1 - B/45, 1 - K/45], branch 1-4. With no labels `score` returns branch INFEASIBLE (prereg branch 5 only after the 72 h deadline passes, so this is "pending", not a verdict). The other fields in `results/score.json` (precision_upper 1.0, precision_lower 0.0, B 45, CI) are no-information placeholders from an empty label set; do not read them as results.

## metrics.json sentinels
`results/metrics.json` = `confirmed_invalid_total.stage1 = [-1000.0]` and `confirmed_valid_flagged.stage1 = [-1000.0]`. Both predictions use direction "above" with thresholds 6.5 and 4.5, so -1000 cannot fire a win or kill. It means "not measured". The predictions block has no `vs:` rival groups. After labelling, `ownadj4.py score` overwrites it with real K and V.

## Deviations
1. `key.json` is mode 600 at `~/SJ/POSTECH/nlp_data/rloop_raw/E-0137/key.json`, not mode 000 inside the experiment (a mode-000 file crashed the engine's copytree in E-0133). Pointer: `results/packet/key_location.txt`. Policy: the key is not opened until `labels.csv` is saved.
2. Selftest check 6 ("no file outside Inputs read") is asserted by code structure (only the Inputs list is opened, sanity files never loaded) and was not traced by a syscall monitor.
3. Self-test output is `results/selftest.json` (the `--out` path is a prefix; an empty `results/selftest/` dir is left).

## Reproduce
`bash experiments/E-0137/code/run_all.sh` (venv bfcl). After PI labels: save `results/labels.csv` (item_id,label,reason; labels INVALID|BORDERLINE|VALID|CANNOT-DECIDE|empty) and run `ownadj4.py score`. Stage 2, if stage 1 is unresolved and the PI agrees: `ownadj4.py stage2 --out results/packet`, then `results/labels_stage2.csv`.

## PI action
Label the 16 proofs in `experiments/E-0137/results/packet/blind_items.json` (readable copy: `items_readable.md`), filling `experiments/E-0137/results/packet/labels_template.csv`; scheme in `label_scheme.txt`.
