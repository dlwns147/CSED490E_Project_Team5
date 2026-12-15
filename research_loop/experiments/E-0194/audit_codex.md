E-0194 (the geometry translation grader audit) reproduced the registered counts in one solver run on 25 selected translations. The queries classified 2 as equivalent, separated 13 by certified witnesses, and left 10 unresolved. Both planted fixtures passed, and neither the win nor the kill threshold was met. The run is auditable, but the registered definition of equivalence cannot establish the source faithfulness required for regrading, so the experiment needs redesign. [OBS:experiment/results/raw/audit.jsonl] [OBS:experiment/results/metrics.json] [INFER]

### Blocking finding

The conclusion query in `experiment/code/audit_equiv.py:26–34` looks for disagreement only where both sets of hypotheses hold. If the hypotheses agree and entail both conclusions, the query returns no witness even when the candidate answers a different question. Both translations counted as equivalent illustrate this problem. They replace the reference’s equality of the base angles of an isosceles triangle with an angle identity that already holds without the hypotheses. This affects both the certified-equivalent count and the equivalent-plus-unresolved count used to decide C-0349 (the hypothesis that faithful restatements were marked wrong). The implementation follows the preregistration, so rerunning it would preserve the defect. [OBS:experiment/prereg.md] [OBS:experiment/results/raw/audit.jsonl] [INFER]

### Execution checks

- The frozen target IDs match the 25 proved rows from E-0187 (the earlier real-arithmetic prover test). Each comparison uses the candidate and reference on the same distinct-point domain and under the same solver settings. The smoke and full jobs both exited successfully. The full job took 369 wall-clock seconds and used zero GPU-hours and zero model tokens. The plotted counts agree with the raw statuses and the engine’s recomputation. [OBS:experiment/results/units.jsonl] [OBS:experiment/results/jobs.jsonl] [OBS:experiment/results/figures.yaml] [OBS:audit_packet.md]
- The report says that both solver routes timed out on the conclusion query for G37-00cc699b6d (a candidate that changes which angles are compared). The raw trace shows that route A timed out after retrying and route B returned unsatisfiable on its first attempt. The registered rule still leaves the row unresolved because it requires both routes to return unsatisfiable. [OBS:experiment/exec_report.md] [OBS:experiment/results/raw/audit.jsonl]
- The 10 unresolved rows include nine point-name mismatches and one solver timeout. Under the registered query, the possible count spans 2 to 12, crossing the threshold of 5 cases. That is inconclusive for the selected panel. The preregistration’s binomial minimum detectable effect does not describe this fixed panel’s uncertainty from unresolved cases. [OBS:experiment/prereg.md] [OBS:experiment/results/summary.json] [INFER]

```verdict
pass: false
redesign: true
redesign_reason: "Preregister a source-faithfulness criterion that checks hypothesis equivalence and compares conclusions on a domain defined by the source-licensed point roles and predicate-definedness conditions, without conditioning on the theorem's substantive hypotheses. Freeze the allowed point mappings before inspecting solver outcomes. Add a negative fixture with unchanged hypotheses and a different conclusion that is also entailed, alongside the existing restatement and point-role fixtures."
blocking:
  - "experiment/code/audit_equiv.py:26–34 implements the registered conclusion query on the intersection of the two hypothesis sets. That query accepts the two G04 candidates that replace the source's base-angle equality with a trivial angle identity. A source-faithfulness test could change both decision counts and the regrading conclusion, so the query and fixture gate need a new preregistration."
nonblocking:
  - "experiment/exec_report.md:56 misstates the G37 conclusion-query trace. Route A timed out after retrying, and route B returned unsatisfiable on its first attempt. Correct the report. The registered unresolved status is unchanged."
  - "experiment/prereg.md:12 gives a binomial minimum detectable effect for a fixed selected panel. Interpret the registered outcome using the unresolved-case bounds on the count."
prereg_deviations:
  - "The executor supplied concrete texts for the two specified fixtures because the preregistration gave their intended transformations only. Both fixtures passed in the smoke and full runs."
  - "The implementation matches declared point names by set membership, so the G31 candidate with reordered declarations uses the identity mapping. Point identities are preserved."
  - "The per-unit export scales each indicator by the corresponding panel size so the engine's unit mean recovers the registered count. The unscaled indicator is retained."
```