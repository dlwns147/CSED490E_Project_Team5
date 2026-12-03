I've checked the review against the code and ledger; writing the final gate response now.

# Gate response — Stage P, thread T08 (C-0024: the answer reader is part of the policy)

## Summary
I checked all seven review issues against the code and the ledger, and I accept all of them. Some acceptances also add a change of my own. The reviewer is right on the facts that matter:
- The implemented stop-at-agreement baseline falls back to the **last parsable answer** among attempts 3, 2, 1 [OBS:~/SJ/POSTECH/nlp/poc/gate_nc.py:46-53]. The empty-answer convention also means two unparsable attempts never "agree".
- C-0131 and C-0132 are already used in the ledger, for forced-proof validity and late restart on Euler [OBS:knowledge/INDEX.md].
- Low collision among correct attempts makes agreement *rare*. It does not make agreement *uninformative*.

The final version therefore:
- states the baseline's real branch model;
- separates three things: how often attempts agree, how often an agreed answer is correct, and the policy's accuracy and cost;
- adds a "boring" evaluation-artifact hypothesis, that the canonical reader merges answers that are not really equal;
- turns offline identification into a conditional replay lemma that is recorded as a note, not as a hypothesis;
- reallocates IDs from C-0133;
- ties the work to T05's prospective gpt-oss-120b baseline evaluation and withdraws the historical-data escalation.

Confidence: the corrected model is a derivation. Every MathConstruct-specific statement is reasoning only, with no new measurement.

## Answers to the review

**1. The model leaves out the implemented fallback (blocking). Accept.** In the code, ASC-2 returns attempt 2's correctness when attempts 1 and 2 both have non-empty answers that are equal. Otherwise it returns the correctness of the last attempt among 3, 2, 1 that has a non-empty answer, and it charges all three attempts [OBS:poc/gate_nc.py:46-53]. The final model uses the reviewer's branch form, with K₃ charged only when attempts 1 and 2 disagree. The closed form becomes a restricted special case. The "agreement rate ≈ 0.2" and the "≈3.2k token ceiling" were derived from aggregate means across heterogeneous problems. They are removed from the headline and kept only as a labelled conditional illustration.

**2. Low κ_c does not mean agreement is uninformative (blocking). Accept.** Agreement precision is P(correct | agree) = p²κ_c / (p²κ_c + q²κ_w), where q is the probability of a wrong but parsable attempt. This can be high even when κ_c is small. The multiplicity hypothesis (now C-0134) predicts **rare stopping opportunities with high precision**, not uninformative agreement. The degenerate-attractor hypothesis (now C-0136) becomes its own empirical prediction, with a frozen tie rule and a defined denominator. It is no longer derived from κ_w > κ_c.

**3. A validity-blind reader can still be unsound (blocking). Accept, and add a hypothesis.** The canonical reader keeps sequence order and multiplicity unless the problem statement makes them irrelevant. It falls back to the original equality rule for answer types it does not support. It is frozen before any data are seen. I also add the competing explanation the reviewer asks for as a ledger hypothesis, C-0135 (false merges or changed parseability). Before any agreement gain is attributed to formatting, Claude audits every pair whose equivalence the new reader changes, against the problem specification and the offline grader.

**4. Replay needs coverage and invariance (major). Accept.** C-0131 is withdrawn as a hypothesis. A conditional replay lemma goes into C-0024's notes instead (stated below). A live-versus-replay discrepancy counts as an implementation diagnostic, not a falsification. For feedback policies, divergence means the first changed policy action on a shared prefix (hint, stop or fallback), not a changed first read. One fact makes the live check cheap: gate_nc.py's ASC-2 is already a replay over stored, independently seeded attempts. Replay is therefore the baseline's actual definition here, and the lemma only has to hold for a live deployment.

**5. The sample cannot support every interpretation (major). Accept.** The design uses a prospective, fully logged panel of **4 gpt-oss-120b attempts per MathConstruct problem**. Three attempts are needed for ASC-2 with its fallback, and four for plurality. Qwen3-4B rows from E-0102 are not substituted; any small-model findings are reported separately. Full-panel policy endpoints, including failures and unparsable outputs, are the primary results. Conditional κ estimates carry their eligibility rule. Stage D computes precision for the paired endpoint. If T05's fresh gpt-oss-120b seeds 21–26 contain fully logged MathConstruct outputs, they qualify, and checking their manifests is the first step of stage D.

**6. Claim IDs collide (blocking). Accept.** New IDs run C-0133 to C-0137, and every parent, focus, thread and prose reference is updated.

