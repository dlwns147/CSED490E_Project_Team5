# E-0136 RG1 exec report (Stage 0 only: screening rejection, no GPU used)

**Audit fix (round 1).** `results/metrics.json` no longer carries development values under the fresh-bank prediction keys. Development numbers are exported only under `dev_*` names (`dev_dU_RG1_minus_RESTART_{lo95,hi95,est}`, `dev_frontier_margin_*`, `dev_oracle_payoff_BG_*`, `dev_dU_RG1_minus_ONE_*`), with `stage0_screen_rejected = 1` and `stage0_fresh_endpoints_executed = 0`. The engine's precheck refuses a metrics file that lacks the registered keys, so the six registered keys are present with a no-information sentinel interval (+-1000 units: lo95 = -1000, hi95 = +1000) that satisfies no win and no kill threshold; the fresh endpoints were not executed. **The Stage 0 stop is a screening rejection (a resource decision), not a falsification of C-0237, C-0238 or C-0047.**

Stage 0 replayed six policies on the stored E-0107 Euler bank (510 attempts, 170 problems, seeds 151-153, E-0129 corrected labels, E-0132 conf_term_F1). The development contrast RG1 minus RESTART is -1.46 U [-2.63, -0.23], below the +1.0 U screening line, so the prereg's rule stops here: a screening rejection (a resource decision, not falsification). No fresh generation was started; 0 GPU-h. All Stage 0 sanity tests passed. The `metrics.json` values are development values on E-0107 (not fresh-bank results).

## What ran
`code/rg1_replay.py` (CPU, through `rloop job --exp E-0136 --gpus 0`, jobs nlp_e0136_one and nlp_e0136_stage0; the stage0 job was rerun once under the same name after a missing-cell bug in the by-reminder table). Policies, frozen in `results/policy_freeze.json` (sha256 of the policy source, panel and kappas): ONE; RESTART (E-0115 capped_restart rule); gate G (attempt 1 never submitted or submitted after >= 1 reminder); RG1 (buy attempt 2 inside G; keep the submitted attempt with fewer reminders, ties by higher conf_term_F1, then attempt 1; if neither submitted use RESTART's fallback); ORACLE-G (perfect selector in G); CONF-2 (always buy, keep higher conf_term_F1); ALL2-RG (always buy, RG1's selector). Cost: all of a1 plus a2 when bought; U = 100 acc - 0.5 gen_ktok; prefill-charged U at kappa 0.02, 0.1, 0.5. Per problem = mean over the 6 ordered seed pairs; 10,000 problem-clustered resamples (seed 0; frontier margin 2,000). B_G = E[1_G (100 (1-Y1) Y2 - 0.5 K2)]. Frontier panel = ONE, RESTART, CONF-2 and their cost-matched mixtures (upper concave hull; beyond the highest-cost point the envelope is held flat). Equation numbers (1), (2) of the prereg are not in the locked files; these are my definitions.

## Sanity (results/stage0.json)
1. Replay with corrected labels: ONE 51.18%, RESTART 54.12% (recorded labels: 50.98% / 53.92%, RESTART 14.17 thousand generated tokens vs 14.2): pass.
2. Seven hand-specified fixtures, every policy's output and cost match: pass.
3. Random selection inside the gate: gain = 1/2 (d01 - d10) exactly (0.000490): pass.
4. Planted rescue in 64 RG1-selected second attempts: RG1-RESTART and B_G both rise by 6.2745 U, as expected: pass.
5. Policy definitions and panel hashed into policy_freeze.json: done (before any fresh generation).
6. Dry run (10-attempt schema check): not run, because Stage 1 was not started; no `rg1_lane.sh` was written.

## Stage 0 results (E-0107, 170 problems; not fresh)
| Quantity | Value (95% interval) |
|---|---|
| RG1 - RESTART, U_gen | -1.455 (-2.633, -0.228) |
| RG1 - ONE | -0.452 (-2.181, 1.336) |
| RESTART - ONE | +1.004 (-0.261, 2.378) |
| ORACLE-G - RESTART | +0.113 (-1.141, 1.541) |
| ALL2-RG - RG1 | -0.188 (-0.256, -0.126) |
| B_G (perfect selector, per problem) | +1.117 (-0.697, 3.038) |
| Frontier margin of RG1 (accuracy points over the panel hull) | +1.569 (0.098, 2.552) |
Arms (accuracy %, generated ktok, U_gen): ONE 51.18, 10.30, 46.03; RESTART 54.12, 14.17, 47.03; RG1 55.69, 20.22, 45.58; ORACLE-G 57.25, 20.22, 47.14; CONF-2 53.92, 20.60, 43.62; ALL2-RG 55.69, 20.60, 45.39.
Gate: g = 0.851 of ordered pairs; d01 = 0.071, d10 = 0.070 within the gate (random-selection gain 0.049 points); mean K2 inside the gate 11.66 thousand tokens. B_G by attempt-1 cell: never submitted +1.00; 1 reminder -0.29; 2 reminders +0.08; 3 reminders +0.31 (cell values are contributions to the all-pair mean).
Prefill-charged U_kappa: ranking at kappa 0 is RESTART, ONE, RG1; at 0.02 RESTART, ONE, RG1; at 0.1 and 0.5 ONE, RESTART, RG1 (RESTART/ONE flip between 0.02 and 0.1; RG1 last throughout).
Sizing: s_D = 8.00 U per problem; observed 3-seed MDE 1.72 U; variance split sigma_b^2 = 0 (the estimate was -5.8 and was clipped), sigma_w^2 = 203.5; projected MDE 1.77 U at 3 seeds and 1.25 U at 6 seeds, so neither reaches 1.0 U (the prereg would also return the design to D as underpowered).

## Deviations
- Stage 0 jobs: one failed run (missing-cell bug), then successful runs: original, and two reruns for the audit fix (jobs.jsonl lists all). The loader now fails loudly on duplicate keys or (problem, seed), on a missing label or conf_term_F1, and on unequal seed sets; the frontier bootstrap uses 10,000 resamples (was 2,000; frontier margin now +1.569 [0.098, 2.549]).
- The oracle payoff B_G and the MDE / variance-component projection are descriptive and unvalidated: the gate includes never-submitted first attempts (C-0238 concerns submitted-after-reminder attempts), and the variance estimator uses covariances between groups sharing second-attempt seeds, so the projected 6-seed MDE (1.25 U) is not a power certificate. The lossless relabel is a documented format correction, not independent verification of every gold label.
- Stopped after Stage 0 per the decision rule (development RG1 - RESTART < +1.0 U); no lane script, dry run, fresh bank or GPU job.
- metrics.json holds development values (E-0107 bank): they are not tests of the registered fresh-bank endpoints.
- The panel membership, the B_G / frontier-margin definitions and the variance-component estimator (covariances between a1-seed-group contrasts) are my operationalizations.
Files: results/stage0.json, policy_freeze.json, metrics.json, rg1_one.json, logs_txt/, jobs.jsonl.
