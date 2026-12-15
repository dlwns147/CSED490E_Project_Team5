# Retro, iteration 117 (main thread, written independently)

**Summary.** The process is now good at keeping bad designs from running. It is bad at turning money into results. Over 117 iterations it has spent about $263 and 382M tokens but only 5.5 of the 300 GPU-hours. Only 2 of 9 engine verdicts were decisive: E-0113 was killed and E-0115 was put on hold. In the last batch, 3 of the executed tickets were non-experiments that the design stage had written as preregistrations. I am fairly confident in the waste diagnosis because it comes straight from `metrics.jsonl` and `signals.json`. I am less sure the fixes below will work. One roadmap item, R4 (metric charts in the report), meets its trigger.

## 1. What worked
- **Executed pilots that gave a decision.** E-0113 got a KILL verdict and E-0115 got a HOLD, both with a passed audit and 2–3 measured jobs each (iterations 123 and 125). These are the only outcomes the engine could act on.
- **Early experiments ruled things out.** E-0045 showed that the self-built checker is dominated by PHP (accuracy −10.6 points at equal tokens), and E-0047 limited GATE-NC to MathConstruct. Both stopped whole lines of work early.
- **Honest closures.** E-0102, E-0106 and E-0042 were recorded as infeasible, imprecise or non-passing instead of being forced into a claim. This follows rule 15 (keep infeasible, falsified and imprecise apart).

## 2. Waste
- **The bottleneck is agent spend, not GPUs.** GPU use is 5.5/300 h. Agent time is 167,564 s and $263. Self-reported GPU use per exec row is 0.0 h in 19 of 21 rows. The user has raised this repeatedly ("why don't we use many GPUs", 12-03).
- **Long S1/S3 loops with no execution.** Decisions in iterations 2–52 cycle S1→S1 or S3→S1 roughly 30 times. That is about 8 S1 rounds before the first exec (E-0048 at iteration 14), and design rejections at T05 (iteration 77), T07 (76) and T08 (80–83). The operator had to override this by hand twice (the pilot-tier directive and the "bookkeeping objections are minor" directive). The P/D gate should have caught the problem by forcing a run.
- **Non-experiments queued as experiments.** E-0116, E-0118 and E-0119 were "no_experiment" or "NOT ADMITTED" dispositions. They were queued, sent to the executor and answered as infeasible (metrics lines 1075–1086). Each one cost an executor call and still counts as a failed audit.
- **Verdict "none" in 7 of 9 verdict rows.** Experiments run without machine-readable win/kill prediction rows cannot be decided by the engine. That was true of E-0107 through E-0111, which predate the hand-merge of bccc22a.

## 3. Failure patterns
- **Mostly rubber-stamp agreement.** `disagree_rate` is 0.10 and `round2_rate` is 0.0, and almost every decision is "agreement". Under `solo_with_gates`, the T10 S2 synthesis (iteration 137) was "approved: false", yet it proceeded by the owner rule. Agreement this high, combined with this many stalled designs, suggests reviews flag bookkeeping and miss decisiveness.
- **Fabrication.** The fabrication flag rate was 0.056 per review under earlier prompt versions and there is no data yet for the current version. This is low but not zero.
- **Self-reported GPU hours.** Rows with `gpu_h_source: self_reported` show 0.0 even for E-0102 at 5.02 h. The budget signal is therefore unreliable.

## 4. Directive conflicts
- The user wants every active thread to keep a pilot queued or running while GPUs are free (12-03). This conflicts with `experiments.max_queued` backpressure (bb376c1) when the queue is full of zero-GPU dispositions: the backpressure pauses P/D exactly when real pilots are needed.
- The user wants several hypotheses per S2/S3, but upstream allows at most 3 untested hypotheses per thread. The two are compatible only if the engine spawns threads, which it currently does through `main` only.

## 5. Proposed changes
1. **Reject disposition preregistrations before they are queued** (`gate/budget/rule`).
   - Problem: E-0116, E-0118 and E-0119 were queued and executed although they were not experiments.
   - Change: in `rloop/prompts/` P/D, a "no experiment" decision is written as `disposition:` in the decision block and never as a prereg. The engine skips enqueueing any prereg that lacks a `One-item command` field and win/kill prediction rows.
   - Risk: a valid CPU-only analysis is dropped, so the check should allow an explicit `cpu_only: true`.
   - Metric: infeasible exec outcomes caused by non-experiments fall to 0.
2. **Require win/kill prediction rows for admission** (`prompt-wording`).
   - Problem: 7 of 9 verdicts were "none".
   - Change: the P prompt states that a prereg without win/kill rows is not admissible.
   - Risk: low.
   - Metric: the share of "none" verdicts falls below 20%.
3. **Measure GPU-hours instead of self-reporting them** (`gate/budget/rule`).
   - Problem: self-reported rows show 0.0 h even when GPUs were used.
   - Change: compute GPU-h from Slurm accounting (`sacct`) or the `jobs.jsonl` seconds and ignore self-reported values.
   - Risk: Slurm jobs from other sessions could be counted; mitigate this by filtering on the `nlp_` job-name prefix.
   - Metric: the gap between `gpu_h_used` and the sum of job seconds converted to hours.
4. **Force a run after two design rounds** (`gate/budget/rule`).
   - Problem: the S1/S3 loop described in section 2.
   - Change: after 2 consecutive S1/P rounds without an exec in a thread, the next P must queue its smallest runnable pilot (CHARTER 3c pilot tier, at most 2 GPU-h).
   - Risk: weaker pilots get run.
   - Metric: median number of iterations from a thread's start to its first exec.

## 6. Roadmap check
- **R1 (auto-apply reviewed retro prompt patches): not triggered.** I found no CHANGELOG entries that applied a retro proposal unchanged; all entries are operator or upstream adoptions.
- **R2 (prompt regression check by replay): not triggered.** `prompt_versions` is 18, which meets the first condition, but for the current prompt version `late_kill_rate` and `fabrication_flags_per_review` are both null, so there is no evidence that it is worse.
- **R3 (pairwise tournament ranking): not triggered.** `round2_rate` is 0.0, below the 0.3 threshold, and I found no evidence that top-ranked candidates were repeatedly killed at S5.
- **R4 (aggregate metric charts in the report): triggered.** `signals.iterations` is 117, which meets the threshold of 40. `metrics_lines` is 1086, below 2000, but either condition is enough.

```roadmap
triggered:
  - id: R4
    evidence: "signals.iterations = 117 >= 40"
```