**7. Attach to a concrete baseline decision (major). Accept.** T08 hands T05 a frozen reader specification and a paired comparison of ASC-2 under the original reader and under the canonical reader on T05's prospective panel. T06 gets the plurality-reward covariance diagnostic and nothing else. C-0058 keeps its supported status. Its registered claim compares against one attempt only, so the reader question about ASC-2 does not touch it. The historical-row escalation is withdrawn. The OR hypothesis is parked without a run.

```response
- issue: "The ASC-2 accuracy model omits the implemented last-parsable-answer fallback, and aggregate token means do not identify agreement rates under heterogeneous costs."
  decision: accept
  reason: "Code confirms the fallback to the last parsable answer among attempts 3,2,1 and that empty answers never agree; the final uses the branch form a_R=E[1_A Y_2+1_notA Y_L], K_R=E[K1+K2+1_notA K3], and demotes the aggregate-derived agreement rate and token ceiling to a conditional illustration."
- issue: "Low correct-answer collision does not imply uninformative agreement, and higher wrong-answer collision alone does not establish negative plurality-reward alignment."
  decision: accept
  reason: "Agreement precision p^2 k_c/(p^2 k_c+q^2 k_w) can stay high when k_c is small; the multiplicity hypothesis now predicts rare but precise stopping, and negative plurality covariance is a separate empirical prediction with frozen tie rule and denominator."
- issue: "A validity-blind canonical reader can still merge correctness-distinct constructions and invalidate the sound-reader assumption."
  decision: accept
  reason: "The reader preserves order and multiplicity unless the specification removes them, keeps original equality for unsupported types, and a new competing hypothesis (false merges or altered parseability) is added with an offline audit of every changed-equivalence pair."
- issue: "The offline-identification claim omits pool coverage and generation invariance and confuses realized-pool replay with exact population utility."
  decision: accept
  reason: "Replaced by a conditional replay lemma recorded in C-0024's notes rather than as a hypothesis; feedback divergence is defined by the first changed policy action on a shared prefix, and live-versus-replay mismatches are implementation diagnostics."
- issue: "The proposed data requirements alternate between two and four attempts, condition on observed validity, and permit model substitution without changing the claims."
  decision: accept
  reason: "The design is a prospective four-attempt gpt-oss-120b MathConstruct panel with full-panel policy endpoints as primary, eligibility stated for conditional collision rates, no pooling with Qwen3 rows, and stage D computing endpoint-specific precision."
- issue: "The draft reuses C-0131 and C-0132, which already identify different hypotheses in the shared ledger."
  decision: accept
  reason: "The ledger index confirms both are taken; new claims use C-0133 to C-0137 and all references are updated."
- issue: "The proposed diagnostic track and historical-data escalation are unnecessary for the immediate baseline decision, and reader uncertainty does not overturn the registered one-attempt comparison."
  decision: accept
  reason: "T08 now supplies a frozen reader and a paired original-versus-canonical ASC-2 comparison to T05's prospective panel and a reward diagnostic to T06; the escalation is withdrawn, C-0058 keeps its status, and the OR hypothesis is parked without a run."
```

---

# Final — Stage P, thread T08

## Analysis

### Setting and model
- **Reader.** A reader R maps an attempt's output to an answer class, or to "empty" when nothing can be parsed. A policy is *reader-coupled* if any of its actions depends on R. Examples: PHP hints (Progressive-Hint Prompting, arXiv:2304.09797), agreement stopping (ASC / ESC, arXiv:2401.10480), plurality or short-m@k voting (arXiv:2505.17813), and majority-vote training rewards (TTRL, arXiv:2504.16084).
- **Implemented ASC-2** [OBS:poc/gate_nc.py:46-53].
  - Agreement A_R holds when attempts 1 and 2 both have non-empty answers that are equal under R. In that case the policy returns Y₂ and costs K₁+K₂.
  - Otherwise it returns Y_L, where L is the last attempt among 3, 2, 1 with a non-empty read (attempt 1 if all three are empty), and costs K₁+K₂+K₃.
  - So the accuracy is a_R = E[1_{A_R}·Y₂ + 1_{¬A_R}·Y_{L_R}] and the cost is K_R = E[K₁ + K₂ + 1_{¬A_R}·K₃]. Here Y is offline correctness and K is fully charged thousands of tokens.
  - Utility is U = 100·a − 0.5·K. Active-parameter tokens are reported alongside.
  - Both the agreement event and the fallback index depend on R. [INFER]
