# Retro — iteration 5 (S1 → S3), covering iterations 2–5

## 1. What worked
- **Engine fixes F1–F5 closed real loopholes** before they did lasting damage: prereg-lock tampering, an audit of one experiment supporting unrelated claims, and one-directional title matching. F3 also caught two of our own wrong titles. Citations now verify 20/20, plus 3/3 in iteration 2, and `fabrication_on` is 0 in all 8 reviews. [OBS:process/CHANGELOG.md] [OBS:process/metrics.jsonl]
- **Reviews caught real design defects.** In iteration 2, E-0027 picked its comparator on the evaluation rows. In iteration 3, E-0028 was a locked draft that called itself non-executable, which led to F4. In iteration 4, C-0040 found that `maxHeartbeats 0` is set everywhere, which turned the proof track into a single-coordinate ladder. [OBS:recent/000{2,3,4}-S1/decision.yaml]
- **A short, fully specified design produced the only audited result.** E-0035 refuted C-0041 and supported C-0042 at 0 GPU-h. [OBS:knowledge/claims.jsonl C-0041/C-0042]
- **Iteration 5's second vote round converged on evidence, not on authority:** the PROV2 duplication argument changed Codex's vote from S1 to S3. [OBS:recent/0005-S1/decision.yaml]

## 2. Waste
- **Four S1 iterations (2–5) ran no measurement and locked nothing executable.** They cost $35.2 of Claude calls alone. Codex's cost is not recorded: `usd: null` on all 21 Codex calls. Iteration 4 cost $13.70, of which 138k output tokens went to two synthesis attempts, and it locked nothing. Synthesis plus check is about 40% of Claude's spend. [OBS:process/metrics.jsonl]
- **Bundling let a blocked design hold up a ready one.** E-0029 put Part I (computation) and Part II (the G1 ladder) in one prereg, so Part I's open defects blocked Part II. F5 fixed this afterwards.
- **A locked experiment is sitting unexecuted.** E-0036, the G1 ladder (0 GPU-h, CPU only), has been locked since 15:22. Yet `active_experiment` is null, the loop moved to S3, and C-0036/C-0037 are still `hypothesized`. [OBS:knowledge/prereg_locks.jsonl] [OBS:STATE.yaml]
- **Late deaths:**
  - C-0043 re-specified the pre-loop PROV2 rule, which already measured +0.88..+1.93 U on Euler, below the 2.0 U bar. It died at the iteration-5 vote. The S1 independent phase or the review should have caught it: C-0032 already pointed at that record.
  - C-0034/C-0035 were created in iteration 2, parked in iteration 4, and back in focus in iteration 5 with no new evidence.

## 3. Failure patterns
- **Self-preference is 8/8: every reviewer preferred its own candidate.** It is also asymmetric:
  - Codex flagged 4, 3, 4, 4 fatal flaws on Claude's candidate and 0, 0, 0, 1 on its own.
  - Claude preferred its own candidate in iterations 2–4 while flagging more fatal flaws on it than on Codex's. So "preferred" is not tracking validity.
  - `signals.json` does not report self-preference, although PROCESS §7 lists it as tracked.
- **The faithfulness checker acts as a third design review with a veto on locking.** Four of four syntheses were rejected twice (`approved: false` in iterations 2–5). The iteration-5 reasons were about the design itself: fixture order and the results root. After F4, this means the loop structurally cannot reach S7.
- **Preregs keep growing.** They ran 152, 238, 329 and 233 lines against a 37-line template. The cause is `synthesize.md`: it requires every surviving item from A, B, R1 and R2 to be preserved, so each prereg becomes the union of all the safeguards.
- **Executor-bias loophole.** The "Operator decision (Claude as the PI's delegate)" entries in `directives.md` were written by Claude, the executor. They prescribed the designs of E-0030–E-0036, which were locked within 8 minutes with no blind review recorded in `metrics.jsonl`. This weakens PROCESS §1.5 (separation of powers).
- **The progress metric is inflated.** `progress_history` reads [7, 1, 6, 2], so the stagnation trigger never fired across 4 iterations without a measurement. Iteration 3 counted 1 for locking the non-executable E-0028.
- **STATE drifted.** In iteration 5, `STATE.stage` (S1) disagreed with the operator history entry (S1→S3). Both models flagged it.
- **Generic prompt.** `S1_diagnose.md:9` suggests "gradient statistics, loss landscape", which is irrelevant to inference-time work on stored rows.

