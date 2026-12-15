E-0122 (any-position printed-gold scan) ran on CPU only (0 GPU-h). Over all 510 E-0107 Euler attempts (170 problems x 3 seeds), the gold answer never appears in any tool output delivered in a wrong attempt: h = 0.000 (0 of 250 wrong attempts, 0 of 100 problems with a wrong attempt), against shuffled-gold h 0.0002 and 246 of 260 correct attempts showing gold (positive control, floor 138). Details: `experiments/E-0122/exec_report.md`, `results/analysis.json`, `results/metrics.json`, `results/post.json`.

Predictions: kill row (h_hi < 0.05) met: h_hi = 0.000 (bootstrap), exact 97.5% bound 0.0215 per problem. Win row (h - shuffled lower bound > 0.02) not met: lower bound -0.0005. Whether the 0.02 question is closed depends on the interval: bootstrap upper 0.000 (< 0.02) versus exact Clopper-Pearson 0.0215 (just above 0.02).

Deviations: percentile bootstrap is degenerate at zero events, so the exact bound was added; one fixture expectation ("2-3") was corrected and the tokenizer regex tightened before any full run (after the pe153 one-item check, which had no hit).

```exec-report
status: done
gpu_h_used: 0.0
results_dir: experiments/E-0122/results
sanity_test_passed: true
infeasible: false
deviations:
  - "bootstrap interval degenerate at zero events; exact Clopper-Pearson upper bound 0.0215 added as descriptive supplement"
  - "one wrong fixture expectation (2-3) corrected and tokenizer regex tightened for scientific notation after the pe153 one-item check, before the full run"
changed_files_outside_experiment: []
summary: "0 of 250 wrong E-0107 Euler attempts print the gold answer in any delivered tool output (h=0.000, shuffled 0.0002); 246 of 260 correct attempts do; kill row met, win row not met"
```

~~~brief
**What changed.** E-0122 (any-position printed-gold scan) found that in the E-0107 Euler bank, no wrong attempt ever printed its gold answer anywhere in the tool output it saw: 0 of 250.
**What was run.** A CPU-only scan of every integer and decimal in every delivered tool output of 510 attempts (170 problems, 3 seeds), checking numeric equality with the gold answer, against a control using other problems' golds.
**Result.** Hindsight headroom h = 0.000 (upper bound 0.000 by bootstrap, 0.0215 by exact bound) versus the predicted kill threshold of 0.05; shuffled-gold h was 0.0002, so the difference lower bound is -0.0005 against the win threshold of 0.02. Correct attempts show gold in 246 of 260.
**Checks.** Tokenizer fixtures, planted test (10 of 10) and positive control (246 of 260, floor 138) all passed. Deviation: the bootstrap is degenerate at zero events, so an exact bound was added; one fixture expectation was corrected.
**Caveats.** One bank, one frozen literal-number reader class (no spelled-out or scientific numbers); the exact bound 0.0215 does not fully exclude a 2-point headroom.
~~~
