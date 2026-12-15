E-0129 (the stored Euler-bank regrade and printed-answer scan) passes with nonblocking caveats for its descriptive, fixed-bank conclusions. The saved results support one exponent-format correction, unchanged endpoint interpretations, and zero detected surviving printed-answer hits with three unresolved attempts. This does not establish a population result or a method improvement. [OBS:experiment/results/metrics.json]

The pe776 submission and gold differ only by the exponent’s plus sign; the stored member records support the correction. The reported accuracy change, 260/510 to 261/510, agrees with `stage1.json` and `secondary.json`. [OBS:experiment/results/members.jsonl] [OBS:experiment/results/stage1.json]

The endpoint implementation preserves problem weighting, tie handling and clustered resampling, and its interpretation rules match E-0123 (the earlier confidence-and-reminder comparison). The saved sanity checks reproduce the recorded endpoints; both figures agree with their underlying summaries. [OBS:experiment/code/evalfull.py] [OBS:experiment/results/sanity.json] [OBS:experiment/results/figures.yaml]

I reviewed code, records and figures without executing experimental code or assigning new labels.

```verdict
pass: true
redesign: false
redesign_reason: ""
blocking: []
nonblocking:
  - "Sanity-test timing is misstated. experiment/code/evalfull.py:322 starts the candidate scan before test 6 is evaluated at line 373; tests 4 and 5 themselves read recorded-wrong attempts. All six tests ultimately passed, so this does not change the present verdict. Correct the execution report and place all applicable gates before the production scan in future runs. [OBS:experiment/code/evalfull.py]"
  - "The census is a table-based label-consistency review, not an independent solution verification. experiment/code/evalfull_post.py:25 assigns templated classes and automatically accepts recorded-correct members; the lossless comparator also preserves every recorded-correct label. Consequently, zero flips to wrong is not independent evidence against false-positive grading. Retain the disclosed review limitation and describe one verified correction rather than proof that exactly one error exists. [OBS:experiment/code/evalfull_post.py] [OBS:experiment/code/evalfull.py]"
  - "The unresolved-view and adjudication scripts have no separate matching records in results/jobs.jsonl. Their code, adjudication artifact and reading transcript are retained, and the final postprocessing run is logged. This is a provenance gap rather than a demonstrated numerical defect; retain explicit execution records for these steps in future runs. Original job logs for the recorded runs are available in the source experiment directory. [OBS:experiment/results/jobs.jsonl] [OBS:experiment/results/logs_txt/unresolved_view.txt]"
  - "The secondary utility comparison charges generated tokens only: experiment/code/evalfull_post.py sets prefill to zero. Keep the U_gen label and do not interpret the unchanged RESTART-minus-ONE difference as an all-token cost comparison or frontier improvement. This secondary limitation does not affect the registered regrading and scan decisions. [OBS:experiment/code/evalfull_post.py] [OBS:experiment/results/secondary.json]"
  - "The printed-answer result concerns the registered grammar and delivered output, with missing events unresolved. Report zero detected resolved hits, not an unconditional absence of correct printed values. The positive-control detection counts are diagnostics, not a completeness certificate, and the conditional problem-level confidence bound does not describe future attempts. [OBS:experiment/results/stage3.json]"
prereg_deviations:
  - "The cross-bank scan used 39 scientific-form rows in 36 files rather than the preregistered description of 28 rows in 23 files; this remains secondary."
  - "Comparator test 1 used synthetic rewrites of three scientific-gold problems rather than 20 distinct correct submissions."
  - "Test 6 ran after the production candidate scan rather than before it."
  - "The census used table-based, templated adjudication rather than individual free-text case reviews."
  - "The execution-time candidate grammar additionally accepts underscore separators and retains both merged and split numeric readings."
  - "The secondary utility reproduction omits input-token costs."
```