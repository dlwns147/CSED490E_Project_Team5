E-0195, the source-guard veto screen for geometry translations, passes audit for the implemented rules on the fixed panel. In one deterministic CPU run, the veto added 1 catch among 25 wrong-but-true translations beyond the 6 caught by ordinary vacuity screens. It vetoed 0 of 40 references, left 0 targets unresolved, and passed all 3 fixtures. [OBS:audit_packet.md]

The registered stopping criterion for C-0348, the hypothesis that source guards add usable reach beyond vacuity screening, was fewer than 3 fires plus unresolved targets. The observed count was 1, so the criterion was met. The result supports dropping this implementation from replay consideration. The reach of a broader guard extractor remains open. [OBS:experiment/prereg.md] [OBS:experiment/results/metrics.json] [INFER]

### Verification

- The sole catch, G40-96d88c8479, reverses the roles of the interior points and endpoints in two strict betweenness relations. The raw row records a certified model for the candidate premises and unsatisfiability on both solver routes after adding the source guards. The source text explicitly puts D between A and B and E between A and C. [OBS:experiment/results/raw/shard_5.jsonl] [OBS:experiment/results/guards.json]
- The smoke logs and full-run rows show the planted collinear case firing, the consistent control admitting a certified model that satisfies the guard, and the distinctness guard being discarded as entailed. The engine’s recomputation from the per-unit scoring rows agrees with all registered counts. The published figure agrees with the screen totals and displays the baselines on the same panels. [OBS:experiment/results/logs_txt/20261205-133127_547cd4_e0195_smoke.txt] [OBS:audit_packet.md] [OBS:experiment/results/figures/screens.png]
- The stored-order replay has 35 faithful first survivors out of 40 theorems at 2,779.3 mean prompt-plus-output tokens per theorem, both with and without the guard on top of the countermodel and vacuity screens. The countermodel alone has 34 of 40 at 2,503.8 mean tokens. The guard added zero model tokens. The paired faithfulness differences are all zero in this replay, leaving no empirical basis for a fresh-run minimum detectable effect. [OBS:experiment/results/summary.json] [INFER]

```verdict
pass: true
redesign: false
redesign_reason: ""
blocking: []
nonblocking:
  - "The executor fixed five extraction rules in experiment/code/extract_guards.py:26 and dropped guards with undeclared point names in experiment/code/guard_veto.py:163. The two affected target rows are copies of the prompt example and omit interior points that can be placed on the required open segments. The observed stopping criterion applies to the implemented rules. The report should describe certified models as satisfying the extracted active guards and reserve claims about broader guard coverage for a separately specified extractor."
  - "The replay analysis at experiment/code/analyze.py:193 defines changed theorems by changes in the binary faithfulness label. Report candidate identity changes separately from faithfulness discordance. The stored row for the theorem containing the sole veto has the same survivor index in all arms, and the registered decision uses panel counts."
  - "The job ledger at experiment/results/jobs.jsonl points to .log files. The audit bundle supplies the matching named stdout copies under experiment/results/logs_txt with job markers. The copied prover hashes match the job-time upstream fingerprints, but the upstream label rows and source audit are unavailable in this bundle for independent inspection. Preserve those inputs and resolve log paths directly in future audit bundles."
  - "The budget line in experiment/exec_report.md reports 366 seconds of measured job time and zero GPU-hours. The 356 solver CPU-seconds are a separate quantity. Keep the two time measures separately labelled."
prereg_deviations:
  - "The run included 74 secondary statements beyond the 25 registered targets and 40 references. The analysis kept the secondary statements out of the registered decision counts."
  - "The smoke check added one reference to the two target cases and three fixtures so the false-veto metric had an observed reference row."
  - "The executor specified the five extraction rules, the unmapped-point policy, the route order for entailment, and the stored-order replay scoring details where the preregistration left those choices open."
  - "The metric export scales per-unit indicators by the panel size so the exporter mean recovers the registered count. The raw binary indicators are also retained."
```