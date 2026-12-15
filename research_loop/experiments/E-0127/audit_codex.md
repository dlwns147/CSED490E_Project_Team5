E-0127 (the within-problem test of length-dependent proof-grader error) does **not pass**: its recorded power checks require redesign, and its generated summary incorrectly presents an underpowered result as a successful kill. [OBS:experiment/results/feasibility.json] [OBS:experiment/poc.md] A retained proof/label inconsistency also prevents interpreting the reported contrasts as validated grader-error measurements. [OBS:experiment/results/fresh_sample.json.head_tail.txt] I reviewed code and existing records without running experiments or assigning new proof labels.

### Blocking findings

**1. The failed power gate requires redesign, not another execution round.**  
The preregistration requires redesign when any decision contrast has a minimum detectable effect (MDE) above 10 percentage points. Recorded MDEs are 12.68 points for the within-generator contrast and 14.09 points for the fresh threshold interaction. Nevertheless, `lengrade.py:354–360` merely records feasibility, and `e0127_lane.sh:8–13` starts the server and judgments without enforcing it. [OBS:experiment/prereg.md:75] [OBS:experiment/results/feasibility.json] [OBS:experiment/code/lengrade.py:354] [OBS:experiment/code/e0127_lane.sh:8]

This changes the registered outcome from “underpowered; redesign” to a completed comparison. Preserve the fresh results as exploratory, and preregister a feasible population/sample design whose decision-bearing contrasts pass the power gate before generation. Changing report wording cannot make the existing design pass that gate. [INFER]

**2. The decision display converts an exploratory threshold crossing into a conclusion.**  
`poc.md:36` labels the fresh threshold-interaction kill “met” and interprets it as “no threshold dependence.” This concerns C-0209, the hypothesis that acceptance-threshold choice changes the within-problem length gap. The metric writer exports its point estimate without enforcing feasibility, despite the failed MDE check. [OBS:experiment/poc.md:36] [OBS:experiment/code/lengrade.py:559] [OBS:experiment/results/feasibility.json]

Replace the decision annotation with “exploratory estimate; underpowered; hypothesis unresolved,” and prevent the corresponding prediction display from implying falsification. This correction changes the conclusion attached to the reported 0.67-percentage-point interaction. [INFER]

**3. Proof/label integrity is unresolved at a decision-bearing input.**  
The retained sample contains `S3|matharena_hmmt/hmmt_feb_2025_14|2`, labelled `1` and assigned to the shortest stratum, whose proof text is a failure-to-solve notice. The matching raw judgment explicitly discusses that notice and records score 0/7. This is a concrete source-data inconsistency requiring investigation, not evidence that the judge mistakenly rejected a human-valid proof. [OBS:experiment/results/fresh_sample.json.head_tail.txt] [OBS:experiment/results/fresh_raw.jsonl.head_tail.txt:1]

`lengrade.py:119` uses these labels directly to define analysis classes, and `make_sample` uses them to select pairs. Resolving a label/text mismatch can therefore change common support, the stored false-accept metric, fresh interaction, and power calculations. The executor should trace this record to its original annotation and proof, audit source alignment on disagreements, and recompute affected quantities after documented corrections. I have not relabelled it or estimated the prevalence of the problem. [OBS:experiment/code/lengrade.py:119] [OBS:experiment/code/lengrade.py:284] [INFER]

### Checks and nonblocking caveats

