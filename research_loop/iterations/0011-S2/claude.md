# S2 problem discovery, iteration 11, contradiction-mining lens

**Summary.** I compared the project's audited findings (experiments E-0001 to E-0047 and the claims ledger) with each other, and with three papers I verified in this session, to find places where two results cannot both hold as they are read now. The strongest contradiction is this. The project has a large hindsight headroom, but Euler and OR show no usable pre-payment or trace signal. That combination is exactly what you would expect if the headroom were pure sampling luck rather than recoverable information. If so, the current directive ("capture Euler's hindsight room in the no-check setting") may be chasing something that cannot be identified. That can be checked with no GPU time. The second contradiction is that Progressive-Hint Prompting (PHP) beats independent resampling on Euler even when the hint is wrong. That breaks the conditional-independence model (C-0046) on which every current gate bound rests. I am fairly confident both contradictions are real in the stored data. I am not confident about how big they are; the cheapest checks are listed for each.

Setting: every problem below is defined in the standard no-check setting (iii). None of them uses a checker or a self-built test.

---

## P1. Large hindsight headroom, yet no within-problem signal on Euler and OR. Is the headroom just Bernoulli luck?

**Statement (kind: problem).** E-0035 measured the priced hindsight headroom: the gain a perfect oracle would get by picking the best of the stored attempts, after paying for them. It came out at 2.9–14.3 U over the fixed comparators, where U = 100·accuracy − 0.5·thousands of tokens. E-0040 then found that every implementable trace signal (tokens, tool calls) picks the correct member of a correctness-discordant pair (a pair where exactly one attempt is right) only about 0.5 of the time on Euler and OR. Under the project's own independence model, these two results are not in tension. They are what pure noise produces, so the headroom has never been shown to be capturable.

**Evidence.**
- E-0035 / C-0042 (the audited hindsight-headroom fact): all six lower confidence limits exceed 2.0 U, and the claim's text adds that this does "not establish achievable policy gains". [OBS:E-0035] [OBS:knowledge/claims.jsonl]
- E-0040 (within-discordant-pair accuracy of trace signals): tokens and calls are about 0.5 on Euler and OR. [OBS:E-0040]
- Theory: if two attempts are independent Bernoulli(p_i), the hindsight oracle's accuracy gain over one attempt is 100·p_i(1−p_i) per problem, and no feature carries any information about which attempt is right. So hindsight headroom H₂ ≈ E[100·p(1−p)] − c̄ arises with zero identifiable signal. [INFER]
- Under the U-shaped plain beta-binomial (BB) fit (E-0012), most problems have p near 0 or 1, which lowers E[p(1−p)]. The headroom then concentrates in the mid-p problems that C-0046 says a gate must find. [INFER]
- A verified paper reports that allocation rules capture a share of oracle headroom that depends on the workload's pass rate and the quality of the prior, not on the allocation policy itself. [FACT:arXiv:2611.06372]

**Why it matters.** Every S1 design since iteration 5 treats "headroom > 2 U" as a target to be captured. If the headroom equals what the BB fit predicts under independence, it is an artefact of the oracle, and no no-check selector can capture it without new information. That would redirect the project from selection to changing p (P2). [INFER]

**Fundamental or engineering.** Fundamental. It is an identifiability question about the estimand, not a question of tuning a selector.

**Closest work.** Give Up to Get More [FACT:arXiv:2611.06372] makes the population-level point that priors govern allocation. It does not decompose a measured headroom into a luck part and a signal part on paired attempts. C-0047 (the "information arrives late" hypothesis) assumes the signal exists but arrives after the decision to buy attempt 2. The independence null says no signal exists at any time, which C-0047 does not separate. [INFER]

**What would make it a non-problem.** Observed H₂ clearly exceeds the independence-null prediction E_BB[100·p(1−p)] − c̄ under a problem-clustered interval. That would show headroom beyond luck.

**Cheapest experiment.** 0 GPU-h, under 1 CPU-h.
- Compute the predicted null headroom per family from the stored BB fits: Euler seeds 1–6, MathConstruct 12 seeds, OR.
- Compare it with E-0035's H₂ using the same clustered bootstrap.
- Known-answer test: simulate from the BB fit, then check that the null is recovered.
- Decision rule: if observed H₂ minus the null H₂ has an upper confidence limit below 2 U on Euler, the Euler-headroom directive targets luck.

---

## P2. PHP with a wrong hint beats independent resampling on Euler, which contradicts the conditional-independence model behind every gate bound

