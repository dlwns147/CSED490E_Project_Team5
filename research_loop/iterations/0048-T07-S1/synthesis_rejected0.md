# Synthesis for S1, iteration 48, thread T07 (Part P, no-check natural-language proofs)

**Summary.** Both candidates tried to tell apart the nine competing hypotheses C-0104 to C-0112 about efficient natural-language proof generation (open problem C-0102). They agreed on a zero-GPU audit of the stored grader verdicts and on a fresh, fully logged screen of 8 attempts per problem by gpt-oss-120b, graded offline. The screen is the first data on our own generator. The merged plan locks two preregistrations: a zero-GPU grader audit, and the fresh screen with continuation of truncated attempts. The prefix-branching experiment is deferred, because review found that its covariance prediction does not separate the two mechanisms it was built to separate. Confidence: high that the grader-noise confound is real, since it is algebra. Low on cost, power and every hypothesis, since there are no data from our generator yet.

Three terms recur. **Mixedness** is q = E[p_i(1−p_i)], where p_i is the probability that one attempt on problem i is valid. **f** and **g** are the grader's false-accept rate (accepting an invalid proof) and false-reject rate (rejecting a valid one). **OPC** is the Open Proof Corpus, human-labelled LLM proofs for competition problems [FACT:arXiv:2506.21621]. Its stored panels are sets of OPC problems with proof pools and human labels: S1 is 60 problems with 8 o4-mini proofs each, and S2test, S3 and S4 are further panels.

---

## 1. Convergent

Both candidates support these points. Agreement is not evidence, but they are kept with their tags.

- **Setting.** All grading is offline, no verdict feeds back into generation, and the headline stays in the no-check standard setting. The two candidates and both reviews treat self-judged selection as a comparator only. [INFER]
- **Ledger status.** C-0104 to C-0112 entered the ledger from the iteration-44 synthesis, which the faithfulness check rejected and which was applied anyway [OBS:prev/decision.yaml]. They are working hypotheses only, and nothing here promotes any of them.
- **Fresh screen.** The design is gpt-oss-120b with 8 independent attempts per problem on about 100 hard proof problems, with full logging (tokens, finish reasons, log-probabilities, provenance), a probability-sampled adjudication subset that includes agreements as well as disagreements, and no ranking of proofs. [INFER]
- **Unbiased mixedness estimator.** With S_i valid attempts out of k = 8, q̂_i = S_i(k−S_i)/(k(k−1)) has expectation p_i(1−p_i). It needs no beta-binomial shape fit and no claim about an atom of unsolvable problems. Both reviews confirmed this. [INFER]
- **Selector gain.** A symmetric selector with within-discordant-pair accuracy r gains 100·q·(2r−1) accuracy points over one attempt, before token cost. [INFER]
- **Grader audit by length.** The stored IND-1 verdicts (one whole-proof reading by gpt-oss-120b at medium effort) are joined to the human labels. False-accept and false-reject rates are compared by within-problem length stratum, and the power gate must be computed with problem-clustered resampling (MDE ≈ 2.80·s_D/√n). [OBS:host/proof/opc_sel.py] [INFER]
- **Rubric match.** The human-label standard (OPC, arXiv:2506.21621) must be checked against the strict `JUDGE` prompt before any disagreement is called grader error. [OBS:host/proof/opc_sel.py]
- **Own-generator calibration.** A grader audit on other models' proofs cannot certify grading on our generator's fresh proofs. [INFER]
- **Outcome labels.** Infeasible, falsified and imprecise are kept apart, and pilot-tier results do not change claim status. [INFER]
- **Cost.** Charge every token. Report accuracy, thousands of generated tokens K, U = 100·accuracy − 0.5·K, and active-parameter-weighted tokens. Grader tokens are research cost and are reported separately.

## 2. Divergent (survived review)

**From A.**

1. **Grader noise confound (high value; the reviewer verified the algebra).**
   - With false-accept rate f, false-reject rate g and Δ = 1−f−g, the recorded per-attempt rate is p′ = f+Δp.
   - If grader errors are independent across proofs, the recorded mixedness satisfies E[p′(1−p′)] = Δ²·E[p(1−p)] + f(1−f) + Δ(g−f)·E[p]. [INFER]
   - Hypothetical example (not calibrated to any record): f = 0.10, g = 0.15, true mixedness 0.03 and E[p] = 0.33 give a recorded mixedness of about 0.12. C-0109's falsification threshold is 0.08.
   - The reviewer noted that the stored 85.6% agreement figure cannot yield f and g, because agreement also depends on how many proofs are valid [OBS:host/PROOF.md]. The example is therefore illustrative only.
   - Grader noise alone could produce a false "falsification" of C-0109 (two-attempt reselection limited by few mixed problems). [INFER]
2. **Conditional sensitivity, not identification.**
   - The false-accept intraclass correlation ρ_f gives an inflation of f(1−f)(1−ρ_f), but only on problems with p_i = 0.
   - With problem-specific f_i and g_i, true mixedness is not identified by ρ_f alone. The correction is kept only as a sensitivity analysis, per the review.