## 4. Directive conflicts
- **"Every cycle starts with S2" (12-01).** S2 has not run since iteration 1. The new audited result, E-0035, led directly to S3.
- **"Designs must be minimal" (12-02) versus rule 11 (computed MDE).** The MDE needs s_D, which can only come from the rows. Iteration 5 solved this by adding a calibration/evaluation split, which made the design larger.
- **"Run every step on all computation sets" (11-19/22).** E-0035 covers Euler, OR and MathConstruct. AIME appears in no design, and OEIS appears only "where seeds allow". Unknown whether stored multi-seed AIME rows exist; the cheapest check is to list them on gpu-server.
- **"Lock two minimal preregs in S1" (12-02).** The loop could not do this. It was met only by bypassing the loop.

## 5. Proposed changes

| # | Type | Change | Evidence | Risk | Metric that shows it worked |
|---|---|---|---|---|---|
| P1 | gate/rule | The faithfulness verdict stops deciding the lock. A separate fixed 10-item pre-flight checklist decides it (manifest exists, code path, frozen comparators, estimator, known-answer test, MDE or how it will be computed, decision rule, budget, data path readable, executor). The lock is refused only for failed checklist items or for unfaithfulness. | 4/4 double rejections; 0 in-loop locks after F4 | Weaker designs lock (the S7 audit and F1 remain) | Lock rate per S1/S6 iteration ≥ 0.5 |
| P2 | prompt-wording | Add to `synthesize.md` (S1/S6): "Prereg ≤ 80 lines, one primary endpoint per family; each prereg block independently executable; everything else is listed by name under *Deferred* with no design text." | 152–329-line preregs; directive 12-02 | Detail gets lost (the deferred list keeps it) | Median prereg lines; rounds until lock |
| P3 | prompt-wording | Add to `S1`, `S3`, `S4`: "For each proposal, quote the closest prior measurement from `docs/prereg/PREREG_DIFF.md`, `claims.jsonl` and the graveyard, with its numbers, and state what is new." | C-0043 duplicated PROV2 and died at the vote | Longer outputs | Duplicates caught at review rather than at the vote |
| P4 | prompt-wording | `S1_diagnose.md:9`: replace the ML-training list with tokens, finish/truncation, provenance, logprobs, Lean error kinds and grader disagreements. | Generic list | None | — |
| P5 | gate/rule | Operator directives that specify a design are marked as authored by Claude and need a Codex pre-flight verdict before locking. | E-0030–E-0036 locked without review | Slower | Share of locks that bypassed review, which should be 0 |
| P6 | gate/rule | Queued locked experiments become active automatically when the current one finishes. `decide.md` lists them, and S7 is valid for them. | E-0036 is idle while the loop moved to S3 | None | Number of locked but unexecuted experiments |
| P7 | gate/rule | Signals: progress counts only status moves to supported/refuted/observed and passed audits. Also add a self-preference rate, Codex token cost, and audits run outside the loop. | [7,1,6,2] with no measurement; Codex `usd` null; E-0035 missing from `metrics.jsonl` | None | Stagnation fires after 2 iterations without a measurement |
| P8 | gate/rule | An S2 pass is required after any newly audited result, before S3. | Directive 12-01 versus iteration 5 going straight to S3 | One extra iteration | Directive satisfied |

## 6. Roadmap check
- **R1 — not triggered.** CHANGELOG has 0 entries that applied a retro proposal; this is the first retro.
- **R2 — not triggered.** `signals.prompt_versions` = 1 < 2.
- **R3 — not triggered.** `signals.round2_rate` = 0.167 < 0.3, and no S5 has run, so there are no S5 kills of top-ranked candidates. Repeated failure to lock is not the trigger's condition.
- **R4 — not triggered.** `signals.metrics_lines` = 55 < 2000 and `signals.iterations` = 5 < 40.

```roadmap
triggered: []
```