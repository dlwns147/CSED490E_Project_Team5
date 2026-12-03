I've finished my reading; this is the Stage P answer for thread T08.

# Stage P — Thread T08 (C-0024: the answer reader is part of the policy)

## Summary
C-0024 is an open problem: when a policy uses the answer reader to decide what to do (build a hint, stop on agreement, vote, or compute a training reward), re-grading its stored final answers with a corrected reader does not tell you what the policy would have scored with the corrected reader in the loop. The original OR case (Progressive-Hint Prompting, PHP, on OR word problems) is already settled: the audited experiment E-0026 ran PHP with the corrected reader inside the loop. So the useful remaining question is a general one: which of the project's current baselines depend on the reader, and does that dependence change their place on the accuracy–tokens frontier?

The most consequential case is MathConstruct. There, stop-at-agreement (ASC-2) decides "agreement" by exact equality of the whitespace-stripped boxed text [OBS:poc/gate_nc.py:136-138]. Constructions can be written many ways, and many problems have several valid constructions. I propose five hypotheses (C-0131–C-0135), each with a model and a prediction it can fail. Two of them, reader granularity versus genuine multiplicity of valid answers, can be separated by one cheap measurement on a fresh MathConstruct attempt pool. How sure I am: the identification argument (C-0131) is a derivation; everything about MathConstruct is reasoning backed by one code reading and by aggregate numbers recorded in the directives, with no new measurement.

## Analysis

### Setting and model (shared by all hypotheses)
- **Reader.** A reader R maps an attempt's output text to an answer class (a value or an object). A policy π is *reader-coupled* if any action depends on R: hint content (PHP), stopping (ASC / ESC, arXiv:2401.10480), plurality or short-m@k voting (arXiv:2505.17813), or a majority-vote training reward (TTRL, arXiv:2504.16084).
- **Utility.** U = 100·accuracy − 0.5·thousands of tokens, all stages charged.
- **Two ways to evaluate a reader change from R₀ to R₁.** Re-scoring (run with R₀, grade with R₁) gives U_rs. Re-running (R₁ in the loop) gives U_rr.
- **Divergence rate.** d is the fraction of problems where R₀ and R₁ disagree on at least one read that the policy acts on.
- **Identity under common random numbers.** Off the divergent rows the two trajectories are identical, so

  U_rr − U_rs = d·(E[u_rr | divergent] − E[u_rs | divergent]), and |U_rr − U_rs| ≤ d·(100 + 0.5·Δc_max) [INFER].

**Agreement under a sound reader.** A sound reader never merges a correct answer with a wrong one. For problem i:
- p = per-attempt success probability;
- κ_c = probability that two independent correct attempts are read as the same answer;
- κ_w = the same for two wrong attempts;
- c = cost of one attempt in thousands of tokens.

ASC-2 takes two attempts, stops if they agree, and otherwise returns a third attempt's answer. Compared with one attempt (ONE):

- Δacc_i = p(1−p)·[p·κ_c − (1−p)·κ_w]
- E[tokens] = c·(3 − P_agree), where P_agree = p²κ_c + (1−p)²κ_w

[INFER]. This extends the single collision parameter s of the parked C-0039 (static-oracle headroom), which did not split collisions by correctness. If κ_c → 0, agreement carries no information: ASC-2 then costs about 3c for at most ONE's accuracy.

**What the MathConstruct record implies.** These numbers are rough inferences from the aggregates stated in `process/directives.md` for E-0047, not a measurement:
- ONE is about 79% at 5.30k tokens. ASC-2 matches GATE-SHORT's accuracy (about +1.9 points over ONE) at about 14.8k tokens.
- With equal attempt costs, that gives P_agree ≈ 3 − 14.8/5.3 ≈ 0.2. With κ_w ≈ 0, this means κ_c ≲ 0.3 [INFER].
- The C-0058 headline, "same accuracy as ASC-2 with 7.65k fewer tokens", therefore rests partly on how ASC-2 reads agreement.
- If a better reader raised P_agree from 0.2 to as much as about 0.8, ASC-2 would save up to about 0.6·5.3 ≈ 3.2k tokens (about 1.6 U). GATE-SHORT's token advantage would shrink to roughly 4.5k but would not vanish [INFER].

