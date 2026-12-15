E-0137 (blind human adjudication of judge-accepted proofs) completed packet preparation, but no human-label endpoint has been measured. The saved self-test and execution log agree on successful preparation; they do not establish judge precision. I recommend redesign because the registered adequacy branch can incorrectly refute the hypothesis, and the generated figures present missing results as failed predictions. [OBS:experiment/results/selftest.json] [OBS:experiment/exec_report.md] [INFER]

### Blocking findings

1. **The registered falsifier does not contradict the hypothesis.** `experiment/prereg.md:41,92` treats a precision lower bound of 0.80 as refuting C-0217 (precision at most approximately 0.844 on the accepted bank). Both statements can hold simultaneously: the bound permits seven through nine invalid proofs. This can reverse the claim-status conclusion even with perfectly implemented scoring. Retain the seven-invalid shortfall certificate, but require an upper bound of six invalid proofs for refutation; otherwise report unresolved. That change requires a revised preregistration. [OBS:experiment/prereg.md] [INFER]

2. **Stage-2 scoring excludes unread reserve items.** `experiment/code/ownadj4.py:176,184–190` includes a reserve item only when its label is nonempty. The preregistration instead fixes the expanded sample at ten unflagged proofs and treats unread items conservatively. Selecting the scored sample by label availability can change the invalid-count upper bound `B`, the precision interval, and the ADEQUATE decision. Record reserve activation explicitly, include all three reserve items once activated, and test partially completed reserve labels. [OBS:experiment/code/ownadj4.py] [INFER]

3. **Missing endpoints are plotted as observations.** `experiment/results/metrics.json` contains −1000 sentinels. Both `experiment/figures/prediction-*.svg` display those as “mean −1e+03 · n=1” and “prediction NOT met”; `experiment/poc.md` repeats that interpretation. These are unmeasured counts, not failed predictions. Represent endpoints as pending, suppress numerical prediction plots until labels exist, and prevent any claim decision from consuming placeholders. [OBS:experiment/results/metrics.json] [OBS:experiment/figures/prediction-1.svg] [OBS:experiment/figures/prediction-2.svg] [OBS:experiment/poc.md]

### Other audit findings

- **Execution and sanity checks:** The single recorded CPU job finished successfully in 62.88 seconds with zero GPU-hours. Stored outputs agree with the report’s acceptance totals and synthetic decision cases. The original job log exists at the source experiment path, although the supplied snapshot retains its text under `results/logs_txt/`. No experimental code was executed during this audit. [OBS:experiment/results/jobs.jsonl] [OBS:experiment/results/selftest.json]
- **Incomplete outcome handling:** `ownadj4.py:193–194` reports INFEASIBLE immediately when labels are absent, without checking the registered deadline. The report correctly calls the current state pending. Add an explicit pending state and packet-delivery timestamp. [OBS:experiment/code/ownadj4.py] [OBS:experiment/exec_report.md]
- **Incorrect descriptive count:** `ownadj4.py:202` subtracts CANNOT-DECIDE labels from an unread list that already excludes them, potentially producing negative unread counts. Report unread and cannot-decide separately; this does not affect the present decision branches. [OBS:experiment/code/ownadj4.py]
- **Self-test limitations:** The `no_leak` expression at line 231 always evaluates true because it contains `or True`; input-access conformance is a code-inspection assertion rather than a traced test. Replace the vacuous check and describe the assurance accurately. [OBS:experiment/code/ownadj4.py]
- **Scope and costs:** This is offline evaluation preparation, with no new model generation or measured accuracy–token comparison. The external key writes are disclosed in prose but omitted from `changed_files_outside_experiment: []`. No method-performance or population conclusion is warranted. [OBS:experiment/exec_stdout.md] [OBS:experiment/code/ownadj4.py] [INFER]

```verdict
pass: false
redesign: true
redesign_reason: "Revise the claim-status rule before adjudication: a precision lower bound of 0.80 does not refute precision at most approximately 0.844. Preserve the seven-confirmed-invalid certificate, require an invalid-count upper bound of six for refutation, and otherwise retain unresolved status. Specify conservative handling of all activated reserve items."
blocking:
  - "experiment/prereg.md:41,92: The adequacy threshold B <= 9 permits the hypothesized seven or more invalid proofs but marks the hypothesis refuted. This can reverse the claim conclusion. Revise the falsifier to require B <= 6 or leave the claim unresolved."
  - "experiment/code/ownadj4.py:176,184-190: Stage-2 scoring omits unread reserve items instead of including all activated reserve draws conservatively. This can change B, the precision interval, and the ADEQUATE branch. Track activation explicitly and test partial reserve completion."
  - "experiment/results/metrics.json, experiment/figures/prediction-1.svg, experiment/figures/prediction-2.svg, and experiment/poc.md: Unmeasured endpoints encoded as -1000 are displayed as observed means and failed predictions. Replace numerical placeholders with explicit pending handling and suppress result plots and claim decisions until measurement."
nonblocking:
  - "Human labels are absent, so packet preparation is complete but the scientific result remains pending; neither support nor refutation is established."
  - "experiment/code/ownadj4.py:193-194: Empty labels produce INFEASIBLE before the registered deadline is checked. Add a pending state and a recorded delivery timestamp."
  - "experiment/code/ownadj4.py:202: The unread-flag count subtracts cannot-decide labels twice. Correct the descriptive count; the current decision logic uses other fields."
  - "experiment/code/ownadj4.py:231: The no_leak self-test is vacuous because of an unconditional or True. Replace the check and distinguish structural inspection from tested blinding."
  - "The recorded execution and saved self-test agree, but the tests do not cover partial stage-2 scoring or establish that the registered falsifier is logically valid."
  - "The original job log exists in the source experiment's results/jobs directory; the supplied snapshot stores the readable copy under results/logs_txt."
  - "experiment/exec_stdout.md reports no outside changes although the implementation writes external real and dry-run key files; list those already-disclosed writes explicitly."
prereg_deviations:
  - "The blinding key is stored externally with mode 600 rather than inside the experiment with mode 000."
  - "Input-access conformance was inspected structurally rather than verified by a filesystem-access trace."
  - "Self-test output uses results/selftest.json rather than the specified output directory."
  - "Human-label endpoints remain unmeasured, while metrics.json contains numerical sentinels and the execution status is done."
  - "Stage-2 scoring selects reserve items by nonempty labels instead of retaining the fixed expanded sample and counting unread items conservatively."
  - "The scorer assigns INFEASIBLE without checking whether the 72-hour human-response deadline has elapsed."
```