# Preregistration — E-0046: GATE-NC, a token-gated second attempt with a label-free shorter-attempt selector (standard NO-CHECK setting)

- Type: poc
- Setting: (iii) no check (the standard setting)
- Target claims: C-0046, C-0047, C-0054
- Origin: operator delegate. Loop iteration 10 proposed it but its synthesis was not approved. Script poc/gate_nc.py sha256 b8e11172bb234f9c…; docstring = design. Sanity (tau = inf → ONE, tau = 0 → ALWAYS) passed exactly on real rows before any arm comparison was read.

```
GATE-NC (rloop E-0046; operator-delegate minimal core of loop iteration 10, whose synthesis again failed to lock).  STANDARD NO-CHECK setting
(iii): no checker, no self-test, no labels at decision time.  Zero GPU: stored independent attempts (re-solves are stored attempts of other seeds).

Method GATE-SHORT_tau: take attempt 1.  Buy attempt 2 iff attempt 1's generated tokens exceed tau (long attempts are hard ones; unfinished attempts
are long).  If attempt 2 is bought, answer with the SHORTER of the two (fewer generated tokens; tie -> attempt 1),
a label-free selector (E-0040: the shorter attempt is right in 0.66 of MathConstruct one-right pairs).  Every bought token is charged.
tau is chosen by 5-fold cross-fitting over PROBLEMS: on the 4 training folds, the tau in a fixed grid (the 10th..90th percentiles of the family's
attempt-token distribution, step 10, plus +inf) that maximises mean utility; applied to the held-out fold.  So the reported policy is held-out.
Model (C-0046): buying pays where 100 * p(1-p) * (2r-1) > c_2, i.e. at mid difficulty; tokens of attempt 1 are a pre-payment proxy for p.
Arms (rotations: attempt 1 = seed s, attempt 2 = seed s+1, 3rd = s+2, wrapping; all rotations averaged, problem-clustered):
  ONE; ALWAYS-SHORT (tau = 0); GATE-SHORT (cross-fitted); ASC-2; HINDSIGHT-BUY (buy iff it raises this problem's utility, shorter selector: an
  upper bound for any gate with this selector).  PHP for Euler on its own base (seed 5 rotation only; stored php_eul_s73).
Report (primary, the user's rule): every arm's ACCURACY and MEAN TOKENS, paired accuracy and token differences vs ONE / ASC-2 / PHP with
problem-clustered 95% intervals (B = 20000, seed 20261204), Pareto dominance; utility U = 100*acc - 0.5*ktok secondary.
Registered decision: GATE-SHORT "improves the trade-off over ONE" on a family iff its accuracy gain has a 95% lower limit > 0 AND
(its accuracy gain per extra kilotoken) exceeds ALWAYS-SHORT's (point estimates); "beats PHP" (Euler) iff accuracy difference lower limit > 0 at
fewer or equal tokens, or equal accuracy (interval containing 0) at significantly fewer tokens.  Otherwise not shown.
Sanity (run first, `sanity`): tau = +inf reproduces ONE exactly and tau = 0 reproduces ALWAYS-SHORT exactly on the real rows.
usage: python gate_nc.py sanity | run   (gpu-server, stored rows; writes nothing)
```
