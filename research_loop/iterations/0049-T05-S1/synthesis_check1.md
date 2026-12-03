I checked the synthesis against both candidates, both reviews, the directives and the code it cites (`poc/tir_submit.py`, `poc/restart_confirm.py`, `poc/stratledger.py`, the P01 README).

## Summary

The synthesis is mostly faithful. Every fatal flaw the review of candidate A raised is either dropped with its reason or turned into a repair. The figures I spot-checked are correct:
- **E-0100 (the fresh Euler RESTART comparison):** RESTART's gain over ONE is +2.65 percentage points for +3.75k tokens, about +0.78 utility units (U).
- **Baseline chord:** the line between ONE and ASC-2 (the agreement-stopping baseline) gives about 51.5% at RESTART's cost, a gap of about 1.8 points.
- **RESTART against ASC-2:** about +5.6 U in RESTART's favour.
- **P01 (the stored-row restart pilot):** on MathConstruct it reports +1.78 points for +1.12k tokens, and its loader reads only the `tirsubf_OWN_mcong` self-test rows (`stratledger.py:149`).

The prereg's sampling settings match the runner: temperature 1.0, top-p 0.95, 38k generated-token cap, 64k context, more than 200 tool calls ends the attempt. Treating the prereg as underpowered-but-run fits the 12-03 pilot-tier directive, which overrides rule 11 for pilots, and the synthesis states this openly.

I am rejecting it for two concrete problems:
1. The brief uses coined arm names without defining them.
2. The prereg quietly changes how ASC-2 decides that two answers agree, compared with the project's existing implementation. The change biases the frontier comparison in RESTART's favour.

Both are cheap to fix.

## Item-by-item

**1. Dropped items.**
- From candidate A: the cap-grid replay, the ONE-with-infrastructure-retry arm, the H-own/H-gen attribution, the PHP power argument and early-stopping self-consistency (ESC) all appear in the "Dropped or deferred" table or the excluded-baselines paragraph, each with a reason.
- From candidate B: the accounting identity, the agreement-case sampling, the competing-risk handling and the simultaneous-bounds frontier are all kept.
- Minor: the review of B notes that C-0115 (shortness predicts correctness within completed MathConstruct pairs) is missing, and the synthesis never mentions it. It is outside the run focus, so this does not block approval.

**2. Distortion.**
- The synthesis says P01's MathConstruct result "belongs to the self-test extension". The review of A only said the code supports this and that the remote rows were not audited. The C-0100 note words it more carefully ("does not establish standard no-check performance"), so this is acceptable.
- I found no tag inflation.

**3. Conflicts.** All five are turned into resolving actions in the conflicts table: a fixture check, a count of zero-token rows, simulation calibration, and the pilot-tier/sensitivity rule. None is settled by argument alone.

**4. Fatal flaws from the reviews.** All four flaws raised in the review of A are handled:
- retry costs → full request logging;
- exact replay → no lower-cap or parallel points;
- hazard→policy implication → dropped as mathematically invalid;
- causal attribution to OWN → dropped.

The review of B raised no fatal flaws.

**5 / 5c. Machine-readable blocks and runnability.**
- `claims-jsonl` updates are valid. Status `open` is allowed by the schema, and no claim is promoted.
- The prereg is runnable as written. Budget is about 5 GPU-hours against a 16 GPU-hour cap, there are known-answer tests, a `predictions` block with metric, direction and threshold, and no dependencies.
- **Validity problem:** the prereg defines MathConstruct agreement for ASC-2 as exact string equality after removing only `boxed` and whitespace. The existing ASC-2 (`restart_confirm.py:19,52`) compares answers normalised by `RC.norm`. The stricter rule produces fewer agreements and more third attempts, so ASC-2 costs more. That moves the ONE–ASC-2 chord against ASC-2 and inflates RESTART's frontier gap. It also breaks comparability with the historical MathConstruct ASC-2 figure (82.2% at 14.71k tokens in P01). Neither candidate proposed this change, and the text does not justify it.
- Minor: `tir_submit.py` only accepts the sets `mconf mcon euler eulert`, not `mcong`. The prereg does say Claude writes a dedicated instrumented runner, so this is noted, not blocking.

**6. Readability of the brief.** The Result paragraph uses "ONE" and "ALWAYS-SHORTER" without explaining them; these are project-coined arm names. ASC-2 is described only as "the agreement-stopping baseline", with no rule given (a third attempt when the first two disagree). The synthesis body defines all of these in its table, so the fix is only in the brief.

**7. Research overview.** No `research-md` block is present.

```verdict
approved: false
issues:
  - "Brief, Result paragraph: define the coined arm names on first use — ONE (keep the first attempt's answer), ALWAYS-SHORTER (buy two attempts and keep the one with fewer generated tokens), and ASC-2 (stop when the first two answers agree, otherwise buy a third). The PI cannot read the brief without opening the synthesis body."
  - "Prereg 'Measured policy panel': the MathConstruct ASC-2 agreement rule (exact string equality after stripping only boxed and whitespace) departs from the project's existing ASC-2, which compares RC.norm-normalised extracted answers (poc/restart_confirm.py lines 19 and 52). The stricter rule raises ASC-2's third-attempt rate and cost, which biases the frontier gap toward RESTART and breaks comparability with the historical MathConstruct ASC-2 point (82.2% at 14.71k tokens in P01). Use the existing normalisation, or justify the change and report ASC-2 under both rules."
```

## My vote

Once the two fixes above are made, this iteration locks the fresh MathConstruct pilot. That meets the 12-03 directive asking T05 for one executable fresh-generation pilot. Nothing from this thread is in the queue inbox yet, so S8 has nothing to analyse.

The best use of the time until results arrive is S3. Two parts of C-0100 still have no pilot-ready hypothesis with a mathematical model:
- the successor policies: stopping attempt 2 once it can no longer be the shorter one, and a PHP (Progressive-Hint Prompting) hint on the restart (C-0116);
- the shortness signal on MathConstruct (C-0115).

Doing them now means the queue does not run dry when the pilot finishes. The hazard claims C-0113 and C-0114 stay secondary, because neither one by itself decides policy value.

```vote
next: S3
focus: [C-0100, C-0115, C-0116, C-0117]
reason: "While the fresh MathConstruct RESTART pilot (two-attempt RESTART versus keep-first, agreement-stopping and keep-shorter baselines) runs, turn the untested successor policies — stopping the second attempt once it cannot be shorter, and adding a Progressive-Hint Prompting hint on restart — into modelled, pilot-ready hypotheses so Part A's queue does not run dry."
est_cost_gpu_h: 0
unresolved_fatal: []
kill: []
park: []
kill_direction: false
exploration_exception: false
calibration_passed: null
split: []
priority: high
escalate: false
escalate_reason: ""
```