I checked the synthesis of thread T06 against both candidates, both reviews and the ledger, which is the file of project claims. It is mostly faithful. The review corrections are kept, the cited papers are already verified in the ledger, and the C-0054 numbers trace to the previous synthesis. I reject it anyway, for one validity problem. Its only preregistration is marked "BLOCKED, not a runnable queue ticket", with every power field null and wall-clock unspecified. That breaks queue admission (item 5c) and the operator rule that an S1 must produce an executable design. Smaller faithfulness and readability gaps are listed below.

## 1. Dropped items
- **A's parking-lot item is gone without a stated reason.** A suggested using a second computation population (OR or Euler) as the unseen-family side for C-0103, the hypothesis that efficiency training hurts unseen families. This bears directly on C-0103's power, which the synthesis itself calls unresolved.
- **Two points from the review of B were only partly carried into the power section.** The review said two things:
  - W can be estimated only from problems with mixed outcomes. W is the within-state covariance between correctness and shortness, where the states are termination, submission and failure.
  - Truncated attempts almost always score zero, so W comes mostly from finished attempts.
  
  Together these mean the effective number of problems is below 64. The synthesis says only that the 64-problem screen "may resolve only larger residual effects". It does not state the effective-n reduction, which is the core of its own power gate.
- **The capability-floor check has no row in the prereg's decision table.** The review of B asked for it: low accuracy, or too few problems with mixed outcomes. It appears as a hypothesis ("reward information insufficient") and as secondary metrics, but no outcome maps it to a next action.

## 2. Distortion or misattribution
- The "Both candidates require" list includes "independent confirmation families that are not inspected". Only B proposed untouched confirmation families; A did not. This is minor, but it is labelled as agreement.
- No evidence tier was strengthened. Speculation is not presented as fact, and pilot outcomes are correctly kept from promoting claims.

## 3. Conflicts
These are handled properly. Each conflict (model scope, screen size, primary endpoint, training controls, follow-up order) is turned into a resolving action with a cost, not settled by argument. Dropping A's claim that MathConstruct cannot support a 1-point non-inferiority test is justified by the review's fatal-flaw finding.

## 4. Review fatal flaws
All three fatal flaws flagged in the review of A are reflected in the "Dropped" table and in the corrected forced-finalization contrast:
- the population-wide claim that 1-point non-inferiority cannot be tested;
- the undefined within-modal-class statistic;
- the forced-finalization probe treated as proof of redundant reasoning.

No fabrication was alleged by either review, and none is ignored.

## 5. Machine-readable blocks and queue admission (5, 5c)
- The `claims-jsonl` block holds updates only, with no new IDs and no status promotion. It is valid.
- All four `refs-jsonl` entries (arXiv:2503.20783, 2504.16084, 2504.21370, 2503.04697) already appear in `knowledge/literature/refs.jsonl` with `verified: true`, and the titles match.
- **The prereg fails admission.** Its predictions block has `meaningful_effect_W`, `equivalence_margin_W`, `measured_s_D`, `admitted_problem_count` and `computed_MDE` all null, and "Max wall-clock: Unspecified". The synthesis itself says it is not runnable. Applied as written, it either sits in the queue as a ticket nobody can run, or produces no ticket at all. Both conflict with the directives:
  - 12-02: "a prereg that cannot be executed as written is a fatal flaw"; "a fifth unexecutable S1 is a failure".
  - 12-03: S1 syntheses should queue pilot-tier preregs that are short, executable, against measured baselines, and report accuracy against tokens.
- **The candidates supplied enough to fill it.** B gives a 64-problem × 8-rollout Qwen3-4B screen with a hard 4 GPU-hour ceiling and a 10-row dry run. The previous synthesis gives a planning MDE of about 0.010 on the rank-score scale. A gives a 16k-token cap and a 15 / 15 / 10 audit sample (15 accepted, 15 rejected, 10 unparsed outputs). The synthesis should either:
  - write a pilot-tier prereg with these values, stated as planning values to be recomputed after the dry run, and a stop rule if the recomputed MDE exceeds the registered effect; or
  - drop the prereg block entirely and say plainly that nothing is queued.

## 6. Readability and the brief
The body is readable to an outsider. IDs are explained at first use and the symbols are defined. The brief is in English, contains no tags or A/B labels, and explains its IDs. However, it never tells the PI that **no experiment was queued** and that the screen's prereg is blocked. "We retained a fresh reward screen" can easily be read as "queued". Part B still has no fresh measurement of its own, and the brief should say so.

## 7. Research overview
No `research-md` block is present, and the synthesis says the overview is not replaced. That is acceptable at S1.

```verdict
approved: false
issues:
  - "The only preregistration is explicitly non-runnable: meaningful_effect_W, equivalence_margin_W, measured_s_D, admitted_problem_count and computed_MDE are null and max wall-clock is unspecified, which fails queue admission and contradicts the directives that an S1 prereg must be executable as written. Either fill a pilot-tier prereg from what the candidates supplied (Qwen3-4B, 64 problems x 8 rollouts, 16k-token cap, hard 4 GPU-hour ceiling, 10-row dry run first, planning MDE about 0.010 on the rank-score scale from the previous synthesis, with an explicit stop rule if the dry-run-recomputed MDE exceeds the registered effect) or remove the prereg block and state that nothing is queued."
  - "The brief does not tell the PI that no experiment was queued and that the reward-screen prereg is blocked; add one plain sentence saying so, and that Part B still has no fresh measurement of its own."
  - "Candidate A's parking-lot suggestion, a second computation population (OR or Euler) as the unseen-family side for C-0103 (efficiency training hurts accuracy on unseen families), was dropped without a stated reason; retain it in the shortlist or parking lot, or give the reason."
  - "The review of B's power points (W is estimable only from problems with mixed outcomes, and truncated attempts are almost always incorrect, so W comes mostly from finished attempts and the effective problem count is below 64) should be stated in the prereg power and admission section."
  - "Add a decision-table row for the capability-floor outcome (low fresh accuracy or few problems with mixed outcomes, mapped to an S2 model-choice decision) that the review of B asked for."
  - "The 'Both candidates require' list attributes untouched confirmation families to both candidates; only candidate B proposed them; correct the attribution."
```

## Independent vote

The approved substance points to one cheap, high-value experiment: a dry run plus a 64 × 8 Qwen3-4B reward and capability screen at no more than 4 GPU-hours. It is gated on nothing except the instrumentation itself. The queue has room 20, T06 has nothing pending, and the directives demand executable pilot preregs and fresh logged generation. Another S2 round would only redo bookkeeping that a synthesis can record directly by restating C-0101's scope as Qwen3-4B. I therefore vote to redo S1 and lock a runnable pilot, not to move to S2. S8 is invalid because this thread has nothing in the inbox or the queue.

```vote
next: S1
focus: [C-0101, C-0103]
reason: "Lock a runnable pilot for the fresh Qwen3-4B reward and capability screen (10-row dry run, then 64 problems x 8 rollouts, at most 4 GPU-hours) for C-0101 (can label-free RL cut tokens at stable accuracy on MathConstruct), recording that 4B results are a separately scoped counterpart of the Qwen3-8B wording of C-0101 and C-0103 (efficiency training hurts unseen families); this iteration queued nothing executable."
est_cost_gpu_h: 4
unresolved_fatal:
  - "The reward-screen preregistration is not executable as written: its effect threshold, measured variance, admitted problem count, minimum detectable effect and wall-clock limit are unspecified."
  - "The Qwen3-4B training target does not match the Qwen3-8B wording of C-0101 and C-0103, and must be recorded as a separate scope before fresh results are attached."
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