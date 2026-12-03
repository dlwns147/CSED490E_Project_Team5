The fresh-bank approach is useful, but I would not admit this design to the experiment queue as written. The principal blockers are an impossible comparison with capped single-attempt generation, changes to runner and baseline semantics, and contradictory statistical decision rules. These findings come from reading the draft, project records and implementation; I performed no experiments or new measurements. [OBS:draft.md] [INFER]

**C-0117 — Baseline mixtures explain the apparent frontier gain**

**1. The method claim contains an impossible cost requirement.** C-0146 (cross-fitted cutoff restart with answer fallback) requires higher accuracy at no greater cost than capped ONE, while the draft defines capped ONE using the same first-attempt cutoff. A restart policy pays for precisely that first attempt plus an additional attempt whenever the first does not submit. [OBS:knowledge/claims.jsonl] [OBS:draft.md]

Let \(S_{1,\tau}\) indicate submission before the cutoff, and let \(K_2\) denote the fully charged second-attempt cost. Then, under the shared first-attempt execution,
\[
K_{\mathrm{RESTART}(\tau)}-K_{\mathrm{CAP\text{-}ONE}(\tau)}
=
E[(1-S_{1,\tau})K_2]\geq 0.
\]
The inequality is strict whenever a second attempt incurs positive cost. Thus, same-cutoff capped ONE is an acquisition-value control, not a comparator the method can dominate on tokens. [INFER]

**Counter-proposal:** revise C-0146 to require dominance over termination-triggered RESTART with identical fallback, and a positive gap against the matched-cost baseline frontier. Against same-cutoff capped ONE, report incremental accuracy, tokens and \(U=100\,acc-0.5\,ktok\); require positive incremental utility if buying the second attempt is claimed to pay. [INFER]

**2. Named baseline definitions do not match their implementations.** The inspected `gate_nc.py` buys another attempt solely when the first attempt exceeds the token threshold, and selects the shorter attempt without requiring submission. The draft adds a non-submission trigger and submission-based selection. The inspected `restart_confirm.py` implements ASC-2 (agreement-stopping sampling) by taking the last nonempty answer after disagreement, whereas the draft specifies plurality with first-nonempty fallback. These changes can alter the measured frontier. [OBS:~/SJ/POSTECH/nlp/poc/gate_nc.py] [OBS:~/SJ/POSTECH/nlp/poc/restart_confirm.py] [OBS:draft.md]

**Counter-proposal:** freeze a policy specification with acquisition, selection, fallback, ties, tuning grid and implementation revision for every arm. Preserve the existing definitions under their existing names; label modified policies separately. Freeze the Progressive-Hint Prompting implementation before admission, and report an explicitly incomplete panel if a required baseline cannot run. [INFER]

