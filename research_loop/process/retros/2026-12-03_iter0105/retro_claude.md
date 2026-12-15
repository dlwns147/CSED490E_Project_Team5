# Retro — iteration 105

**Summary.** I read the decisions and syntheses for iterations 101–111, the metrics file, the signals, the changelog and the directives. Over 105 iterations the loop spent **$247 of model calls and 343M input tokens, but only 5.5 of its 300 GPU-hours (1.8%)**. Three claims are supported, 12 sit in the graveyard and 10 are parked. Most of the spend went to text phases rather than measurement, and that is the main finding of this retro. I am confident in the spend imbalance because it comes straight from signals.json. My diagnosis of its causes is less certain, because it rests on reading five recent iterations.

## 1. What worked
- **Iteration 105 (thread T08, Qwen3-4B reward-reader pilots E-0104/E-0105).** The pilot gave a clean, exact null. Taking the answer type from the public problem text instead of the hidden reference changed no reward value, because 393 of 512 attempts were cut off at the token cap. The synthesis parked the hypotheses instead of killing them from a pilot, which follows the pilot rule. It also caught its own claim-id collision: C-0178/C-0179/C-0182 were already used by T06.
- **Iteration 111 (T07, E-0108, restarting proof attempts at a token cutoff).** The run stopped on the CPU at a failed known-answer test, before any GPU time was spent. It was correctly recorded as *infeasible*, not *falsified*, which keeps the three outcome kinds apart (rule 15).
- **Engine-side fixes F7–F12.** These removed real blockers: router flags crashing the executor, 712 MB bundles, and engine runs that did only one idea iteration (`--max-iters 1`).

## 2. Waste
- **Text far outweighs measurement.** By phase, the metrics file has 125 synthesize, 122 independent, 114 review and 96 check rows, against only 45 exec and 22 audit rows. GPU use is 5.5 h, while the PI said repeatedly on 12-03 that "GPU use is the bottleneck".
- **Ideas that should have died at the design stage.** E-0108's discontinuation rule "cannot fire at 40 problems with the expected noise". That is a power failure. The P/D gate should have caught it with the MDE rule (rule 11), but it reached the executor instead. E-0102 likewise failed its checker-fixture gate only after generation had been interrupted.
- **Exec crashes.** There were 7 exec failures (E-0102 twice, E-0103, E-0104 with an `IndentationError`, E-0106, E-0107, E-0108). At least the IndentationError is a syntax error that a `python -m py_compile` precheck would have caught for free.

## 3. Failure patterns
- **Ledger id allocation is unreliable.** The `next_free_claim_id` given in Run info (C-0182) was already taken (evidence: iteration 105 synthesis). This is an engine bug, not model behaviour, and it can silently merge claims from different threads.
- **Truncated thread titles.** Run info shows T09 as "Part A (computation, standard no-check, gpt-oss-120b; Euler," and T10 similarly cut off. Other threads therefore cannot tell what T09/T10 own, which breaks the "do not redo another thread's scope" rule.
- **25 format repairs** over about 950 metric lines. Each one is an extra model call.
- **Fabricated citations:** the earlier prompt versions logged 0.056 flags per review, and the current version has no data yet. I see no new evidence either way.
- **The review-passed flag is false** at iteration 105, yet the decision went through on the owner rule in a solo round. This is solo-with-gates working as designed, but agreement here amounts to one model's vote.

## 4. Directive conflicts
- The directive "each active thread keeps at least one pilot queued or running" conflicts with `experiments.max_queued` backpressure (bb376c1). When the queue is full, P/D pause, so idle threads cannot comply.
- The directive asks for FLOPs-proportional cost (active parameters × tokens). Rule 10 defines U only on tokens, and no prompt requires the active-parameter column, so the process cannot enforce the directive.

## 5. Proposed changes

| # | Type | Problem (evidence) | Exact change | Risk | Success metric |
|---|---|---|---|---|---|
| P1 | gate/budget/rule | Underpowered designs reach exec (E-0108). | In `gate_review.md`, make a computed MDE ≤ the predicted effect for every kill/discontinue row a **blocking** check, even for pilots. | Slightly more design rejections. | Count of exec outcomes marked "infeasible: power" drops to 0. |
| P2 | prompt-wording | Syntax errors reach exec (E-0104). | In `execute.md`, before the first job, run `python -m py_compile` on all experiment scripts and stop if it fails. | None. | Count of exec failures of kind `env` with a syntax signature drops to 0. |
| P3 | engine (needs human) | `next_free_claim_id` collides with existing ids (iteration 105). | Compute the next id as max(ledger ids, ids in pending inboxes) + 1. | Low. | Zero id collisions found in apply logs. |
| P4 | engine (needs human) | Thread titles are truncated (T09, T10). | Stop truncating titles in Run info, or add a separate `scope_summary` field of at most 200 characters. | Slightly larger bundles. | No truncated titles in Run info. |
| P5 | gate/budget/rule | Text-heavy spend (GPU-h/$ = 0.022). | Exempt each active thread's newest pilot from the `max_queued` pause, and add the signal `gpu_h_per_usd` to signals.json. | GPU contention. | `gpu_h_per_usd` rises over the next 10 iterations. |
| P6 | prompt-wording | The FLOPs-cost directive is not enforced. | In `_common.md` rule 10, add: "also report active-params × tokens for every arm". | None. | Share of exec reports with that column. |

## 6. Roadmap check
- **R1 (retro proposals as reviewed prompt patches):** not triggered. The changelog has no entries that applied a retro proposal unchanged.
- **R2 (prompt regression check by replay):** not triggered. `prompt_versions` is 16, which meets the ≥ 2 condition, but `late_kill_rate` is null and the current version's `fabrication_flags_per_review` is null. So nothing shows the latest prompt change made things worse.
- **R3 (pairwise tournament for ranking):** not triggered. `round2_rate` is 0.0, below the 0.3 threshold, and no retro shows top-ranked candidates being killed in S5 more often.
- **R4 (aggregate metric charts in the report):** triggered. `signals.iterations` is 105, which meets the ≥ 40 condition. `metrics_lines` is 952, below the 2000 alternative.

```roadmap
triggered:
  - id: R4
    evidence: "signals.iterations = 105 >= 40"
```