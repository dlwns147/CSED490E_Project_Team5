Inputs read; writing the retro now.

# Retro — iteration 152 (main thread, S2)

**Summary.** I read the rules and roadmap, the engine signals, the last ~40 changelog entries, the directives, and the decisions from iterations 146–151. The main finding is plain from the engine's numbers. After 152 iterations, about 393M input tokens and about $274, the project has used only **13.27 of its 300 GPU-hours (4.4%)**. Most of the budget went to model deliberation, engine upgrades and broken runs, not to measurement. I am confident in that diagnosis. I am less sure the fixes below will work, because each one changes the process and none has been tested.

## 1. What worked
- **Thread triage.** On 12-03 the operator stopped threads T01, T02 and T04 once their stored-row checks showed the metadata they needed was missing (E-0050/51/52). After that, effort went to fresh generation in T05, T06 and T07.
- **Fast kills on fresh data.** In iteration 151, E-0117 killed C-0191 (a fallback that uses a printed number when an Euler attempt never submits an answer) after it rescued zero attempts. In E-0110, the C-0133 kill row was met: the stop-rate difference was +0.010 [−0.005, +0.027]. Both results are cheap and clear.
- **Stating outcomes honestly.** E-0106 was closed as "incomplete and imprecise" rather than "falsified". That follows rule 15, which keeps infeasible, falsified and imprecise outcomes apart.

## 2. Waste
- **Too little compute per call.** One coordinate call in iteration 150 took about 206k input tokens (a 764 KB bundle) and produced 1.1k output tokens. Bundle size, not reasoning, drives the cost.
- **Runs that were broken before they started:**
  - E-0102 never ran, because the bridge crashed on extra command-line flags.
  - E-0114 kept running even though its own feasibility flag was set (`infeasible_below_30 = true`).
  - E-0116, E-0118 and E-0119 were queued even though their preregistrations said no experiment should run.

  These should have been caught at the pre-run check (`precheck`), not at the audit.
- **Design-gate churn.** T05, T07 and T08 went through repeated design rejections in iterations 76–83 before the operator ruled on them. Before that ruling, design work ran to 70+ revisions with no GPU use.
- **Engine restarts.** Four upstream adoptions on 12-03/04 each meant draining the engine and re-queuing tickets by hand.

## 3. Failure patterns
- **Rubber-stamp risk.** Fourteen decisions under the current prompt version were made in solo mode (`round2_rate = 0.0`). Disagreement can't show up when only one model votes.
- **Measurement problems found late:**
  - The proof-judge parser fails on the "Score (0-7): x/7" format (6 of 73 scores were null).
  - 61 continuation answers could not be parsed by either reader (C-0180).

  The "evaluation first" rule exists, but these were found after generation, not before.
- **Flawed runs reached the analysis stage.** E-0112 generated data after its pre-run power check had failed (iteration 148 escalation).
- **No fabrication evidence under the current prompts.** The rate was 0.056 flags per review under earlier prompt versions. Under the current version it is unmeasured (null), not zero.

## 4. Directive conflicts
- **Model-size cost.** The 12-03 directive asks for a FLOPs-proportional cost (active parameters × tokens) next to U (the project's utility score: 100·accuracy − 0.5·thousands of tokens). No prompt or result template requires that column, so it can't be met reliably.
- **Keeping GPUs busy.** The directive to keep a pilot queued for every thread conflicts with `experiments.max_queued` backpressure (the setting that pauses design stages while the queue is full) and with the queuing of non-admission preregistrations.

## 5. Proposed changes
| # | Problem (evidence) | Change | Risk | Success metric | Type |
|---|---|---|---|---|---|
| 1 | Non-admission preregistrations get queued (E-0116, E-0118, E-0119) | `D_design.md`: a disposition goes in a `disposition` block, never a prereg block. The engine refuses to queue a prereg containing "NOT ADMITTED" or "no_experiment". | Low | Zero infeasible answers caused by dispositions | gate/budget/rule |
| 2 | Run-time stop conditions are ignored (E-0114) | `execute.md`: every feasibility flag in the prereg must be checked by code that exits before the first request. Paste the exit line into the report. | Low | No run continues after its own infeasibility flag | prompt-wording |
| 3 | Parser and grader problems found after generation (C-0180; judge parser) | `S6_prereg.md`: require a "parser fixture" line listing ≥ 10 hand-made output formats, with reader results on each, before admission | Low | Null-parse rate below 1% on the first audit | prompt-wording |
| 4 | Directive cost column missing | `_common.md` rule 10: report active-parameter-tokens next to U | Low | Every exec report from now on has the column | prompt-wording |
| 5 | 4.4% GPU use after 152 iterations | Add a signal `gpu_h_per_iteration` (now about 0.087). If it stays below 0.5 over 10 iterations, escalate and require each active thread to queue a pilot. | Medium (could produce low-value runs) | GPU-h per 10 iterations | gate/budget/rule |
| 6 | 764 KB bundles for coordinate calls | Coordinate bundles get only the STATE, the queue and the thread summary lines | Low | Median input tokens per coordinate call below 60k | gate/budget/rule |

## 6. Roadmap check
| Item | Trigger | Signal values / evidence | Met? |
|---|---|---|---|
| R1 — auto-apply reviewed retro proposals | ≥ 3 changelog entries applying a retro proposal unchanged, none reverted | Only 2 changelog lines mention "retro", and none shows a proposal applied unchanged | No |
| R2 — prompt regression check by replay | `prompt_versions ≥ 2` **and** a worse `late_kill_rate` or fabrication rate after the latest change | `prompt_versions = 18`. Current `late_kill_rate = 1.0`, but the previous value is null, so there is nothing to compare. Current fabrication rate is null (previous 0.056). No measured worsening. | No |
| R3 — pairwise tournament ranking | `round2_rate ≥ 0.3`, or top-ranked candidates repeatedly killed | `round2_rate = 0.0`. No such kill pattern in the inputs. | No |
| R4 — metric charts in the report | `metrics_lines ≥ 2000` or `iterations ≥ 40` | `metrics_lines = 1142`, `iterations = 152 ≥ 40` | Yes |

```roadmap
triggered:
  - id: R4
    evidence: "signals.iterations = 152 >= 40"
```