- **Restricted closed form.** This form assumes, within a problem:
  - attempts are i.i.d.;
  - p = probability an attempt is correct, q = probability it is wrong but parsable, e = probability it is empty;
  - the reader is sound (it never merges a correct answer with a wrong one);
  - κ_c and κ_w are the probabilities that two correct, or two wrong, attempts are read as equal;
  - expected costs are equal (c per attempt).

  Then:
  - P(A) = p²κ_c + q²κ_w;
  - agreement precision is P(Y=1 | A) = p²κ_c / P(A);
  - E[K] = c·(3 − P(A)).

  With e = 0, Δa versus one attempt is p(1−p)·[p·κ_c − (1−p)·κ_w]. A small κ_c makes stopping **rare** but leaves it potentially **precise**. These closed forms are illustrations, not estimators. Aggregate token means across problems do not identify P(A). [INFER]
- **Conditional replay lemma** (a note on C-0024, not a hypothesis). Take a stopping or selection policy that never feeds a read value back into generation. Its utility under any reader can be evaluated exactly *on a realised pool* when three conditions hold: the pool is complete for every attempt the policy can reach, generation is invariant to the reader, and outputs are fully logged. This gives the realised-pool value, not the population utility. Replaying identical recorded inputs must reproduce actions and answers exactly. For feedback policies (hints, training rewards), divergence is the first changed policy action on a shared prefix, and that part needs re-runs. [INFER]

### C-0133 — The text-equality reader splits identical MathConstruct answers
- **Mechanism.** The MathConstruct agreement rule is equality of the whitespace-stripped boxed text [OBS:poc/gate_nc.py:137-142]. One object written two ways (spacing inside LaTeX, `\left(`, equivalent numeric forms, or element order where the specification declares a set) is read as disagreement. This lowers P(A) and raises ASC-2's cost without any mathematical cause.
- **Unique prediction.** On a prospective panel of 4 gpt-oss-120b attempts per problem, the frozen specification-preserving canonical reader raises the full-panel agreement-stop rate of ASC-2 by at least 0.10 (absolute) over text equality. It lowers mean ASC-2 tokens accordingly, with accuracy within ±1 point. The C-0135 audit must confirm that the newly merged pairs are true equivalences.
- **Falsified by.** A rise in the agreement-stop rate whose problem-clustered 95% upper limit is below 0.05.
- **Evidence.** The code reading. The Part B plan notes that majority vote is unreliable on MathConstruct because valid constructions differ as text [OBS:host/rloop/review/PARTB_PLAN.md:5]. Reasoning only otherwise.
- **Prior plausibility.** Moderate.

### C-0134 — Genuine multiplicity: stopping opportunities are rare but precise
- **Mechanism.** Constructive problems admit many distinct valid objects (MathConstruct, arXiv:2502.10197). Valid attempts therefore rarely coincide even under a perfect canonical reader, while those that do coincide are usually correct. ASC-style baselines on MathConstruct are then weak because agreement is *rare*, not because it misleads.
- **Unique prediction.** Under the canonical reader:
  - the agreement-stop rate stays below 0.35;
  - agreement precision exceeds one-attempt accuracy by at least 5 points;
  - among problems with at least 3 valid attempts out of 4, at least half have at least 3 distinct valid canonical objects.
- **Falsified by.** A canonical-reader agreement-stop rate with a 95% lower limit above 0.5, or agreement precision no higher than one-attempt accuracy.
- **Evidence.** The benchmark's design (verified paper). Reasoning only otherwise.
- **Prior plausibility.** Moderate to high.

### C-0135 — Evaluation artifact: the canonical reader's gains come from false merges or changed parseability (boring)
- **Mechanism.** Normalisation can merge outputs that differ in correctness, for example through hidden order or multiplicity, or a mis-parsed type. It can also turn empty reads into non-empty ones, which changes the fallback index L. Either effect moves accuracy and cost without any real equivalence.
- **Unique prediction.** In the offline audit of pairs whose equivalence changes between readers, at least 10% of the newly merged pairs differ in offline grader verdict or are inequivalent under the problem specification. Alternatively, at least 30% of the change in ASC-2 accuracy comes from changed fallback indices rather than from changed agreement.
- **Falsified by.** Fewer than 2% of the audited newly merged pairs inequivalent (upper 95% limit below 5%), and fallback-driven changes below 10% of the accuracy change.
- **Prior plausibility.** Low to moderate, but it must be ruled out before C-0133 can be credited (rule 14).

