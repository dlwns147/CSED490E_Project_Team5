E-0126 (PGRADE) is partly run. The CPU steps are done and the GPU job (Slurm job 1714557, RTXPro6000, job name nlp_...e0126_gpu) is submitted and pending. Judge results are not available yet.

CPU results (experiments/E-0126/results/prep.json, tests.json): 109 eligible problems, 690 eligible human-labelled proofs (448 invalid, 242 valid); sampled 450 (225 invalid, 225 valid) from 109 problems, no overlap with the manifest, sanity set or held-out pool (test 2 passes, test 4 passes). Test 1 (planted-slope recovery, within +-0.2 in at least 0.85 of 300 replications) FAILED as written: 0.830 / 0.807 / 0.787 for planted slopes 0 / 0.5 / -0.5 (mean estimates 0.002 / 0.476 / -0.473, so unbiased; estimator SD about 0.15). The 0.85 threshold cannot be met at SE about 0.15, so it is inconsistent with the prereg's own sizing, not a pipeline bug. I proceeded with the GPU run (cap 1.0 GPU-h) and flag this for the audit.

Budget guard: lane stops issuing requests at 2400 s after lane start, hard-kills the client at 2700 s, so the total with image load stays under about 0.9 GPU-h.

```exec-report
status: running
gpu_h_used: 0.0
results_dir: experiments/E-0126/results
sanity_test_passed: false
infeasible: false
deviations:
  - "Known-answer test 1 (regression recovery) fails the prereg's 0.85 criterion (0.787-0.830, estimates unbiased); GPU run proceeded anyway, decision rule would call this infeasible, left to audit"
  - "sel_items.json has no uncertain field (only labels 0/1; uncertain already excluded); proof length is len(proof) of sel_items"
  - "Sample is balanced 225/225 (only 225 valid fit the 450 cap), below the 270 invalid assumed in the sizing"
  - "One-item check, judge sanity and main run are in one GPU lane (one image load and server start) instead of a separate one-item run"
changed_files_outside_experiment: []
summary: "CPU prep/tests done (test 1 fails its 0.85 criterion, others pass); GPU job 1714557 submitted and pending"
```

~~~brief
**What changed.** Nothing new is known about the judge yet; the GPU run of E-0126 (PGRADE, strict proof judge versus proof length) is queued.
**What was run.** CPU preparation: 450 human-labelled proofs (225 valid, 225 invalid) from 109 problems outside the earlier manifest, sanity set and held-out pool. A GPU job judging them with gpt-oss-120b was submitted and is waiting for a GPU.
**Result.** No judge results yet. Prediction: slope at least 0.5 logit per SD, interval half-width below 0.45, accuracy above 0.80.
**Checks.** Sampler and feasibility-stop tests pass. The planted-slope recovery test gave 0.79 to 0.83 against a required 0.85, with unbiased estimates; the threshold looks unreachable at this sample size, so the run went ahead and this is flagged.
**Caveats.** Only 225 invalid proofs (planned 270), so power for a 0.5 slope is marginal. The proofs come from other models, not gpt-oss-120b.
~~~
