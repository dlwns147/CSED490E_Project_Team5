# Synthesis — Iteration 11, S2 problem discovery

The candidates identify a defensible Euler question: whether information available before purchasing another attempt can recover some of the apparent hindsight opportunity. They also retain evaluation validity and hinted generation as separate uncertainties; neither establishes that useful no-check selection is impossible. The reviews disagree about two proposed diagnostics, so their conclusions remain unresolved and are excluded from the accepted findings. No measurements were performed in this synthesis. [OBS:candidates/A.md] [OBS:candidates/B.md] [OBS:reviews/R1.md] [OBS:reviews/R2.md]

## 1. Convergent

### Hindsight opportunity does not establish achievable improvement

Both candidates distinguish oracle opportunity from a policy that must decide using available information. C-0042 (audited stored hindsight headroom) establishes opportunity under recorded labels and costs, whereas C-0058 (the audited GATE-SHORT result) records that the token gate improves the reported MathConstruct trade-off but selects the one-attempt baseline on Euler and OR. Agreement between candidates adds no evidence to those records. [OBS:knowledge/claims.jsonl]

The Euler comparison from E-0047 (stored evaluation of a token gate with a shorter-attempt selector) makes the distinction concrete. The following values cover 170 problems with rotations of stored seeds 1–6, not independent population replications. [OBS:candidates/A.md]

| Arm | Accuracy | Mean recorded tokens | Recorded utility |
|---|---:|---:|---:|
| ONE: retain the first attempt | 51.5% | 10.50k | 46.22 |
| Always purchase another attempt and retain the shorter | 52.0% | 21.00k | 41.46 |
| GATE-NC: purchase using the learned token threshold | 51.5% | 10.50k | 46.22 |
| ASC-2: agreement-based continuation | 54.8% | 27.20k | 41.21 |
| Hindsight purchase decision with the shorter selector | 55.5% | 10.92k | 50.03 |

Here \(U=100\,\mathrm{accuracy}-0.5\,\mathrm{ktokens}\). The hindsight arm uses future outcomes when deciding whether to purchase another attempt; it is not an implementable baseline. Full-cost reconciliation remains a prerequisite for interpreting the recorded opportunity. [OBS:candidates/A.md] [INFER]

A separate matched comparison uses base seed 5 and one stored Progressive-Hint Prompting (PHP) run. GATE-NC achieves 51.8% accuracy at 9.99k tokens versus PHP’s 59.4% at 23.54k; the reported paired accuracy difference is −7.65 percentage points, with a 95% interval of [−12.35, −3.53]. These are different accuracy–cost operating points, not evidence that PHP Pareto-dominates GATE-NC. [OBS:candidates/A.md] [OBS:reviews/R2.md]

### Evaluation validity precedes mechanism attribution

Both candidates retain C-0048 (grading and omitted costs can distort apparent headroom). Historical defects motivate an audit, but do not establish defects in the current Euler comparison or their signed effect on utility. In particular, the historical OR sample of selected old-grader errors cannot supply the defect probability among current correctness-discordant pairs—pairs where exactly one attempt is graded correct. [OBS:knowledge/claims.jsonl] [OBS:reviews/R1.md] [OBS:reviews/R2.md]

For a fixed policy \(\pi\) and baseline \(b\), candidate A preserves the accounting identity

\[
\Delta U_{\mathrm{recorded}}-\Delta U_{\mathrm{validated}}
=100E[e_\pi-e_b]+0.5E[m_\pi-m_b],
\]

where \(e\) is recorded minus validated correctness and \(m\) is omitted cost in thousands of tokens. Hindsight choices must also be recomputed after corrections; an unweighted defect percentage cannot determine the correction to headroom. [INFER]

The cheapest proposed check is a blinded audit of contributing rescues, harms and concordant controls, retaining inclusion probabilities and reconciling every charged stage. Claude would perform the labelling; generation cost is estimated at 0 GPU-hours, with review time additional. A small, bounded signed correction would weaken the evaluation-defect explanation. [OBS:candidates/A.md] [OBS:candidates/B.md] [INFER]

### Hinted generation requires a separate comparison

Both candidates retain the question of whether conditioning on earlier answers changes generated candidates or mainly changes the submitted answer. They do not share a defensible established mechanism: the reviews reject candidate B’s stronger assertion that wrong hints already beat independent resampling at matched cost. [OBS:reviews/R1.md] [OBS:reviews/R2.md]

C-0013 (the adoption-mixture evaluation) records failed calibration, and C-0014 (the hint-closeness intervention) records contrasts that did not separate. These findings leave the conditional-generation question open. [OBS:knowledge/claims.jsonl]

### Closest work limits novelty claims

The following papers were fetched in this synthesis:

