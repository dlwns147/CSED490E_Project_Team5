# Synthesis: S2 problem discovery, iteration 32 (main thread, Part A, standard no-check setting)

## Summary
Both candidates looked for open problems in Part A, which covers inference-time answer methods for a frozen model. Both worked in the standard no-check setting and drew on E-0049, the stored-row diagnostic of buying a second attempt on Euler. E-0049's registered endpoints were judged infeasible, so its numbers are descriptive only.

The candidates agree on three things. First, apparent headroom must be checked against grading and cost accounting before anyone acts on it. Second, the question of whether a second attempt pays is still open. Third, the cheapest way forward is one fresh, fully logged generation run that several diagnostics can share.

They differ in focus:
- **A** starts from an anomaly. Progressive-Hint Prompting (PHP) beats fresh resampling on Euler, and A asks whether hints change how the second attempt terminates.
- **B** asks more general questions about information timing, recovery after visible failures, and dependence between attempts that share history.

One reviewer judged A's headline contradiction fatally flawed, because it relied on endpoints that E-0049 had withdrawn and it ignored selective preservation of the first answer. The other reviewer found the flaw fixable once P1 is restated in utility, where it is only about +0.8 utility units. I keep A's hint/termination question as an exploratory problem, rewritten without the withdrawn premise. I am moderately confident that the shortlist below is the right order.

Throughout, U = 100·acc − 0.5·ktok, where acc is accuracy as a fraction and ktok is thousands of tokens, with every stage's tokens charged.

---

## 1. Convergent (both candidates)

**C1. Apparent no-check headroom may be inflated by grading and accounting defects, and this must be settled before any method claim.**
- E-0049 stored only a 300-character prefix of each output and never logged retry calls, so its fully charged endpoints are infeasible [OBS:experiment/exec_stdout.md].
- Both candidates connect this to C-0048. That hypothesis says hindsight selection preferentially picks attempts that were misgraded or undercharged, which would inflate the measured headroom.
- B gives the exact correction identity for a frozen policy π compared with a baseline b: ΔU_recorded − ΔU_validated = 100·E[e_π − e_b] + 0.5·E[m_π − m_b] [INFER]. Here e is recorded-minus-validated correctness and m is omitted thousands of tokens. B adds that any oracle choice has to be recomputed after correction [INFER].
- A proposes a blinded re-grade of discordant pairs, meaning pairs where exactly one attempt is correct.

**C2. Whether information that would justify buying a second attempt is observable early enough is still unknown.**
- C-0047 (decision-relevant information arrives only after the second attempt is bought) and C-0048 are both still hypothesized.
- E-0049 recorded a hindsight ceiling H = 3.81 U and a partition ceiling A = 0 for one shorter-attempt selector. Neither value is validated [OBS:experiment/results/report.json].

**C3. Fresh, fully logged generation is the cheapest route forward.**
Both candidates call for a fresh run that logs finish reasons, all tool outputs, retries, per-token logprobs and every token cost. Both note that this one run could serve several diagnostics.

**C4. E-0049's `report.json` must not be reused as a pass.**
The file still says `"pass": true`, although the executor withdrew the registered endpoints. Both candidates flag this contradiction [OBS:experiment/results/report.json] [OBS:experiment/audit_codex.md].

## 2. Divergent (from one candidate only; survived review)

**A-P1 (rewritten). Does a hint-conditioned second attempt behave differently from a fresh second attempt on Euler, and through which channel?**
- **Descriptive numbers.** These are single-seed and unaudited [OBS:experiment/results/report.json]:
  - PHP: 59.4% at 23.5k tokens, so U = 47.6.
  - ONE (single attempt) on the same seed 5: 51.8% at 10.0k tokens, so U = 46.8.
  - ASC-2 (two attempts plus a selector): 54.8% at 27.2k tokens, so U = 41.2.