3. **Coupled caps.** Truncated attempts are continued from their exact token IDs to a larger cap, so the same trajectories are observed at two caps. The completion fraction at cap b is F_i(b). Define the late-completion gap as ΔF_i·(v_{L,i} − v_{E,i}), where v_L and v_E are validity among late-completing and early-completing attempts and ΔF_i = F_i(b2) − F_i(b1). It is negative when late completions are worse. Review caught that the candidate's draft stated the opposite sign.
4. **Two predefined submission policies** replayed offline on the same trajectories: *continue* and *restart*. A restart discards an attempt that hits its cap and starts a fresh one. All discarded tokens are charged. Both are no-check generation-side policies.
5. **Hazard repair for C-0106.** The step hazard h(s) = P(first material error at step s | no earlier error) uses all proofs. Valid proofs are right-censored at their last step, which repairs the failure-only selection bias.
6. **Claude blind adjudication** of all 8 proofs on 15 randomly chosen screen problems (120 proofs). Claude's labels are not independent ground truth, and 20 planted human-labelled proofs (10 valid, 10 invalid) measure how far the grader and Claude each agree with humans.
7. **Prefix branching (deferred, see Dropped).** It targets C-0105 (early route lock-in) against C-0106 (constant per-step local-error hazard) through sibling continuations forked at fixed thinking-token positions.

**From B.**

1. **Rubric provenance as a precondition.** The audit first establishes what the human labels mean. The strict `JUDGE` prompt requires a complete, rigorous proof, while `OPCJ` accepts proofs described as earning at least 5 of 7 points. The review sharpened this: the stored `judge1` files use `JUDGE` only, and `OPCJ` appears only with the OPC-R1-8B judge (`_opc8` files). Which rubric the human labels follow is unverified. [OBS:host/proof/opc_sel.py]
2. **Sparse strata and missing verdicts.** Terciles need at least 3 proofs per problem. Problems with 2 proofs get a median split, and the number of dropped problems is reported. Missing or unparsable verdicts are a separate outcome and are never silently regenerated. Conflicting duplicate identifiers (reverse-worker `_rev` files merged by the reader) are rejected, not resolved silently.
3. **A distribution-free power bound.** For k = 8, q̂_i lies in [0, 16/56 ≈ 0.286], so s_D ≤ ≈0.14 and MDE ≤ 2.8·0.14/√100 ≈ 0.04. The sampling part of the q test at n = 100 problems is therefore borderline for separating q = 0.04 from q = 0.08. [INFER]
4. **Dry-run limits.** A 10-row dry run cannot certify between-problem variance. If power evidence is lacking, a separate calibration study is the right fallback, not a nominally powered hypothesis test. [INFER]
5. **Known-answer tests.** These include duplicated session lineages that must fail the independence check, planted length-dependent grader error, and missing-verdict accounting.
6. **Prior evidence on mixedness.** The ledger's own record for C-0109 says 28 of 60 OPC S1 problems were mixed for o4-mini, about 47%, with pass@1 26.8% and pass@8 53.3% [OBS:host/PROOF.md]. C-0109 predicts fewer than about 20% mixed. Whether this carries over to gpt-oss-120b is unknown. The screen on the same S1 problems tests it directly. A did not use this prior.

## 3. Conflicts

| Conflict | Cheapest resolving action | Cost |
|---|---|---|
| **Which comes first.** One candidate ranks the fresh screen first for new data on our generator. The other ranks the stored-verdict audit first as a precondition for reading any grader-based number. | Run both. The audit is CPU-only and finishes in about a day. The screen's grader-error analysis waits for it, while generation proceeds in parallel. | 0 GPU-h and CPU minutes |
| **Role of the mixed-problem count.** One candidate gates the prefix experiment on at least 20 problems with 2–6 valid proofs out of 8. The other says the fraction of mixed problems and beta-binomial shapes should not be a primary gate. Grader noise inflates the count of mixed problems. | After the screen, compute the count both raw and under the sensitivity bounds. The prefix experiment needs a new preregistration anyway, and it is deferred. | 0 GPU-h |
| **Reference solution in the grader.** One candidate grades with a human-valid reference proof for the same problem. S1 pass@8 is 53.3% for o4-mini, so about 28 of the 60 S1 problems have no human-valid proof to serve as reference [OBS:host/PROOF.md]. Both candidates and both reviews missed this. | Count, from the stored OPC labels, how many screen problems have a human-valid reference. Until then the primary grader is reference-free (see the prereg). | 0 GPU-h |
| **Relevance of the 28-of-60 prior.** The prior points to high mixedness, so C-0109's prediction of low mixedness may already fail on S1. The other candidate's design treats the question as open. | The screen on the same S1 problems with our generator. | ≤12 GPU-h |

## 4. Dropped

