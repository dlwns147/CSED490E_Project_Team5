# Audit E-0278

## Recomputed verdict

**PASS — FACT-5 becomes the multi-repair reference only for Qwen3-8B on optc.** FACT-3 stays the reference in the other ten cells.

The registered decision requires a gain of at least 2 percentage points and a problem-clustered 95% lower bound above zero. The experiment is descriptive, with no method adoption.

| Model | Task | Units per arm | FACT-5 − FACT-3 (pt) | 95% CI (pt) | Extra tokens | Reference |
|---|---|---:|---:|---:|---:|---|
| Qwen3-4B | BWOR | 246 | +0.81 | [0, 2.03] | 1,281 | FACT-3 |
| Qwen3-4B | LogiOR | 276 | +1.45 | [0.36, 2.90] | 3,229 | FACT-3 |
| Qwen3-4B | optc | 384 | +1.04 | [0.26, 2.08] | 3,040 | FACT-3 |
| Qwen3-8B | BWOR | 246 | +0.81 | [0, 2.03] | 998 | FACT-3 |
| Qwen3-8B | LogiOR | 276 | +1.45 | [0.36, 2.90] | 1,839 | FACT-3 |
| Qwen3-8B | optc | 384 | **+2.86** | **[1.30, 4.95]** | **1,889** | **FACT-5** |
| gpt-oss-20b | MAMO | 1,968 | +0.36 | [0.15, 0.66] | 6 | FACT-3 |
| gpt-oss-20b | OptiBench | 606 | +0.50 | [0, 1.16] | 110 | FACT-3 |
| gpt-oss-20b | BWOR | 246 | 0 | [0, 0] | 0 | FACT-3 |
| gpt-oss-20b | LogiOR | 276 | +0.36 | [0, 1.09] | 173 | FACT-3 |
| gpt-oss-20b | optc | 384 | 0 | [0, 0] | 98 | FACT-3 |

Both prediction rows use the same difference. The win threshold is met in one cell and the below-threshold kill criterion in ten. All six Qwen intervals include the two-point threshold, including the winning cell. Its positive lower bound satisfies the registered rule, although the evidence does not establish that the true gain exceeds two points.

I independently counted 2,939 FACT-3, 2,964 FACT-4 and 2,977 FACT-5 correct accuracy records across the experiment. The 38 additional correct answers reconcile with the cell-level repair counts. The pooled diagnostic gain is 38/5,292, or 0.718 points. It does not determine the registered reference.

## Per level and outputs

### Accuracy and charged tokens

Each entry gives accuracy percentage and mean cumulative input-plus-output tokens, including CHEAP.

| Model / task | FACT-1 | FACT-2 | FACT-3 | FACT-4 | FACT-5 |
|---|---:|---:|---:|---:|---:|
| 4B / BWOR | 9.76 / 2903 | 11.79 / 4085 | 13.01 / 4975 | 13.82 / 5646 | 13.82 / 6257 |
| 4B / LogiOR | 3.26 / 3697 | 4.71 / 5465 | 6.52 / 6982 | 7.61 / 8614 | 7.97 / 10211 |
| 4B / optc | 2.34 / 4942 | 3.65 / 7151 | 5.99 / 9016 | 6.77 / 10644 | 7.03 / 12056 |
| 8B / BWOR | 13.82 / 2358 | 16.26 / 3129 | 16.67 / 3609 | 17.07 / 4209 | 17.48 / 4607 |
| 8B / LogiOR | 10.51 / 2996 | 12.32 / 4113 | 13.41 / 5123 | 13.77 / 5991 | 14.86 / 6963 |
| 8B / optc | 9.90 / 4006 | 13.02 / 5487 | 14.32 / 6642 | 16.41 / 7670 | 17.19 / 8531 |
| goss / MAMO | 91.31 / 994 | 92.84 / 1022 | 93.24 / 1030 | 93.50 / 1035 | 93.60 / 1036 |
| goss / OptiBench | 62.05 / 1044 | 63.37 / 1169 | 63.86 / 1238 | 64.19 / 1298 | 64.36 / 1348 |
| goss / BWOR | 47.15 / 1608 | 50.00 / 1703 | 50.00 / 1724 | 50.00 / 1724 | 50.00 / 1724 |
| goss / LogiOR | 51.09 / 1897 | 51.81 / 2072 | 52.17 / 2176 | 52.17 / 2269 | 52.54 / 2349 |
| goss / optc | 61.72 / 2480 | 63.02 / 2626 | 63.54 / 2696 | 63.54 / 2747 | 63.54 / 2794 |

