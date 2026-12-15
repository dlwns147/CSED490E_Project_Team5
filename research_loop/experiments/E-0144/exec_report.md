# E-0144 exec report: probe not validated (bias2.5 positive control failed) and no real learning rate reached the dose; no held-out evaluation (5.19 GPU-h)

**Summary.** All CPU gates passed (reused E-0135 certificate with identical hashes, G8 probe power, isolation), training of five real and five label-shuffled adapters completed, and the technical dry gate G7 passed. Probe wave 1 (16 in-sample problems x seeds 101-104, 64 attempts per arm) then gave: no real lr reached the selection rule (point log odds ratio >= 0.95 with 80% lower bound > 0), and the positive-control arm `bias2.5` also failed (log odds ratio -0.24). Per the decision table the run ends as infeasible-for-purpose: the probe is not validated, C-0221 is untested, no wave 2, E1 or E2 was run.

## Gates (results/prep.json, probe_power_n4.json, dry_gate.json)
- Reuse checks pass: manifest sha256 fb5aa9e6...ea0dd2; fin_stage0.py / fin_sim.py / fin_stats.py hashes 31cd3970 / cc206563 / f19a3f54 identical in E-0135 and E-0144; E-0135 certificate_pass true, delta_req 1.271, c = 0.05; 200-trace batch (79 finished, 121 capped); probe set first 16 identical.
- Isolation: scratch dry run left E-0121 and E-0130 results and raw byte-identical; wrong fingerprint refused (exit 5); launcher exit 6 without certificate and exit 7 for probe without dry gate.
- G8 (2000 replicates, 4 seeds per arm, SE of the log odds ratio about 0.49-0.52): false-positive rate of the full five-arm rule 0.087 (limit 0.10); power at delta_req per arm 0.769 (limit 0.60). Pass, so seeds 101-104 were kept.
- G7 technical gate: 20/20 dry10 rows pass (token counts, recomputed F_pub, prompt tokens equal across base and lr0.0001, response model field, fingerprints); training log-probabilities finite; mask sum equals response tokens 200/200. Log-probability direction recorded only.

## Training (results/train_log.json, train_log_shuf.json; adapters in nlp_data/rloop_raw/E-0144/adapters)
Real step per-token mean log-ratio over the 200 on-policy traces (F=1 / F=0; sequence KL estimate in nats): lr 1e-5: -0.00010 / -0.00011 (1.6); 3e-5: -0.00062 / -0.00080 (10.9); 1e-4: -0.0035 / -0.0048 (64); 3e-4: -0.019 / -0.028 (370); 1e-3: -0.090 / -0.125 (1679). Predicted pooled per-token values were [-0.00034, -0.00003] at 1e-5 and [-0.0010, -0.0003] at 3e-5: both observed values lie inside. F=1 traces fall less than F=0 at every lr, as expected from the identity E[Delta] = -KL. Measured KL is far above the floor 0.12 x delta^2 for every lr (for example 1.6 vs 0.035 at 1e-5), so the updates are much larger than the dose the observed shifts require.

## Probe wave 1 (results/probe.json, probe_diag.json; seeds 101-104, 16 problems, 64 attempts per arm)
Base finish (F_pub) rate 0.375 (24/64), mean generated tokens 14,499. Selection threshold 0.95 (0.75 x delta_req).
| arm | F_pub rate | MH log odds ratio vs base | 80% lower bound | 95% interval | mean gen tokens | passes |
|---|---|---|---|---|---|---|
| lr 1e-5 | 0.453 | +0.54 | +0.12 | [-0.45, 1.55] | 14,486 | no |
| lr 3e-5 | 0.469 | +0.59 | +0.24 | [-0.25, 1.52] | 13,865 | no |
| lr 1e-4 | 0.328 | -0.41 | -0.92 | [-1.79, 0.55] | 14,727 | no |
| lr 3e-4 | 0.359 | -0.13 | -0.57 | [-1.30, 0.87] | 14,859 | no |
| lr 1e-3 | 0.266 | -0.97 | -1.61 | [-2.83, 0.14] | 15,287 | no |
| bias2.5 (positive control) | 0.344 | -0.24 | -0.54 | [-1.05, 0.36] | 14,912 | no |
Traces: thinking closed in 30/64 base attempts, 33 with lr 1e-5, 36 with lr 3e-5, 33 with bias2.5 (11 of them without a box), 18 with lr 1e-3; finish reason "length" 40 (base), 35, 34, 43, 41, 47, 42 (bias2.5). Last-1000-token mean log-probability: base -0.155, lr 1e-3 -0.319 (degradation at high lr). The two smallest lrs raise the finish rate by 0.08-0.09 (5-6 attempts of 64), consistent with a small positive shift but below the registered dose and within noise; no probe has resolved that.

## Deviations
- Probe wave 1 was run on two parallel GPU lanes (probe_a: base, lr1e-5, lr3e-5, lr0.0001; probe_b: lr0.0003, lr0.001, bias2.5); the lanes started with a 65-minute queue wait for the real training lane, no effect on results.
- `train_log_shuf.json` and `train_log.json` were copied from the raw adapter directory after the jobs (staging). One shared lane script serves `train`, `trainshuf` and `gen`.
- Wave 2 (shuffled arm) and the held-out evaluation were not run, as the decision rule stops here. metrics.json has empty groups and per_unit.jsonl has null values: nothing measured on the held-out panel.
- GPU-h (rloop job records): shuffled training 0.90, real training 1.87, dry gate 0.27, probe lanes 1.09 + 1.06 = 5.19 total (cap 12). Servers and caches were removed by the lanes; no GPU memory left (lane logs report 0 MiB).

## Fix
(a) Validate the probe first with a stronger positive control: `bias2.5` did not raise the F_pub rate (0.344 vs 0.375) because most closures it adds occur without a box (11 of 33 closed attempts) and did not shorten runs; use a larger bias (for example 5 to 8) or a control defined on the finish indicator. (b) The reward step at the registered lr grid is either too weak (1e-5, 3e-5: +0.08 to +0.09 finish rate) or already damaging (>= 1e-4). Candidates: lrs between 3e-5 and 1e-4 with a larger probe (8 seeds, 128 attempts per arm, SE about 0.35), or a multi-step design with a KL-based dose as the decision table's next stage proposes for the no-lr-passes case.