**Statement (kind: problem).** C-0046 (the inverted-U value of buying a second attempt) bounds every no-check gate by assuming the second attempt is an independent draw with the same success probability p_i. Yet E-0013/E-0014 show that on Euler, a second attempt conditioned on a hint helps even when the hint is wrong. That means the second attempt's success probability changes depending on what it is conditioned on.

**Evidence.**
- PHP's Euler gain comes from hint adoption plus fallback copying. A wrong hint helps through "any number", not through closeness to the answer (E-0013, E-0014). [OBS:CHARTER §6]
- Operator numbers from E-0047: on Euler, PHP beats GATE-NC (the no-check token gate plus shorter-attempt selector) by 7.65 accuracy points, at 13.6k more tokens. [OBS:process/directives.md]
- If attempts were exchangeable, P(Y₂=1 | Y₁=0, hint) would equal P(Y₂=1 | Y₁=0, independent draw). A positive difference is a direct measure of the conditioning effect. [INFER]
- PHP's own paper presents the gain as progressive refinement toward the answer. [FACT:arXiv:2304.09797] On our data the gain survives wrong hints, which points to a different mechanism, such as an answer-format or termination effect. [SPEC]

**Why it matters.** The directive asks for a method that captures Euler's room. If p changes under conditioning, the mathematical object to model is the transition kernel P(Y₂ | Y₁, what attempt 2 is conditioned on), not a selector over i.i.d. draws. All C-0046-style bounds would then be the wrong ceiling for Euler. [INFER]

**Fundamental or engineering.** Fundamental, because it decides which model class applies. Note that G-0006 buried the *adoption mixture* model, not this measurement, and I am not proposing a mechanism model here.

**Closest work.** The PHP paper [FACT:arXiv:2304.09797] does not test wrong or random hints against independent resampling at matched token cost. DeepConf [FACT:arXiv:2508.15260] filters independent traces and assumes nothing about conditioning.

**What would make it a non-problem.** On Euler, after matching for tokens, the paired difference between P(Y₂=1 | Y₁=0) under PHP and under an independent seed has an interval containing 0. In that case the PHP gain is explained by extra attempts plus copying correct first answers.

**Cheapest experiment.** 0 GPU-h first.
- On stored Euler rows, compute P(Y₂=1 | Y₁=0) for PHP turn 2 and for the independent seed pair, clustered by problem, with the minimum detectable effect MDE = 2.80·s_D/√170.
- If stored PHP rows are too few, run 170 problems × 2 arms on gpu-server. That is about 6–10 GPU-h, an estimate scaled from about 10.9k tokens per attempt.

---

## P3. Grader and gold defects versus the selector and gate effects being estimated (C-0048)

**Statement (kind: question).** On OR, 20 of 40 sampled wrong answers were gold-label or grader defects (E-0005, E-0006). The effects the project is trying to resolve are about 1 U (PHP versus ASC-2 on OR is 0.00; PHP over the earlier OR baseline is +0.96 accuracy points, U +0.36 [−0.13, +1.32], from E-0026). So the defect rate is an order of magnitude larger than the effects.

**Evidence.**
- C-0048 (recorded correctness differs from specification-valid correctness) gives the attenuation formula r_obs = 0.5 + (1 − 2δ_d)(r* − 0.5), where δ_d is the defect rate among discordant pairs. If δ_d is near 0.5, any true selector accuracy r* is pushed to about 0.5. That alone would explain the E-0040 null result on OR. [OBS:knowledge/claims.jsonl] [INFER]
- On MathConstruct, verifier AUROC rose from 0.44 to 0.83 after the grading fix (E-0004), so label noise has already flipped one conclusion on this project. [OBS:CHARTER §6]

**Why it matters.** It decides whether "no signal on OR" (P1, E-0040) is a fact about the model or an artefact of the grader. Charter rule 14 requires this audit before any gain or null is attributed to a method. [INFER]

**Fundamental or engineering.** Engineering in how it is fixed. But it is fundamental to the validity of every inference on OR.

**Closest work.** No paper I verified in this session addresses defect enrichment specifically within discordant pairs.

**What would make it a non-problem.** A blinded audit finds that the defect rate in discordant pairs is no higher than in concordant pairs, and low enough that the correction stays below 2 U.

**Cheapest experiment.** 0 GPU-h, about 2 hours of Claude labelling.
- Blinded audit of 40 discordant and 40 concordant OR pairs, plus the same on Euler.
- Labelling is done by Claude, because Codex never measures (rule 9).

---

## P4. The shorter attempt is usually the right one on MathConstruct (66% within pair), yet "buy a second attempt and keep the shorter" loses U

