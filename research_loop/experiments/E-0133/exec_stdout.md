E-0133 (OWNADJ-3, blind audit of the strict judge's precision on our 45 accepted own proofs) was stopped at its preregistered planted-operating-characteristics gate. The join test passed (73/73 rows, 45 accepted / 28 rejected under the repaired parser, 44 under the old one) and the Step-2 hypergeometric coverage passed (0.92 to 1.00), but the required power of the capped procedure was not met: P(SHORTFALL) at precision 0.79 is 0.70 / 0.59 for detection 0.9 (needs >= 0.80), and 0.45 / 0.37 for detection 0.7 (needs >= 0.40). Per the prereg this is INFEASIBLE by design, so no proof was labelled, there is no K or adequacy bound, and nothing is falsified. Details: `experiments/E-0133/exec_report.md`, `results/gate.json`, `results/gate_diag.json`.

Diagnostic: the failure is structural. Even without clustering, undecidable outcomes or the 14-item cap, P(SHORTFALL) is 0.76 at detection 0.9; a perfect labeller gives P(Binomial(45,0.21) >= 7) = 0.86, and 0.77 at detection 0.9, so the prereg's hand value of about 0.95 does not reproduce. A K >= 6 threshold gives 0.88 (det 0.9) and 0.67 (det 0.7) under the null 0.06 / 0.02 (binomial, before clustering). Suggested fix: threshold K >= 6 and/or more proofs, then re-run the gate before labelling.

```exec-report
status: done
gpu_h_used: 0.0
results_dir: experiments/E-0133/results
sanity_test_passed: false
infeasible: true
deviations: ["planted gate failed (P(SHORTFALL)=0.703/0.588 vs >=0.80 at prec 0.79 det 0.9; 0.370 vs >=0.40 at det 0.7 ff 0.2); per prereg no proof labelled; metrics.json value lists empty", "undecidable probability 0.05 assumed in simulation; one-item check repeated into results/one_item"]
changed_files_outside_experiment: []
summary: "Join test and step-2 coverage passed, planted power gate failed (unreachable at K>=7 even for an ideal labeller: 0.77), so INFEASIBLE by design; no labelling, no K."
```

~~~brief
**What changed.** E-0133 (blind audit of the strict judge's precision on our 45 accepted own proofs) could not be run as designed: its own pre-labelling power check failed, so we still know nothing new about the judge's precision.
**What was run.** CPU only, 0 GPU hours, no judge call. We checked that the 73 stored proofs join to the 73 stored judge readings (they do, 45 accepted and 28 rejected), and simulated the capped review procedure at precision 0.93, 0.86 and 0.79.
**Result.** The prereg required a probability of at least 0.80 of detecting a shortfall at precision 0.79 with detection 0.9. We got 0.70 without false flags and 0.59 with false flags. At detection 0.7 the requirement was 0.40 and we got 0.45 and 0.37. Under the 0.93 null the false-alarm rate was at most 0.03, as required. One simulation seed, 400 replications per cell.
**Checks.** Join test passed; second-step bound coverage passed (0.92 to 1.00); the power gate failed, so by the prereg the run is infeasible and no proof was labelled. Deviation: simulation assumed a 5 percent undecidable rate, which the prereg does not specify.
**Caveats.** The shortfall is structural: even with a perfect labeller the chance of seeing at least 7 invalid proofs among 45 is 0.86, and 0.77 at detection 0.9, so the preregistered 0.95 estimate does not hold. A threshold of at least 6 invalid proofs, or a larger sample, would fix it; this was not simulated through the full capped procedure.
~~~