### C-0136 — Degenerate wrong answers attract plurality (empirical, separate prediction)
- **Mechanism.** Wrong attempts collide on cheap answers: "no such object exists", an empty or trivial object, or the minimal case. On those problems plurality membership points away from validity.
- **Frozen definitions.**
  - Plurality is computed over the 4 canonical reads, excluding empties.
  - Ties are broken by the earliest attempt index.
  - The plurality-membership reward is 1 for attempts in the plurality class.
  - S(R) is the problem-averaged within-problem covariance of reward R with offline validity, over problems with at least one valid and one invalid attempt.
  - The ratio is S(MAJ)/S(GOLD), as in C-0081 (replicator-covariance screen).
- **Unique prediction.**
  - "Degenerate" means a declared non-existence, an empty object, or an object at the minimal or trivial size allowed by the answer type.
  - Degenerate plurality classes occur on at least 5% of problems.
  - On those problems the mean within-problem covariance is negative.
  - The overall S(MAJ)/S(GOLD) is below 0.5.
- **Falsified by.** Degenerate pluralities on fewer than 5% of problems, or an overall ratio with a point estimate of at least 0.8.
- **Relation.** C-0076 (degenerate-answer reward exploitation) concerns what training does. C-0136 is a frozen-model screen that serves T06's TTRL-majority arm.
- **Prior plausibility.** Low to moderate.

### C-0137 — On OR, reader feedback is small and gold defects dominate (boring; parked)
- **Mechanism.** The corrected OR reader flips about 1.0% of base reads: 27 of 2,596 seed-1 attempts [OBS:host/rloop/experiments/E-0005/results.md]. About half of the sampled one-attempt OR errors are gold or benchmark defects: 20 of 40 [OBS:host/rloop/experiments/E-0006/results.md]. Gold noise therefore dominates any OR contrast.
- **Prediction.** A same-seed PHP re-run under the old and the corrected reader differs by less than 0.5 U.
- **Falsified by.** A difference of at least 0.5 U with a 95% interval that excludes 0.
- **Caveat.** A flip rate of 1% in first reads is not the same as the probability that any policy action diverges (review issue 4).
- **Status.** Parked without a run. No active thread uses OR, and the audited E-0026 already measured PHP with the corrected reader in the loop.

**Dropped before entering the ledger.**
- "The hint channel explains PHP's OR gain." E-0005 attributed 20 of PHP's 56 repairs to the reader artifact, and E-0026 re-measured corrected PHP directly.
- The draft's C-0131 (offline identification as a hypothesis), replaced by the conditional replay lemma in C-0024's notes.

### Discrimination table

M1–M3 all use one prospective panel: 4 gpt-oss-120b attempts per MathConstruct problem, fully logged, graded offline. The fourth column needs no panel.

| Hypothesis | M1: ASC-2 replay under text vs canonical reader (stop rate, precision, a, K) — CPU | M2: offline audit of changed-equivalence pairs and fallback changes — CPU and Claude | M3: plurality covariance and degenerate classes — CPU | M4: same-seed OR PHP re-run (≈0.3 GPU-h) |
|---|---|---|---|---|
| C-0133 granularity | **decides** (Δ stop rate ≥ 0.10) | must pass | — | — |
| C-0134 multiplicity | **decides** (stop rate level, precision) | — | weak | — |
| C-0135 false merges | partly | **decides** | — | — |
| C-0136 degenerate attractors | — | — | **decides** | — |
| C-0137 OR feedback | — | — | — | decides (parked) |

**Highest discriminative power per GPU-hour: M1 + M2 + M3 together, on one panel.** The panel costs 0 GPU-hours if T05's fresh gpt-oss-120b seeds 21–26 contain at least 4 fully logged MathConstruct attempts per problem. That is unknown; the cheapest check is to read their manifests. Otherwise it costs roughly 2–4 GPU-hours: 276 instances × 4 attempts × about 5.3k tokens, a planning estimate. Stage D computes the minimum detectable effect for each paired endpoint from a problem-clustered bootstrap.

### Closest prior work (abstracts read in the drafting session) and the delta
- Self-consistency (arXiv:2203.11171) and ESC (arXiv:2401.10480) take answer extraction and equality as given.
- Universal Self-Consistency (arXiv:2311.17311) uses an LLM referee, which counts as a check under CHARTER §3e, so it can only be a comparator.
- Latent Self-Consistency (arXiv:2508.18395) learns semantic equivalence. It is an alternative reader and carries the same false-merge risk as C-0135.
- MARIO Eval (arXiv:2404.13925) and xVerify (arXiv:2504.10481) improve the *grading* reader, not the reader inside a policy.

