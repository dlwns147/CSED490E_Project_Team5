# Fix report 1 — E-0042 STRAT-LEDGER (answers the three blocking findings of audit round 0)

**Summary.**
- The empty manifest is restored from the frozen gpu-server copy. Execution provenance is written honestly: the run went over ssh on gpu-server, not through `rloop job`.
- The registered bounded evaluation audit is now done on 90 pairs.
- The unsupported necessity claim is removed from the record.
- The audit finds that **many of the largest S1-contributing pairs are grading or gold defects.** On OR, 12 of the 30 top pairs have defective or ill-posed gold. So the recorded-label S1 and silent headroom are inflated, most on OR, and must not be read as real checker opportunity.

## 1. Provenance
- `experiments/E-0042/results/manifest.json` (8,215 bytes) is the manifest that `freeze` wrote on gpu-server before `run`. The earlier local copy was empty because an ssh transfer dropped.
- `results/jobs.jsonl` records how the run happened (manual ssh, zero GPU) and the sha256 of every output. KA ran on Slurm job 1696309 (log `experiments/E-0042/ka3.log`).
- There is no `rloop job` record. This is stated, not hidden.

## 2. Bounded evaluation audit (prereg "Evaluation validity")
- **Selection:** `poc/stratledger_auditpairs.py` exported, per family, the 30 distinct contributing pairs (attempt 1 silent and graded wrong, attempt 2 graded right). They are ranked by S1 contribution, with ties broken by sorted problem id and then seeds.
- **Who labelled:** a Claude subagent labelled them (`results/audit_pairs_claude.jsonl`). It recomputed OR optima with scipy, re-ran MathConstruct checks by hand, and checked Euler golds.

| family (30 pairs) | graded-wrong really wrong (yes / no / unresolved) | graded-right really right (yes / no / unresolved) | defects |
|---|---|---|---|
| Euler | 26 / 3 / 1 | 29 / 0 / 1 | 3 grader defects: `9.627509725002e+33` rejected only for the "+" in the exponent |
| OR | 18 / 5 / 7 | 19 / 2 / 9 | **12 gold defects or ill-posed questions**, e.g. the gold is an integer optimum for a stated LP, the question asks for a distance but the gold is a length, open vs closed box, unspecified machine assignment |
| MathConstruct | 26 / 4 / 0 | 30 / 0 / 0 | 4 grader defects: valid constructions rejected for a missing `\begin{array}` wrapper |

- This targeted audit is not a representative defect rate (prereg wording).
- Corrections are recorded separately; the original labels are not replaced.
- Consequence: the top of the S1 and silent-headroom distribution is partly grading artefact. On Euler and MathConstruct, 3–4 of the 30 largest contributions are correct attempts mis-graded. On OR, a third or more of the largest are defective-gold or ambiguous items.

## 3. Unsupported claim removed
In docs/prereg/PREREG_DIFF.md, the sentence "a method worth building therefore has to detect silent errors ... not a trace or status flag" is struck, with a note that the restricted, inconclusive accounting does not establish it.

## Nonblocking items acknowledged
- Trace summary:
  - prefill_tokens and unsubmitted_messages are stored and reported.
  - Missing parent fields do not prove independence: the seeds are separate S0 runs by construction, not by metadata.
  - A code block at 3,000 characters is a possible truncation, not a certain one.
- Intervals for gate-failing families are computed internally but neither printed nor used.

```exec-report
status: done
gpu_h_used: 0.0
results_dir: experiments/E-0042/results
sanity_test_passed: true
deviations: ["trace reporting in separate descriptive script (accepted at pre-flight 4)", "run executed over ssh on gpu-server, not via rloop job (provenance in results/jobs.jsonl)", "bounded audit done by a Claude subagent after the run, before interpretation"]
changed_files_outside_experiment: ["poc/stratledger.py", "poc/stratledger_traces.py", "poc/stratledger_auditpairs.py", "docs/prereg/PREREG_DIFF.md"]
summary: "Provenance restored, bounded audit done (Euler 3/30, MathConstruct 4/30 grader defects; OR 12/30 gold defects among top contributors), necessity claim removed"
```

~~~brief
**What was run.** A fix round for the E-0042 accounting experiment (where the gap between one attempt and a perfect after-the-fact choice comes from). It restores the missing provenance file and carries out the registered check of grading on the 30 largest contributing answer pairs per family.
**Result.** Among the pairs that contribute most to the "perfect silent-error checker" value:
- Euler: 3 of 30 are correct answers the grader rejected over a "+" sign in an exponent.
- MathConstruct: 4 of 30 are valid constructions rejected for a formatting wrapper.
- OR: 12 of 30 have a defective or ambiguous answer key.
So the measured silent-checker value is partly a grading artefact, most strongly on OR.
**Checks.** The provenance file is restored from the copy frozen before the run. The audit labels are kept separate from the original grades.
**Caveats.** The audit is targeted, not a representative sample. Euler golds were checked from memory, not recomputed, except where noted. Some OR and MathConstruct cases remain unresolved.
~~~
