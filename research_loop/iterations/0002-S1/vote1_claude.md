I'm voting **S1** to repair the E-0027 preregistration (the locked plan for the experiment) and re-lock it before anything runs.

- **The plan is locked with known defects.** E-0027 was locked from a synthesis Codex rejected twice, and the eight issues in the second rejection are still open. [OBS: host/rloop/iterations/0002-S1/synthesis_check1.md]
- **Four defects make the results unreadable**, so running S7 on this plan would waste the run:
  1. The learned policy picks the number of attempts K from {2, 3}, but each headroom bound covers only one K. A K=3 policy measured inside a K=2 cell breaks the same-class comparison the decision rule depends on.
  2. The "strongest comparator" is chosen by mean U on the same rows it is evaluated on, and that choice is not repeated inside the bootstrap. This pushes the headroom estimate down, which favours the "no headroom" conclusion (C-0033).
  3. Contrast O subtracts the comparator's absolute utility from A's oracle, which is a gain over ONE. The two are on different scales.
  4. The planted-signal check can fail a correct implementation when headroom or power is low. That would wrongly mark the run "infeasible as designed".

  [INFER]
- **The rest can be fixed in the same pass:**
  - Drop the claim that an A/A same-reader rerun identifies the reader effect on D. It only measures sampling variability.
  - State δ_U = 2.0 U plainly as a design choice. Remove the cross-contrast MDE argument and the claim that Euler cannot be confirmed.
  - Narrow C-0035 to the held-out utility of the frozen procedure, or add a control that separates difficulty-based allocation from within-problem information.
  - Tie the C-0037 lemma-stage gate to the endpoint it actually powers.

  [INFER]
- **Why S1 rather than S7:** changing a locked plan during S7 counts as tampering and stops the loop for a human. Fixing the design now costs 0 GPU-h and a few agent-hours, and E-0027 stays the cheapest, highest-information next experiment. [INFER]
- **Nothing to kill or park.** All of these are design defects, not evidence against any claim.

```vote
next: S1
focus: [C-0033, C-0034, C-0035, C-0025, C-0029, C-0024, C-0037]
reason: "E-0027 prereg was locked with Codex's unresolved validity defects (K across classes, in-sample comparator choice, contrast-O scale, unreliable planted-signal check); repair and re-lock at 0 GPU-h before S7"
est_cost_gpu_h: 0
unresolved_fatal:
  - "E-0027: learned policy picks K in {2,3} while headroom bound B^c and comparator are per-K, so G and H are not same-class (synthesis_check1 issue 1)"
  - "E-0027: strongest comparator picked by mean U on evaluation rows and not re-picked inside the bootstrap; biases H toward C-0033 (issue 2)"
  - "E-0027: contrast O mixes oracle gain over ONE with comparator absolute U (issue 6)"
  - "E-0027: planted-signal check (LCL(G) > no-signal G-hat) can reject a correct pipeline; needs synthetic population with known contrast and tolerance (issue 8)"
  - "C-0024/step 0c: A/A rerun claimed to identify reader effect on D; it only estimates sampling variability (issue 4)"
kill: []
park: []
kill_direction: false
exploration_exception: false
calibration_passed: null
escalate: false
escalate_reason: ""
```