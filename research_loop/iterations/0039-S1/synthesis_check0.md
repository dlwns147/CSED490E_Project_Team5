# Phase C' — Faithfulness check of the iteration-39 S1 synthesis (main thread)

## Summary

I compared the synthesis against Candidate A, Candidate B, Review R1 and Review R2. I also checked it against the directives, the previous decision and the Euler audit record for E-0049 (the stored Euler acquisition diagnostic). The synthesis is careful about overstatement. It keeps A's identities and moves R1's four objections to B into a "Dropped" table with reasons. It changes no claim statuses, and its citations match verified entries.

I still reject it, for three reasons:
1. It emits a `prereg` block that cannot be run. Once approved, that block would be locked and become a queue ticket.
2. It leaves out the competing-hypothesis prediction tables from both candidates, which are the core S1 deliverable, without saying why.
3. It ignores R2's finding that not launching anything conflicts with the 12-03 pilot-tier directive. It settles that dispute by argument instead of turning it into a resolving action.

I am confident in (1) and (2). Item (3) is a judgment about faithfulness to a review, but R2's point is explicit and the synthesis never mentions it.

## 1. Items dropped without a stated reason

- **The competing-hypothesis prediction tables.** The S1 stage requires a table of predicted outcomes under each hypothesis, and both candidates supplied one.
  - B's table lists sign patterns for the placebo-minus-fresh contrast (Δ_{P−F}), the hinted-minus-placebo contrast (Δ_{H−P}), each first-attempt stratum, the termination channel and the drift terms. It covers five explanations: EXEC (execution confounding, C-0088), TERM (termination/submission), PRES (preservation of a correct first answer), RESCUE (re-checking a wrong first answer) and EVAL (label artefacts, C-0048).
  - A's table predicts Δa = 0 under pure execution confounding, plus rescue-only and preservation-only patterns.
  - The synthesis keeps only the decomposition formulas. Neither table appears in the body or the prereg, and no reason is given. R2 named B's sign-pattern discrimination as its main value. R1 asked only that the patterns not be presented as uniquely identified mechanisms. Neither review asked to remove them.
- **Known-answer and sanity checks for the fresh panel.**
  - B proposed: a reader reproduction of the stored ONE accuracy (51.47%); token reconciliation against server usage on the first 60 attempts, with a hard stop on mismatch; synthetic fixtures (a planted Δσ = 0.10 recovered as Δa ≈ 6.7, planted preservation-only and rescue-only cases); and a prompt-byte check for every arm.
  - A proposed planted zero, rescue-only, preservation-only and cancellation fixtures, plus injected failed-call tokens that must lower utility without changing correctness.
  - Only B's gold-hint control is dropped with a reason. All the other checks disappear silently, so the fresh design has no known-answer test.
- **R2's code finding on the cost half of C-0048.** C-0048 is the hypothesis that grading or cost-accounting errors inflate apparent headroom. R2 found that `tir_submit.py:180–184` retries a whole attempt once after an exception and does not charge the failed try's tokens. This is a concrete instance of that cost error and matters for the utility accounting. The synthesis does not mention it.
- **B's verified descriptive numbers.** These were checked in R2:
  - ONE: 51.5% at 10.50k tokens.
  - ASC-2 (adaptive self-consistency): 54.8% at 27.20k tokens.
  - PHP (Progressive-Hint Prompting) seed 5 against ONE: 59.4% versus 51.8%.
  - Finish reasons for 1,020 attempts: 783 submitted, 233 stopped without submitting, 4 hit the length limit.
  - Stored logprobs: none.

  These are the only measured context for an outsider, and they are omitted without a reason.

## 2. Conflicts resolved by argument, and a review finding left out

- **R2's directive objection.** R2 pointed out that "do not launch" conflicts with three directives:
  - 12-02: "a fifth unexecutable S1 is a failure."
  - 12-03 pilot tier: a short fixed design and one Codex pre-flight, then run; pilots never promote claims.
  - 12-03: queue up to six pilot-tier preregs, and prefer fresh, fully logged generation.

  R2 asked for an explicit tier. The synthesis never mentions the directives or the tier. It applies confirm-tier admission (full power calculation, a variance-transport analysis) and concludes in §6 that "presenting any of these as an accepted executable registration would conceal the unresolved review findings." That settles the launch-versus-defer dispute by argument.

  Rule 11 still requires an MDE (minimum detectable effect) before any run, so a pilot cannot skip that step. But the synthesis should present the pilot-tier option as a resolving action. One example: a pilot with the MDE gate computed at zero GPU from the stored seeds, inflated by a design effect stated in advance, as R2 proposed.