This work is **baseline validation** for T05 and T06. Its novelty is not established and is not claimed.

## Open questions
- Do T05's fresh gpt-oss-120b seeds 21–26 include 4 or more fully logged MathConstruct attempts per problem? The cheapest check is to read their manifests.
- Can a specification-preserving canonical reader be frozen for every MathConstruct answer type before any data are seen? Unsupported types keep text equality, and their share is reported.

## Ranked shortlist
1. **C-0133 against C-0134, with C-0135 as a gate.** One CPU replay on T05's panel decides whether ASC-2 on MathConstruct is handicapped by its reader or limited by the mathematics. This fixes the ASC-2 baseline that T05 compares against.
2. **C-0136.** The same panel tells T06 whether its majority-vote reward points the right way on MathConstruct.
3. **C-0137.** Parked, because no active thread uses OR and corrected PHP is already measured.

**Effect on other threads.**
- T05 (C-0100): its ASC-2 and short-m@k baselines on MathConstruct must use a frozen, reported reader, with the stop rate and agreement precision reported.
- T06 (C-0101): the C-0136 diagnostic bears on its TTRL arm and on C-0076.
- C-0058 is unchanged, because its registered claim is against one attempt.

## Knowledge updates

```claims-jsonl
{"op":"add","id":"C-0133","kind":"hypothesis","title":"Text-equality reader splits identical MathConstruct answers","statement":"On MathConstruct with gpt-oss-120b in the no-check setting, the stop-at-agreement baseline ASC-2 decides agreement by exact equality of whitespace-stripped boxed text, which splits one construction written in different forms, so a frozen specification-preserving canonical-object reader raises the full-panel agreement-stop rate by at least 0.10 and lowers ASC-2 tokens at accuracy within one point, provided the newly merged pairs are true equivalences.","status":"hypothesized","evidence":[{"type":"log","ref":"poc/gate_nc.py:46-53,137-142 (ASC-2 agreement on whitespace-stripped boxed text; last-parsable fallback)"},{"type":"log","ref":"host/rloop/review/PARTB_PLAN.md:5 (majority vote unreliable on MathConstruct because valid constructions differ as text)"}],"parents":["C-0024"],"predictions":["On a prospective panel of 4 fully logged gpt-oss-120b attempts per MathConstruct problem, replaying ASC-2 under the canonical reader instead of text equality raises the full-panel agreement-stop rate by at least 0.10 absolute and lowers mean ASC-2 tokens, with accuracy change within plus or minus 1 point and the offline audit confirming newly merged pairs are equivalent."],"falsified_by":"The problem-clustered 95% upper limit of the rise in ASC-2 agreement-stop rate from text equality to the canonical reader on the gpt-oss-120b MathConstruct panel is below 0.05.","source":"A"}
{"op":"add","id":"C-0134","kind":"hypothesis","title":"Distinct valid constructions make agreement rare, not misleading","statement":"On MathConstruct with gpt-oss-120b in the no-check setting, checker-valid attempts usually produce genuinely different construction objects, so even under a sound canonical reader agreement between two attempts is rare (stop rate below 0.35) while an agreed answer is correct more often than a single attempt, making agreement-based baselines weak because stopping opportunities are scarce rather than because agreement is uninformative.","status":"hypothesized","evidence":[{"type":"citation","ref":"arXiv:2502.10197"}],"parents":["C-0024"],"predictions":["On the 4-attempt gpt-oss-120b MathConstruct panel under the canonical reader, the full-panel ASC-2 agreement-stop rate is below 0.35, agreement precision exceeds one-attempt accuracy by at least 5 points, and in at least half of the problems with at least 3 valid attempts out of 4 there are at least 3 distinct valid canonical objects."],"falsified_by":"Under the canonical reader the ASC-2 agreement-stop rate has a problem-clustered 95% lower limit above 0.5, or agreement precision is not higher than one-attempt accuracy.","source":"A"}
{"op":"add","id":"C-0135","kind":"hypothesis","title":"Canonical-reader gains from false merges or parseability","statement":"On MathConstruct with gpt-oss-120b, any accuracy or token change of ASC-2 under a canonical-object reader relative to text equality arises largely from evaluation artifacts, namely merging outputs that differ in correctness or specification-level identity (hidden order, multiplicity, mis-parsed types) or changing which attempts are parsable and hence the last-parsable fallback, rather than from merging true equivalents.","status":"hypothesized","evidence":[{"type":"reasoning","ref":"Sound-reader assumption of the ASC model fails under false merges; fallback index in poc/gate_nc.py depends on parseability"}],"parents":["C-0024"],"predictions":["In an offline audit of all pairs whose equivalence changes between text equality and the canonical reader on the gpt-oss-120b MathConstruct panel, at least 10% of newly merged pairs differ in offline grader verdict or are inequivalent under the problem specification, or at least 30% of the ASC-2 accuracy change comes from changed fallback indices."],"falsified_by":"Fewer than 2% of audited newly merged pairs are inequivalent (95% upper limit below 5%) and fallback-index changes account for under 10% of the ASC-2 accuracy change.","source":"A"}
{"op":"add","id":"C-0136","kind":"hypothesis","title":"Degenerate wrong answers attract plurality","statement":"On MathConstruct with gpt-oss-120b in the no-check setting, wrong attempts collide on degenerate answers (declared non-existence, empty or minimal trivial objects), so with four attempts, canonical reads, empties excluded and ties broken by earliest attempt, degenerate plurality classes occur on at least 5% of problems, plurality membership covaries negatively with offline validity on those problems, and the replicator-covariance ratio S(MAJ)/S(GOLD) is below 0.5 overall.","status":"hypothesized","evidence":[{"type":"reasoning","ref":"Plurality reward over degenerate collisions; C-0081 replicator-covariance screen"}],"parents":["C-0024","C-0081"],"predictions":["On the 4-attempt gpt-oss-120b MathConstruct panel, degenerate plurality classes occur on at least 5% of problems, the mean within-problem covariance of plurality membership with validity is negative on them, and S(MAJ)/S(GOLD), computed over problems with at least one valid and one invalid attempt, is below 0.5."],"falsified_by":"Degenerate plurality classes occur on fewer than 5% of problems, or the overall S(MAJ)/S(GOLD) point estimate is at least 0.8.","source":"A"}
{"op":"add","id":"C-0137","kind":"hypothesis","title":"OR reader feedback small; gold defects dominate","statement":"On the 2,596 OR word problems with gpt-oss-120b, running PHP with the corrected answer reader in the loop instead of the old reader at the same seeds changes population utility by less than 0.5 units, because the readers disagree on about 1% of base reads, while benchmark gold defects (about half of sampled one-attempt errors) dominate the uncertainty of any OR contrast.","status":"parked","evidence":[{"type":"experiment","ref":"E-0005"},{"type":"experiment","ref":"E-0006"},{"type":"experiment","ref":"E-0026"}],"parents":["C-0024","C-0031"],"predictions":["A same-seed PHP re-run on OR under the old and corrected readers differs in population utility by less than 0.5 units."],"falsified_by":"The same-seed old-versus-corrected-reader PHP utility difference on OR is at least 0.5 units with a problem-clustered 95% interval excluding 0.","source":"A"}
{"op":"update","id":"C-0024","status":"open","notes":"Iteration 61 P (thread T08), after gate review: the PHP-on-OR instance is settled by audited E-0026 (PHP with the corrected reader in the loop). Conditional replay lemma (methodological note, not a hypothesis): a reader-only stopping or selection policy is exactly evaluated on a realised attempt pool when the pool covers every reachable attempt, generation is invariant to the reader and outputs are fully logged; this gives realised-pool value, not population utility; feedback divergence is the first changed policy action on a shared prefix. The implemented MathConstruct ASC-2 (poc/gate_nc.py) uses whitespace-stripped boxed-text equality and a last-parsable fallback over attempts 3,2,1. Competing explanations on a prospective 4-attempt gpt-oss-120b panel attached to T05: C-0133 reader granularity, C-0134 genuine multiplicity (rare but precise stopping), C-0135 false merges or parseability artifact, C-0136 degenerate plurality; C-0137 (OR) parked. C-0058 is unaffected because its registered comparison is against one attempt."}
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
arXiv:2203.11171,"Self-Consistency Improves Chain of Thought Reasoning in Language Models","Sampled chain-of-thought on arithmetic/commonsense QA","Answers are extractable and comparable by equality","Majority vote over extracted final answers","Method paper; abstract read","Multi-solution answers where equal answers rarely coincide","Agreement value depends on stop rate and agreement precision, which depend on the reader (C-0133-C-0136)"
arXiv:2311.17311,"Universal Self-Consistency for Large Language Model Generation","Free-form generation without extractable answers","An LLM can judge which candidate is most consistent","LLM referee selects the most consistent response","Method paper; abstract read","Is a check under CHARTER 3e","With-check comparator only"
arXiv:2508.18395,"Latent Self-Consistency for Reliable Majority-Set Selection in Short- and Long-Answer Reasoning","Short- and long-answer reasoning","Semantic equivalence captured by learned embeddings","Embedding-based majority-set selection","Method paper; abstract read","Learned equivalence may merge distinct constructions","Alternative in-policy reader; same false-merge risk as C-0135"
arXiv:2404.13925,"MARIO Eval: Evaluate Your Math LLM with your Math LLM--A mathematical dataset evaluation toolkit","Math benchmark grading","Answer-type classification plus CAS equivalence","Type-specific equivalence for grading","Toolkit paper; abstract read","Grading-side only","Grading reader; C-0024 concerns the in-policy reader"
arXiv:2504.10481,"xVerify: Efficient Answer Verifier for Reasoning Model Evaluations","Evaluating reasoning-model outputs against references","Extraction and equivalence are separable","Trained verifier judges answer-reference equivalence","Method paper; abstract read","Uses the reference answer","Evaluation-side only; not usable in-policy without a check"
```

