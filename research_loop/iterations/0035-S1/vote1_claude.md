Phase D vote for iteration 35 (main thread). The last S1 round (designing experiments that can tell hypotheses apart) produced no preregistration, so nothing was queued. The question it was built around is still the most valuable one. Both proposed designs comparing hinted and fresh second attempts on Euler were blocked by fixable design defects. Nothing was refuted. So I vote to repeat S1 with a narrower scope.

Reasoning:
- **What is blocking it.** The open question is C-0085, whether a second attempt that sees the first answer (Progressive-Hint Prompting, PHP) differs from a fresh second attempt on Euler. Its rival hypothesis is C-0088, that execution confounding explains the whole historical difference. The design failed pre-flight review for three reasons:
  - a single hinted continuation was labelled as the full PHP baseline;
  - power was argued from an unrelated historical contrast (PHP against a single attempt);
  - "distortion falsified" was declared without bounds.
  All three can be fixed at zero GPU cost.
- **Why E-0049 does not answer it.** E-0049 (the stored Euler acquisition diagnostic) was withdrawn as infeasible because outputs were censored and retry costs were not kept. Stored data therefore cannot settle C-0085. A fresh, fully logged panel is the only clean test of whether a hint itself changes accuracy.
- **Queue status.** The queue has room for 20 more experiments and this thread has nothing pending, so S8 (analyze results) is not allowed. S2 or S3 would only add ideas while the leading discriminating design stays unfinished.
- **What the next S1 must deliver:**
  - the full PHP and ASC-2 (agreement-based continuation) trajectory budgets;
  - a paired, problem-clustered minimum detectable effect, MDE ≈ 2.80·s_D/√n, for the hinted-minus-fresh accuracy difference;
  - a rule for answering the one-versus-four first attempts per problem question;
  - an explicit fixed GPU-hour cap.
  If the MDE exceeds a plausible effect, it should prescribe a bounded calibration block instead of the full run.
- **Focus.** C-0047 (decision information arrives only after buying the second attempt), C-0048 (misgrading or undercharged costs inflate apparent headroom) and C-0059 (process-failure first attempts are rescued more often) stay in the ledger but drop out of this focus. The zero-GPU grading audit for C-0048 may go along as a companion proposal.

```vote
next: S1
focus: [C-0085, C-0088]
reason: "Redo S1 at zero generation cost: turn the hinted-vs-fresh Euler comparison (C-0085, unresolved hint-conditioning difference; C-0088, execution-confounding explanation) into a run-ready prereg by adding full PHP/ASC-2 trajectory budgets, an endpoint-specific paired clustered MDE and a fixed GPU-hour cap, since the last round produced no prereg because of fixable design defects, not refutation."
est_cost_gpu_h: 0
unresolved_fatal: ["single hinted continuation mislabelled as the full PHP baseline", "power justified from historical PHP-vs-ONE contrast instead of hinted-vs-fresh", "distortion declared falsified without correction bounds"]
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