```review
ok_to_lock: false
issues:
  - class: D
    flip: "WIN for diagnostic-guided routing -> HOLD on the mechanism if generic code revision ties OURS"
    bound: "At matched tokens, 35 additional seed-averaged correct answers across 3,480 units give +1.006 percentage points. At the reported 21% visible-failure rate, generic revision could supply that entire margin by recovering about one in twenty failed first attempts that would otherwise end wrong."
    issue: "RESAMPLE discards both the diagnostic and the failed program. A model could preserve a correct formulation and fix an obvious bad call simply by rereading its code. That account predicts a win over RESAMPLE even if the traceback and library information contribute nothing. OURS-PLAIN also sees the traceback."
    fix: "Use the same two branches, repair trigger, agreement gate and THINK fallback for a rival that receives the problem, its failed program and a fixed revision request. Withhold the execution details and charge actual tokens. Include this rival in the decision hull for the diagnostic-guided method claim."
    severity: blocking
  - class: D
    flip: "WIN at matched output tokens -> KILL at matched total tokens if the rebuilt upper confidence bound falls below zero"
    bound: "Two cheap branches with 21–56% visible failures imply 0.42–1.12 repair prompts per problem. As a counterexample, 0.5 repairs with 1,000 extra input tokens each would add 500 tokens per problem relative to a rival with the same other costs. On a frontier rising 3 accuracy points per 1,000 total tokens, that moves the comparator up 1.5 points and changes a +1-point gain to −0.5 points."
    issue: "The repair rereads the problem and program and adds tool feedback. The prereg already computes a frontier charging those inputs, yet a decisive loss on it cannot change the equal-cost WIN action."
    fix: "Apply the registered WIN and KILL rules to the input-plus-output frontier for the equal-token claim. Keep the output-only frontier as the estimate of accuracy at matched generation length."
    severity: blocking
  - class: D
    flip: "HOLD -> WIN near the cutoff if repairing a valid terminal answer destroys it"
    bound: "The supplied loader identifies two BWOR problems whose correct answer is ‘No Best Solution’. If both cheap branches return that answer and forced repair followed by THINK loses it across models and seeds, OURS loses 6/3,480 units, or 0.172 percentage points. With the hull locally set by an unaffected arm, this alone moves a +1.10-point gain to +0.93."
    issue: "The generation prompt requires ‘No Best Solution’ for infeasible or unbounded problems, and correct() awards it credit. The routing rule treats a printed infeasible status as a visible failure, and the prescribed repair feedback says the last line must be a number. Two branches can therefore agree on the exact required answer and still be sent for repair."
    fix: "Use one answer contract for routing, feedback and grading. Recognize the exact terminal ‘No Best Solution’ as an answer, allow two such answers to agree, and distinguish it from a solver diagnostic without a terminal answer. Exercise both paths in the production smoke test."
    severity: blocking
```