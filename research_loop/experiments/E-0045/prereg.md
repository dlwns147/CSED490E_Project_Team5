# Preregistration — E-0045: CHK-EUL, execution-based checker vs PHP / ASC-2 / ONE on Project Euler

- Type: poc
- Target claims: C-0035, C-0046, C-0047
- Origin: operator delegate. Six S1 iterations failed to lock; iteration 9's own escalation recommended deciding by authority to lock the fresh Euler execution-checker pilot. Script poc/chk_eul.py sha256 318abe084ee30d32…; its docstring is the design. Scorer KA passed (exact).

```
CHK-EUL (rloop E-0045, locked by the operator delegate after six S1 iterations failed to lock; claims C-0035 / C-0046 / C-0047).
Method PoC: an execution-based CHECKER for confident wrong answers, head-to-head with measured baselines on Project Euler (170 problems).

Method CHK (per problem, base attempt b, re-solve attempt r):
  1. take the base attempt b (a stored S0 attempt; its tokens are charged);
  2. CHECK: gpt-oss-120b, S0 tool arm, sees the problem, the base attempt's final answer and its last code blocks, and is told to TEST the answer
     without re-solving at full size (small-instance brute force against the same method, invariants, independent recomputation of a reduced
     case); it ends with \boxed{PASS} or \boxed{FAIL}.  Its tokens are charged.  No answer key is shown;
  3. if FAIL (or no verdict): pay for the re-solve attempt r (a stored independent S0 attempt of another seed: distributionally a fresh attempt)
     and answer with r if r has an answer, else b; if PASS: answer with b.
Model (C-0046 form):  E[U_CHK - U_ONE] = 100*[P(Y1=0, Y2=1, FAIL) - P(Y1=1, Y2=0, FAIL)] - E[c_check] - E[c_2 * 1{FAIL}].
Arms (paired by problem):
  ONE  = base attempt;  ASC-2 = stop-at-agreement on (b, r, third seed), stored;  PHP = stored php_eul_s73 (base seed 5);  CHK.
  Rotations: base seed s, re-solve seed s+1 (s = 1..6, wrapping 6 -> 1); the checker runs once per (problem, base seed) = 1,020 checks.
  The PHP comparison uses the rotation whose base equals PHP's base (s = 5, r = 6).
Registered reads (problem-clustered paired bootstrap, B = 20000, seed 20261203; utility U = 100*acc - 0.5*ktok, every stage charged):
  PRIMARY   CHK - PHP utility and accuracy on rotation 5 (n = 170);  CHK - ONE and CHK - ASC-2 utility averaged over the 6 rotations.
  Decision: CHK beats PHP if the 95% lower limit of CHK - PHP utility > 0; NOT SHOWN otherwise (with the MDE 2.80*SD/sqrt(170) reported,
  so 'not shown' is labelled IMPRECISE when the MDE exceeds |point| + 2 U).
  MECHANISM (descriptive): checker TPR = P(FAIL | base wrong), FPR = P(FAIL | base right), mean checker tokens, the decomposition above,
  verdict-missing rate, finish reasons; per-problem difficulty from the 6 stored seeds (p_hat) vs FAIL rate (inverted-U of C-0046).
Known-answer check (before the run, no model): the scorer on synthetic rows with a planted perfect checker reproduces the analytic gain
  100*P(Y1=0,Y2=1) - E[c_check] - E[c_2*1{Y1=0}] exactly, and a FAIL-always checker reproduces ONE-then-switch accounting.
usage (gpu-server): TIR_ENV=1 POC_BASE_URL=... python chk_eul.py run <shard> <nshards> | python chk_eul.py ka | python chk_eul.py score
Rows: results/x44/agg/chk_eul_s81_<shard>.jsonl.  Temporary files: sandboxes removed by Tool.close() inside tir_submit.solve.
```

## Budget
- At most 6 GPU-h (gpu-server GPUs 6–7: 1,020 checks).
