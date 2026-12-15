# E-0139 exec report (ACCOUNTING-SENSITIVITY)

E-0139 re-priced the stored E-0107 Euler bank (170 problems x 3 seeds = 510 attempts, 10,053 completion requests) by splitting each request's re-sent input into overlap (token-level LCP with the previous request's prompt + completion) and non-overlap. All four sanity tests passed. Only 0.72% of re-sent input is non-overlap, reminders carry 4.0% of it, and the RESTART-minus-ONE contrast moves from +1.00 U (M0) to -39.8 U (ku=1, h=0, no cache) ... +0.94 U (ku=0.25, kc=0, h=1), depending on the price and hit-rate scenario; at h=1, ku=1, kc=0.025 it is -0.25 U.

## Run
- CPU only (0 GPU-h), Slurm `srun -p cpu-max16,... -q nogpu` through `rloop job --exp E-0139 --gpus 0`; job names `nlp_acct_one`, `nlp_acct_full`. Code: `code/acct_replay.py` (imports E-0136 `rg1_replay.py`, E-0115 `is_message`; E-0106 sha convention = `e0103_core.sha`).
- Commands (absolute paths): `python code/acct_replay.py --problems pe112 ... --out results/acct_one.json` (one item) and `python code/acct_replay.py --full --bank E-0107/results --labels E-0129/results/attempts_final.jsonl --conf E-0132/results/rows.jsonl --res results`.
- Policies, labels, ordered seed pairs and 10,000-resample problem-clustered bootstrap (seed 0) are those of E-0136. Policy costs are re-priced by calling the unchanged E-0136 policy functions with prefill replaced by N, R and N+R.
- Overlap per request: ids rebuilt from prompt_keep + prompt_suffix (prev = previous status-200 prompt of the same (key, try)); N = len(ids) - LCP(ids, prev_ids + prev token_ids); first request of a try N = len(ids); R = usage.prompt_tokens - N. Reminder request = request after a completion for which E-0115 `is_message` is true.

## Deviations / notes
- Engine one-item pre-run failed (rc 2) because of an engine bug (`timeout 900 cd ... && ...` is a shell syntax error; `$EXP` unset). Not fixed; the one-item command was rerun by hand (relative paths failed since rloop job's cwd is host/rloop; absolute paths used) -> rc 0 (job `20261204-040209_02352a_one_item2`; the first attempt `..._5cca43_` failed on the relative path).
- The prereg has no `predictions` block, so metrics.json group names are mine: arms (`ONE`, `RESTART`, ...), contrasts (`RESTART_minus_ONE`, `RG1_minus_RESTART`) and `all`. No `vs:` rivals exist. Sentinels: kc_star point/hi95 = +1000 and lo95 = -1000 when no positive crossing exists (point) or no replicate crossed.
- No figures made (none required; the figures.yaml is absent/empty, precheck OK).
- Every request had status 200 and token_ids, so no request was charged conservatively; the failing-reconstruction share is 0 and the upper-bound scenario equals the point estimate. Only one try per attempt exists, so earlier-try prefill = 0.
- `.log` job logs copied to `results/logs_txt/*.txt`.

## Sanity (results/sanity.json)
| Test | Result |
|---|---|
| 1 reconstruction: sha and len == usage | 10053 / 10053 (100%), failing prefill share 0.0 |
| 2 synthetic planted break | intact N = [1000, 50, 40]; broken = [1000, 50, 540] (500 break + 40 suffix) exact |
| 3 E-0136 reproduction | RESTART-ONE +1.0036, RG1-RESTART -1.4553; U(kappa 0.1) ONE 35.97, RESTART 32.89, RG1 25.63; rebuilt prefill equals recorded to 1e-12 ktok |
| 4 kappa_u = kappa_c = kappa -> M_full | max abs diff 1e-13 |

## Results (results/acct_results.json; 510 attempts, 170 problem clusters, 3 seeds, 10,000 problem-clustered resamples)
Per ONE attempt (ktok): prefill 201.08 = overlap 199.63 + non-overlap 1.45; generated 10.30.

| Quantity | Prereg expectation | Observed (95% CI) |
|---|---|---|
| Non-overlap fraction SumN / Sum prefill | 0.005-0.02 | 0.0072 (0.0065, 0.0082) |
| Reminder share of non-overlap | ~0.09 | 0.0405 (0.0371, 0.0442); reminder requests are 7.5% of requests, 10.3% of prefill; each carries exactly 40 non-overlap tokens |
| Other non-overlap | | first request of a try 38.7%; later non-reminder requests 57.3% (mean 48.3 tok/request) |
| kappa_c* RESTART vs ONE, ku=1, h=1 | ~0.025 at ku=0 | point 0.0189; 8730/10000 replicates cross, median 0.0211, 2.5-97.5% (0.0016, 0.0566); 12.7% no positive crossing |

Arms (ktok per problem; policy-weighted): non-overlap/overlap ONE 1.45/199.63, RESTART 1.92/280.85, RG1 2.79/396.20; non-overlap fraction 0.0072, 0.0068, 0.0070.

RESTART - ONE (U): M0 +1.00 (-0.26, 2.38); M_full(0.02) +0.19; M_full(0.1) -3.08 (-4.81, -1.39); M_full(0.5) -19.42. Scenarios (ku=1, kc=0.025): h=0.9 -4.21 (-6.18, -2.33), h=1 -0.25 (-1.57, 1.15), h=0.5 -20.04 (-26.24, -14.28); (ku=0.25, kc=0.01, h=0.9) -0.44 (-1.77, 0.97), shift from M0 -1.44 (-1.85, -1.06); (ku=0.25, kc=0, h=1) +0.94, shift -0.06.
RG1 - RESTART (U): M0 -1.46 (-2.63, -0.23); (ku=1, kc=0.025, h=0.9) -8.96 (-10.89, -7.10), shift -7.50; (ku=0.25, kc=0.01, h=0.9) -3.53 (-4.78, -2.24). Positive crossing of kc for RG1-RESTART at ku=1 occurs in 17/10000 (h=1) or 0 (h=0.9) replicates.
All 40 scenario rows (U and shift with CIs) are in `results/acct_results.json` under `contrasts`, and in metrics.json as `dU_scen_*` / `shift_scen_*`.

Decision-rule row: non-overlap fraction upper bound 0.0082 < 0.05, but the contrast shifts exceed +-0.5 U in most scenarios (largest at low hit rates h or high price ku), so the first row's "within +-0.5 U" condition does not hold for all scenarios; the lower-bound > 0.20 row does not apply. Interpretation is left to S8.

## Files
results/{requests.jsonl, per_attempt.jsonl, per_unit.jsonl, acct_results.json, sanity.json, metrics.json, acct_one.json, logs_txt/}
