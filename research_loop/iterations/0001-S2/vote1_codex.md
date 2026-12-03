[OBS:STATE.yaml][OBS:prev/decision.yaml] Calibration records conflict: the current flag is true, while the previous decision requires an OR re-audit.
[OBS:~/SJ/POSTECH/nlp/host/rloop/experiments/E-0001/audit.json] The available computation audit still fails because corrected OR evaluation is unresolved.
[OBS:~/SJ/POSTECH/nlp/host/rloop/experiments/E-0002/audit.json] The proof baseline audit passes.
[INFER] Return to S0 to reconcile calibration using existing correction work and re-audit; no duplicate inference run is justified yet.
[INFER] The initial reconciliation requires no GPU computation; any necessary execution must receive a separate justified estimate.
[OBS:current/synthesis.md][INFER] Keep the open research questions intact; this prerequisite failure neither falsifies them nor warrants abandoning the direction.

```vote
next: S0
focus: [C-0001, C-0005, C-0024]
reason: "[INFER] Resolve the failed computation baseline audit before relying on the contradictory calibration flag."
est_cost_gpu_h: 0
unresolved_fatal:
  - "E-0001 audit remains failed; calibration_passed=true lacks supporting reconciliation."
kill: []
park: []
kill_direction: false
exploration_exception: false
calibration_passed: false
escalate: true
escalate_reason: "Current calibration metadata contradicts the available baseline audit and previous decision; reconcile without weakening the gate."
```