### C-0131 — Which reader effects stored attempts can answer (the "boring", structural hypothesis)
- **Mechanism.** Some policies never feed a read value back into generation: ASC-2, ESC, plurality, short-m@k. For these, attempt k is the same seeded draw whatever the reader, so the policy's utility under any reader is exactly a re-simulation over a pool of independent attempts [INFER]. Only feedback policies have a part that stored attempts cannot answer:
  - PHP hints: bounded by d·(100 + 0.5·c_max);
  - majority-reward training: no bound.

  This narrows C-0024 to the feedback channel.
- **Unique prediction.** A live ASC-2 run with reader R in the loop and the offline re-simulation over the same seeds take the same action on at least 99% of problems.
- **Falsified by.** Action disagreement above 1% of problems. That would mean generation does depend on the run state (batching or caching nondeterminism, seed reuse), and offline re-simulation would be invalid.
- **Evidence.** None yet. The argument is reasoning only.
- **Prior plausibility.** High for the identity. The real risk is the implementation.

### C-0132 — Reader granularity creates false disagreements on MathConstruct
- **Mechanism.** Text equality splits the same object written two ways: element order in a set, tuple formatting, equivalent numeric forms. So κ_c is low because of the reader, not the mathematics. This reader makes ASC-2, short-m@k and TTRL-majority look worse than these methods are, and a better reader changes what the policy does.
- **Unique prediction.** On fresh gpt-oss-120b MathConstruct attempts, take problems with at least two checker-valid attempts.
  - Under text equality, the problem-averaged κ_c is below 0.4.
  - Under a validity-blind canonical-object reader, κ_c rises by at least 0.3. This reader uses the answer-type parser only, never the checker's verdict or the gold answer, and normalises element order where the answer type defines it.
  - Re-simulated ASC-2 tokens fall by about c·ΔP_agree.
- **Falsified by.** A rise in κ_c below 0.1 with the 95% upper limit below 0.2.
- **Evidence.**
  - The reader is exact whitespace-stripped text equality [OBS:poc/gate_nc.py:136-138].
  - The planning document already says majority vote is unreliable on MathConstruct because valid constructions differ as text [OBS:host/rloop/review/PARTB_PLAN.md:5].
- **Prior plausibility.** Moderate. Text variants of the same object are plausible for set and sequence answers.

### C-0133 — Genuine solution multiplicity makes agreement uninformative under any sound reader
- **Mechanism.** Constructive problems admit many distinct valid objects (MathConstruct, arXiv:2502.10197). Two valid attempts usually produce *different* objects, so κ_c stays low even under a perfect canonicaliser. Agreement-based baselines on MathConstruct are then weak for a mathematical reason, not because of a reader artifact.
- **Unique prediction.** Under the canonical-object reader, κ_c stays below 0.4. The number of distinct valid canonical objects per problem grows with the number of attempts k: in at least half of the problems with at least 3 valid attempts out of 4, at least 3 of those valid objects are distinct.
- **Falsified by.** A canonical-reader κ_c with a 95% lower limit above 0.5.
- **Relation to C-0132.** The two can hold partly at once, for example text κ_c = 0.05 and canonical κ_c = 0.35. They are separated by two different quantities: the reader effect Δκ_c (C-0132) and the level of κ_c under the canonical reader (C-0133).
- **Prior plausibility.** Moderate to high for families with large solution spaces.

### C-0134 — Degenerate wrong answers attract agreement
- **Mechanism.** Wrong attempts collide on cheap answers: "no such construction exists", an empty object, or the trivial or minimal object. On those problems κ_w > κ_c. Membership in the plurality then correlates *negatively* with validity within the problem.
- **Unique prediction.** Using the replicator-covariance ratio of C-0081 (S(R)/S(GOLD), where S(R) is the problem-averaged within-problem covariance of a reward R with correctness), the frozen-model ratio for a plurality-membership reward with k = 4 is below 0.5 overall. It is also negative on the problems whose plurality class is degenerate, and those are at least 5% of problems.
- **Falsified by.** A degenerate plurality on fewer than 5% of problems, or an overall ratio of at least 0.8.
- **Relation to C-0076.** C-0076 (degenerate-answer reward exploitation) is about what *training* does. This hypothesis is a frozen-model prediction that can be checked before any training run.
- **Prior plausibility.** Low to moderate. It matters mostly for the TTRL baseline in thread T06.

