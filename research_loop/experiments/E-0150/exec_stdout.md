# E-0150 fix round 2 report (audit of the actual rule and rival outputs)

E-0150 (reminder-based abort rule replay on the stored E-0107 gpt-oss-120b Euler bank, 119 evaluation problems x 3 seeds) was sent back because the round-1 audit regraded full-run answers instead of the outputs the rival policies actually used, recorded no specification judgment, and left out the 38,000-token cap. This round audits the actual outputs. No label changed beyond the one already corrected (pe776 seed 151), so the registered metrics are unchanged and the kill rows remain met.

## What was run
- `code/e0150_audit2.py` (CPU jobs `audit2`, `audit2b`, 2 s each; `audit2` modelled non-aborted rule attempts at the 16k state by mistake, `audit2b` is the corrected run and the one reported). For every evaluation attempt and each of the five states (caps 8k, 12k, 16k, 24k and 38k = the kept full run) the stored final text of that exact state was re-extracted (last boxed), regraded against gold and compared with the label the analysis used: 1,785 states, plus the rule's own output (aborted = no answer; kept = full run). Disagreement sets versus the rule (rule aborts reminder attempts running at 16k, probability 1): cap 8k 52, cap 12k 27, cap 16k 15, cap 24k 8, cap 38k 3 (the lost-correct attempts), random abortion at 16k 15, abstain-all 172, RESTART 24 ordered pairs. Registered sample: all rows when at most 20, else 20 (seed 0); 201 outputs regraded (rule and rival). Output: `results/audit_actual_outputs.json`.
- Specification: `results/audit_specifications.json` stores the full statement, gold and gold form for the 71 distinct problems in the sampled disagreements (plus the 3 lost-correct problems). I read the closing sentences of all 71 and the whole format paragraphs of the float-answer problems. The requested answer forms (integer, modulo m, rounded to n places, significant digits, scientific notation) match the gold form in each; gold agreed with the independent solutions-file provenance for all 170 problems (E-0107 `gold_provenance.json`).

## Findings (factual)
- Of the sampled outputs, 0 have a stored label different from the regrade of the actual state text. Capped rival states that ended at the cap contain a boxed answer almost never: of 60 sampled capped length-limited outputs, 1 has any final text (pe980 seed 153 at 8,000 tokens) and it holds no boxed answer, so it is correctly incorrect; the later answer of that attempt belongs to the 38k state, which is graded separately.
- Across all 1,785 evaluation states, the only label differing from the strict regrade is pe776 seed 151 (`9.627509725002e+33` against gold `9.627509725002e33`): same number, exponent written with "+"; the statement gives its example format without "+". I kept it as correct (primary, as in round 1) and report the strict reading as a sensitivity: round-0 results (`analysis_round0.json`) are the strict reading, and the paired differences are identical to 1e-15 in both (all arms move by the same +0.28 points).
- Two numeric-equality flags are false positives (pe964 seed 152 `0.0000000000e+00` vs gold `4.7126135532e-29`; pe804, 15-digit integers that differ in digits): both are incorrect.
- The lost-correct events (pe946 s153, pe965 s151, pe967 s152) are submitted answers equal to gold; at the 16k cap their stored states have no final text.

## Registered metrics (unchanged; `results/metrics.json`, `analysis.json`)
Rule (16k, reminder) accuracy 0.482 at 10,461 mean generated tokens; matched random abortion 0.485 at the same tokens; cap 8k / 12k / 16k / 24k / 38k 0.336 / 0.406 / 0.440 / 0.476 / 0.490 at 6,157 / 8,061 / 9,305 / 10,309 / 10,592; RESTART 0.524 at 14,709; descriptive DeepConf-style stop 0.451 at 9,031 (3 seeds averaged per problem). Rule minus hull -0.0039 [-0.0133, +0.0036]; minus random -0.0033 [-0.0120, +0.0039]; with prefill -0.0029; loss test 1 of 119, p = 0.0162. Both kill rows met; win rows other than the loss test not met. EAT (entropy after a forced end of thinking) is not measurable on stored data. Break-even price: empty (rule beats the 8k-24k caps below about 3.2-3.7 points per 1k tokens, the 38k cap above 6.4, RESTART above 1.0).

0 GPU-h; jobs in `results/jobs.jsonl`, logs in `results/logs_txt/`; precheck passes.

```exec-report
status: done
gpu_h_used: 0.0
results_dir: experiments/E-0150/results
sanity_test_passed: true
smoke_passed: true
infeasible: false
deviations:
  - {what: "split hash, group-size rule, 0.05 abort grid", registered: "fixed hash of problem id; unspecified", ran: "sha256 rank; both reminder groups needed; 0.05 grid", affects_decision: false}
  - {what: "label correction", registered: "grader labels as stored", ran: "pe776 seed 151 relabelled correct (e+33 vs e33 formatting); strict reading kept as sensitivity with identical paired differences", affects_decision: false}
changed_files_outside_experiment: []
summary: "Audit of actual rule/rival outputs (201 sampled outputs, 1785 states regraded, 71 specifications read): no label errors beyond pe776 s151; registered metrics unchanged (rule - hull -0.0039 [-0.0133, +0.0036]); kill rows met"
```

~~~brief
**What changed.** The audit of E-0150 (reminder-based abort rule replay) now covers the actual outputs of the rule and of every rival, including the 38,000-token cap: no new grading or specification error was found.
**What was run.** On the 119 evaluation problems, every output used by the rule and by random abortion, the fixed caps, abstain-all and restart was re-extracted from the stored text of its own state and regraded against the gold answer: 201 sampled outputs, and all 1,785 capped states. The statements of the 71 sampled problems were checked against the requested answer form and the gold.
**Result.** Metrics are unchanged: rule 48.2% accuracy at 10,461 generated tokens against 48.5% for matched random abortion, 49.0% at 10,592 for the 38k cap and 52.4% at 14,709 for restart; rule minus mixtures -0.39 points (interval -1.33 to +0.36), minus random -0.33 points (-1.20 to +0.39), against a target of at least +2 points. Both kill rows are still met.
**Checks.** No sampled label differs from its regrade; the only label that differs from a strict reading is one scientific-notation formatting case (pe776, seed 151), kept as correct, and both readings give identical paired differences. Zero GPU hours.
**Caveats.** Specification checks are a read of the statements and gold forms, not a re-derivation of gold answers; replay is conditional on capped runs matching direct capped runs; Euler only, one model.
~~~
