```review
ok_to_lock: false
issues:
  - class: D
    flip: "WIN for error-specific repair -> HOLD if a fresh cheap retry ties OURS"
    bound: "Across 3,480 model–problem units, 35 net additional correct answers after seed averaging yield 1.006 points, enough for WIN. At the low end of the reported 21–56% visible-failure rate, a net recovery on about 5% of failed first attempts could supply that margin even if the retry ignores the diagnostic."
    issue: "DIFF escalates immediately, and AGENT-3 accepts the first value. Only OURS combines a cheap second chance on a failed branch with a two-value agreement gate and a THINK fallback. Independent resampling could therefore produce the entire win. OURS-PLAIN still receives the traceback, and repair versus THINK does not measure what the diagnostic contributes."
    fix: "Add one rival to the decision hull. Keep both initial draws, the retry trigger, agreement gate and THINK fallback identical to OURS, but use a fresh cheap draw from the original prompt for each failed branch. Use a draw independent of its sibling and charge its actual tokens."
    severity: blocking
  - class: D
    flip: "KILL -> HOLD when the paired gain is consistent with a tie or a WIN"
    bound: "The gap between KILL and WIN is 1 point. E-0228's cited interval was −1.42 to +0.73 points, a 1.08-point half-width even with the hull held fixed. At that precision, a gain of −0.05 points would trigger KILL while its interval extended above +1 point."
    issue: "The prereg borrows the earlier interval to justify WIN, then lets any negative point estimate end the method claim. The earlier audit held each hull fixed, and the same problems recur across models. Its interval does not establish the precision of this new comparison."
    fix: "Bootstrap paired problem IDs within task, carrying all models, seeds and arms together and rebuilding each cell's token–accuracy hull on every draw. Require the upper confidence bound below zero for KILL. Require the registered +1-point gain and a lower bound above zero for WIN."
    severity: blocking
  - class: V
    flip: "KILL for idea 1 -> KILL for the pooled deployment claim only"
    bound: "The prereg's own fixture gives +4 points on MAMO and −7 elsewhere. Weighting 656 and 504 problems respectively yields −0.78 points and triggers KILL, even though the policy beats the matched frontier by 4 points on 56.6% of the problems."
    issue: "The registered KILL action says idea 1 has no method beyond DIFF or agents. T-1's retirement condition asks whether any regime benefits. A negative weighted mean can coexist with a substantial benefit in a named deployment setting."
    fix: "Keep the pooled estimand and bind KILL to dropping OURS for the registered five-task mixture. Remove the broader retirement inference from that action."
    severity: blocking
```