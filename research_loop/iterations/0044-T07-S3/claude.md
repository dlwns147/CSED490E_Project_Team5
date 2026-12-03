# Stage S3: competing hypotheses for C-0102 (Part P, thread T07)

## Summary

The target is C-0102. It asks whether a generation-side method can raise the rate of valid natural-language proofs per token on hard competition proofs, in the standard no-check setting. Generation-side means stopping, restarting, budgeting or training; the answering model never judges its own proofs. I propose six mechanistically distinct hypotheses about where any slack in accuracy per token could sit, or why there might be none:

1. Early route lock-in.
2. Errors accumulating step by step along the proof.
3. Thinking-budget waste, where the chance of a valid completion falls as the thinking grows.
4. A two-mode capability floor (boring).
5. An offline-grader artifact (boring).
6. Proof validity dominated by wrong final answers.

For our own generators (gpt-oss-120b, Qwen3-8B) the project has **no data on natural-language proof generation at all**. Every stored proof result (PR-SEL, the proof-selection runs on OPC) judged proofs written by other models such as o4-mini. So every hypothesis below is supported by reasoning, prior results on other models, or Lean-side analogies only. I am fairly sure the set is complete enough to plan the first measurement. I am not sure about any one hypothesis.

The most informative measurement per GPU-hour is a fresh, fully logged screen of k = 8 proof attempts per problem, with grading done offline. It must be preceded by a CPU-only audit of how the offline grader's errors vary with proof length on human-labelled OPC proofs. Without that audit, the screen's numbers cannot be read.

## Terms and setup used throughout

- **OPC** is the Open Proof Corpus: over 5,000 LLM-written competition proofs, each with a binary human label [FACT:arXiv:2506.21621].
- **ProofBench / ProofGrader**: ProofBench is 435 expert-graded proofs on 145 problems. ProofGrader is a grader that scores proofs 0–7 using reference solutions and marking schemes [FACT:arXiv:2510.13888].
- **IMO-ProofBench / IMO-GradingBench**: 60 proof problems, and 1,000 human-graded solutions to them [FACT:arXiv:2511.01846].
- **SKO** is the project's earlier with-check selector: one gpt-oss-120b reading of each proof, then a knockout among the proofs it passed. GenSelect is pairwise generative selection [FACT:arXiv:2511.13027]. Both are comparators only (CHARTER §3e).
- **Notation.** Problem i and attempt j have thinking tokens T_ij, proof length L_ij (in steps or tokens), validity V_ij ∈ {0,1} and per-problem validity rate p_i. ONE is a single attempt. Its utility is U = 100·E[p_i] − 0.5·E[T]/1000, with all tokens charged, including discarded attempts and offline-grading tokens when they are part of a method.
- **Mixed problem**: a problem where some but not all of the k attempts are valid.

### Project evidence that bears on Part P

| Item | Content | Support |
|---|---|---|
| OPC S1 (60 problems × 8 o4-mini proofs) | pass@1 26.8%, pass@8 53.3%, 28 of 60 problems mixed | Recorded [OBS:host/PROOF.md PR-SEL] |
| OPC S2test (100 problems, cross-model pools of 2–12 proofs) | pass@1 48.7%, any-valid 68.0%, 41 of 100 mixed | Recorded [OBS:host/PROOF.md PR-SEL] |
| gpt-oss-120b as a proof grader, medium effort | 85.6% per-proof agreement with the OPC human labels on S1 and on S3; about 1.0k output tokens per verdict | Recorded [OBS:host/PROOF.md PR-SEL5] |
| Same grader at low effort | 80.0% (S4) and 78.1% (S3) per-proof agreement | Recorded [OBS:host/PROOF.md PR-SEL7] |
| SKO versus a second reading | +2.80 U [+0.64, +4.96] on 300 new OPC problems. This is a with-check result that charges judging tokens only. | Recorded [OBS:host/PROOF.md PR-SEL6] |
| Lean (Goedel-Prover-V2-8B, 16k-token cap) | 23–55% of samples truncated while thinking, and truncation is not driven by the degree of the statement | Recorded [OBS:host/PROOF.md BLOCKER and NUMHINT results] |
| Lean failing obligations (E-0023, the multi-hole obligation labelling) | The unit of error is an attempt's first false claim. 21 of 40 failing obligations sit downstream of an earlier false claim. | Recorded [OBS:CHARTER §6, E-0023] |

