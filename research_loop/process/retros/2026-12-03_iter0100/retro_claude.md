# Retro, iteration 100 (thread T09, written by Claude)

**Summary.** I read the roadmap, the engine signals, the changelog, the directives and the decisions for iterations 96–100. After 100 iterations the project has spent **$243 of model calls but only 5.5 of 300 GPU-hours (1.8%)**. Most of the budget went into designing and reviewing experiments, not running them. No fresh-generation experiment has yet passed an audit and changed a claim. I am fairly sure of this pattern, because it shows up in the engine counters and in the changelog itself. One roadmap item has met its trigger: R4 (metric charts), because there are 100 iterations and the trigger is 40.

## 1. What worked
- **P-stage gates with one review round** (upstream 42f8ed3, adopted 12-03 06:45Z). The repeated "design rejected again" escalations for T05, T07 and T08 (iterations 62–84) stopped. Iterations 96, 97, 99 and 100 all went from P to A in one round with `agreed: true`.
- **Closing experiments honestly.** E-0106 (a test of whether the max_tokens setting changes outputs) was closed as *incomplete and imprecise*, not as a pass or a fail. Its confidence interval [0.85, 1.14] and its MDE (minimum detectable effect) of 0.018 nats are both recorded. This keeps infeasible, falsified and imprecise results apart, as rule 15 requires.
- **Engine fixes F9 and F10.** These removed false failures and stopped 712 MB result bundles.

## 2. Waste
- **GPUs mostly idle, many model calls.** The project used 336M input tokens over 100 iterations, about $2.4 per iteration, while only 5.5 GPU-hours were spent. The user complained about idle GPUs at least three times on 12-03.
- **One idea iteration per engine run.** `rloop cycle --max-iters 1` was the default, so idea threads did one iteration per engine start and then sat idle for a full day. The changelog entry at 13:05Z documents this. A start-up check should have caught it.
- **Stored-row diagnostics that died late.** E-0050, E-0051 and E-0052 were run on stored generation rows, which lack full outputs, logprobs and retry costs. All three ended as "required metadata absent". S2 could have rejected them for free by checking which fields the stored rows actually contain.
- **Escalations caused by infrastructure.** E-0102 and E-0106 were both escalated because an infrastructure crash (the exec-bridge bug, then a dropped ssh connection with rc 255) was counted as audit fix round 1.

## 3. Failure patterns
- **The review check may be a rubber stamp.** In every decision from 96 to 100, `review_passed: false` but `approved: true`. The signals also show `round2_rate 0.0`, meaning no decision ever went to a second round. The pilot-gate directive allows this, but a reviewer whose objections never block anything gives little information. The cheapest way to find out is to count how many of the gate review's major issues were actually fixed in the run (see change 3).
- **Fabrication.** The fabrication-flag rate was 0.056 per review under the previous prompt versions. Under the current version it has not been measured yet (null).
- **No self-preference evidence either way.** Every synthesis is solo: one model writes and the other checks.

## 4. Directive conflicts
- **"Keep GPUs busy" vs. "MDE before any run" (rule 11).** For pilots, the operator resolved this by saying pilots never promote claims. But CONFIRM-tier experiments still need power calculations, and no pilot has yet produced a "beats a measured baseline" result that would trigger one. Unless pilots finish, the two-tier pipeline cannot be judged.
- **"Fresh generation only" vs. replay arms "conditional on C-0167".** C-0167 is the claim that outputs do not depend on max_tokens. The test of it (E-0106) was imprecise, so E-0107 and later experiments carry a caveat that the process cannot remove right now.

## 5. Proposed changes

| # | Problem (evidence) | Exact change | Risk | Success metric | Type |
|---|---|---|---|---|---|
| 1 | Infrastructure crashes counted as audit fix rounds (escalations of E-0102 and E-0106) | In the audit prompt and engine: a round with no exec report, or with a transport return code (rc 255 or a bridge crash), does not count toward the 2-round fix limit | A real failure gets mislabelled as infrastructure | Zero escalations whose cause is "crash round" | gate/budget/rule |
| 2 | GPUs idle while threads deliberate (5.5 GPU-h used against $243 in calls) | Each P synthesis must state `est_cost_gpu_h` and queue a ticket. The engine warns when GPU-h per $ stays below 0.1 over 10 iterations | Low-value runs to fill GPUs | GPU-h used per 10 iterations; experiments with a passed audit per 10 iterations | gate/budget/rule |
| 3 | `review_passed: false` with `approved: true` hides whether reviews matter | Gate review prompt: list each major issue with `fixed_in_run: yes/no`; the apply log reports how many were fixed | Longer prompts | At least 50% of major issues marked fixed within 2 iterations | prompt-wording |
| 4 | Stored-row ideas died at A, not at S2 (E-0050, E-0051, E-0052) | S2 prompt: "Name the exact fields the test reads and confirm they exist in the stored data, or require fresh generation" | None significant | Zero experiments closed as "metadata absent" | prompt-wording |

## 6. Roadmap check

| Item | Trigger | Signal values | Met? |
|---|---|---|---|
| R1 (retro proposals applied as reviewed patches) | At least 3 changelog entries that applied a retro proposal unchanged | The changelog entries are upstream adoptions and operator directives. I found none that applied a retro proposal | No |
| R2 (prompt regression check by replay) | prompt_versions ≥ 2, and late_kill_rate or fabrication rate worse after the last prompt change | prompt_versions = 15, but under the current version late_kill_rate and fabrication_flags_per_review are both null | No (cannot be computed yet) |
| R3 (pairwise tournament for ranking candidates) | round2_rate ≥ 0.3, or top-ranked candidates repeatedly killed | round2_rate = 0.0, and I have no evidence of top-ranked candidates being killed | No |
| R4 (aggregate metric charts in the report) | metrics_lines ≥ 2000 or iterations ≥ 40 | iterations = 100 (metrics_lines = 926) | **Yes** |

```roadmap
triggered:
  - id: R4
    evidence: "signals.iterations = 100 >= 40"
```