### C-0135 — On OR, reader feedback is small and gold-answer defects dominate (boring; proposed for parking)
- **Mechanism.** On OR the corrected reader changes the base read on about 1.0% of problems: 27 of 2,596 seed-1 attempts flipped [OBS:host/rloop/experiments/E-0005/results.md]. The bound is therefore about 0.010·(100 + 0.5·2.4) ≈ 1.0 U, and the realised effect should be smaller. Meanwhile about half of sampled one-attempt OR errors are gold or benchmark defects (20 of 40) [OBS:host/rloop/experiments/E-0006/results.md], so gold noise, not reader coupling, limits every OR contrast.
- **Unique prediction.** On the divergent rows, re-running PHP with the same round seed under the old reader and under the new reader changes population utility by less than 0.5 U.
- **Falsified by.** A difference of at least 0.5 U.
- **Evidence.**
  - The re-scored upper bound from E-0005 (≤ 82.38 U, round seed 71) and the re-run from E-0026 (82.60 U, seed 73) differ by about 0.2 U. That difference is confounded by the change of seed [OBS:E-0005, E-0026].
  - E-0026 already measures corrected PHP directly (PHP − ONE: +0.96 accuracy points, U +0.36 [−0.13, +1.32]) [OBS:E-0026].
- **Prior plausibility.** High, and low in value: no active thread uses OR.

**Dropped before entering the ledger.** "The hint channel explains PHP's OR gain." E-0005 already attributed 20 of PHP's 56 repairs to the reader artifact, and E-0026 re-measured corrected PHP in the loop, so nothing is left to test.

### Discrimination table

| Hypothesis | M1: κ_c under text vs canonical reader, fresh MathConstruct pool (CPU) | M2: S(MAJ)/S(GOLD) and degenerate pluralities, same pool (CPU) | M3: live ASC-2 vs offline re-simulation on the same seeds (≈1 GPU-h) | M4: OR PHP same-seed old/new reader re-run on divergent rows (≈0.3 GPU-h) |
|---|---|---|---|---|
| C-0131 | — | — | **decides** | partly (feedback bound) |
| C-0132 | **decides** (Δκ_c ≥ 0.3) | — | — | — |
| C-0133 | **decides** (canonical κ_c < 0.4) | weak | — | — |
| C-0134 | weak (κ_w) | **decides** | — | — |
| C-0135 | — | — | — | **decides** |

**Most discriminating per GPU-hour: M1 together with M2.** One CPU pass over a fresh MathConstruct pool with at least 4 attempts per problem and offline checker labels decides C-0132, C-0133 and C-0134. It costs 0 GPU-hours if T05's or E-0102's fresh MathConstruct rows have at least 2 attempts per problem (unknown — the cheapest check is to read their manifests). Otherwise it costs about 2–4 GPU-hours (276 instances × 4 attempts × about 5.3k tokens with gpt-oss-120b; planning estimate). Planning precision: with about 150 problems that have at least 2 valid attempts, the 95% half-width of a problem-averaged κ_c is at most about 0.08. That is enough to separate a 0.3 rise from a 0.1 rise. Stage D computes the real minimum detectable effect from a problem-clustered bootstrap.

### Closest prior work (abstracts read in this session) and how this differs
- Self-consistency (arXiv:2203.11171) and early-stopping self-consistency (arXiv:2401.10480) take answer extraction and equality as given.
- Universal Self-Consistency (arXiv:2311.17311) replaces extraction with an LLM referee. Under CHARTER §3e that is a check, so it can only be a comparator.
- Latent Self-Consistency (arXiv:2508.18395) learns an embedding-based consistency for long answers.
- MARIO Eval (arXiv:2404.13925) and xVerify (arXiv:2504.10481) improve the reader used for *grading*, not the reader inside the policy.

None of these abstracts separates re-scoring from re-running for reader-coupled policies, or splits agreement value by correctness-specific collision rates κ_c and κ_w. I have not read the full papers, so the novelty claim is provisional.

## Open questions
- Do fresh MathConstruct pools with at least 2 attempts per problem already exist in T05 (E-0100/E-0101) or T06 (E-0102)? The cheapest check is to read their manifests.
- Re-simulating ASC-2 on the stored E-0047 pool would answer C-0132 and C-0133 at 0 GPU-hours. However, the 12-03 directive forbids further stored-row diagnostics, so that is the operator's decision. I flag it below.
- Can a validity-blind canonical reader be specified for every MathConstruct answer type without seeing the checker's verdicts? Stage D must freeze it a priori.

