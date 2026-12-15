E-0137 built the blind adjudication packet for the strict judge's 45 accepted own proofs and passed its self-test. The label-dependent results are not measured; they wait for the PI's labels, which neither Claude nor Codex may supply. Full details: `experiments/E-0137/exec_report.md`.

```exec-report
status: done
gpu_h_used: 0.0
results_dir: experiments/E-0137/results
sanity_test_passed: true
infeasible: false
deviations: ["key.json is mode 600 at nlp_data/rloop_raw/E-0137/key.json with pointer results/packet/key_location.txt, not mode 000 in the experiment (engine copytree crash)", "label-dependent endpoints (K, V, B, branch) not measured: awaiting PI labels; metrics.json holds -1000 no-information sentinels for confirmed_invalid_total and confirmed_valid_flagged (group stage1)", "selftest check 6 asserted by code structure, no syscall trace"]
changed_files_outside_experiment: []
summary: "Packet (16 blind proofs: 9 flags + 7 random unflagged, 3 sealed reserve) and self-test (45 accepted/28 rejected, 9 flags in 45, hashes, exact_ub, all branches) passed; K, V, B pending PI labels"
```

~~~brief
**What changed.** The blind packet of 16 proofs for PI adjudication exists and its checks pass; we still do not know how many of the 45 accepted proofs are invalid.
**What was run.** A CPU job (62.9 s, 0 GPU-hours) joined the stored bank, judge outputs and Claude's audit flags, built the 16-proof packet (the 9 flagged proofs plus 7 seeded-random unflagged ones, opaque ids, no judge score or flag shown), sealed 3 reserve draws in a separate key, and ran the self-test.
**Result.** Not yet measured: invalid count K (win if above 6.5) and valid flags V (kill if above 4.5) need the PI's labels; metrics.json holds -1000 placeholders so nothing fires. Self-test: 73 joined, 45 accepted / 28 rejected (old parser: 44), 9 flags all inside the 45, 36 unflagged, exact upper bound matches the closed form (9 for 0 of 7), coverage at least 0.97, all decision branches correct on synthetic labels.
**Checks.** All self-test checks passed. Deviation: the key is mode 600 under nlp_data/rloop_raw/E-0137/key.json, not mode 000 in the experiment, to avoid the engine copy crash.
**Caveats.** The PI must label results/packet/blind_items.json (16 items, readable copy items_readable.md) into labels_template.csv; then run ownadj4.py score. Placeholder fields in score.json are not results.
~~~