None of this measures our own generators writing natural-language proofs. That is the main unknown, and it is cheap to fix.

---

## H1 (proposed C-0103): early route lock-in

**Mechanism.** Within the first small fraction of a proof attempt, the model commits to a solution route (a latent variable Z). Validity is mostly settled by that route. Later tokens rarely rescue a bad route or ruin a good one.

**Model.** Write q(prefix) for the validity rate of continuations sampled from a fixed prefix; under H1 it equals p_i(Z). The quantity that matters is the share of within-problem validity variance that the prefix already explains:

η²(t) = Var(q | i) / [p_i(1 − p_i)]

Restarting at prefix position t₀, using a signal S that flags low-q prefixes, gains at most 100·E[(p_i − q)₊] − 0.5·t₀/1000 per restart [INFER].

**Unique prediction.** Take each attempt's prefix at 10% of its tokens and sample m = 4 continuations from it. Then η²(10%) ≥ 0.3. η² should be roughly flat for later prefixes, not rising. No other hypothesis predicts a large η² at an early prefix [INFER].

**Falsified by.** η²(10%) ≤ 0.1 with a bootstrap upper bound below 0.2, clustered by problem.

**Evidence.**
- For long chain-of-thought on final-answer math, a flawed first step costs large accuracy across model families, and pruning weak first steps saves up to 70% of inference cost [FACT:arXiv:2506.22058]. That work selects first steps with a reward model, which is a check under our rules.
- The Lean finding that false steps cascade from the first false claim fits H1, but it fits H2 equally well [OBS:E-0023].
- There is no evidence on natural-language proofs.

**Prior plausibility:** medium. Route choice clearly matters in olympiad proofs, but whether it is fixed by 10% of the tokens in thinking models is untested.

**If true:** prefix-gated restart policies, or route-diversifying openings, trained offline from graded outcomes, become the solution space.

## H2 (proposed C-0104): errors accumulate step by step

**Mechanism.** Each proof step carries a roughly constant, independent chance of an unjustified or false claim. Validity decays with proof length, and there is no early latent state that decides it.

**Model.** P(V = 1 | L) = exp(−λ_i·L), with error hazard λ_i per step. The first-error position F in an invalid proof has density proportional to exp(−λ_i·x) on [0, L]. For long proofs with small λL that is close to uniform. For an error-free prefix ending at t, q(t) = exp(−λ_i(L − t)), which rises with t [INFER].

**Unique prediction.**
- Within a problem, the log-odds of validity fall linearly with proof length, with a slope of about −λ_i, so shorter complete proofs win discordant pairs at a rate above 0.5 that grows with the length gap.
- The grader-located first error, as a fraction F/L of the proof, is spread over the whole proof (median above 0.35) rather than concentrated early.
- Under prefix forking, η²(t) at early prefixes is near 0, and q(t) rises with t. This is the opposite of H1.

**Falsified by.**
- No negative within-problem length slope: the bootstrap CI of the slope includes values ≥ 0 and excludes the predicted magnitude. (Size to be set in S1.)
- Or first errors concentrated early: median F/L < 0.2.

**Evidence.**
- Shorter thinking chains are more often correct in final-answer reasoning [FACT:arXiv:2505.17813]. That paper measures thinking length, not proof length, and does not separate H2 from H3.
- On MathConstruct the shorter attempt is the correct one in 0.661 of discordant pairs [OBS:E-0040, C-0054]. That is computation, not proofs.

**Prior plausibility:** medium. Competition proofs are long chains of claims, but graders punish missing justification, which can make short proofs *less* valid.

**If true:** length-controlled generation, and RL toward concise valid proofs (shared with Part B ideas), become the solution space. Restarts would buy little.

## H3 (proposed C-0105): thinking-budget waste

**Mechanism.** Valid proofs mostly come from attempts that find a route early in their thinking. Attempts that keep thinking past that point mostly loop, run to the cap or emit no proof. The chance of producing a valid proof therefore falls with thinking length, and the tokens spent after that point are wasted.

