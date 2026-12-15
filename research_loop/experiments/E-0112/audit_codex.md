E-0112 (continuing or forcing answers from capped Qwen3-4B attempts) passes re-audit **as an exploratory, reader-conditional comparison only**. The repairs resolve the earlier blockers sufficiently for that restricted use; they do not establish a method advantage or permit claim-status changes. Unresolved answer parsing can reverse the utility comparison. [OBS:experiment/exec_report.md] [OBS:experiment/results/unparsed_bounds.json] [INFER]

### Earlier blockers

- **Dry/full discrepancy explained.** The host’s `poc/slurm/localio/sitecustomize.py` redirects writes and patches `os.path.exists`, but does not patch the `Path.exists()` check used by the generator. This explains regeneration of staged dry-run outputs. The accessible raw FORCE16 record for `bmo-shortlist-2008-n1__g6__s1` matches the full-run log and graded row: 1,139 output tokens and finish reason `stop`. The overwritten dry outputs remain a retention caveat. [OBS:~/SJ/POSTECH/nlp/poc/slurm/localio/sitecustomize.py] [OBS:experiment/code/e0112_gen.py] [OBS:experiment/results/attempts.jsonl]

- **Raw access restored for this audit.** Although `experiment/results/raw` is absent, raw generations are accessible under `~/SJ/POSTECH/nlp_data/rloop_raw/E-0112`. The added dependency exports, checkpoint manifest and job-log mapping improve inspectability. The mapping still references an absent log for the cancelled first submission; this does not invalidate the successful generation job. [OBS:experiment/results/raw_manifest.json] [OBS:experiment/results/job_log_map.json]

- **Power status corrected.** The report now acknowledges that generation proceeded after the minimum detectable effect gate returned `infeasible`. This resolves the misleading status claim, not the failed gate: the run remains exploratory and cannot support confirmation decisions. [OBS:experiment/exec_report.md:87] [OBS:experiment/results/stage0.json]

- **Unresolved-reader bounds supplied.** `e0112_bounds.py:8–25` changes only the eligible unresolved continuation labels and reuses the primary policy estimator. Its successful job log matches `unparsed_bounds.json`; the preceding failed job is also retained. These are sensitivity bounds conditional on all other labels remaining fixed. [OBS:experiment/code/e0112_bounds.py] [OBS:experiment/results/logs_txt/job_20261204-015451_60cca4_unparsed_bounds.txt]

### Interpretation and remaining caveats

For one panel of 61 problems with eight original seeds per problem, CAP32—resuming the capped attempt—has reported accuracy 0.188 versus CAP16’s 0.111, at 34.273 versus 15.278 thousand charged tokens per attempt. Its utility difference is −1.76, with a 95% interval of [−6.71, +4.11]. These are stored-panel estimates, not independent replications. [OBS:experiment/results/metrics.json] [OBS:experiment/results/unparsed_bounds.json]

Counting all unresolved continuations as correct changes CAP32’s utility difference to +6.03 [−0.16, +12.86]. Therefore, the executor’s statement that both policies would “win clearly” is too strong: CAP32’s interval still includes zero even under that optimistic assignment. Replace that wording with “both point estimates become positive; only FORCE16’s reported upper-scenario interval excludes zero.” [OBS:experiment/exec_stdout.md] [OBS:experiment/results/unparsed_bounds.json] [INFER]

RESTART uncertainty remains conditional on fixed reused attempts. Reported policy token costs exclude echo and overwritten dry-run overhead; total experimental expenditure should list those separately. Neither limitation warrants another generation round for this restricted exploratory result. I ran no experiment, generated no labels and recomputed no measurements. [OBS:experiment/code/e0112_analysis.py:49] [OBS:experiment/exec_report.md:96] [INFER]

```verdict
pass: true
redesign: false
redesign_reason: ""
blocking: []
nonblocking:
  - "Audit acceptance applies only to exploratory, reader-conditional stored-panel estimates; the failed prospective power gate remains unresolved and no claim status may change."
  - "The optimistic unresolved-answer scenario does not establish a clear CAP32 utility win because its reported 95% interval still includes zero."
  - "Reader bounds vary the 61 jointly unparsed continuation answers while holding every other label fixed; they are not bounds covering all possible grading errors."
  - "Raw generations are accessible at the recorded host path, but the audit bundle lacks its advertised raw symlink and the cancelled submission's mapped log."
  - "Dry-run outputs were overwritten; their retained summaries and the staging implementation explain regeneration, but complete dry transcripts cannot be inspected."
  - "Policy token estimates exclude echo and overwritten dry-run overhead; total experimental expenditure should report that overhead separately."
  - "RESTART intervals resample families of fixed leave-one-out estimates without separately propagating replacement-generation uncertainty."
  - "The declaration of no changes outside the experiment lacks an accompanying repository diff."
prereg_deviations:
  - "Generation proceeded after the computed power screen returned infeasible; the repaired report restricts the run to exploratory use."
  - "Execution used one Slurm RTXPro6000 GPU instead of four gpu-server lanes and included a cancelled first submission."
  - "The selected panel contained 32 all-capped problems rather than the anticipated 31."
  - "The full run regenerated and overwrote ten dry-run requests."
  - "FORCE16 used the same continuation seed rule as CAP32."
  - "RESTART uncertainty was propagated only through family resampling of fixed reused-row estimates."
  - "The preregistered unresolved-reader bounds were supplied after the initial audit."
```