| Item | Reason |
|---|---|
| Prefix branching (FORK) as designed | Fatal flaw per review. Positive sibling covariance does not uniquely falsify local error accumulation: with a constant per-step hazard ε_i, prefixes leaving different remaining exposure L give continuation validity q = E[(1−ε_i)^L | prefix], which varies across prefixes without any latent route state. The prediction (1−ε)^(M−s) mixes annotated inference steps s with thinking-token fork positions, and these are not interchangeable. Counting a parent's original completion as a sibling conditions on the selection event. Deferred: a later S1 may redesign it with exposure-conditional predictions and fresh evaluation continuations. |
| ρ_f as a fixed correction input for true mixedness | Fatal flaw per review. It was derived only for problems with p_i = 0 and does not identify mixedness under heterogeneous error. The identity is kept as a conditional sensitivity analysis (section 2, point 2). |
| Original claim C-0113 wording ("errors largely proof-specific") | It overextends the special-case formula. It is replaced by the narrower claim below. |
| R3 sign convention and the decision row "shortfall > 0 and R4 < 0" | Reversed signs, fixed in the prereg. Also, equal early and late validity cannot falsify C-0107's yield inequality, because restarting can raise valid output per token through the completion-time distribution even when completed-proof validity is constant. |
| "Infeasible" for truncation below 10% | Wrong label. A successfully executed screen with few truncations is imprecise or uninformative for the cap readouts, not infeasible. |
| "Corrected labels" as an eligibility gate | A population-level noise correction does not produce individual corrected labels. |
| Mixedness thresholds as "falsified" or "supported" outcomes | Pilot-tier convention: no claim changes from a pilot. Outcomes are recorded as observations and as imprecise, falsified-as-prediction or infeasible. |
| Predictions tagged only [SPEC] with no magnitude | They cannot contradict a prediction (rule 12). The rubric-mismatch prediction is now stated as a compatibility yes/no/unknown outcome. |
| Reference-guided, two-reading grader as the primary grader | It cannot be applied to every problem (see Conflicts). It is kept as a secondary grader where a reference exists. The stored record also shows a second reading adds little over one (IND-2 minus IND-1 was −0.02 on one panel) [OBS:host/PROOF.md]. |

No fabricated citations were found. All three papers cited are in `refs.jsonl` with `verified: true`.

## 5. Ranked shortlist

1. **GAUDIT** (zero GPU): rubric provenance, false-accept and false-reject rates by within-problem length stratum, and ρ_f on stored OPC verdicts. It decides whether the offline grader can be trusted for any length-dependent comparison, and it feeds the screen's sensitivity analysis.
2. **PSCREEN-C** (≤12 GPU-h hard stop): the 8-attempt coupled-cap screen on 100 problems. It is the first data on our generator and bears on six of the nine hypotheses (C-0104, C-0107, C-0108, C-0109, C-0112, and the grader artifacts C-0110 and C-0111). It also yields the continue and restart policy comparison in the accuracy form.
3. **Deferred: FORK redesign** after the screen shows enough mixed problems under the sensitivity bounds.

## 6. Knowledge updates

