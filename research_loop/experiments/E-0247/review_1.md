```review
ok_to_lock: false
issues:
- class: D
  flip: "E-0248 uses v1 → uses v2"
  bound: "Suppose v2 supplies the correct pywraplp import on 25 of 100 previously unresolved rows in each of three Nemotron tasks, with no losses elsewhere. That is a 25-point gain in each task. The inherited rule can score it as zero."
  issue: "E-0246 states the E-0245 informative-fact rule as named parameters or explicit non-existence plus real names. The proposed `from ortools.linear_solver import pywraplp` fact satisfies neither condition. One of v2’s two principal corrections can therefore be invisible to the 20-point gate even when every suggested import is correct."
  fix: "Score both versions with the same failure-key-specific rule. For an import failure, credit a delivered import statement that binds the missing name to the intended object in the sandbox. Use the paired, key-matched share for the gate and retain the historical score for comparison."
  severity: blocking
- class: D
  flip: "E-0248 uses v2 → uses v1"
  bound: "With 179 genuinely correct facts and 21 incorrect overload facts, one false pass takes the audit from 179/200 (89.5%) to the qualifying 180/200 (90%)."
  issue: "The overload check accepts a rewrite to any one advertised arity. A fact listing two prototypes can pass through the first even if the second belongs to a different method or requires a C++ argument the Python wrapper never accepts. The model receives both. Testing arity alone also misses the case where two overloads take the same number of arguments of different types."
  fix: "Validate every prototype actually shown against the failure-keyed Python callable in the production sandbox, using a receiver and argument types consistent with that prototype. Credit the fact only if every advertised form is supported. Exclude unverified forms from the delivered text before scoring informative share."
  severity: blocking
- class: D
  flip: "E-0248 uses v2 → uses v1"
  bound: "A stratified audit can contain 180 correct facts from other keys and 20 incorrect facts from one recurring Nemotron key. Its raw pass share is 90%. If that key accounts for the entire apparent 20-point gain in each of three tasks, the verified gain in all three is zero."
  issue: "The gate checks coverage by model and task but correctness across the pooled audit. Even a perfect auditor can accept v2 when none of the facts responsible for adoption is correct. Sampling by model and failure key also gives no specified mapping from the raw pass share to the frequency of those facts on stored rows."
  fix: "Apply the 20-point gate to the paired gain in verified informative facts in each qualifying Nemotron task. For deterministic repeated outputs, validate each distinct failure-key, target-object and rendered-fact combination once and map its verdict back to its stored rows. This lets the same failures that earn adoption credit also lose it."
  severity: blocking
```