- The primary estimates agree across the final analysis files, metrics, and execution logs. The code computes equal-weight within-problem contrasts and bootstraps problems; the fresh thresholds use the same judgments. These checks support arithmetic consistency, not label validity. [OBS:experiment/code/lengrade.py:123] [OBS:experiment/code/lengrade.py:528] [OBS:experiment/results/metrics.json]
- Stored known-answer tests report passing planted-gap, permutation-null, join, and parser-unit checks. The original fresh parser failed its 95% criterion; the post-run fallback reports 100% coverage, with original-parser sensitivity retained. Coverage alone does not validate every fallback interpretation. [OBS:experiment/results/kat.json] [OBS:experiment/results/fresh_analysis.json] [OBS:experiment/results/fresh_analysis_v1.json]
- Reported corpus sizes are inconsistent with saved outputs: `stored.json` records 3,262 items and 660 total problems, including 13 excluded problems. The report instead states 3,496 items and 660 eligible problems out of 673. Its “8 proofs each” generator-cell description also conflicts with the saved cell-size histogram. Correct these descriptive counts; they do not themselves demonstrate an estimator error. [OBS:experiment/results/stored.json] [OBS:experiment/exec_report.md:3] [OBS:experiment/exec_report.md:14]
- Execution jobs have matching retained text logs, although the bundle places them under `results/logs_txt/` rather than the recorded `.log` paths. The GPU record reports 0.171742 GPU-hours; cleanup appears in the lane log. [OBS:experiment/results/jobs.jsonl] [OBS:experiment/results/logs_txt/20261204-023522_1b1321_e0127.txt]
- The two analysis figures visually match their source summaries. Mean output tokens cannot establish truncation risk; use the recorded finish reasons for that claim. Stored finish reasons and requested limits are unavailable, and fresh requests do not retain logits. [OBS:experiment/code/figs.py] [OBS:experiment/results/fresh_analysis.json] [OBS:experiment/code/lengrade.py:436]
- No method comparison is performed, so omitting accuracy–utility frontier results conforms to this diagnostic preregistration. The executor reports no changes outside the experiment; the supplied bundle does not independently establish a workspace-wide diff. [OBS:experiment/prereg.md:70] [OBS:experiment/exec_stdout.md]

```verdict
pass: false
redesign: true
redesign_reason: "Redesign the decision-bearing sample and generator-overlap population so the preregistered power checks pass before fresh judging. Validate proof-to-label alignment before fixing that population. Preserve existing fresh judgments as exploratory, and do not convert their threshold crossings into claim decisions."
blocking:
  - "The recorded within-generator and fresh-interaction MDEs exceed the registered 10-percentage-point gate, but lengrade.py:354-360 and e0127_lane.sh:8-13 do not enforce it. This changes the required outcome from underpowered/redesign to an executed comparison; a valid confirmatory continuation needs a new feasible design."
  - "experiment/poc.md:36 interprets the underpowered fresh interaction as kill met and no threshold dependence. Correct the decision display and feasibility handling in lengrade.py:559-563 so C-0209 remains unresolved."
  - "The sample record S3|matharena_hmmt/hmmt_feb_2025_14|2 pairs label 1 with a failure-to-solve notice. Labels enter analysis classes at lengrade.py:119 and sampling at lines 284-305, so source-alignment corrections could change both primary metrics and power. Trace the original annotation and proof, audit alignment, and recompute affected results."
nonblocking:
  - "Correct report population counts and generator-cell sizes against results/stored.json; the descriptive counts currently disagree."
  - "Retain the original-parser failure and post-run parser changes as explicit caveats; parser coverage does not alone establish semantic correctness."
  - "Recorded jobs have retained logs under results/logs_txt rather than the recorded log paths; repair the references without rerunning generation."
  - "Stored finish reasons and requested limits are unavailable, fresh logits are not retained, and mean completion tokens alone do not establish truncation risk."
  - "No outside-experiment changes are reported, but a workspace-wide change inventory was not available for independent verification."
prereg_deviations:
  - "Fresh judging proceeded after pre-run decision contrasts failed the power gate."
  - "The original fresh parser scored 94.4% of rows, below the registered 95% criterion; post-run parser revisions rescored saved responses."
  - "The planted-gap acceptance criterion was applied to the mean of 50 synthetic repetitions."
  - "Null-verdict handling uses resolved-row support and uniform reject/accept sensitivity assignments; these are not general worst-case bounds when missing verdicts occur in both length strata."
```