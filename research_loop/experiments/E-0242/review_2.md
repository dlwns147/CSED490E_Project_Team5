```review
ok_to_lock: false
issues:
  - class: D
    flip: "HOLD under the deployment rule -> KILL under the registered prediction"
    bound: "Suppose 14 cells are futile and the last has a hull gain of +0.8 points with a simultaneous interval of [-0.4, +2.0]. Zero models win, so models_generalizing < 0.5 triggers the registered KILL prediction. The last cell still admits a worthwhile gain, so the decision rule returns HOLD."
    issue: "The revised control hull and same-task transfer rule address review 1 issues 1 and 3. The predictions block still uses the number of winning models for KILL, although the revised decision requires every evaluated cell to be futile."
    fix: "Register KILL as cells_not_futile < 0.5, evaluated only when at least two models ran. Keep models_generalizing for WIN."
    severity: blocking
  - class: D
    flip: "Mechanism transfers -> transfer unresolved"
    bound: "A Qwen conditional fact gain of +10 points with an interval of [+4, +16] overlaps a non-Qwen gain of 0 with an interval of [-8, +8]. The registered overlap rule declares transfer even though the non-Qwen result is compatible with zero benefit and with harm."
    issue: "Overlapping family intervals establish neither a positive non-Qwen response nor that failure prevalence explains a small deployment gain."
    fix: "Require a positive lower bound on the conditional FB-1 minus SYM-C-1 gain for each family credited with transfer. If claiming comparable magnitude, also require the paired family difference to fall within a prespecified equivalence margin. Leave other cases unresolved."
    severity: blocking
  - class: D
    flip: "Qwen-specific repair response -> different frequencies of repairable failures"
    bound: "Suppose a supplied fact raises fix rate by 40 points for one API error and zero for another, identically in every family. If the responsive error accounts for 90% of Qwen type-A failures and 10% in each other family, the type-A gains are +36 and +4 points. With equal type-D gains and a common 50% weight on A, every non-Qwen family trails by 16 points despite identical responses to each error."
    issue: "Weighting A and D equally across families leaves the mix of failing calls within A uncontrolled. The prereg's own rival names a specific hallucinated API call. A precise negative family difference can therefore trigger Qwen specificity for exactly the failure-mix explanation the revision was meant to distinguish."
    fix: "For the family-response verdict, compare failures sharing the diagnosed call and error or contract violation within task, using the same weights on shared failures. Where families lack common support, limit the conclusion to their observed failure mixes. Keep the unconditional deployment decision."
    severity: blocking
```