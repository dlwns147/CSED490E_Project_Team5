I reviewed the two focus questions, the newer training design, retained calibration records, and the closest literature. The output-size question remains worth testing, but larger required answers alone do not imply that shortness becomes harmful. The shuffled-training control is already present in the training thread’s draft, so it needs execution and interpretation rather than another research thread; neither question is empirically resolved. [OBS:knowledge/claims.jsonl] [OBS:~/SJ/POSTECH/nlp/host/rloop/iterations/0062-T06-D/synthesis.md] [INFER]

## Analysis

No search lens was specified in Run info. I used assumption mining, concentrating on whether length measures expendable reasoning and whether reward-specific effects are identifiable. This was a read-only review: no experiments, labels, extraction, or new measurements.

### 1. C-0122 — Does required construction size change shortness alignment?

**Kind: question; Part B, with implications for Part A.**

**Problem statement.** Among normally completed MathConstruct attempts, does the within-problem relationship between shorter output and correctness weaken or reverse as the task’s required construction grows?

**Evidence.** The historical evidence concerns shorter-attempt discrimination on pooled MathConstruct problems, not a specification-defined output-size contrast. That distinction remains unresolved in the supplied ledger. [OBS:knowledge/claims.jsonl]

The verified paper [*MathConstruct: Challenging LLM Reasoning with Constructive Proofs*, arXiv:2502.10197](https://arxiv.org/html/2502.10197v3) provides concrete grounds for investigating the question: tasks include parameterized matrices, lists, and multiple constructions, with explicit output formats. This establishes that construction size is meaningful, but does not establish its distribution in our selected evaluation panel. [FACT:arXiv:2502.10197]

E-0102, the fresh Qwen3-4B capability and reward screen, separates completion states and records a completed-pair diagnostic. Its retained, unaudited calibration contains eight generation seeds on each of ten development problems from nine source clusters, with only two problems exhibiting mixed correctness. These records do not establish adequate information for an additional size interaction. [OBS:~/SJ/POSTECH/nlp/host/rloop/experiments/E-0102/results/calibration.json]

**The cheapest trivial explanation must be excluded first.** Let total generated length on problem \(i\) be

\[
L_{ij}=b_i+V_{ij},
\]

where \(b_i\) is a fixed output requirement and \(V_{ij}\) is attempt-varying length. Adding \(b_i\) changes neither within-problem length ranks nor within-problem length–correctness covariance. Therefore, a larger fixed answer requirement alone cannot explain a reversal; it would require changes in attempt-varying reasoning, construction completeness, representation, or their relationship to correctness. This is an algebraic restriction, not an empirical mechanism claim. [INFER]

Similarly, if \(L=T+O\), with \(T\) thinking tokens and \(O\) submitted-answer tokens,

\[
\operatorname{Cov}(Y,L\mid i,F=1)
=
\operatorname{Cov}(Y,T\mid i,F=1)
+
\operatorname{Cov}(Y,O\mid i,F=1),
\]

where \(Y\) denotes correctness and \(F=1\) denotes normal completion with a parsable answer. This decomposition motivates distinguishing the two lengths; it does not make covariance interchangeable with the shorter-is-correct ranking statistic. [INFER]

**Scientific significance.** The question tests when generation length can serve as a correctness-related training signal without labels. A resolved interaction would delimit that signal’s applicability; it would not, by itself, demonstrate that reinforcement learning improves or harms accuracy. [INFER]

**Fundamental versus engineering.** A residual interaction under valid specifications and grading would concern the statistical meaning of the reward. An interaction caused by parser errors or inconsistent acceptance of abbreviated objects would instead be an evaluation defect. [INFER]

**Closest existing work.** [*ShorterBetter: Guiding Reasoning Models to Find Optimal Inference Length for Efficient Reasoning*, arXiv:2504.21370](https://arxiv.org/html/2504.21370v4) anchors its length target to the shortest **correct** sampled response. Its correctness-conditioned reward does not establish that a label-free shortness reward remains aligned on explicit construction tasks. The benchmark paper establishes task structure, while ShorterBetter addresses efficient reasoning with correctness feedback; neither verified result settles this particular interaction. [FACT:arXiv:2504.21370] [INFER]

**What would make this a non-problem?**

- The frozen task specifications provide no defensible output-size contrast distinct from completion or family membership.
- An adequately precise interval excludes the existing practical interaction magnitude of 0.10 in shorter-is-correct probability.
- The apparent interaction disappears after correcting grading or specification defects. [INFER]

A reference solution’s length is not a lower bound on every valid solution. Comparisons across parameter values can also change mathematical difficulty, so even a within-family size association would not automatically identify a causal effect of serialization burden. [INFER]

**Cheapest establishing experiment.** Claude first verifies specification-based size strata without using outcomes. If E-0102’s fresh, fully logged panel covers those strata, the incremental generation cost is **0 GPU-hours**; Claude can assess the interaction without another rollout bank. Additional generation is justified only after endpoint-specific precision planning. E-0102’s existing **2–4 GPU-hour** estimate is a reference for a whole screen, not a validated estimate for this interaction. [OBS:~/SJ/POSTECH/nlp/host/rloop/experiments/E-0102/prereg.md] [INFER]

### 2. C-0123 — Can training gains be attributed to shortness?

**Kind: question; Part B; already incorporated into thread T06’s training design.**

**Problem statement.** Does associating higher reward with shorter completed trajectories change the trained model’s accuracy and cost beyond a matched control that preserves completion incentives but shuffles shortness scores?

**What changed since the previous scan.** The earlier synthesis requested this control. The newer T06 draft already includes a within-finisher shuffled-shortness arm alongside the intended reward. Its final review remains negative because of unresolved population definitions, mathematical predictions, power, and execution readiness. Thus, “the control is missing” is stale; “the controlled training effect is unknown” remains accurate. [OBS:prev/synthesis.md] [OBS:~/SJ/POSTECH/nlp/host/rloop/iterations/0062-T06-D/synthesis.md] [OBS:~/SJ/POSTECH/nlp/host/rloop/iterations/0062-T06-D/review_final.md]

**Scientific significance and closest work.** [*Spurious Rewards: Rethinking Training Signals in RLVR*, arXiv:2506.10947](https://arxiv.org/abs/2506.10947) reports model-dependent gains under uninformative rewards and identifies clipping bias as an explanation. [*Exploration vs Exploitation: Rethinking RLVR through Clipping, Entropy, and Spurious Reward*, arXiv:2512.16912](https://arxiv.org/abs/2512.16912) connects spurious rewards to entropy reduction while arguing that entropy reduction alone is insufficient. These results motivate the control, but do not predict its outcome on Qwen3-4B construction tasks. [FACT:arXiv:2506.10947] [FACT:arXiv:2512.16912] [INFER]

This is an attribution problem rather than a new method opportunity: a useful accuracy–cost improvement can remain real even if its proposed reward mechanism is unsupported. [INFER]

**The controls answer different questions.** For reward \(R=FS\), where \(F\) indicates completion and \(S\) scores shortness:

- Shuffling \(S\) within completion strata preserves their reward distributions while removing the within-stratum score–trajectory association in expectation.
- Shuffling complete rewards across all attempts within a problem also disrupts their association with completion.

The latter addresses C-0128, the existing hypothesis about reward-independent token changes; it is not interchangeable with the completion-preserving control. Neither permutation guarantees unchanged optimizer dynamics. [OBS:knowledge/claims.jsonl] [INFER]

**The current falsifier needs correction.** Overlapping separate confidence intervals do not establish equivalent effects or reward-independent drift. The relevant quantities are direct matched contrasts,

\[
\Delta A=A_{\mathrm{short}}-A_{\mathrm{shuffle}},
\qquad
\Delta K=K_{\mathrm{short}}-K_{\mathrm{shuffle}},
\qquad
\Delta U=100\Delta A-0.5\Delta K,
\]

with \(K\) measured in thousands of fully charged tokens. An unresolved contrast is imprecise; equivalence requires a direct interval within a prespecified practical band. [INFER]

**Fundamental versus engineering.** Attribution under shared-parameter optimization is scientifically substantive. Matching checkpoints, update schedules, accounting, and evaluation populations is an experimental requirement for answering it. [INFER]

**What would make the concern a non-problem?** A valid matched training comparison could establish a beneficial shortness-specific contrast on the declared population. Conversely, practical equivalence would undermine a claimed material incremental benefit while leaving any overall training gain intact. [INFER]

**Cheapest establishing experiment.** Use the already drafted T06 comparison rather than create another experiment. Consolidating the requirement costs **0 GPU-hours**. Actual training cost remains unvalidated: the draft has a **16 GPU-hour ceiling**, but its review explicitly does not establish that the required comparison fits. Independent training repetitions and fresh matched evaluation are necessary; rescoring frozen rollouts cannot answer the training question. [OBS:~/SJ/POSTECH/nlp/host/rloop/iterations/0062-T06-D/synthesis.md] [OBS:~/SJ/POSTECH/nlp/host/rloop/iterations/0062-T06-D/review_final.md]

### New Euler evidence and ownership

C-0143, the unaudited Euler restart record, retains unequal fallback handling and omitted failed-attempt costs. These concerns are already covered by T05’s frontier and accounting questions and its newer cutoff hypotheses; they do not justify another scout problem. [OBS:knowledge/claims.jsonl]

E-0049, the historical stored-Euler failure diagnostic, remains infeasible for its registered identification endpoints. I do not revive that diagnostic or any graveyard direction. Part P, the proof-generation track, has no new finding from this scan. [OBS:experiment/audit_codex.md] [OBS:knowledge/graveyard.jsonl]

## Open questions

1. **Does the actual MathConstruct development panel contain a defensible size contrast?** The cheapest check is Claude’s specification review; the published benchmark examples establish plausibility, not panel coverage. [INFER]
2. **Can the size interaction be resolved?** Its minimum detectable effect must be computed for its own source-problem-clustered contrast. E-0102’s covariance power calculation cannot be transferred to a size interaction or a training effect. [INFER]
3. **Can the matched training comparison fit its budget?** The retained T06 review leaves this unresolved. A costed engineering dry run and a complete precision calculation are the cheapest checks. [OBS:~/SJ/POSTECH/nlp/host/rloop/iterations/0062-T06-D/review_final.md]

Before a substantive run, Claude must report \(\mathrm{MDE}\approx2.80s_D/\sqrt n\) for each relevant endpoint, with source-problem clustering and training-run variability where applicable. No new MDE has been computed here. Accuracy, fully charged tokens, utility, and active-parameter tokens must accompany any eventual method comparison; finish reasons, truncation, token probabilities, failure kinds, and execution provenance remain necessary for interpreting it. [INFER]

## Ranked shortlist

1. **C-0122 — Construction-size dependence of shortness alignment.** This has the best immediate information-to-cost ratio because a specification review can cheaply eliminate an unsupported premise, and existing fresh generation may suffice.
2. **C-0123 — Reward-specific training attribution.** This has broader implications for Part B, but the decisive experiment is more expensive and already belongs to T06.

This ordering is qualitative: neither the probability of an interaction nor the training cost is established. The first question receives priority for the scout’s next step, not because its scientific importance is necessarily greater. No new claim identifiers or research threads are warranted. [INFER]

## Knowledge updates

The proposed updates retain both questions as open and correct their scope; they do not promote empirical claims.

```claims-jsonl
{"op":"update","id":"C-0122","status":"open","notes":"Iteration 67 verifies MathConstruct's explicit construction formats and ShorterBetter's correctness-conditioned length target. A fixed problem-specific output-length offset cannot change within-problem length ranks, so larger required objects alone do not imply reversal. Claude should first verify specification-defined size strata on the actual development panel, then test the interaction on fresh fully logged attempts with thinking and submitted-answer lengths distinguished. Reference-solution length is not a lower bound on valid output length, and size-dependent difficulty remains a confounder.","source":"A"}
{"op":"update","id":"C-0123","status":"open","statement":"For no-check Qwen3-4B training on MathConstruct, the incremental effect of associating reward with shorter completed trajectories on held-out accuracy and fully charged token cost remains unknown relative to matched training that preserves completion-stratum reward distributions while shuffling shortness scores.","predictions":["Matched intended-reward and completion-preserving shuffled-reward training must estimate direct accuracy, fully charged token and utility contrasts over a common evaluation population, with independent training repetitions; no effect direction is established by the present evidence."],"falsified_by":"A claimed material beneficial effect of the shortness-reward association is contradicted when an adequately precise direct intended-minus-shuffled contrast excludes the prespecified benefit or establishes practical equivalence within prespecified margins; overlapping separate confidence intervals do not establish equivalence or reward-independent drift.","notes":"Iteration 67 finds the within-finisher shuffled arm already present in the iteration-62 T06 draft, whose final review remains negative. Keep execution and design repair in T06 rather than open a duplicate thread. The complete within-problem reward shuffle in C-0128 addresses a different question because the completion-preserving shuffle retains completion incentives.","source":"A"}
```

```refs-jsonl
{"id":"arXiv:2502.10197","title":"MathConstruct: Challenging LLM Reasoning with Constructive Proofs"}
{"id":"arXiv:2504.21370","title":"ShorterBetter: Guiding Reasoning Models to Find Optimal Inference Length for Efficient Reasoning"}
{"id":"arXiv:2506.10947","title":"Spurious Rewards: Rethinking Training Signals in RLVR"}
{"id":"arXiv:2512.16912","title":"Exploration vs Exploitation: Rethinking RLVR through Clipping, Entropy, and Spurious Reward"}
```

```matrix-csv
arXiv:2502.10197,"MathConstruct: Challenging LLM Reasoning with Constructive Proofs","Parameterized constructive mathematics","Explicit object formats and offline verification","Evaluate construction correctness across variations","Verified paper; task and parser sections inspected","Published examples do not establish our panel's size interaction","Supports the specification prerequisite for C-0122"
arXiv:2504.21370,"ShorterBetter: Guiding Reasoning Models to Find Optimal Inference Length for Efficient Reasoning","Efficient reasoning through reinforcement learning","Correctness feedback identifies the shortest correct sampled response","Correctness-conditioned adaptive length target","Verified abstract and method sections","Does not establish label-free shortness alignment on construction tasks","Closest efficiency-training comparison for C-0122"
arXiv:2506.10947,"Spurious Rewards: Rethinking Training Signals in RLVR","Mathematical reinforcement learning with spurious rewards","Effects depend on model and optimization","Clipping bias can amplify prior behaviors","Verified abstract","Results do not determine Qwen3-4B construction-task outcomes","Motivates direct trained-control contrasts for C-0123"
arXiv:2512.16912,"Exploration vs Exploitation: Rethinking RLVR through Clipping, Entropy, and Spurious Reward","Reinforcement learning with spurious rewards","Clipping and reward alignment affect performance","Entropy reduction under clipping; reward-misalignment explanation","Verified abstract","Entropy reduction alone is insufficient; project transfer untested","Qualifies attribution claims in C-0123"
```

~~~brief
**What changed.** We narrowed the output-size question and confirmed that the shuffled-training control already exists in the training draft.

**Question.** Does shortness remain a useful signal when valid answers require larger constructions, and can training gains be attributed specifically to rewarding shortness?

**Result.** C-0122 (construction-size dependence of shortness alignment) remains open. A larger fixed answer requirement cannot itself reverse rankings within one problem; any reversal must involve attempt-varying behavior. C-0123 (shortness-specific training attribution) stays with the existing training thread rather than becoming another experiment.

**Why we think so.** Verified papers establish explicit construction formats, correctness-conditioned length training, and model-dependent effects of spurious rewards. The mathematical restriction is reasoning only. The retained training draft includes the required shuffled control, but its review remains unresolved.

**What would prove it wrong.** No defensible size contrast, or a precise result excluding meaningful size dependence, would remove the first concern. Direct matched training contrasts can resolve the second; overlapping confidence intervals cannot.

**Disagreements.** No second-model review of this scan is available.

**Next.** We do not know yet whether the selected problems support the size comparison. Claude should check their specifications first: 0 GPU-hours. Additional generation or training needs its own validated precision and cost estimate.
~~~

The next stage should formalize competing explanations for the construction-size question without duplicating T06’s training design. Calibration is recorded as passed, and this scout thread has no pending experiment requiring analysis. [OBS:STATE.yaml]

```vote
next: P
focus: [C-0122]
reason: "Develop competing explanations for construction-size dependence of shortness alignment after a zero-GPU specification check; leave the already drafted shuffled-training comparison with the Part B training thread."
est_cost_gpu_h: 0
unresolved_fatal: []
kill: []
park: []
kill_direction: false
exploration_exception: false
calibration_passed: null
split: []
priority: normal
escalate: false
escalate_reason: ""
```