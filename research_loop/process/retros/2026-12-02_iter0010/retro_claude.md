# Retro, iteration 10 (stage S1, diagnose)

**Summary.** The loop only learned something when the operator stepped in and locked a minimal 0-GPU prereg by authority (iterations 5 and 7). The normal path, where two models write designs, cross-review them, synthesize and check, has now ended in an S1 → S1 loop without a lock five times (iterations 2, 3, 4, 9 and 10). The two main failure patterns are designs that grow too large and self-preference in reviews: in all 16 logged blind reviews (16/16), the reviewer preferred its own candidate. Nothing on the roadmap is triggered. I am confident in the diagnosis, because it comes straight from `STATE.yaml` history and `process/metrics.jsonl`. I am less sure the fixes below will work.

## 1. What worked
- **Iteration 5:** the operator locked two minimal 0-GPU preregs. E-0035 (priced hindsight headroom) was audited and refuted the scoped C-0041. It measured 2.9–14.3 U of headroom over fixed baselines on Euler, OR and MathConstruct. This is the loop's most informative result. [OBS:process/directives.md]
- **Iteration 7:** the operator locked E-0040 (within-discordant-pair accuracy of trace signals). It was audited and refuted C-0044. It showed that ungated trace signals lose to a single attempt. [OBS:STATE.yaml history]
- **Engine fixes F1–F6** closed real guard loopholes: a prereg lock the executor could rewrite, any audit promoting any claim, and one-directional title matching. F3 caught two of our own wrong titles. [OBS:process/CHANGELOG.md]
- **Citations:** we found no fabrication. `fabrication_flags_per_review` is 0.0 in both prompt versions, and 3 of 3 checked citations verified in iteration 2. [OBS:process/signals.json]

## 2. Waste
- **Tokens:** 60.3 M input tokens and $61.35 (Claude only; Codex is unpriced), with **0 GPU-hours used out of 300**. Most of this went to S1 iterations that produced no measurement. [OBS:process/signals.json]
- **Size of each call:** every Claude call reads about 530–630 k input tokens (for example, check calls in iteration 9 used 531 k and 533 k). The whole ledger is re-read in every phase. [OBS:process/metrics.jsonl]
- **Iteration 10:** two synthesize rounds (25 k and 14 k output tokens) ended with "NOT LOCKED: rejected twice (F4)". The same thing happened in iteration 9. The size problem should have been caught at the independent phase, before any review or synthesis. [OBS:recent/0010-S1/apply_log.md]
- **What died late:** in iteration 10, the gate value V and the "nested ceilings" argument were each judged fatal by both reviews only after full designs had been built on them. [OBS:recent/0010-S1/synthesis.md]
- **Repeated registrations:** the G1 resource ladder (G-0012) went through six registrations before it was buried. [OBS:knowledge/graveyard.jsonl]

## 3. Failure patterns
- **Self-preference:** in 16 of 16 reviews, the reviewer preferred its own author. This makes the blind cross-review useless as a ranking signal. [OBS:process/metrics.jsonl]
- **Lopsided fatal flags:** Codex flags 3–4 fatal flaws per Claude candidate in every S1. Claude flags 0–1 on Codex's candidates. Either Claude's designs really are weaker, or one reviewer is a rubber stamp. We don't know which. The cheapest check is for the PI to blind-grade 3 past fatal flags from each side. [INFER]
- **Design growth:** this is the main cause of the S1 loop. Operator directives already say "minimal" four times, but the prompts do not enforce it. [OBS:process/directives.md]
- **Executor bias / provenance:** E-0042 had to be recorded as infeasible because its provenance could not be recovered. The fix, routing every run through `rloop job`, is already in place. [OBS:process/CHANGELOG.md]

## 4. Directive conflicts
- The directives demand both "lock ONE minimal executable PoC" and a mathematical model, a computed MDE, a known-answer test, Pareto comparison against four baselines, and per-setting reporting. Together these requirements reliably produce designs too large to lock. The process has no step that cuts a design down to size, so it cannot currently satisfy both sides.
- "Check progress every hour" on GPU jobs has never been exercised, because no GPU job has run.

## 5. Proposed changes
1. **Hard size cap on S1 preregs** (`gate/budget/rule`, needs PI approval).
   - Problem: five S1 iterations ended without a lock.
   - Change: add to `S1_diagnose.md` and `synthesize.md`: "A prereg has at most 1 comparator family, 1 dataset, at most 4 CPU-h or 8 GPU-h, and at most 1 decision rule. Any extra goes into a 'deferred' list."
   - Risk: a single run may be underpowered. Rule 11 still checks the MDE.
   - Metric: a lock within 2 iterations, and a lower fraction of S1 → S1 transitions.
2. **Lock-by-default fallback** (`gate/budget/rule`).
   - Problem: twice-rejected syntheses were applied without a lock, and only the operator's override broke the loop.
   - Change: after a second rejection, the engine locks the smallest prereg that has no fatal flag unresolved by both reviewers. If none qualifies, it raises a blocking escalation instead of continuing in S1.
   - Risk: a weak design gets run. That is cheap at 0 GPU-h.
   - Metric: no "NOT LOCKED" lines in apply logs.
3. **Self-preference correction** (`prompt-wording`).
   - Change: in `review.md`, write "State the strongest reason the OTHER candidate should win before giving your preference." The engine also reports the preference rate excluding self-votes.
   - Metric: self-preference below 80% over the next 10 reviews.
4. **Fatal-flaw pre-screen in the independent phase** (`prompt-wording`).
   - Change: in `S1_diagnose.md`, write "Before writing the prereg, list how a reviewer would argue the core quantity is oracle/label-dependent or non-discriminating, and fix it."
   - Metric: fewer fatal flags per Claude candidate (currently 3–4).
5. **Context trimming** (`prompt-wording`/engine).
   - Change: the check and vote phases receive only the synthesis and the reviews, not the full ledger.
   - Metric: Claude input tokens per check call below 250 k (currently about 530 k).

## 6. Roadmap check
- **R1 (auto-applying retro proposals):** not triggered. The changelog has 0 entries that applied a retro proposal unchanged; 3 are needed.
- **R2 (prompt regression replay):** not triggered. `prompt_versions = 3` meets the threshold of 2, but `late_kill_rate` is null in both prompt versions, and `fabrication_flags_per_review` is 0.0 now and was 0.0 before, so neither got worse.
- **R3 (pairwise tournament):** not triggered. `round2_rate = 0.1`, below the 0.3 threshold. No S5 kills of top-ranked candidates exist, because no iteration has reached S5.
- **R4 (metric charts):** not triggered. `metrics_lines = 118` is below 2000, and `iterations = 10` is below 40.

```roadmap
triggered: []
```