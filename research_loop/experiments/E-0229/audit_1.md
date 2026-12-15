# Audit E-0229

## Recomputed verdict

**KILL for deployment on the 36 registered cohorts.** SEM and FRESH accepted exactly the same nine cohorts. SEM spent 80,735 additional tokens across 24 additional calls. The gate detected 11 of the 17 unfaithful FRESH stopping candidates. Ten detections left room for a retry, and none produced an accepted proof. The observed failure was recovery after detection.

| Locked decision row | Recomputed value | 95% interval | Threshold relative to uncertainty |
|---|---:|---:|---|
| WIN if gain > 3.99 cohorts | 0 | [0, 0] | Missed by 3.99, outside the interval |
| WIN if gain_vs_hull > 0.0001 | −0.2500 | ≈ [−0.3889, −0.1111] | Missed by 0.2501, outside the interval |
| KILL if gain < 0.5 cohorts | 0 | [0, 0] | Met by 0.5, outside the interval |

All 36 paired gain entries are zero, so every bootstrap resample also has zero gain. For the hull row, THINK-FRESH attained 9/18 at 6,236.11 tokens per cohort, within SEM’s budget of 7,436.39. The resulting hull share is 0.5. The ledger contains nine values of +0.5 and 27 of −0.5, giving a mean of −0.25. The approximate interval uses that bootstrap distribution. As implemented in `score.py`, it conditions on the measured hull. I did not execute the scorer to verify its seeded percentile endpoints.

## Validity

- **PASS — Coverage.** ONE, REPAIR, FRESH and SEM each cover the 36 distinct task × mode × seed cohorts. CASC, RAND-ESC and THINK-FRESH each cover all 18 task × seed pairs. The optional PREF translator produced zero structurally valid outputs in six smoke calls and met its registered infeasibility condition.
- **PASS — Production scorer.** The scoring path normalizes unused symbols, applies the teammate’s canonical audit, runs symbolic search, validates the certificate during export and checks the fixed theorem in Lean. The run used a local Lake environment in place of the teammate’s sandbox. All three transfer reference proofs passed Lean and their exported proof hashes match the supplied reference bodies. The 36 stored ONE/FRESH replay comparisons for seeds 0–2 report zero acceptance or token discrepancies.
- **PASS — Fit/evaluation separation for the primary comparison.** The primary translator was frozen. The gate takes only the candidate, all six base prompt hashes were checked against the teammate protocol, and reference comparisons occur outside generation and gate decisions. Transfer labels were inspected during smoke and stage 0. I found no evidence of fitting the gate to those labels.
- **PASS — Matched primary baseline.** FRESH and SEM replay the same initial and ordered fresh draws, use the same three-retry allowance and charge every consumed call. Their policy difference is the decision to continue after a witnessed refutation.
- **FAIL — Exact REPAIR comparator.** Nine seed-3–5 cohorts entered repair. For their first feedback, `draws.py` uses the extracted candidate, while the teammate’s driver uses the original response, which can retain fences or other text. Exact prompt identity is unverified. Even if corrected REPAIR results moved the hull, THINK-FRESH alone establishes a hull share of at least 0.5, so the hull WIN still fails.
- **PASS — Registered rival and stage-0 decision.** Of 55 structurally valid archived files, 10 faithful files passed, 36 unfaithful files were refuted and nine unfaithful files passed. Deduplicated, 21/27 unfaithful candidates were refuted. There were zero faithful rejections, vacuity errors or untestable valid files. Seeds 0–2 alone supplied four retry-eligible detections, enough to authorize continuation. The final count was ten.
- **PASS — Secondary contrast.** CASC and RAND-ESC each spent 32 thinking calls and accepted 2/18 and 5/18 respectively. THINK-FRESH accepted 9/18 using 112,250 tokens, compared with CASC’s 136,225. All three T-1 conditions failed.
- **PASS — Job exits.** The smoke-draws, full-draws and PREF exit records each match both timestamps in their respective START/EXIT logs. All three exited with code 0.
- **PASS — Preregistration lock.** The SHA-256 of `prereg.md` matches `prereg.lock` exactly: `c023e42ab3a79961c3518ae423c4c177a804b20f6c9dcd4566d16e266128ac37`.
- **PASS — Sanity outcomes.** All five references survived, all five planted errors yielded counterexamples, all ten empty assignments satisfied their premises, and two cohorts were scored end to end with cost ledgers.
- **FAIL — Dev-only smoke and code identity.** Smoke included transfer references and cohorts despite the dev-only specification. The final smoke note and full-draws job agree on `b5bfa657c9a81f27`, but the smoke-draws launch records `58e552f8fe80282a` and the supplied tree hashes to `f4b1b335d9188687`. The records establish the final smoke sign-off, but do not establish byte identity across the two GPU runs.
- **FAIL — Exact evaluator and staging protocol.** The evaluator skips universes above 33,554,432 assignments and supplements enumeration with 200,000 deterministic 3×3 samples. A surviving candidate therefore has no witness in the assignments checked. The full job also generated the remaining draw pool together, before computing the final 36-cohort stage-0 count. The earlier four eligible detections had already settled the continuation decision.
- **PASS — Aggregates and figures.** The per-unit acceptance counts for ONE, REPAIR, FRESH and SEM are 6, 7, 9 and 9. Their token sums are 105,264, 207,813, 186,975 and 267,710. These agree with `metrics.json` and its cumulative curve endpoints. There is no separate figure under `results/`.
- **PASS — Identifiable citations.** I verified the teammate’s transfer failure analysis and the four named experiment records, located the E-0171, E-0206 and E-0223 preregistrations, and verified Cobbe et al.’s 2021 paper title. The generic reference to prior work on testing formal statements supplies no author or title to check. [Kőnig transfer failure analysis](~/SJ/POSTECH/nlp_side_ro/side/bipartite_matching/docs/KONIG_TRANSFER_FAILURE_ANALYSIS.md) · [Training Verifiers to Solve Math Word Problems](https://arxiv.org/abs/2110.14168)

```audit
pass: true
verdict: kill
interval: "WIN gain 0 [0, 0]; WIN gain_vs_hull -0.2500, approximately [-0.3889, -0.1111] conditional on the measured hull; KILL gain 0 [0, 0]."
blocking: []
nonblocking:
  - class: D
    flip: "kill -> kill under the frozen scorer; one additional SEM-only acceptance would give hold"
    bound: "One of ten retry-eligible cohorts would suffice. In submatching_projections|think|s0, SEM's final retry contains the two intended endpoint equalities, but encodes the goal as a bare list. The v2 parser requires an object with an all field and rejects this draw."
    finding: "The closest concrete recovery failed at the structural guard. The rejection is correct under the registered route, although the retry expressed the intended mathematics."
    fix: "Retain the zero and describe recovery as faithful, structurally valid and Lean-accepted under the frozen route."
  - class: V
    flip: "deployment kill -> deployment kill with recovery attribution"
    bound: "Witnesses disprove 11 of 17 unfaithful valid FRESH stops. At most 6/17 could be true-but-different. Ten refutations allowed a retry, zero recovered, and one refutation occurred on the last allowed draw."
    finding: "The preregistration's action text would attribute KILL to mostly true-but-different errors. The observed witnesses rule out that majority, and the attribution counter groups one budget-exhausted stop with retry failures."
    fix: "Record 11 detections, 10 opportunities and zero accepted recoveries. Describe the six survivors as unrefuted on the checked assignments."
```