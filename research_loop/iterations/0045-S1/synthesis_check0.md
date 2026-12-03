I'm checking the synthesis against both candidates and both reviews. The check is done; here is the report.

# Phase C′ — Faithfulness check of the iteration-45 S1 synthesis (main thread)

**Summary.** I compared `synthesis.md` with candidates A and B, the two reviews, the graveyard, the directives and the CHARTER. The synthesis keeps most items accurately and adds no new claim IDs. It does not invent citations: both refs were verified by both reviews. It is also careful not to promote anything. **I reject it on validity grounds, not on style:**
1. Its only preregistration is non-runnable by its own admission. It has null thresholds and no metric direction.
2. It drops the quantitative core of candidate A, including a zero-GPU admission computation that A specified concretely. It then states that "no calculation is supplied".
3. It softens a fatal flaw that one review raised against the design it adopts.

I am fairly confident in items 1 and 2. Item 3 is a judgment about framing.

## 1. Dropped items without a stated reason

- **A's quantitative structural argument is missing.** Under A's blind-adoption model M1, the population accuracy contrast is Δa = α·E[p(1−p)(1−s)]. Here α is the probability that the hinted attempt copies the first answer, p is the per-problem accuracy and s is the submission rate of wrong attempts. A gave planning values: Δa ≈ 1.4–3.6 points against an MDE (minimum detectable effect) of 3.7–5.9 points. For the answer-match endpoint the MDE is 0.13–0.20 against a planned effect of 0.18–0.27. Review_of_A made two criticisms: the aggregate non-submission rate is substituted into a difficulty-weighted expectation, and historical-to-fresh transport is assumed. Review_of_B checked the arithmetic and called this the key unique value. The synthesis keeps only "A and one review regard cancellation and variance as making the accuracy design inadequate". The numbers and the formula are gone, and the Dropped table gives no reason. They should be kept, with review_of_A's caveats attached.
- **A's admission step is missing, and its absence is then described as a gap.** A's "Step 0" is concrete:
  - estimate E[p(1−p)] = mean_i k_i(6−k_i)/30 from stored seeds 1–6, where k_i is the number of correct seeds out of 6;
  - compute the W-stratum size and its clustering;
  - simulate M0 panels with the problem-clustered bootstrap;
  - launch with the smallest m ∈ {4, 6} for which MDE(Δmatch_W) ≤ 0.18 under full dependence;
  - otherwise redesign.

  A estimated this at "minutes on gpu-server CPU". The synthesis instead says "no calculation is supplied here" and "CPU runtime is unknown". That misrepresents A. A computable rule existed; whether it is accepted is a separate question.
- **A's M1 last-row bound is dropped silently.** The bound says that a single hinted round cannot beat keeping the first answer on submitted first attempts. Review_of_B's correction should come with it: the bound holds equally for a fresh resample, so it is not hint-specific. This should appear either in the Dropped table or in the retained text.
- **A's link of its census to C-0094 is dropped silently.** C-0094 is the claim, owned by thread T03, that evaluation errors occur in Euler discordant pairs. This is minor.

## 2. Distortion or strengthening

- Review_of_B's fatal-flaw arithmetic is presented as "a planning argument". Part of it is deterministic. The per-problem difference D takes values in {−1, 0, +1}, so s_D ≈ √P(D≠0). The condition s_D ≤ 0.186 therefore requires fewer than about 3.5% of problems to be discordant. Only the plausibility step, P(discordant) ≈ 2E[p(1−p)], is a planning assumption. The synthesis should separate the two parts and not file the whole argument under "scenario".
- I found no SPEC→FACT promotions. The status of G-0006 (the retired adoption-mixture explanation) is reported correctly: its revival needs held-out PERT (perturbed-hint) outcomes within 8 points, as the graveyard states. C-0103 is correctly identified as already taken.

## 3. Conflicts

Conflicts are turned into actions rather than settled by argument. The problem is that every action ends in "runtime unknown / no calculation supplied", and A had already written one of those actions down precisely (section 1). As a result the endpoint conflict has no executable resolving step this iteration.

## 4. Fatal flaws raised by reviews

Review_of_B's fatal flaw against B is acknowledged but not addressed. The flaw is that B is not launch-ready again and leaves precision uncomputed, contrary to directive 12-02, which says "a fifth unexecutable S1 is a failure". The synthesis adopts B's backbone with exactly this gap and defers again. Review_of_A's fatal flaws against A are handled faithfully:
- the matching endpoint does not test C-0088's accuracy prediction;
- the W stratum is not invariant to gold corrections;
- the census cannot validate gold correctness;
- the G-0006 revival is unsupported.

## 5 / 5c. Machine-readable blocks and queue admission

