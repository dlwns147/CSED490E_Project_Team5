# Retro, iteration 60: what the process got right and wrong over 60 iterations

**Summary.** I went through 60 iterations of metrics, decisions, the STATE history and the changelog. The integrity machinery works: engine fixes F1–F7 and citation verification have kept fabricated citations and silent prereg edits out of the ledger. The loop itself has not produced a single audited result. Every informative experiment came from an operator intervention, and every experiment the loop designed on its own died at audit or never ran. I am fairly confident in that diagnosis because it rests on counts. I am less sure why the reviewers are so asymmetric (see failure pattern 2).

## 1. What worked
- **Engine integrity fixes.** F1 (prereg hash kept in the append-only `knowledge/prereg_locks.jsonl`) caught the operator's own overwrite of E-0050. F3 (two-way title matching) exposed two wrong titles of our own. F7 found why E-0102 (fresh Qwen3-4B reward screen) never executed: the bridge was crashing on flags the router inserted. [OBS:process/CHANGELOG.md]
- **Citations.** Every check passed, 31 of 31 across 9 iterations. Claude's reviews raised 7 fabrication flags (iterations 15, 32, 33, 41, 53), all before synthesis. In iteration 60, the review caught a misreading of arXiv:2512.16912 and the synthesis withdrew it. [OBS:process/metrics.jsonl; prev/synthesis.md]
- **Operator-forced minimal preregs.** Only these produced information:
  - E-0035: hindsight headroom of 2.9–14.3 utility units (U = 100·accuracy − 0.5·thousand tokens) over fixed baselines; refuted C-0041. Iteration 5.
  - E-0040: within-pair signal accuracy, e.g. "shorter attempt is right" 0.66 on MathConstruct. Iteration 7.
  - E-0045 and E-0047: operator-run method PoCs.
  [OBS:STATE.yaml history]
- **Cross-review only.** Since iteration 47, each model reviews only the other's answer. Before that, the "preferred answer" signal carried almost no information (failure pattern 1).

## 2. Waste
- **Design loops.** 13 iterations went from S1 back to S1 (iterations 2–4, 9, 10, 16, 18, 22, 26, 35–37, 39) and 10 went from S3 back to S1 without locking anything runnable. [OBS:process/metrics.jsonl decisions]
- **Stored-row diagnostics that died late.** E-0049, E-0050, E-0051 and E-0052 died at audit with "required metadata absent". That absence was knowable when they were designed, so the design-admission gate (D/S1) should have caught it; checking whether 10 rows contain the needed fields would have taken minutes. [OBS:STATE.yaml queue notes]
- **Totals.** $172.8 of Claude spend and 222.7M input tokens (a 67:1 input-to-output ratio). The PI-facing progress counter shows five consecutive zero-progress iterations. [OBS:process/signals.json; STATE.yaml]

## 3. Failure patterns
1. **Self-preference.** When each reviewer saw both answers (iterations 2–45), Codex preferred its own 33 of 33 times and Claude its own 29 of 33. [OBS:process/metrics.jsonl]
2. **Asymmetric fatal flags.**
   - Codex flagged Claude's answers with a mean of 2.87 fatal flaws per review (39 reviews, never zero).
   - Claude flagged Codex's answers with a mean of 0.36 (zero in 28 of 39).
   - We don't know yet whether Claude's drafts are worse or one reviewer is miscalibrated. Cheapest check: the PI adjudicates 10 randomly sampled fatal flags from each side, with the reviewer's identity hidden.
   - Either way, a near-constant ~3 suggests the flags come out at a quota rather than in proportion to the problems. [INFER]
3. **Agreement is cheap.** 36 of 39 decisions agreed in round 1. The 13 unanimous "go back to S1" votes show agreement without progress.
4. **Gate loophole (needs a check).** Iteration 60's synthesis was `approved: false` with `endorsed: []`, yet it added C-0122 and C-0123 and spawned thread T08. F4 blocks preregs from rejected syntheses, but not claims or new threads. [OBS:recent/0060-S2/decision.yaml]
5. **Bundle defect.** The owner of the iteration-60 S2 never received `your_own_scan.md`, the reviewer's independent first scan. It adopted a candidate problem based only on the reviewer's description of it. [OBS:prev/synthesis.md]
6. **Budget signals are blind.**
   - `gpu_h_used` reads 0.0 even though fresh gpu-server runs happened (E-0100/E-0101 gpt-oss-120b seeds, the P02 gpt-oss-20b pilots).
   - Codex cost is logged as `usd: null`.
   - So information gain per unit cost cannot be computed for half the system. [OBS:process/signals.json]
