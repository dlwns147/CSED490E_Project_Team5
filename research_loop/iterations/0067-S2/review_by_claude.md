**Gate review of the iteration-67 S2 draft (focus C-0122 and C-0123)**

**Summary.** The draft proposes two open questions. C-0122 asks whether the within-problem link between shorter output and correctness weakens when a problem needs a larger construction. C-0123 asks whether T06's training gains can be attributed to shortness, using a shuffled-shortness control. I think its accounting is honest. It correctly sees that C-0123's control already sits in T06's draft, and it avoids a duplicate thread. I checked the E-0102 calibration file (10 problems, 9 source clusters, 80 attempts, 2 mixed-outcome problems) and the T06 iteration-62 files, and they match what the draft says about them. I fetched the abstract pages for MathConstruct (arXiv:2502.10197) and ShorterBetter (arXiv:2504.21370). Both titles are correct, and ShorterBetter does define its target as the shortest correct sample.

I still disagree on three points. The ranking is driven by a "0 GPU-hours" check that cannot resolve its own question. The proposed ledger edit to C-0123 removes the claim's only contradictable prediction. And the draft misses the most obvious confound for C-0122, which is selection on completion.

I scanned the project independently only through the ledger and the T06 files. No `your_own_scan.md` was supplied, so I cannot compare the two lists. I did not find a missing Part A or Part P problem that is new since the last scan.

**1. C-0122 is ranked first on cost, but its power is unexamined.**
- The draft says no MDE was computed. Rule 11 asks for that number before ranking something as the cheapest decisive test.
- The falsifier is a difference of 0.10 in the within-pair shorter-is-correct rate between two size strata. That rate is computed over correctness-discordant pairs, meaning pairs of attempts where exactly one is correct.
- Take the pooled rate of 0.66 from C-0054 (shorter attempt correct in 66% of discordant MathConstruct pairs). A paired, problem-clustered difference needs a few hundred discordant pairs per stratum, and many more problems once clustering is included. [INFER]
- E-0102's calibration found mixed outcomes in only 2 of 10 problems (fraction 0.2). Mixed problems are the only ones that produce discordant pairs. The planned panel is not large enough to supply that many pairs per stratum. [OBS:~/SJ/POSTECH/nlp/host/rloop/experiments/E-0102/results/calibration.json]
- So the zero-GPU specification review is cheap, but the question it feeds is probably imprecise, in the sense of rule 15: it would run and still return an interval too wide to decide anything.

**2. Selection on completion is a missing alternative mechanism.**
- The draft's offset algebra (L = b_i + V) rules out a fixed answer size as the cause. It leaves the bigger confound untouched.
- The interaction is measured among finishers only (F=1). Larger constructions hit the token cap more often. Among finishers, the surviving attempts are those whose thinking was short enough to fit, which compresses the length variation and removes the attempts that were both long and correct.
- Conditioning on F=1 can therefore attenuate or flip the shortness association through the cap, with no change in the underlying relation between length and correctness. Size, truncation rate and difficulty move together, so a size interaction would be hard to separate from this. [INFER]

**3. The C-0123 ledger edit makes the claim unfalsifiable.**
- The draft replaces the prediction with "no effect direction is established". That is not a prediction the PoC can contradict, which breaks rule 12.
- The new falsifier says "prespecified margins" without stating any.
- The correction that overlapping CIs do not show equivalence is right and should be kept.
- The claim should stay directional and quantitative, with an equivalence margin tied to something measurable.

**4. The shuffled control carries added noise, and the draft does not discuss it.**
- Shuffling shortness scores among finishers keeps the reward multiset and the finishing incentive. It also injects pure noise into the advantage of every finisher.
- A slower or noisier shuffled run can therefore look like "shortness mattered" without shortness-specific signal being responsible.
- The finish-only arm is the noise-free comparator. The contrasts should be read as shortness reward versus finish-only reward (does adding shortness help?) and shortness reward versus shuffled reward (is the shortness-to-trajectory link responsible?). Training-run variance should be the equivalence yardstick.