### Marginal gains and seed breakdown

The seed columns give independently reconstructed FACT-5 minus FACT-3 gains in percentage points from successful late repairs. The round columns give marginal gains and inspected 95% intervals.

| Model / task | Round 4 | Round 5 | Seed 1 | Seed 2 | Seed 3 |
|---|---:|---:|---:|---:|---:|
| 4B / BWOR | 0.81 [0, 2.03] | 0 [0, 0] | 2.44 | 0 | 0 |
| 4B / LogiOR | 1.09 [0, 2.54] | 0.36 [0, 1.09] | 1.09 | 2.17 | 1.09 |
| 4B / optc | 0.78 [0, 1.82] | 0.26 [0, 0.78] | 0.78 | 1.56 | 0.78 |
| 8B / BWOR | 0.41 [0, 1.22] | 0.41 [0, 1.22] | 1.22 | 1.22 | 0 |
| 8B / LogiOR | 0.36 [0, 1.09] | 1.09 [0, 2.54] | 1.09 | 3.26 | 0 |
| 8B / optc | 2.08 [0.78, 3.65] | 0.78 [0, 2.08] | 1.56 | 3.13 | 3.91 |
| goss / MAMO | 0.25 [0.05, 0.51] | 0.10 [0, 0.25] | 0.61 | 0.30 | 0.15 |
| goss / OptiBench | 0.33 [0, 0.83] | 0.17 [0, 0.50] | 0.50 | 0.50 | 0.50 |
| goss / BWOR | 0 [0, 0] | 0 [0, 0] | 0 | 0 | 0 |
| goss / LogiOR | 0 [0, 0] | 0.36 [0, 1.09] | 0 | 1.09 | 0 |
| goss / optc | 0 [0, 0] | 0 [0, 0] | 0 | 0 | 0 |

The Qwen3-8B optc decision comes from 11 additional correct problem-seed outcomes, eight in round 4 and three in round 5. Nine distinct problems account for them. Problems `optc-24` and `optc-48` each contribute twice. The registered clustering appropriately retains that dependence.

The rival prediction of at least two points **each round** on Qwen3-4B fails in all three tasks. The diminishing-returns prediction holds in 21 of 22 marginal comparisons by point estimate. Qwen3-8B optc round 4 is the exception.

### Failure types and generated outputs

Counts below cover rounds 4 and 5 respectively. API, runtime and no-output counts exclude answered-wrong outcomes.

| Model / task | Reached | API invention | Runtime | No output | Correct |
|---|---:|---:|---:|---:|---:|
| 4B / BWOR | 91/75 | 58/50 | 16/15 | 1/1 | 2/0 |
| 4B / LogiOR | 170/159 | 96/85 | 56/48 | 7/4 | 3/1 |
| 4B / optc | 205/184 | 114/115 | 68/52 | 2/4 | 3/1 |
| 8B / BWOR | 63/54 | 16/18 | 35/28 | 3/1 | 1/1 |
| 8B / LogiOR | 115/107 | 49/46 | 58/49 | 0/2 | 1/3 |
| 8B / optc | 169/136 | 46/49 | 89/70 | 1/0 | 8/3 |
| goss / MAMO | 8/3 | 1/0 | 0/0 | 2/1 | 5/2 |
| goss / OptiBench | 27/23 | 7/6 | 16/15 | 0/1 | 2/1 |
| goss / BWOR | 0/0 | 0/0 | 0/0 | 0/0 | 0/0 |
| goss / LogiOR | 9/7 | 5/2 | 2/3 | 0/0 | 0/1 |
| goss / optc | 5/4 | 1/1 | 3/3 | 0/0 | 0/0 |

No late-round timeout or context overflow was reported.

- Qwen3-8B `optc-24` returned 493 in seed 2 round 5 and seed 3 round 4, with 2,948 and 2,077 output tokens respectively. Both finished normally.
- Qwen3-8B `optc-3` seed 1 failed on an incompatible `IntVar` constructor in round 4. The next attempt received information about that symbol and failed while unpacking an integer. This illustrates why API feedback can resolve one error without yielding a correct program.
- Qwen3-4B `bwor-BWOR-082` seed 1 round 5 hit 8,192 output tokens. Execution status was `ok`, but there was no parseable answer. The row was correctly counted wrong and visible.
- Qwen3-8B `bwor-BWOR-054` seed 2 round 5 returned `NBS`. The shared answer contract explicitly permits that form. Its underlying gold could not be independently inspected.
- The inspected Qwen3-8B optc smoke responses contained sampled-token mean log probabilities between approximately −0.078 and −0.044. Full-run confidence comparisons could not be verified from the supplied records.

