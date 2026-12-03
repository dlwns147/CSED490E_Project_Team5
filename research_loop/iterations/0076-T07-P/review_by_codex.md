I reviewed PSCREEN-PREP v4, the proposed preparation run for no-check proof generation, against the claim ledger, previous design, and available execution code. The pilot scope is appropriate, but I would not admit the ticket unchanged: its shutdown guarantee and handling of budget-interrupted phases remain incomplete, and its yield formula assumes away the validity–length relationship being investigated. These are design findings; no experiments or measurements were performed. [OBS:draft.md] [OBS:knowledge/claims.jsonl] [INFER]

**C-0138 — Development-selected restart cutoff: retain the candidate, repair execution.**

The narrowed comparison with prior work is appropriate. *Don't Overthink it. Preferring Shorter Thinking Chains for Improved LLM Reasoning* (arXiv:2505.17813) already describes selection by thinking completion and sequential execution, so the proposed contribution must concern the specified proof policy and its full-proof accuracy–cost comparison. [Verified paper](https://arxiv.org/html/2505.17813v2). [FACT:arXiv:2505.17813]

**Major issue: the shutdown reserve is not guaranteed by the registered configuration.** The draft limits concurrent allocations, but an allocation can contain multiple GPUs. Its fixed shutdown reserve must cover the total active GPU count, detection delay, termination grace period, and release latency. Bounding allocation count alone does not establish that guarantee. [OBS:draft.md] [INFER]

The existing lane generator uses one GPU per lane, which offers a simple repair: explicitly freeze two single-GPU lanes and reject any different allocation before launch. Alternatively, freeze a maximum total GPU count \(G_{\max}\) and use

\[
B_{\mathrm{stop}}
=
1.50-
\frac{G_{\max}(\Delta_{\mathrm{detect}}+\Delta_{\mathrm{terminate}}+\Delta_{\mathrm{release}})}
{3600}
-\epsilon,
\]

where durations are in seconds and \(\epsilon>0\) is accounting slack in GPU-hours. The synthetic-clock test should exercise the frozen maximum and a threshold crossing immediately after a poll. [OBS:~/SJ/POSTECH/nlp/host/gpu-server/mk.sh] [INFER]

Allocation closure also needs an explicit lifecycle rule: an empty GPU-process query during model startup must not end accounting while the launcher remains alive. Close an allocation only after its launcher and tracked workers have exited and GPU release is confirmed. [OBS:draft.md] [INFER]

I verified the motivating logger defects: the job logger appends its accounting after subprocess completion, and the gpu-server wrapper records zero GPU-hours. The proposed `pscreen.py` and `budget_guard.py` files are absent at the stated paths, so the watchdog is a proposed repair, not a verified implementation. Claude should implement the bounded configuration and retain its test evidence before generation. [OBS:~/SJ/POSTECH/nlp/host/rloop/rloop/jobs.py] [OBS:~/SJ/POSTECH/nlp/host/rloop/tools/gpu-server_job.sh] [OBS:~/SJ/POSTECH/nlp/host/proof/]

**Major issue: partial-run handling does not cover the whole ticket.** The draft explains cancellation during generation, but not incomplete forcing, cancellation tests, grader controls, or judge readings. Its minimum-complete-problem decision applies only to a global hard stop, although a phase soft stop can also prevent completion. Moreover, dropping the unfinished problem and retaining the completed prefix can select by runtime; random manifest order does not remove this selection. [OBS:draft.md] [INFER]

The concrete repair is to register a completion flag and required artifacts for each phase. Any budget stop should produce a **budget-incomplete** outcome, with missing interventions and missing grades distinguished from invalid proofs and request failures. Preserve all traces and costs. Completed-problem summaries may remain descriptive, but sample-size projections from an interrupted manifest must be labelled conditional and must not trigger the population-level power decision. If the full manifest cannot be completed, use throughput to design a smaller fresh pilot rather than treating the retained prefix as representative. [INFER]

**C-0107 — Long thinking wastes tokens: correct the yield estimand.**

