# Independent audit of E-0281

## Recomputed verdict

**Unscorable from the supplied packet.** `LARGE_FILES.md` explicitly excludes the full `per_unit.jsonl` (167,040 rows) and `outputs.jsonl` (5,041 rows). The full jobs completed, but the evidence required to independently verify the verdict is incomplete.

The available full-run failure counts nevertheless support **one provisional reference change, Qwen3-4B OptiBench to FACT-7**. The other 14 cells retain their earlier references.

I reconstructed the accuracy gains from the seed-specific counts of newly correct answers in rounds 6 and 7. This works because the registered stopping rule continues only visible failures, which score zero. I inspected the reported bootstrap intervals and token means.

### Decision rows

Both prediction rows use FACT-7 minus FACT-5. The registered cell decision requires a gain of at least 2 percentage points, a positive lower confidence bound, and fewer tokens than THINK.

All accuracy gains and intervals below are in percentage points. Token counts are mean charged input plus output tokens.

| Model | Task | Newly correct / units | Gain [95% CI] | FACT-7 / THINK tokens | Reference |
|---|---|---:|---:|---:|---|
| 4B | MAMO | 31/1968 | 1.58 [1.02, 2.18] | 2772 / 8109 | FACT-5 |
| 4B | OptiBench | 15/606 | **2.48 [1.32, 3.80]** | 3890 / 8104 | **FACT-7** |
| 4B | BWOR | 0/246 | 0 [0, 0] | 7403 / 11987 | FACT-3 |
| 4B | LogiOR | 2/276 | 0.72 [0, 1.81] | 12908 / 12176 | FACT-3 |
| 4B | OptC | 5/384 | 1.30 [0.26, 2.60] | 14821 / 13384 | FACT-3 |
| 8B | MAMO | 6/1968 | 0.30 [0.10, 0.56] | 1799 / 7950 | FACT-3 |
| 8B | OptiBench | 1/606 | 0.17 [0, 0.50] | 2467 / 8068 | FACT-3 |
| 8B | BWOR | 0/246 | 0 [0, 0] | 5274 / 12067 | FACT-3 |
| 8B | LogiOR | 2/276 | 0.72 [0, 1.81] | 8601 / 11907 | FACT-3 |
| 8B | OptC | 6/384 | 1.56 [0.52, 2.86] | 9920 / 13007 | FACT-5 |
| gpt-oss | MAMO | 1/1968 | 0.05 [0, 0.15] | 1037 / 2306 | FACT-3 |
| gpt-oss | OptiBench | 3/606 | 0.50 [0, 1.16] | 1445 / 2372 | FACT-3 |
| gpt-oss | BWOR | 0/246 | 0 [0, 0] | 1724 / 4534 | FACT-3 |
| gpt-oss | LogiOR | 0/276 | 0 [0, 0] | 2466 / 4783 | FACT-3 |
| gpt-oss | OptC | 0/384 | 0 [0, 0] | 2887 / 5223 | FACT-3 |

The reconstructed gains agree with the available `metrics.json` accuracy differences and `tables.md` decisions.

The pooled prediction diagnostic is 72/10,440 = **+0.690 pt**, below the 2-point threshold. Its interval cannot be verified. The prereg assigns decision authority to the per-cell analyzer.

The 4B OptiBench promotion margin of 0.48 pt lies inside the reported uncertainty. Its lower bound clears zero, satisfying the registered rule. The intervals for 4B MAMO, 4B OptC and 8B OptC also span the 2-point threshold, although their observed gains fall short.

## Per level and outputs

### Marginal gains and seed breakdown

The seed column gives the reconstructed number of additional correct answers across both rounds for seeds 1, 2 and 3 respectively. Each seed has the same problem count within its task.

| Model | Task | Round 6 [95% CI] | Round 7 [95% CI] | Seed gains, counts |
|---|---|---:|---:|---:|
| 4B | MAMO | 1.07 [0.66, 1.52] | 0.51 [0.25, 0.86] | 11 / 9 / 11 |
| 4B | OptiBench | 1.82 [0.83, 2.97] | 0.66 [0.17, 1.32] | 4 / 6 / 5 |
| 4B | BWOR | 0 [0, 0] | 0 [0, 0] | 0 / 0 / 0 |
| 4B | LogiOR | 0.36 [0, 1.09] | 0.36 [0, 1.09] | 0 / 0 / 2 |
| 4B | OptC | 0.78 [0, 1.82] | 0.52 [0, 1.30] | 1 / 3 / 1 |
| 8B | MAMO | 0.20 [0.05, 0.41] | 0.10 [0, 0.25] | 2 / 0 / 4 |
| 8B | OptiBench | 0.17 [0, 0.50] | 0 [0, 0] | 0 / 1 / 0 |
| 8B | BWOR | 0 [0, 0] | 0 [0, 0] | 0 / 0 / 0 |
| 8B | LogiOR | 0.72 [0, 1.81] | 0 [0, 0] | 1 / 1 / 0 |
| 8B | OptC | 0.78 [0, 1.82] | 0.78 [0, 1.82] | 0 / 1 / 5 |
| gpt-oss | MAMO | 0.05 [0, 0.15] | 0 [0, 0] | 0 / 1 / 0 |
| gpt-oss | OptiBench | 0 [0, 0] | 0.50 [0, 1.16] | 2 / 1 / 0 |
| gpt-oss | BWOR | 0 [0, 0] | 0 [0, 0] | 0 / 0 / 0 |
| gpt-oss | LogiOR | 0 [0, 0] | 0 [0, 0] | 0 / 0 / 0 |
| gpt-oss | OptC | 0 [0, 0] | 0 [0, 0] | 0 / 0 / 0 |

