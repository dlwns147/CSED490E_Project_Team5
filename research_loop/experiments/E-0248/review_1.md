```review
ok_to_lock: false
issues:
  - class: D
    severity: blocking
    flip: "KILL both methods -> deploy either method in the winning cells"
    bound: "Suppose M1 and M2 both score 34% at the same token cost on two models, including one non-Qwen, while every reused policy and control reaches at most 30%. If M1 and M2 solve the same problems at identical costs, their paired difference is exactly zero in every bootstrap draw. Each method puts the other on its comparison hull, erasing the entire four-point deployment gain. The inherited all-zero rule covers zero scores, so it provides no decision for this nonzero tie."
    issue: "The primary test requires each deployable method to beat its challenger. Two equally effective replacements can therefore produce a KILL if the zero-width bound is used, or an undefined max-t statistic, even when both clearly improve on current practice."
    fix: "Test each method against the reused-policy hull and its own control with the registered simultaneous bounds. Use the paired M1 versus M2 comparison to choose between qualifying methods. If they tie, retain both as eligible. KILL when both are futile against their respective comparison hulls."
  - class: D
    severity: blocking
    flip: "KILL answer-contract enforcement -> only the source-format constraint has failed"
    bound: "Both `v = 'objective = 17'` followed by `print(v)` and `v = 17` followed by `print(v)` end in exactly the same permitted statement. Only the second emits a bare number. All 978 Phi contract attempts cited in E-0246 could satisfy the registered source-form sanity check while still emitting invalid stdout."
    issue: "M1 promises to enforce the executed answer contract, but its grammar constrains Python source. The 20-row sanity check can pass even if the grammar leaves the documented Phi failure untouched."
    fix: "Define M1 as enforcing a single-expression print statement. On the same triggered attempts, record the final statement, actual stdout, and production parser acceptance for M1, M1-RANDOM, and FRESH+FB. Use parser acceptance to decide whether contract failures fell, and restrict a negative deployment verdict to the implemented source constraint."
  - class: D
    severity: blocking
    flip: "KILL whole-program checking -> the registered checker missed the downstream error"
    bound: "Consider `s = pywraplp.Solver.CreateSolver('GLOP')` followed by two calls to missing methods on `s`. Neither method is an attribute chain rooted at an imported module. A pass that flags neither gets zero opportunities to deliver the second fact. Its sanity check can still score 100% on the A failures it does flag. Even a pass that catches only the first call gives M2-ALL and M2-FIRST identical feedback on this two-error program."
    issue: "The registered checker does not specify how it resolves solver instances returned by factories. Program-level precision and recall count a program as detected after one flag, so neither establishes that the ALL arm actually supplied an additional valid fact on the error chains motivating M2."
    fix: "Resolve the receiver types for supported solver factories and assignments. Before lock, use a two-error program on that production path, correct the first call, and verify that execution reaches the second flagged error. Record first and additional resolved calls per task and model. Use the full-cell hull for deployment and the paired ALL versus FIRST contrast on attempts with an additional valid fact for the error-chain claim."
```