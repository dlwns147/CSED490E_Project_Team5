**Re-audit passed.** E-0151, the simulation comparing sequential betting with two scheduled tests for certifying a frozen stopping rule, now sizes the two-look baseline using the probability of passing at either look. The corrected pilot still selects 173 calibration problems for the final look, and the full rerun meets the preregistered kill criterion for C-0274, the claim that sequential betting reduces calibration cost while preserving certification probability. The conclusion applies to the implemented betting strategy and the simulated design point. [OBS:experiment/prereg.md] [OBS:experiment/code/sim.py:38] [OBS:experiment/results/summary.json] [INFER]

## Verification

- **The planner now matches the evaluated procedure.** It combines a joint pass at 72 problems with a joint pass at each candidate final look, using the same per-look thresholds as the evaluation. On 4,000 independent planning runs, the estimated probability of certification by 173 problems was 89.325%, above the 80% target. The corrected smoke and full jobs exited successfully, used zero GPU-hours, and passed the registered sanity checks. [OBS:experiment/code/sim.py:38] [OBS:experiment/code/sim.py:49] [OBS:experiment/results/jobs.jsonl] [OBS:experiment/results/logs_txt/20261204-215932_3ec876_e0151fixsmoke.txt] [OBS:experiment/results/logs_txt/20261204-215936_5462ea_e0151fixfull.txt]
- **The decision is unchanged.** Across 10,000 paired runs at the design point, betting used 159.8174 calibration problems on average versus 147.6591 for two-look, a ratio of 1.08234 against the kill boundary of 0.97. Certification was 71.72% versus 89.18%, a difference of −17.46 percentage points. The full-job logs agree on the decision metrics, and sampled stopping counts and certification flags agree with the stored records. I reviewed the code and stored artifacts without rerunning the simulation. [OBS:experiment/prereg.md:15] [OBS:experiment/results/summary.json] [OBS:experiment/results/raw_runs.npz] [OBS:experiment/results/metrics.json] [OBS:experiment/results/logs_txt/20261204-215650_f4a72b_e0151full.txt] [OBS:experiment/results/logs_txt/20261204-215936_5462ea_e0151fixfull.txt]

## Nonblocking findings

- The execution report still names the original job and quotes its final-look-only power estimate. Update the report with the corrected job and full-procedure estimate of 89.325%, and label 107 problems as the median across all betting runs. The generated overview now shows the correct prediction inequalities but still says “not run yet.” The bundle contains excerpts of the generated figures and per-run export, which limits those checks to the supplied portions. [OBS:experiment/exec_report.md:7] [OBS:experiment/exec_report.md:21] [OBS:experiment/poc.md:3] [OBS:experiment/SKIPPED.md]
- The secondary token estimates for the two cells with different saving probabilities still credit each certified run with the design-point saving of 2,000 tokens per deployment problem. Use each cell’s expected saving before interpreting those token estimates. The registered decision uses design-point calibration counts and certification probabilities. [OBS:experiment/code/sim.py:69] [OBS:experiment/code/sim.py:85] [OBS:experiment/prereg.md:15] [INFER]

```verdict
pass: true
redesign: false
redesign_reason: ""
blocking: []
nonblocking:
  - "The execution report still identifies the original job and gives final-look-only planning power. Update it with the corrected job and the full-procedure pilot estimate of 89.325%, and label 107 problems as the median across all betting runs."
  - "The generated overview shows the correct prediction inequalities but still labels the experiment as not run. The audit bundle includes excerpts of the generated figures and per-run export, so those checks were limited to the supplied portions."
  - "The amortized token estimates for the two secondary saving-probability cells use the design-point saving of 2,000 tokens per deployment problem. Use each cell's expected saving before interpreting those estimates."
  - "The bundle provides matching text copies of the job logs and the executor's scope declaration. Independent verification of changes outside the experiment would require the Git worktree."
prereg_deviations:
  - "The executor selected the betting hyperparameters and interpreted 38,000 tokens as the normalization bound because the preregistration left those details open. The conclusion applies to the implemented strategy."
  - "The preregistration's rough planning assumption of 59 calibration problems did not describe the joint certification procedures. The rerun reports the observed Monte Carlo standard errors."
  - "The corrected smoke job passed before the full rerun. The full job evaluates the boundary sanity check from its simulated outcomes before reporting them."
```