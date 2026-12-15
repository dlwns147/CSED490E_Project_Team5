# E-0153 execution report (fix: report only) (4k-token confidence abandonment, stored Euler attempts)

E-0153 asked whether the model's own log-probabilities at 4,000 generated tokens identify attempts worth abandoning, compared with random abandonment, fixed caps, restart and the hull of mixtures. The run stopped at the registered gate: the minimum detectable effect on the 51 development problems is 4.6 points, above the 4.4-point limit, so the result is "imprecise: not run to a verdict" and the 119 evaluation problems were never read. The known-answer tests and the smoke run passed.

## What ran
- Code `code/e0153_abandon.py` (adapted from E-0150's verified loader, sha256 split, grading with the pe776 relabel from `E-0150/results/label_overrides.json`, hull and bootstrap code), run through `python -m rloop job --exp E-0153 --profile cpu` (CPU, 42 s per run; earlier run with 500 resamples superseded by the final 2,000-resample run); `code/e0153_nulls.py` writes the null metrics. Smoke: a 90-problem subset (30 dev / 60 eval) ran the whole pipeline end to end first (`results/smoke_keep`).
- Feature: lowest 2,048-token window mean of -mean(top-5 logprob) over the first 4,000 generated tokens (more negative log-probability mass in the top-5 = lower value = less confident); abandon a running attempt (out_tokens > 4000) when the feature is at or below theta. Logprobs are present for all 510 attempts (no missing, lengths equal generated tokens; `load_diag.json`). Abandoned attempts score incorrect and cost 4,000 generated tokens plus the prompt tokens of requests started before token 4,000.
- Development (51 problems, 153 attempts, 103 still running at 4k): frozen theta = 4.956 (`analysis.json: freeze`): 12 attempts abandoned, mean saving 786 generated tokens per attempt, lost-correct rate 1.96% (limit 2%). Dev hull members: abstain-all, cap 8k, cap 38k, RESTART (with input tokens: abstain, 8k, 12k, 24k, 38k, RESTART). Dev arm points (accuracy, mean tokens): cap 8k 0.418 / 5,609; cap 12k 0.471 / 7,444; cap 16k 0.503 / 8,572; cap 24k 0.549 / 9,346; cap 38k 0.562 / 9,613; RESTART 0.582 / 12,923; rule 0.542 / 8,827.
- Gate: bootstrap of development problems with theta re-fitted in each of 2,000 resamples (39 resamples had no admissible theta and were excluded; counting them as zero difference gives the same conclusion): SD of the paired difference 2.5 points at 51 problems; MDE scaled to 119 problems = 4.61 points against random abandonment and 4.57 against the hull (zero-filled variant 4.59 / 4.55), above the 4.4-point limit -> stop as imprecise.
- Known-answer tests (dev): planted feature marking eventually-wrong attempts gives zero loss and 4,533 tokens saved per attempt (passed); shuffled feature (200 shuffles, theta refitted): mean difference from random abandonment +0.0028 in-sample and -0.0011 cross-fitted, both within 0.005 (passed).

## Results
Registered rows (diff_frontier, its bounds, diff_random bounds, loss_test_p, saved_tokens_lower_bound): not measured (null in `metrics.json` / `per_unit.jsonl`), neither win nor kill row evaluated. Development-only, in-sample (descriptive, no claim): rule minus random abandonment +1.1 points [-2.2, +4.4]; minus hull +0.9 points [-2.5, +4.2] at 8,827 vs. matching tokens (`analysis_dev.json: dev_in_sample`). The predicted effect in the prereg model was +4.4 points; the development interval contains 0 and +4.
Not produced because evaluation was not read: evaluation arms table, certificate (seed 151 exact binomial and saving bound), cap planner, break-even price range, clue tables for abandoned versus kept attempts, DeepConf-style online stop (code written in the script, not run), and the audit of lost-correct events and sampled rival disagreements (no evaluation disagreements exist yet). EAT (entropy after a forced end of thinking), ThinkBrake and short-m@k are not measurable on stored data (stated gap). Cap arms are conditional on C-0167.

## Deviations
- Abandonment cost is the 4,000-token cap itself (no stored replay state at 4k); affects_decision: false.
- The gate treats resamples without an admissible theta as excluded (sensitivity with zeros reported); the prereg did not specify this.
- Not a deviation: the missing evaluation outputs (arms, certificate, planner, DeepConf-style row, audit) follow from the prereg's own stop path at the precision gate.
- Compute: 0 GPU-h; jobs in `results/jobs.jsonl`.

```exec-report
status: done
gpu_h_used: 0.0
results_dir: experiments/E-0153/results
sanity_test_passed: true
smoke_passed: true
infeasible: true
deviations:
  - {what: "abandonment cost", registered: "tokens generated so far at the 4000 checkpoint", ran: "4000 generated tokens (no replay state at 4k exists)", affects_decision: false}
  - {what: "gate resamples without an admissible theta", registered: "unspecified", ran: "excluded; zero-filled variant gives the same conclusion", affects_decision: false}
changed_files_outside_experiment: []
summary: "Infeasible by the registered precision gate (MDE 4.61 vs random / 4.57 vs hull > 4.4 points on the 51 dev problems scaled to 119; evaluation not run, as the prereg requires). Gate stop: MDE 4.61 / 4.57 points at 119 problems exceeds 4.4; theta=4.956, dev saving 786 tokens/attempt at 1.96% loss; known-answer tests passed; evaluation not read, registered rows null"
```

~~~brief
**What changed.** E-0153 (confidence-based abandonment at 4,000 tokens) stopped at its registered precision gate: it cannot resolve effects below about 4.6 points with 119 problems, so no verdict was produced.
**What was run.** A CPU replay of the stored Euler attempts of gpt-oss-120b: on 51 development problems a log-probability confidence threshold was frozen (abandon running attempts at 4,000 tokens when the lowest 2,048-token window confidence is low), and the precision of its comparison with random abandonment and with fixed caps and restart was estimated by bootstrap with the threshold refitted each time.
**Result.** Development threshold saves 786 generated tokens per attempt at 1.96% lost correct answers. The minimum detectable effect at 119 problems is 4.61 points against random abandonment and 4.57 against the cap mixtures, above the 4.4-point limit, so the registered win and kill rows were not evaluated. Development-only, in-sample differences are about +1 point with intervals from -2.5 to +4.4.
**Checks.** The planted-feature test saved 4,533 tokens per attempt with zero loss; the shuffled-feature test gave a mean difference from random of +0.003 (within 0.005). The smoke run on 90 problems passed. Zero GPU hours.
**Caveats.** The evaluation problems were not read, so there are no evaluation arms, certificate, planner, break-even range or audit; early-exit methods that force an end of thinking (EAT), ThinkBrake and short-m@k are not measurable on stored data. Abandonment is charged as 4,000 tokens because no replay state exists at 4,000.
~~~