**Model.**
- Let h_V(t) be the hazard of finishing with a valid proof at thinking token t, given the attempt has not finished yet.
- Cap-and-restart at budget b beats ONE at equal tokens iff P(V = 1, T ≤ b) / E[min(T, b)] > P(V = 1) / E[T].
- With a decreasing h_V, the best cap is where h_V(b) falls to a fresh attempt's valid-yield rate per token [INFER].
- This is a stopping and budgeting mechanism. It needs only token counts and finish status, not prefix content.

**Unique prediction.**
- h_V(t) clearly decreases with t.
- At least 80% of valid proofs finish before the median thinking length of all attempts.
- At least 20% of attempts are truncated or emit no proof at the default cap.
- Proof-text length, conditional on finishing, carries little extra information. This separates H3 from H2.

**Falsified by.** A flat or increasing h_V(t). Or valid proofs spread over thinking length like all attempts (the valid share before the median is about 50%) together with truncation below 10%.

**Evidence.**
- In Lean, Goedel-Prover-V2-8B truncates 23–55% of samples at 16k while still thinking, at every statement degree [OBS:host/PROOF.md]. That is a different model and output form.
- In computation, RESTART on fresh Euler gave +2.65 accuracy points [+1.57, +3.82] for +3.75k tokens over ONE [OBS:host/rloop/review/MERGED_PLAN.md]. This is not an audited ledger claim.
- short-m@k, which stops at the first m finished chains, works on final-answer tasks [FACT:arXiv:2505.17813].

**Prior plausibility:** medium-high for long-thinking models on hard proofs.

**If true:** thinking caps with restart, trained or derived stopping policies on token and finish signals, and short-m@k-style proof generation become the solution space. Note that short-m@k uses a majority vote, which has no meaning for proofs.

## H4 (proposed C-0106, boring): the capability floor is two-moded

**Mechanism.** On hard proof sets, each problem is either nearly always or nearly never proved by our generator. The per-problem validity rate p_i piles up near 0 and 1, so no reallocation of attempts can buy accuracy. Only token savings at unchanged accuracy remain possible.

**Model.** This uses the C-0046 form (the value of buying a second attempt is 100·p(1 − p)(2r − 1) − c). For any generation-side K = 2 policy with selection or stopping accuracy r, the accuracy gain over ONE is at most 100·E[p_i(1 − p_i)]·(2r − 1). With a perfect policy (r = 1) this is at most 100·E[p(1 − p)] points before cost [INFER].

**Unique prediction.** On a fresh k = 8 screen, the estimated E[p(1 − p)] is ≤ 0.04, so the accuracy ceiling for any reallocation is ≤ 4 points before token cost. Few problems are mixed (under about 20%). The k = 8 counts fit a beta-binomial with both shape parameters below 0.3.

**Falsified by.** E[p(1 − p)] ≥ 0.08 with a lower bound above 0.04.

**Evidence.**
- Against H4 for strong generators: o4-mini has 28 of 60 mixed problems on OPC S1 [OBS:host/PROOF.md].
- For gpt-oss-120b and Qwen3-8B on natural-language proofs: unknown.
- The Lean analogue: Goedel solves 0 of 116 nonzero-count G2 statements [OBS:C-0002]. That is formal proof, not natural language.

**Prior plausibility:** medium for Qwen3-8B on IMO-level problems; low for gpt-oss-120b on OPC-level problems.

**If true:** the accuracy-raising methods are closed for that generator and set. Part P then targets fewer tokens at stable accuracy, or moves to an easier tier where E[p(1 − p)] is large.

## H5 (proposed C-0107, boring): an offline-grader artifact

**Mechanism.** Fresh proofs from our generators have no human labels, so accuracy must come from an offline grader (gpt-oss-120b, or ProofGrader). That grader's errors depend on proof length and style; for example, it may pass short proofs that skip justification. A method that changes proof length would then show a gain that the grader manufactured.

**Model.** In length stratum ℓ, measured accuracy = s_ℓ·a_ℓ + f_ℓ·(1 − a_ℓ), where s is sensitivity, f is the false-accept rate and a is true accuracy. A method that moves the length mix by Δπ_ℓ gets a spurious gain of about Σ_ℓ Δπ_ℓ·[f_ℓ + (s_ℓ − f_ℓ)·a_ℓ] beyond its true effect [INFER].

**Unique prediction.** On human-labelled OPC proofs (or IMO-GradingBench), the grader's false-accept rate among invalid proofs differs by ≥ 10 points between the shortest and longest within-problem length terciles. This is a statement about the measurement, not about the generator.

