# Preregistration — E-0032: HEADROOM (revised after pre-flight), recorded-label priced oracle headroom over same-class fixed comparators (zero GPU)

- Type: diagnostic
- Target claims: C-0033 (and C-0025)
- Origin: operator delegate, 2026-12-02 — the minimal core of the iteration-1..4 S1 designs. Four S1 iterations without a lock (rejected twice each time); E-0027/E-0028 withdrawn; the iteration-4 draft E-0029 was not locked (F4). Independent check: a Codex pre-flight before any outcome is read.
- Question: is there >= 2.0 U of priced headroom for any sequential independent-attempt policy with <= K attempts (K = 2, 3) over ASC-2, on Euler, OR and MathConstruct?

## Design, decision rule, known-answer test (verbatim from the frozen script poc/headroom.py, sha256 5b6658aac73456b1…)
```
"""HEADROOM (rloop E-0030, registered 2026-12-02 before any outcome is read; claim C-0033, from loop iterations 1-4, minimal core
fixed by the operator directive after four S1 iterations without a lock).  Zero GPU: stored attempt rows only, run in poc/ on gpu-server.

Question: on each family, is there >= 2.0 U of priced headroom for ANY policy that draws up to K independent attempts sequentially
(K = 2, 3) and returns one of their answers, over the strongest fixed baseline of that class (ASC-2: stop when attempts 1 and 2 agree,
else draw attempt 3, answer = last non-empty) — i.e. could even a perfect verifier with optimal stopping pay at this price?

Per problem i and ordered K-tuple of distinct stored seeds (all tuples averaged; seeds are exchangeable):
  u(answer, cost) = 100*y - 0.5*cost/1000 (tir_score.U);  C_k = tokens of the first k attempts of the tuple
  O_K  = max_{k<=K} [100*max_{j<=k} y_j - 0.5*C_k/1000]          (prefix oracle: perfect verifier + optimal stopping; upper-bounds
                                                                  every sequential independent-attempt policy using <= K attempts)
  ASC  = ASC-2 on the first 3 attempts of the tuple (K = 3 tuples; for K = 2 the comparator is the same ASC-2 policy on the
         tuple's first two attempts plus the next seed in tuple order — computed on 3-tuples, so both K share one comparator)
  H_K(i) = mean over tuples [O_K - ASC];  H_K = mean_i H_K(i)
(PRE-FLIGHT REVISION, E-0032: K = 3 comparator ASC-2; K = 2 comparator ONE — same class, fixed a priori; ASC-2 for K = 2 descriptive.
OR agreement = vsimpl_or.same; population sizes asserted; KA tests the registered simultaneous clustered procedure; estimand scoped to
recorded labels and recorded tokens, with a zero-token-row cost sensitivity.)
Decision per (family, K), C-0033 with delta_U = 2.0: simultaneous 95% percentile bootstrap (problem-clustered; MathConstruct clustered by
source problem), Bonferroni over the 6 cells (quantiles 0.05/12, 1 - 0.05/12):
  UCL < 2.0 -> NO USEFUL HEADROOM (C-0033 supported for that cell);  LCL > 2.0 -> HEADROOM (C-0033 refuted);  else IMPRECISE.
Descriptive (no decision): pass@K - pass@1, ONE, ASC and PHP (stored: Euler php_eul_s73, OR php_or_r_s73) utilities; O_K - PHP.
Families / readers: Euler 170 (seeds 1-6; ma_effort.ans + RC.norm string equality, as asc2_offline.py); OR 2,596 (seeds 1,2,5;
or_reader.read / correct, vsimpl_or.same); MathConstruct 276 instances (OWN-EF seeds 1-12; stored `correct`; agreement = identical
normalised boxed text).  Completeness: every population problem must have exactly one row per seed, else the family is INFEASIBLE.
Known-answer test (run first, 'ka'): synthetic families with known E[O_K - ASC] (Monte-Carlo truth from 10^6 draws); the procedure's
95% interval must cover the truth in >= 90% of 200 simulated datasets.  usage: python headroom.py ka | run.  No files written."""
```

## Deferred (iteration-4 design, not in this lock)
- The finite-population grading bound, PHP-class comparators as decision cells, and signal-conversion policies (C-0034/35).
- Known label defects (OR ~half of the audited wrong answers, E-0006) are a stated limitation of every OR cell.

## Budget
- 0 GPU-h; gpu-server CPU minutes.

