## Phase D vote: iteration 3 (S1)

1. E-0028 has a lock (`experiment/prereg.lock`, sha 738a…e9e), so the S7 guard is formally met. But the locked text says on its first line: "DRAFT — NOT LOCKABLE OR EXECUTABLE until the explicit blockers above are resolved", and its own pseudocode returns `S1_design_repair_without_execution`. Running it would mean making up the unfrozen parts during execution, which the synthesis forbids. So I am not voting S7. [OBS:experiment/prereg.md] [OBS:current/apply_log.md]
2. Five blockers are still open: the control and detectable effect for static W, the simultaneous-inference procedure, the prior-only synthetic generator, the execution manifest (row IDs, comparator support, cost completeness), and the donor dispute. [OBS:current/synthesis.md §Explicit blockers]
3. This is the third S1 in a row with no measurement, so we are close to stagnating. The cheapest way to gain information is to stop trying to lock everything at once. S1 should lock only a minimal executable core. That core is the inventory and exact accounting replay, H_b against the supported comparators, and a masked power.json at fixed K. W, the donor control and the synthetic calibration go to a later registration. [INFER]
4. Freezing the manifest needs a zero-GPU inventory first. Until that exists we cannot get the s_D values the MDE gate requires, so S1 cannot finish without it. [INFER]
5. The G1 unchanged-artifact ladder (C-0036/C-0037) does not depend on the computation blockers. Its first step is an eligibility inventory, and it should be registered as a separate small prereg in the same S1. Otherwise the proof track stalls behind the computation design. [INFER]
6. I am not proposing any kills: no claim has been tested. I am flagging this for non-blocking PI review because a self-declared non-lockable draft was locked, which weakens the S7 guard. [OBS:STATE.yaml pending_human]

```vote
next: S1
focus: [C-0033, C-0034, C-0035, C-0025, C-0029, C-0036, C-0037, C-0024]
reason: "E-0028 lock covers a text that declares itself non-lockable/non-executable; re-lock a minimal executable core (inventory+accounting replay, H_b vs supported comparators, masked power.json) and a separate G1 ladder prereg at 0 GPU-h, deferring W/donor/synthetic calibration"
est_cost_gpu_h: 0
unresolved_fatal:
  - "E-0028: locked prereg is self-declared DRAFT/not executable; the lock satisfies the S7 guard only formally"
  - "E-0028: execution manifest unresolved (row IDs, comparator support/recipe identity, cost completeness, seed provenance)"
  - "E-0028: simultaneous selection-aware interval procedure for H_star/G_star and its power penalty unspecified"
  - "E-0028: static W control features, selector and detectable-effect target unspecified"
  - "C-0035: donor/derangement identification of within-problem information unresolved"
kill: []
park: []
kill_direction: false
exploration_exception: false
calibration_passed: null
escalate: true
escalate_reason: "A prereg whose text declares itself NOT LOCKABLE was locked as E-0028, so the S7 guard can pass on a non-executable design; third consecutive S1 without measurement (stagnation risk). Non-blocking."
```