```threads
threads:
  - problem: C-0024
    key_hypothesis: C-0133
    key_solution: null
    why: "Whether the text-equality reader handicaps the stop-at-agreement baseline on MathConstruct decides whether Part A's comparisons against it on gpt-oss-120b are fair, once false merges (C-0135) are ruled out."
```

~~~brief
**What changed.** The answer-reader problem is now a corrected, testable question about one baseline. On MathConstruct, the stop-at-agreement baseline (ASC-2: take two attempts, stop if they agree, otherwise use a third) may be handicapped by how it compares answers. The model now matches the implemented fallback, and the work is attached to the Part A frontier thread's fresh panel.
**Question.** Is ASC-2 on MathConstruct weak because the reader is crude, because valid constructions really differ, or because of an artifact of a better reader?
**Result.** ASC-2 counts two answers as equal only if their boxed text is identical. Four competing explanations:
- a canonical reader would raise the stopping rate by at least 10 points (C-0133);
- valid constructions really differ, so stopping is rare but reliable when it happens (C-0134);
- any gain from a canonical reader comes from false merges or parsing changes (C-0135);
- wrong answers cluster on trivial or "impossible" answers, which would mislead a majority-vote training reward (C-0136).

The OR reader question is parked (C-0137).
**Why we think so.** Reasoning only, plus a reading of the code. No new measurement.
**What would prove it wrong.** A canonical reader that raises the stopping rate by less than 5 points (upper limit), or an audit showing that its merges are wrong.
**Disagreements.** None left. The reviewing model's seven corrections were all accepted.
**Next.** Design: a CPU replay on a 4-attempt gpt-oss-120b MathConstruct panel. It costs 0 GPU-hours if the Part A thread's fresh seeds qualify, otherwise about 2–4.
~~~

