E-0141 (the hazard-priced turn-cap pilot) passes audit **for the Stage 0 screening decision only**. The recorded held-out gain is −0.177 utility units versus the uncapped attempt, below the preregistered +1.0 threshold; stopping before fresh generation conforms to the design. This does not falsify C-0246 (the proposed turn-cap solution). [OBS:experiment/prereg.md] [OBS:experiment/results/metrics.json]

The stored comparison uses 170 Euler problems with three attempts per problem, seeds 151–153. At the primary input-token price κ = 0.0275, the results are: [OBS:experiment/results/stage0.json]

| Arm | Accuracy | Generated ktok | Re-sent input ktok | Utility |
|---|---:|---:|---:|---:|
| Uncapped attempt | 51.18% | 10.298 | 201.08 | 43.26 |
| Hazard cap | 50.98% | 10.293 | 199.89 | 43.09 |
| Empirically calibrated cap | 50.78% | 10.293 | 199.80 | 42.89 |

The implementation separates training and evaluation by problem, uses the same attempts and pricing across arms, and charges retained generated and input tokens. The stored Stage 0 output, metrics, per-problem records, and successful final job log agree on the decision quantity. The boundary, planted-hazard, retry, and uncapped-reproduction tests passed before the successful Stage 0 analysis. No experiment code was executed during this audit. [OBS:experiment/code/turnstop_replay.py] [OBS:experiment/results/tests.json] [OBS:experiment/results/per_unit.jsonl] [OBS:experiment/results/jobs.jsonl]

The earlier command-parsing failure has a successful replacement job. Unmeasured Stage 1 metrics are now null, so they provide no evidence for fresh-attempt win or kill predictions. The final logs missing from the supplied snapshot were readable at the original experiment paths. [OBS:experiment/results/jobs.jsonl] [OBS:experiment/results/metrics.json]

```verdict
pass: true
redesign: false
redesign_reason: ""
blocking: []
nonblocking:
  - "experiment/exec_report.md:26–31 still describes obsolete sentinels and a failing precheck, while results/metrics.json contains null Stage 1 metrics. Update the report to match the final artifacts; the measured Stage 0 decision is unaffected."
  - "experiment/exec_report.md:1 reports zero GPU-hours, but results/jobs.jsonl records 0.056119 GPU-hours for the initial failed Slurm invocation. Distinguish zero generation GPU-hours from charged job allocation; this does not affect the token-utility comparison."
  - "experiment/code/turnstop_replay.py:54 marks every loaded HTTP request as logical, so the synthetic retry test does not validate retry detection in the real loader. The upstream E-0139 accounting results record zero non-200 requests for this bank, so this is not a demonstrated defect in the current result. Implement and test loader-level retry handling before reuse on a bank containing retries."
  - "The bootstrap holds fitted caps fixed rather than refitting them within resamples. Treat its intervals and variance-component power estimates as conditional development summaries; they do not establish prospective precision. The Stage 0 stopping decision uses the point estimate."
  - "experiment/poc.md still says not run and displays incorrect inequality directions for several predictions. Regenerate the summary from the preregistration and final metrics before presenting it as the result; no result figures were supplied."
prereg_deviations:
  - "The prefix-cache scrape and fresh-bank grader audit were not performed because Stage 0 stopped generation; neither omission affects the registered screening decision."
  - "The executor specified sorted-index problem folds and centered three-request smoothing where the preregistration left those implementation details unspecified."
  - "The planted-hazard and retry test fixtures were corrected after initial failures, followed by successful sanity tests and Stage 0 reruns."
  - "The requested secondary first-negative cap reading and overlap/non-overlap pricing scenarios were not reported; the registered primary-price screening quantity was reported."
```