7. **Stale state.** `active_experiment` still points to E-0049 (infeasible) even though the directives forbid further stored-row diagnostics.

## 4. Directive conflicts
- **Pilot tier vs. power rule.** The pilot tier ("short design, one pre-flight, then RUN"; up to 6 pilots per synthesis) conflicts with rule 11 ("if the minimum detectable effect, MDE, exceeds the plausible effect, do not run"). Iteration 51 carried exactly this as an unresolved fatal flaw, which stalled the pilot. The process cannot currently satisfy both.
- **Dual S2 scan.** The directive that every cycle start with an S2 where Claude searches and Codex maps gaps independently is only met on the first scan in `solo_with_gates` mode. Later S2 passes are solo.

## 5. Proposed changes
| # | Problem (evidence) | Change | Risk | Metric that would show it worked | Kind |
|---|---|---|---|---|---|
| P1 | Pilots stalled by the MDE gate (iteration 51) | Rule 11 blocks CONFIRM-tier runs only. Pilots must state their MDE and are labelled "imprecise" if their interval is too wide, but they are not blocked. | Underpowered pilots get read as evidence; mitigated because pilots never promote claims. | Preregs executed within 3 iterations of being locked. | gate/budget/rule |
| P2 | E-0049 to E-0052 died at audit for absent fields | Admission at D requires a list of the fields the prereg reads, plus a 10-row presence check that Claude runs. A missing field means "infeasible at D". | Small extra cost at D. | Zero audit failures citing absent metadata. | gate/budget/rule |
| P3 | 23 design loops; results only via operator | After 3 consecutive design iterations (S1/D) in a thread without a runnable lock, the engine requires the operator-style minimal template: 2 arms, a fixed row manifest, a known-answer test. | Designs get oversimplified. | Iterations per executed experiment. | gate/budget/rule |
| P4 | Fatal flags at a constant ~3 vs. ~0.4 | In `review.md`, a flaw counts as fatal only if it blocks execution or invalidates the inference, and each one must give a concrete failure scenario and the minimal fix. | Real flaws get downgraded. | Fatal-flag means converge across reviewers; PI adjudication agrees in ≥ 70% of sampled flags. | prompt-wording |
| P5 | Unapproved synthesis still adds claims and threads | Extend F4 to block claims and thread spawns from unapproved syntheses (questions excepted, logged). | Slows the scout. | Ledger adds per unapproved synthesis = 0. | gate/budget/rule |
| P6 | Missing scan file; blind budgets; stale state | Put `your_own_scan.md` in the owner's bundle. Feed gpu-server and Slurm job rows into `gpu_h_used`. Log Codex token cost. Clear `active_experiment` when an experiment fails. | None significant. | `gpu_h_used` > 0 after the next fresh run; Codex `usd` non-null. | gate/budget/rule (engine) |

## 6. Roadmap check
- **R1 (auto-applied retro patches):** not triggered. No changelog entry applies a retro proposal unchanged.
- **R2 (prompt regression replay):** not triggered. `prompt_versions` is 9, but the current version has 1 decision and null `late_kill_rate` and `fabrication_flags_per_review`, so "worse after the change" cannot be shown.
- **R3 (pairwise tournament):** not triggered. `round2_rate` is 0.0, below 0.3, and no S5 stage has run, so no top-ranked candidates were killed there.
- **R4 (metric charts in the report):** triggered. `iterations` is 60, at least 40 (`metrics_lines` is 657, below 2000, but the trigger is either/or).

```roadmap
triggered:
  - id: R4
    evidence: "signals.iterations = 60 >= 40 (metrics_lines = 657 < 2000; trigger is OR)"
```