# Retro: iteration 157 (main thread, STOP stage)

**Summary.** I read the engine signals, the roadmap, the change log, the directives and the five most recent decision records (iterations 199–205). The loop is spending money on design paperwork, not on measurement. It has used 14.3 of 300 GPU-hours (4.8%), but $332 and 483M input tokens. The main blocker right now is a human labelling task that has waited about 20 iterations. Only one roadmap item, R4, is triggered by the computed signals. I am fairly sure of that; the numbers below come straight from `process/signals.json` and STATE.

## 1. What worked
- **Directives that changed admission rules for small pilot runs actually unblocked work.** On 12-03, the operator ruled that pilot-tier runs pass the design gate when they are runnable, budgeted and have a falsifier. After that, the S7 queue iterations 202 and 205 went straight to executable experiments (E-0138 and E-0140) with `audit_pass: true` and zero vote rounds.
- **Honest closing of results that did not settle anything.** E-0106 (a check that the `max_tokens` setting does not change outputs) was closed as "incomplete and imprecise" with an explicit minimum detectable effect (MDE). E-0110 recorded "threshold met; claim unresolved" instead of claiming a win. This follows rule 15, which keeps infeasible, falsified and imprecise outcomes apart.
- **Reviews caught a real defect.** In iteration 203, the reviewer found that E-0137's "must equal the recorded hash" check could never run, because no packet SHA-256 had been stored. Claude confirmed this in the files before accepting it.

## 2. Waste
- **Too many tokens per GPU-hour.** About 483M input tokens and $332 bought 14.3 GPU-hours of compute. The 12-03 directive says it outright: "GPU use is the bottleneck, not ideas", and design gates had run "70+ revisions". The stage that should catch this is P (planning): a pilot should be queued in the same stage as its design.
- **An idle engine.** `rloop cycle` defaulted to `--max-iters 1`, so idea threads sat idle for a whole day (CHANGELOG, 12-03 13:05Z). Nothing checked that iterations were actually advancing.
- **Stored-row diagnostics died late.** E-0050, E-0051 and E-0052 ran before anyone established that the metadata they needed was missing. Threads T01, T02 and T04 were stopped only by an operator directive. Calibration (stage S0) should have checked that the data held the needed fields first.
- **A blocked thread kept producing work.** T07 (no-check proof generation) has needed the principal investigator's (PI's) labels since iteration 187. Its redesign in iteration 203 was more prereg work on a packet that cannot be scored without those labels.

## 3. Failure patterns
- **Dispositions got queued as experiments.** E-0116, E-0118 and E-0119 were queued even though their preregs said "not admitted / no experiment". The design stage writes dispositions inside prereg blocks, and the engine queues them.
- **Self-tests that cannot fail.** E-0137's self-test checked text hashes as true/false values against a reference that was never recorded.
- **Late kills.** Under earlier prompt versions, `late_kill_rate` was 1.0: every kill happened at S8 (late) rather than at S5 (early).
- **Fabricated citations were rare.** There were 0.056 fabrication flags per review under earlier prompt versions. That is low, but not zero.
- **I see no evidence of rubber-stamp reviews.** `disagree_rate` is 0.1 and `round2_rate` (how often a second voting round was needed) is 0.0. However, the recent decisions are solo-mode (`process_mode: solo_with_gates`), so agreement tells us little.

## 4. Directive conflicts
- **"Keep at least one pilot queued or running per active thread" versus T07's wait for the PI's labels.** The process cannot satisfy both while the labels are missing.
- **Active-parameter (FLOPs-proportional) cost reporting, requested in the 12-03 directive.** Nothing in the prompts or gates computes this yet, so it is easy to leave out.

## 5. Proposed changes
1. **No queue tickets for dispositions** (`gate/budget/rule`).
   - Problem: E-0116, E-0118 and E-0119 were queued and then had to be answered as infeasible.
   - Change: in the design prompt, a non-admission is written as a `disposition:` block, never a `prereg` block; the engine refuses to queue a prereg that contains "NOT ADMITTED".
   - Risk: low.
   - Metric: zero infeasible-by-disposition tickets.
2. **Pause threads blocked on a human** (`gate/budget/rule`).
   - Problem: T07 kept redesigning while waiting on labels (iterations 187–203).
   - Change: a non-blocking PI request whose `default_next` depends on the human's input pauses that thread's P and D stages until the request is answered or 24 hours pass.
   - Risk: a thread could stall when it could have done useful work.
   - Metric: tokens spent by blocked threads.
3. **Self-tests must be able to fail** (`prompt-wording`).
   - Problem: E-0137's hash check had no reference to compare against.
   - Change: add to the prereg prompt: "Each self-test names the stored reference it compares against and one case that makes it fail."
   - Metric: audit findings of the kind "check could never run".
4. **Token-per-GPU-hour alarm** (`gate/budget/rule`).
   - Problem: the token-to-compute ratio above.
   - Change: the retro and coordinator get the signal `usd_per_gpu_h`; when it exceeds $10, P must queue a pilot before it writes another design revision.
   - Metric: GPU-hours used per $100 spent.
5. **Engine liveness check** (`prompt-wording` + engine health check).
   - Problem: the idle day caused by `--max-iters 1`.
   - Change: the health check warns when no idea iteration has run for 2 hours while threads are active.

## 6. Roadmap check
| Item | What it would build | Verdict | Evidence |
|---|---|---|---|
| R1 | Retro proposals applied as reviewed prompt patches | Not met | The CHANGELOG has no entry that applied a retro proposal unchanged; it needs at least 3. |
| R2 | Prompt regression check by replay | Not met | `prompt_versions` is 20, which meets "at least 2". But the current prompt version has `late_kill_rate` and `fabrication_flags_per_review` both null (only 5 decisions), so "worse than before" cannot be shown. |
| R3 | Pairwise tournament for ranking candidates | Not met | `round2_rate` is 0.0, below the 0.3 trigger, and I found no evidence that top-ranked candidates were repeatedly killed at S5. |
| R4 | Aggregate metric charts in the report | **Triggered** | `iterations` is 157, which meets "at least 40". `metrics_lines` is 1418, below 2000, but either condition is enough. |

```roadmap
triggered:
  - id: R4
    evidence: "signals.iterations = 157 >= 40"
```