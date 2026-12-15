E-0140 (the scoring redesign for PI adjudication of accepted proofs) passes audit **for its current PENDING result only**. The final recorded self-test passes, and the report, score file and metrics agree that no label-dependent endpoint has been measured. This does not establish judge precision or validate a method’s accuracy–tokens trade-off. [OBS:experiment/results/selftest.json] [OBS:experiment/results/score.json] [OBS:experiment/results/metrics.json]

### Audit assessment

The implementation preserves the registered selection seed, separates the judge-precision decision from the flag-reliability decision, removes the numeric sentinel, and counts unread and CANNOT-DECIDE items separately. The final job log agrees with the stored self-test and PENDING score. All reported jobs have records; their individual logs are available in the original experiment directory, although omitted from the supplied local copy. [OBS:experiment/code/ownadj5.py] [OBS:experiment/results/jobs.jsonl] [OBS:~/SJ/POSTECH/nlp/host/rloop/experiments/E-0140/results/jobs/20261204-040403_341f23_nlp_ownadj5.log]

The stored sample-size boundary checks agree between the closed-form calculation and hypergeometric inversion. Reported false-refutation frequencies range from 0.086 to 0.0975 across five planted-truth configurations, each with 2,000 simulation draws, below the registered simulation tolerance. These are synthetic validation results, not measurements of proof validity. I inspected the code and stored outputs without executing experiments or producing new labels. [OBS:experiment/results/selftest.json]

The current null endpoints support neither C-0217 (at least seven invalid proofs among the accepted bank) nor a falsification of C-0232 (reliability of Claude’s flagged proofs). No model comparison, accuracy gain or utility gain is reported, so compute-matched baselines and generation-token accounting are not applicable to this pending diagnostic result. [OBS:experiment/prereg.md] [OBS:experiment/results/metrics.json]

### Nonblocking findings

- **Label reconciliation needs strengthening before substantive scoring.** At `experiment/code/ownadj5.py:328`, stage-one reconciliation checks key entries against source proofs but does not bind each key item ID to the corresponding text in the delivered blind packet. At line 365, stage-two keys are consumed without equivalent permutation, uniqueness or packet-text checks. The archived packet self-test provides historical reassurance, but the current scorer should verify these associations when labels arrive. A swapped association could change flag-valid counts, the final sample size and the adequacy bound; no such corruption or affected endpoint is demonstrated in this run. [OBS:experiment/code/ownadj5.py] [OBS:~/SJ/POSTECH/nlp/host/rloop/experiments/E-0137/results/selftest.json]

- **Failed self-tests do not stop scoring.** Lines 305–310 save `all_passed` without raising on failure. The first CPU job consequently returned success and continued to scoring despite `all_passed: false`. Make failed checks terminate with a nonzero exit status and include `join_unique` in the aggregate gate. The final stored checks pass, so this does not invalidate the current result. [OBS:experiment/code/ownadj5.py] [OBS:~/SJ/POSTECH/nlp/host/rloop/experiments/E-0140/results/jobs/20261204-040328_dba430_nlp_ownadj5.log]

- **Operational branches remain incomplete.** Delivery has not been recorded, so the 72-hour deadline has not started. The scorer also lacks an explicit recorded-decline input for the preregistered stage-two refusal branch. Record actual delivery and implement refusal handling before those states are needed. [OBS:experiment/exec_report.md] [OBS:experiment/code/ownadj5.py]

- **Reporting and provenance caveats remain.** The failed placeholder launch incurred a recorded 0.000559 GPU-hours despite the zero-GPU summary. Job provenance lacks input fingerprints; file-access restriction was not dynamically traced. The generated `poc.md` reverses the first two prediction inequalities, although its explanatory text and preregistration retain the correct direction and no endpoint is plotted. Correct these records without rerunning the experiment. [OBS:experiment/results/jobs.jsonl] [OBS:experiment/exec_report.md] [OBS:experiment/poc.md]

```verdict
pass: true
redesign: false
redesign_reason: ""
blocking: []
nonblocking:
  - "Approval covers only the current PENDING result; no scientific endpoint or claim-status change is supported."
  - "Strengthen label-to-packet and stage-two key reconciliation before accepting label-dependent endpoints."
  - "Make failed self-tests terminate execution and include join uniqueness in the aggregate sanity gate."
  - "Record actual packet delivery and implement the registered stage-two decline outcome."
  - "Retain provenance limitations and correct GPU accounting and the reversed prediction inequalities in poc.md."
prereg_deviations:
  - "PENDING metrics are represented by null rows instead of omitted keys to satisfy the engine precheck."
  - "The placeholder one-item command failed; the self-test and scoring subsequently ran through logged CPU jobs."
  - "Two test-case corrections were reported across three CPU executions; the final stored self-test passes."
  - "Packet delivery was not marked, and the 72-hour deadline has not started."
  - "Stage-two packet generation uses fresh IDs and a separate key rather than the sealed reserve IDs; this path has not run."
  - "The input-access restriction was assessed structurally rather than demonstrated by a file-access trace."
  - "The failed preliminary launch recorded 0.000559 GPU-hours despite the zero-GPU budget and execution summary."
```