```claims-jsonl
{"op":"add","id":"C-0113","kind":"hypothesis","title":"Grader noise inflates recorded proof mixedness","statement":"On hard natural-language proofs scored by the gpt-oss-120b grader, if grader errors are independent across proofs with false-accept rate f, false-reject rate g and Delta=1-f-g, the recorded mixedness E[p'(1-p')] of per-problem recorded validity p'=f+Delta*p equals Delta^2*E[p(1-p)] + f(1-f) + Delta*(g-f)*E[p], so recorded mixedness can exceed true mixedness by 0.04 or more.","status":"hypothesized","evidence":[{"type":"reasoning","ref":"candidate A, grader-noise identity, algebra checked by the reviewing model"}],"parents":["C-0109","C-0110"],"predictions":["On stored Open Proof Corpus proofs with human labels, the false-accept inflation f(1-f)(1-rho_f), where rho_f is the intra-problem correlation of false accepts among invalid proofs, is at least 0.02, so it is comparable to the 0.04 practical threshold used for C-0109."],"falsified_by":"The estimated inflation f(1-f)(1-rho_f) on stored human-labelled Open Proof Corpus verdicts has a problem-clustered upper 95% bound below 0.02, or the audit shows grader errors are so problem-specific that recorded and true mixedness differ by less than 0.02 in the sensitivity analysis; the identity does not identify true mixedness when error rates vary across problems, so it is only a conditional sensitivity.","source":"A"}
{"op":"add","id":"C-0114","kind":"hypothesis","title":"Late-completing proofs are less often valid","statement":"For gpt-oss-120b on hard natural-language proofs in the no-check setting, within a problem, attempts that complete between a first cap of 16k tokens and a larger cap of 48k tokens are less often valid than attempts that complete by 16k tokens, by at least 15 percentage points, so continuing truncated attempts adds fewer valid proofs than the early-completion validity rate would predict.","status":"hypothesized","evidence":[],"parents":["C-0104","C-0107"],"predictions":["On the coupled-cap screen, the problem-clustered mean of validity among late completions minus validity among early completions is at most -15 percentage points on problems that have both kinds of completion, and the coupled-cap shortfall (early validity times completion gain minus observed validity gain) is positive."],"falsified_by":"The problem-clustered 95% interval of late-minus-early validity lies within plus or minus 8 percentage points, provided the dry-run minimum detectable effect was at most 15 points; a wider interval is imprecise, not a falsification. This does not test the valid-yield inequality of C-0107, which can hold with equal late and early validity.","source":"both"}
{"op":"update","id":"C-0102","notes":"Iteration 48 S1: two preregistrations are locked, a zero-GPU grader audit on stored human-labelled Open Proof Corpus verdicts and a fresh 8-attempt coupled-cap screen of gpt-oss-120b on 100 proof problems, graded offline. The prefix-branching experiment is deferred because sibling covariance does not separate route lock-in from local errors with varying remaining exposure. Claims C-0104 to C-0112 came from the iteration-44 synthesis that failed its faithfulness check and was applied anyway, so they remain working hypotheses only."}
{"op":"update","id":"C-0104","notes":"Iteration 48: the coupled-cap shortfall is defined as early validity times completion gain minus observed validity gain, which is positive when late completions are worse. The draft with the opposite sign was corrected. Equal early and late validity supports C-0104 but does not by itself speak to C-0107's valid-yield inequality."}
{"op":"update","id":"C-0107","notes":"Iteration 48: C-0107 has two parts that need separate tests. The valid-yield inequality is read directly from replaying a predefined restart policy against a continue policy on logged trajectories with a fixed total budget and full charging of discarded tokens. The claim that late completions are less valid is split out as C-0114. Restarting can raise yield through the completion-time distribution even when completed-proof validity is constant."}
{"op":"update","id":"C-0105","notes":"Iteration 48: prefix-branching design deferred. Positive sibling covariance from error-free prefixes does not uniquely falsify C-0106, because prefixes leaving different remaining inference exposure have different continuation validity under a constant per-step hazard. A redesign needs predictions conditional on remaining exposure and an operational link between thinking-token position and annotated steps."}
{"op":"update","id":"C-0106","notes":"Iteration 48: the hazard estimand must include valid proofs as right-censored at their last annotated step, which repairs the failure-only selection bias. It also needs reproducible step units and two-pass annotation agreement. Not tested in this iteration."}
{"op":"update","id":"C-0109","notes":"Iteration 48: grader noise can inflate recorded mixedness (see C-0113), so the registered threshold test is run with sensitivity bounds, and the decision is withheld (imprecise) unless the bounds fall on one side of 0.04 or 0.08. Prior record: 28 of 60 OPC S1 problems were mixed for o4-mini, about 47%, against the claim's predicted fewer than 20%; whether this carries over to gpt-oss-120b is unknown."}
{"op":"update","id":"C-0111","notes":"Iteration 48: before the length contrast is read as grader error, the audit checks whether the human labels follow the strict whole-proof standard used by the stored judge1 verdicts. Which rubric the Open Proof Corpus human labels follow is unverified."}
```

```refs-jsonl
{"id":"arXiv:2506.21621","title":"The Open Proof Corpus: A Large-Scale Study of LLM-Generated Mathematical Proofs"}
{"id":"arXiv:2510.13888","title":"Reliable Fine-Grained Evaluation of Natural Language Math Proofs"}
{"id":"arXiv:2506.22058","title":"Lost at the Beginning of Reasoning"}
```

```concept
flowchart LR
  P[100 OPC proof problems] --> G["gpt-oss-120b: 8 attempts, cap 16k"]
  G --> D[finished by 16k]
  G --> T[truncated at 16k]
  T --> C["continue from exact tokens to 48k (changed)"]
  D --> L[token + logprob logs]
  C --> L
  L --> R["replay: continue vs restart policy, all tokens charged"]
  L --> J["offline grader (not used to select)"]
  H[stored OPC human labels] --> K[grader error f, g by length]
  K --> S[mixedness sensitivity bounds]
  J --> S
```

~~~brief
**What changed.** Nothing about proof generation has been measured yet; instead the grader-noise problem in the planned test of two-attempt reselection (C-0109) was identified, and two experiments were locked to produce our first data on gpt-oss-120b proofs.
**Question.** Before designing any proof-generation method, how often does gpt-oss-120b get a hard proof right on some attempts but not others, how often does a token cap truncate it, and can the offline grader be trusted to tell?
**Result.** Two experiments are queued. The first is a zero-GPU audit of the stored grader verdicts on human-labelled Open Proof Corpus proofs, checking what the human labels mean and whether false-accept rates differ by proof length. The second runs 8 attempts on 100 problems with a 16k-token cap, continues truncated attempts to 48k from the same tokens, and replays "continue" versus "restart" policies with every discarded token charged. Grader errors can make the share of problems with mixed results look larger than it is, so the mixed-problem results are reported with sensitivity bounds.
**Why we think so.** The grader-noise point is algebra, checked by the reviewing model. Everything else is reasoning only; no result exists yet for our own generator.
**What would prove it wrong.** An audit showing grader false-accept rates are the same across proof lengths and inflate mixedness by under 0.02 would drop the grader-noise concern. A screen where late completions are as often valid as early ones drops the "late completions are worse" claim.
**Disagreements.** Which comes first, the audit or the screen; both run, so nothing waits. Mixed-problem counts are no longer used as a gate.
**Next.** Wait for the results (audit: about a day on CPU; screen: 4–10 GPU-hours, hard stop 12), then interpret them.
~~~

