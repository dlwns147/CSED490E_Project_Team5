E-0142 (completion-risk early abort for proof generation) passes audit **only as a Stage-0 resource screen**: the recorded best training guarantee is 0.533 utility units per attempt, below the registered 2.0 threshold. Stage 1 correctly remained unrun, so C-0247 (the completion-risk abort hypothesis) is neither supported nor falsified. The code and stored outputs support that limited decision, with nonblocking validation and reporting caveats. [OBS:experiment/results/screen.json] [OBS:experiment/prereg.md]

The replay implements the registered signal directions, checkpoint eligibility, threshold search, tie-breaking, completion-loss constraint and static-cap comparator. Both policies use the same stored attempts; proof-validity labels do not enter selection. The quantity \(L=0.5\,\text{saved ktok}-100\,\text{aborted C′}\), where C′ denotes a possibly usable submission, is a conservative utility-difference bound—not measured accuracy or absolute utility. [OBS:experiment/code/abort_replay.py]

The per-attempt records agree with the selected-rule summary: the positive contributions belong to four attempts of **one problem**, IMOSL_2011_5. These are not four independent problem-level successes. The screen log agrees with `screen.json`, and all four confirmatory metrics remain null in `metrics.json`. I reviewed code and stored records without running experiments or producing new measurements. [OBS:experiment/results/per_unit.jsonl] [OBS:experiment/results/logs_txt/20261204-045039_cd2ddc_screen.log.txt] [OBS:experiment/results/metrics.json]

All reported CPU jobs have matching job records and retained text logs. No figures were supplied. The executor reports no changes outside the experiment; the supplied snapshot does not independently establish a repository-wide diff. [OBS:experiment/results/jobs.jsonl] [OBS:experiment/exec_stdout.md]

```verdict
pass: true
redesign: false
redesign_reason: ""
blocking: []
nonblocking:
  - "The registered null-abstention test did not pass literally: results/tests.json reports 36.5% abstention against the required 90% over 200 simulated banks. code/abort_replay.py:239-244 instead declares success using failure of the 2.0-U spending gate. Correct the all-tests-passed statements and retain the original test as failed; this does not change the observed Stage-0 stop decision."
  - "The synthetic tests use select_from_synth at code/abort_replay.py:196 rather than the production selector across all six signal-checkpoint combinations. They validate a simplified selection calculation, not the complete pipeline. Describe that limitation and exercise the production selector before any future confirmation."
  - "The sample-size calculation at code/abort_replay.py:285 uses selected attempt-level variance and checks only pool and compute limits. The reported N=17 is not evidence that the 0.02 completion-loss certification is feasible. Any future confirmation must account for risk-certification sample size and problem-level dependence; no confirmation occurred here."
  - "The cost reconciliation at code/abort_replay.py:166-171 matches the source jobs total of 2.593135 GPU-hours but does not resolve the source E-0114 audit.json record of 7.77 self-reported GPU-hours. Retain this discrepancy and resolve it before using throughput to authorize fresh generation; the present CPU-only stop is unaffected."
  - "Job records retain host and commit information but lack input fingerprints. Matching logs are supplied under results/logs_txt rather than results/jobs. Record these provenance limitations without reconstructing job-time evidence."
  - "code/abort_replay.py:300 hashes canonical JSON serialization, not the bytes written to policy.json. Label the digest accordingly. The --bank argument parsed at line 306 is ignored; wire it into loading before reuse with another bank. Neither issue changes this run's registered default input."
  - "The brief's assertion that population value is necessarily lower than the selected training value is unsupported. Replace it with a statement that selection can cause optimism and population performance remains unknown."
prereg_deviations:
  - "Known-answer test 3 substituted spending-gate failure for the registered policy-abstention criterion."
  - "The executor reports 560 held-out problems rather than the registered 520; Stage 1 was not run."
  - "The policy digest covers canonical JSON content rather than literal policy-file bytes."
  - "per_unit.jsonl contains descriptive Stage-0 outcomes while all confirmatory metrics remain null."
```
