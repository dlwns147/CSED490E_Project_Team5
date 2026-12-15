# E-0143 (PROBE-SKIP CPU screen) exec report

E-0143 asked whether one medium-effort attempt's length identifies the problems whose high-effort attempts hit the 48k cap, so that skipping those high-effort attempts certifies at least +2.0 U (label-free, worst case) over one 48k high-effort attempt. On the 30 stored problems the cross-fitted threshold never skips anything, so the certificate equals the probe cost: L = -3.24 U (one-sided 90% bootstrap upper bound -2.87), below 2.0. The kill row is met, both win rows are not. CPU only, 0 GPU-h; all four known-answer tests passed; precheck OK.

## What was run
`code/probe_skip.py` (subcommands one-item, tests, run), imported `load_bank` and `replay_rows` from E-0142's `abort_replay.py` read-only. All via `rloop job --gpus 0` (names one_item, tests, run; 2 to 12 s each). The one_item job reran under the same name and supersedes the failed pre-run (which failed only because the script did not exist).
- Per problem: H̄_i = mean thousand tokens of high attempts j = 0..3 (E-0114 replay subset), c_i = completed share, m_i = medium j = 0 thousand tokens (field T), prompt tokens from the medium row.
- T is generated tokens: for all 60 medium rows T == len(token_ids), finish is "stop", and the medium mean over all 60 attempts is 6.2806 ktok (j = 0 only: 6.481; j = 1: 6.080). The never-skip mean H̄ is 33.798 ktok.
- Certificates: L_probe = -0.5 m_i + skip (0.5 H̄_i - 100 c_i); L_prompt = skip (0.5 (H̄_i - m_i) - 100 c_i); ONE-HIGH = 0. Thresholds by leave-one-problem-out on deciles plus always/never skip (ties to the largest tau); bootstrap 2,000 resamples with cross-fitting redone and every copy of the held-out ID excluded (multiplicities as weights).

## Known-answer tests (`results/tests.json`), all passed
1. Planted (phi 0.35, d' 2.5, 200 banks): median cross-fitted L 1.56 vs analytic population optimum 2.18 (difference 0.62, within 2).
2. Null banks: the win row (L > 2.0) fails in 200 of 200 (median L -3.22), point value only per bank.
3. Never-skip replay: mean H̄ 33.798 ktok (matches E-0142's stored total); medium mean 6.2806 ktok.
4. Duplicate-ID: with a held-out ID drawn twice, the fitted tau is identical with and without perturbing that problem's values (6.413), so no copy enters its own fit.

## Results (`results/screen.json`; metrics in `results/metrics.json`)
| Predicted metric | Registered | Observed |
|---|---|---|
| crossfit_L (probe_skip) | above 2.0 | -3.241 U (SD per problem 1.72) |
| crossfit_L_diff_vs_statement_route | above 1.0 | -3.241 (probe -3.241 minus statement route 0.0) |
| crossfit_L_ub90 (kill) | below 2.0 | -2.866 (met) |
- Never skipping gives the same -3.241 U (probe paid, nothing skipped): cross-fitted thresholds chose "never skip" for all 30 problems. Always skipping would give -46.3 U. Statement-length routing also never skips (L = 0.0, no probe paid).
- Probe signal: only 5 of 30 problems have c_i = 0 (phi-hat 0.167, below the planned 0.35), so the possible gain is small. Probe AUC for c_i = 0 is 0.40 (j = 0) and 0.51 (j = 1), i.e. none; medians: 5.47 ktok for cap-bound problems vs 6.46 for others. Statement-length AUC 0.70 (median 232 vs 153 prompt tokens), but at 30 problems with 5 positives it does not support a safe threshold either. Medium j0/j1 length correlation 0.64.
- Tokens per problem (ktok): medium 6.48 (j = 0), high one attempt 33.80, PROBE-SKIP policy 40.28 (the probe is paid on every problem and nothing is skipped), STATEMENT-ROUTE 33.80. PROBE-SKIP saved -6.48 ktok vs ONE-HIGH.
- Skipped problems with a possible completion lost: 0 (nothing skipped); false skips 0.
- Replicate (medium j = 1): L -3.04, no skips.
- Label-based reading (provisional, E-0138 census labels, skipped problems submit nothing): U one high 12.27, medium (2-attempt mean) 11.86, PROBE-SKIP 9.03 (the same as one high minus the probe cost 3.24), STATEMENT-ROUTE 12.27.
- Decision row: kill row met (ub90 < 2.0): C-0252 certificate configuration ruled out on this pool; actual utility untouched.

## Deviations and notes
- The paired difference per problem equals L_probe - L_prompt, so the "direct paired worst-case contrast" equals the primary difference (no separate computation).
- `crossfit_L_ub90` is a single bootstrap bound; `per_unit.jsonl` repeats it on each of 30 problem rows (not independent) so the engine mean equals the bound.
- The brief's "diff_ub90" (+3.27) is the bound on the paired difference's bootstrap, descriptive only; the difference point value -3.24 is what the registered row uses.
- With only 5 cap-bound problems the screen has little power; the prereg's MDE (7.7 to 12.8 U) applies. Nothing outside the experiment was changed.