~~~prereg
# Preregistration — E-TBD (GAUDIT): grader error by proof length on stored human-labelled proofs

- Type: diagnostic
- Target claims: C-0111, C-0113, C-0110 (part), C-0102
- Question (one sentence): On stored Open Proof Corpus (OPC) proofs with human labels, do the stored gpt-oss-120b verdicts (IND-1: one whole-proof reading, medium effort, no reference solution) accept invalid proofs more often when the proof is longer within its problem, and how strongly do false accepts cluster within problems?
- Part: P (offline measurement of the grader that scores no-check proof generation). Setting: no check at answer time; the grader is used offline only. Claude computes; Codex only audits.

## Hypotheses under test & predictions
| Hypothesis (claim id) | Predicted outcome if true | Predicted outcome if false |
|---|---|---|
| C-0111: offline grader errs differently by length | false-accept rate in the longest within-problem stratum minus the shortest is at least +10 percentage points (absolute value), problem-clustered | difference below 5 points in absolute value with the 95% interval inside ±8 points |
| C-0113: grader noise inflates recorded mixedness | false-accept inflation f(1−f)(1−ρ_f) is at least 0.02 (f = overall false-accept rate on human-invalid proofs; ρ_f = intra-problem correlation of false accepts) | clustered upper 95% bound of the inflation below 0.02 |
| Rubric mismatch (C-0110, evaluation part) | the human-label definition is incompatible with the strict "complete and rigorous" `JUDGE` prompt: recorded as incompatible | recorded as compatible; "unknown" if provenance cannot be established |
| Source-generator composition | the pooled length contrast shrinks by more than half within source-generator strata | it shrinks by less than half; sparse overlap is reported as undecidable |

## Design
- Manipulated variable: none (retrospective). Contrasts: within-problem length stratum.
- Controlled variables: one frozen tokenizer for length; verdict-independent inclusion frozen before any verdict-by-label cross-tabulation is read.
- Strongest simple baseline: no-length-effect (pooled false-accept rate).
- Model / data: stored OPC panels S1, S2test, S3, S4 (about 3,262 proofs). Proofs in `nlp_data/proof/opc/sel_items.json`; verdicts in `results/proof/sel_{S1,S2test,S3,S4}_judge1.jsonl` plus merged `_rev` worker files. Secondary graders: the S1 and S3 low-effort verdicts and the OPC-R1-8B verdicts (`_opc8` files, which use the `OPCJ` prompt).
- Procedure:
  1. Freeze a manifest joining proofs to verdicts by problem id and proof id. Conflicting duplicate records stop the run and are listed; missing or unparsable verdicts are a separate outcome and are not regenerated.
  2. Rubric provenance: read the OPC paper's human-labelling description (arXiv:2506.21621) and the stored label field; record compatible / incompatible / unknown against `JUDGE`, and note that the `judge1` files use `JUDGE` only. If incompatible or unknown, all later contrasts are labelled descriptive and the strict-standard calibration is recorded as infeasible.
  3. Within each problem, rank proofs by length. Problems with at least 3 labelled proofs use terciles; those with 2 use a median split. Report how many problems drop out for lack of both a short and a long stratum.
  4. Primary contrast: d_f = f_long − f_short among human-invalid proofs, with a bootstrap that resamples problems. Report each panel separately before any pooled estimate. Secondary: false-reject contrast d_g among human-valid proofs; contrasts within source-generator strata where coverage permits.
  5. ρ_f: one-way random-effects intra-class correlation over problems with at least 2 invalid proofs. Report f, g and ρ_f overall and per panel, and the same for the secondary graders.
- Seeds: not applicable (retrospective; bootstrap seed fixed in the code, 10,000 resamples).
- Power gate (computed before reading any verdict-by-label table): MDE ≈ 2.80·s_D/√n, where s_D is the standard deviation of the per-problem paired difference in false-accept rate and n counts problems that have invalid proofs in both strata (not proofs). s_D is estimated by permuting length ranks within problems (this keeps the variance structure and does not reveal the effect). If the MDE exceeds 10 percentage points, the length contrast is reported as descriptive and the inferential comparison is redesigned, not claimed. The ledger's rough proof-count estimate (about 230–570 invalid proofs per tercile, half-width 6–7 points) does not certify the clustered design.
- Known-answer / sanity test: (a) flip verdicts in the shortest stratum at a planted rate giving d_f = +10 points; the pipeline must recover it within its interval. (b) Plant ρ_f = 0.6 by drawing problem-level false-accept rates from a Beta distribution; the pipeline must recover it within its interval. (c) Inject duplicate conflicting identifiers (must be rejected) and missing verdicts (must stay a separate category).

