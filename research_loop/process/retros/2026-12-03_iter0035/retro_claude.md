# Retro, iteration 35: process review

**Summary.** I reviewed the 416 rows in `process/metrics.jsonl`, the five recent iterations (31–35), the CHANGELOG and the directives. The loop is good at catching integrity problems: the prereg-lock fix (F1), the claim-targeting fix (F2) and the audit gate all worked. The main waste is S1 iterations that end without a locked experiment. 10 of the 28 recorded stage decisions are S1→S1, and iterations 31 and 35 both ended with "NOT LOCKED … nothing was queued". That conflicts with the user's 12-03 pilot-tier directive. I am fairly confident about the counts because they come straight from the logs. The fixes I propose below are judgement calls.

## 1. What worked
- **Integrity guards.** F1 caught a real operator overwrite of E-0050 (the prereg-lock hash no longer matched). F3 found two wrong citation titles of our own. Every citation check since then passed: iterations 2, 15 and 32 checked 5 citations and verified 5 [OBS:process/metrics.jsonl].
- **Audit gate.** Iterations 14 and 20 sent failed audits back to an earlier stage (rule `unresolved_fatal->earlier`) instead of promoting claims. E-0042 (missing provenance) and E-0049 (a stored-row Euler diagnostic whose report contradicted its withdrawal) were held back correctly [OBS:process/metrics.jsonl lines 171, 316].
- **Experiments that ran produced decisive results.** E-0035 (hindsight headroom of 2.9–14.3 U), E-0040 (accuracy of trace signals within discordant pairs), E-0045 (self-built checker dominated by PHP) and E-0047 (GATE-NC) each changed the direction of the project [OBS:process/directives.md].

## 2. Waste
- **S1 loops without a lock.** Decisions S1→S1 happened at iterations 2, 3, 4, 9, 10, 16, 18, 22, 26 and 35. Each S1 costs about 4.5–6M input tokens across both models (iteration 35 rows). Iteration 35's synthesis was written by Codex, needed two format repairs, and was rejected twice. It locked nothing. The fatal flaws it was rejected for were design gaps that could be fixed, such as missing PHP trajectory budgets and a missing endpoint-specific MDE (minimum detectable effect) [OBS:recent/0035-S1/decision.yaml]. The design could not be executed as written, and the checker in the same iteration should have caught that.
- **Zero GPU-hours recorded.** `gpu_h_used = 0.0` out of a 300 GPU-h cap, even though E-0050, E-0051 and E-0052 are listed as running. Either the accounting misses gpu-server/Slurm jobs, or six idle GPUs were left unused for 35 iterations. We don't know which yet. The cheapest check is to look at `jobs.jsonl` for those three experiments [OBS:STATE.yaml].

## 3. Failure patterns
- **Self-preference in blind review.** 48 of 52 reviews preferred the reviewer's own candidate (92%). The fatal-flaw flags are also lopsided. In iterations 31–36, Codex marked 2–3 fatal flaws on Claude's candidate in every review, while Claude marked 0 on Codex's candidate in 5 of 6 reviews [OBS:process/metrics.jsonl lines 331–397]. One explanation is that the reviews are not really blind, since writing style identifies the author. Another is that each reviewer applies a different standard [INFER].
- **Format repairs on preregs.** All four recent format repairs were on Codex `prereg` blocks [OBS:metrics lines 338, 347, 400, 406]. Rule 9 says Claude is the executor, but in iteration 35 the prereg was still written by Codex.
- **Fabrication flags rose.** The rate went from 0.026 to 0.167 flags per review under the current prompt version [OBS:process/signals.json]. The flags at iterations 32 and 33 were raised by Claude's reviewer on Claude-authored candidates. The flag is doing its job, but it means the independent phase is producing more claims it cannot support.

## 4. Directive conflicts
- **Pilot tier vs. the full synthesis gate.** The 12-03 directive says: "one quick Codex pre-flight, then RUN" and "queue up to 6 pilot-tier preregs" per S1. The engine still requires a synthesis that passes the check, and F4 drops every prereg from a twice-rejected synthesis. So a single disputed CONFIRM-style item blocks all the pilots in that synthesis (iterations 31 and 35).
- **Fresh generation preferred over stored-row diagnostics.** The directive says to prefer fresh generation, but the current focus (C-0085 and C-0088, which concern hinted vs. fresh behaviour on Euler) is still being designed from stored rows at zero GPU cost.

## 5. Proposed changes
1. **Apply F4 per prereg block, not per synthesis** — `gate/budget/rule`.
   - Problem: iterations 31 and 35 locked nothing because one disputed item sank every pilot in the synthesis.
   - Change: the checker issues a verdict for each prereg block, and a pilot block with no fatal flaw of its own gets locked and queued.
   - Risk: weak pilots run. That is acceptable, because pilots never promote claims.
   - Metric: the share of S1→S1 decisions falls below 15% over the next 10 decisions (it is currently 10 of 28).
2. **Claude writes the S1/S6 prereg synthesis and Codex checks it** — `prompt-wording` in `synthesize.md`.
   - Problem: all four recent format repairs were on Codex preregs, and rule 9 already makes Claude the executor.
   - Risk: Claude reviewing its own design less strictly. The Codex check covers this.
   - Metric: prereg format repairs drop to 0 per 10 iterations.
3. **Symmetric review obligations** — `prompt-wording` in `review.md`.
   - Change: for each candidate, the reviewer lists its strongest defect, or names the three checks it ran and found clean. Fatal-flaw counts must be justified with a quoted line.
   - Problem: 92% self-preference, plus Claude marking almost no fatal flaws on Codex's candidates.
   - Metric: self-preference below 70%, and the fatal-flag ratio between reviewers below 2:1.
4. **Measure GPU use from job rows** — `gate/budget/rule`.
   - Change: compute `gpu_h_used` from the gpu-server/Slurm job rows, and escalate when experiments are running but measured GPU use stays at 0 for 2 iterations.
   - Problem: the 0.0 GPU-h reading above.
   - Metric: nonzero, auditable `gpu_h_used` for E-0050–52.

## 6. Roadmap check
- **R1** (auto-apply reviewed retro patches): not triggered. No CHANGELOG entry applied a retro proposal unchanged.
- **R2** (prompt regression check by replay): **triggered**. `prompt_versions = 5`, which meets the ≥ 2 condition, and `fabrication_flags_per_review` worsened from 0.026 to 0.167 after the latest prompt change.
- **R3** (pairwise tournament for ranking candidates): not triggered. `round2_rate = 0.1`, below the 0.3 threshold, and I found no evidence that top-ranked candidates were repeatedly killed at S5.
- **R4** (metric charts in the report): not triggered. `metrics_lines = 416` is below 2000 and `iterations = 35` is below 40.

```roadmap
triggered:
  - id: R2
    evidence: "signals.prompt_versions = 5 >= 2 and current_prompt_version.fabrication_flags_per_review = 0.167 > previous 0.026"
```