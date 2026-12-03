## Phase C′ — Faithfulness check of the iteration-45 S1 synthesis (main thread)

**Summary.** I compared the synthesis with both candidates and both reviews, and I checked its preregistration against the stored manifest, the prereg template and the graveyard. The synthesis is careful, and on the science it is largely faithful. It records every fatal flaw the reviews raised against Candidate A, keeps both formal models, and correctly makes no claim changes.

I still reject it, for four reasons that each come with a concrete fix:

1. It drops the top proposal of both candidates from the queue. That proposal is a freshly generated, matched hinted-versus-fresh panel. The synthesis splits off Candidate A's built-in launch gate and registers only that gate, a CPU-only calculation of statistical power from stored rows. It settles by argument, not by a resolving action, the question the reviews disagreed on: whether the gated panel can be launched.
2. This contradicts the binding 12-03 directives: run pilots, prefer fresh generation over more stored-row diagnostics, and do not produce another S1 that leads to no measurement.
3. The gate calculation has a bias in how it builds its null distribution, which can push the gate toward passing.
4. It cites a file not among the inputs, and the brief uses undefined terms.

I am fairly confident in all four.

### 1. Dropped items (faithfulness item 1)

- **The fresh matched panel is not registered.** Both candidates ranked it first.
  - Candidate A's version already contains everything the synthesis says is missing:
    - a zero-GPU "step 0" with a computable launch rule (the smallest number of first-attempt blocks m ∈ {4, 6} whose minimum detectable effect, MDE, for the wrong-stratum answer-match contrast is ≤ 0.18);
    - an explicit "redesign, do not run" branch;
    - a throughput tranche of the first 60 attempts, which stops generation if the projected cost exceeds the 12 GPU-hour cap.
  - The synthesis keeps the gate and drops the conditional generation. Its own decision table then sends even a passing outcome back to another S1 ("S1 to freeze the narrowly scoped fresh pilot").
  - So the earliest any fresh measurement could happen is two iterations from now. That is despite the iteration-39 decision, where both voters asked for a launchable fresh contract, and despite the directive that a fifth unexecutable S1 is a failure.
  - The obvious resolving action is a second prereg for the fresh pilot that depends on the admission diagnostic and launches only if its gate passes. It would combine Candidate A's match endpoint and gate with Candidate B's fresh first attempts, its `unknown`-hint coverage of the stratum with no submitted answer, and its fully charged costs.
- **The specification census is not registered, and no reason is given.** This is Candidate A's zero-GPU check of all 170 Euler problem statements and of answer normalization. The synthesis keeps it as "evaluation preparation" (shortlist item 3) but does not queue it. Rule 14 (audit the grader and gold labels first) and the 12-03 directive (queue up to 6 pilot-tier preregs) both favour queueing it. The synthesis already narrows its scope correctly (it is not full validation of the gold answers), so registering it would cost little.

### 2. Distortion and misattribution (item 2)

There is no SPEC→FACT inflation. The planning numbers stay labelled as assumptions, and the synthesis correctly describes the reviewer's "almost surely underpowered" as plausibility reasoning, not a measurement. Attributions to the two reviews are correct.

One unverifiable pointer: `[OBS:check_feedback.md]` is cited three times, including to justify why the admission diagnostic ranks first. No such file exists among the inputs. That evidence needs to be restated inline or removed.

### 3. Conflicts settled by argument (item 3)

The conflict table turns most disagreements into the zero-GPU calculation, which is good. But one conflict is never listed and is settled by argument: **whether Candidate A's gated design can be launched**. One review rated A launchable once fixed; the other said neither candidate is launch-ready. The synthesis's opening sentence ("neither candidate establishes that fresh generation is ready to launch") takes the second side. The fix is to register the gated pilot (see section 1), which is the resolving action.

### 4. Review flaws (item 4)