## Metrics
- Primary (diagnostic, hypothesis-specific): d_f; ρ_f; the inflation f(1−f)(1−ρ_f); rubric compatibility.
- Secondary: d_g; the same quantities for low-effort and OPC-R1-8B graders; missing-verdict rate, context failures and retained raw-response rate.

## Decision rule (outcome → next action)
| Outcome | Interpretation | Claim status change | Next stage |
|---|---|---|---|
| d_f ≥ 10 points and MDE ≤ 10 | grader false accepts depend on length on other models' proofs | none (pilot); record observation | S8; screen comparisons across arms must stratify by length |
| d_f < 5 with 95% interval inside ±8 | no practically relevant length dependence on OPC proofs; does not transfer to our generator | none (pilot) | S8; screen's own adjudication checks transfer |
| MDE > 10, or interval straddles both 5 and 10 | imprecise | none | S8 with a redesign note |
| rubric incompatible or unknown | calibration infeasible against the strict standard | none | S1 with a labelling question for the PI |
| inflation estimate and ρ_f | fixes the sensitivity range for the screen's mixedness analysis | none | feeds the screen analysis |

## Budget
- Max GPU-hours: 0 (CPU only).
- Max wall-clock: 1 day.

## Pseudocode
```
manifest = join(sel_items, verdicts_judge1 (+_rev)); reject conflicting duplicates; keep missing as its own category
verify rubric(OPC human labels) vs JUDGE; record compatible|incompatible|unknown
strata = within-problem length terciles (median split if 2 proofs); freeze before reading label x verdict tables
MDE = 2.80 * s_D_perm / sqrt(n_problems_with_both_strata)
d_f, d_g = problem-clustered bootstrap (10,000) ; rho_f = one-way ICC over problems with >= 2 invalid
run planted tests (+10 pt flip, rho_f = 0.6, duplicates, missing); fail the run if not recovered
report per panel, then pooled; secondary graders
```
~~~

~~~prereg
# Preregistration — E-TBD (PSCREEN-C): coupled-cap screen of gpt-oss-120b proofs

- Type: diagnostic
- Target claims: C-0104, C-0107, C-0108, C-0109, C-0112, C-0113, C-0114 (and the grader artifacts C-0110, C-0111); open problem C-0102
- Question (one sentence): On hard OPC proof problems, with gpt-oss-120b generating and an offline grader scoring (no check at answer time), how mixed are problems across 8 attempts, how many attempts a 16k-token cap truncates, and are the proofs that complete late (16k–48k tokens) as often valid as those that complete early, once grader error is accounted for?
- Part: P, standard no-check setting. Grading is offline and never selects or influences any submitted proof. Claude runs, labels and adjudicates; Codex audits only.

## Hypotheses under test & predictions
| Hypothesis (claim id) | Mixedness q (corrected, bounds) | Late minus early validity (R4) | Coupled-cap shortfall (R3) | Shorter-valid rate among discordant completed pairs (R5) | P(answer wrong given invalid) (R6) |
|---|---|---|---|---|---|
| C-0104 pure censoring (completion time independent of validity) | unrestricted | 0 | 0 | unrestricted | unrestricted |
| C-0107 / C-0114 late completions worse | needs mixed problems | ≤ −15 points | > 0 | unrestricted | unrestricted |
| C-0108 difficulty composition only | unrestricted | 0 | 0 | 0.5 | unrestricted |
| C-0109 few mixed problems | ≤ 0.04 | unrestricted | unrestricted | hard to estimate | unrestricted |
| C-0113 / C-0110 / C-0111 grader artifact | recorded value at least 0.02 above corrected | biased if f differs by completion length | biased | biased | unrestricted |
| C-0112 answer channel dominates | unrestricted | unrestricted | unrestricted | unrestricted | ≥ 0.5 |

Definitions: R3 (shortfall) = p̂_i·(F_i(b2) − F_i(b1)) − (A_i(b2) − A_i(b1)), where p̂_i is validity among attempts that completed by 16k tokens, F_i(b) is the fraction of attempts completed by cap b, and A_i(b) is the fraction valid at cap b. It equals ΔF_i·(v_E − v_L) and is positive when late completions are worse (sign corrected from the draft). R4 = validity among attempts completing between 16k and 48k minus validity among attempts completing by 16k, within problems. The valid-yield part of C-0107 (valid output per token) is read separately from the policy replay below, because it can hold when late and early validity are equal.

