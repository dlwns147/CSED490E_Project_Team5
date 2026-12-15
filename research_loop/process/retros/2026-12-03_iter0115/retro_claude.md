Inputs read; writing the retro now.

# Retro — iteration 115 (Claude)

**Summary.** I read the roadmap, the engine-computed signals, the recent changelog and directives, and the last five decisions (iterations 105, 108, 110, 112 and 115). In the last 24 hours the loop's main problem was throughput and process churn, not bad ideas. Seven upstream or template adoptions and many engine restarts took more wall-clock time than research did. Input-token volume is badly out of proportion to output. Only one roadmap item, R4, has its trigger met. I am fairly confident in the waste findings because they come from computed signals. The failure-pattern findings are less certain because I sampled only five decisions.

## 1. What worked
- **Iteration 115 (T05, Part A frontier thread):** the fixed-token-cutoff RESTART was parked on precise evidence from E-0107, a fresh, fully logged Euler bank whose audit passed (iteration 110). The next step is a CPU-only replay with a predeclared kill outcome, costing 0 GPU-hours. This is the intended "cheap, decisive test first" pattern.
- **Iteration 115 also escalated a real cost-model question.** In E-0107 the re-sent input is about 20× the generated tokens per attempt. Charging that input at half weight turns RESTART from +1 to −19 utility. This is a substantive question for the PI, not bookkeeping.
- **Iteration 105 (T08, score-correction thread):** a reader change that made exactly zero difference was reported as zero and was not spun into a result.
- **Fabrication flags** were 0.056 per review under earlier prompt versions. There are no flags under the current version, from 6 decisions.

## 2. Waste
- **Input tokens.** 349M tokens in versus 5.3M out (66:1), at $252 spent, while only 5.5 of 300 GPU-hours are used (1.8%). The iteration-115 synthesize call alone used 789k input tokens, with a bundle of 15,247 KB, despite the upstream rule `max_file_kb 50`. Most of the spending goes into the models re-reading context rather than into experiments.
- **Process churn.** On 12-03 there were seven template or upstream adoptions, plus repeated stop/re-queue cycles done by hand (E-0107 was set back to queued at least three times). One bug, `--max-iters 1` defaulting to a single idea iteration, kept the idea threads idle "all day" before it was found at 13:05Z. A simple check that idea iterations are advancing would have caught it within an hour.
- **Ideas that died late.** E-0102 (a Part B small-model screen) and E-0106 (a pilot testing whether max_tokens changes generations) both used their GPU budget and then closed as non-passing or imprecise. E-0102 failed a checker-fixture gate that could have been run before any generation. E-0106 had an MDE (minimum detectable effect) of 0.018 nats with an extension already spent. The design gate (D) should have stopped both before they ran.

## 3. Failure patterns
- **Review gate with only one model voting.** In iterations 105, 112 and 115 only Claude voted (`rounds: 1`, rule `owner`), and `review_passed: false` still advanced the thread. In iteration 115 the reviewer raised one major issue (gate metric `passed: false, major: 1`), and that issue appears nowhere in the decision. This is a guard loophole: the owner's view wins by default.
- **`disagree_rate` is 0.1 and `round2_rate` is 0.0.** This reflects the solo-with-gates mode, but it means the signals that should flag weak reviews cannot fire.
- **E-0106's audit escalation** was triggered by a dropped ssh connection being counted as a fix round. That is infrastructure noise being counted as a research failure.

## 4. Directive conflicts
- **Cost model.** The directive "U = 100·acc − 0.5·ktok, every stage's tokens charged" does not say whether re-sent input tokens count. Under the two readings, Part A comparisons come out with opposite signs. This needs a PI decision, already escalated in iteration 115.
- **Throughput versus cost.** The directive "queue up to 6 pilots per synthesis" conflicts with the current cost profile. Each synthesis is already about $1 and 0.8M input tokens, so more pilots means more expensive synthesis.

## 5. Proposed changes
1. **Hard cap on bundle size** (`gate/budget/rule`).
   - Problem: bundle_kb was 15,247 against a 50 KB-per-file cap, which suggests many files or large previews.
   - Change: add `bundle_total_kb: 2000`; when it is exceeded, drop `context/` and non-focus claims first, and log the truncation.
   - Risk: missing context.
   - Success metric: input tokens per call fall by at least 50% with no rise in format repairs (currently 25).
2. **Reviewer's major issue must be answered in the decision** (`gate/budget/rule`).
   - Problem: in iteration 115 the gate metric shows `major: 1` but the decision has no `unresolved_fatal` entry.
   - Change: the decide prompt must list each major issue from the reviewer with "addressed by …" or "rebutted because …".
   - Risk: longer decisions.
   - Success metric: no decision where `major > 0` and the issue goes unmentioned.
3. **Pre-generation fixture gate** (`prompt-wording`, in S6_prereg and execute.md).
   - Problem: E-0102 failed its checker-fixture gate only after generating.
   - Change: "Any grader or fixture check in the prereg runs on 10 stored rows before generation; if it fails, the run is infeasible with no generation."
   - Risk: low.
   - Success metric: no further post-hoc fixture failures.
4. **Idle-thread watchdog** (`gate/budget/rule`, engine).
   - Problem: idea threads sat idle for many hours because of the `--max-iters` default.
   - Change: raise an escalation if no idea iteration completes within 60 minutes while the engine is alive.
   - Success metric: idle time between idea iterations.
5. **Do not count transport failures as fix rounds** (`gate/budget/rule`).
   - Problem: in E-0106, an ssh exit code 255 from a lane that had completed counted as an audit fix round.
   - Change: classify exit code 255 as `infra`.
   - Success metric: audit escalations caused by infrastructure fall to 0.

## 6. Roadmap check
- **R1 (retro proposals as reviewed prompt patches):** not triggered. The changelog shows no retro proposals applied unchanged; every entry is an upstream adoption or an operator fix.
- **R2 (prompt regression check by replay):** not triggered. `prompt_versions = 16 ≥ 2` holds, but the current version's `late_kill_rate` and `fabrication_flags_per_review` are null (6 decisions), so nothing shows the change made things worse.
- **R3 (pairwise tournament for ranking candidates):** not triggered. `round2_rate = 0.0`, which is below 0.3, and I found no record of top-ranked candidates repeatedly dying at S5.
- **R4 (aggregate metric charts in the report):** triggered. `iterations = 115 ≥ 40`; note that `metrics_lines = 970` is below the 2000 threshold, so only the second condition is met.

```roadmap
triggered:
  - id: R4
    evidence: "signals.iterations = 115 >= 40 (metrics_lines = 970 < 2000, so only the iterations condition is met)"
```