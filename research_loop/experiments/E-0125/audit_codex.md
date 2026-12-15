E-0125 (the completion-gated gpt-oss-20b-to-120b proof cascade) passes this re-audit: the previous blocking reporting error is fixed. The utility chart and results page now show the preregistered above-zero target as unmet, and the metrics writer preserves the zero reference needed to reproduce that comparison. [OBS:experiment/figures/prediction-2.svg] [OBS:experiment/poc.md] [OBS:experiment/code/pcasc.py]

The unchanged stored replay covers 30 problems, with two small-model and four large-model attempts per problem. At the primary 16,000-token cap, the cascade uses 48.15 thousand tokens versus 33.80 thousand for one large-model attempt; recorded accuracy is 33.3% versus 35.8%, and the utility difference is −9.68. Both win rows fail and the token-cost kill row is met; this remains a pilot replay result, with accuracy and utility conditional on recorded judge labels. [OBS:experiment/results/replay.json] [OBS:experiment/results/metrics.json]

```verdict
pass: true
redesign: false
redesign_reason: ""
blocking: []
nonblocking:
  - "The results page still says 'not run yet' at experiment/poc.md:3, and its method diagram at lines 11–18 depicts forced proof completion rather than the small-to-large cascade. Replace the stale status and diagram. The corrected prediction rows explicitly report both wins as unmet and the kill row as met, so these remaining presentation defects do not change the decision. [OBS:experiment/poc.md]"
  - "The prediction SVGs label stored aggregate statistics as 'mean' with 'n=1', although the experiment contains 30 problem clusters. Label the plotted values as aggregate decision statistics and the zero-valued comparator as a reference, rather than an empirical baseline observation. The displayed values and threshold directions are correct. [OBS:experiment/figures/prediction-1.svg] [OBS:experiment/figures/prediction-2.svg] [OBS:experiment/figures/prediction-3.svg] [OBS:experiment/figures/prediction-4.svg]"
  - "The execution report and repair message still describe the second GPU job record as missing, although results/jobs.jsonl contains its duration and GPU-hour record. Referenced job logs remain absent from results/jobs/ in the supplied bundle. Reconcile the reporting and retain the linked logs; these provenance caveats do not alter the repaired prediction statistics. [OBS:experiment/exec_report.md] [OBS:experiment/exec_stdout.md] [OBS:experiment/results/jobs.jsonl]"
  - "Lower-cap results retrospectively truncate requests generated at a 24,000-token cap; equivalence to actual lower-cap generation remains unestablished. Restrict the negative conclusion to the stored-bank replay and keep accuracy and utility conditional on recorded judge labels. The reporting repair supplies no new evidence about either limitation. [OBS:experiment/prereg.md] [OBS:previous_audit.md]"
prereg_deviations:
  - "The planted-effect configuration was revised before generation, and the first GPU lane failed and was rerun. Earlier test outputs were retained. [OBS:experiment/exec_report.md]"
  - "The one-item attempt was reused as an experimental attempt, with judging deferred to the later judge phase. [OBS:experiment/exec_report.md] [OBS:previous_audit.md]"
  - "The identity test used completion-gated accounting rather than the preregistration's unconditional sum-of-both wording, and the promised cost-matched large-model cap frontier was omitted. These previously recorded deviations remain unchanged by the reporting repair. [OBS:previous_audit.md] [OBS:experiment/prereg.md]"
```
