E-0148, the cross-seed plurality diagnostic, passes audit for its selected-panel comparison. Across seven MathConstruct instances with a cross-fold match, matched answers were 1.7 percentage points more accurate than all published answers in the same scoring fold, with a reported 95% bootstrap interval of −2.9 to +5.9 points. The upper endpoint falls below the preregistered 10-point threshold, which selects the “no material lift on these problems” row for C-0265, the hypothesis that plurality agreement adds correctness signal beyond publication. The selected panel and sparse matches limit that conclusion to the observed instances and grading policy. [OBS:experiment/prereg.md] [OBS:experiment/results/analysis.json] [INFER]

### Audit checks

- **Implementation and baseline.** The code forms the plurality from the opposite seed fold, applies the prescribed string normalization and SHA-256 tie-break, and subtracts accuracy among all publishers in the scoring fold. This is the expected precision of rewarding the same number of publishers uniformly at random. Both arms use the same stored generations, and correctness enters only during offline scoring. [OBS:experiment/code/plur.py:9] [OBS:experiment/code/plur.py:33]
- **Results and sanity test.** The USAMO 2006 Problem 4 instance reproduces the stored −10-point lift from the two scoring-fold comparisons. The six published answers on the International Mathematical Olympiad shortlist rook-placement instance are all graded correct, so the matched subset has zero lift. The per-instance output, metric file and job log agree on the primary result. The logged sanity test produced +31.8 points with planted agreement across seven instances and averaged +0.17 points across 300 within-fold label permutations, meeting the stated criteria. [OBS:experiment/results/attempts.jsonl:11] [OBS:experiment/results/attempts.jsonl:190] [OBS:experiment/results/per_unit.jsonl] [OBS:experiment/results/metrics.json] [OBS:experiment/results/logs_txt/plur_job.txt]
- **Execution and traces.** The job record identifies one successful 69.5-second Slurm CPU run using zero GPU-hours. Its named log in the source job directory matches the exported log. The log records 198 publications and 314 length stops across 512 stored attempts. Reported token means and mean token log probabilities describe those attempts. The experiment evaluates a reward signal and has no deployed policy whose end-to-end utility can be estimated. The audited script writes its outputs inside the experiment directory, and no figure was submitted. [OBS:experiment/results/jobs.jsonl] [OBS:experiment/results/logs_txt/plur_job.txt] [OBS:experiment/code/plur.py:107]

```verdict
pass: true
redesign: false
redesign_reason: ""
blocking: []
nonblocking:
  - >-
    experiment/code/plur.py:31 and :58 resample parameterized instance IDs.
    Two contributing instances use the same 2021 Junior Balkan Mathematical Olympiad
    board-coloring template with different parameters. Describe the reported interval
    as instance-clustered for this selected panel and reserve family-level inference
    for a family-clustered design. [OBS:experiment/results/per_unit.jsonl:15] [INFER]
  - >-
    experiment/code/plur.py:104 clips audit excerpts to 200 characters, so
    experiment/exec_stdout.md:11 cannot cite a clipped excerpt as evidence that the
    model itself truncated the answer. The executor should cite the full stored box
    when assigning that failure reason. In addition, the shared USAMO 2006 Problem 4
    checker at problem_2006_4.py:47–52 tests sum–product equality while omitting the
    target value, positivity and minimum length. The stored accepted answer uses
    positive integers with product 70, so the omitted conditions do not show a
    wrong accepted label on the reviewed row. Record the shared-checker limitation
    and retain checker diagnostics when reviewing cached labels.
    [OBS:experiment/results/attempts.jsonl:192] [OBS:experiment/code/plur.py:104]
  - >-
    experiment/results/jobs.jsonl fingerprints generation inputs but does not show
    a job-time fingerprint for the compact correctness-label table read by
    experiment/code/plur.py:14. Include that table in the provenance for future
    runs. [OBS:experiment/results/jobs.jsonl]
  - >-
    experiment/exec_stdout.md:30 attributes the entire pooled accuracy gap to
    problem mix. The pooled comparison is confounded by problem mix, and the
    within-fold comparison separately estimates a small lift. The report should
    avoid attributing the entire gap without a decomposition. The generated
    experiment/poc.md:3–13 also retains a stale run status and reverses the locked
    prediction direction. Refresh it from the locked preregistration and recorded
    result. [OBS:experiment/exec_stdout.md:30] [OBS:experiment/poc.md:13] [INFER]
prereg_deviations:
  - >-
    The offline-grading pseudocode describes grading as part of the workflow.
    The measured job reuses cached validated-reader and original-reader grades
    keyed by problem and seed. The upstream compaction code applies those readers
    to the corresponding stored transcripts. Report cached grading explicitly.
    [OBS:experiment/prereg.md:50] [OBS:experiment/code/plur.py:14]
```