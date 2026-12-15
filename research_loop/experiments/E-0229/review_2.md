```review
ok_to_lock: false
issues:
  - class: D
    flip: "A possible WIN or KILL becomes an unavoidable smoke-test failure."
    bound: "Every structurally valid v2 statement has a satisfying assignment for its hypotheses. On a 1×1 vertex universe, assign every declared set the empty set. Matching, cover, and subset all hold, and every card_le premise reduces to 0 ≤ 0. Endpoint images are empty too. Thus exactly zero valid candidates can be VACUOUS."
    issue: "Smoke test (2) requires the evaluator to label a planted valid statement VACUOUS. A correct evaluator cannot pass it. An evaluator that does pass it has either admitted an invalid fixture or missed a satisfying assignment."
    fix: "Replace smoke test (2) with a check that the all-empty assignment satisfies the planted candidate’s premises. Treat VACUOUS on valid v2 input as an evaluator error. Keep rejection on a witnessed goal violation, which can still pass or fail the deployment test."
    severity: blocking
  - class: D
    flip: "Stage 0 can force HOLD even when SEM would meet both WIN conditions."
    bound: "The first transfer block has seven structurally valid, unfaithful FRESH stops (12 valid minus 5 faithful). Suppose four retry-eligible stops across the full panel are refuted and their next draws succeed. That supplies the required gain of four. Just five other missed errors in the archive put pooled recall at 4/9, below 0.5, even if SEM beats the cost hull."
    issue: "Pooled recall gives repair outputs, preservation-guide outputs, and FRESH stops with no retries left a vote on whether stage 1 runs. None of those detections can recover a cohort. The deployment decision depends on how many FRESH stops SEM can reopen and recover."
    fix: "Keep archive recall descriptive. After checking for false rejections, count refuted FRESH stops with a retry left on the actual paired trajectories, completing missing FRESH trajectories first. This count bounds gain from above. Zero supports deployment KILL, one to three rules out WIN, and four or more leaves the paired recovery and cost test to decide."
    severity: blocking
  - class: D
    flip: "The secondary rule can affirm T-1 when gate-directed escalation has zero advantage."
    bound: "If CASC, RAND-ESC, and THINK-FRESH each solve the same 6/18 pairs at equal token cost, both registered inequalities pass. Moreover, matching CASC’s thinking-call count on each pair gives RAND-ESC zero thinking calls on every pair where CASC stopped cheap. It therefore inherits CASC’s choice of which pairs receive thinking."
    issue: "RAND-ESC cannot test whether the gate directs thinking to the right pairs when that allocation is copied from CASC. The tie rule would credit the gate even if independent allocation reproduced every success."
    fix: "Freeze a random priority order over task–seed pairs independently of their outputs. Match the aggregate thinking budget across pairs, allowing different pairs to receive it. Require CASC to recover strictly more pairs than this control at matched cost before attributing a benefit to gate-directed escalation. Retain THINK-FRESH for the always-thinking comparison."
    severity: blocking
```