- [*Deep Think with Confidence*, arXiv:2508.15260](https://arxiv.org/abs/2508.15260), uses internal confidence to filter reasoning traces during or after generation. [FACT:arXiv:2508.15260]
- [*Strategic Scaling of Test-Time Compute: A Bandit Learning Approach*, arXiv:2506.12721](https://arxiv.org/abs/2506.12721), studies adaptive allocation using estimated query difficulty and solvability. [FACT:arXiv:2506.12721]
- [*Large Language Monkeys: Scaling Inference Compute with Repeated Sampling*, arXiv:2407.21787](https://arxiv.org/abs/2407.21787), distinguishes growing candidate coverage from the limitations of selection without automatic verification. [FACT:arXiv:2407.21787]
- [*Progressive-Hint Prompting Improves Reasoning in Large Language Models*, arXiv:2304.09797](https://arxiv.org/abs/2304.09797), explicitly conditions later interactions on previous answers. [FACT:arXiv:2304.09797]
- [*Give Up to Get More: Priors, Not Policies, Govern Test-Time Compute Allocation*, arXiv:2611.06372](https://arxiv.org/abs/2611.06372), reports an adaptive allocation benefit using a verifier and an informative prior. That setting does not establish impossibility of trace-based selection without checking. [FACT:arXiv:2611.06372] [INFER]

These abstracts establish close prior art, not novelty of the proposed local questions. Full algorithm and feedback assumptions still require inspection before a novelty claim. [INFER]

## 2. Divergent

### A — Information timing with an implementable fixed selector

Candidate A sharpens C-0047 (information arriving too late for acquisition) and C-0057 (restricted acquisition value with a shorter-attempt selector). Let \(S=1\) when a fixed selector returns attempt 2, \(Y_j\) denote validated correctness, and \(K_2\) denote its fully charged cost in thousands of tokens. Then

\[
D=100S(Y_2-Y_1)-0.5K_2,\qquad
A_{F_1}=E[(E[D\mid F_1])_+]\leq E[D_+]=H.
\]

The identity assumes no additional gate cost; any such cost must be charged separately. A failed fitted gate does not upper-bound \(A_{F_1}\). [INFER]

The proposed diagnostic freezes CONF-TAIL, the terminal-confidence selector, on the stored Euler seed-16/17 panel and examines a first-attempt submitted/not-submitted partition: whether a final answer was submitted before deciding to buy another attempt. Its partition ceiling is the best acquisition value obtainable using only that grouping. A small ceiling would exclude useful acquisition through submission status alone, not all first-attempt information. [OBS:candidates/A.md] [OBS:reviews/R2.md]

C-0032 (pre-loop confidence and selection records) reports useful terminal-confidence discrimination but no established utility advantage over PROV2, the provenance-based baseline. Those records are not newly audited evidence. Protocol eligibility, lineage and recoverable confidence fields must be checked before using the panel. Estimated generation cost is 0 GPU-hours if the necessary records exist. [OBS:knowledge/claims.jsonl] [INFER]

### A — Uncertainty from learning the gate

Both reviews retain A’s observation that the reported GATE-NC bootstrap resamples previously computed cross-fitted outcomes without relearning thresholds. Consequently, its intervals do not directly quantify variability from relearning the gate; this does not itself invalidate the point estimates. The cheapest follow-up is a code review and a recorded uncertainty analysis matching the intended learning estimand, at 0 GPU-hours. [OBS:reviews/R1.md] [OBS:reviews/R2.md] [INFER]

### A — Independent-pool coverage does not bound conditional generation

For a selector restricted to existing candidates \(A_1,\ldots,A_K\),

\[
P(\text{selected answer correct})
\leq P(\exists j:A_j\text{ correct}).
\]

PHP can generate candidates from a different conditional distribution. An independent-pool ceiling therefore does not bound PHP without an additional coupling argument. This limits the scope of C-0046 (the independent-attempt acquisition model), rather than refuting that model under its stated assumptions. [INFER]

The cheapest screen examines stored base-seed-5/PHP trajectories and existing adoption annotations, separating newly generated correct candidates from extraction or adoption of existing answers. Its estimated generation cost is 0 GPU-hours. Missing matched counterfactual continuations would leave the causal effect unidentified. Neither G-0006 (failed adoption-only or closeness mechanisms) nor G-0007 (lossy hints and provenance-gated PHP) is revived. [OBS:candidates/A.md] [OBS:knowledge/graveyard.jsonl]

### B — Provenance censoring remains a secondary uncertainty

Candidate B retains C-0050 (execution support hidden by truncated logs). Absence of the submitted answer from a retained output prefix need not establish absence from the original execution output. This survives as a logging-validity question, not a renewed provenance-gated method. [OBS:knowledge/claims.jsonl] [OBS:reviews/R2.md]

The cheapest check is inspection of already available complete logs, at 0 GPU-hours. Stratifying provenance performance using a failure definition that itself includes provenance would manufacture part of the contrast; the proposed stratification needs repair before measurement. The earlier underpowered provenance-gated PHP result does not establish a universal ceiling for provenance-based decisions. [OBS:reviews/R2.md] [INFER]

## 3. Conflicts

The synthesis records these disagreements without choosing a winner by argument.

| Conflict | Positions retained | Cheapest resolving action and estimated cost |
|---|---|---|
| **Does matching an independence-null headroom prediction identify “sampling luck”?** | B proposes this interpretation. A limits conclusions to declared information sets. R1 favors a corrected version; R2 rejects the test’s identifiability and its purchase-cost mismatch. | Claude should test known-answer populations with the same correctness distribution but different trace informativeness, using the exact recorded acquisition payoff. **0 GPU-hours; CPU duration not established.** |
| **Do wrong hints already establish a conditional-generation advantage?** | B treats the advantage as observed; A and both reviews say the matched contrast remains unmeasured. | Inspect stored PHP trajectories, prior annotations and comparator eligibility; measure a matched contrast only if identifiable. **0 GPU-hours initially.** B’s proposed **6–10 GPU-hour** fallback lacks verified throughput and power. |
| **Does discordance mass explain the MathConstruct bottleneck?** | B and R1 use \(100\pi(2r-1)-c\), defining \(\pi=P(Y_1\ne Y_2)\). R2 gives \(100\pi(r-\tfrac12)-c\) under symmetric orientations and flags incompatible weighting of \(r\). | Claude should run a known-answer accounting check enumerating correctness orientations and selector outcomes, then reconcile population weights. **0 GPU-hours; a small CPU check.** The numerical break-even and bottleneck conclusion remain unaccepted. |
| **Which diagnostic deserves first priority?** | R1 prefers B’s corrected null and discordance checks; R2 prefers A’s restricted acquisition-information diagnostic. | Resolve the accounting and identifiability checks above before assigning either disputed diagnostic execution priority. **0 GPU-hours.** |

These conflicts are documented in the candidates and blind reviews; none is settled by reviewer preference. [OBS:candidates/A.md] [OBS:candidates/B.md] [OBS:reviews/R1.md] [OBS:reviews/R2.md]

## 4. Dropped

- **“Every implementable Euler signal is near chance.”** Both reviews reject this overgeneralization. E-0040 (stored trace discrimination) includes reported Euler point estimates of 0.66 for normal completion and 0.62 for execution provenance; the ledger nevertheless retains imprecision for its scoped Euler hypothesis test. Neither universal absence nor confirmed broad discrimination follows. [OBS:reviews/R1.md] [OBS:knowledge/claims.jsonl]
- **The independence-null decision rule that would declare the Euler directive a pursuit of luck.** This is excluded pending the conflict check because R2 identifies a fatal identifiability problem and mismatched acquisition accounting. The broader oracle-versus-achievable question survives. [OBS:reviews/R2.md]
- **Wrong-hint superiority as an established premise, and a zero-containing interval as proof of no conditioning effect.** The premise exceeds the audited evidence; the proposed null interpretation confuses imprecision with equivalence. The conditional-generation question survives. [OBS:reviews/R1.md] [OBS:reviews/R2.md]
- **The numerical MathConstruct break-even and claim that discordance is the bottleneck.** The reviews disagree on the payoff calculation and weighting. The calculation is withheld pending the known-answer check. [OBS:reviews/R1.md] [OBS:reviews/R2.md]
- **Using the historical OR error-sample defect rate as the current discordant-pair defect rate.** Both reviews reject the population substitution. The attenuation equation additionally requires its label-swap assumptions. [OBS:reviews/R1.md] [OBS:reviews/R2.md]
- **Proof localization as an execution-ready shortlist item.** B’s proposal lacks a clear distinction between offline evaluation and answer-time Lean checking, and establishes no revival condition for G-0010 (single-hole proof discharge). General first-error localization is not declared dead, but the proposed run is deferred; no unverified proof-paper citation is added. [OBS:reviews/R2.md] [OBS:knowledge/graveyard.jsonl]

No fabrication is alleged by either review, and no new graveyard entry is warranted merely because a candidate argument was rejected. [OBS:reviews/R1.md] [OBS:reviews/R2.md] [INFER]

## 5. Ranked shortlist

1. **Restricted acquisition information on Euler — question.** The distinction between recognizing a better candidate and deciding to purchase it survives both reviews and directly addresses the current no-check gap. [INFER]
2. **Signed evaluation and accounting distortion — problem.** This ranks second scientifically but precedes attribution operationally because correction could remove the apparent opportunity. [INFER]
3. **Conditional generation versus answer adoption — question.** The distinction could change which mathematical model applies, but stored trajectories may not identify the causal comparison. [INFER]
4. **Provenance censoring — question.** This is a low-cost validity check with narrower scientific scope; neither policy revival nor broad conversion claims follow. [INFER]

The ranking is qualitative: no numerical probabilities of reality or benefit were measured. The disputed independence-null and discordance calculations remain resolving checks, not accepted research findings. These diagnostics support a future methods result; they are not an analysis-only endpoint. [INFER]

Before a confirmatory run, Claude must freeze the endpoint, comparator, useful-effect margin and eligible records, then compute the minimum detectable effect using paired, problem-clustered uncertainty. The planning approximation is \(\mathrm{MDE}\approx2.80s_D/\sqrt n\); nonlinear ceilings need calibrated power checks. Numerical power remains unknown, so this synthesis does not supply an executable preregistration. [OBS:candidates/A.md] [OBS:reviews/R2.md]

All subsequent comparisons should report accuracy and mean fully charged tokens, paired accuracy differences and the Pareto comparison, with utility as a secondary summary. Preserve logits or confidence where stored, finish reasons, truncation, execution lineage and failure kinds. Missing required evidence means **infeasible**; a powered failed prediction means **falsified**; an interval crossing the decision boundary means **imprecise**. [OBS:candidates/A.md] [INFER]

## 6. Knowledge updates

Existing claim statuses remain unchanged. The updates record qualifications rather than new empirical support.

```claims-jsonl
{"op":"update","id":"C-0046","status":"hypothesized","notes":"Iteration 11 retains the independent-attempt acquisition model only under its stated independence, selector and cost assumptions. Hinted conditional generation requires a separate comparison and does not refute the model within scope. The reviews disagree about the candidate discordance-based payoff and its weighting; the numerical break-even claim is withheld pending a known-answer accounting check."}
{"op":"update","id":"C-0047","status":"hypothesized","notes":"Iteration 11 distinguishes failure of the restricted Euler token gate from absence of useful first-attempt information. Matching a correctness-only independence-null headroom prediction is not accepted as evidence of absent trace information. A CONF-TAIL acquisition diagnostic is a proposed extension requiring no-check eligibility, lineage, accounting and power checks; it has not been measured."}
{"op":"update","id":"C-0048","status":"hypothesized","notes":"Iteration 11 retains a blinded contribution-weighted audit of rescues, harms and concordant controls before mechanism attribution. The historical OR old-grader error sample does not estimate defects among current discordant pairs. Signed correctness and omitted-cost corrections must be retained, and hindsight choices must be recomputed after correction."}
{"op":"update","id":"C-0057","status":"open","notes":"Iteration 11 does not resolve the restricted first-attempt partition ceiling. The recorded token-gate result is not an upper bound over all first-attempt information, and a submitted/not-submitted partition tests only submission status. Resampling previously computed cross-fitted outcomes does not directly quantify uncertainty from relearning thresholds; endpoint-specific numerical power remains unestablished in this synthesis."}
```

```refs-jsonl
{"id":"arXiv:2508.15260","title":"Deep Think with Confidence"}
{"id":"arXiv:2506.12721","title":"Strategic Scaling of Test-Time Compute: A Bandit Learning Approach"}
{"id":"arXiv:2407.21787","title":"Large Language Monkeys: Scaling Inference Compute with Repeated Sampling"}
{"id":"arXiv:2304.09797","title":"Progressive-Hint Prompting Improves Reasoning in Large Language Models"}
{"id":"arXiv:2611.06372","title":"Give Up to Get More: Priors, Not Policies, Govern Test-Time Compute Allocation"}
```

~~~brief
**What changed.** Euler’s failed token gate is now separated from the broader question of whether useful information exists before purchasing another attempt.

**Question.** Can the apparent hindsight opportunity support a practical method in the standard no-check setting?

**Result.** Retain three questions: whether first-attempt information predicts worthwhile acquisition, whether grading or omitted costs inflate the opportunity, and whether hinted continuations generate better candidates or mainly change answer adoption.

**Why we think so.** E-0047 (the stored token-gate evaluation) supports failure of that restricted gate on Euler, not failure of all possible gates. Earlier confidence records suggest useful terminal discrimination but are not newly audited evidence. The information-timing distinction is reasoning only; verified literature establishes close prior art, not novelty.

**What would prove it wrong.** A validated acquisition rule that captures useful gains would weaken the timing explanation. Corrected accounting that removes the opportunity would remove the proposed target. We do not know yet which outcome holds.

**Disagreements.** The reviews disagree about whether an independence-null diagnostic is informative and about the MathConstruct discordance payoff. Neither disputed conclusion is accepted.

**Next.** Claude should first resolve the small accounting checks and inspect eligibility, costs and power for one restricted Euler acquisition diagnostic. These initial checks require an estimated zero GPU-hours; review and CPU time remain unverified. No new generation is justified until numerical power is established.
~~~