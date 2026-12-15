```review
ok_to_lock: false
issues:
  - class: D
    flip: "KILL and drop the errata -> reject E-OURS but retain effective errata"
    bound: "E-0232 OURS was 3.91 percentage points below its matched-token frontier (95% CI −4.62 to −3.31). At unchanged charged cost, a 2-point accuracy gain from errata would still leave E-OURS 1.91 points below the frontier. If E-CHEAP also beat its own frontier, the registered KILL would discard the successful use of the facts."
    issue: "The only decision statistic measures the whole repair-and-fallback policy. It can reject that policy even when supplying the errata to a single cheap draw pays for itself on the same five-task mixture."
    fix: "Keep the E-OURS gate for adopting the routed policy. Apply the same charged-cost frontier test to the already-generated E-CHEAP rows at their own cost. Drop the errata on this mixture only if both uses lose."
    severity: blocking
  - class: V
    flip: "WIN and adopt error-type routing -> adopt up-front facts alone if E-CHEAP dominates"
    bound: "A pooled E-OURS gain of +1.1 points with a positive lower bound passes WIN. If E-CHEAP achieves equal accuracy at lower cost in every cell, the frontier that includes E-CHEAP leaves E-OURS with a gain of at most zero. Both outcomes are compatible with the registered WIN."
    issue: "T-1 asks where to spend inference tokens when policies have the same fact. The decision frontier gives the errata only to E-OURS. Accurate first draws can therefore deliver a WIN even when agreement checks, repairs and THINK fallbacks buy nothing."
    fix: "For the routing decision, include E-CHEAP and E-DIFF in the cell frontiers and give the rival THINK policy the same errata, charging each policy for its build and prompt tokens. Adopt routing only if it beats that frontier."
    severity: blocking
  - class: D
    flip: "KILL interpreted as failure of tool-built facts -> no valid test of the intended facts"
    bound: "Qwen3-8B’s leading historical key, `ortools C++ signature (MPSolver::MakeRowConstraint)`, accounts for 152 rows. The classifier returns that diagnostic string. Just two recurrences on the build set qualify it for inclusion, yet the string identifies no Python callable that can be passed directly to inspect.signature."
    issue: "The classifier counts failure families, while the builder needs an inspectable Python object. The prereg supplies no mapping between them. Skipping an unresolved leading key can remove the main target of the intervention, and the sanity check on emitted entries would still pass."
    fix: "Resolve the actual Python callable from the stored failing call and traceback before ranking renderable entries. Make the historical MakeRowConstraint failure a fixture that must render the relevant Python overload. Record unresolved keys and their counts so the treatment’s coverage is explicit before evaluation."
    severity: blocking
```