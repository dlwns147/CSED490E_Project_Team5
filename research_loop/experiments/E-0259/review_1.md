```review
ok_to_lock: false
issues:
  - class: D
    flip: "WIN and advance to the next family → KILL for deployment if all ten cells are futile against the measured frontier"
    bound: "Suppose THINK and NOINJ reach 50% at 10k tokens, INJ reaches 53% at 10k, and E-0258 FACT-3 reaches 54% at 6k. The registered gain is +3 points. With free disposal, the gain against FACT-3 is at most −1 point. This can reverse every qualifying cell even with precisely measured accuracies."
    issue: "The primary hull omits the policy this experiment proposes to replace. A cheaper fresh solve with the same verified facts can dominate INJ in every winning cell, yet the secondary comparison has no effect on promotion."
    fix: "Put the paired E-0258 FACT and self-debugging policies on the primary token frontier for each shared Qwen model and task. Rebuild that frontier in each bootstrap draw and use it for the next-family decision."
    severity: blocking
  - class: D
    flip: "WIN credited to verified facts → no fact-specific win"
    bound: "At the preregistered 40% runtime-error rate for 4B, a bare failure notice that induces a correct retry on 10% of those errors gains 4 accuracy points. INJ can clear the +1-point threshold while tying that notice, even if the model ignores every library fact."
    issue: "NOINJ runs the check privately. Only INJ tells the model that the block failed. The comparison therefore credits verified facts for any benefit of learning that another attempt is needed."
    fix: "Add a continuation arm that reports only the observed failure status at the same trigger, with the same cap and token accounting. Include it in the hull. Credit the facts only where INJ also clears this control."
    severity: blocking
  - class: V
    flip: "WIN for intervention during thinking → WIN only for repair after thinking"
    bound: "On BWOR, correcting 5 of 82 problems on all three seeds adds 6.1 points. All five first failures could occur after the thinking delimiter. The same pattern in two other cells could satisfy the global WIN rule with zero repairs initiated during thinking."
    issue: "The trigger accepts a closed program before or after thinking ends. The latter can be an already-written final answer. A gain from revising that answer would support same-context answer repair, while leaving the stated claim about intervening during reasoning untested."
    fix: "For the facts-in-thinking decision, allow feedback only before the thinking delimiter in both feedback arms. Keep every problem in the denominator, record the first eligible block’s position, and apply the existing WIN and futility rules. If the mixed trigger is retained, scope its decision to same-stream repair at either stage."
    severity: blocking
```