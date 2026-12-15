```review
ok_to_lock: false
issues:
  - class: D
    flip: "FUTILE with genuine fact use -> KILL interpreted as facts do not transfer"
    bound: "Gemma MAMO has 639 triggered attempts among 1,968. Suppose the two fresh prompts differ on 10 informative failures and FRESH+FB alone solves all 10. With identical outcomes elsewhere, the direct gain is 10/1,968 = 0.51 points overall, even though the facts fixed every case where the prompts differed. The hull can reduce the gain further."
    issue: "The decision tests whether a policy clears a one-point cost-frontier threshold. Its KILL action draws a conclusion about whether models can use facts. Reporting fact credit only in winning cells hides precisely the evidence that could overturn that conclusion."
    fix: "Keep KILL as a decision against deploying the policy. In every model × task cell, report the paired FRESH+FB minus FRESH+SYM correctness difference on attempts receiving informative facts, with uncertainty clustered by problem. Use that contrast for the fact-use claim."
    severity: blocking
  - class: D
    flip: "WIN attributed to anchoring on failed code -> WIN for the fresh prompt with anchoring unresolved"
    bound: "The stored repair builder includes up to 1,500 characters of stderr, a status line, and a revision instruction alongside the code. A model that ignores the code but follows a misleading traceback would improve when all four are removed or changed. On Gemma MAMO, RESAMPLE-1 already beats FB-1 by 2.2 accuracy points, enough for this distinction to matter at the registered one-point threshold."
    issue: "FRESH+SYM controls fact content within the fresh prompt. Neither it nor FB-1 isolates the effect of seeing the failed program. Even a fact-credited win is compatible with the program itself having zero effect."
    fix: "For the anchoring test, pair FRESH+FB with the identical fresh-solve instruction, facts, and seed plus only the failed program. Compare correctness on the same triggered attempts. Alternatively, keep the deployment test and drop the causal reading about code anchoring."
    severity: blocking
  - class: D
    flip: "WIN and replace the incumbent repair policy -> HOLD"
    bound: "E-0243 already promoted a thinking fallback on Qwen3. Suppose FRESH+FB clears the registered hull by 1.2 points in one Qwen cell and one non-Qwen cell, both with positive simultaneous lower bounds. If a stored fallback scores 1.5 points above that hull at the Qwen cell's token budget, the Qwen gain becomes −0.3 points. Only one winning model remains."
    issue: "The primary hull omits the stored fallback policies. The separate fallback test evaluates FRESH+FB followed by THINK, so it cannot establish whether standalone FRESH+FB warrants the registered replacement action."
    fix: "Include the available E-0243 policies in the primary Qwen hull at FRESH+FB's token budget, using their charged costs and the same paired draws. Keep the separate test for deploying FRESH+FB followed by THINK."
    severity: blocking
```