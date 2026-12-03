The S1 synthesis for this thread didn't produce a usable preregistration: the checker rejected it twice and the apply log says S7 stays blocked. Only one candidate was substantive. It was a stored-row feasibility check on `final_lp`, the stored log-probability of the model's final message. In this session the stored input files could not be found where the writer saves them, so that check could easily end as "infeasible on these artifacts". The stored rows also hold no token identities. That means they can't test the reviewer's alternative: the "reversal" in C-0083 (wrong attempts look more confident than right ones in the final message) could come from a near-deterministic boundary token. The newest PI directive says to prefer fresh generation with full logging over more stored-row diagnostics. So the cheapest decisive step is to stay in S1 and write pilot-tier preregs built on fresh generation. They should log full token identities and log-probabilities, tool-call counts, finish reasons and stage token costs. They should be compared against measured ONE, ASC-2 and PHP on the accuracy–tokens trade-off. The queue has room (20 slots), so it can take them. The `"stop"`/`"normal"` filter bug has to be carried into the new design.

```vote
next: S1
focus: [C-0053, C-0083, C-0082]
reason: "The stored-row check of final-message confidence (C-0083: wrong attempts look more confident than right ones) failed preregistration twice, and stored rows lack token identities. Redesign it as short pilots that generate fresh attempts with full token and log-probability logging, so the confident-shortcut idea (C-0053) and the tool-call signal (C-0082) can actually be measured against ONE, ASC-2 and PHP on accuracy versus tokens."
est_cost_gpu_h: 0
unresolved_fatal: ["The stored final_lp field cannot separate answer-content confidence from boundary-token artefacts because no token identities are stored", "The previous eligibility filter used finish=='normal' but the writer stores 'stop'"]
kill: []
park: []
kill_direction: false
exploration_exception: false
calibration_passed: null
split: []
priority: normal
escalate: false
escalate_reason: ""
```