## Design
- Manipulated variable: generation cap (16k, then continuation to 48k from the exact token IDs of truncated attempts). The offline policy comparison is a replay on logged trajectories.
- Controlled variables: model (gpt-oss-120b), medium reasoning effort, temperature 1.0, prompts, grader configuration, problem sample fixed before any generation.
- Strongest simple baseline: *continue* policy (submit what attempt 1 gives by the cap); one-attempt accuracy and tokens; recorded per-attempt validity.
- Model / data: 100 problems. (i) All 60 OPC S1 problems (the stored o4-mini record: pass@1 26.8%, pass@8 53.3%, 28 of 60 mixed [OBS:host/PROOF.md]). (ii) 40 OPC S4 problems drawn by a seeded random draw from those with at least one human-valid proof by another model, fixed before any gpt-oss output. The S4 part selects for observed solvability, so S1 and S4 are reported separately; no claim is made about an unrestricted capability floor on hard competition proofs.
- Attempts ("seeds"): 8 independent attempts per problem, each in a fresh session with its own seed. Continuations of the same trajectory are not replications (rule 16). Every run goes through `python -m rloop job`.
- Grading (offline only):
  - Primary grader G0: reference-free, gpt-oss-120b, medium effort, one whole-proof reading (the stored IND-1 configuration), applied to every proof. It is primary because its stored verdicts are audited by the GAUDIT experiment and it applies to all problems, including S1 problems with no human-valid reference proof (about 28 of 60 for o4-mini).
  - Secondary grader G1: reference-guided with two independent readings, valid only if both accept, run where a human-valid reference proof exists.
  - Calibration: both configurations on 400 human-labelled OPC proofs from S2test and S3 (problems disjoint from the screen), stratified by reference availability, to estimate f and g with problem-clustered intervals.
  - Blind adjudication by Claude of all 8 proofs on 15 randomly chosen screen problems (120 proofs). This is not independent ground truth (earlier Claude labelling found about 20 of 40 sampled "wrong" answers to be gold or grader defects, E-0005 / E-0006). 20 human-labelled OPC proofs (10 valid, 10 invalid) are hidden in both the grader queue and the adjudication queue to measure agreement with humans.
- Logging: token IDs and top-5 log-probabilities, the boundary between thinking and the final proof, finish reasons at 16k and 48k, timing, retries, session lineage.
- Policy replay (offline, fixed in advance; attempt order set by a pre-assigned random index independent of labels): total budget B ∈ {16k, 32k, 48k}. *Continue*: one attempt up to B; if it has not completed, submit nothing, count it invalid, charge B. *Restart*: per-attempt cap b ∈ {8k, 16k}; an attempt that hits its cap is discarded and charged b; the next attempt starts; the last attempt gets the remaining budget; the first attempt to complete is submitted; if none completes, submit nothing, count invalid, charge B. Report accuracy, mean thousands of tokens, U = 100·accuracy − 0.5·ktok, and active-parameter-weighted tokens (5.1B active), with paired problem-clustered intervals, shown next to the continue baseline as an accuracy–tokens trade-off. Grader tokens are reported separately as research cost.
- Mixedness analysis: q̂_i = S_i(8−S_i)/56 on recorded labels. Corrected mixedness is reported as sensitivity bounds, not a point estimate: (1) the independent-error identity E[p′(1−p′)] = Δ²E[p(1−p)] + f(1−f) + Δ(g−f)E[p], with f and g from calibration; (2) the opposite extreme using the intra-problem false-accept correlation ρ_f measured by GAUDIT, which covers only the p_i = 0 case and is a sensitivity input only. The corrected mixedness is not point-identified when error rates vary by problem.
- Known-answer / sanity tests:
  1. Continuation instrument: cut 10 naturally completed attempts at earlier token positions and resubmit them as token IDs. The prefix must be reproduced exactly from the token IDs (no re-tokenisation), the sampling configuration must match, and prefix log-probabilities recomputed by the server must match the stored ones within a mean absolute difference of 0.05 nats. Finish reasons must be recorded. Echoing the prefix alone is not sufficient.
  2. Estimator recovery on synthetic data: completion time independent of validity gives a shortfall interval containing 0; a planted shortfall of 0.15 is recovered; a planted true mixedness 0.03 with f = 0.10 and g = 0.15 is recovered within the sensitivity bounds.
  3. Duplicated session lineages must fail the independence check.
  4. Planted human-labelled proofs (above).

## Metrics
- Primary (diagnostic, hypothesis-specific): recorded mixedness and its sensitivity bounds (C-0109, C-0113); R4 and R3 (C-0104, C-0114); yield and U from the policy replay (C-0107).
- Secondary: R2 (fraction truncated at 16k and still truncated at 48k); R5; R6 on answer-type problems; within-problem length–validity table (C-0108); mean tokens by thinking and final-proof part; S1 and S4 reported separately.

