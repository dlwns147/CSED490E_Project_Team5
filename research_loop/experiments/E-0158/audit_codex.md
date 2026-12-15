E-0158, the benchmark supply check for problems that require computing a value before choosing between two mathematical obligations, **passes re-audit**. The corrected run pools both MAMO subsets and records zero eligible and zero unresolved cases among 338 sampled problem clusters, with 227 readings reused and 111 newly recorded. The resulting decision is `panel_ready = 0` and `panel_ruled_out = 1` for the five screened sources under the registered eligibility rule. [OBS:experiment/exec_stdout.md] [OBS:experiment/results/readings.jsonl] [OBS:experiment/results/metrics.json]

### Prior blockers

- **MAMO is now one decision population.** The loader pools both subsets before deduplication, split assignment, and sampling. The finalizer applies the registered correction across ten bounds, covering two splits for each of five benchmarks. The merged MAMO evaluation sample has zero recorded eligible or unresolved cases in 60 draws from 676 clusters. Its upper bound of 54 eligible evaluation clusters falls below the required 90. The corrected finalization log, bounds, metrics, and indicator figures agree. [OBS:experiment/code/rv_supply.py] [OBS:experiment/code/rv_finalize.py] [OBS:experiment/results/logs_txt/20261204-233137_ae4df1_finalize2.txt] [OBS:experiment/results/bounds.json] [OBS:experiment/figures/prediction-1.svg] [OBS:experiment/figures/prediction-2.svg]
- **The operations-research split keeps inferred template groups together.** The loader assigns each group using one hash. Group membership comes from similarity between statements after removing numbers, so recovery of the original source templates remains unverified. This uncertainty cannot reverse the verdict by reassigning the same retained clusters. For MAMO, the simultaneous upper bounds across both splits sum to \(54+37\), below the \(90+10\) eligible clusters required. IndustryOR and OptMATH also fall below the combined requirement. [OBS:experiment/code/rv_supply.py] [OBS:experiment/exec_stdout.md] [OBS:experiment/results/bounds.json] [INFER]

### Verification and caveats

The four fix-round CPU jobs have matching log excerpts and successful registry entries, with zero GPU-hours. The numeric fixture passed at \(1/6\). The case fixtures compare labels hard-coded beside their expected results. The reading helpers can also fill in default negatives, so the stored reasons and executor report provide an incomplete record of individual full-statement judgments. [OBS:experiment/results/jobs.jsonl] [OBS:experiment/results/logs_txt/20261204-233140_bd5820_fixtures2.txt] [OBS:experiment/code/rv_finalize.py] [OBS:experiment/code/addnew.py] [OBS:experiment/code/addlab.py] [INFER]

The archived execution report still describes the original 420-row screen. The corrected 338-row account is in the executor’s final message. Screening time remains unreported, and the original real-record smoke exported 220 rows against the registered one or two. The supply decision warrants parking this panel design for the screened sources. C-0275, the hypothesis that revealing intermediate program results improves revision at matched token cost, remains untested. [OBS:experiment/exec_report.md] [OBS:experiment/exec_stdout.md] [OBS:experiment/results/logs_txt/20261204-232233_31d877_smoke2.txt] [OBS:experiment/prereg.md] [INFER]

```verdict
pass: true
redesign: false
redesign_reason: ""
blocking: []
nonblocking:
  - "The loader groups operations-research statements by number-masked text similarity. Original source-template membership remains unverified, but reassigning the same retained clusters cannot overturn the supply shortfall under the simultaneous bounds."
  - "The reading helpers can assign default negatives, so the archived ledger does not independently establish item-by-item full-statement review."
  - "The archived execution report describes the original 420-row screen. The executor's final message and corrected job logs document the 338-row screen used for this verdict."
prereg_deviations:
  - "The archived real-record smoke exported 220 rows against the registered one or two, and the case fixtures compare hard-coded assigned and expected labels."
  - "The secondary screening-time metric was omitted."
```