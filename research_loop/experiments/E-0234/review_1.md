```review
ok_to_lock: false
issues:
- class: D
  flip: "Task WIN for FB -> no win at matched cost if ReAct can stop earlier"
  bound: "On gpt-oss-20b OptiBench, FB-3 scores 66.5% at 1,248 tokens and CHEAP scores 57.3% at 826. Suppose ReAct has a complete candidate scoring 67% at 1,248 tokens and spends another 1,248 checking it without changing any answers. The registered CHEAP/ReAct mixture reaches only 59.8% at the FB budget. A policy that submits the same candidate before checking reaches 67% and reverses the cell margin. If that arm sets the frontier, this one cell shifts the three-model task gain by 2.4 points, more than the 1-point WIN threshold."
  issue: "The hull prices only the completed ReAct episode. Interpolating with CHEAP buys fewer full episodes. It cannot represent an agent that uses the available budget on every problem and submits its current solution. A WIN can therefore depend on ReAct's stopping budget."
  fix: "Include a ReAct policy for each FB budget that tracks its current complete solution, counts input and output tokens, and returns that solution when the budget runs out. Set the budget from the reused FB costs before observing ReAct accuracy, and charge the policy's actual tokens in the hull."
  severity: blocking
- class: D
  flip: "WIN attributed to traceback-specific lookup -> policy win with the lookup mechanism unsupported"
  bound: "In feedback.py, FB appends the solver list and output contract even when n_named is zero. On BWOR, if the contract reminder alone fixes three otherwise correct programs across all seeds and models, it adds 3/82 = 3.66 task points with zero contribution from symbol lookup. A program that prints 'Optimal objective value: 34.0' instead of '34.0' is one concrete case under the strict reader."
  issue: "FB versus SD changes both the standing instructions and the instance-specific facts. Even a decisive paired advantage over SD would leave those two explanations unresolved."
  fix: "Use the same failed programs to compare FB with a repair arm that receives stderr, status, the identical solver list and the identical output contract. Keep the existing policy decision, but require a positive paired advantage over this control before crediting traceback-specific lookup."
  severity: blocking
- class: V
  flip: "HOLD -> drop FB on all five tasks when a worthwhile gain is ruled out"
  bound: "If all ten gains are zero and every simultaneous interval is [−0.4, +0.4] percentage points, all ten upper bounds exclude the registered +1-point target. Yet tests_not_lost is 10 and the verdict is HOLD. Even exact equality with zero uncertainty gives HOLD."
  issue: "The resampling account explicitly predicts practical equality. The only registered route to dropping FB requires strict inferiority on every test, so even conclusive evidence for equality cannot trigger that action."
  fix: "Use the existing simultaneous upper bounds for a futility decision. Drop FB for a task when both policies' upper bounds are below +1 point, and drop it across all five when this holds for every task. Retain the below-zero test to distinguish demonstrated harm from insufficient benefit."
  severity: blocking
```