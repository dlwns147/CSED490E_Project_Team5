# Audit E-0223

**The 650-theorem panel scores PROMOTE. The E-0206 confirmation claim scores HOLD.** The replacement panel added 356 chain theorems after the original tree/pair generator yielded too few fresh classes. PREF gained **12.32 percentage points** on the added theorems and **3.74 points** on the 294 tree/pair theorems. The latter falls below both the 5-point win threshold and the 600-theorem minimum for a decisive verdict.

## Recomputed verdict

I aggregated the evaluation rows by theorem. PREF had 3,164 faithful, Lean-proved outputs out of 10,400, compared with 2,286 for SFT-MATCHED. The table applies the locked prose conjunction, including the frontier condition omitted from the machine-readable predictions.

| Locked condition | Value | Theorem-bootstrap 95% interval | Result on the 650-theorem panel |
|---|---:|---:|---|
| WIN: gain ≥5 points and lower bound >2 points | +8.442 points | [7.038, 9.721] | Met. Even the lower endpoint clears 5 points. |
| WIN: inference-token ratio ≤1.10 | 0.98491 | [0.97379, 0.99660] | Met. The upper endpoint clears the cap by 0.10340. |
| WIN: gain over frontier >0 | +8.482 points | [7.091, 9.681] | Met. The interval stays above zero. |
| KILL: gain <2 points and upper bound <5 points | +8.442 points | [7.029, 9.750] | Neither condition is met. |

The gain and token-ratio intervals use the reference scorer’s resampling convention. Its WIN and KILL rows draw successive bootstrap samples, which explains their slightly different intervals for the same gain. The frontier interval is the analysis output that refits the hull in each resample. All decision **points** agree with `metrics.json`. Its gain interval is [7.096, 9.837] points and its token-ratio interval is [0.97579, 0.99420]. The latter resamples both token means, while the reference scorer resamples per-theorem values with the stored denominator fixed. No full-panel threshold falls inside either interval.

## Validity

- **PASS — Recorded coverage.** All 11,700 metric/group/theorem keys are unique evaluation rows. Each series covers the same 650 frozen panel IDs. Each of the five decision arms has 16 draws per theorem. The 20B context arm has two.
- **FAIL — Confirmation population.** The space probe identifies tree/pair as E-0206’s evaluation families and found 296 fresh classes in 200,000 draws. The replacement generator admitted chain families and froze 356 chain and 294 tree/pair theorems. The change preceded model evaluation. The preregistration names the broader generator, so the pooled result is interpretable, but it does not establish reproduction on the pilot population.
- **PASS — Production scoring path.** `finalize.sh` calls `proc223.py` and `analyze223.py`. Credit requires a faithful typed-equivalence grade, a successful Lean proof, and `lean_source == "candidate"`. The processor passes an empty reference-proof lookup. The upstream E-0171 modules and individual proof records were unavailable for independent regrading.
- **PASS — Fit/evaluation separation on the recorded check.** Training reads E-0206 pairs. Panel construction excludes canonical reference classes from all E-0171 splits, the E-0167 pool and E-0170. The frozen panel records zero overlap. The upstream manifests were unavailable to independently establish that they cover every E-0209 and E-0211 source.
- **PASS — Token-matched baseline.** The training logs record 4,524,630 gradient-target tokens for SFT-MATCHED and 4,540,446 for PREF on the same positive sources. The ratio of 0.99652 is within the registered ±2%.
- **PASS — Registered mismatch rival.** The production loss computes the DPO coefficient and negative gradient from the same forward pass. Together with the realized token match, this implements the registered test of whether the pilot gain falls to 2 points or less after both fixes.
- **FAIL — Direct FLOP measurement.** The SFT-FLOP/PREF ratio of 0.99794 comes from analytic totals over executed passes, including PREF reference scoring. Each production arm calibrated the formula on one sequence, with formula/measured ratios of 0.99947 for training and approximately 1.00000 for forward scoring. This supports an estimated compute match. It does not independently measure each arm’s total FLOPs as registered.
- **PASS — Sanity and smoke outcomes.** The 20-step dry token-match ratio was 1.00003. Both planted negatives lost log probability. Four theorems completed both wordings in all five decision arms, and every decision metric has four per-theorem smoke rows.
- **FAIL — Identical smoked code.** Smoke training, smoke scoring and full training/generation record different revisions. The FLOP formula demonstrably changed: on the same calibration sequence, its training ratio rose from 0.85341 in smoke to 0.99947 in production. The production logs verify the revised calibration. An end-to-end smoke of that exact revision could not be verified.
- **PASS — Run exits.** Of 25 distinct jobs, 24 have matching START, EXIT, return code and ledger times. The original `specs` job has a cancellation entry and a matching Slurm cancellation message for job 1733898.
- **PASS — Preregistration lock.** The SHA-256 of `prereg.md` matches `prereg.lock`: `b2175360cd55d05ed8c1a2c44f5da8aa71d8a46ab8fae8fc400aa7261fb7864b`.
- **PASS — Aggregates and frontier arithmetic.** The per-unit arm means and all six contrast means agree with the saved aggregate points. At PREF’s mean token cost, the implemented frontier mixes 97.473% SFT-FLOP with 2.527% abstention. Even giving SFT-FLOP its full one-shot success leaves PREF ahead by 7.913 points. There is no results figure to reconcile.
- **FAIL — GPU budget.** The ledger totals 19.35 GPU-hours against 12 registered. The overrun does not enter a decision row.
- **PASS — External citation.** Rafailov et al.’s 2023 paper exists under the title *Direct Preference Optimization: Your Language Model is Secretly a Reward Model*. The earlier experiments are internal identifiers. Their original records and the preregistration’s broader literature-absence claim could not be verified from the supplied evidence. [Authors’ paper](https://arxiv.org/abs/2305.18290)

```audit
pass: false
verdict: promote
interval: "As-run gain +8.442 percentage points, reference WIN-row 95% CI [7.038, 9.721]. Corrected E-0206 confirmation verdict: hold."
blocking:
  - class: D
    flip: "promote -> hold for confirmation on the E-0206 evaluation families"
    bound: "The 356 added chain theorems contribute 702 of 878 net additional successes. The 294 tree/pair theorems contribute 176 across 4,704 attempts per arm: +3.741 points, below the 5-point win threshold and short of the 600-theorem floor."
    finding: "Expanding the generator after the original family space fell short changed the population enough to cross the decision threshold. The full-panel bootstrap conditions on that expanded population."
    fix: "Record HOLD for the pilot-family confirmation. Retain PROMOTE as the result for the explicitly described 650-theorem expanded panel."
nonblocking: []
```