## Ranked shortlist
1. **C-0132 vs C-0133** (reader granularity vs genuine multiplicity). One CPU pass decides whether the ASC-2, short-m@k and TTRL-majority baselines on MathConstruct are reader artifacts. That determines whether T05's and T06's baseline comparisons are fair.
2. **C-0134** (degenerate attractors). It uses the same pool and tells T06 whether the majority-reward baseline has the right sign.
3. **C-0131** (offline identification). It is a known-answer check that licenses evaluating reader changes offline for every non-feedback baseline.
4. **C-0135** (OR). I propose parking it: no active thread uses OR, and E-0026 measured corrected PHP directly.

**Effect on other threads.**
- T05 (C-0100): its ASC-2 / short-m@k baselines on MathConstruct must use a fixed, reported reader, with κ_c reported.
- T06 (C-0101): its TTRL-majority arm needs the same, and C-0134 bears on C-0076 (degenerate-answer reward exploitation).

## Knowledge updates

```claims-jsonl
{"op":"add","id":"C-0131","kind":"hypothesis","title":"Reader effects identified offline except feedback","statement":"For policies whose attempt generation never conditions on a read answer value (stop-at-agreement ASC-2, ESC, plurality and short-m@k voting), the utility under any answer reader is exactly identified by re-simulating the policy over a pool of independently seeded attempts, so a reader change affects only stopping and selection; only policies that feed read values back into generation (PHP hints, majority-vote training rewards) have an unidentified part, bounded for one-step hints by d*(100+0.5*c_max) utility units, where d is the fraction of problems on which old and new readers disagree on any read the policy acts on and c_max is the largest extra cost in thousands of tokens.","status":"hypothesized","evidence":[{"type":"reasoning","ref":"common-random-numbers identity U_rr - U_rs = d*(E[u_rr|divergent]-E[u_rs|divergent])"}],"parents":["C-0024"],"predictions":["A live ASC-2 run with reader R in the loop and the offline re-simulation over the same seeds take the same stop or continue action and return the same answer on at least 99% of problems."],"falsified_by":"Action or returned-answer disagreement between the live reader-in-loop ASC-2 run and the offline re-simulation on more than 1% of problems with identical seeds.","source":"A"}
{"op":"add","id":"C-0132","kind":"hypothesis","title":"Text-equality reader splits identical MathConstruct answers","statement":"On MathConstruct with gpt-oss-120b in the no-check setting, the agreement reader used for ASC-2 (exact equality of whitespace-stripped boxed text) splits identical answer objects written differently, so the collision probability kappa_c of two checker-valid attempts is below 0.4 under text equality but rises by at least 0.3 under a validity-blind canonical-object reader; through ASC-2's model, accuracy change over one attempt p(1-p)[p*kappa_c-(1-p)*kappa_w] and tokens c(3-P_agree) with P_agree=p^2*kappa_c+(1-p)^2*kappa_w, the agreement-based baselines are measured too weak and too costly by a reader artifact.","status":"hypothesized","evidence":[{"type":"log","ref":"poc/gate_nc.py:136-138 (MathConstruct ASC-2 agreement = whitespace-stripped boxed text equality)"},{"type":"log","ref":"process/directives.md (E-0047: ASC-2 about 14.8k tokens vs one attempt 5.30k on MathConstruct, implying agreement-stop rate near 0.2)"}],"parents":["C-0024","C-0058"],"predictions":["On a fresh MathConstruct pool with at least 4 attempts per problem, among problems with at least two checker-valid attempts, problem-averaged kappa_c is below 0.4 under text equality and at least 0.3 higher under a canonical-object reader that parses answers with the answer-type parser only (no checker verdict, no gold) and normalises element order where the type defines it; re-simulated ASC-2 tokens fall by about c times the rise in agreement-stop rate."],"falsified_by":"The canonical-reader rise in problem-averaged kappa_c among valid attempts is below 0.1 with a problem-clustered 95% upper limit below 0.2.","source":"A"}
{"op":"add","id":"C-0133","kind":"hypothesis","title":"Distinct valid constructions make agreement uninformative","statement":"On MathConstruct with gpt-oss-120b in the no-check setting, two checker-valid attempts usually produce genuinely different construction objects, so the collision probability kappa_c of valid attempts stays below 0.4 even under a validity-blind canonical-object reader, and agreement-based stopping, voting and majority rewards carry little correctness information there for mathematical rather than reader reasons.","status":"hypothesized","evidence":[{"type":"citation","ref":"arXiv:2502.10197"},{"type":"log","ref":"host/rloop/review/PARTB_PLAN.md:5 (majority vote unreliable on MathConstruct because valid constructions differ)"}],"parents":["C-0024"],"predictions":["Under the canonical-object reader, problem-averaged kappa_c among valid attempts is below 0.4, and in at least half of the problems with at least 3 valid attempts out of 4, at least 3 of the valid canonical objects are distinct."],"falsified_by":"The problem-clustered 95% lower limit of canonical-reader kappa_c among valid attempts exceeds 0.5.","source":"A"}
{"op":"add","id":"C-0134","kind":"hypothesis","title":"Degenerate wrong answers attract agreement","statement":"On MathConstruct with gpt-oss-120b in the no-check setting, wrong attempts collide on degenerate answers (claims that no construction exists, empty or trivial objects) more often than valid attempts collide (kappa_w > kappa_c on those problems), so for the frozen model the replicator-covariance ratio S(MAJ)/S(GOLD) of a plurality-membership reward over 4 attempts is below 0.5 overall and negative on problems whose plurality class is degenerate.","status":"hypothesized","evidence":[{"type":"reasoning","ref":"ASC/plurality model with correctness-specific collision rates; C-0081 replicator covariance"}],"parents":["C-0024","C-0081"],"predictions":["On a fresh MathConstruct pool with 4 attempts per problem, degenerate plurality classes occur on at least 5% of problems, the problem-averaged within-problem covariance of plurality membership with checker validity is negative on those problems, and S(MAJ)/S(GOLD) is below 0.5 overall."],"falsified_by":"Degenerate plurality classes occur on fewer than 5% of problems, or the overall S(MAJ)/S(GOLD) ratio has a point estimate of at least 0.8.","source":"A"}
{"op":"add","id":"C-0135","kind":"hypothesis","title":"OR reader feedback small; gold defects dominate","statement":"On the 2,596 OR word problems with gpt-oss-120b, the feedback effect of the corrected answer reader on PHP (re-scored old-reader run minus same-seed run with the corrected reader in the loop) is below 0.5 utility units in absolute value, because the readers disagree on only about 1% of base reads, while benchmark gold defects (about half of sampled one-attempt errors) contribute more uncertainty to any OR method contrast.","status":"hypothesized","evidence":[{"type":"experiment","ref":"E-0005"},{"type":"experiment","ref":"E-0006"},{"type":"experiment","ref":"E-0026"}],"parents":["C-0024","C-0031"],"predictions":["A same-round-seed re-run of PHP under the old and corrected readers, restricted to problems where the readers disagree on any read, changes population utility by less than 0.5 units."],"falsified_by":"The same-seed old-versus-corrected-reader PHP difference on OR is at least 0.5 utility units in absolute value with a problem-clustered 95% interval excluding 0.","source":"A"}
{"op":"update","id":"C-0024","status":"open","notes":"Iteration 61 P (thread T08): the PHP-on-OR instance is settled by the audited E-0026, which ran PHP with the corrected reader in the loop. The residual problem is general: for reader-coupled policies, stopping and selection effects are identified offline from independent attempt pools (C-0131), while feedback effects (hints, training rewards) need re-runs. The live consequence is MathConstruct, where ASC-2 agreement is exact boxed-text equality (poc/gate_nc.py), with competing explanations C-0132 (reader granularity), C-0133 (genuinely distinct valid constructions) and C-0134 (degenerate wrong-answer attractors); C-0135 is the boring OR alternative."}
```