The sole provisional promotion has gains across all three seeds, respectively 1.98, 2.97 and 2.48 pt. At least six distinct problems must have improved because seed 2 alone contributes six improvements. Under the recorded stopping rule, the probability that a problem-clustered bootstrap entirely misses those improvements is at most \((196/202)^{202}\), approximately 0.23%. This independently supports a positive population-bootstrap lower percentile conditional on the category counts. It does not reproduce the reported numerical interval.

The 8B OptC gain is concentrated in seed 3, which supplies five of six improvements. The 4B LogiOR gain comes entirely from seed 3.

### Accuracy and token accounting

| Model | Task | FACT-5 accuracy | FACT-6 accuracy | FACT-7 accuracy | THINK accuracy | FACT-5 → 6 → 7 tokens |
|---|---|---:|---:|---:|---:|---:|
| 4B | MAMO | 63.31 | 64.38 | 64.89 | 40.50 | 2547 → 2671 → 2772 |
| 4B | OptiBench | 34.82 | 36.63 | 37.29 | 33.17 | 3299 → 3589 → 3890 |
| 4B | BWOR | 13.82 | 13.82 | 13.82 | 23.98 | 6257 → 6807 → 7403 |
| 4B | LogiOR | 7.97 | 8.33 | 8.70 | 18.12 | 10211 → 11661 → 12908 |
| 4B | OptC | 7.03 | 7.81 | 8.33 | 8.59 | 12056 → 13542 → 14821 |
| 8B | MAMO | 77.34 | 77.54 | 77.64 | 78.46 | 1725 → 1764 → 1799 |
| 8B | OptiBench | 45.71 | 45.87 | 45.87 | 54.79 | 2158 → 2319 → 2467 |
| 8B | BWOR | 17.48 | 17.48 | 17.48 | 37.80 | 4607 → 4949 → 5274 |
| 8B | LogiOR | 14.86 | 15.58 | 15.58 | 34.78 | 6963 → 7795 → 8601 |
| 8B | OptC | 17.19 | 17.97 | 18.75 | 28.91 | 8531 → 9275 → 9920 |
| gpt-oss | MAMO | 93.60 | 93.65 | 93.65 | 89.63 | 1036 → 1037 → 1037 |
| gpt-oss | OptiBench | 64.36 | 64.36 | 64.85 | 68.32 | 1348 → 1395 → 1445 |
| gpt-oss | BWOR | 50.00 | 50.00 | 50.00 | 62.20 | 1724 → 1724 → 1724 |
| gpt-oss | LogiOR | 52.54 | 52.54 | 52.54 | 46.74 | 2349 → 2408 → 2466 |
| gpt-oss | OptC | 63.54 | 63.54 | 63.54 | 69.53 | 2794 → 2840 → 2887 |

All 15 cells pass the reported initial eligibility condition. FACT-7 exceeds THINK by approximately 732 tokens on 4B LogiOR and 1,437 on 4B OptC. Neither qualifies for promotion. On 4B OptC, the crossing already occurs at FACT-6.

The hypothesis that 4B gains roughly two points per round receives little support outside OptiBench round 6. Every observed 8B and gpt-oss marginal gain is below one point.

### Failure types and generated signals

The full-run failure records support several more specific conclusions.

- **4B MAMO.** Round 5 has 170 API inventions among 241 attempts, matching the prereg premise. Round 6 has 136 among 187 attempts and round 7 has 121 among 153. Persistent API failures coexist with 31 additional correct answers.
- **4B OptiBench.** Round 6 has 77 API inventions and 41 runtime failures among 143 attempts. Round 7 has 70 API inventions and 39 runtime failures among 118. The two rounds recover 11 and four correct answers respectively.
- **4B BWOR.** There are 66 round-6 and 61 round-7 attempts, with zero recovered correct answers. The additional mean cost is 1,147 tokens.
- **8B OptC.** Round 7 has 36 API inventions and 58 runtime failures among 102 attempts. All three newly correct answers in that round come from seed 3.
- **gpt-oss BWOR.** No unit reaches round 6. The unchanged result is entirely carried forward.

