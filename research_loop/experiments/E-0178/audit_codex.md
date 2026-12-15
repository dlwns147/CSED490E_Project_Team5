I audited E-0178, the equal-CPU-budget comparison of boundary-stratified and ordinary countermodel sampling for plane-geometry translations. At a cap of 12 CPU seconds per run, boundary sampling and unfiltered ordinary sampling each certified witnesses for 41.3% of the 46 audited unfaithful translations across five seeds, versus 37.0% for ordinary sampling with a collinearity filter. [OBS:experiment/results/metrics.json] The audit fails because the headline comparison attributes a 4.35-percentage-point gain to reserving time for boundary draws, although removing the filter alone recovered both additional witnesses. The stored runs support a correction without new generation. [INFER]

## Blocking finding

The preregistration names ordinary constructive sampling as the strongest simple baseline and identifies the reserved boundary share as the manipulated variable. The implementation also changes which configurations are admissible. The ordinary arm rejects collinear triples unless explicitly permitted by a hypothesis, while the boundary arm lifts that filter on stratified draws. The stored runs show that unfiltered ordinary sampling finds both witnesses responsible for the headline gain, for the omitted noncollinearity conditions in the concyclicity and proportional-segments translations. [OBS:experiment/prereg.md] [OBS:experiment/code/geo_fragment.py:279] [OBS:experiment/results/rows_main_s0.jsonl]

Use the existing unfiltered ordinary arm for the primary comparison and retain the filtered comparison as a diagnostic. This changes the reported decision metric from +4.35 percentage points to 0 on the stored panel. Both point estimates fall below the registered 10-point kill threshold. The filtered comparison’s 95% paired interval runs from 0 to +10.9 points, so it cannot independently establish a gain below 10 points at that confidence level. Update the report, decision metrics and figure labels together. [OBS:experiment/results/summary.json] [INFER]

## Checks and caveats

- The known-answer fixture jobs ran. Boundary and unfiltered ordinary each found 40 of 40 planted witnesses, filtered ordinary found 0 of 40, and both registered display arms found 20 of 20 generic controls. The planted fixtures verify that the filter excludes the intended cases. Their result also exposes the tension between the preregistered fixture expectation and the strongest-baseline requirement. The fixture and main jobs were submitted together, so the records do not establish that the gate passed before the main runs launched. [OBS:experiment/results/summary.json] [OBS:experiment/results/jobs/submitted.jsonl]
- The stored metrics, raw witness examples and rendered figure agree for the comparisons checked. Main shard logs record 297 rows each. The two documented grading overrides address different conclusions that happen to be true under the same hypotheses and a circumcentre that need not lie on the integer grid. No false rejections were observed across 265 recorded runs per arm, including the 20 hand-verified candidates. [OBS:experiment/results/logs_txt/] [OBS:experiment/results/figures/found_rates.png] [OBS:experiment/inputs/audit.json] [OBS:experiment/results/summary.json]
- The bounded searches establish that no witness was found for 27 candidates. The report’s stronger claims of truth or countermodel nonexistence require proofs. The reference searches also hit enumeration caps. Describe the 19-candidate figure subgroup as candidates with a witness found by the recorded searches. [OBS:experiment/exec_report.md:21] [OBS:experiment/code/grid_oracle.py:12] [OBS:experiment/results/verify_refs_38_40.json]
- Job records have corresponding text logs in the supplied bundle, but the indexed `.log` paths, return codes and resource counters are unreliable. The reported generation totals of 515,801 completion tokens and 527,040 prompt tokens come from the five generation shards and exclude the separately logged generation smoke. The executor reports no changes outside the experiment directory, and the supplied snapshot lacks repository metadata for an independent scope check. [OBS:experiment/results/jobs.jsonl] [OBS:experiment/code/analyze.py:91] [OBS:experiment/exec_stdout.md]

```verdict
pass: false
redesign: false
redesign_reason: ""
blocking:
  - "The primary witness_found_rate contrast uses a collinearity-filtered ordinary baseline while boundary draws lift the filter (experiment/code/geo_fragment.py:319 and :337). Use the already measured unfiltered constructive sampler as the primary comparator and update the decision artifacts. The recorded gap changes from +4.35 percentage points to 0 across 46 candidates and five seeds."
nonblocking:
  - "The fixture and main sampler jobs were submitted together, so the expected pre-run fixture gate is unverified. The stored results confirm that the fixture passed against filtered ordinary sampling and failed its ordinary-arm expectation against unfiltered sampling."
  - "The executor report treats failure to find a witness as proof of truth or nonexistence. Report observed witness discovery and identify separately any candidates whose truth was proved."
  - "The bundle preserves corresponding text logs, but the job index points to unsupplied .log paths and contains unreliable return codes and resource counters. The reported token totals also exclude generation smoke."
  - "The supplied snapshot has no repository metadata to verify the executor's statement that no outside files changed."
prereg_deviations:
  - "Ordinary sampling added a collinearity filter to the primary baseline, and the unfiltered arm was treated as secondary."
  - "The unsupported inside-goal theorem G38 was replaced after initial generation. The replacement and discarded samples were retained in the generation accounting."
  - "Generation used 12 samples per theorem, compared with four in the preregistration pseudocode, and used a GPU despite the CPU-only wording for stage 1."
  - "Known-answer fixtures and main sampler shards were submitted together instead of documenting a passed fixture check before the full run."
  - "Lean was not run. The measured endpoint was countermodel discovery within the geometry fragment."
```