```refs-jsonl
{"id":"arXiv:2203.11171","title":"Self-Consistency Improves Chain of Thought Reasoning in Language Models"}
{"id":"arXiv:2311.17311","title":"Universal Self-Consistency for Large Language Model Generation"}
{"id":"arXiv:2508.18395","title":"Latent Self-Consistency for Reliable Majority-Set Selection in Short- and Long-Answer Reasoning"}
{"id":"arXiv:2404.13925","title":"MARIO Eval: Evaluate Your Math LLM with your Math LLM--A mathematical dataset evaluation toolkit"}
{"id":"arXiv:2504.10481","title":"xVerify: Efficient Answer Verifier for Reasoning Model Evaluations"}
{"id":"arXiv:2401.10480","title":"Escape Sky-high Cost: Early-stopping Self-Consistency for Multi-step Reasoning"}
{"id":"arXiv:2505.17813","title":"Don't Overthink it. Preferring Shorter Thinking Chains for Improved LLM Reasoning"}
{"id":"arXiv:2504.16084","title":"TTRL: Test-Time Reinforcement Learning"}
{"id":"arXiv:2502.10197","title":"MathConstruct: Challenging LLM Reasoning with Constructive Proofs"}
```

```matrix-csv
arXiv:2203.11171,"Self-Consistency Improves Chain of Thought Reasoning in Language Models","Sampled chain-of-thought on arithmetic/commonsense QA","Answers are extractable and comparable by equality","Majority vote over extracted final answers","Method paper; abstract read this session","Free-form or multi-solution answers where equal answers rarely coincide","Agreement policies' value depends on correctness-specific collision rates kappa_c/kappa_w (C-0132-C-0134)"
arXiv:2311.17311,"Universal Self-Consistency for Large Language Model Generation","Free-form generation where answers cannot be extracted","An LLM can judge which candidate is most consistent","LLM referee selects the most consistent response","Method paper; abstract read this session","Is a check under CHARTER 3e (model judging candidates)","With-check comparator only for MathConstruct agreement"
arXiv:2508.18395,"Latent Self-Consistency for Reliable Majority-Set Selection in Short- and Long-Answer Reasoning","Short- and long-answer reasoning","Semantic equivalence is captured by learned embeddings","Embedding-based majority-set selection","Method paper; abstract read this session","Learned equivalence may merge distinct valid constructions","Alternative reader for agreement; changes kappa_c and kappa_w"
arXiv:2404.13925,"MARIO Eval: Evaluate Your Math LLM with your Math LLM--A mathematical dataset evaluation toolkit","Math benchmark grading","Answer-type classification plus CAS equivalence","Type-specific equivalence checking for grading","Toolkit paper; abstract read this session","Grading-side only; does not address readers inside policies","Grading reader; C-0024 concerns the in-policy reader"
arXiv:2504.10481,"xVerify: Efficient Answer Verifier for Reasoning Model Evaluations","Evaluation of reasoning-model outputs against references","Extraction and equivalence are separable","Trained verifier judges answer-reference equivalence","Method paper; abstract read this session","Grading-side; uses the reference answer","Evaluation-side reader only; not usable in-policy in the no-check setting"
```

