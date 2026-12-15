E-0138 (the stored-proof effort-sizing and census experiment) **passes re-audit with caveats**: both previously blocking variance errors are repaired, and stored tests now exercise the affected production paths. [OBS:experiment/code/effort_size.py] [OBS:experiment/results/design.json] The corrected results still do not support an affordable confirmation against one high-effort attempt, while the census comparison remains imprecise rather than demonstrating inferiority. [INFER]

**Resolution of the previous blockers**

- **Two-attempt policies:** `effort_size.py:113` now estimates between-problem variance from covariance between disjoint high-attempt halves paired with different medium attempts. It separately estimates the variance of one future policy run, eliminating the incompatible all-pairs subtraction. This resolves the earlier defect under conditionally independent, exchangeable attempts; disjoint records alone do not establish that assumption. [OBS:experiment/code/effort_size.py] [INFER]
- **Randomized mixture:** `effort_size.py:78` now includes policy-choice variance, using disjoint-half products to estimate the squared component-mean difference. Mixture-mean estimation variance is stored separately and does not enter sizing. This resolves the earlier defect for the actual zero-versus-single-attempt mixture. [OBS:experiment/code/effort_size.py]
- **Production validation:** The stored test covers restart, shortest-of-two, single-attempt and mixture policies across two synthetic populations of 30 problems, with 150 replications per population and policy. Component errors satisfy the ±25% criterion; the largest reported absolute error is approximately 19%. The full-run job and corresponding log record successful completion. [OBS:experiment/results/design.json] [OBS:experiment/results/jobs.jsonl]

**Corrected results**

On 30 development problems with four high-effort and two medium-effort attempts per problem, the primary contrast standard deviation is 46.291 utility units. The stored components reconcile with
\[
s_D=\sqrt{344.578+1214.580+1167.397/2},
\]
and the required sample sizes follow the registered formula: approximately 4,200 problems at true effect zero and 1,004 at +2.09 utility units. These agree with the regenerated metrics and correction report. [OBS:experiment/results/design.json] [OBS:experiment/results/metrics.json]

No candidate design is affordable at true effect zero. At +2.09, affordability depends on the cost convention: the correction report distinguishes comparator-specific tokens from the preregistered high-effort token allowance. These weaker-comparator opportunities do not establish feasibility against the strongest baseline. [OBS:experiment/results/design.json] [INFER]

The census-labelled medium-minus-high contrast remains −0.408 utility units, with a 90% interval of approximately [−9.6, +7.6]. The interval crosses the −2 boundary, so the result remains imprecise. [OBS:experiment/results/design.json]

I inspected code and stored evidence without executing experiment code or assigning labels.

```verdict
pass: true
redesign: false
redesign_reason: ""
blocking: []
nonblocking:
  - "experiment/code/effort_size.py:113 describes the disjoint-half covariance identity too broadly. The identity requires conditionally independent, exchangeable attempt errors; disjoint records alone are insufficient. State that assumption explicitly and retain development-only interpretation."
  - "experiment/figures/prediction-1.svg:12 and prediction-2.svg:12 retain pre-fix values rather than the regenerated metrics. Refresh or retire these thumbnails. Their threshold directions remain unchanged, so this is a presentation caveat rather than a numerical decision blocker. No results/figures.yaml or generating script was supplied."
  - "experiment/results/jobs.jsonl records the repaired analysis and packet jobs, and their logs exist in the original experiment directory. The repaired analysis row lacks job-time provenance and input fingerprints; census reader invocations have agent identifiers and output paths but no matching job records. Those reader executions remain unverifiable under the job-ledger requirement."
  - "experiment/results/design.json explicitly records the failed literal stage-zero gate. The correction report withdraws the earlier pass assertion; audit acceptance does not make execution conformant with that stop condition."
  - "The census combines 35 earlier binary labels with 97 new four-category labels. Borderline sensitivity applies only to the newer labels, and neither reading pass supplies adjudicated truth."
  - "experiment/code/effort_size.py:422 stores the 90th bootstrap percentile under an ub80 name. Clarify that this is the upper endpoint of a central 80% interval, not a one-sided 80% bound; point-based decisions are unaffected."
  - "The absence of changes outside the experiment directory remains executor-reported rather than independently established."
prereg_deviations:
  - "Execution continued despite old-parser and repaired-parser acceptance counts of 43 and 44 rather than the registered 44 and 45."
  - "The census used 97 new labels and 35 earlier labels, covering 72 completed high-effort proofs in rounds zero through three, rather than the preregistered counts."
  - "The implementation imports the earlier policy module read-only rather than copying its functions into the experiment."
  - "Comparator-specific token costs supplement the preregistered fixed high-effort token allowance; both versions are now reported."
  - "Additional production-path simulations supplement the original registered known-answer test."
```