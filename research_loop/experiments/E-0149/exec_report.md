# E-0149 SPLIT-SCREEN: executor report

E-0149 is a CPU-only, model-based screen. It asks whether a judged generate-then-select split (n attempts, per-attempt cap b, one judge call per completed proof) could beat one uninterrupted attempt at matched charged tokens by enough for a 400-problem held-out run to detect. It used the stored E-0114 bank (rounds 0-3, 30 problems x 4 attempts of gpt-oss-120b, high effort) and its judge reading 1. At the calibrated judge rates (t, f) = (0.85, 0.10), version A, the 95% upper bound of the best split-minus-uninterrupted gain is 0.0 accuracy points (point estimate -0.06), far below the 7-point threshold. The known-answer tests passed (13/20, p, 0.75, plus brute-force checks of the closed form for k = 1..3).

## Setup (as run)
- Script `experiments/E-0149/code/split_screen.py` (loads `strict`, `comp`, `paired_bound` from E-0114's pscreen.py). Commands (CPU, via `rloop job --gpus 0`, `srun -p cpu-max16,cpu-max10,cpu-max24 -q nogpu`, bfcl venv):
  `split_screen.py --bank experiments/E-0114/results --n-problems 1 --out experiments/E-0149/results/one_item.json` then `split_screen.py --bank experiments/E-0114/results --full --results experiments/E-0149/results --draws 1000`.
- Rounds 0-3 only: 120 attempts, 72 completed, 48 truncated at 48k. All 72 completed proofs have a judge row. Cap b truncates stored attempts; completion = completed and T <= b.
- Charged tokens = generated tokens of every attempt (min(T, b)) + judge prompt + judge output tokens of each completed proof. Generation prompt tokens (about 175 per attempt) are reported separately (screen.json, tradeoff_table.csv).
- Selection: uniform among accepted proofs, else lowest-index completed, else failure. Exact expectation over ordered tuples of distinct attempts (4, 12, 24 tuples per problem).
- q(b) = clip((a(b) - f) / (t - f), 0, 1), a(b) = strict acceptance rate among completed proofs at cap b, recomputed in each of 1000 problem-clustered bootstrap draws. Version A: independent validity per proof. Version B: one validity draw per problem (selection cannot help; gain is completion only). Perfect selector: t = 1, f = 0 with q at the calibrated rates.
- Baseline: ONE@cap with caps {8,12,16,24,32,48}k, linearly mixed between adjacent caps to the split's mean charged tokens, with the same q model. Allocations costing more than ONE@48k are "no cost overlap" and excluded (per draw).
- Judge rates (0.85, 0.10) = 17/20 true accepts, 2/20 false accepts on the E-0114 sanity set (sanity.json). E-0137 labels do not exist; f in {0.25, 0.50} is the registered poor-rate range.
- U was not computed (not needed by the prereg's rows).

## Results (all from results/screen.json, results/tradeoff_table.csv, results/metrics.json)
Uninterrupted frontier (calibrated rates; accuracy is model-implied): ONE@8k 4.9% at 7.9k tokens; @12k 6.7% / 11.6k; @16k 18.6% / 15.1k; @24k 28.3% / 21.2k; @32k 34.3% / 26.2k; @48k 39.8% / 33.8k. Completion rate rises 5% -> 60%; strict acceptance among completed 83% -> 60% (43/72 accepted at 48k). Completed proofs accepted vs rejected: mean length 19.8k vs 31.0k tokens; mean token logprob -0.67 vs -0.76 (last 2000 tokens -0.31 vs -0.26).

| Scenario (best over 18 allocations) | Point gain (pts), alloc | 95% upper bound (pts) |
|---|---|---|
| (0.85, 0.10), A (primary) | -0.06, n1_b8k | 0.0 |
| (0.85, 0.10), B | -0.06, n1_b8k | 0.0 |
| (0.85, 0.25), A / B | -0.06 / -0.06 | 0.58 / 0.58 |
| (0.85, 0.50), A / B | +1.75 (n1_b32k) | 10.78 / 9.99 |
| perfect selector, A / B | -0.06 | 0.0 |

Predicted threshold: upper bound above 7.0 points; observed 0.0 at the calibrated rates (30 problems, 1000 bootstrap draws, 1 deterministic bank).
- Real splits (n >= 2) at (0.85, 0.10), A, point gain vs matched-token ONE: n2@8k -13.5 (split 6.6% vs ONE 20.1% at 16.0k tokens), n2@12k -22.9 (8.3% vs 31.3% at 23.7k), n2@16k -16.7 (21.4% vs 38.0% at 31.4k), n3@8k -25.1 (6.6% vs 31.8% at 24.1k). All other n >= 2 allocations (caps >= 24k, or n3 >= 12k) cost more than ONE@48k and have no baseline. n = 1 is the degenerate split (judge cost only): -0.06 to -1.21.
- Oracle: perfect-selector-minus-long is negative for every comparable allocation (e.g. n2@8k -13.5); oracle-minus-selected is <= 0.02 points, since q is clipped at 1 for caps <= 24k at the calibrated rates, so selection has nothing to add there (oracle_comparison blocks in screen.json).
- f = 0.50 UB of about 10 comes entirely from the baseline model: q falls with cap (0.59 at 32k, 0.28 at 48k), so mixing toward ONE@48k lowers the baseline. With a monotone-envelope baseline (may use any lower cap) the f = 0.50 best point gain is 0.0 and UB 0.0 (envelope_baseline_* fields). Replayed spread s_D for the point-best allocation is 0.23 points (A, f = 0.10; degenerate), 3.41 at f = 0.50 (required n about 30 for its 1.75-point gain).
- Decision-rule row hit: upper bound <= 7 points -> no detectable gain at this budget, under these assumptions (interpretation is left to S8).

## Deviations
- Added a sensitivity (monotone-envelope baseline), not in the prereg; it does not change the primary.
- metrics.json also holds the point estimate and the version-B bound; per_unit.jsonl holds the primary bound (one bootstrap unit) and per-problem point-best gains.
- No figures drawn (none required).

## Caveats
Best allocation is picked and scored on the same 30 problems. Only 30 problems x 4 attempts, so every split uses the same attempts as its baseline; the interval reflects problems only, not judge-rate uncertainty. The tests of attempts are not independent draws of the same problem (n = 3 reuses 3 of 4). Logprob clues are descriptive only.

```exec-report
status: done
gpu_h_used: 0.0
results_dir: experiments/E-0149/results
sanity_test_passed: true
smoke_passed: true
infeasible: false
deviations:
  - {what: "added monotone-envelope baseline sensitivity and extra metrics", registered: "primary only", ran: "primary plus sensitivity", affects_decision: false}
changed_files_outside_experiment: []
summary: "Best judged-split gain at (0.85,0.10) version A: point -0.06 pts, 95% UB 0.0 pts (threshold 7.0); real splits lose 13-25 pts at matched tokens; f=0.50 UB 10.8 is a baseline-model artefact (0.0 with envelope baseline)."
```

~~~brief
**What changed.** E-0149 (split screen) ran on the stored E-0114 proofs: under the calibrated judge, the best judged split gains at most 0.0 accuracy points over one uninterrupted attempt at the same tokens (point estimate -0.06).
**What was run.** A CPU-only model of generating 1-3 attempts with a per-attempt cap of 8k to 48k tokens, judging each finished proof, and submitting an accepted one, compared with a single attempt whose cap is set to the same mean charged tokens (judge tokens included).
**Result.** Prediction: upper bound above 7 points to justify a held-out test. Observed at judge rates (0.85, 0.10), 30 problems, 1000 bootstrap draws: upper bound 0.0 points. Real splits with 2-3 attempts lose 13.5 to 25.1 points at matched tokens (for example two attempts at 8k: 6.6% vs 20.1% at about 16k tokens), because few proofs finish under 16k. Perfect-selector ceiling and shared-validity version give the same bound. At false-accept rate 0.50 the bound is 10.8 only through the baseline model, and 0.0 when the baseline may use a lower cap.
**Checks.** Known-answer tests passed (0.65, p, 0.75, brute-force agreement); one-item and full runs completed; zero GPU hours. One added sensitivity, no other deviations.
**Caveats.** Only 30 problems, best allocation scored on the data that picked it, no human labels of own proofs (E-0137 absent), accuracy is model-implied rather than graded.
~~~