**Falsified by.** The false-accept difference across terciles is under 5 points, with a 95% CI inside ±8 points.

**Evidence.**
- gpt-oss-120b agrees with OPC humans on 85.6% of proofs at medium effort and about 79% at low effort [OBS:host/PROOF.md].
- Binary graders leave most of the best-of-n gap unclosed compared with rubric graders [FACT:arXiv:2510.13888].
- Evaluation defects carried much of the computation-side signal (OR, MathConstruct, OEIS) [OBS:CHARTER §6, E-0004/5/6/11].

**Prior plausibility:** medium-high, given the project's history.

**If true:** this does not open a method space. It fixes the evaluation protocol: length-stratified grader calibration and a human- or Claude-adjudicated subsample. Rule 14 requires that before any gain is attributed.

## H6 (proposed C-0108): wrong final answers dominate invalidity

**Mechanism.** On problems with a determinate claim (for example "find all n"), most invalid proofs fail because the claimed answer is wrong, rather than because a correct answer is poorly justified. Proof validity is then limited mainly through the computation channel that Part A already studies.

**Model.** V = A·J, with answer correctness A and justification validity J given a correct answer, so P(V = 1) = P(A = 1)·P(J = 1 | A = 1). Answer-consensus restarts or stops act only on the A factor [INFER].

**Unique prediction.** On answer-type problems:
- P(A = 0 | V = 0) ≥ 0.5;
- an attempt whose answer is in the plurality of the k attempts is valid ≥ 20 points more often than one that is not;
- P(J = 1 | A = 1) ≥ 0.7.

**Falsified by.** P(A = 0 | V = 0) < 0.3, meaning most invalid proofs already state the right answer.

**Evidence.**
- Against: OPC reports a substantial gap between final-answer accuracy and full-proof correctness [FACT:arXiv:2506.21621]. That means many right-answer proofs are invalid, which bounds H6.
- For: none.

**Prior plausibility:** low to medium. It probably holds for only a minority of hard proof problems.

**If true:** for answer-type proof problems, answer-consensus-driven stopping or restarting becomes the solution space, reusing Part A machinery. Plurality over answers is aggregation, not judging.

---

## Discrimination table

Candidate measurements:

- **M1** (0 GPU, CPU only). On human-labelled OPC proofs with the stored gpt-oss-120b verdicts, measure the grader's false-accept and false-reject rates by within-problem length tercile. Add the answer-channel split on answer-type problems; extracting the answers is labelling, so Claude does it.
- **M2** (fresh GPU). Generate k = 8 fully logged attempts per problem with gpt-oss-120b on about 100 hard problems. Candidate pool: OPC problems plus IMO-ProofBench basic. Log thinking tokens, finish reason, truncation, per-token logprobs and proof text. Grade offline. Read off:
  - (a) E[p(1 − p)] and the beta-binomial fit;
  - (b) the hazard of valid completion against thinking tokens, and the truncation rate;
  - (c) the within-problem proof-length slope, and the first-error position that the grader locates.
