# 1. Convergent

Both candidates prioritize a stored-row \(K=2\) diagnostic of whether observable traces can convert hindsight headroom into utility. E-0035 establishes headroom under recorded labels and recorded output tokens; it does not establish achievable gains, correct-evaluation headroom, or superiority over the strongest measured baseline. Agreement between candidates adds no evidence. [OBS:candidates/A.md] [OBS:candidates/B.md] [OBS:knowledge/claims.jsonl]

Both use the E-0035 populations: Euler seeds 1–6, OR seeds 1/2/5, and MathConstruct OWN-EF seeds 1–12. Ordered pairs must be averaged within problems, with MathConstruct uncertainty clustered by source problem. Continuation seeds and selected panels do not license independent-replication or population claims. [OBS:candidates/A.md] [OBS:candidates/B.md]

Both require acquisition decisions to use only first-attempt information, training/evaluation separation, problem-clustered uncertainty, and accuracy alongside \(U=100\,acc-0.5\,ktok\). Their initial computational diagnostics require no new model generation. Both reviews reject using oracle-headroom variance as a conservative estimate of policy-contrast variance. [OBS:candidates/A.md] [OBS:candidates/B.md] [OBS:reviews/R1.md] [OBS:reviews/R2.md]

Neither submission supplies a fully executable, adequately powered registration. Preserve the useful components below, but do not represent this synthesis as a successful lock or an executed experiment. No measurements, labels, extraction, or code changes were performed in this synthesis. [OBS:reviews/R1.md] [OBS:reviews/R2.md]

# 2. Divergent

## A — matched-cost selection and priced acquisition

Retain A’s two contrasts:

\[
W_i=100(Y_{J_i}-Y_{1i}),\qquad
Z_i=W_i-c_{2i},\qquad
G_i=g(X_{1i})Z_i,
\]

where \(c_2=0.5T_2/1000\). \(W\) compares answer choices after both attempts have been purchased; \(G\) compares gated acquisition against ONE. Both static arms pay the same acquisition cost, so that cost cancels in \(W\). [OBS:candidates/A.md] [INFER]

Retain the proposed logistic correctness probe and linear continuation probe as **diagnostic models**, including training-only standardization, ridge penalty 1, unpenalized intercepts, and inner cross-fitting of continuation targets. Do not claim singleton calibration makes the selector generally Bayes-optimal after observing both traces. [OBS:candidates/A.md] [OBS:reviews/R2.md]

Retain these safeguards:

- Changing \(X_2\) cannot change whether attempt two is purchased.
- Purchasing an unused answer still incurs its complete charge.
- No source-problem cluster crosses training and evaluation.
- Missing costs and unsupported counterfactual continuations produce infeasibility, not negative evidence.
- Logits absent from historical rows remain unavailable.
- G-0007’s revival condition remains unmet; this is not a revival of provenance-gated PHP. [OBS:candidates/A.md] [OBS:reviews/R1.md] [OBS:reviews/R2.md]

## B — rescue, harm, and cost

Retain B’s exact decomposition:

\[
G=\pi_C\left[100\{a r_{01}-b(1-r_{10})\}-c_C\right],
\]

where \(C\) is acquisition, \(a=P(01\mid C)\), \(b=P(10\mid C)\), and \(r_{01},r_{10}\) describe correct selection in the two discordance directions. Report these directions separately. [OBS:candidates/B.md] [OBS:reviews/R1.md] [OBS:reviews/R2.md]

Under the explicitly restricted symmetric-selector assumption \(r_{01}=r_{10}=r\), the useful-effect threshold is

\[
r^*_g=\frac{2/\pi_C+c_C+100b}{100(a+b)}.
\]

This is a conditional threshold for a specified gate, not evidence that a selector reaches it. Optimizing thresholds over gates requires training-only selection and corresponding resampling. [OBS:candidates/B.md] [OBS:reviews/R1.md] [INFER]

Retain the difficulty-only lemma under its stated assumptions: attempts are conditionally i.i.d., and trace signals are independent of correctness conditional on problem. Such signals give zero expected correctness improvement over ONE and nonpositive utility improvement after acquisition costs. The lemma is a derivation; its empirical premises remain unverified. Zero gate asymmetry alone does not exclude useful selection information. [OBS:candidates/B.md] [OBS:reviews/R2.md] [INFER]

Retain B’s comparator warning. E-0035 records ONE above ASC-2 on Euler and MathConstruct. B reports descriptive \(O_3-\mathrm{ONE}\) gaps of approximately 9.85/4.01/8.84 U for Euler/OR/MathConstruct. These do not replace the registered comparator or establish that ONE is the strongest available baseline. [OBS:candidates/B.md] [OBS:~/SJ/POSTECH/nlp/host/rloop/experiments/E-0035/results.md]

