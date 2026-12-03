I checked the synthesis against both candidates, both reviews, the claim ledger, the prereg template and the 12-03 directives. Its account of the two candidates is mostly faithful, but I am rejecting it for one validity problem and a few smaller ones:

- **Main problem:** the only preregistration in it describes itself as not runnable. It also uses the full confirm-tier power gate as its admission gate, although the operator directive asks for an executable pilot.
- **Smaller problems:** three points from the review of B were dropped without a reason, the C-0100 ledger note may lose content, and the PI brief uses terms it never explains.

I am confident about the prereg problem. The notes-overwrite problem depends on how the engine applies `notes` updates, which I could not see.

## 1. Items dropped without a stated reason

Most dropped items are listed with reasons in the synthesis's §4 table. The review of A's four fatal flaws are all handled there:
- terminal-error rescues do not prove an artifact;
- "exact" replay is not established;
- the hazard model does not imply restart decisions;
- fresh S0 cannot attribute the historical gain to the self-test instruction.

Three substantive points from the review of B disappear without a stated reason:
- **Direction of the omitted-cost bias depends on the comparator.** Missing retry costs grow with the number of attempts. RESTART averages about 1.35 attempts, ONE uses 1 and ASC-2 about 2.6. So omitted cost works against RESTART's +0.78 U gain over ONE, but can only widen RESTART's ≈ +5.6 U lead over ASC-2. (ASC-2 is the agreement-stopping baseline; U = 100·accuracy − 0.5·thousand tokens.) The synthesis keeps only "corrections must be comparator-specific", and the direction and the +5.6 U figure are gone. This matters for how much the audit can change.
- **Answer eligibility differs between arms.** ONE credits any parsed answer, with no cap. RESTART credits only answers that were formally submitted within the cap. That makes the recorded RESTART gain conservative on this axis. The synthesis describes both rules but not this consequence.
- **The cheapest check is missing.** The zero-token and `error` rows can be counted directly in the 12 stored seed files, and the generator already prints a zero-token count. That bounds the cost lost after a second failure before any log recovery. The conflict table's resolving action for "do stored records justify another diagnostic?" ("one bounded manifest/log inspection") does not name this cheaper step.

## 2. Distortions or misattributions

- Line 22 says "Both candidates propose separating gross rescues, lost first-answer credit, failure kinds, and cost corrections." Only A proposed the rescue/lost-credit split by failure kind; the review of A credits it to A. B proposed the accounting identity and reconciliation. This is minor, but agreement is being overstated.
- Evidence tags are not upgraded anywhere. The figures (+2.65 points, +3.75k tokens, ≈ 0.78 U, 51.5% at the chord) are correctly called recorded or derived, not audited. I recomputed the chord myself: (14.28 − 10.53)/(27.09 − 10.53) = 0.226, which gives 50.7 + 0.226 × 3.4 ≈ 51.47%, a gap of ≈ 1.83 points. That matches.

## 3. Conflicts resolved by argument

None improperly resolved. Each conflict gets a resolving action. The correction to the hazard-to-policy argument comes from the review of A, it is mathematically correct, and it is attributed.

## 4. Fatal flaws or fabrication ignored

None ignored. Both citations (arXiv:2505.17813 and doi:10.1016/0020-0190(93)90029-9) were verified by the reviewer.

## 5 / 5c. Machine-readable blocks and queue admission — the main problem

- **The prereg is not runnable as written.** It says "Admission status: NOT READY FOR QUEUE ADMISSION". Its pseudocode can return NOT ADMITTED, and its decision table sends a failed admission gate to "S1". Under item 5c that is a validity problem: once the synthesis is approved, each locked prereg becomes a queue ticket (PROCESS.md), so this one would occupy the queue with a run that is designed not to start.
- **It conflicts with the binding directives, and the synthesis never says so.**
  - The 12-03 operator directive requires T05 to "lock ONE executable pilot-tier prereg next iteration, on FRESH generation, with measured baselines … plus a 10-row dry run".
  - The 12-02 directive warns that "a fifth unexecutable S1 is a failure".
  - The 12-03 two-tier directive reserves full power analysis for the CONFIRM tier.

  The synthesis sets Tier: pilot but makes a confirm-tier power gate the admission condition.
- **The gate cannot be passed with what the prereg contains.** Rule 11 still asks for a stated detectable effect. A runnable fix is to make it a computed first step with a fixed stop rule:
  1. Claude computes s_D for RESTART − ONE from E-0100's per-problem Euler rows (the review of B notes these exist), and from the 10-row dry run.
  2. The plausible effect is declared. The only reference is P01's +1.78 points, which comes from the self-test setting and must be labelled so.
  3. A numeric threshold is declared, with what happens if the MDE exceeds it.
- **Other runnability gaps.** Seeds are "six fresh seed labels" that are not specified. The instance manifest and cluster map are "to freeze", not referenced. The plan changes RESTART to at most 3 attempts, while E-0100 and C-0100 used 2, and gives no reason. Reporting m = 2 as well would keep continuity with E-0100.
- **Possible loss of ledger content.** The `update` for C-0100 replaces the existing note. The old note held the E-0100 figures and the finding that the sequential shorter-attempt successor reproduces ALWAYS-SHORTER (keep the shorter of two attempts) and is prior art. If the engine replaces rather than appends `notes`, that is lost. The body keeps the prior-art point, but the ledger would not.
- No new claim ids are issued, no claim changes to supported or refuted, and the YAML of the predictions block looks valid.