```threads
threads:
  - problem: C-0024
    key_hypothesis: C-0132
    key_solution: null
    why: "Whether MathConstruct's agreement-based baselines (ASC-2, short-m@k, majority-vote reward) are weak because of the text-equality reader decides whether Part A's and Part B's baseline comparisons there are fair."
```

~~~brief
**What changed.** The old OR reader problem is now a concrete, testable question: on MathConstruct, the agreement-based baselines may be handicapped by how answers are compared, not by the method itself.
**Question.** When a policy uses the answer reader to act (hints, stopping on agreement, voting, training rewards), when is re-grading stored answers enough, and which current baselines are affected?
**Result.** For policies that only stop or select among independent attempts, a reader change can be evaluated exactly offline; only hint and training feedback needs re-running. The open case is MathConstruct, where stop-at-agreement (ASC-2) treats two answers as equal only if their boxed text is identical. Three competing explanations: the reader splits identical answers written differently (C-0132); valid constructions are genuinely different (C-0133); wrong answers cluster on trivial "impossible" or empty answers (C-0134). A fourth, on OR word problems, says reader feedback is small there (C-0135).
**Why we think so.** Reasoning only, plus one code reading and aggregate earlier numbers: ASC-2 on MathConstruct cost about 14.8 thousand tokens against 5.3 thousand for one attempt, which implies attempts agreed only about 20% of the time.
**What would prove it wrong.** A canonical-object reader that does not raise the agreement rate of valid attempts by at least 0.1; a degenerate plurality on fewer than 5% of problems.
**Disagreements.** None. This stage was solo; the other model reviews at the gate.
**Next.** Design (stage D): one CPU pass over a fresh MathConstruct pool with 4 attempts per problem. 0 GPU-hours if T05's or T06's fresh rows qualify, otherwise about 2–4 GPU-hours.
~~~