The literature supports replay-based baseline evaluation under explicit execution assumptions: *Don’t Overthink it. Preferring Shorter Thinking Chains for Improved LLM Reasoning* defines parallel cancellation under a fixed decoding-speed convention; *Deep Think with Confidence* evaluates online stopping from pregenerated traces. These precedents support the bank approach but do not establish the draft’s tool-integrated cancellation semantics. [FACT:arXiv:2505.17813] [FACT:arXiv:2508.15260] [Sources: short-m@k](https://arxiv.org/html/2505.17813v1), [DeepConf](https://arxiv.org/html/2508.15260v1). [INFER]

**3. The planning precision is not established for the proposed endpoints.** The previous synthesis explicitly identifies the historical 1.6-percentage-point minimum detectable effect (MDE) as belonging to RESTART versus ONE. The draft assigns approximately the same value to restart at 16,000 versus 38,000 tokens without supplying the relevant paired variance. Its 1.15-thousand-token estimate likewise lacks a derivation, and the frontier multiplier is explicitly speculative. [OBS:prev/synthesis.md] [OBS:draft.md]

**Counter-proposal:** label these endpoint precisions unknown. Have Claude calculate accuracy, token and utility precision separately from fresh calibration clusters, and obtain frontier uncertainty by repeating the entire selection procedure. For MathConstruct, use source-problem clusters rather than treating instances as independent. The matched-accuracy token gap also needs its own uncertainty calculation; changing axes does not establish better power. [INFER]

A token-only precision gate cannot establish maintained accuracy. If the accuracy endpoint remains underpowered, report the pilot trade-off descriptively and make no efficacy decision; a later confirmation should use a prespecified accuracy noninferiority margin alongside token reduction. [INFER]

**C-0113 — Within-problem submission hazard declines**

**4. The statistical test does not establish the mechanism still present in the claim.** The draft correctly acknowledges that fixed fast/slow attempt types can produce a declining within-problem submission hazard. Nevertheless, C-0113’s statement still attributes the decline to “attempt-level runaway,” and the decision table permits supporting that claim. A note restricting interpretation does not repair the statement itself. [OBS:draft.md] [OBS:knowledge/claims.jsonl]

**Counter-proposal:** retain the mechanism claim as hypothesized. Either revise its statement to the narrower observable hazard restriction or record the hazard result as a descriptive observation. Define the endpoint as submission probability conditional on still running, distinguish competing terminations from administrative censoring, and validate the estimator under the actual stopping process before relying on its intervals. [INFER]

**C-0114 — Problem heterogeneity explains pooled hazard**

**5. The two hazard decision rules overlap.** A sufficiently precise negative within-problem slope can have its entire confidence interval both below zero and inside the draft’s equivalence band. The decision table would then support and refute both C-0113 and C-0114 through different rows. Moreover, approximate equivalence does not establish the exact zero slope in C-0114’s statement. [OBS:draft.md] [INFER]

**Counter-proposal:** report two separate properties: the slope’s sign and whether its magnitude is practically negligible. A small negative slope may satisfy both properties without contradiction. Describe a negative pooled slope plus a negligible within-problem slope as compatible with composition dominating the pooled pattern, not proof of constant hazards. Keep the proposed common-population decomposition, but report its uncertainty and the excluded population explicitly. [INFER]

**Execution, evaluation and decision fixes**

**6. Chunk continuation changes more than request length unless the runner is repaired explicitly.** The inspected runner stops immediately on `finish_reason="length"` and parses tool headers, code and final-channel text from the latest response. Simply appending token IDs can leave the next response containing only a message suffix. Separately, tool timeouts and crashes currently return observations and allow the attempt to continue; the draft makes them attempt terminations. That changes the termination distribution central to C-0145 (early unsubmitted stops make cutoffs irrelevant). [OBS:~/SJ/POSTECH/nlp/poc/tir_submit.py] [OBS:~/SJ/POSTECH/nlp/poc/tir_native.py] [OBS:draft.md]

**Counter-proposal:** specify a persistent message buffer across chunks, preserve tool-call and nudge counters, and freeze timeout/crash behavior independently of chunking. Test split headers, code, final answers, submission exactly at a cutoff, and context exhaustion. Either implement live cancellation for confidence-based stopping and parallel sampling, or charge through the next boundary where the implemented controller can actually stop. Exact token cancellation must not be assumed from post-hoc truncation. [INFER]

The supplied design contains future dry-run steps rather than completed artifacts. Claude should implement and perform the bounded dry run first, supplying the runner revision, command, fixtures, request accounting and throughput projection for review. If the orchestration system cannot dispatch that preparatory work, record that operational block explicitly; do not describe the full pilot as already executable or queued. [OBS:draft.md] [INFER]

**7. The pilot decision table permits forbidden and overbroad claim changes.** It proposes supporting or refuting several hypotheses even though the pilot framework permits no claim promotions and the draft calls all intervals exploratory. It also parks the entire cutoff method after equivalence of only the 16,000- and 38,000-token settings, although the method searches other cutoffs. A resolved negative token difference can also remain inside the practical-equivalence band, so its sign alone cannot refute cutoff irrelevance. [OBS:draft.md] [OBS:CHARTER.md] [INFER]

**Counter-proposal:** replace every pilot claim-status transition with “none.” Use results only to prioritize confirmation or redesign. Restrict negative conclusions to the evaluated contrast; retain the remaining cutoff class unless a simultaneous comparison covers that class. [INFER]

**8. C-0118 — evaluation or accounting artifacts explain apparent utility gain — needs a quantitative audit procedure.** Sampling correctness disagreements and accepted answers can reveal defects, but the draft supplies no sampling weights or uncertainty calculation for a population correction. In addition, its reused boxed-answer reader has limited nesting support, which can change agreement decisions and therefore acquired tokens, not merely final scores. [OBS:draft.md] [OBS:~/SJ/POSTECH/nlp/poc/run_compute.py]

**Counter-proposal:** freeze extraction fixtures before generation and coordinate reader choices with thread T08, which owns reader-dependent policy behavior. Specify audit strata and selection probabilities, then propagate uncertainty in the differential grading correction. If the audit finds a reader defect that changes acquisition or hints, recompute the affected policy where valid or regenerate prompt-dependent branches; rescoring final answers alone is insufficient. Keep historical artifact attribution unresolved. [INFER]

```verdict
pass: false
issues:
  - issue: "C-0146 requires token dominance over same-cutoff capped ONE, although restart adds a nonnegative second-attempt cost to the identical first attempt. [INFER]"
    counter_proposal: "Revise C-0146 to target dominance over identical-fallback termination RESTART and superiority over the matched-cost baseline frontier. Treat capped ONE as an acquisition-value control and report incremental accuracy, tokens and utility."
    severity: major
  - issue: "The draft changes GATE-SHORT and ASC-2 behavior while naming the existing implementations as their definitions, leaving the baseline frontier ambiguous. [OBS:draft.md]"
    counter_proposal: "Freeze executable acquisition, selection, fallback, tie and tuning rules for every baseline. Preserve existing definitions under existing names, label modifications separately, and identify the PHP implementation before admission."
    severity: major
  - issue: "The proposed accuracy and token MDEs lack endpoint-specific evidence, and a token-only gate cannot establish maintained accuracy. [OBS:draft.md]"
    counter_proposal: "Mark planning precision unknown until Claude computes the actual paired endpoints from fresh calibration clusters. Keep underpowered pilot outcomes descriptive, and require an accuracy margin plus token reduction for later confirmation."
    severity: major
  - issue: "A declining submission hazard cannot establish the attempt-level runaway mechanism retained in C-0113's statement. [OBS:knowledge/claims.jsonl]"
    counter_proposal: "Leave the mechanism hypothesis unresolved, narrow any descriptive claim to the observable hazard restriction, and validate the estimator with the registered competing-termination process."
    severity: major
  - issue: "The hazard decision rules can simultaneously classify a small negative slope as declining and equivalent to zero, producing contradictory support and refutation decisions. [INFER]"
    counter_proposal: "Report statistical sign and practical equivalence separately. Describe a negligible within-problem slope with a negative pooled slope as compatible with composition dominance, without asserting exact constant hazards."
    severity: major
  - issue: "Chunk continuation lacks complete parser-state semantics, tool-error behavior changes the target process, and exact cancellation costs are not tied to an implemented controller. Completed dry-run evidence is not supplied. [OBS:draft.md]"
    counter_proposal: "Have Claude implement persistent message buffering, freeze error and boundary semantics, validate parser and accounting fixtures, and charge stopping at executable boundaries. Supply bounded dry-run artifacts before admitting the full pilot."
    severity: major
  - issue: "The exploratory pilot permits hypothesis promotions and refutations, and a single cutoff contrast is used to dismiss a broader policy class. [OBS:draft.md]"
    counter_proposal: "Set every pilot claim-status transition to none. Use results to prioritize confirmation, and restrict conclusions to the tested contrast unless simultaneous evidence covers the full cutoff class."
    severity: major
  - issue: "The grading audit does not identify a population-level differential correction, and reader errors can change policy actions as well as scores. [OBS:draft.md]"
    counter_proposal: "Freeze extraction fixtures with thread T08, specify audit sampling probabilities and correction uncertainty, and reevaluate policy decisions affected by reader defects before attributing gains or interpreting C-0118."
    severity: major
endorse: []
```