E-0132 (CONFFLOOR, the stored Euler confidence diagnostic) should return for redesign, with its results retained as exploratory summaries. The reported aggregates agree with the supplied analysis records, but the experiment changed its final-message definition and continued after a preregistered feasibility failure. Those issues prevent accepting its claimed correlation win. [OBS:experiment/exec_report.md] [OBS:experiment/prereg.md] [INFER]

I reviewed the implementation and stored outputs without executing experiment code or producing new measurements. Original token-level inputs and the corrected-label audit were not included, so source-to-result verification remains incomplete. [OBS:experiment/code/conffloor.py] [OBS:experiment/results/]

**Blocking findings**

- **The failed feasibility gate was not enforced.** The preregistration explicitly sends a failed G0 eligibility gate to “infeasible as designed” and redesign. The stored result has 29 eligible problems against the required 31, but code lines 399–403 still release the within-cell correlation endpoint as eligible for a win. This changes the conclusion from infeasible to potentially supporting C-0089 (conditional separation of call count and confidence). Preserve descriptive results, suppress claim decisions, and resolve global versus endpoint-specific feasibility in a new preregistration. [OBS:experiment/prereg.md:152] [OBS:experiment/results/sanity_prerun.json] [OBS:experiment/code/conffloor.py:399]

- **The final-message measurement and its validation target differ.** Code lines 226–240 select the last final-channel message anywhere in an attempt, whereas the preregistration specifies the last request. The executor reports that the registered definition produces no eligible right–wrong pairs. Moreover, lines 258–267 test a separate text-splitting procedure only on last-request messages; that test does not validate the earlier-message token selection used for submitted attempts. This changes the final-message population and the confidence values entering the correlation endpoint. A redesigned protocol must define the intended message, its relationship to the scored answer, and a sanity test of the actual token/log-probability extraction across submission strata. [OBS:experiment/prereg.md:115] [OBS:experiment/exec_report.md] [OBS:experiment/code/conffloor.py:226] [OBS:experiment/code/conffloor.py:258]

- **The claimed correlation win omits a registered condition.** C-0089 requires both correlation equivalence and the predicted marginal signs: correct attempts use more calls, and wrong attempts have higher confidence. The implementation emits the correlation bound without evaluating those marginal conditions. The reported interval, approximately −0.044 to 0.093 across 141 cells in one bank with three dependent seeds, therefore establishes only the numerical equivalence condition under the altered extraction. Report the marginal contrasts before any support decision; a small pooled linear correlation alone does not exclude shared latent structure. [OBS:experiment/prereg.md:100] [OBS:experiment/prereg.md:159] [OBS:experiment/code/conffloor.py:353] [OBS:experiment/results/analysis.json] [INFER]

**Other audit results**

The floor fixtures, problem-weighted pair construction, problem-clustered bootstrap, and absolute-correlation interval transformation are consistent with their stated calculations on code inspection. The full-run log records passing sanity flags, but the extraction limitation above prevents treating “seven tests passed” as validation of the implemented measurement. [OBS:experiment/code/conffloor.py] [OBS:experiment/results/logs_txt/20261204-031035_0aa59b_nlp_e0132_full.txt]

Both CPU executions have matching job records and retained text logs, although the logs reside in `logs_txt/` rather than the recorded `.log` locations. No figure manifest or result figures were supplied. No outside-experiment changes were reported; the snapshot cannot independently establish their absence. [OBS:experiment/results/jobs.jsonl] [OBS:experiment/results/logs_txt/] [OBS:experiment/exec_stdout.md]

This diagnostic runs no answering policy, so it establishes neither an accuracy–tokens improvement nor a utility improvement. The shorter-attempt baseline was not measured alongside confidence, and the exact structural-share decomposition was omitted; neither omission warrants a separate rerun while the feasibility and measurement design remain unresolved. [OBS:experiment/prereg.md] [OBS:experiment/results/analysis.json] [INFER]

```verdict
pass: false
redesign: true
redesign_reason: "The registered last-request final-message definition yields no eligible right–wrong pairs according to the executor, and the implemented replacement still fails G0. A new preregistration must define the measured message and its relationship to the scored answer, validate the actual token extraction, resolve global versus endpoint-specific feasibility, and require the marginal-sign conditions before a correlation-based support decision."
blocking:
  - "experiment/prereg.md:152 requires redesign after G0 failure, but experiment/code/conffloor.py:399–403 releases the correlation win despite 29 eligible problems versus the required 31. Enforcing the rule changes the experiment from claim-eligible to infeasible."
  - "experiment/code/conffloor.py:226–240 replaces last-request final-message confidence with confidence from the last final-channel message anywhere in the attempt. The test at lines 258–267 validates a different extraction on last-request cases only. The replacement changes the measured population and can change the correlation bound and its claimed win."
  - "experiment/prereg.md:100 and :159 require predicted marginal signs as well as correlation equivalence for C-0089, but experiment/code/conffloor.py:353–355 and :403 evaluate only correlation equivalence. The missing contrasts can change whether C-0089 qualifies for support."
nonblocking:
  - "Both measured CPU jobs have matching jobs.jsonl records and retained text logs, but the recorded log filenames do not match the supplied logs_txt locations."
  - "Original token-level inputs, the imported loader, tokenizer, and corrected-label audit are absent from the supplied snapshot, limiting independent source-to-result verification."
  - "Failed-gate endpoints use uninformative bounds instead of registered null values; these bounds prevent the listed endpoint thresholds from firing but do not implement the global G0 stop."
  - "The shorter-attempt comparator and exact structural-share decomposition were omitted; no superiority or structural-decomposition conclusion is justified."
  - "The one-item job used an earlier revision with a failed extraction-test flag and a NaN summary; the full-run log records corrected summaries."
  - "No result figures were supplied, and reported absence of outside-experiment changes cannot be independently verified from this snapshot."
prereg_deviations:
  - "Final-message extraction uses the last final-channel message anywhere in the attempt instead of the last request."
  - "Extraction validation samples only attempts with a final message in the last request and does not test the implemented token-selection path."
  - "G0 failure does not stop claim-level evaluation."
  - "Gate calculations occur after endpoint calculation; G2 and G3 use observed confidence outcomes rather than only bank structure and labels."
  - "The terminal endpoint is exported without an explicit rate-gate or sanity-pass guard, although neither terminal threshold fires in the stored results."
  - "Failed-gate metrics contain sentinel bounds rather than null values."
  - "The correlation decision omits the registered marginal-sign conditions."
  - "The exact structural-share decomposition and measured shorter-attempt comparator are absent."
  - "Token extraction adds bank_http.jsonl and a tokenizer dependency instead of relying solely on the listed detokenized input."
  - "The one-item and full executions used different script revisions."
```