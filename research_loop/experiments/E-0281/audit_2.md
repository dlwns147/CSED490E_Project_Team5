# E-0281 re-audit

**Promote FACT-7 for Qwen3-4B on OptiBench only.** Retain the registered parent reference in the other 14 cells. Full-run coverage passes. The packet leaves exact smoke-to-full generation source identity unverified.

## Recomputed verdict

Qwen3-4B OptiBench gained **15 correct problem-seed outcomes out of 606**, or **+2.48 percentage points**. The problem-clustered 95% interval was **[+1.32, +3.80] pp**. The point estimate clears +2 pp, the lower bound clears zero, and FACT-7 uses **3,890.02 tokens** against THINK’s **8,104.00**. The interval includes +2 pp. The preregistration applies that threshold to the point estimate and uses zero for the lower-bound gate.

I independently calculated the decisive interval from the discrete bootstrap distribution. Of the 202 OptiBench problems, 188 gained zero correct seeds, 13 gained one, and one gained two. The exact percentile endpoints agree with the recorded 2,000-draw interval at the displayed precision. All other intervals in the table were inspected in `metrics.json`. I recomputed every point estimate and token mean from the paired rows. [Preregistration](~/SJ/POSTECH/nlp/host/rloop/experiments/E-0281/calls/audit_2/experiments/E-0281/prereg.md) · [Full metrics](~/SJ/POSTECH/nlp/host/rloop/experiments/E-0281/calls/audit_2/experiments/E-0281/results/metrics.json)

| Model / task | Units per arm | 6−5 pp [95% CI] | 7−6 pp [95% CI] | 7−5 pp [95% CI] | 7−5 extra correct, seeds 1/2/3 | FACT-7 / THINK tokens | Reference |
|---|---:|---:|---:|---:|---:|---:|---|
| q4b / MAMO | 1,968 | +1.07 [0.66, 1.52] | +0.51 [0.25, 0.86] | +1.58 [1.02, 2.18] | 11/9/11 | 2,772 / 8,109 | FACT-5 |
| q4b / OptiBench | 606 | +1.82 [0.83, 2.97] | +0.66 [0.17, 1.32] | **+2.48 [1.32, 3.80]** | 4/6/5 | 3,890 / 8,104 | **FACT-7** |
| q4b / BWOR | 246 | 0 [0, 0] | 0 [0, 0] | 0 [0, 0] | 0/0/0 | 7,403 / 11,987 | FACT-3 |
| q4b / LogiOR | 276 | +0.36 [0, 1.09] | +0.36 [0, 1.09] | +0.72 [0, 1.81] | 0/0/2 | 12,908 / 12,176 | FACT-3 |
| q4b / OptC | 384 | +0.78 [0, 1.82] | +0.52 [0, 1.30] | +1.30 [0.26, 2.60] | 1/3/1 | 14,821 / 13,384 | FACT-3 |
| q8b / MAMO | 1,968 | +0.20 [0.05, 0.41] | +0.10 [0, 0.25] | +0.30 [0.10, 0.56] | 2/0/4 | 1,799 / 7,950 | FACT-3 |
| q8b / OptiBench | 606 | +0.17 [0, 0.50] | 0 [0, 0] | +0.17 [0, 0.50] | 0/1/0 | 2,467 / 8,068 | FACT-3 |
| q8b / BWOR | 246 | 0 [0, 0] | 0 [0, 0] | 0 [0, 0] | 0/0/0 | 5,274 / 12,067 | FACT-3 |
| q8b / LogiOR | 276 | +0.72 [0, 1.81] | 0 [0, 0] | +0.72 [0, 1.81] | 1/1/0 | 8,601 / 11,907 | FACT-3 |
| q8b / OptC | 384 | +0.78 [0, 1.82] | +0.78 [0, 1.82] | +1.56 [0.52, 2.86] | 0/1/5 | 9,920 / 13,007 | FACT-5 |
| goss / MAMO | 1,968 | +0.05 [0, 0.15] | 0 [0, 0] | +0.05 [0, 0.15] | 0/1/0 | 1,037 / 2,306 | FACT-3 |
| goss / OptiBench | 606 | 0 [0, 0] | +0.50 [0, 1.16] | +0.50 [0, 1.16] | 2/1/0 | 1,445 / 2,372 | FACT-3 |
| goss / BWOR | 246 | 0 [0, 0] | 0 [0, 0] | 0 [0, 0] | 0/0/0 | 1,724 / 4,534 | FACT-3 |
| goss / LogiOR | 276 | 0 [0, 0] | 0 [0, 0] | 0 [0, 0] | 0/0/0 | 2,466 / 4,783 | FACT-3 |
| goss / OptC | 384 | 0 [0, 0] | 0 [0, 0] | 0 [0, 0] | 0/0/0 | 2,887 / 5,223 | FACT-3 |

All 15 cells were eligible at FACT-5. Qwen3-4B LogiOR and OptC also fail the FACT-7 token gate. The pooled `score.py` diagnostic gives **kill** on the strict 2 pp rows, with +0.69 pp (72/10,440, independently calculated paired-unit 95% interval [+0.54, +0.85]). The locked decision table assigns references per cell.

