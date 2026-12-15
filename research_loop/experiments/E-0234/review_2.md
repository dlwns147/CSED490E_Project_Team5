```review
ok_to_lock: false
issues:
- class: D
  flip: "WIN and adopt FB on a task -> drop FB on that task if SD+C dominates both policies"
  bound: "Suppose FB-3 clears the registered hull by 2 points with a positive lower bound. If SD+C solves the same BWOR problems plus 3 of 82 across models and seeds at equal or lower mean cost, adding SD+C moves the FB-3 margin to at most −3.66 points. If both FB policies then have upper bounds below +1 point, BWOR is FUTILE."
  issue: "SD+C is a deployable rival that supplies the solver list and output contract without traceback lookup. Excluding it from the decision hull lets the experiment select FB even when the measured control is cheaper and more accurate. Withholding mechanism credit still leaves the wrong deployment action."
  fix: "Include SD+C and SD+C-THINK in each cell’s decision hull at their measured costs. For a winning policy, base lookup credit on its own paired comparison with the corresponding control."
  severity: blocking
- class: D
  flip: "WIN over budget-matched ReAct -> no win when ReAct can retain its solution while testing"
  bound: "A ReAct episode executes a correct solver that prints 34, then runs a small-case check that prints 2. Both outputs pass the strict reader. If the budget expires after the check, REACT-B returns 2. On BWOR, three such problems across models and seeds cost 3/82 = 3.66 task points, enough to reverse a +2-point margin when REACT-B sets the frontier."
  issue: "The budgeted policy identifies the current solution by taking the last execution that prints a contract-valid answer. ReAct explicitly uses the same tool for proposed solutions and diagnostic tests. A bare number cannot distinguish those actions, so the stopping rule can discard a correct incumbent precisely when the agent exercises the rival mechanism."
  fix: "Let the agent mark a python call as a candidate or a test before execution. At the budget cutoff, score the most recent completed, contract-valid candidate. Charge both kinds of calls and score a missing candidate as a failure."
  severity: blocking
- class: D
  flip: "HOLD and retain FB on a task -> FUTILE and drop FB there"
  bound: "Suppose both MAMO policies have zero gain in the sample and every bootstrap draw. On BWOR, eight discordant problems split four wins and four losses give a paired standard error of about √8/82 = 3.45 points if their differences agree across models and seeds. That test alone can put the common one-sided 95% width above 5 points. The registered formula transfers that width to MAMO, preventing either upper bound from falling below +1 point."
  issue: "The formula takes the maximum raw bootstrap deviation and adds the same percentage-point width to every test. Calling it max-t obscures a decision consequence: uncertainty on BWOR can prevent dropping FB on MAMO even when MAMO’s own paired bootstrap has no variation."
  fix: "Studentize each test’s bootstrap deviations by its own bootstrap standard error before taking the directional maxima. Multiply each simultaneous critical value by the corresponding test’s standard error when constructing its bounds. Specify zero-width bounds for contrasts constant across draws."
  severity: blocking
```