- **M3** (GPU, about m× M2's continuation cost). Fork m = 4 continuations from 10%, 30% and 60% prefixes of the M2 attempts and estimate η²(t).

| Hypothesis | M1: grader error by length tercile | M2a: E[p(1−p)] | M2b: valid-completion hazard and truncation | M2c: length slope and first-error position F/L | M3: η² at the 10% prefix | M1/M2: answer channel |
|---|---|---|---|---|---|---|
| H1 route lock-in | no prediction | ≥ 0.08 (needs mixed problems) | no specific shape | weak slope; F/L early | **≥ 0.3** | no prediction |
| H2 step-hazard accumulation | no prediction | ≥ 0.08 | roughly flat | **negative slope; F/L spread, median > 0.35** | **≈ 0; q rises with t** | no prediction |
| H3 budget waste | no prediction | ≥ 0.08 | **decreasing hazard; truncation ≥ 20%** | small slope once finish status is controlled | moderate at most | no prediction |
| H4 two-moded floor | no prediction | **≤ 0.04** | no signal can matter | not estimable (few mixed problems) | not estimable | no prediction |
| H5 grader artifact | **false-accept gap ≥ 10 points** | biased, not interpretable | biased | **apparent slope vanishes after stratified correction** | biased | no prediction |
| H6 answer channel | no prediction | no specific value | no prediction | no prediction | no prediction | **P(A=0 \| V=0) ≥ 0.5; plurality lift ≥ 20 points** |

Bold cells are the outcomes unique to that hypothesis.

## Highest discriminative power per GPU-hour

**M2, the fresh fully logged k = 8 capability screen, graded offline and read through the M1 grader audit.**

- **What it separates.**
  - It separates H4 from the rest through E[p(1 − p)].
  - It separates H3 from H2 by whether valid-completion hazard depends on thinking tokens or on proof length.
  - It gives a first look at H6.
  - It is also the screen that the merged plan already requires before any Part P method.
- **What it cannot separate.** H1 from H2 needs M3, which is about m times more costly. M3 should run only if M2 shows E[p(1 − p)] is large enough to make restarts worth anything (H4 rejected).
- **Why M1 comes first.** M1 costs no GPU time. M2's accuracy numbers come from an LLM grader whose error may depend on length (H5), so under rule 14 they cannot be interpreted without M1. M1 alone cannot test H1–H4, because the stored OPC proofs come from other models and have no thinking traces.
- **Cost.** We don't know M2's GPU-hours yet [SPEC: on the order of 4–8 GPU-h for about 800 attempts at about 15k tokens each, plus about 800k grader tokens]. The cheapest way to find out is the 10-row end-to-end dry run that process rule 4 already requires.
- **Power.** E[p(1 − p)] is a population quantity estimated from 100 problem clusters. The S1 design should compute its bootstrap CI half-width from the dry run before locking (rule 11).

## Closest work checked this session

- **OPC** [FACT:arXiv:2506.21621] and **IMO-Bench** [FACT:arXiv:2511.01846] provide labelled proof sets and grader baselines, not generation-side policies.
- **ProofBench / ProofGrader** [FACT:arXiv:2510.13888] and **generative verifiers with GenSelect** [FACT:arXiv:2511.13027] are with-check selection and grading. They are comparators only here.
- **Lost at the Beginning of Reasoning** [FACT:arXiv:2506.22058] is the closest work to H1. It works on final-answer tasks and uses a reward model, which is a check.
- **short-m@k** [FACT:arXiv:2505.17813] is the closest work to H2 and H3. It works on final-answer tasks with majority voting.
- My search found no work that measures restart or stopping by first-error position for natural-language proofs. This is only a search result, not proof of a gap.

## Parking lot (out of thread scope)

- Lean-side G1 and G2 failures are covered by C-0026 to C-0028 and the graveyard entries G-0010 to G-0012. They are not revived here.
- If H2 holds, the reward for concise valid proofs overlaps with thread T06's shortness reward. The two threads should share that reward definition rather than duplicate it.

## Verified references (located this session)

| id | exact title |
|---|---|
| arXiv:2506.21621 | The Open Proof Corpus: A Large-Scale Study of LLM-Generated Mathematical Proofs |
| arXiv:2510.13888 | Reliable Fine-Grained Evaluation of Natural Language Math Proofs |
| arXiv:2511.13027 | Scaling Generative Verifiers For Natural Language Mathematical Proof Verification And Selection |
| arXiv:2511.01846 | Towards Robust Mathematical Reasoning |
| arXiv:2506.22058 | Lost at the Beginning of Reasoning |
| arXiv:2505.17813 | Don't Overthink it. Preferring Shorter Thinking Chains for Improved LLM Reasoning |

Sources:
- [Open Proof Corpus, arXiv:2506.21621](https://arxiv.org/html/2506.21621v2)
- [Reliable Fine-Grained Evaluation of Natural Language Math Proofs, arXiv:2510.13888](https://arxiv.org/html/2510.13888v1)
- [Scaling Generative Verifiers, arXiv:2511.13027](https://arxiv.org/html/2511.13027v1)
- [Towards Robust Mathematical Reasoning, arXiv:2511.01846](https://arxiv.org/abs/2511.01846)
- [Lost at the Beginning of Reasoning, arXiv:2506.22058](https://arxiv.org/abs/2506.22058v2)
- [Don't Overthink it, arXiv:2505.17813](https://arxiv.org/abs/2505.17813v2)