- The YAML in `predictions`, the refs and the vote parse correctly. No new IDs are introduced.
- **The prereg fails 5c.** It is explicitly `runnable: false`. In its `predictions` block, `practical_effect_target: null` and `numerical_separation_thresholds: null`, and no direction or threshold is given for C-0085. The seed schedule, runtime estimate and executable command are all missing. Under 5c a non-runnable prereg is a validity problem. It also conflicts with directive 12-03, which asks S1 syntheses to queue short, executable pilot preregs.
- The fix is within the synthesis's role, because it registers work for Claude and does not measure anything itself. Register A's Step 0 as a runnable zero-GPU diagnostic prereg. It would use stored Euler S0 seeds 1–6 and produce the MDE for Δa, the MDE for Δmatch_W, discordance rates and W-stratum clustering. It needs a planted-variance known-answer test and a decision rule for each endpoint: launch the fresh pilot at m blocks if the MDE is at or below its target, otherwise redesign. Alternatively, drop the prereg block and say plainly that nothing is registered.

## 6–7. Readability, brief and research overview

The body is readable for an outsider. C, W and N, the rescue/breakage terms and PERT are all defined. The brief has every section, is in English, contains no tags or A/B labels and describes the IDs it uses. One understatement: the brief does not tell the PI that one review argued the one-block accuracy design almost surely fails its own admission inequality. No research-md block is present.

```verdict
approved: false
issues:
  - "The only prereg is declared non-runnable (runnable: false), and its predictions block has null thresholds and no direction for C-0085 or C-0088, which fails queue admission (5c) and conflicts with directive 12-03 asking S1 syntheses to queue short, executable pilots; either register a runnable zero-GPU admission diagnostic or remove the prereg block."
  - "Candidate A's Step 0 admission computation is dropped without a reason, and the synthesis then claims no calculation is supplied and CPU runtime is unknown. Step 0 estimates E[p(1-p)] from stored Euler seeds 1-6, sizes and clusters the wrong-answer stratum, simulates no-effect panels with the problem-clustered bootstrap, and launches with the smallest m in {4,6} for which MDE(Delta-match_W) <= 0.18; A estimated it at minutes of CPU. Restore it as the concrete resolving action (Claude executes) and keep the reviews' caveats."
  - "Candidate A's quantitative cancellation argument is reduced to one sentence, with no reason given. Restore the formula Delta-a = alpha*E[p(1-p)(1-s)], the planning values (Delta-a about 1.4-3.6 points vs accuracy MDE about 3.7-5.9 points; matching effect 0.18-0.27 vs MDE 0.13-0.20) and review A's caveats (aggregate-rate substitution, historical-to-fresh transport assumption)."
  - "Review B's fatal flaw is reframed entirely as a planning argument. That flaw is that the adopted one-block accuracy design needs s_D <= 0.186, i.e. under about 3.5% discordant problems. Because D takes values in {-1,0,+1}, that equivalence is deterministic; only the discordance plausibility is an assumption. Separate the two, and say in the brief that one review judged the one-block design almost surely underpowered."
  - "A's bound that a single hinted round cannot beat keeping the first answer on submitted first attempts is dropped silently, along with review B's correction that the same bound holds for a fresh resample, so it is not hint-specific; also A's link of the census to C-0094 (Euler discordant-pair evaluation errors, thread T03). List them in Dropped or retain them."
```

## My vote

Calibration has passed. This thread has nothing in the inbox and nothing pending, so S8 is not available. S6 has no prior S5 to build on, and S4 has no supported hypothesis. The cheapest step that reduces uncertainty is the zero-GPU admission computation that A specified. It decides whether either endpoint is detectable at all. Repeating S1 is worthwhile only if this time it registers that computation as a runnable prereg with a conditional fresh pilot behind it. Without that, it would be another fifth-time failure. Thread T05 (Part A frontier) owns the complete-procedure PHP comparisons, so this diagnostic only matters if it is cheap. I keep priority normal and escalate because the run of S1 iterations with no measurement continues.

```vote
next: S1
focus: [C-0085, C-0088, C-0048]
reason: "Register and run the zero-GPU admission calculation from stored Euler seeds (detectable effect for the accuracy contrast and for the answer-repetition contrast between hinted and fresh attempts), with a conditional fresh pilot behind it, so the hint-effect question (C-0085), the execution-confounding hypothesis (C-0088) and the grading/cost-distortion hypothesis (C-0048) finally get a runnable experiment."
est_cost_gpu_h: 0
unresolved_fatal:
  - "No runnable preregistration exists for the matched Euler hinted-versus-fresh diagnostic; the current prereg has null thresholds and runnable: false."
  - "The one-block population-accuracy design needs s_D <= 0.186 at n=170 for a 4-point target, which is likely unmet; precision has not been computed from stored seeds."
kill: []
park: []
kill_direction: false
exploration_exception: false
calibration_passed: null
split: []
priority: normal
escalate: true
escalate_reason: "The main thread has again produced no runnable experiment. A zero-GPU admission calculation that one model fully specified (minutes of CPU on stored Euler seeds) was dropped from the synthesis instead of being registered. The PI should check that the next S1 registers and runs it, and consider whether this diagnostic still matters given that thread T05 owns the Part A method comparisons."
```