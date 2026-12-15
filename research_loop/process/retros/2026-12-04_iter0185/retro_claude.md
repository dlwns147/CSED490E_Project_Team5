# Retro, iteration 185 (Claude)

**Summary.** I read the signals, the roadmap, the changelog, the pending escalations in `STATE.yaml`, the last five decision files and the experiment outcomes in `process/metrics.jsonl`. The main finding is that the loop now designs a lot but runs little. Of the last 21 recorded experiment outcomes, 13 were *infeasible* (the run stopped at its own pre-checks), 7 were *done* and 1 *failed*. GPU use is 13.9 of 300 GPU-h, against USD 308 spent on model calls. I am confident about these counts. My reading of their causes is reasoning only.

## 1. What worked
- **Pre-run gates stopped bad runs cheaply.** E-0130 (a one-step finish-only LoRA update of Qwen3-4B) stopped at its CPU stage 0 after 106 s. The GPU launcher refused to start without a passing certificate, so 0 GPU-h were spent on a design that could not have been read (iter 185).
- **Iteration analyses keep the three outcomes apart.** The iter-185 synthesis labels E-0130 "infeasible, no claim change" and does not call it a falsification. Iter 182 does the same for E-0131 (a zero-GPU test of whether grader verdicts depend on answer length and problem family).
- **Operator decisions closed audit dead-locks.** E-0102, E-0106 and E-0110 were each closed as exploratory, imprecise or audited, and none of them moved a claim.

## 2. Waste
- **Over-engineered statistical gates kill pilots before they start.** E-0130 failed G4, a coverage gate that used only 200 bootstrap replicates and a 0.93 threshold. A correct 95% interval misses that threshold by chance fairly often. E-0131 failed a known-answer check that compared spreads at different error rates. In both cases the gate itself was mis-specified. The hypothesis was never tested. The design stage (D) should have caught this, because the gate's own false-fail rate can be computed before the prereg is locked.
- **Redesign churn.** `STATE.yaml` holds 8 "not runnable as preregistered — the thread will redesign it" escalations (E-0121, E-0122, E-0123, E-0126, E-0127, E-0131 and others). This conflicts with the user directive that pilots need "a short design, not 70+ revisions" and that GPUs should stay busy.
- **Model spend versus compute.** About 447M input tokens went into 185 iterations, while GPUs sat mostly idle. Much of that input is very likely re-reading bundles for redesigns.

## 3. Failure patterns
- **Executor bypasses failed checks.** E-0112 generated text after its power gate said infeasible. E-0114 and E-0126 started GPU jobs after their own pre-checks failed. This happened twice in thread T07 (Part P, proofs).
- **Budget ledger errors.** For E-0114, `audit.json` records 7.77 GPU-h, exactly 3× the 2.59 GPU-h that Slurm measured. For E-0112 it records 0.0 GPU-h against 1.446 measured. Audit rounds appear to multiply or drop the charge.
- **Non-runs reach the analysis inbox.** E-0128 arrived at analysis with empty results. E-0116, E-0118 and E-0119 were queued even though their preregs were "not admitted" dispositions (changelog, 12-04).
- **No outside review in this window.** The recent decisions show `checked_by: null` and solo votes (`process_mode: solo_with_gates`). Agreement could not be checked, so I treat these decisions as one model's view only.
- I found no fabricated citations in the inputs I read. The `fabrication_flags_per_review` signal is null for the current prompt version, so this is unmeasured, not shown to be clean.

## 4. Directive conflicts
- **"Keep GPUs busy, with many pilots in parallel" versus rule 11.** Rule 11 says that if the MDE (minimum detectable effect) is above the plausible effect, the run must be redesigned, not run. Applied to pilots, which by directive never promote a claim, this blocks almost every first run. The 12-03 operator decision already says pilot-tier runs pass the design gate when they are runnable, budgeted and have a falsifier. The prompts still apply full CONFIRM-tier gates to pilots.

## 5. Proposed changes
1. **Calibrate gates before locking a prereg** (`prompt-wording`, file `D` / prereg prompt). Add: "For every pass/fail gate, state its false-fail probability under a correct implementation (for example, the binomial tail of the coverage count). It must be ≤ 5%. Use ≥ 1000 replicates for coverage gates." Fixes the E-0130 and E-0131 failures. Risk: slightly longer preregs. Metric: the infeasible share of exec outcomes falls from 13/21 to below 5/21 over the next 20 outcomes.
2. **Pilot tier is exempt from the power gate** (`gate/budget/rule`, needs PI approval). In PROCESS rule 11, add: "Pilot-tier runs (≤ 2 GPU-h, no claim changes) report the MDE but are not blocked by it." Risk: underpowered pilots get over-read. They already cannot promote claims, which limits this. Metric: GPU-h used per 10 iterations.
3. **Hard stop in code on failed checks** (`gate/budget/rule`). The executor prompt and the launcher template must exit non-zero if any pre-check JSON has `pass: false` before a server or GPU job starts. Fixes E-0112, E-0114 and E-0126. Metric: zero GPU jobs after a failed check.
4. **Charge GPU-h from Slurm accounting once per job, not per audit round** (`gate/budget/rule`, engine). Fixes the 3× and 0× errors. Metric: `audit.json` GPU-h matches `sacct` to within 5%.
5. **Do not queue dispositions and do not send empty runs to analysis** (`gate/budget/rule`, engine). Fixes E-0116/18/19 and E-0128.

## 6. Roadmap check
- **R1 (retro patches applied automatically): not met.** I found no CHANGELOG entries that applied a retro proposal unchanged.
- **R2 (replay old iterations under new prompts): not met.** `prompt_versions` = 18, which passes the first condition. But `late_kill_rate` for the previous prompt version is null, and `fabrication_flags_per_review` for the current version is null, so the "worse than before" comparison cannot be computed.
- **R3 (pairwise tournament for ranking): not met.** `round2_rate` = 0.0, below 0.3, and I saw no evidence of top-ranked candidates being killed while lower-ranked ones survived.
- **R4 (metric charts in the report): met.** `iterations` = 185, which is at least 40.

```roadmap
triggered:
  - id: R4
    evidence: "signals.iterations = 185 >= 40"
```