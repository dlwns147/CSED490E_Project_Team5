E-0151 (calibration cost of sequential certification) was run as a CPU Monte Carlo (10,000 simulated runs per cell, 6 cells, 0 GPU-h). Sequential betting did NOT certify with fewer calibration problems than the two-look procedure at the design point: mean 159.8 vs 147.7 problems (ratio 1.082, paired difference +12.2 problems, SE 0.87), with certification probability 0.717 vs 0.892. The win rows are not met; the kill row (ratio above 0.97) is met. The known-answer tests passed.

## Question
Does betting (anytime-valid, checked after every problem) certify the stop rule with fewer calibration problems than a two-look exact procedure?

## What ran
- Code: experiments/E-0151/code/sim.py (numpy/scipy, bfcl venv, run via `rloop job --exp E-0151 --gpus 0 -- srun ... sim.py [smoke]`). Smoke run (200 runs) passed first; full run job 20261204-215650_f4a72b_e0151full, rc 0, 0.0 GPU-h, a few seconds.
- Population (design point): loss ~ Bernoulli(0.01); saving = Uniform(0,20k) tokens w.p. 0.2 else 0 (mean 2,000), independent. Interpretation of "scaled by 38k": the betting bound uses range B=38,000 tokens (saving/38k in [0,1]). Requirements: lost-correct rate < 0.05 and mean saving > 500 tokens, each at delta=0.05, both must pass; 300-problem max.
- Betting: two plug-in (aGRAPA-style, predictable) betting e-processes (loss: H0 p>=0.05; saving: H0 mean<=500), crossing 1/0.05 checked every problem (running max), stop when both crossed; non-certified runs are charged 300.
- Fixed-n ("procedure 2"): exact binomial loss test + saving betting e-value at one planned n. Two-look ("procedure 3"): same tests at n=72 and a final n, each at delta/2, certify at first look that passes. Planned n from a separate pilot (4,000 runs, seed 9001, design point): fixed n=124 (pilot joint power 0.823); two-look final n=173 (0.888). Non-certified runs charged the planned/final n.
- Secondary cells: loss 0, loss 0.025, saving prob 0.1, 0.4, plus the boundary loss 0.05. Planned n kept from the design point.
- Amortized tokens: (n*10,300 + D*(10,300 - 2,000*certified))/D, calibration problems charged full generation, true mean saving 2,000. No stored model attempts are touched, so finish rates / token traces do not apply (all tokens are simulated).

## Results (design point, 10,000 runs; results/summary.json, metrics.json, per_unit.jsonl)
| Procedure | mean n | median n | certify prob | tokens/problem D=1000 | D=10000 |
|---|---|---|---|---|---|
| betting | 159.8 (SE 1.04) | 107 | 0.717 | 10,512 | 9,030 |
| two-look (baseline) | 147.7 (SE 0.44) | 173 | 0.892 | 10,037 | 8,668 |
| fixed-n | 124.0 | 124 | 0.822 | 9,932 | 8,783 |

Predicted: ratio <= 0.85 (win), certify difference > -0.02; observed ratio 1.082, certify difference -0.175 vs two-look (-0.105 vs fixed-n). Betting mean n among certified runs only: 104.5 (median 107), i.e. it stops earlier when it certifies but fails to certify in 28% of runs, which are charged 300.
Secondary ratio betting/two-look mean n: loss0 0.609 (betting 73.1, certify 1.000 vs 0.987); loss0.025 1.503; saving0.1 1.486; saving0.4 1.220; boundary 1.684. So betting is cheaper only when loss is 0 (it needs about 60 problems, the loss-test floor; two-look needs 72 or 173).

## Checks
- Known answer: at loss 0.05 certification frequency betting 0.0495, fixed 0.0466, two-look 0.0369, all <= 0.057 (pass). With zero losses the exact loss test first passes at n=59 (pass); betting loss test first crosses at n=60.
- Prereg expectation "about 59 problems" does not hold here: the saving test (range 38k, 80% of problems saving 0) is the binding requirement, giving planned n=124 / 173, not 59.

## Deviations
- Plug-in betting hyper-parameters (pseudo-observation at null mean, variance floor 1e-3 for saving, lambda caps) are my choices, not tuned on results; a different betting strategy or futility stopping could change the sequential result. affects_decision: false (procedure details left open by the prereg).
- "Scaled by 38k" read as the bounded-range B. affects_decision: false.

## Related work
Conformal Thinking (arXiv:2602.03814) and "When Does Learning to Stop Help?" (arXiv:2606.30852) calibrate stop rules with fixed-sample guarantees; testing by betting / e-values (Waudby-Smith and Ramdas; Ville's inequality) give the sequential alternative tested here. In this simulation the anytime-valid check buys earlier stopping when it succeeds but costs power at a 300 cap.

## Caveats
Simulated assumed population, one betting strategy, no real Euler traces; planned n from a separate pilot with Monte Carlo error; secondary cells use design-point planned n.

```exec-report
status: done
gpu_h_used: 0.0
results_dir: experiments/E-0151/results
sanity_test_passed: true
smoke_passed: true
infeasible: false
deviations:
  - {what: "betting hyper-parameters and reading of 'scaled by 38k'", registered: "unspecified", ran: "plug-in aGRAPA betting, range 38k, variance floor 1e-3", affects_decision: false}
changed_files_outside_experiment: []
summary: "Betting mean 159.8 vs two-look 147.7 calibration problems (ratio 1.082), certify 0.717 vs 0.892; win rows not met, kill row met; known-answer tests pass; 0 GPU-h"
```

~~~brief
**What changed.** E-0151 (calibration cost of sequential certification) ran: betting needed 159.8 calibration problems on average versus 147.7 for the two-look procedure, so it was not cheaper.
**What was run.** A CPU simulation of 10,000 runs per cell comparing betting checked after every problem, a single planned-n test, and a two-look test, on the same simulated samples (loss rate 0.01, saving 2,000 tokens on average).
**Result.** Predicted ratio at most 0.85; observed 1.082 (paired difference +12.2 problems, SE 0.9). Certification probability 0.717 for betting versus 0.892 for two-look (predicted not worse than -0.02). Betting is cheaper only with zero losses (73 vs 120 problems).
**Checks.** At the boundary loss rate 0.05 all procedures certified at most 5% of runs; the exact loss test first passes at 59 problems with zero losses. No deviations that change the comparison.
**Caveats.** Simulated population with assumed values, one betting strategy, no real Euler traces; the saving requirement, not the loss test, sets the sample size (124 and 173 problems, not 59).
~~~
