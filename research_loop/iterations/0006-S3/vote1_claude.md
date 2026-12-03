Calibration has passed. No hypothesis is `supported`, so S4 is not allowed, and no experiment is active, so S7 is not allowed either. Iteration 6 produced ten `hypothesized` claims (C-0044 to C-0053). Its synthesis agrees on one next measurement: a 0-GPU contrast on the stored E-0035 same-problem pairs. That makes S1 the right stage. Its job is to lock one minimal, executable prereg and nothing more.

- **What the prereg covers:**
  - M1, the exact stored-row decomposition O₂−AC₂, with the positive-part term checked on the rows rather than assumed (C-0045).
  - M2, an unstratified rate per signal, measured only on discordant pairs whose two answers differ. Signals: log tokens, tool calls, finish reason and truncation. Provenance is excluded because C-0043 is parked and G-0007's revive_if is not met (C-0044).
  - The count of discordant pairs whose two answers normalise to the same value. This is the rule-14 check of the grader on the 43 empty-boxed MathConstruct rows (C-0048).
- **Power gate first (rule 11).** A CPU preflight counts the mixed-outcome problems and computes s_D and the MDE for each family. Plausible within-pair deviations are about 0.1–0.17 (C-0032: 0.33–0.62), and Euler has only about 24 pairs, so the Euler cell is probably underpowered. Any cell whose MDE exceeds the plausible effect is registered as infeasible and not run. It must not be reported as a null.
- **Deferred:** the V/S-stratified test for C-0049 waits until a synthetic-null fixture shows that its stratification does not manufacture discrimination. M5 and M6 need new GPU generation and are also deferred.
- **Process risk:** four S1 iterations failed to lock because the designs grew too large, and this synthesis was rejected twice. The prereg therefore needs a row manifest, code path, comparators and known-answer test, and nothing else.

```vote
next: S1
focus: [C-0044, C-0045, C-0048]
reason: "Lock one minimal 0-GPU prereg on stored E-0035 pairs (preflight MDE gate, then M1 exact decomposition + M2 within differing-answer discordant-pair rates for non-provenance signals + same-answer discordant count) to test difficulty-only vs artifact explanations before any S4"
est_cost_gpu_h: 0
unresolved_fatal:
  - "C-0049 V/S stratification may manufacture within-pair discrimination (Conflict 3); excluded from the S1 prereg until a synthetic-null fixture clears it"
kill: []
park: [C-0052]
kill_direction: false
exploration_exception: false
calibration_passed: null
escalate: false
escalate_reason: ""
```