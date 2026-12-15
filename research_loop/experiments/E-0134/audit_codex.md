E-0134 (the repaired proof-grader length and generator-family diagnostic) passes audit for its scoped, descriptive results; I found no demonstrated defect requiring another execution. [INFER] The length result meets neither registered threshold, while the family ratio clears the lower threshold but does not establish the full bounded family-affinity hypothesis. [OBS:experiment/results/metrics.json] [OBS:experiment/prereg.md] This audit does not clear the grader on its own proofs or authorize claim promotion. [INFER]

### Results and implementation

I reviewed the submitted code and its imported estimators in E-0131 (the earlier diagnostic implementation) and E-0127 (the original length-estimation implementation), without executing analysis code or producing new measurements. The length estimator averages within-problem long-minus-short differences; the family estimator divides equal-weight, paired problem means; both bootstrap problems. The fixed-effects regression demeans within problems and includes generator indicators. These implementations match the registered estimators. [OBS:~/SJ/POSTECH/nlp/host/rloop/experiments/E-0131/code/lengrade2.py] [OBS:~/SJ/POSTECH/nlp/host/rloop/experiments/E-0127/code/lengrade.py]

For the single stored-verdict analysis:

| Target | Recorded result | Permitted interpretation |
|---|---|---|
| C-0111, length-dependent grader errors | Long-minus-short false-accept gap +2.59 percentage points, 95% interval −1.95 to +6.89, across 334 problems; adjusted slope +3.08 points per length doubling, interval +1.88 to +4.33 | Neither win nor kill. The sign reversal after excluding gemini also invokes the registered generator-confounding caveat. |
| C-0224, elevated but bounded OpenAI-family false acceptance | Ratio 2.69, 90% interval 2.09–3.55, across 339 paired problems | The lower-threshold metric passes; the predicted ratio below 2.5 is not established. |
| C-0217, reduced precision on the judge’s own proofs | Model-implied precision shortfall 0.079; sensitivity values 0.052–0.114 | A transfer calculation, not an own-proof measurement or a confidence interval incorporating all uncertainty. |

All table values are retained outputs from one analysis, with bootstrap uncertainty rather than independent generation replications. [OBS:experiment/results/stored.json]

The report, full-run log and `metrics.json` agree on the primary values. The displayed family rates agree arithmetically with the reported difference and ratio; the stored length interval and slope correctly produce composite metrics 0 and 99. Sampled per-proof records agree with the upstream verdict file. [OBS:experiment/results/stored.json] [OBS:experiment/results/metrics.json] [OBS:experiment/results/proofs_all.json] [OBS:~/SJ/POSTECH/nlp/host/rloop/experiments/E-0127/results/proofs.json]

The full-run known-answer counts meet their coded thresholds. All attempts have job records, and the original job logs remain accessible in the project directory. The successful one-item invocation was only a smoke test: its gates failed and were intentionally bypassed. No figures were supplied; model-training checks and compute-matched method baselines are inapplicable to this CPU-only diagnostic. [OBS:experiment/results/kat_gate.json] [OBS:experiment/results/jobs.jsonl] [OBS:experiment/results/logs_txt/20261204-031706_0029af_lg3one.txt]

```verdict
pass: true
redesign: false
redesign_reason: ""
blocking: []
nonblocking:
  - "The C-0224 family-affinity hypothesis includes a ratio below 2.5, but experiment/prereg.md encodes only the lower 1.5 threshold in its win metric. The observed ratio is 2.69 with a 90% interval of 2.09–3.55. Record the lower-threshold result without promoting the full bounded hypothesis. [OBS:experiment/prereg.md] [OBS:experiment/results/stored.json]"
  - "The length interval alone satisfies the registered equivalence bounds; the positive adjusted slope prevents the kill decision. The report should attribute the unresolved result to estimator disagreement and the generator-exclusion sign reversal, rather than interval width alone. [OBS:experiment/exec_report.md] [OBS:experiment/results/stored.json]"
  - "The precision calculation at experiment/code/lengrade3.py:237–253 holds inferred prevalence and sensitivity fixed while multiplying a pooled false-accept rate by a paired family ratio. Its endpoint values are conditional sensitivity calculations, not own-proof precision bounds. Preserve that qualification and leave C-0217 unresolved. [OBS:experiment/code/lengrade3.py]"
  - "The passing simulations support coverage under the tested synthetic distributions; they do not prove that the earlier failure had only one cause or validate coverage for every real-data distribution. Narrow the causal wording in experiment/exec_report.md accordingly. [OBS:experiment/exec_report.md]"
  - "The join at experiment/code/lengrade3.py:96–101 collapses keys before checking coverage, so it does not independently certify uniqueness. Add explicit source-row uniqueness assertions during future maintenance; no duplicate-induced numerical error was demonstrated in this audit. [OBS:experiment/code/lengrade3.py]"
  - "The retained analysis provides null rates and length sensitivity bounds, but omits family worst-case unresolved-verdict bounds and detailed logits, finish reasons and truncation evidence. Limit conclusions to the stored verdicts. No new model calls or method-cost claim occurred. [OBS:experiment/code/lengrade3.py] [OBS:experiment/results/stored.json]"
  - "The generated poc.md remains marked not run and displays incorrect inequality directions. Refresh it from the completed outputs before using it as a result summary; the audited metrics and execution report remain the authoritative numerical records. [OBS:experiment/poc.md]"
prereg_deviations:
  - "Null-permutation intervals use 1,000 bootstrap draws; the executor reports this reduction from 2,000. Primary analysis intervals retain 2,000 draws. [OBS:experiment/code/lengrade3.py]"
  - "The descriptive power curve omits the fixed-effects slope requirement, so its firing rates describe interval-only rules rather than the complete composite decisions. [OBS:experiment/code/lengrade3.py]"
  - "Verdict-bearing records are loaded before the synthetic gates for join checks, and the one-item smoke test proceeds despite failed gates. The full-run synthetic statistics do not use stored verdict outcomes before the gate passes. [OBS:experiment/code/lengrade3.py]"
```