## 6. Readability of the PI brief

- **"RESTART" is never defined.** It means starting a fresh second attempt when the first did not submit within the 38k-token cap.
- **"Utility" is undefined.** "0.78-unit utility increment" has no formula, so the PI cannot judge it against the 2.0-unit useful-effect threshold.
- **"Hazard-model choice" is unexplained jargon.** It refers to the chance that an attempt submits in the next tokens, as a function of tokens already spent.
- **"Prepare the fresh MathConstruct comparison" hides two things:**
  - which arms are compared: RESTART against ONE, ASC-2 and ALWAYS-SHORTER;
  - that nothing is queued this iteration, which the operator specifically asked about.

## 7. Research overview

No `research-md` block; none is required in S1.

```verdict
approved: false
issues:
  - "The prereg labels itself 'NOT READY FOR QUEUE ADMISSION' and its pseudocode can return NOT ADMITTED, so it is not runnable as written and would occupy the experiment queue (check item 5c). Either make it runnable or withhold the prereg block."
  - "The prereg applies a confirm-tier admission gate to a pilot-tier design, which conflicts with the 12-03 directives (pilots: fixed design, one quick pre-flight, run; power analysis only at CONFIRM tier; T05 must lock ONE executable fresh-generation pilot with a 10-row dry run). The synthesis never mentions this conflict. Fix: make the MDE a computed first step. Claude computes s_D for RESTART minus ONE from the E-0100 per-problem Euler rows and from the dry run. Declare the plausible effect (the only reference is P01's +1.78 points from the self-test setting, labelled as such), a numeric MDE threshold, and what happens if the MDE exceeds it."
  - "The prereg leaves the seed labels and the MathConstruct instance manifest and cluster map unspecified ('to freeze'). Name the seed labels and reference the manifest file, or state the deterministic rule that produces them."
  - "The prereg changes RESTART to at most 3 attempts, while E-0100 and C-0100 used 2, and gives no reason. Either justify the change or also report the 2-attempt policy for continuity."
  - "Three substantive review-of-B points are dropped without a stated reason. (a) Omitted retry cost grows with the number of attempts, so it works against RESTART's +0.78 U over ONE but can only widen RESTART's roughly +5.6 U lead over ASC-2. (b) The answer-eligibility asymmetry (ONE credits any parsed answer; RESTART credits only submitted answers within the cap) makes the recorded RESTART gain conservative on that axis. (c) Counting the zero-token and error rows in the 12 stored seed files is the cheapest first bound on missing cost. Restore them or give reasons."
  - "Line 22 attributes the rescue / lost-credit / failure-kind decomposition to both candidates; only candidate A proposed it. Correct the attribution."
  - "The C-0100 notes update replaces the existing note. If notes are overwritten, the E-0100 figures and the finding that the sequential shorter-attempt successor reproduces ALWAYS-SHORTER and is prior art are lost from the ledger. Carry them into the new note."
  - "The brief uses RESTART, 'utility' and 'hazard-model' without definitions. It should define RESTART (a fresh second attempt when the first does not submit within 38k tokens), give U = 100·accuracy − 0.5·thousand tokens and the 2.0-unit useful-effect threshold, name the arms of the fresh comparison (RESTART vs ONE, ASC-2, ALWAYS-SHORTER), and state plainly that no experiment was queued this iteration."
```

## Vote

The thread has nothing running or in its inbox, so S8 is not allowed. S6 requires an S5 stage, and the decisive comparison against PHP (Progressive-Hint Prompting) is not ready for a PoC (proof-of-concept) anyway. The right next step is S1 again, with one narrow job: produce a single runnable fresh-generation pilot on MathConstruct in the standard no-check setting. Its arms would be RESTART and ONE, ASC-2 and ALWAYS-SHORTER, all scored from the same fresh attempts. It needs a 10-row dry run and an MDE computed as its first step, with a declared stop rule. This is exactly what the 12-03 directive asks for, and it is the cheapest way to get standard-setting MathConstruct evidence, which C-0100 currently lacks entirely.

The audit of stored Euler rows should be limited to counting zero-token and error rows, not a recovery project. The directives record that the stored-row diagnostics in E-0050/51/52 found the needed metadata absent. I raise an escalation because this thread risks another iteration without an executable experiment, which the operator called a failure condition.

```vote
next: S1
focus: [C-0100, C-0117, C-0118]
reason: "Write one runnable fresh-generation pilot for C-0100 (does restarting an unfinished attempt beat measured baselines on accuracy and tokens): MathConstruct, no-check setting, restart vs one attempt, agreement-stopping and keep-the-shorter baselines, 10-row dry run, MDE computed as the first step with a fixed stop rule."
est_cost_gpu_h: 5
unresolved_fatal:
  - "The only prereg is self-declared not ready for queue admission, so no executable experiment exists for this thread."
kill: []
park: []
kill_direction: false
exploration_exception: false
calibration_passed: null
split: []
priority: high
escalate: true
escalate_reason: "The RESTART frontier thread again produced a design that is not runnable: the synthesis made a full power calculation the admission gate for a pilot, contrary to the 12-03 two-tier directive. The PI may want to confirm that pilots can run with an MDE computed during the dry run, so the thread stops cycling through S1."
```