## Outputs and smoke comparison

Qwen3-4B OptiBench improved at all three seeds. Round 6 recovered 11 of 143 continued units and round 7 recovered 4 of 118. API invention still accounted for 77 and 70 outputs, respectively. One round-7 recovery, `optibench-519` at seed 1, predicted `32`, finished with `stop`, and used 520 input plus 293 output tokens. Its mean sampled-token log probability was −0.053. Both rounds retained sampled-token log-probability summaries for every new call. The full-run failure records report no context overflows. [Full outputs](~/SJ/POSTECH/nlp/host/rloop/experiments/E-0281/calls/audit_2/experiments/E-0281/results/outputs.jsonl.gz) · [Failure breakdown](~/SJ/POSTECH/nlp/host/rloop/experiments/E-0281/calls/audit_2/experiments/E-0281/results/failure_types.jsonl)

All 47 GPU smoke calls paired to full calls by model, task, problem, seed, and round. Input-token counts agreed on **25/25 round-6** and **21/22 round-7** pairs. Extracted code differed on **16/25** and **15/22**, respectively. Output-token counts differed on 14 pairs in each round, and sampled-token log-probability summaries differed on all 47. For example, Qwen3-4B `mamo_easy-14`, seed 1, produced 329 smoke versus 337 full output tokens in round 6. The one input-length difference was gpt-oss LogiOR `logior-prob_019`, seed 1, round 7, at 1,085 versus 1,065 tokens. Round 7 uses the preceding program and execution feedback, so an earlier sampled-output difference can change that input.

The setting lines and round-5 replay checks corroborate the documented generation setup. The change lists document CPU-side selection, scoring and provenance edits and report that generation code was unchanged. The job revision hashes all files under `code/`, including bytecode caches. The smoke report’s hash identifies the later launch check. These hashes do not isolate generation source changes. The paired records show that seeded calls did not replay exactly. They neither establish nor rule out a generation-path source change. [Smoke record](~/SJ/POSTECH/nlp/host/rloop/experiments/E-0281/calls/audit_2/experiments/E-0281/results/smoke/smoke.md) · [Job revision calculation](~/SJ/POSTECH/nlp/host/rloop/experiments/E-0281/calls/audit_2/experiments/E-0281/code/submit.sh:6)

## Validity

- **PASS — Coverage.** Verified 167,040 rows for 10,440 distinct problem-seed units. Every expected seed and problem appeared exactly once per arm and metric. The 5,041 output rows contained 1,131 round-6 and 999 round-7 calls. They agreed with the recorded selection, visible-failure continuation and carry-forward rules, and the paired accuracy and token changes.
- **PASS, carried forward — Production scorer.** Audit 1 traced the grading path to `run_nlopt.correct`. The new output rows reconcile with the scored round-6 and round-7 changes.
- **PASS, carried forward — Fit/evaluation separation.** The inspected design has no fitted component.
- **PASS, carried forward — Baseline and rival.** Audit 1 verified the stored parent trajectories, THINK configuration, and registered failure taxonomy.
- **PASS — Job exits.** Audit 1 reconciled the terminal records against logs. The two n13 full attempts failed at container startup and exited 1. Both `-r2` replacements exited 0, and the finalization view records successful aliases for the two planned jobs.
- **PASS, carried forward — Preregistration lock.** Audit 1 verified the SHA-256.
- **PASS, carried forward — Citations.** The preregistration relies on internal experiments and registers no published reference numbers.
- **PASS, carried forward — Runtime target.** The preregistration permits any target. The inspected GPU logs include node and runtime settings.
- **PASS, carried forward — Sanity.** The smoke record reports 12,853 matching regrades and zero mismatches.
- **FAIL — Exact smoked-source identity remains unverified.** Round-6 input lengths agree on the overlap. The packet lacks paired generation-source snapshots and full-run prompt hashes or raw sampled text for the identity check.
- **PASS — Decision-changing deviations.** The new records reconcile with the registered selection, stopping, carry-forward, eligibility and decision rules.
- **PASS — Aggregate agreement.** Recomputed accuracy and token means match `metrics.json` in every cell and arm. The decision contrasts agree with the result tables. The packet supplies no separate full-run figures.

## Could not check

The raw GPU smoke files retain prompt hashes and sampled text tails. The full output export retains extracted code, token counts and signal summaries. Exact prompt-byte equality and source identity across GPU launches therefore remain open. A source or prompt difference that altered three of the 15 net Qwen3-4B OptiBench recoveries would bring the point estimate to 12/606, or +1.98 pp, and retain FACT-5. The available evidence establishes no such difference.

```audit
pass: true
verdict: promote
interval: "Qwen3-4B OptiBench FACT-7 minus FACT-5: +2.48 pp, problem-clustered 95% CI [+1.32, +3.80] pp"
full_run_verified: true
scope: "FACT-7 becomes the multi-repair reference only for Qwen3-4B OptiBench with execution feedback in the registered local variant. The other 14 cells retain their parent references. Exact smoke-to-full generation-source identity remains unverified."
published: []
blocking: []
nonblocking: []
```