All of these are handled correctly:
- the four fatal objections to Candidate A (the answer-match endpoint does not test C-0088's accuracy prediction; the wrong-stratum statistic depends on the gold labels; a statement census cannot validate gold answers; the G-0006 revival substituted a different endpoint);
- the operational objection to Candidate B (no power calculation, not launch-ready);
- the C-0103 identifier collision;
- the invalid negative-α simulation fixture.

### 5. Prereg validity (items 5 and 5c)

What passes:
- It follows the template.
- The budget (0 GPU-hours, 1 CPU-hour) is within the cap.
- It has known-answer fixtures and a `predictions` block with metric, direction and threshold.
- It has no undefined dependencies.
- The manifest does list exactly 12 Euler seed files (euler and eulert, seeds 1–6) with hashes.
- The estimator q̂ = mean k(6−k)/30 is the correct unbiased estimate of E[p(1−p)].

**Defect in step 4.** The null law for H and F answers is "the empirical per-problem distribution of normalized submitted answers" over the six seeds, and that set includes the seed supplying the first attempt (A1). This inflates the chance that a "fresh" draw collides with A1 in stratum W (submitted but wrong), which biases the variance s_D and therefore the very MDE the gate tests. The estimate must leave out A1's own seed. Candidate A's Proposal 3 already estimated collisions from the other seeds only.

### 6. Readability and the brief (item 6)

The body is mostly self-contained: E-0049, PERT, ONE, ASC-2, C/W/N and G-0006 are all explained. The brief has problems:
- "answer-matching effect" and "the proposed match design" are never defined for the PI. It should say this is how often the hinted attempt repeats the first attempt's answer, compared with a fresh attempt.
- "Under the registered dependence scenario" is unexplained jargon.
- It does not tell the PI that fresh generation has again been deferred, with the main thread at 0 GPU-hours used out of 300. Given the escalation history, that is a material omission.

### 7. Research overview

There is no `research-md` block, so nothing to check.

```verdict
approved: false
issues:
  - "Both candidates' top proposal (a freshly generated matched hinted-versus-fresh Euler panel) is dropped from the queue without a resolving action. Add a second pilot-tier prereg that depends on the admission diagnostic and launches only if its match-MDE gate passes (smallest m in {4,6} with fully dependent MDE <= 0.18). It must use fresh first attempts, an H arm with the literal 'unknown' hint on the no-submitted-answer stratum reported separately, fully charged tokens including failed retries, a first-60-attempt throughput tranche with a stop rule, and a GPU cap of 16 hours or less. Change the decision table so that a passing gate triggers that prereg instead of another S1."
  - "The conflict over whether Candidate A's gated design can be launched (one review: launchable once fixed; the other: not launch-ready) is settled by assertion in the opening summary. List it in the conflict table and resolve it with the gated prereg above."
  - "The specification and normalization census (zero GPU; Claude labels; at least 4 of 5 planted statement mutations must be detected) is kept but neither registered nor given a reason for exclusion. Register it as a pilot-tier evaluation prereg with the scope limits already stated, or state why it is excluded."
  - "Admission step 4: the null answer distribution for H and F must leave out the seed that supplies the first attempt A1. Including it inflates fresh collisions in stratum W and biases s_D and the gate's MDE."
  - "Remove or restate inline the three [OBS:check_feedback.md] citations; that file is not among the inputs, and one of them supports the ranking."
  - "Brief: define the answer-match quantity in plain words (how often the hinted attempt repeats the first attempt's answer, compared with a fresh attempt); replace 'registered dependence scenario' with plain wording; state that fresh generation remains unqueued and that the main thread has used 0 of 300 GPU-hours."
```

---

## Vote

The main thread has no experiment queued or running and nothing in its inbox, so S8 would be invalid. Queue room is 20.

The most important uncertainty is still unmeasured: does a hint change Euler second attempts under matched execution? Only fresh generation answers that. The cheapest path is the corrected synthesis: the admission diagnostic (minutes of CPU) plus a pilot gated on its outcome. The thread should then think rather than design more experiments. S3 can sharpen what the answer-law contrast and the accuracy contrast each predict, as the synthesis proposes.

I escalate (non-blocking) because this thread has spent several S1 iterations without one GPU measurement. That conflicts with the 12-03 throughput directives, and a human should know.

```vote
next: S3
focus: [C-0085, C-0088, C-0048]
reason: "While the corrected admission check and a gated fresh pilot run in the queue, sharpen quantitative predictions that separate how hints change answers on Euler (C-0085) from the claim that the historical hinted-versus-fresh accuracy gap is only an execution artefact (C-0088) and from grading or cost errors (C-0048)."
est_cost_gpu_h: 0
unresolved_fatal:
  - "No fresh matched hinted-versus-fresh Euler pilot is registered; the synthesis queues only a CPU power calculation whose passing outcome routes back to another S1."
  - "The admission calculation's null answer distribution includes the first attempt's own seed, which biases the match-endpoint MDE gate."
kill: []
park: []
kill_direction: false
exploration_exception: false
calibration_passed: null
split: []
priority: normal
escalate: true
escalate_reason: "The main thread has gone several S1 rounds without a single fresh measurement and has used 0 of 300 GPU-hours. This synthesis again queued only a CPU power calculation and deferred the fresh hinted-versus-fresh Euler pilot that both models proposed. Please confirm that, under the 12-03 pilot-tier directive, a pilot gated on that calculation may launch without a further S1 round."
```