- **On utility, PHP's edge over ONE is only about +0.8 U.** That is consistent with G-0007, a graveyard entry for provenance-gated PHP, which recorded about +1 U per seed against a minimum detectable effect (MDE) of about 4.7 U at n = 170, and was closed as imprecise.
- **Graveyard status.** This problem is therefore an attempt to meet G-0006's revive condition. G-0006 holds the hint-adoption mixture mechanism, and it can be revived only if a two-component model (adoption plus recomputation) predicts held-out hint-perturbation outcomes within 8 points. The problem is not a new utility claim.
- **Three explanations to separate:**
  - (a) Preservation: the first answer is kept when the second attempt is worse. This was raised by the second reviewer, and it alone can raise final accuracy without any better computation [INFER].
  - (b) A termination channel: a numeric anchor turns non-submitting attempts into submitted answers [SPEC].
  - (c) Evaluation or budget artefacts: a different grader or a different generation cap.
- **0-GPU check.** Cross-tabulate the stored PHP-versus-ONE difference by the first attempt's finish reason and submitted status, and verify that readers and caps match.
- **Fresh check.** Run no-hint, real-hint and random-number-hint arms with full logs. The predictions "most of the gain sits in non-submitting first attempts" and "a random hint gives at least half of it" are exploratory targets. No model derives them yet.

**A-P3. The shorter-attempt rule may have a sign that depends on difficulty.**
- C-0054 reports that the shorter attempt is right in 0.661 of MathConstruct one-right pairs.
- On Euler, ALWAYS-SHORTER (two attempts, keep the shorter) scores 52.0% against 51.5% for ONE, at about twice the tokens [OBS:experiment/results/report.json].
- A published study finds that shorter chains are more often correct within a question [FACT:arXiv:2505.17813].
- **Reviewer caveat.** A conditional selection rate and an overall accuracy increment are not comparable, because the increment also depends on how often pairs are discordant [INFER]. So no sign reversal has been shown yet.
- **0-GPU check.** Stratify the within-pair shorter-is-right rate by tercile of p̂, the per-problem success rate estimated on held-out seeds (cross-fitted, so the estimate does not reuse the pair being scored). Check first that enough held-out seeds exist. Compute the MDE before running. Coordinate with T03 (latent shortcut mode) and with C-0073 (termination explains shortness).

**A-P4. Confidence that discriminates may still lose on utility.**
- **Gain formula.** The gain over a random member of an exchangeable pair is about 100·P(discordant)·(r − 0.5), where r is the selector's within-pair accuracy. A second attempt costs about 5.25 U (10.5k tokens × 0.5). So with r = 0.75, buying the second attempt breaks even only if P(discordant) > 0.21 [INFER].
- **Scope of the formula.** It does not cover the comparison with PROV2, the existing provenance-based selector. That baseline has to be made explicit.
- **0-GPU check.** Count discordant Euler pairs in the stored rows.
- **Ownership.** The reversal question belongs to T03, through C-0083 (final-message confidence reversed within Euler pairs).

**B-1. Information timing.**
- **Diagnostic.** For nested partitions F_s ⊆ F_t, where F_t is the information available at checkpoint t, define A_t = E[(E[D|F_t])₊] for a fixed selector. Here D = 100(Y_selected − Y₁) − 0.5·K₂ is the second-attempt payoff, Y is correctness and K₂ is the second attempt's thousands of tokens. A_s ≤ A_t ≤ E[D₊] follows from Jensen's inequality [INFER].
- **What C-0047 would predict.** Early partition value stays below 2.0 U, the threshold already used in the project's acquisition claims, while late partition value exceeds it.
- **Reviewer caveats:**
  - The diagnostic is retrospective. Reaching a later checkpoint means paying for the prefix of the second attempt, so a separate fully charged continuation payoff is needed.
  - A gap between early and late value alone does not separate late-arriving information from ordinary predictive improvement as more of the trace becomes visible.
  - DeepConf already filters traces by confidence during generation, so the novelty claim needs a sharper statement [FACT:arXiv:2508.15260].
- **Related work.** See also work on allocation across reasoning directions [FACT:arXiv:2506.15707].

**B-2. Are visible process failures more recoverable than completed wrong answers?**
- This is C-0059's registered prediction: P(Y₂=1 | Y₁=0, failure) − P(Y₂=1 | Y₁=0, submitted) ≥ 0.10.
- **B's contribution.** Even if the prediction holds, it does not imply positive utility. The relevant payoff also includes selection harm and cost: E[100·S·(Y₂ − Y₁) − 0.5·K₂ | failure], where S = 1 when the selector picks attempt 2 [INFER].
- **Reviewer requirement.** Failure and submitted-answer cells need an explicit precedence rule, because a tool error and a submitted answer can occur in the same attempt.
- **Related work.** Repeated sampling raises coverage, but selection without a verifier is limited [FACT:arXiv:2407.21787].

