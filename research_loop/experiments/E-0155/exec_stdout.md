# E-0155 execution report (joint-lateness abstention replay)

E-0155 was to test whether cancelling a triple of attempts when none has finished by a checkpoint loses fewer correct answers than random cancellation at equal token saving, on the stored E-0107 gpt-oss-120b Euler bank (170 problems, seeds 151-153, one triple each). The prereg's own checkpoint rule stopped it: the number of problems where continuing is right and cancelling everything unfinished is wrong, sum(L), is 7 at the 16,000-token checkpoint and 11 at 12,000, both below the required 12.25, so the run is infeasible by the registered stop path and no gate outcome was computed.

## What ran
- `code/e0155_joint.py` (CPU job through `python -m rloop job --exp E-0155 --profile cpu`, 42 s). It reuses the E-0150/E-0153 loaders: attempts, replay states, request logs with prompt tokens, the E-0150 label overrides (pe776 seed 151 relabelled correct), the same E-0107 normaliser. Plurality of three attempts with ties to the lowest seed; the attempt state at t is "running" if it generated more than t tokens, otherwise it has finished (submitted, or terminal failure with its final text kept).
- Preflight (`results/analysis.json: preflight`): all 170 problems have exactly the three seeds; finish kinds separate submission from terminal failure (385 submitted, 124 stopped after unsubmitted messages, 1 length); no request retries; generated tokens summed over requests equal the stored out_tokens for 510 of 510 attempts. Passed.
- Checkpoint rule, evaluated before any gate outcome: L = continuation (plurality of 3 at the 38k cap) correct and cancel-all-unfinished wrong. sum(L) = 7 at t = 16,000 and 11 at t = 12,000, threshold 12.25. For a lossless gate the MDE-to-maximum-effect ratio 2.8/sqrt(sum L) would be 1.06 and 0.84, above the registered 0.8. Result: infeasible; no metrics written (`metrics.json` and `per_unit.jsonl` hold null, one row per problem for each of the three registered metrics; precheck passes).
- Not run, because the prereg stops here: gate flags, capture, advantage over random cancellation and over the mixture frontier (plurality of 3, one and two attempts at caps 8k-38k, short-1@3 of arXiv:2505.17813, agreement stop), break-even price range, token and logprob clues for gated problems, known-answer tests (planted and shuffled gate), the audit of problems with L or gain equal to 1. The audit script and tests are in the code but unexecuted, so they are untested. Online DeepConf and ESC are excluded by the prereg (a stated gap); EAT is not measurable on stored logs.
- Smoke: loading and the checkpoint rule ran first on a 40-problem subset (sum(L) 1 and 2: stop), then on all 170.

## Results
| quantity | value (file) |
|---|---|
| sum(L) at 16,000 tokens | 7 (`analysis.json: sum_L_by_t`) |
| sum(L) at 12,000 tokens | 11 |
| lossless-gate MDE / max effect | 1.06 and 0.84 (limit 0.8) |
| capture, advantage over random, advantage over frontier | not measured |

Deviations: none (stopping at the registered run condition is the prereg's own stop path). The prereg says "write no metrics"; null rows were written instead because the engine expects the files.

```exec-report
status: done
gpu_h_used: 0.0
results_dir: experiments/E-0155/results
sanity_test_passed: false
smoke_passed: true
infeasible: true
deviations: []
changed_files_outside_experiment: []
summary: "Infeasible by the registered run condition: sum(L) = 7 at 16k and 11 at 12k, below 12.25 (170 problems, 3 seeds each); gate, frontier and audit parts not run; preflight passed, known-answer tests not reached"
```

~~~brief
**What changed.** E-0155 (joint-lateness cancellation replay on stored Euler triples) did not run to a verdict: it is infeasible by its own registered run condition.
**What was run.** The stored gpt-oss-120b Euler attempts (170 problems, three seeds each) were loaded, the preflight on submissions, terminal failures and token accounting was checked, and the checkpoint rule counted the problems where continuing gives a correct plurality answer but cancelling every unfinished attempt does not.
**Result.** That count is 7 at 16,000 tokens and 11 at 12,000 tokens, below the required 12.25, so even a perfect gate could only be resolved at 1.06 and 0.84 times its maximum effect (limit 0.8). Capture, the advantage over random cancellation and over the mixture frontier, and the break-even price range were therefore not computed.
**Checks.** Preflight passed (all 510 attempts have complete token logs, no retries). The known-answer tests and the audit were not reached and are untested in code. Zero GPU hours.
**Caveats.** Same Euler bank as before, so any later pilot is not confirmatory; online DeepConf and ESC remain an open gap, and the early-exit method that forces an end of thinking (EAT) is not measurable on stored data.
~~~