~~~research-md
# Efficient mathematics without answer-time checks — research overview

## Problem
We seek methods that keep or raise accuracy on mathematical computation and proofs while cutting cost. Part A covers inference-time answering, Part B reinforcement-learning training and Part P hard natural-language proofs. In the standard setting nothing checks an answer at answer time: no external verifier, no self-built test and no model judging. Accuracy is measured offline. Results are reported as accuracy, fully charged tokens, active-parameter tokens (active parameters times tokens) and the secondary utility U = 100·accuracy − 0.5·thousands of tokens, always next to measured baselines.

## What is established
- C-0042 (stored hindsight opportunity): the audited E-0035 shows sizeable hindsight headroom over fixed baselines on Euler, OR word problems and MathConstruct. It is an opportunity, not a policy.
- C-0054 (the shorter attempt tends to be correct): in the audited E-0040 on MathConstruct with gpt-oss-120b, the shorter of two disagreeing attempts was correct 66.1% of the time against 50% chance (interval 54.5%–77.0%, 276 problems, 12 stored seeds).
- C-0058 (token-gated keep-the-shorter selection): met its registered efficiency criterion against one attempt on MathConstruct in the audited E-0047. It reverts to one attempt on Euler and OR and does not beat Progressive-Hint Prompting (PHP) on Euler. Its registered claim is against one attempt only. Any comparison with stop-at-agreement (ASC-2) is unregistered and used exact-text agreement.
- C-0031 (corrected OR evaluation): in the audited E-0026, PHP with the corrected reader in its loop gained 0.96 accuracy points over one attempt, with no shown utility gain.
- C-0002 (stored Lean proof baseline): 17 of 120 G1 and 0 of 116 G2 statements were solved with eight attempts at 16,000 tokens.
- Shorter-chain preference is prior work (verified paper, arXiv:2505.17813).