Retain B’s targeted evaluation audit and secondary confidence-panel investigation. The audit must include the known MathConstruct graded-right/empty-answer stratum; confidence results from different seed panels remain descriptive and separate. [OBS:candidates/B.md] [OBS:reviews/R1.md] [OBS:reviews/R2.md]

# 3. Conflicts

Unresolved disagreements remain explicit; the following actions would settle them without treating reviewer preference as evidence. Costs are prospective estimates, not measurements. [SPEC]

| Conflict | Positions | Cheapest resolving action and cost |
|---|---|---|
| Interpretation of \(W<2,G\ge2\) | A calls this useful stopping without useful selection; B emphasizes within-gate rescue and harm. Both reviews reject A’s interpretation. | Claude runs a synthetic fixture with selection gains concentrated in the acquisition stratum, reporting \(W,G,a,b,r_{01},r_{10}\). Zero GPU; small CPU check. |
| Empirical meaning of the difficulty-only null | B and R1 treat the other-seed gate as an exchangeability check; R2 says all-ordered-pair reversal forces asymmetry to cancel. | Claude applies the proposed statistic to a deliberately nonexchangeable synthetic seed panel and checks reversal weights. Zero GPU; small CPU check. Until then, no C-0038 promotion from this control. |
| Choice of diagnostic implementation | A proposes nested fitted probes; B proposes a gate/selector grid. R1 prefers B; R2 prefers A. | Claude produces complete specifications and synthetic runtime benchmarks, including selection objectives, ties, folds, and endpoints. Zero GPU; CPU duration unknown. |
| Token convention | A requests broader accounting, including consideration of prefill; B uses recorded output tokens; R1 distinguishes charging every stage from charging prefill. | Inspect the existing utility convention and token-field semantics, then freeze a common accounting map for policy and comparators. Zero GPU; read-only review plus Claude’s coverage check. |
| Corrected headroom from grading audit | B and R1 retain defect-fraction break-even calculations; R2 rejects them as estimators of token-weighted corrected headroom. | Specify an attempt-level, sampling-weighted estimator and test it on unequal-cost synthetic rescues and hidden rescues. Zero GPU; CPU cost unmeasured. No corrected-headroom claim beforehand. |

A’s statement that current `STATE.yaml` records S3 is a factual transcription error: its top-level stage is S1; S3 appears in history. [OBS:STATE.yaml] [OBS:reviews/R2.md]

# 4. Dropped

