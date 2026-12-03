I've finished reading the synthesis, both reviews and the outline of both candidates, and I'm writing up the check now.

# Synthesis faithfulness check: iteration 17, S1 (diagnose), main thread

## Summary

The synthesis body is faithful to both candidates and both reviews.
- **Euler design:** it adopts Candidate B's Euler identification-and-precision preparation as the main design. The four corrections to the earlier design are kept.
- **Fallback:** Candidate A's MathConstruct nested-partition test is kept as a deferred diagnostic, with its scope narrowed.
- **Dropped items:** the invalid failure-prevalence stop rule and A's broad conclusions about C-0047 (useful information arrives only after a second attempt is bought) are dropped, each with a stated reason.
- **Conflicts:** they are turned into actions with costs, not settled by argument.
- **Ledger blocks:** these are valid and change no claim's status.

The `brief` block has a real readability problem. It uses project terms that a reader who has not followed the project cannot decode without opening other files. That counts as a validity problem under item 6, so I reject until the brief is fixed. The fix is small.

## 1. Dropped items

- No substantive item from either candidate was dropped without a reason.
- Candidate A had three proposals (the Euler gate, the MathConstruct information-timing test, and the C-0048 distortion audit). All three appear either in the ranked shortlist or in the "Dropped" list with reasons.
- Candidate A's proposed rule to retire the Euler line is kept as a disputed planning option.
- Candidate B's corrections, label-uncertainty bounds and execution safeguards are all kept.

## 2. Distortion

- I found no evidence tag strengthened, for example a speculation turned into a verified fact.
- The 6.8% versus 96.6% synthetic detection figures are correctly described as properties of the synthetic instrument, not as Euler power.
- Review R1 asked that the clipping correction be kept apart from the executed E-0048 calibration. The synthesis does this explicitly.
- One minor point: the ONE baseline figures (51.5% accuracy, 10.50 thousand tokens) are tagged to the script, while review R2 traced them to `prev/synthesis.md`. This does not affect validity.

## 3. Conflicts

All four conflicts get resolving actions with a cost. These are: the prevalence gate, how unaudited labels enter the bounds, retiring versus redesigning the Euler line, and how severe A's design defects are. R2's concern that the bounds would be vacuous is handled by reporting the recorded-label estimate alongside the conservative bounds.

## 4. Review flags

R1 marked two items in A as fatal: the prevalence gate and the broad MathConstruct conclusions. Both are dropped or narrowed. Neither review suspected fabrication.

## 5. Machine-readable blocks

- **Claims block:** it contains only updates and leaves C-0059, C-0057 and C-0047 at their current statuses. No new claims are added, so the next free ID (C-0080) is not touched, and nothing is marked supported or refuted.
- **Prereg:** it is complete, with hypotheses, design, metrics, known-answer checks, decision rule, budget and pseudocode.
- **Research overview:** the synthesis has no `research-md` block, so item 7 does not apply.

## 6. Readability

The synthesis body is acceptable for an outsider. The `brief`, which the PI reads instead of the full synthesis, fails item 6:
- **"Euler panel" / "stored Euler panel":** never says this is 170 Project Euler problems, each attempted with 6 stored seeds.
- **"acquisition ceiling" / "total acquisition ceiling":** undefined. It is the best average utility gain that buying a second attempt could give, if the decision could depend only on whether the first attempt failed.
- **"utility units":** U = 100·accuracy − 0.5·thousands of tokens is never stated, and neither is the baseline the 2-unit threshold is measured against (keeping the first attempt).
- **"failure group":** never says this means first attempts that timed out, were truncated, hit a code error or gave no parsable answer.
- **"MathConstruct information-timing comparison remains the fallback":** neither the comparison nor what it would measure is explained.
- **"standard setting" / "answer-time checker":** "standard setting" should be spelled out as the setting with no external checker or self-test.

```verdict
approved: false
issues:
  - "Brief: explain 'Euler panel' as the stored attempts on 170 Project Euler problems with 6 seeds each."
  - "Brief: define 'acquisition ceiling' in plain words as the best average utility gain from buying a second attempt when the decision may depend only on whether the first attempt failed."
  - "Brief: state the utility formula U = 100*accuracy - 0.5*thousands of tokens, and that the 2-unit threshold is measured against keeping the first attempt (51.5% accuracy, 10.50 thousand tokens)."
  - "Brief: define 'failure group' as first attempts with a timeout, truncation, code error or no parsable final answer."
  - "Brief: describe the MathConstruct fallback in one sentence: on 276 stored MathConstruct problems, it measures how much retrospective value is added by knowing whether the second attempt is shorter, beyond first-attempt length and finish status, under the same payoff."
  - "Brief: spell out 'standard setting' as answering with no external checker or self-built test."
```