Available smoke examples illustrate the mechanism. For `optibench-432`, 4B repeatedly receives `Solver.INT_MAX: as above`, produces runtime errors with `stop` finishes, and emits 268 then 238 tokens with mean sampled-token log probabilities of approximately −0.059 and −0.063. For `optc-28`, 8B receives a fact identifying `RoutingModel.DefaultSearchParameters` as nonexistent and still returns runtime errors on both rounds, emitting 516 and 521 tokens with mean log probabilities near −0.051.

These examples establish that normal termination and relatively high sampled-token confidence can accompany repeated execution failures. Their frequency in the full run cannot be established from the supplied outputs.

**Intervals.** I reconstructed the marginal and combined point gains from category counts and inspected all reported cell-level intervals. I did not recompute the 2,000-draw bootstrap intervals. The numerical bound above is a separate analytical check.

## Validity

- **FAIL — coverage verification.** Expected 10,440 problem-seed units per arm across the 15 cells. The aggregate reports zero missing rows and the continuation counts agree with eligibility. The full unit file is absent, preventing independent verification of pairing and completeness.
- **PASS — production scorer path.** `analyze258.grade` invokes `run_nlopt.correct` using the answer reader and corrected gold path. `feedback.answer_of` requires successful execution and reads stdout. The analyzer grades the last reached round.
- **PASS — fit/evaluation separation in the inspected design.** There is no fitted component. Continuation uses visible execution failures and previously displayed facts. The inspected generation logic does not use correctness to decide whether to continue.
- **PASS — registered baseline configuration.** The analyzer uses the stored parent FACT trajectory, charges CHEAP plus reached rounds, and uses stored Qwen THINK and gpt-oss `raw_tmed` seed 1. The latter is reused across seed columns as registered.
- **PASS — registered rival.** The failure taxonomy distinguishes invented APIs, runtime failures, timeouts and no output. The recorded counts permit inspection of persistence and recovery.
- **PASS — job exits.** All 17 terminal job records match their log START, EXIT, return code and timestamps. This includes three failed attempts and their successful replacements. The two full-job aliases in `jobs_view.jsonl` match the corresponding retry records.
- **PASS — prereg lock.** The independently checked SHA-256 equals `822f57008736a60c693118fabb98efc22d50fbadb4b2468a77ef6980a55cf758`.
- **PASS — published citations.** The prereg declares no published reference numbers and cites internal experiment identifiers. No external paper title requires verification for this baseline extension.
- **PASS — registered target.** `Runs on` permits any target. Runtime logs provide GPU job stamps and node identities.
- **PASS — sanity record.** `cpu_checks.json` reports 12,853 matching regrades out of 12,853, zero mismatches, and successful decision and completeness fixtures.
- **FAIL — exact smoked-code identity unverified.** The final smoke report gives hash `2977308c…`, while the recorded launch revisions include `a167a569…` for the smoke retry and `4100decf…` for full retries. The smoke report documents unchanged generation code and revised CPU checks, but the supplied evidence does not independently establish generation-file identity across those revisions.
- **PASS — decision and continuation logic inspected.** The analyzer validates continuation round sequences, rejects missing selections and missing arms, resolves parent references, and applies the THINK-token condition. No demonstrated decision-changing implementation defect emerged from the available evidence.
- **PASS — figures and summaries.** No separate full-run figures are supplied. The inspected decision tables agree with the aggregate accuracy differences, token means and reconstructed gains. Agreement with per-unit rows remains unverified.

## Against published work

The actual arm is a local execution-feedback FACT extension using stored rounds 1–5, sampled non-thinking continuations at temperature 0.7 with an 8,192-token completion cap, and registered local sandbox and serving variants. The gpt-oss FACT arm uses low reasoning effort and its stored THINK comparator uses medium effort.

No published numerical reproduction is registered. Published values, differences, tolerance decisions and reproduction claims are therefore inapplicable.

## Could not check

The decisive missing evidence is the full-run `results/per_unit.jsonl` and `results/outputs.jsonl`, explicitly withheld for size. The parent raw trajectories and full continuation files are also unavailable in this packet.

Consequently, I could not independently verify exact problem identities, clustered resampling, per-seed token means, full-run answer parsing, individual generated programs, sampled-token signals, or the underlying THINK charges. The available material also does not establish matched per-arm active-parameter-token and CPU/GPU-second accounting.

For the sole apparent promotion, three incorrectly credited recoveries would reduce the gain from 15/606 to 12/606, or **1.98 pt**, reversing the reference change. This is a sensitivity bound, not evidence that three grading errors occurred.

No demonstrated class D or V defect warrants a separate finding. The missing decisive evidence triggers the explicit unscorable rule.

```audit
pass: false
verdict: [redacted]
interval: "Full-run bootstrap intervals unavailable for independent recomputation. Provisional Qwen3-4B OptiBench gain +2.48 pt, reported 95% CI [1.32, 3.80]."
full_run_verified: false
scope: "Full-run aggregate and seed-specific failure counts provisionally support changing only Qwen3-4B OptiBench to FACT-7 under the registered execution-feedback setting. The complete paired accuracy, token, and generation records were omitted from the audit packet."
published: []
blocking: []
nonblocking: []
```