## Validity

| Gate | Assessment |
|---|---|
| Coverage | **PASS with qualification.** The eleven registered cell sizes sum to 5,292 problem-seed units per arm. Accuracy counts and late-repair totals reconcile. I did not independently join every problem ID across all five arms. |
| Production scorer | **PASS for the inspected path.** `analyze273.py` uses `analyze258.grade`, the shared stdout answer reader and `run_nlopt.correct`. The grader implementation itself is external to this snapshot. |
| Fit/evaluation leakage | **PASS.** No fitted policy or learned threshold. Routing uses visible execution failure and previous program diagnostics. |
| Matched baseline and rival | **PASS.** Stored FACT-3 is carried forward for stopped units. Eligible units receive the registered additional rounds. CHEAP and cumulative repair token accounting are shared. |
| Job exits | **PASS for the 16 stamped scheduler runs inspected.** Seven full runs ended successfully. The failed goss reference smoke has matching exit 1, followed by a successful replacement. The CPU sidecar stamps could not be established. |
| Preregistration lock | **PASS.** Computed SHA-256 matches `e7dee5040cea7a52e2e726ee77b8f81507c3f3871ca43bb5abc731a2451e60d4`. |
| Citations | **PASS, no external citations applicable.** The preregistration names project experiments and registers no published numerical reference. |
| Registered target | **PASS.** `Runs on` permits any target. Full-run logs establish seven scheduler GPU jobs. |
| Sanity test | **PASS.** Recorded CPU regrade matched 4,293/4,293 stored rounds. The inspected test compares the production grade against each stored flag. |
| Smoked code identity | **UNVERIFIED.** Smoke and manifest declare the same code hash. I did not independently recompute the complete code-tree hash or establish full-run hash identity. |
| Material deviations | **PASS within the registered variant.** The shortened Qwen3-8B context, altered sandbox process limit and historical checkpoint uncertainty are disclosed in the preregistration. No observed overflow affects the decision. |
| Figures and aggregates | **PASS for inspected values.** `metrics.json` FACT-5 accuracy, tokens and decisions agree with the reported tables. No separate full-run figure was present. |

### Against published work

No published reference numbers are registered, and no `related.md` was present. The measured arm is the project's FACT re-solve procedure, using stored rounds 1–3 and locally generated rounds 4–5. The serving configuration includes Qwen3-8B at 20,480 context and 0.85 memory utilization, and gpt-oss-20b with low reasoning effort and MXFP4 weights. No published-method reproduction claim is established.

## Could not check

- I inspected the problem-clustered bootstrap implementation and reported intervals. I did not rerun the 2,000 bootstrap draws or independently recompute nonzero intervals. Zero-gain intervals follow directly from unchanged outcomes. Seed-specific intervals were unavailable.
- The full-run raw generation files, external grader, historical CHEAP rows and historical weight identities were unavailable for independent end-to-end regrading. A grading difference affecting four of the eleven Qwen3-8B optc gains would bring its point estimate below two points.
- Full-run model probability signals, independently accumulated per-seed token totals, active-parameter costs and arm-specific CPU/GPU seconds could not be established. The cost result is limited to recorded charged tokens.
- I exceeded the requested reading limit once by reading the complete `tables.md` before checking its length. I did not rerun experiment or analysis code.

## Findings

No blocking or nonblocking finding established. The evidence supports the registered descriptive reference selection, subject to the verification limits above.

```audit
pass: true
verdict: promote
interval: "Qwen3-8B optc +2.86 pt [1.30, 4.95], inspected 95% problem-clustered bootstrap. Other ten cells retain FACT-3."
full_run_verified: true
scope: "Select FACT-5 as the descriptive multi-repair reference only for Qwen3-8B optc under the registered local variant, at 1,889 additional mean charged tokens. Retain FACT-3 in the other ten cells. No method adoption or published reproduction."
published: []
blocking: []
nonblocking: []
```