~~~research-md
# Efficient mathematics without answer-time checks — research overview

## Problem
The project seeks methods that keep or raise accuracy on mathematical computation and proofs while reducing cost. Part A covers inference-time answering, Part B reinforcement-learning training and Part P hard natural-language proofs. In the standard setting nothing checks an answer at answer time: no external verifier, no self-built test and no model judging. Accuracy is measured offline. Results are reported as accuracy, fully charged tokens, active-parameter tokens (active parameters times tokens) and the secondary utility U = 100·accuracy − 0.5·thousands of tokens, always next to measured baselines.

## What is established
- C-0042 (stored hindsight opportunity): the audited experiment E-0035 shows sizeable hindsight headroom over fixed baselines on Euler, OR word problems and MathConstruct, under recorded labels and tokens. It is an opportunity, not an implementable policy.
- C-0054 (the shorter attempt tends to be the correct one): in the audited E-0040 on MathConstruct with gpt-oss-120b, the shorter of two disagreeing attempts was correct 66.1% of the time against 50% chance (simultaneous interval 54.5%–77.0%, 276 problems, 12 stored seeds).
- C-0058 (token-gated keep-the-shorter selection): met its efficiency criterion against one attempt on MathConstruct in the audited E-0047. It reverts to one attempt on Euler and OR and does not beat Progressive-Hint Prompting (PHP) on Euler. Its comparison with stop-at-agreement (ASC-2) used an agreement rule of exact boxed-text equality, which may handicap ASC-2 (see thread T08 below).
- C-0031 (corrected OR evaluation): in the audited E-0026, PHP run with a corrected answer reader inside its loop gained 0.96 accuracy points over one attempt, with no shown utility gain and no difference from ASC-2.
- C-0002 (stored Lean proof baseline): 17 of 120 G1 statements and 0 of 116 G2 statements were solved with eight attempts at a 16,000-token cap.
- A verified paper establishes shorter-chain preference as prior work (arXiv:2505.17813), so that idea alone is not novel.

## Current hypotheses
**Part A (thread T05, C-0100: inference-time frontier).** Do RESTART-style policies beat measured baselines and their matched-cost mixtures on Euler and MathConstruct? A fresh RESTART run, E-0100, recorded 53.3% accuracy at 14.28 thousand tokens, against one attempt at 50.7% and 10.53 thousand tokens. Those records are descriptive, not an audited frontier result.

**Part B (thread T06, C-0101: label-free training of Qwen3-4B on MathConstruct).** E-0102, the fresh untrained capability and reward screen, is running. Its unaudited 10-row dry run had 6 of 10 attempts hit the 16,384-token cap, and all 3 finished, parsable attempts were correct (C-0130). The competing hypotheses, all reasoning only, are:
- C-0124: a finish-only reward;
- C-0125: early forced answering;
- C-0126: shortness reordering precision;
- C-0127: no gain beyond a frozen policy class;
- C-0128: shuffled-reward persistence;
- C-0129: capped attempts rarely finish correct.

C-0103 (accuracy loss on unseen families) uses diagnostic hash bucket 1; bucket 0 stays untouched for confirmation.

**Part P (thread T07, C-0102: no-check proof generation).** Are late-finishing proofs less often valid (C-0120), and do thinking caps raise valid-proof yield per token? Proof validity and generation capability are still unmeasured.

**Reader-coupled baselines (thread T08, C-0024).** When a policy acts on parsed answers (hints, stopping on agreement, voting, majority rewards), re-grading stored finals with a better reader is not the policy's utility. C-0131, reasoning only: for policies that only stop or select among independent attempts, re-simulating over the attempt pool answers this exactly; only hint and training feedback needs re-running. On MathConstruct, ASC-2 counts two answers as equal only if their boxed text is identical. Three explanations compete:
- C-0132: the reader splits identical objects written differently;
- C-0133: valid constructions are genuinely distinct;
- C-0134: wrong answers cluster on degenerate answers, so a majority reward points the wrong way.

One CPU pass over a fresh MathConstruct pool with 4 attempts per problem decides all three. C-0135 says reader feedback on OR is below 0.5 utility units; it is proposed for parking because no active thread uses OR.