- **The power argument is both dropped and kept open.** The "Dropped" table removes "exchangeability establishes independent repetitions and transportable variance" and cites R2 in support. Yet the Conflicts table says "B and R2 regard stored fresh-seed discordance as sufficient." R2 called the null-exchangeability argument B's main unique value and asked only for weak-null inflation. Citing R2 in the drop row misattributes R2's position. The synthesis has to say which way it goes: dropped, or kept as an open conflict with a resolving action.
- **The reader replay's standing.** R2 judged A's reader replay fatal under the S1 rule that an experiment is worthless if every hypothesis predicts the same outcome. The synthesis softens that to "rejects it as a standalone discriminator" and still ranks the replay second. It should either justify the replay under rule 14 (evaluation first), stating that it discriminates none of C-0085/C-0088's hypotheses, or drop it per the S1 rule.

## 3. Machine-readable blocks and queue admission (item 5c)

- **The prereg block contradicts the body and fails admission.** §6 says "No runnable `prereg` block is emitted," but a `prereg` fence follows (added during format repair) and says "Not approved for execution." Per PROCESS.md, an approved synthesis locks each prereg and turns it into a queue ticket. This block would occupy the queue while being unrunnable. It has:
  - no `predictions` block with metric, direction and threshold;
  - no fixed panel (40 problems versus 170 problems is left undecided);
  - no known-answer test for the fresh arms;
  - no decision rule;
  - no Type field;
  - no MDE value;
  - no wall-clock cap.

  The synthesis must either emit a runnable prereg (for example, a pilot-tier MATCH-3 with a frozen panel, a gate and fixtures) or emit no prereg at all.
- **Other blocks.** The `refs-jsonl` block is valid, and all three entries match verified refs. No claims are added, so there is no claim-id sequencing to check. No status changes are made.

## 4. Readability (item 6)

- "MDE" is never spelled out (minimum detectable effect) in the synthesis body or the prereg.
- "ONE" is used in the prereg context without definition. Most other IDs (E-0049, E-0053, G-0006, C-0094, T03) are explained.
- The brief is in English, has no tags or A/B labels, and does not overstate. But it omits the fact that no experiment has been queued for several S1 rounds, which is the central process problem the PI flagged.

```verdict
approved: false
issues:
  - "Remove the non-runnable prereg block or replace it with a runnable one: as written it says 'Not approved for execution', contradicts §6 ('No runnable prereg block is emitted'), and lacks a predictions block (metric/direction/threshold), a fixed panel (40 vs 170 problems undecided), a known-answer test for the fresh arms, a decision rule, a Type field, an MDE value and a wall-clock cap; once approved and locked it would become a queue ticket that cannot run."
  - "Restore the competing-hypothesis prediction tables, which were dropped without a stated reason: B's sign-pattern table (Δ_{P−F}, Δ_{H−P}, per-stratum, termination channel, drift terms under EXEC/TERM/PRES/RESCUE/EVAL, with the κ_m ≤ κ_F bound removed per R1) and A's table (Δa = 0 under pure execution confounding; rescue-only and preservation-only patterns). S1 requires predicted outcomes under each hypothesis."
  - "Restore the fresh-panel known-answer and sanity checks dropped without reason: B's reproduction of the stored ONE accuracy (51.47%), token reconciliation against server usage on the first 60 attempts with a hard stop, the planted-Δσ/preservation/rescue fixtures and prompt-byte checks; A's planted zero/rescue-only/preservation-only/cancellation fixtures and injected failed-call tokens."
  - "Address R2's directive objection, which the synthesis omits: refusing to launch conflicts with the 12-02 'fifth unexecutable S1 is a failure' and the 12-03 pilot-tier / queue-up-to-six-pilots / prefer-fresh-generation directives. State the tier explicitly and turn the launch-versus-defer dispute into a resolving action (for example, a pilot-tier MATCH-3 gated on a zero-GPU MDE from the stored seeds, inflated by a design effect stated in advance) instead of settling it by argument in §6."
  - "Make the power-argument handling consistent and correctly attributed: the Dropped table removes the exchangeability/variance-transport argument citing R2, while the Conflicts table says R2 regards the stored-seed discordance as sufficient. R2 endorsed ρ = 0 and q = 2E[p(1−p)] as unique value and asked only for weak-null inflation and per-stratum MDEs."
  - "Report R2's code finding that tir_submit.py:180–184 retries a failed attempt once without charging the failed try's tokens; it is a concrete instance of the cost half of C-0048 (grading or cost-accounting errors inflating headroom) and bears on the utility accounting."
  - "State why the reader replay is kept despite R2's fatal finding that every C-0085/C-0088 hypothesis predicts the same value of B_reader (the S1 rule says such an experiment should be dropped): either justify it explicitly as a rule-14 evaluation prerequisite that discriminates no hypothesis, or drop it."
  - "Readability: spell out MDE (minimum detectable effect) at first use in the body and prereg, define ONE (keep the first attempt), and restore B's verified descriptive numbers (ONE 51.5% at 10.50k tokens, ASC-2 54.8% at 27.20k, PHP 59.4% vs ONE 51.8% on seed 5, 783/233/4 finish reasons, no stored logprobs) so an outsider has the measured context."
```