## Current hypotheses
**Part A (thread T05, C-0100: inference-time frontier).** Do RESTART-style policies beat measured baselines and their matched-cost mixtures on Euler and MathConstruct? The fresh E-0100 recorded 53.3% at 14.28 thousand tokens against one attempt at 50.7% and 10.53 thousand tokens. This is descriptive and not audited.

**Part B (thread T06, C-0101: label-free training of Qwen3-4B on MathConstruct).** E-0102, the untrained capability and reward screen, is running. In its unaudited 10-row dry run, 6 of 10 attempts hit the 16,384-token cap (C-0130). The competing hypotheses C-0124 to C-0129 are reasoning only.

**Part P (thread T07, C-0102: no-check proof generation).** Are late-finishing proofs less often valid (C-0120)? Proof validity is still unmeasured.

**Reader-coupled baselines (thread T08, C-0024).** Re-grading stored answers with a better reader does not give the utility of a policy that acts on its reads. The MathConstruct ASC-2 baseline stops when two attempts' boxed text is identical. Otherwise it returns the last attempt with a parsable answer. All of the following are reasoning only, to be tested by a CPU replay on a fresh, fully logged panel of 4 gpt-oss-120b attempts per problem, shared with T05:
- C-0133: a canonical reader raises the stopping rate by at least 10 points;
- C-0134: valid constructions genuinely differ, so stopping is rare but precise;
- C-0135: canonical-reader gains are false merges or parsing artifacts, to be audited offline first;
- C-0136: wrong answers cluster on degenerate answers, which bears on T06's majority-vote reward.

## Tried and dropped
The graveyard holds:
- Euler reduction menus and longer runtimes;
- operator, witness and constraint-compilation interventions on MathConstruct;
- unidentifiable zero-inflated failure models;
- hint-adoption mixtures and provenance-gated hints;
- proof-refutation gates, donor-lemma recombination, single-hole repair and numerical-root hints;
- the infeasible Lean resource ladder.

Stored-row diagnostics in threads T01, T02 and T04 were stopped because the stored data lack the needed metadata. The idea that PHP's OR gain came through the hint channel was dropped (E-0005, E-0026). C-0137 (reader feedback on OR) is parked: no active thread uses OR.

## Open questions and next step
- **Reader coupling.** We don't know yet whether MathConstruct's agreement baseline is handicapped by its reader. The cheapest check is the replay above. It costs 0 GPU-hours if T05's fresh seeds have 4 logged MathConstruct attempts per problem, otherwise about 2–4 GPU-hours. Until then, any comparison against ASC-2, short-m@k or majority-vote training on MathConstruct must name its reader.
- **Part B.** Is Qwen3-4B competitive on cost-normalised accuracy? The next step is a frozen policy-class frontier (roughly 3–4 GPU-hours).
- **Parts A and P** proceed on fresh, fully logged generation.

Infeasible, falsified and imprecise outcomes are kept apart throughout.
~~~

## Parking lot
- Suppose C-0133 holds and C-0135 fails. A collision-aware stopping rule would then be a candidate solution: a frozen reader plus a stopping threshold derived from the branch model. It is not proposed until a hypothesis is supported.

## Vote
P→D is the normal path. One CPU replay on a prospective 4-attempt gpt-oss-120b MathConstruct panel separates C-0133, C-0134 and C-0135, and gives C-0136 for T06. It is attached to T05's evaluation rather than run as a separate diagnostic track. Priority drops to normal: this is baseline validation that serves T05, and its own result does not change other threads' plans unless C-0133 holds. No escalation. The historical-row request is withdrawn, and C-0058's registered claim is unaffected. C-0137 is parked.

```vote
next: D
focus: [C-0133, C-0134, C-0135, C-0136]
reason: "Design one CPU replay of the stop-at-agreement baseline on a fresh 4-attempt gpt-oss-120b MathConstruct panel shared with the Part A frontier thread, comparing exact-text and canonical answer readers, to decide whether the baseline is handicapped by its reader (C-0133), limited by genuinely distinct constructions (C-0134), or only appears to improve through reader false merges (C-0135), plus the degenerate-plurality screen for Part B (C-0136)."
est_cost_gpu_h: 3
unresolved_fatal: []
kill: []
park: [C-0137]
kill_direction: false
exploration_exception: false
calibration_passed: null
split: []
priority: normal
escalate: false
escalate_reason: ""
```