## Tried and dropped
The graveyard holds:
- Euler reduction menus and longer runtimes;
- operator or witness interventions and constraint compilation on MathConstruct;
- unidentifiable zero-inflated failure models;
- hint-adoption mixtures and provenance-gated hints;
- proof-refutation gates, donor-lemma recombination, single-hole repair and numerical-root hints;
- the infeasible Lean resource ladder.

Each records its revival condition. Stored-row diagnostics in threads T01, T02 and T04 were stopped because the stored data lack the needed metadata. The idea that PHP's OR gain came through the hint channel was dropped: E-0005 attributed 20 of its 56 repairs to the reader artifact, and E-0026 re-measured corrected PHP directly.

## Open questions and next step
- **Reader coupling.** We don't know yet whether MathConstruct's agreement baselines are handicapped by the reader. The cheapest check is the collision-rate measurement above. It costs 0 GPU-hours if T05's or T06's fresh rows have several attempts per problem, otherwise about 2–4 GPU-hours. Until then, any claim of beating ASC-2, short-m@k or majority-vote training on MathConstruct must state the reader used.
- **Part B.** We don't know yet whether Qwen3-4B is competitive on cost-normalised accuracy. Next: the frozen policy-class frontier (roughly 3–4 GPU-hours), then one matched training experiment.
- **Part A and Part P** proceed in their own threads on fresh, fully logged generation.

Infeasible, falsified and imprecise outcomes are kept apart throughout.
~~~

## Parking lot
- Suppose C-0132 holds. A collision-aware stopping or reward rule would then be a candidate solution: a frozen, validity-blind canonical reader with a stopping threshold derived from the ASC model. The planning review already deferred "collision-corrected majority RL". Not proposed now: it needs a supported hypothesis first.

## Vote
I am voting for D. P→D is the normal path, and one zero-to-low-GPU measurement on a fresh MathConstruct pool can separate C-0132, C-0133 and C-0134 together. C-0131 is a known-answer check that belongs in the same design. C-0135 should be parked: no active thread uses OR, and E-0026 already measures corrected PHP directly. I set priority to high because the result decides whether T05's and T06's MathConstruct baseline comparisons (ASC-2, short-m@k, TTRL-majority) are fair, which affects the project's main comparisons. I escalate without blocking for two reasons: the stored E-0047 pool would answer this at zero GPU cost but the 12-03 directive forbids stored-row diagnostics, and C-0058's comparison with ASC-2 used the text-equality reader.

```vote
next: D
focus: [C-0132, C-0133, C-0134, C-0131]
reason: "Design one measurement on a fresh MathConstruct pool (4 attempts per problem) of how often valid and wrong attempts are read as the same answer, under exact text versus a canonical-object reader; it decides whether the agreement-based baselines are handicapped by the reader (C-0132), weak because valid constructions differ (C-0133), or misled by degenerate answers (C-0134)."
est_cost_gpu_h: 3
unresolved_fatal: []
kill: []
park: [C-0135]
kill_direction: false
exploration_exception: false
calibration_passed: null
split: []
priority: high
escalate: true
escalate_reason: "The MathConstruct stop-at-agreement baseline (ASC-2) used exact boxed-text equality to decide agreement, so the earlier finding that token-gated shorter-attempt selection matches ASC-2 with 7.65 thousand fewer tokens (C-0058) may partly be a reader artifact. Re-simulating ASC-2 on the stored E-0047 attempts would test this at zero GPU cost, but the 12-03 directive forbids further stored-row diagnostics; please say whether this evaluation repair is allowed or whether it must wait for a fresh pool (about 2–4 GPU-hours)."
```

Sources:
- [MARIO Eval (arXiv:2404.13925)](https://arxiv.org/pdf/2404.13925)
- [xVerify (arXiv:2504.10481)](https://arxiv.org/pdf/2504.10481)
- [Latent Self-Consistency (arXiv:2508.18395)](https://arxiv.org/pdf/2508.18395v2)
- [Self-Consistency (arXiv:2203.11171)](https://arxiv.org/pdf/2203.11171v2)
- [Universal Self-Consistency (arXiv:2311.17311)](https://arxiv.org/pdf/2311.17311v1.pdf)
- [arXiv API title check](https://export.arxiv.org/api/query?id_list=2203.11171,2311.17311,2504.10481,2404.13925,2508.18395)