**B-4. Does shared execution history make agreement misleading?**
- **Model.** For C-0052 (latent lineage state Z, currently parked): under conditional independence given Z, the excess of wrong-answer collisions for shared-state over independent-state attempts equals Σ_{a wrong} Var_Z(w_{iZa}) ≥ 0 [INFER]. Here w_{iZa} is the probability of wrong answer a on problem i in state Z.
- **Status.** B itself says this is not run-ready, because no practical effect margin is set and the matched-state protocol is not specified.
- **Part B link.** Any implication for label-free RL belongs to T01. TTRL reports gains beyond initial majority accuracy, so inference-time dependence does not bound training [FACT:arXiv:2504.16084].

## 3. Conflicts (not resolved here)

| Conflict | Cheapest resolving action | Cost |
|---|---|---|
| Is PHP's Euler gain a real contradiction with "adoption only" (A), or is it explained by selective preservation and inconclusive mechanism evidence (second reviewer)? | 0-GPU decomposition of stored PHP rows into preserved-first-answer, changed-to-correct and changed-to-wrong cells, split by first-attempt finish reason | 0 GPU, about 1 h CPU |
| What −2.76 U and −2.00 U mean. A reads them as conditional means after failure and after submission. The second reviewer says the code computes population-weighted cell contributions E[1_F·D] | Read `experiment/results/euler_identification_diagnostic.py` and recompute the conditional means | 0 GPU, minutes |
| Which candidate should anchor the synthesis: A (first reviewer) or B (second reviewer) | Not a factual question. Both are kept here, and the ranking below decides by information per cost | — |
| A says the TTRL-family papers "assume labels are valid". The second reviewer says the tool-verification paper explicitly studies unreliable pseudo-labels | Read the abstract of arXiv:2603.02203. The second reviewer has already done so: the paper studies unreliable consensus labels, not defective gold labels [FACT:arXiv:2603.02203] | Done. A's wording is corrected to "they do not address defective gold labels or omitted costs" |

## 4. Dropped
- **A's premise that "no observable first-attempt cell makes a fresh second attempt pay".** Dropped because it used E-0049 endpoints that were withdrawn, and it covered only one selector.
- **A's P1 framing as "+7.6 points".** Dropped and restated in utility (about +0.8 U), as rule 10 requires.
- **A's claim that termination is "the most plausible channel".** Downgraded to speculation, because no finish-reason evidence was stored.
- **A's P2 design as stated** (compare defect rates in discordant versus concordant pairs using a discordant-only sample). It cannot identify the comparison without a concordant sample. The question survives under C1 with B's contribution-weighted identity.
- **A-P5 (label-free RL versus wrong-mode agreement).** Owned by T01, so it is not duplicated here.
- **B's citation of PHP as closest work for accounting and grading distortion.** Not related work for that problem.
- **A's parking-lot item on E-0045 checker artefacts.** It belongs to setting (ii), the self-built-test extension, so it is out of the main scope.

No fabricated citations were found. The one suspected citation, arXiv:2603.02203, was verified by the second reviewer.

## 5. Ranked shortlist

| Rank | Problem | Why here | Cost to establish |
|---|---|---|---|
| 1 | **Fresh, fully logged Euler collection with differential grading and cost correction** (C1 / C-0048 identity) | Every other diagnostic needs it, and the directives prefer fresh logged generation | About 3–8 GPU-h planning estimate, with no throughput basis yet; validation effort is extra |
| 2 | **Hint versus fresh second attempt: preservation, termination or artefact** (A-P1) | The concrete Euler anomaly named by the directive, and a test of G-0006's revive condition | 0 GPU first; the fresh arms ride on rank 1 |
| 3 | **Discordance rate and the confidence break-even point** (A-P4) | Pure arithmetic on stored rows that tells us whether any selector can pay on Euler | 0 GPU |
| 4 | **Difficulty-stratified shortness sign** (A-P3) | Bears on Part A selectors and on T01's candidate reward | 0 GPU, after a seed-availability check |
| 5 | **Information timing with a fully charged continuation payoff** (B-1) | Scientifically the deepest question, but it needs a sharper falsifier and a sequential payoff | 4–8 GPU-h planning estimate on MathConstruct |
| 6 | **Failure recoverability with a precedence rule** (B-2 / C-0059) | Prediction already registered, but failures may be rare | Shares rank 1 |
| — | Lineage dependence (B-4 / C-0052) | Parked until an effect margin and a matched protocol exist | 6–12 GPU-h |

