**Verdict: rejected.** The synthesis faithfully reports both candidates and both reviews, but it has two validity problems that would block queue admission, plus one smaller fix to the brief.

## Summary

The synthesis keeps both candidates' content and both reviews' corrections, and it does not drop anything quietly. Specifically, it carries over:
- Review 2's corrected covariance decomposition.
- The fix to the C-0084 attribution. C-0084 is about length dependence from taking a minimum over 1,024-token confidence windows; it is not the structural-token explanation.
- The corrected label-swap fixture.
- The point that a confidence interval containing chance does not establish that there is no effect.

The two reviews disagree about whether the measurement decomposition or the conditional calls–confidence correlation should lead. The synthesis turns that disagreement into resolving actions instead of settling it by argument, which is correct. I found no fabricated or overstated evidence; nothing hypothesized is promoted. The two problems are below.

## Problem 1: the document contradicts itself about the preregistration

The body says "No preregistration block is emitted" (section 5). Its "Dropped" table says the trailing "rloop: format repair" preregistration "is removed, not replaced with another incomplete preregistration." But the file still ends with a `<!-- rloop: format repair -->` `prereg` block. That block:
- has `status: deferred` and `authorized_gpu_h: 0`;
- has no machine-readable `predictions` block with a metric, direction and threshold;
- has no frozen manifest or seeds, no known-answer test that can actually be run, and no budget within the cap.

Under item 5c, a prereg that cannot run as written is a validity problem, and here it also contradicts the body.

## Problem 2: it ignores the newest user directives

Two user directives dated 12-03 override older lines in `process/directives.md`:
- Every S1/S6 synthesis should queue up to 6 short, executable pilot-tier preregs. Pilots get one quick pre-flight and never promote claims, so full power analysis is reserved for the confirm tier.
- Fresh generation with full logging is preferred over more stored-row or paper diagnostics.

An earlier directive also says "a fifth unexecutable S1 is a failure."

The synthesis queues nothing. It defers both designs to a "zero-GPU specification and variance-source review," and it does not mention or justify departing from these directives. Both candidates' fresh-logging panels (up to 8 GPU-hours for one, 8–12 GPU-hours with a 14 GPU-hour cap for the other) fit the pilot tier. Pilot-tier rules would also take care of the missing power gate, because a pilot only reports trade-off numbers and traces.

## Problem 3 (smaller): the brief uses an undefined term

The brief uses "Euler" without explaining it. It also says "the reviewers disagree" without telling the PI that a pilot tier exists, which would let the panel run anyway.

```verdict
approved: false
issues:
  - "Self-contradiction: section 5 says 'No preregistration block is emitted' and the Dropped table says the 'rloop: format repair' prereg was removed, yet the file still ends with a '<!-- rloop: format repair -->' prereg block. Either delete that trailing block or replace it with real runnable preregs; the document must say one consistent thing."
  - "The trailing prereg is not runnable as written (fails queue admission, item 5c): status deferred, authorized_gpu_h 0, no predictions block with metric/direction/threshold, no frozen problem manifest or seeds, no runnable known-answer test, no budget within the per-experiment cap. A non-runnable prereg must not appear in an S1 output."
  - "Ignores the newest user directives (12-03): each S1 synthesis should queue up to 6 short, executable pilot-tier preregs that prefer fresh generation with full logging, and pilots need only one quick pre-flight, not a full power gate. The synthesis queues zero and defers everything to a zero-GPU specification review without stating why it departs from the directive. At minimum, emit a pilot-tier prereg for the shared fresh Euler panel (full aligned token logging; report the exact legacy final_lp replay L, retained content confidence C and whole-trace confidence T; tool-call counts; accuracy and tokens next to the ONE and CONF-TAIL baselines), with a budget of 8 GPU-hours or less, a frozen manifest and seeds, a synthetic known-answer fixture, and explicit directional predictions such as r_C > 0.5 under content reversal versus r_C = 0.5 under structural contamination only. Label it pilot tier with no claim promotion."
  - "Brief: define 'Euler' (the benchmark of Project Euler-style computational math problems) at first use, and state that the pilot tier allows the panel to run without first settling the endpoint-priority dispute; otherwise the brief's 'Next' paragraph conflicts with current directives."
~~~

<!-- rloop: format repair -->
```verdict
approved: false
issues:
  - "Self-contradiction: section 5 says 'No preregistration block is emitted' and the Dropped table says the 'rloop: format repair' prereg was removed, yet the file still ends with a '<!-- rloop: format repair -->' prereg block. Either delete that trailing block or replace it with real runnable preregs; the document must say one consistent thing."
  - "The trailing prereg is not runnable as written (fails queue admission, item 5c): status deferred, authorized_gpu_h 0, no predictions block with metric/direction/threshold, no frozen problem manifest or seeds, no runnable known-answer test, no budget within the per-experiment cap. A non-runnable prereg must not appear in an S1 output."
  - "Ignores the newest user directives (12-03): each S1 synthesis should queue up to 6 short, executable pilot-tier preregs that prefer fresh generation with full logging, and pilots need only one quick pre-flight, not a full power gate. The synthesis queues zero and defers everything to a zero-GPU specification review without stating why it departs from the directive. At minimum, emit a pilot-tier prereg for the shared fresh Euler panel (full aligned token logging; report the exact legacy final_lp replay L, retained content confidence C and whole-trace confidence T; tool-call counts; accuracy and tokens next to the ONE and CONF-TAIL baselines), with a budget of 8 GPU-hours or less, a frozen manifest and seeds, a synthetic known-answer fixture, and explicit directional predictions such as r_C > 0.5 under content reversal versus r_C = 0.5 under structural contamination only. Label it pilot tier with no claim promotion."
  - "Brief: define 'Euler' (the benchmark of Project Euler-style computational math problems) at first use, and state that the pilot tier allows the panel to run without first settling the endpoint-priority dispute; otherwise the brief's 'Next' paragraph conflicts with current directives."
```