| Removed or deferred item | Review reason |
|---|---|
| “Useful stopping without useful selection” interpretation and the rule blocking all C-0035 relevance when \(W<2\) | Both reviews identify an estimand error. Retain \(W,G\), with the interpretation “useful gated conversion despite static selection below threshold.” |
| Oracle-derived policy MDE and B’s numerical MDE guesses | Both reviews reject the variance justification. Harm and wasted acquisition can generate negative policy gains where oracle headroom is zero. |
| Promotion of C-0043 or C-0038 after the other-seed null passes | R2 identifies an algebraic-control problem; R1 also rejects treating a derived lemma as empirically supported by this test. |
| Corrected \(H_2,H_3\) decisions from unweighted \(\phi,\phi'\) and \(1-2/H_2\) | R2 identifies missing token weights, attempt-level labels, sampling inference, and ASC-2 decisions. Keep the audit question, not these decisions. |
| C-0029 promotion from \(A_g>0\); C-0035 promotion “in-sample only” | These do not establish beyond-agreement, held-out, fully charged utility. |
| Singleton-calibration claim of general Bayes optimality | R2 requires joint-trace conditioning or an explicit sufficiency assumption. |
| Universal claim that static selection cannot convert headroom | Historical selectors and conditional break-even calculations do not exclude every static selector. |
| Euler exemption from evaluation audit | R2 finds no evidence supporting the exemption. |
| B’s in-trace experiment as an executable registration | Deferred: undefined abort policy, incomplete abort-value accounting, speculative predictions and power, and new generation before stored-row diagnosis. |
| Negative novelty claim about prior confidence work | R2 reports that inspected abstracts do not establish the claimed absence. No paper is newly cited or entered into references here. |

These are review-based exclusions, not new empirical falsifications. No proposal is added to the graveyard, and no existing graveyard entry is revived. [OBS:reviews/R1.md] [OBS:reviews/R2.md]

# 5. Ranked shortlist

1. **Stored-row \(K=2\) signal-conversion diagnostic:** retain A’s \(W,G\) endpoints and B’s rescue–harm–cost decomposition; resolve implementation and power before lock. It directly addresses the current identification question without new generation. Zero additional GPU-hours; CPU feasibility remains unknown. [OBS:candidates/A.md] [OBS:candidates/B.md] [INFER]
2. **Evaluation audit supporting that diagnostic:** retain B’s blinded rescue audit, expanded to known suspect strata and all three families; its estimator and sampling rules need repair. B estimates zero GPU-hours and about eight hours of labeling. Audit completion precedes substantive gain attribution. [OBS:candidates/B.md] [OBS:reviews/R2.md]
3. **Within-trace confidence timing:** preserve as a deferred question only. B estimates 6–8 GPU-hours, but the abort rule, quantitative model, and detectable effect are not ready. [OBS:candidates/B.md] [OBS:reviews/R1.md] [OBS:reviews/R2.md]

The first proposal has the best prospective information gain per new GPU-hour because it examines the unconverted headroom using stored traces. This ranking does not rely on transferring confidence accuracy from another seed panel. The audit is a prerequisite for interpretation despite ranking second as a standalone experiment. The already registered E-0036 proof ladder is not duplicated. [OBS:candidates/A.md] [OBS:reviews/R1.md] [INFER]

# 6. Knowledge updates

No new empirical claim is warranted. C-0042 remains unchanged; C-0034/C-0035 remain parked. The following updates record scope and unresolved review issues without promoting evidence. [INFER]

```claims-jsonl
{"op":"update","id":"C-0029","status":"open","notes":"Iteration 5 synthesis retains a narrower K=2 stored-row diagnostic using matched-cost selection W, priced acquisition G, and rescue-harm-cost decomposition. Neither positive gate asymmetry nor improvement over ONE resolves beyond-agreement, strongest-baseline, full-cost utility. Evaluation audit and executable registration remain prerequisites; G-0007 remains binding.","source":"both"}
{"op":"update","id":"C-0034","status":"parked","notes":"Iteration 5: neither candidate is lock-ready. Policy-contrast power must not use oracle-headroom variance. Freeze the diagnostic family, folds, selection objectives, ties, endpoint multiplicity, accounting, audit, and CPU feasibility before confirmation. Any exclusion applies only to the frozen probe and evaluated population.","source":"both"}
{"op":"update","id":"C-0035","status":"parked","notes":"Iteration 5 reviews reject interpreting W<2 and G>=2 as stopping value without useful selection. Against ONE with nonnegative acquisition cost, positive G requires positive correctness gain on acquired pairs. The difficulty-only lemma additionally requires conditional independence and identically distributed attempts. Neither this derivation nor gated gain alone establishes the existing strongest-comparator, held-out, two-family claim or a causal provenance mechanism.","source":"both"}
```

~~~prereg
# Preregistration — K=2 stored-trace conversion diagnostic

Status: DRAFT — NOT LOCKABLE. This preserves the reviewed design components; it does not authorize execution or claim that the required power gate has passed. [OBS:reviews/R1.md] [OBS:reviews/R2.md]

- Type: diagnostic
- Target claims: C-0029; restricted questions related to C-0034/C-0035; C-0042 as prerequisite.
- Question: Can a frozen trace probe improve answer selection and convert that improvement into priced acquisition utility over ONE on the stored E-0035 panels? [SPEC]

## Hypotheses under test & predictions

Let W be matched-cost answer-selection gain and G be gated acquisition gain against ONE. The useful-effect threshold is 2.0 U. These are restricted probe hypotheses, not exhaustive theories of possible methods. [OBS:candidates/A.md]

| Hypothesis | Predicted outcome if true | Predicted outcome if false |
|---|---|---|
| Useful static selection and gated conversion | W >= 2 and G >= 2 | At least one endpoint falls below its threshold |
| Useful static selection, insufficient conversion | W >= 2 and G < 2 | This conjunction fails |
| Useful gated conversion despite subthreshold static selection | W < 2 and G >= 2 | This conjunction fails |
| No useful conversion by this probe | W < 2 and G < 2 | At least one endpoint reaches its threshold |

The difficulty-only model predicts zero expected correctness gain and nonpositive G under conditionally i.i.d. attempts and correctness-independent trace signals. Its premises are not established by an ordered-pair symmetry check. [OBS:candidates/B.md] [OBS:reviews/R2.md]

## Design

- Manipulated variable: offline answer selection and whether attempt two is acquired; no new model generation.
- Controlled variables: stored attempts, readers, labels, seed identities, problem weights, and generation recipe.
- Strongest simple baseline: ONE is the fixed K=2 diagnostic comparator. Superiority over the strongest measured baseline is outside this contrast.
- Model/data: E-0035 loader in `poc/headroom.py`; proposed implementation `poc/signal_diagnostic.py`.
- Seeds: Euler 1–6; OR 1,2,5; MathConstruct OWN-EF 1–12. These are stored panels, not asserted independent replications.
- Units: average ordered distinct pairs within problems; preserve MathConstruct source-problem clusters. [OBS:candidates/A.md] [OBS:candidates/B.md]

A's retained implementation candidate is a logistic correctness probe, followed by a linear continuation-value probe using inner out-of-fold targets. Continue iff estimated conditional incremental utility is positive; ties in answer selection favor attempt one. Ridge penalty is 1 with unpenalized intercepts. Five outer and five inner folds are proposed. B's gate-grid alternative remains unresolved; it is not silently combined with A's model. [OBS:candidates/A.md] [OBS:candidates/B.md]

Proposed features are log1p(out_tokens), finish category, answer-empty status, and execution support. `out_tokens_total` must map to the stored `out_tokens` field. B identifies `host/collab/data/provx.py` as the provenance implementation; its exact version, schema coverage, and semantics still require freezing. Logprobs absent from the primary panel are excluded. The MathConstruct empty-answer feature requires evaluation review. [OBS:reviews/R1.md] [OBS:reviews/R2.md]

Known-answer / sanity tests:
- Perfectly informative traces recover two-attempt oracle correctness.
- Constant correctness with positive acquisition cost yields optimal stopping.
- Changing second-attempt features cannot change acquisition.
- Unused purchased attempts remain charged.
- No source cluster crosses fitting and evaluation.
- The independently calculated rescue-harm-cost decomposition matches direct utility.
- For the prefix hindsight identity, use E[(1-Y1)Y2(100-c2)_+].
- A forced-acquisition oracle must still pay for unsuccessful continuations. [OBS:candidates/A.md] [OBS:candidates/B.md] [OBS:reviews/R2.md]

## Metrics

- Primary: W and G for each of the three families.
- Secondary: accuracy, charged ktokens, U, acquisition fraction, rescue and harm rates, directional selector rates, gate asymmetry, and conditional symmetric-selector break-even threshold.
- Trace reports: finish reasons, truncation, execution provenance, failure kinds, unavailable logits, and missing/zero-cost records.
- Report E-0035-compatible recorded-output-token utility separately from the agreed all-stage accounting endpoint. The exact accounting map remains a lock blocker. [OBS:candidates/A.md] [OBS:candidates/B.md]

Proposed inference: 20,000 problem-cluster bootstrap replicates, repeating all fitting and selection, with simultaneous intervals across the six W/G endpoints. Exact interval construction, fold hashing, and calibration partition remain unspecified. [OBS:candidates/A.md] [OBS:reviews/R2.md]

Detectable effect: UNKNOWN. Claude must compute MDE ≈ 2.80*s_D/sqrt(n_clusters) for the actual paired contrast using a frozen calibration procedure, and account for simultaneous inference and fitting. Oracle-headroom variance is prohibited as a substitute. If MDE exceeds 2.0 U, redesign before confirmation; no claim decision is authorized. [OBS:reviews/R1.md] [OBS:reviews/R2.md]

Before attribution, Claude must complete a blinded grader/gold/specification audit. Its manifest, sampling weights, uncertainty procedure, undersized-stratum rules, and treatment of known empty-answer anomalies remain lock blockers. [OBS:reviews/R2.md]

## Decision rule (outcome → next action)

| Outcome | Interpretation | Claim status change | Next stage |
|---|---|---|---|
| Missing executable specification, costs, or replay compatibility | Infeasible as designed | None | S1 repair |
| Detectable effect exceeds useful effect | Underpowered; do not confirm | None | S1 redesign |
| Powered, audited G lower bound > 0 and estimate >= 2 | Scoped probe conversion over ONE | New scoped evidence only; no automatic C-0035 promotion | S2 gap review |
| Powered G upper bound < 2 | Useful conversion excluded for this probe | No broad policy-family refutation | S2 |
| Interval does not decide the registered question | Imprecise | None | S1/S2 according to remaining uncertainty |
| A locked quantitative prediction fails with adequate precision | Falsified within its registered scope | Scoped update after audit | S2 |

## Budget

- Max GPU-hours: 0 additional generation.
- Max wall-clock: UNRESOLVED. A reports unknown nested-bootstrap runtime; B's under-one-CPU-hour estimate applies to a different design. A benchmark and explicit cap are required before lock. [OBS:candidates/A.md] [OBS:candidates/B.md]

## Pseudocode

```
Claude resolves and freezes:
    manifest and hashes
    implementation choice and feature extractor
    folds, weighting, fitting and tie rules
    accounting map and evaluation-audit procedure
    interval construction, calibration protocol and CPU cap

if any item remains unspecified:
    STOP: do not lock or execute confirmation

Claude runs known-answer controls and power calibration
Codex reviews existing code and recorded outputs without measuring

if controls fail or MDE exceeds useful effect:
    STOP and redesign

Claude executes the locked diagnostic and evaluation audit
report all registered endpoints and provenance limitations
separate infeasible, falsified, and imprecise outcomes
```
~~~