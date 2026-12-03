# Retro, iteration 15 (thread T01, Part B RL training; the process is reviewed project-wide)

**Summary.** The loop has used 75 USD and about 77.6M input tokens over 15 counted iterations, but it has used 0.0 of its 300 GPU-hours. Since the E-0045 and E-0047 method results, no experiment has produced an analysable real-data number. The main waste is repeated diagnose (S1) rounds whose preregistrations were too large to run, or that stopped at calibration. The main failure pattern is self-preference in blind reviews (25 of 26 reviews). I am fairly confident about these diagnoses, because they come from the metrics and decision files. My proposed fixes are untested.

## 1. What worked
- **E-0035** (priced hindsight headroom of 2.9–14.3 utility units) was settled by locking two minimal 0-GPU preregistrations after a directive. That shows a hard "lock something minimal" rule produces measurements [OBS:process/directives.md].
- **E-0045 and E-0047** gave clear method verdicts against measured baselines on the accuracy–tokens trade-off: the self-built checker is dominated by PHP, and GATE-NC improves MathConstruct but collapses to ONE (a single attempt) on Euler [OBS:process/directives.md].
- **E-0048's known-answer calibration did its job (iteration 14).** It found that the rescue-rate interval was undefined in about 42% of synthetic panels at a 5% failure rate. That stopped a misleading real-data read before any labels were opened [OBS:recent/0014-S7/decision.yaml].
- **Iteration 15 (T01, the Part B thread)** put a 0-GPU stored-row census ahead of any training spend and parked C-0074. That is the right order [OBS:recent/0015-T01-S3/decision.yaml].

## 2. Waste
- **Iterations 12, 13, 14 and 16** went S3→S1→S7→S1→S1 on the Euler failure diagnostic without one real-data number [OBS:recent/*/decision.yaml]. `progress_history` has been at 0–1 for 6 of the last 7 entries [OBS:STATE.yaml].
- **The rare-failure power problem should have died at S1 (iteration 13), not at S7 (iteration 14).** It needed only a count of failed first attempts, which reads no labels and costs almost nothing. Iteration 16 now proposes exactly that count as a first step [INFER].
- **GPU budget is still 0.0 of 300 GPU-hours, two days after all gpu-server GPUs were made available.** Part B has no locked experiment, and iteration 13 had to escalate that no Part B line existed [OBS:recent/0013-S1/decision.yaml].

## 3. Failure patterns
- **Self-preference.** In 25 of 26 logged blind reviews, the reviewer preferred its own answer. In iterations 15 and 16, Codex marked 3 fatal flaws on Claude's answer and 0 on its own [OBS:process/metrics.jsonl]. The blind reviews are therefore close to uninformative for choosing between answers.
- **Guard loophole.** In iteration 16, the synthesis was rejected twice by the checker and was applied anyway. The only consequence was a non-blocking escalation [OBS:STATE.yaml pending_human].
- **Fabrication flags.** One flag was raised on Claude across 26 reviews. The citation check in iteration 15 verified 1 of 1 citations. This is not a current problem [OBS:process/metrics.jsonl].
- **Graveyard.** I saw no evidence that the graveyard was ignored. I did not audit all 12 entries.

## 4. Directive conflicts
- **12-03, "each part must always have an active line":** a thread can sit in S1 indefinitely without measuring, so "active" is satisfied in name only.
- **12-02, "a fifth unexecutable S1 is a failure":** this has no enforcement. Iteration 16 was in effect another unexecutable S1, and it was applied.

## 5. Proposed changes
**P1 (`gate/budget/rule`): count before you power.**
- *Problem:* E-0048 died at S7 on a failure rate that could have been counted without labels.
- *Change:* add to `S1_diagnose.md` and `S6_prereg.md`: "Every prereg on stored rows first reports the label-free sizes of its strata (n per group). If the smallest stratum gives MDE > the plausible effect, the prereg is not lockable."
- *Risk:* a little extra work per prereg.
- *Metric:* zero experiments declared infeasible at S7 because of stratum size.

**P2 (`gate/budget/rule`): S1 streak cap.**
- *Problem:* thread main had 3 S1 or S7 iterations in a row with no real-data number.
- *Change:* add to `decide.md`: "After 2 consecutive S1 decisions in a thread without a locked, executed experiment, the next vote must either lock the smallest executable prereg already drafted or kill the direction. A further S1 vote is invalid."
- *Risk:* forces some weak experiments to run.
- *Metric:* the median number of iterations between real-data measurements drops below 2.

**P3 (`gate/budget/rule`): rejected synthesis blocks.**
- *Problem:* iteration 16 applied a synthesis that the checker had rejected twice.
- *Change:* make "synthesis rejected twice" a BLOCKING escalation, or automatically fall back to the narrowest prereg that passed the check.
- *Risk:* the loop stalls until the human answers.
- *Metric:* no synthesis rejected twice is ever applied.

**P4 (`prompt-wording`): reviews must find their own author's flaws.**
- *Problem:* self-preference in 25 of 26 reviews.
- *Change:* add to `review.md`: "Before stating a preference, list the strongest fatal-flaw candidate in EACH answer, with equal effort. If you find none in one answer, say why."
- *Risk:* reviewers produce manufactured symmetry.
- *Metric:* the self-preference rate over the next 10 reviews falls below 0.7.

**P5 (`prompt-wording`): Part B must spend.**
- *Change:* add to the T01 S1 prompt context: "The first locked Part B experiment is a measured baseline (gold-answer RLVR or TTRL-style majority vote) on a small model. Run seeds as independent training runs, and include the C-0078 between-run variance pilot."
- *Why:* this is the cheapest way to obtain the run-to-run variance that iteration 15 named as the blocker.
- *Metric:* GPU-hours used is greater than 0 within 3 iterations.

## 6. Roadmap check
- **R1** (retro proposals applied as reviewed prompt patches): not met. CHANGELOG has no entry that applied a retro proposal unchanged.
- **R2** (prompt regression check by replay): `prompt_versions` = 4 ≥ 2, and `fabrication_flags_per_review` rose from 0.0 under the earlier prompt versions to 0.25 under the current one. This meets the trigger as written. Caveat: the rise rests on only 3 decisions and a single flag.
- **R3** (pairwise tournament for ranking candidates): not met. `round2_rate` = 0.1 < 0.3.
- **R4** (metric charts in the report): not met. `metrics_lines` = 200 and `iterations` = 15.

```roadmap
triggered:
  - id: R2
    evidence: "signals.prompt_versions = 4 >= 2 and current_prompt_version.fabrication_flags_per_review = 0.25 > previous_prompt_versions.fabrication_flags_per_review = 0.0"
```