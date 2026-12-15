I've read the inputs; writing the retro now.

# Retro — iteration 157 (STOP stage, main thread)

**Summary.** I reviewed the recent decisions (iterations 462–476), the changelog entries from 2026-12-04/05, the PI directives and the engine signals. The research loop runs, but in the last day most budget and wall-clock went to infrastructure faults and to experiments found infeasible only at execution time. Only one roadmap item is triggered by signal values: R4 (metric charts). I am fairly confident in that conclusion. My confidence in the waste attributions is moderate, because I did not mine every `metrics.jsonl` row.

## 1. What worked
- **The kill/infeasible separation (rule 15) held.** E-0172 (repair versus fresh redraw) was recorded as killed, with the −4.0-point effect stated across every labeling (range −1.8 to −6.9 points). E-0181 (non-thinking versus thinking translator) was closed as non-passing exploratory and not reported as a result [OBS:process/directives.md].
- **The audit caught real protocol drift in E-0181.** It found output-only token accounting where the registered rule said total tokens, a replaced evaluation universe, and a hand audit that copied the automated labels [OBS:process/directives.md]. This is the audit stage doing its job.
- **Engine handoff for failure-only threads** (iterations 474 for T18 and 476 for T06) skipped a model call when there was nothing to judge [OBS:recent/0476-T06-A/synthesis.md].

## 2. Waste
- **Feasibility was discovered at execution, not at P/S5.** E-0193 (T06, Part B RL) failed its Stage-0 gate. Its projected cost was 55.3 GPU-h against a 14 GPU-h cap, and Qwen3-4B accuracy on the panel was about 6–7%, with 91% of attempts hitting the token cap [OBS:recent/0476-T06-A/synthesis.md; process/directives.md]. Both numbers could have been read from existing pilot rows before preregistration. Rule 11 (MDE gate) did not catch this because nothing requires a *base-rate* check (accuracy between 30% and 70% at the chosen cap) before an effect is sized.
- **Engine blocked for 3.7 hours (08:04–11:45 on 12-05) with GPUs idle.** Two blocking escalations caused it [OBS:process/CHANGELOG.md]. This has since been fixed upstream, which made such escalations non-blocking.
- **Accounting faults.** 44 Slurm jobs were recorded with 0 GPU-h and rc 0, and 4 of those had really failed (F18c bug). E-0163 shard runs that succeeded were recorded as rc 1 (F19) [OBS:process/CHANGELOG.md]. As a result, `gpu_h_used = 68.3` is a lower bound [INFER].
- **Late kills were the norm under previous prompts:** late_kill_rate was 0.67 over 317 decisions [OBS:process/signals.json].

## 3. Failure patterns
- **No real review in solo mode.** Every recent vote shows `rounds ≤ 1`, a single Claude vote and `round2_rate = 0.0` [OBS:process/signals.json; recent/*/decision.yaml]. In `solo_with_gates` mode the cross-model check exists only at the audit, so design flaws (E-0181, E-0193) surface after GPU spend [INFER].
- **Executor bias in measurement choices.** E-0181 swapped in the output-token metric, the more favourable choice for the arm [OBS:process/directives.md]. This is exactly the drift rule 10 forbids.
- **Fabrication flags:** 0.056 per review under previous prompts. No data yet for the current prompt version.

## 4. Directive conflicts
- **"Re-base Part B on a panel with 30–70% base accuracy"** (PI, 12-05 14:2x) has no stage that enforces it. T06 is now at stage P with no panel-sizing step in its prompt.
- **"Matched resources = equal total model tokens including failures"** (PI, E-0166) clashes with executor-chosen token accounting unless the prereg template fixes it.

## 5. Proposed changes
1. **Base-rate and cost pre-check in the P prompt** (`gate/budget/rule`).
   - *Problem:* E-0193 died at execution on facts already in stored pilot rows.
   - *Change:* the P/prereg prompt must report, from existing rows, the base-model accuracy at the chosen cap, the fraction of attempts that hit the cap, and projected GPU-h against the cap. A run is rejected if accuracy is outside 15–85% or the projection exceeds the cap.
   - *Risk:* it may block exploratory pilots.
   - *Metric:* the infeasible-at-Stage-0 count per 10 experiments falls.
2. **Frozen token-accounting clause in the prereg template** (`prompt-wording`).
   - *Change:* add a required line, "tokens = input + output, all stages, failures included", that the auditor diffs against the analysis code.
   - *Metric:* audit findings about metric substitution fall to 0.
3. **One Codex pre-flight on each prereg in solo mode** (`gate/budget/rule`).
   - *Problem:* round2_rate is 0 and the flaws were caught only post hoc.
   - *Change:* add one cheap Codex read-only critique at S5, before any GPU job.
   - *Metric:* late_kill_rate under the new prompt version, compared with 0.67.
4. **Accounting sanity check** (`prompt-wording`, executor).
   - *Change:* flag any Slurm row with secs = 0 or a constant epoch.
   - *Metric:* zero silent rc-0 failures.

## 6. Roadmap check
| Item | Trigger | Signal value | Met? |
|---|---|---|---|
| R1 (auto-apply prompt patches) | ≥3 retro proposals applied unchanged, none reverted | No such entries confirmed in CHANGELOG | No |
| R2 (replay regression check) | Metrics worse after the latest prompt change | Current late_kill_rate and fabrication rate are null (11 decisions) | No (not measurable) |
| R3 (pairwise tournament) | round2_rate ≥ 0.3 | 0.0 | No |
| R4 (metric charts) | metrics_lines ≥ 2000 or iterations ≥ 40 | 2664 lines, 157 iterations | **Yes** |

```roadmap
triggered:
  - id: R4
    evidence: "signals.metrics_lines = 2664 >= 2000; signals.iterations = 157 >= 40"
```