**Why this order.** Ranks 1–4 cost little or nothing, or are shared with other work, and ranks 2–4 sort out signals already in the ledger. Rank 1 comes first because without complete accounting none of the U comparisons can be interpreted. B-1 has high significance but its falsifier is not yet defined, so it ranks below the cheap checks. No experiment may run until its MDE ≈ 2.80·s_D/√n is computed with a paired, problem-clustered bootstrap. At n = 170 and s_D ≈ 9.46 U, the MDE is about 2 U. That exceeds PHP's +0.8 U, so A-P1 is powered only as a decomposition question, not as a utility effect.

## 6. Knowledge updates

```claims-jsonl
{"op":"add","id":"C-0085","kind":"question","title":"Hinted vs fresh second attempt on Euler","statement":"On the 170 Euler problems in the standard no-check setting, it is unknown whether PHP's descriptive advantage over fresh resampling (59.4% at 23.5k tokens vs ASC-2 54.8% at 27.2k, single unaudited seed) comes from preserving the first answer, from a hint changing whether the second attempt terminates with a submitted answer, or from grader or budget artefacts.","status":"open","evidence":[{"type":"log","ref":"experiment/results/report.json"}],"parents":["C-0047"],"predictions":["If the termination channel holds, most of the PHP-minus-ONE accuracy difference is concentrated in first attempts with no parsable submitted answer, and a random-number hint reproduces at least half of it (exploratory targets, not model-derived)."],"falsified_by":"A matched, fully logged comparison in which the hint-versus-fresh accuracy difference is explained entirely by preserved first answers or vanishes under matched readers and generation caps.","source":"A"}
{"op":"add","id":"C-0086","kind":"question","title":"Difficulty-dependent sign of shortness selection","statement":"It is unknown whether the within-pair rate at which the shorter attempt is correct depends on per-problem difficulty, which would reconcile the 0.661 rate on MathConstruct with the near-zero gain of keep-the-shorter on Euler (52.0% vs 51.5% for one attempt).","status":"open","evidence":[{"type":"log","ref":"experiment/results/report.json"}],"parents":["C-0054","C-0073"],"predictions":["On stored rows, the shorter-is-right rate in the lowest tercile of cross-fitted per-problem success rate is below 0.5 while in the highest tercile it is above 0.6."],"falsified_by":"The stratified shorter-is-right rates are equal across difficulty terciles within a computed MDE.","source":"A"}
{"op":"add","id":"C-0087","kind":"question","title":"Euler discordance bounds selector utility","statement":"On Euler in the no-check setting, a pair selector with within-pair accuracy r gains about 100*P(discordant)*(r-0.5) utility units over a random pair member while a second attempt costs about 5.25 units, so a selector with r=0.75 can only break even if more than 21% of attempt pairs are discordant; the Euler discordance rate is not yet counted.","status":"open","evidence":[{"type":"log","ref":"experiment/results/report.json"}],"parents":["C-0060","C-0083"],"predictions":["The stored Euler discordance rate is below 0.21, which explains why tail confidence discriminates yet yields no utility gain."],"falsified_by":"A stored Euler discordance rate above 0.21 together with a still non-positive utility gain for a selector with r of about 0.75.","source":"A"}
{"op":"add","id":"C-0088","kind":"question","title":"Fully charged information-timing boundary","statement":"For a fixed terminal selector on fresh no-check attempt pairs, it is unknown whether the partition value of information available before or early in a second attempt stays below 2.0 utility units while value from later checkpoints exceeds it after charging the generated prefix.","status":"open","evidence":[{"type":"log","ref":"knowledge/claims.jsonl"}],"parents":["C-0047"],"predictions":["Early-checkpoint partition value is below 2.0 U and the fully charged late-checkpoint continuation value exceeds 2.0 U on held-out problems."],"falsified_by":"An early-checkpoint partition achieves at least 2.0 U of fully charged held-out gain, or no checkpoint does despite adequate power.","source":"B"}
{"op":"add","id":"C-0089","kind":"problem","title":"Differential grading and cost correction of headroom","statement":"The difference between recorded and validated utility gains of a frozen no-check policy over a baseline equals 100 times the difference in their misgrading rates plus 0.5 times the difference in their omitted thousands of tokens, and none of these components has been measured for the Euler acquisition comparisons because E-0049 lacked full outputs and retry logs.","status":"open","evidence":[{"type":"log","ref":"experiment/exec_stdout.md"}],"parents":["C-0048"],"predictions":["On a fresh fully logged Euler collection, the contribution-weighted correction reduces the hindsight ceiling by at least 1 utility unit."],"falsified_by":"Contribution-weighted validation bounds the differential correction below 1 utility unit and leaves the accuracy-tokens ranking of ONE, PHP and ASC-2 unchanged.","source":"both"}
{"op":"update","id":"C-0059","notes":"Iteration 32 synthesis: a rescue contrast of at least 10 points does not imply positive utility, because the relevant payoff is E[100*S*(Y2-Y1) - 0.5*K2 | failure] including selection harm and cost; failure and submitted-answer cells need an explicit precedence rule because a tool error and a submitted answer can co-occur. Testing requires fresh fully logged collection."}
{"op":"update","id":"C-0052","notes":"Iteration 32 synthesis: under conditional independence given the shared state Z, the excess wrong-answer collision equals the sum over wrong answers of Var_Z(w_iZa) >= 0; remains parked until a practical effect margin and matched-state branching protocol are specified."}
```

