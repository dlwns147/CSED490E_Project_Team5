I reviewed PSCREEN-PREP v3, the proposed proof-generation preparation run, against the supplied records and relevant implementation code. The revised context checks, separation of ungraded proofs, and descriptive-only scope address the earlier measurement concerns. [OBS:draft.md] I would admit this bounded preparation run after repairing one execution blocker: its proposed budget monitor cannot enforce its GPU-hour limit using the existing job ledger. [INFER]

### C-0138 — Development-selected restart cutoff

The proposed policy submits the first completed proof without judging candidates at answer time, so its replay respects the no-check setting. The draft appropriately compares it with single-attempt caps, lower reasoning effort, and first-finished policies without promoting any claim from this preparation sample. [OBS:draft.md]

The thinking-first baseline is necessary: *Don't Overthink it. Preferring Shorter Thinking Chains for Improved LLM Reasoning*, arXiv:2505.17813, explicitly describes stopping after the first thinking processes finish, including short-1@k. The revised novelty statement is appropriately narrower than claiming first-finished selection itself. [FACT:arXiv:2505.17813] [Paper](https://arxiv.org/abs/2505.17813)

**Major issue — the budget guard cannot work as specified.** The draft proposes enforcing 1.5 GPU-hours from the running total in `jobs.jsonl`. However, `run_job` appends its accounting row only after the subprocess finishes; the gpu-server wrapper likewise appends after completion and explicitly records zero GPUs and zero GPU-hours. These records provide no live accounting for the active preparation job. [OBS:~/SJ/POSTECH/nlp/host/rloop/rloop/jobs.py] [OBS:~/SJ/POSTECH/nlp/host/rloop/tools/gpu-server_job.sh]

**Counter-proposal:** retain the budget, but enforce it with an independent watchdog tracking actual allocated GPUs and elapsed allocation time, including model startup, generation, grading, forks and cancellation tests. Use
\[
B(t)=B_{\mathrm{completed}}+\sum_{\ell\in\mathrm{active}}
g_\ell(t-t_{\ell,\mathrm{start}})/3600,
\]
where each allocation is counted once. Reserve shutdown time, stop new requests before exhaustion, terminate active serving allocations at the deadline, and reconcile final ledger rows without double counting. Claude should demonstrate this mechanism using a synthetic clock before GPU execution. [INFER]

**Minor issue — non-inferiority planning needs a domain restriction.** Squaring \(D=\Delta_A^{plan}+m\) produces a finite required sample size even when the assumed accuracy difference is below the non-inferiority boundary. More samples cannot establish non-inferiority under that planning alternative. Report the formula only for \(D>0\); otherwise report “no finite sample-size target under this planning alternative.” Keep this separate from unresolved variance. [INFER]

**Minor issue — cancellation costs are extrapolated beyond their measurement.** The draft applies mean overrun from cancellation at 8k tokens to every policy cancellation, including different cutoffs and concurrent first-finished policies. That is an assumption, not a measured deployment cost. Retain the calculation as an “8k-overrun sensitivity,” report replay cost separately, and measure cancellation under the selected deployment configuration before making a deployment-cost claim. [OBS:draft.md] [INFER]

### C-0107 — Long thinking wastes tokens on proof attempts

Separating whole-proof completion from thinking termination repairs the earlier event-definition problem. Separating cutoff yield from validity among completed proofs also avoids treating a yield improvement as evidence that late reasoning degrades validity. These remain descriptive observations, not mechanism tests. [OBS:draft.md] [INFER]

**Minor issue — the discrimination table still overstates exclusivity.** Its statement that only C-0120, the late-completion validity hypothesis, predicts declining validity conflicts with its own constant-hazard alternative, C-0106: longer completed proofs can accumulate more opportunities for error. [OBS:draft.md] [OBS:knowledge/claims.jsonl]

**Counter-proposal:** say that C-0120 directly predicts a negative within-problem late-minus-early validity contrast, while C-0106 can produce the same marginal contrast through greater inference-step exposure. Keep proof-length adjustment descriptive; tokens do not automatically measure necessary inference steps. No additional annotation experiment is needed for PREP. [INFER]

### C-0139 — Forced proof at a thinking cap

The explicit token-prefix intervention and decision not to park this claim using a sparse pilot bound are appropriate. [OBS:draft.md] Budget forcing already appears in *s1: Simple test-time scaling*, arXiv:2501.19393; the proposed contribution therefore concerns its full-proof accuracy–cost behavior under this particular intervention. [FACT:arXiv:2501.19393] [Paper](https://arxiv.org/abs/2501.19393)

Keep the registered structural test and descriptive fork comparison. No further blocker is evident for this target; the shared budget repair must include its generation and offline grading costs. [INFER]

No supported, refuted or killed claim status is proposed or warranted by this preparation design, so the endorsement list is empty. [OBS:draft.md]

```verdict
pass: false
issues:
  - issue: "The proposed 1.5 GPU-hour guard reads jobs.jsonl, but the existing logger appends accounting only after job completion and the gpu-server wrapper records zero GPU-hours. The active preparation run can therefore exceed its stated budget without triggering that guard."
    counter_proposal: "Keep the 1.5 GPU-hour cap and add an independent live watchdog using actual allocated GPUs and elapsed allocation time. Include startup, generation, grading, forks and cancellation tests; reserve shutdown time; terminate active allocations at the deadline; reconcile final accounting without double counting; and demonstrate the guard with a synthetic clock before GPU execution."
    severity: major
  - issue: "The non-inferiority sample-size formula squares the planning distance even when the assumed accuracy difference is at or below the non-inferiority boundary."
    counter_proposal: "Calculate the required sample size only when the planning distance D is positive. For D at or below zero, report that no finite sample-size target establishes non-inferiority under that planning alternative, separately from unresolved variance."
    severity: minor
  - issue: "The deployed-cost line extrapolates cancellation overrun measured at 8k tokens to other cutoffs and concurrent policies without validating that transfer."
    counter_proposal: "Label the extrapolated line as an 8k-overrun sensitivity, retain replay costs separately, and measure cancellation under the selected deployment configuration before claiming deployment costs."
    severity: minor
  - issue: "The discrimination table says only the late-completion validity hypothesis predicts declining validity, although constant per-step error accumulation can produce the same marginal association through longer proofs."
    counter_proposal: "State that the late-completion hypothesis directly predicts the contrast while constant-hazard accumulation can also produce it through inference-step exposure. Keep length adjustment descriptive and do not add annotation work to PREP."
    severity: minor
endorse: []
```