**Statement (kind: observation).** Within correctness-discordant MathConstruct pairs, the shorter attempt is correct at a rate of 0.661, simultaneous interval [0.545, 0.770] (C-0054, E-0040, 276 instances × 12 seeds). Yet always buying a second attempt and keeping the shorter scores −3.50 U, interval [−7.17, +0.08], against ONE (keep the first attempt). The gated version GATE-NC (E-0047) gains +1.87 points for +1.88k tokens.

**Resolution (reasoning only).** C-0046 says the value of buying attempt 2 is about 100·π·(2r − 1) − c, where π is the probability that the pair is discordant. With r = 0.66, that is about 32·π − c. The second attempt costs c ≈ 2.65 U (ONE uses 5.30k tokens), so buying pays only if π > 0.083. On MathConstruct the bottleneck is therefore π, the discordance mass, not the selector's accuracy. That points to P1 and P2, not to better selectors. [INFER]

**Why it matters.** It moves effort away from selector engineering, which is already the subject of the stalled S1 iterations.

**Cheapest check.** Compute π per family from stored rows: 0 GPU-h, minutes. If π times 32 is below c + 2, no shorter-attempt selector can reach the 2 U bar on that family.

---

## P5. Provenance predicts correctness, but converting it into a policy fails

**Statement (kind: question).** Provenance (whether the session's own code printed the answer) adds +0.057 nats beyond difficulty on Euler (E-0017, E-0018) and picks the right member of a discordant pair 0.62 of the time on Euler (E-0040). Yet P-PHP (provenance-gated PHP) gives only about +1 U, which is below its MDE of about 4.7 U (G-0007). PROV2 and CONF-TAIL are also below threshold on Euler.

**Two explanations** (both are hypotheses already in the ledger):
- C-0049 (visible versus silent failures): the signal lives only in "visible" failures, which are already cheap to detect.
- C-0050 (censored provenance): the stored record keeps only the first 300 characters of output, so some answers printed by code are logged as unsupported, which weakens the measured signal. [OBS:knowledge/claims.jsonl]

**Fundamental or engineering.** Mostly engineering (logging), unless C-0049 holds.

**Cheapest check.** 0 GPU-h: stratify E-0040's provenance within-pair rate by visible versus silent failure. This is low priority, because G-0007 already shows that even full conversion is underpowered at n = 170.

---

## P6 (proof track). Repair-based provers report gains, yet single-hole repair closes 0 of 30 here

**Statement (kind: observation).** Single-hole (APOLLO-style) repair closed 0/30 on KIT-G dev, and 15 of the 30 holes were false statements (E-0022). On multi-hole failures, 21 of 40 failing obligations sit downstream of an earlier false claim (E-0023). This conflicts with the premise of local repair that the failing step is the error. The citation for APOLLO (arXiv:2505.05758) comes from the ledger and was not re-verified in this session.

**Assessment.** The underlying problem is localising the attempt's first false claim. That is real, but it is graveyarded as a method direction (G-0010). I list it only so that the proof track is not silently dropped. The cheapest check is 0 GPU-h: a CPU-only Lean run asking what fraction of stored attempts have a first false claim that can be identified.

---

## Ranking: (significance × probability it is real) / cost to verify

| Rank | Problem | Significance | P(real) | Cost |
|---|---|---|---|---|
| 1 | P1: headroom vs. the independence null | high (could void the current directive) | medium–high | ≤ 1 CPU-h |
| 2 | P3: discordant-pair defect audit | high (decides whether the OR and Euler nulls are trustworthy) | medium | about 2 h of labelling |
| 3 | P2: PHP breaks conditional independence | high (decides which model class applies on Euler) | medium | 0 GPU-h, then 6–10 GPU-h |
| 4 | P4: discordance mass as the bottleneck | medium | high | minutes |
| 5 | P5: provenance stratified by visible/silent failure | low–medium | medium | under 1 h |
| 6 | P6: proof localisation | medium | high | CPU-only, but graveyard-adjacent |

**Why this order.**
- P1 and P4 cost nearly nothing, and they decide whether the "capture the headroom" target exists at all.
- P3 has to be done before P1's verdict can be trusted on OR (rule 14). It is ranked above P2 only because it is cheaper.
- P2 is the most promising source of a *method*: changing p rather than selecting among draws. Its stored-row check should run in the same pass.

**Parking lot.** None.

Sources:
- [Deep Think with Confidence, arXiv:2508.15260](https://arxiv.org/abs/2508.15260)
- [Progressive-Hint Prompting Improves Reasoning in Large Language Models, arXiv:2304.09797](https://arxiv.org/abs/2304.09797)
- [Give Up to Get More: Priors, Not Policies, Govern Test-Time Compute Allocation, arXiv:2611.06372](https://arxiv.org/pdf/2611.06372)