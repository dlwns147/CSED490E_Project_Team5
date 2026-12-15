E-0122 (the any-position printed-gold scan) reports no literal gold-answer matches in 250 wrong attempts from one Euler bank containing 170 problems and three seeds; the final run log and stored summaries agree. [OBS:experiment/results/analysis.json] The audit does not pass because the registered bootstrap gives a misleading zero upper confidence bound, changing the decision about whether 2 percentage points of headroom are excluded. [INFER]

The final logged run passed the tokenizer fixtures, recovered all 10 planted answers, and found gold answers in 246 correct attempts against the registered floor of 138. [OBS:experiment/results/logs_txt/20261204-023010_958560_full2.txt] I inspected code, stored rows, source-event excerpts and execution logs without running experimental code or producing new measurements.

**Blocking finding — the uncertainty procedure cannot support the decision rule.** In `experiment/code/e0122_anyscan.py:140–143`, resampling an all-zero vector necessarily returns `[0, 0]`; lines 164–167 publish that upper endpoint as `h_hi`. This mechanically triggers the preregistered “below 0.02; no reader work” branch without establishing population exclusion. [OBS:experiment/code/e0122_anyscan.py] The already-stored alternative upper bound is 0.02147 for the probability of any hit per problem, which leaves the 2-point question unresolved. [OBS:experiment/results/post.json]

A defensible replacement can use \(X_i=\mathrm{mean}_j H_{ij}\) and \(Z_i=\mathbf1[X_i>0]\): since \(X_i\le Z_i\), a valid upper bound for \(E[Z_i]\) conservatively bounds \(h=E[X_i]\), under explicitly stated problem-sampling assumptions. [INFER] This requires revising the registered inference rule, not repeating the same scan. Preserve the zero observed count; distinguish that finite-bank result from population inference. The stored alternative bound remains below the exploratory 5-point threshold, but it does not justify closing the 2-point question. [INFER]

Other audit findings:

- Every listed execution has a job record and a corresponding transcript under `results/logs_txt/`; the referenced `.log` files are absent from the supplied `results/jobs/` directory. This is a packaging caveat, not evidence of an unrecorded run. [OBS:experiment/results/jobs.jsonl]
- The first full run continued with a failed fixture, but the corrected final run passed. Both full-run transcripts report identical primary statistics. Future execution should stop when sanity checks fail. [OBS:experiment/results/logs_txt/20261204-022954_8630a9_full.txt] [OBS:experiment/results/logs_txt/20261204-023010_958560_full2.txt]
- The shuffled control additionally excludes donors with the same gold value, whereas the preregistration requires only another problem. Document this altered control distribution; it cannot create a positive win when observed headroom is zero. [OBS:experiment/code/e0122_anyscan.py] [INFER]
- Correctness labels are inherited from the source bank; importing the grader supplies gold values but does not regrade attempts. Interpret results as conditional on those recorded labels. No deployable accuracy–tokens or utility improvement was tested. [OBS:experiment/code/e0122_anyscan.py]
- The prediction figure reproduces the invalid zero upper bound, while `poc.md` contains stale run status and an unrelated confidence-analysis diagram. Update these alongside the inference redesign. [OBS:experiment/poc.md] [OBS:experiment/figures/prediction-1.svg]

```verdict
pass: false
redesign: true
redesign_reason: "Revise the zero-event inference and decision rule before drawing population conclusions. Specify the problem-sampling assumptions and a boundary-valid conservative upper bound for problem-weighted headroom. Existing scan outputs can be retained; repeating the registered percentile bootstrap cannot repair its zero-event failure."
blocking:
  - "experiment/code/e0122_anyscan.py:140-167 publishes the degenerate zero-event percentile-bootstrap upper bound as h_hi, and experiment/figures/prediction-1.svg presents it as the decision statistic. This can incorrectly select the preregistered h_hi < 0.02 branch and close the reader question. Replace the population inference through a documented design revision and regenerate the decision-facing metrics and figure; the stored alternative bound of 0.02147 leaves 2 percentage points unresolved."
nonblocking:
  - "Job records have matching transcripts in results/logs_txt, but the referenced .log files are absent from the supplied results/jobs directory; align the archived paths."
  - "The first full run proceeded despite a failed fixture. The corrected final run passed and retained the same reported primary statistics; make sanity failures stop future execution."
  - "Correctness labels are inherited from the source bank rather than revalidated by this scan, so conclusions remain conditional on recorded benchmark labels."
  - "The shuffled control excludes other problems with identical gold values. Document that narrower control distribution; the observed zero headroom still cannot satisfy the positive win criterion."
  - "The stale status and unrelated diagram in experiment/poc.md should be corrected. The experiment measures hindsight headroom and does not establish a deployable accuracy, token-cost or utility gain."
prereg_deviations:
  - "The tokenizer grammar was tightened after the gold-bearing one-item check, rather than frozen before any gold value was read."
  - "The range fixture expectation was corrected after the first full run, and final result files were overwritten by a subsequent run; both full-run transcripts remain available."
  - "The shuffled-gold donor pool excludes identical gold values in addition to excluding the same problem."
  - "Exact zero-event bounds and substring near-miss analyses were added after the registered scan."
```