```refs-jsonl
{"id":"arXiv:2304.09797","title":"Progressive-Hint Prompting Improves Reasoning in Large Language Models"}
{"id":"arXiv:2508.15260","title":"Deep Think with Confidence"}
{"id":"arXiv:2504.16084","title":"TTRL: Test-Time Reinforcement Learning"}
{"id":"arXiv:2603.02203","title":"Tool Verification for Test-Time Reinforcement Learning"}
{"id":"arXiv:2505.17813","title":"Don't Overthink it. Preferring Shorter Thinking Chains for Improved LLM Reasoning"}
{"id":"arXiv:2506.15707","title":"Every Rollout Counts: Optimal Resource Allocation for Efficient Test-Time Scaling"}
{"id":"arXiv:2407.21787","title":"Large Language Monkeys: Scaling Inference Compute with Repeated Sampling"}
```

~~~brief
**What changed.** The PHP advantage on Euler (Progressive-Hint Prompting, which feeds the first answer back as a hint) turned out to be only about +0.8 utility units, not a large gap. The Euler question is now a set of concrete, mostly zero-GPU problems instead of one anomaly.
**Question.** Which open problems in answer-time methods without any checker are real and cheap to settle on the 170 Euler problems?
**Result.** We have five open questions:
- Does a hinted second attempt beat a fresh one by keeping the first answer, by turning attempts that never submit an answer into ones that do, or through grading or budget artefacts?
- How often do two attempts disagree in correctness? Below about 21%, no pair selector can pay for a second attempt.
- Does "keep the shorter attempt" change sign with problem difficulty?
- Does useful information arrive only after most of a second attempt's cost is spent?
- How much of the apparent headroom is grading error or uncharged tokens?
**Why we think so.** Reasoning and unaudited single-seed numbers from E-0049 (the stored Euler second-attempt diagnostic, whose registered endpoints were infeasible). Nothing has been tested by an audited experiment.
**What would prove it wrong.** Matched readers and caps erase the hint effect; the disagreement rate exceeds 21% yet selectors still lose; shortness rates are flat across difficulty.
**Disagreements.** One model treats the PHP contradiction as fatally overstated, because keeping the first answer explains it. The other treats it as fixable.
**Next.** Three 0-GPU checks on stored rows (about 1 hour CPU), then one fresh, fully logged Euler run (about 3–8 GPU-hours, not yet power-checked).
~~~