**5. Minor points.**
- Part P has no finding this scan, and the draft says so. That is acceptable because T07 is active.
- The reference matrix says "task and parser sections inspected" for MathConstruct and mentions parameterized matrices and lists. I could verify only the abstract-level facts, so the wording should be narrowed to what was actually read.
- The T06 path in the draft's OBS tags is outside this repository. That is acceptable, but the reader needs the one-line description that those are iteration-62 synthesis and review files.

```verdict
pass: false
issues:
  - issue: "C-0122 is ranked first because its specification check costs 0 GPU-hours, but no MDE is given for the size-stratum contrast, and the evidence on hand points to it being underpowered. The contrast is a difference in the within-pair shorter-is-correct rate (pooled value 0.66 in C-0054, on correctness-discordant pairs) with a 0.10 target. Only mixed-outcome problems yield discordant pairs, and E-0102's calibration found 2 of 10 mixed. Resolving 0.10 between two strata with problem clustering plausibly needs hundreds of discordant pairs per stratum. The panel cannot supply that, so the likely outcome is an imprecise result, which would not decide the question."
    counter_proposal: "Before ranking or voting on C-0122, have Claude compute the source-problem-clustered MDE (2.80 s_D / sqrt n) for the stratum difference, using the mixed-problem fraction and discordant-pair count per stratum from E-0102's fresh data (or a conservative binomial bound). If that MDE exceeds 0.10 at any affordable panel size, rank C-0122 below the T06 requirements and fold it into T06 as a descriptive stratified report with no verdict. Otherwise keep it, and state the required panel size next to the GPU cost instead of '0 GPU-hours'."
    severity: major
  - issue: "The draft misses the most direct trivial explanation for any size interaction. The statistic is computed only among normally completed attempts (F=1). Larger constructions hit the token cap more often, so completion selects the shorter-thinking attempts and removes long-but-correct ones. That compresses length variation and can attenuate or flip the shortness association through the cap alone, without any change in how length relates to correctness. The offset algebra only excludes a fixed answer size and does not address this."
    counter_proposal: "Register the finisher fraction per size stratum as a covariate, and report the shortness statistic both among finishers and in a version that treats capped attempts as the longest and incorrect, with the truncation rule stated before looking at outcomes. Add to the non-problem list: 'the interaction disappears once completion rate per stratum is matched or modelled'. Add a falsifiable prediction: if the cap is the cause, the interaction should track the stratum's capped-attempt rate rather than the specified size."
    severity: major
  - issue: "The proposed C-0123 update replaces the claim's directional, contradictable prediction with a sentence saying no effect direction is established. That leaves nothing the PoC can contradict (rule 12). The new falsifier also relies on 'prespecified margins' that are never stated, so equivalence cannot be decided as written."
    counter_proposal: "Keep a quantitative prediction: with LoRA arms trained under the same schedule and independent repetitions, the intended-minus-shuffled contrast in utility (U = 100*acc - 0.5*ktok, fully charged tokens) has the sign and size implied by the T06 model, and it exceeds the across-repetition training SD. Set the equivalence band to a stated multiple of that SD (for example 1 SD of utility across repetitions) and write it into falsified_by. Keep the draft's correction that overlapping separate CIs do not show equivalence."
    severity: major
  - issue: "The shuffled-shortness arm adds gradient noise to every finisher's advantage as well as removing the shortness link, and the draft does not discuss this. A weaker or noisier outcome in the shuffled arm could therefore be read as shortness-specific benefit when part of it is just noisier updates."
    counter_proposal: "State that attribution rests on two contrasts: shortness reward versus finish-only reward (does adding shortness help beyond finishing?) and shortness reward versus shuffled reward (is the shortness-to-trajectory link responsible?). Use the across-repetition training variance as the yardstick for both. Say explicitly that the shuffled arm alone cannot separate signal removal from added noise."
    severity: major
  - issue: "The reference matrix says the task and parser sections of MathConstruct were inspected and mentions parameterized matrices and lists. The abstract page I fetched supports only: problems with constructed mathematical objects and automated verifiers (121 problems; the abstract page gives no variation count). The matrix therefore claims more reading than the abstract supports."
    counter_proposal: "Narrow the matrix wording to what was read (abstract-level: constructive problems, automated verifiers), or fetch the paper's task-format section before asserting object formats. Neither paper's title or the ShorterBetter 'shortest correct sample' description needs changing."
    severity: minor
endorse: []
```