## Power gate (computed before the main run; rule 11)
- Mixedness q: the distribution-free sampling bound is s_D ≤ 0.143, so MDE ≤ 2.8·0.143/√100 ≈ 0.04 at n = 100, before label uncertainty (the candidate's own sampling estimate is about 0.02–0.03). Label uncertainty from calibration (false-accept rate f; about 240 invalid calibration proofs would give SE(f) ≈ 0.02 if f ≈ 0.10, a rough planning figure) must be added by a simulation, using the stored o4-mini S1 labels as the p_i distribution and assumed truncation fractions of 20–40%. The q readout counts as decisive only if the simulated MDE including label uncertainty is at most 0.04. Otherwise it is descriptive and the verdict is imprecise.
- R4: MDE ≈ 2.80·s_D/√m, m = problems with both an early and a late completion. Analytic planning values: about 9 points at a late-completion fraction near 0.2 (s_D ≈ 0.29, m ≈ 80) and about 17 points near 0.05 (s_D ≈ 0.35, m ≈ 34). R4 is decisive only if the dry-run-updated MDE is at most 15 points.
- Policy-replay utility difference: the same simulation gives its MDE in U units.
- **GO / NO-GO:** the main run starts only if (a) the 10-row dry run's projected cost is at most 12 GPU-hours (else cut to the 60 S1 problems and recompute the gates), and (b) at least one decision readout (q, R4, or the replay utility difference) has a simulated MDE at or below its threshold. If none does, the experiment is redesigned (for example a stronger or second grader, or more problems) and not run.

## Decision rule (outcome → next action)
| Outcome | Interpretation | Claim status change | Next stage |
|---|---|---|---|
| Corrected-bound interval for q entirely at or below 0.04 | C-0109 prediction holds in the two-attempt scope only | none (pilot; recorded observation) | S3 for training or budget methods |
| Bounds entirely at or above 0.08 with clustered lower bound above 0.04 | C-0109 prediction fails | none (pilot) | S1: redesigned prefix experiment becomes admissible |
| Bounds span 0.04 and 0.08 | imprecise; report the adjudicated sample size a decision needs | none | S8 |
| Recorded q well above corrected q | supports the grader-noise identity (C-0113) | none (pilot) | re-read every stored mixedness number through the correction |
| R4 and R3 near 0 with R4 powered | C-0114 prediction fails; completion-censoring (C-0104) survives; yield part of C-0107 read from the replay | none (pilot) | S3: completion-aware budget pilot |
| R4 ≤ −15 and shortfall > 0 | C-0104's independence prediction fails; late completions are worse | none (pilot) | restart policy becomes a pilot candidate against continue and short-m@k without voting (arXiv:2505.17813) |
| P(answer wrong given invalid) < 0.3 | C-0112 prediction fails | none (pilot) | none |
| Truncation under 10% | the cap readouts R3/R4 are imprecise or uninformative, not infeasible | none | S8 |
| Continuation instrument or logging fails sanity tests | infeasible as designed | none | fix and re-register |
| Execution provenance or logs unrecoverable | infeasible; numbers descriptive only | none | re-run |

## Budget
- Max GPU-hours: 12 (hard stop; the per-experiment cap is 16). Projected 4–10 from 12.8M generation tokens at 16k, continuation of truncated attempts to 48k, and about 1.2M–2.4M grading tokens (1,200 proofs, one or two readings, about 1k output tokens each), assuming 2–4k tokens per second per GPU, which is a guess until the dry run measures it.
- Max wall-clock: 2 days.

## Pseudocode
```
fix problem list (S1 all 60; S4 seeded draw of 40 with >=1 human-valid proof) before any generation
dry run: 10 rows -> throughput, logging, continuation instrument test; compute GO/NO-GO
for each problem, for j in 1..8: generate to 16k; log tokens, logprobs, finish reason
for each attempt truncated at 16k: continue from exact token IDs to 48k; log
calibrate G0 and G1 on 400 human-labelled proofs; estimate f, g with clustered intervals
grade every proof with G0 (and G1 where a reference exists); adjudicate 15 problems blind; hidden planted proofs
compute q_hat, sensitivity bounds, R2..R6; replay continue and restart policies (B, b grids) with full charging
run planted-effect tests; report S1 and S4 separately, grader tokens as research cost
```
~~~

## Vote for the next stage

Both experiments are zero-GPU or a single queued job, and the main uncertainty is the data from our own generator. The audit finishes first, and the screen's analysis needs it, so I vote to analyse results when they arrive rather than design more experiments now. Part P method hypotheses are premature without the screen's truncation and mixedness numbers, and the prefix redesign is also best done after the screen. One issue should reach the PI: the nine hypotheses came from an unapproved synthesis.

```vote
next: S8
focus: [C-0102, C-0109, C-0111, C-0113]
reason: "The audit of stored grader verdicts and the 8-attempt screen of gpt-oss-120b proofs are queued; the cheapest way to reduce the main uncertainty (how mixed, how truncated and how reliably graded our proofs are) is to analyse their results as they arrive."
est_cost_gpu_h: 10
unresolved_fatal: []
kill: []
park: []
kill_direction: false
exploration_exception: false
calibration_passed: null
split: []
priority: high
escalate: true
escalate_reason: "The nine proof hypotheses C-0104 to C-0112 were added by an iteration-44 synthesis that failed its faithfulness check twice and was applied anyway. They are treated as working hypotheses only; please confirm that this is acceptable or ask for a reconciliation."
```