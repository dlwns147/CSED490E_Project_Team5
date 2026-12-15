```review
ok_to_lock: false
issues:
  - class: D
    flip: "KILL and drop the errata → retain E-AGENT-3 as a winning use of the errata"
    bound: "Suppose the upper confidence bounds for E-CHEAP and E-OURS are −0.2 and −0.4 percentage points. KILL fires even if E-AGENT-3 beats the baseline frontier at its own charged cost by +1.5 points with a +0.5-point lower bound. This ordering is plausible on the registered cells. On Qwen3-8B × MAMO, historical AGENT-3 reached 77.5% at 1,744 tokens, while OURS reached 81.4% at 5,271. A fact that makes a repair succeed on the next turn can pay at the first budget and lose at the second."
    issue: "The decision to drop the errata on the five-task mixture checks only two of its four generated uses. E-AGENT-3 and E-DIFF can defeat routing in the adoption test, yet neither can prevent KILL or be adopted on its own evidence."
    fix: "Score all four E policies against the baseline frontier at their respective charged costs using the existing rows. Drop the errata only when all four upper bounds are below zero. Use simultaneous bootstrap lower bounds when selecting a winning deployment policy."
    severity: blocking
  - class: D
    flip: "WIN and adopt a per-model errata build → adopt a transferable fact list"
    bound: "At equal charged cost, E-CHEAP and X-CHEAP could each clear the baseline frontier by +1.2 points with positive lower bounds. That passes WIN with exactly zero advantage from using the recipient model’s own failures. Shared errors are observed here. E-0231 counted SumArray.Value failures in all three models (80, 42, 2), and variable-by-variable multiplication in pywraplp accounted for another 37, 35 and 28."
    issue: "A list of common solver facts predicts an E-CHEAP win and a drop in failures on covered calls. The registered WIN adopts model-specific construction even when the transferred list delivers the entire benefit. The X comparison is reported but cannot change that action."
    fix: "Keep the baseline-frontier test for adopting up-front facts. Make per-model construction a separate decision using the paired E-CHEAP versus X-CHEAP accuracy difference at matched cost. Adopt personalization only if its lower bound is positive. A transferable list that clears the frontier remains eligible for deployment."
    severity: blocking
  - class: V
    flip: "Adopt routing as evidence for T-1 → prefer thinking with the same facts"
    bound: "Suppose E-OURS clears its extended frontier by +1.1 points with a positive lower bound. A same-fact THINK policy at the same charged cost that clears the old frontier by +1.2 points puts E-OURS at least 0.1 point below the revised frontier. The registered arms place no bound on that rival’s gain."
    issue: "T-1 explicitly asks whether checking beats thinking when both receive the same fact. Reusing the unaugmented THINK fallback matches one call inside E-OURS. It leaves the competing policy of giving the facts to a thinker from its first call unmeasured."
    fix: "Include THINK with the same up-front errata in the routing frontier, charging its build and prompt tokens. If the experiment retains the existing arms, scope routing adoption to those measured policies and leave T-1’s same-fact comparison open."
    severity: blocking
```