E-0135 stopped at the G7 dry gate: stage 0 passed (certificate_pass true) and training ran (1.37 GPU-h), but after the single update the summed log-probability of F=1 training traces fell at every learning rate, which the prereg classes as a technical gate failure (infeasible, nothing learned about C-0221). Details: `experiments/E-0135/exec_report.md`, `results/stage0.json`, `results/train_log.json`, `results/dry_gate.json`.

Stage 0: delta_req 1.271; G3 certificate (erroneous stop 0.018, detection 0.982, false positive 0.004, MDE 0.055); G4 coverage 0.934 to 0.947 over 2000 replicates; token accounting 512/512, loss mask 200/200; isolation, fingerprint and launcher refusals pass.

Training: one-item check fine (F=1 +19.7, F=0 -314.5 nats). Full 200-trace step: F=1 summed change -3414 (lr 1e-4), -18,550 (3e-4), -87,290 (1e-3), -320,451 (3e-3); F=0 -9450, -55,364, -248,341, -797,106. Zero of 79 F=1 traces rose at any lr; F=1 fell less than F=0.

Fix: extend the learning-rate grid downward (1e-6 to 3e-5) and state the G7 direction criterion as F=1 minus F=0 difference positive with a small bound on the per-token drop. Everything else is ready.

```exec-report
status: failed
gpu_h_used: 1.366
results_dir: experiments/E-0135/results
sanity_test_passed: false
infeasible: true
deviations: ["G7 failed on the log-probability direction (F1 summed log-probability fell at all four lr; 0/79 F=1 traces rose); dry10 generation not run; no probe or evaluation", "first train submission (job 1714739) failed rc 127 from a wrong working directory and was rerun under the same name (job 1714740)", "train_log.json copied manually from the raw adapter directory", "metrics.json empty groups and per_unit.jsonl null: nothing measured"]
changed_files_outside_experiment: []
summary: "Stage-0 certificate passed; the one-step update lowered log-probability of F=1 training traces at every lr (G7 fails), so no probe or evaluation ran; 1.37 GPU-h."
```

~~~brief
**What changed.** E-0135 (FINUP-3) passed all its CPU gates and trained the four adapters, but the training-side check of the dry gate failed, so the experiment is infeasible as registered and nothing about transfer was learned.
**What was run.** Stage-0 simulations and tests (all passed), then one GPU training job: one accumulated AdamW step on the 200-trace batch at learning rates 1e-4, 3e-4, 1e-3 and 3e-3, with the log-probability of every training trace measured before and after.
**Result.** Required shift 1.27 logit units; the staged procedure detects a true 0.10 gain 98% of the time with a 0.4% false-positive rate (detectable effect 0.055). After the step, the summed log-probability of finished traces fell instead of rising at every learning rate (for example minus 3,414 nats at 1e-4); unfinished traces fell more (minus 9,450), so the intended direction is present only in relative terms. Zero of 79 finished traces rose.
**Checks.** Model hash matches; loss mask 200 of 200; token accounting 512 of 512; isolation, fingerprint and launcher refusals pass. The dry gate failed; no probe or evaluation generation was run. GPU time 1.37 hours.
**Caveats.** Even the smallest registered learning rate is too large, so the whole grid lies above the useful dose; the fix is a lower grid and a criterion that the intended mechanism can satisfy. The generation, probe and analysis code is written but untested on GPU.
~~~
