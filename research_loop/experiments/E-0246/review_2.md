```review
ok_to_lock: false
issues:
  - class: D
    flip: "KILL -> HOLD when a cell has no observed successes"
    bound: "On Phi × BWOR, all seven stored arms scored zero across 82 problems and three seeds. If the new arms also score zero, every paired bootstrap draw gives exactly zero hull gain. Yet a population in which FRESH+FB alone solves all three seeds on 2% of problems would produce this all-zero panel with probability 0.98^82 ≈ 19%. Its true gain exceeds the one-point futility margin."
    issue: "The registered max-t statistic divides by zero in this cell. Treating its interval as [0, 0] would declare FUTILE and could supply the last cell needed for KILL. The three seeds share a problem and cannot supply 246 independent observations for that inference."
    fix: "Register a boundary rule before lock. For an all-zero cell, bound the probability that FRESH+FB solves any seed of a problem. Even the unadjusted one-sided 95% upper bound is 1 − 0.05^(1/82) = 3.59%, so this cell stays unresolved. Use a simultaneous bound for the decision and retain FUTILE wherever the upper bound clears the registered margin."

  - class: D
    flip: "WIN and deploy FRESH+FB on Nemotron -> HOLD"
    bound: "Nemotron has stored THINK rows on all five tasks. Suppose one Qwen model and Nemotron are the only winning models. If FRESH+FB clears the registered Nemotron hull by 1.2 points but RESAMPLE-1>T raises that hull by 1.5 points at the same budget, the Nemotron gain becomes −0.3 points and the required non-Qwen win disappears."
    issue: "The primary hull includes replayed fallback policies only on Qwen. The prereg already relies on Nemotron's stored THINK rows to score FRESH+FB>T. Those same rows support the rival strategy of spending thinking tokens only after a cheaper repair or resample visibly fails."
    fix: "Replay the applicable E-0243 policies on Nemotron using the stored per-problem, per-seed rows. Include them at charged cost in both Nemotron hulls and rebuild the hulls in each paired draw."

  - class: D
    flip: "Failed code suppresses fact use -> failed code lowers correctness while fact use persists"
    bound: "Suppose fix rates on informative attempts are 20% for FRESH+FB, 10% for FRESH+SYM, and 12% for FRESH+FB+CODE. The registered contrasts give a 10-point fact benefit and an 8-point code penalty. If FRESH+SYM+CODE would score 2%, the fact benefit with code is still 10 points. If it would score 12%, code erases the entire benefit. Both mechanisms give identical results on all three registered arms."
    issue: "The two paired contrasts can establish that facts help and that seeing code hurts. They cannot decide the stated hypothesis that showing the program causes weak models to lose the benefit of the facts. Stored FB-1 and SYM-C-1 also introduce stderr, status, and a revision instruction."
    fix: "If retaining that hypothesis, complete the factorial comparison with FRESH+SYM+CODE and test how much adding code changes the FB-minus-SYM benefit on the same informative attempts within each cell. The smaller edit is to restrict the hypothesis to the two separately identified effects and retain the existing deployment test."
```