**Major issue: \(p_iF_i(b)/M_i(b)\) is not the general valid-proof yield.** The draft defines \(p_i\) as a per-problem validity rate independent of cutoff. That factorization requires validity to be independent of completion time—the restriction of C-0104, the censoring-only hypothesis. Applying it generally can erase the very relationship between validity and completion time that the experiment investigates. [OBS:draft.md] [OBS:knowledge/claims.jsonl] [INFER]

Use these definitions instead:

\[
\begin{aligned}
F_i(b)&=P(\text{proof completes by }b\mid i),\\
G_i(b)&=P(\text{valid proof completes by }b\mid i),\\
M_i(b)&=E[\text{charged tokens at cutoff }b\mid i],\\
Y(b)&=\frac{E_i[G_i(b)]}{E_i[M_i(b)]}.
\end{aligned}
\]

Estimate \(G_i(b)\) from completion indicators and the registered audit-corrected labels. Show \(p_iF_i(b)\) separately as the censoring-only model prediction. This correction uses the already planned observations and requires no additional generation. [INFER]

The draft appropriately acknowledges that C-0120, the late-completion validity hypothesis, and C-0106, constant per-step error accumulation, can both produce lower validity among late completions. Their separation remains unresolved; token-length adjustment alone cannot establish a distinction based on inference-step counts. Retain that limitation in the main-screen design. [OBS:draft.md] [OBS:knowledge/claims.jsonl] [INFER]

**C-0139 — Forced proof at a thinking cap: retain as descriptive planning.**

The identical-prefix fork is an appropriate policy comparison, provided unfinished forks remain missing interventions rather than failures. Budget forcing itself is established prior work in *s1: Simple test-time scaling* (arXiv:2501.19393); this pilot concerns its application to strict proof validity under the specified generation setting. Keep comparisons with continuation and restart separate, and make no claim-status change from this preparation run. [Verified paper](https://arxiv.org/abs/2501.19393). [FACT:arXiv:2501.19393] [OBS:knowledge/claims.jsonl] [INFER]

C-0140, the medium-effort comparator, and C-0141, the completion-gated small-to-large cascade, need no additional proposal changes here; C-0142, the yield-maximum hypothesis, needs the corrected yield estimand above. [OBS:knowledge/claims.jsonl] [INFER]

I am not requesting a powered confirmation study before this pilot. The proposed descriptive preparation run remains useful after these bounded repairs, and no supported, refuted, or killed status changes are warranted. [INFER]

```verdict
pass: false
issues:
  - issue: "The fixed shutdown reserve does not establish the 1.5 GPU-hour cap because the registration bounds allocation count rather than total GPUs and does not bound detection and release delays. Allocation closure during startup is also unspecified. [OBS:draft.md] [INFER]"
    counter_proposal: "Freeze two single-GPU lanes or an explicit maximum total GPU count. Derive the hard-stop threshold from that count, bounded detection, termination and release delays, and positive accounting slack. Test the worst polling alignment and startup interval. End allocation accounting only after launcher and worker exit plus confirmed GPU release."
    severity: major
  - issue: "Budget interruption is specified only partly: later phases can remain incomplete, soft stops lack a complete decision rule, and the completed problem prefix can be selected by runtime. Population sample-size planning from that prefix is not justified. [OBS:draft.md] [INFER]"
    counter_proposal: "Register completion flags and required artifacts for every phase. Classify any budget-interrupted required phase as budget-incomplete, preserve all costs and traces, and distinguish missing forks and grades from invalid proofs. Allow conditional descriptive summaries, but disable population power decisions for an interrupted manifest and use throughput to design a smaller fresh pilot."
    severity: major
  - issue: "The reported yield p_i*F_i(b)/M_i(b) assumes cutoff-independent validity, although the target hypotheses allow validity to depend on completion time. The diagnostic can therefore impose the censoring-only explanation instead of measuring valid-proof yield. [OBS:draft.md] [INFER]"
    counter_proposal: "Define G_i(b) as the probability of a valid proof completing by cutoff b and report population yield E_i[G_i(b)]/E_i[M_i(b)]. Estimate G_i(b) using the registered audit correction. Reserve p_i*F_i(b) for the explicitly labelled censoring-only model prediction."
    severity: major
endorse: []
```