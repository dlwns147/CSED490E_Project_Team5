E-0140 (OWNADJ-5) built the new scoring tools for the PI adjudication and passed its self-test (45 accepted / 28 rejected, 9 flags, packet rebuilt key-free, n_final table, 20 branch cases, Type I and power simulations). The PI has not labelled anything, so the branch is PENDING and nothing label-dependent is measured. Details: `experiments/E-0140/exec_report.md`.

```exec-report
status: done
gpu_h_used: 0.0
results_dir: experiments/E-0140/results
sanity_test_passed: true
infeasible: false
deviations: ["metrics.json holds null rows for the three predicted metrics instead of omitted keys while PENDING: engine precheck rejects {} (lacks adequacy_bound_B, confirmed_invalid_total, confirmed_valid_flagged) and accepts null", "mark-sent not run (delivery unknown); the 72 h INFEASIBLE clock has not started", "stage-2 packet2 not built (needs PI labels); self-test check 8 asserted by code structure", "engine one-item pre-run failure (literal <this E-id>) ignored; self-test run directly via rloop job"]
changed_files_outside_experiment: []
summary: "Selftest all passed (n_final table 10/11/13/16/19/25/33 by closed form and exact_ub, false-refutation 0.086-0.098 at 7 planted invalid, power 1.0 when 2 planted are flagged); branch PENDING, no PI labels, K/v/B null"
```

~~~brief
**What changed.** The scoring for the PI adjudication of the 45 accepted own proofs is now built and tested; the PI's labels are still missing, so we still do not know how many are invalid.
**What was run.** A 5-second CPU job rebuilt the 16-proof packet hashes without opening the key, checked leaks, computed the stage-2 sample-size table two independent ways, ran 20 synthetic branch cases and two planted-truth simulations, and scored the empty label set.
**Result.** Branch PENDING; K, v, B and the precision interval are null (not measured). Sample sizes for the refutation check: 10, 11, 13, 16, 19, 25, 33 unflagged reads when 9, 8, 7, 6, 5, 4, 3 flags are VALID; refutation is impossible with 2 or fewer. With 7 planted invalid proofs the false-refutation rate was 0.086 to 0.098 (limit 0.10 plus simulation error); with 2 planted invalid proofs, both flagged, refutation was reached in 100% of 2,000 draws.
**Checks.** All self-test checks passed. Deviation: metrics.json carries null rows because the engine precheck rejects an empty file.
**Caveats.** The PI must label the 16 proofs (experiments/E-0137/results/packet/blind_items.json, readable copy items_readable.md) into labels_template.csv and save it as experiments/E-0137/results/labels.csv; someone must run ownadj5.py mark-sent when the packet is delivered so the 72-hour clock exists.
~~~
