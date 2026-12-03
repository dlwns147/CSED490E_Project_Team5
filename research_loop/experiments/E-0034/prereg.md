# Preregistration — E-0034: HEADROOM-3

- Type: diagnostic
- Target claims: C-0040 (scoped from C-0033), C-0025
- Replaces E-0030 / E-0032 (Codex pre-flight STOPs). Script poc/headroom.py sha256 ed1dc68443f647fe… — its docstring below is the complete design; nothing else in this file overrides it.

```
HEADROOM-3 (rloop E-0034, registered 2026-12-02 before any outcome is read; replaces E-0030 and E-0032, both stopped at Codex pre-flight).
Claim decided: C-0040 (a scoped version of C-0033). For each family, is the priced headroom of a perfect verifier with optimal stopping,
measured on RECORDED labels and RECORDED tokens over a FIXED a-priori comparator of the same class, below 2.0 U?  C-0033 itself
(correct evaluation, strongest comparator) stays open.  Zero GPU: stored attempt rows only, run in poc/ on gpu-server.

Model.  u(y, cost) = 100*y - 0.5*cost/1000 (tir_score.U).  For problem i and an ordered 3-tuple of distinct stored seeds (all tuples are
averaged; seeds are exchangeable), C_k = tokens of the tuple's first k attempts, and
  O_K = max_{k<=K} [100*max_{j<=k} y_j - 0.5*C_k/1000]   (prefix oracle: perfect verifier plus optimal stopping; a pathwise upper bound
                                                         for every policy that draws <= K of these attempts in order and returns one)
Comparators (same class, fixed a priori):
  K = 2: ONE (attempt 1).
  K = 3: ASC-2 (stop when attempts 1 and 2 agree and are non-empty, answer = attempt 2; else draw attempt 3, answer = last non-empty).
  ASC-2 is also reported against O_2, descriptive only.
  Agreement: Euler string equality; OR vsimpl_or.same on or_reader values (as E-0026); MathConstruct identical normalised boxed text.
  H_K(i) = tuple mean of O_K - comparator;  H_K = mean_i H_K(i).
Decision per (family, K), 6 cells.  Percentile bootstrap, B = 20000, clustered by problem (MathConstruct by source problem), simultaneous
quantiles 0.05/12:
  UCL < 2.0          -> NO USEFUL HEADROOM (C-0040 supported for that cell)
  LCL > 2.0          -> HEADROOM (C-0040 refuted)
  otherwise          -> IMPRECISE
Cost sensitivity: every zero-token or error-finish row is repriced at the family's maximum recorded attempt tokens; a decision that flips
under the sensitivity is reported IMPRECISE.
Descriptive: pass@1, pass@K, PHP (stored: Euler php_eul_s73, OR php_or_r_s73) and O_K - PHP.
Populations, asserted by size: Euler 170 (seeds 1-6; ma_effort.ans + RC.norm); OR 2,596 (seeds 1, 2, 5; or_reader); MathConstruct 276
(OWN-EF seeds 1-12; stored `correct`).  Each must have exactly one row per seed, else INFEASIBLE.  Graded-right MathConstruct rows with
empty stored boxed text are counted.
Known-answer test (`ka`, must PASS first; run() refuses otherwise): synthetic replicates of 6 cells analysed with the registered procedure,
truths from an independent vectorised simulation (truth_mc, 10^6 draws).  PASS iff all 6 intervals jointly cover in >= 184 / 200.
Not in this lock: grading bounds; PHP-class comparators as decision cells; signal-conversion policies (C-0034/35).
usage: python headroom.py ka | run.  ka writes host/rloop/experiments/E-0034/ka_result.json; run writes nothing.
```

## Budget
- 0 GPU-h; Slurm CPU (KA) and gpu-server CPU (run).
