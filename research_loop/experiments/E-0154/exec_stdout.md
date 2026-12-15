Fix round (per-unit rows) for E-0154: per_unit.jsonl now has one row per evaluated problem count n (59..170) for power with three seeds and one seed, allowed loss count and attempts, plus the single exact n80_ratio (0.766, unchanged; computed by experiments/E-0154/code/per_unit_from_per_n.py from per_n.json, job rc 0, 0.0 GPU-h). Precheck's only remaining note is the unit count of n80_ratio, listed as a deviation below.

E-0154 (can three seeds per problem shrink a valid loss certificate) was an exact CPU computation over n = 59 to 170 problems. A worst-case-valid total-count test with three attempts per problem first reaches 80% power at n=95 problems (ratio 95/124 = 0.766 against the one-seed exact binomial baseline at 124, the E-0151 two-look baseline's single-test planning value), so the win row (ratio below 0.80) is met and the kill row (above 0.85) is not. This holds only for independent seeds; with fully shared outcomes the requirement returns to 124. The known-answer tests passed.

## Question and method
Smallest problem count with 80% power for a valid three-seed test. Each problem has K lost attempts out of 3, K independent across problems; null E[K]/3 >= 0.05 over every distribution on {0,1,2,3} (boundary E[K]=0.15, two free parameters; stochastically larger K only lowers the cdf, so the boundary is the worst case). Statistic: total lost attempts, reject if <= c(n), c(n) the largest c with maximum null probability <= 0.05 (+1e-12). Maximisation: 401x401 grid over the boundary, Nelder-Mead refinement from the grid argmax at c and c+1, and a 1201x1201 confirmation grid at n = 59, 94, 95, 124, 170. Power: true loss rate 1%, independent seeds, P(Bin(3n,0.01) <= c). Code: experiments/E-0154/code/exact.py; run through `rloop job --exp E-0154 --profile cpu` (smoke at n<=70 first, then full; job 20261204-223813_03cc36_exact rc 0, 170 s, 0.0 GPU-h; earlier full runs ended rc 1 only from a JSON-serialisation error after/while writing and were rerun).

## Results (results/summary.json, per_n.json, metrics.json, per_unit.jsonl; deterministic, no seeds)
| n | c(n) | worst null prob (margin to 0.05) | next c null prob | power 3 seeds | one-seed c / power |
|---|---|---|---|---|---|
| 59 | 0 | 0.0485 | 0.0522 | 0.169 | 0 / 0.553 |
| 94 | 3 | 0.0479 | 0.0509 | 0.688 | 1 / 0.758 |
| 95 | 4 | 0.0488 | 0.0634 | 0.841 | 1 / 0.754 |
| 99 | 4 | 0.0412 | 0.0537 | 0.821 | 1 / 0.739 |
| 106 | 5 | 0.0399 | 0.0957 | 0.898 | 1 / 0.714 |
| 124 | 6 | 0.0495 | 0.0523 | 0.917 | 2 / 0.872 |
| 170 | 11 | 0.0355 | 0.0694 | 0.994 | 3 / 0.908 |
Worst null distributions (K=0,1,2,3) at n=95: (0.9465, 0.0052, 0, 0.0483); at n=94 and 124 it is the fully shared pattern (0.95, 0, 0, 0.05). Smallest margin over all n: 2.4e-5. Fine-grid worst values agree with the refined ones (e.g. n=95: 0.0488 at c=4, 0.0634 at c+1). Per-n rows for all n are in per_n.json.
Predicted vs observed: n80_ratio three_seed predicted win below 0.80 (p 0.15) / kill above 0.85 (p 0.65); observed 0.766 (n80 = 95; one-seed n80 = 124 reproduced). Attempts generated: 3n = 285 versus 124 for the baseline (2.3 times as many), or 95 problems against 124.
Sensitivity (not used for the verdict; beta-binomial correlation, n80 using the same c(n)): independent 95, rho 0.05 -> 95, 0.1 -> 95, 0.3 -> 101, 1 -> 124. Power at n=95 falls from 0.841 (independent) to 0.832 (0.05), 0.824 (0.1), below 0.8 at 0.3.
Tokens, finish rates: not applicable, no model attempts; the model is purely binomial counts.

## Checks
Hand value n=59, c=1 (1% one-loss, 4.67% three-loss) = 0.0519 (matches 0.052) and the worst-case null at c=1 exceeds 0.05, so c(59)=0. The shared pattern gives Bin(n,0.05) at floor(c/3) to 3e-16 for all n and never exceeds the worst case. With correlation 1 the power equals the one-seed power at n=124 (and equals Bin(n,0.01) at floor(c/3) for every n); one-seed n80 = 124 as registered. One reporting deviation: n80_ratio is a single exact number derived from the 112 per-n rows; per_unit.jsonl now carries those per-n rows (power for three seeds and one seed, allowed loss count, attempts; 673 lines) next to it. The precheck still prints its unit-count note for n80_ratio, which cannot be satisfied without inventing replicates.

## Related work
Conformal Thinking (arXiv:2602.03814) and "When Does Learning to Stop Help?" (arXiv:2606.30852) use one fixed-sample calibration draw per problem; this test is a clustered worst-case-valid exact test, the clustered counterpart of E-0151's exact loss test.

## Caveats
Deterministic and assumes independent problems and a 1% loss rate. The saving test of E-0151 is not included, so this is the loss certificate only. The win applies to the total-count statistic with independent seeds; real cross-seed correlation would erase it (rho 1 gives 124), and the extra generation (3n attempts) is not charged in the ratio. The worst-case maximisation is a grid plus local refinement, not a proof.

```exec-report
status: done
gpu_h_used: 0.0
results_dir: experiments/E-0154/results
sanity_test_passed: true
smoke_passed: true
infeasible: false
deviations:
  - {what: 'n80_ratio unit count', registered: 'Size: exact computation over n=59..170', ran: 'n80_ratio is one exact derived number computed from the 112 per-n rows (n=59..170), not a per-problem sample; metrics.json and per_unit.jsonl hold it once, and per_unit.jsonl also holds the 112 per-n rows of power_three_seed, power_one_seed, allowed_loss_count and attempts', affects_decision: false}
changed_files_outside_experiment: []
summary: "Three-seed valid total-count test first reaches 80% power at n=95 (ratio 0.766 vs 124); win row met, kill row not; known-answer tests pass; 0 GPU-h"
```

~~~brief
**What changed.** E-0154 (three seeds per problem for a valid loss certificate) ran: the test reaches 80% power at 95 problems against 124 for one seed, a ratio of 0.766.
**What was run.** An exact computation for 59 to 170 problems of the smallest problem count with 80% power for a worst-case-valid test on the total number of lost attempts out of three per problem, compared with the one-seed exact binomial test.
**Result.** Predicted win if the ratio is below 0.80 and kill if above 0.85; observed 0.766, so the win row is met. It uses 285 attempts instead of 124. With correlation 0.3 across seeds the count is 101, and with fully shared outcomes it is 124.
**Checks.** The hand value 0.052 at 59 problems, the shared-outcome identity and the one-seed count of 124 all matched; the only deviation is that n80_ratio is one exact derived number, with the 112 per-n rows supplied in per_unit.jsonl.
**Caveats.** Assumes independent seeds and a 1% loss rate, covers the loss test only, does not charge the extra generation, and the worst-case search is a grid with local refinement.
~~~
