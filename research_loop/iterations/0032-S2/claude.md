# S2 problem discovery: contradiction mining, iteration 32 (main thread, Part A)

## Summary
I read the charter, the directives, the claim ledger (C-0047 to C-0084), the E-0049 fix report and its `report.json`, and two papers I verified in this session. The strongest contradiction is on Euler. Progressive-Hint Prompting (PHP) gains about 7.6 accuracy points over one attempt, at fewer tokens than ASC-2 (two attempts with a selector), which gains only 3.3 points. Yet the earlier analysis says PHP works only through "adoption" of the hint and not through better computation, and no observable first-attempt cell makes a fresh second attempt pay. These facts cannot all be true unless the hinted second attempt behaves differently from a fresh attempt. The most likely difference is how the attempt terminates. That makes this the Euler gap the directives ask for. Confidence is moderate: the PHP number is a single seed and has not been re-audited. Below are five candidate problems with the cheapest check for each. I propose no methods here.

**Numbers used throughout (Euler, 170 problems, recorded labels, from E-0049 `report.json`; descriptive only, because E-0049's registered endpoints were infeasible):**

| Arm | Accuracy | Mean tokens | Source |
|---|---|---|---|
| ONE (single attempt), mean of 6 rotations | 51.5% | 10.5k | E-0049 |
| ASC-2 | 54.8% | 27.2k | E-0049 |
| ALWAYS-SHORTER (two attempts, keep the shorter) | 52.0% | 21.0k | E-0049 |
| PHP, seed 5 | 59.4% | 23.5k | E-0049 |
| ONE, seed 5 | 51.8% | 10.0k | E-0049 |

Recorded utility is U = 100·acc − 0.5·ktok. E-0049 recorded a hindsight ceiling H = 3.81 U, a mean change of −2.76 U for buying a second attempt after a process failure, −2.00 U after a submitted answer, and a partition ceiling A = 0 [OBS:experiment/results/report.json].

---

## P1. PHP beats independent resampling on Euler, but "hint adoption" cannot explain that
**Kind:** problem.
**Statement:** On Euler, a hint-conditioned second attempt gains more accuracy than a fresh second attempt with any selector we measured. The recorded explanation, that the gain comes from adopting the hint plus fallback copying, does not account for that excess.

**Evidence**
- PHP: 59.4% at 23.5k tokens, against ONE at 51.8% at 10.0k on the same seed (seed 5, n = 170) [OBS:experiment/results/report.json].
- ASC-2: 54.8% at 27.2k tokens [OBS:experiment/results/report.json].
- Buying a fresh second attempt has a negative recorded mean in both first-attempt cells (−2.76 U and −2.00 U) [OBS:experiment/results/report.json].
- E-0013/E-0014 found that a *wrong* hint helps through "any number", not through being close to the answer [OBS:CHARTER §6].
- Inference: copying the first answer back cannot raise accuracy above the first attempt. A gain from "any number" means the hint changes the second attempt's own behaviour. The most plausible channel is termination: a numeric anchor turns runs that would time out or produce no answer into submitted answers [INFER]. That the converted answers are correct more often than chance is speculation [SPEC].

**Why it matters scientifically:** It decides whether conditioning, not resampling, is the lever on hard computation problems. It also bears on whether ASC-style resampling is the right baseline family at all.

**Fundamental or engineering:** Fundamental. It is a question about the conditional distribution of the second attempt, P(Y₂ | hint) versus P(Y₂), and not about a pipeline detail.

**Closest work:** Progressive-Hint Prompting [FACT:arXiv:2304.09797] reports the gain but does not decompose it by termination state. DeepConf [FACT:arXiv:2508.15260] filters traces and does not condition on them. Neither explains a gain that a wrong hint also produces.

**What would make it a non-problem:**
- PHP's +7.6 points is an artefact of a single seed. One seed at n = 170 is weak; P-PHP's MDE (minimum detectable effect) was about 4.7 U.
- The PHP runs had a different token budget or termination cap than the attempts compared with them.
- PHP was graded by a different reader (C-0048, recorded-label inflation).

**Cheapest check:**
1. (0 GPU) On the stored PHP and ONE rows, cross-tabulate the PHP gain by the first attempt's raw finish reason (`stop` versus other) and by whether it submitted an answer. Check that budgets and readers match.
2. (About 3–4 GPU-h, gpt-oss-120b) Generate fresh, fully logged second attempts on the 170 Euler problems under three arms: no hint, a real hint, and a random-number hint. Log finish reasons and per-token logprobs, and charge every token. The prediction to contradict: most of the gain sits in first attempts that did not submit an answer, and the random hint reproduces at least half of it.

## P2. Large hindsight headroom, but zero first-attempt partition value
**Kind:** question.
**Statement:** E-0035 (the priced hindsight headroom measurement) found 2.9–14.3 U of hindsight headroom across families. Yet every first-attempt partition and every ungated signal measured so far returns no gain over ONE. Two explanations compete, and E-0049 could not separate them:
- C-0047 (late-arriving information): the useful information appears only after the second attempt is bought.
- C-0048 (grading and accounting distortion): hindsight selection picks misgraded or undercharged attempts, so the headroom is inflated.

**Evidence**
- E-0035 measured headroom of 2.9–14.3 U [OBS:E-0035].
- E-0049 recorded H = 3.81 U with A = 0 [OBS:experiment/results/report.json]. Its bounds without validation, A between 0 and 43 U, carry no information.
- Stored outputs were cut to 300 characters, and retry calls were never logged [OBS:experiment/exec_stdout.md].

**Why it matters:** If C-0048 holds, the whole Part A acquisition programme is chasing grader noise.

**Fundamental or engineering:** Mixed. The question itself is fundamental (where the information sits). The obstacle that blocked it is engineering (logging).

**Closest work:** None found that resolves it. TTRL [FACT:arXiv:2504.16084] and Tool Verification for TTRL [FACT:arXiv:2603.02203] assume the labels are valid.

**What would make it a non-problem:** A blinded audit of discordant Euler pairs finds a defect rate no higher than in concordant pairs.

**Cheapest check:** This can share P1's fresh generation (no extra GPU): re-grade every discordant pair blind with full outputs. Audit time is the main cost.

## P3. Shorter attempts help on MathConstruct but not on Euler, and the literature says shorter is better
**Kind:** question.
**Statement:** The shorter-attempt rule picks the right attempt at a rate of 0.661 on MathConstruct (interval [0.545, 0.770]; this is C-0054). On Euler, ALWAYS-SHORTER is only +0.5 points over ONE while costing twice the tokens. Published work reports that shorter chains are more accurate within a question.

**Evidence**
- MathConstruct rate from C-0054 [OBS:E-0040]; Euler numbers from E-0049 [OBS:experiment/results/report.json].
- Shorter chains are more often correct within a question [FACT:arXiv:2505.17813].
- Models overthink easy problems and underthink hard ones [FACT:arXiv:2505.00127].
- Candidate resolution: the sign of the length–correctness relation depends on per-problem difficulty p, and Euler sits in the low-p regime where short means "gave up or took a shortcut" (this overlaps T03) [SPEC].

**Why it matters:** A selector whose sign flips with difficulty cannot be used without knowing difficulty. That bears on Part B rewards too: T01 lists shortness as a candidate reward.

**Fundamental or engineering:** Fundamental.

**What would make it a non-problem:** The Euler within-pair rate is simply imprecise around 0.5, and has no difficulty structure.

**Cheapest check:** 0 GPU. Estimate each problem's p̂ cross-fitted on held-out seeds (so the estimate does not reuse the pair being scored). Then stratify the within-pair shorter-is-right rate by p̂ tercile on stored Euler and MathConstruct rows. Compute the MDE first. Leave C-0073 (termination-matched shortness test) to the thread that owns it.

## P4. Tail confidence discriminates on Euler, yet gives no utility, and final-message confidence may be reversed
**Kind:** question.
**Statement:** Three findings point in different directions:
- Pre-loop, unaudited records show CONF-TAIL picking the right member of Euler one-right pairs at 0.70–0.79 [OBS:knowledge/claims.jsonl C-0060 notes].
- CONF-TAIL's utility relative to PROV2 is −0.87 U [−3.34, +1.53] [OBS:knowledge/claims.jsonl C-0060 notes].
- C-0083 hypothesises that final-message confidence is reversed within Euler pairs.

DeepConf reports large gains from confidence filtering [FACT:arXiv:2508.15260].

**Possible resolution, which is arithmetic rather than a mechanism** [INFER]: the gain from selection is about 100·P(discordant)·(r − 0.5). A second attempt costs about 5.25 U (10.5k tokens × 0.5). So with r = 0.75 the method breaks even only if P(discordant) > 0.21. We don't know the Euler discordance rate yet. The cheapest check is to count discordant pairs in the stored Euler rows (0 GPU).

T03 owns the reversal question (C-0053 and C-0083). I only flag that P1's fresh logprob logs would serve T03 too.

## P5. Label-free RL gains versus wrong-mode agreement (owned by T01, noted only)
TTRL reports gains beyond the initial majority-vote accuracy [FACT:arXiv:2504.16084]. Our ASC-2 result is weak on Euler, and C-0072 (wrong-mode reinforcement) predicts harm on problems whose majority answer is wrong. The cheapest reconciliation is T01's replicator-covariance screen (C-0081), computed on stored Euler rows. I do not duplicate it here.

---

## Ranking
| Rank | Problem | Significance | P(real) | Cost |
|---|---|---|---|---|
| 1 | P1 (PHP versus resampling, termination channel) | High | Medium | 0 GPU, then about 3–4 GPU-h |
| 2 | P3 (sign of shortness depends on difficulty) | Medium–high | Medium | 0 GPU |
| 3 | P2 (late information versus label inflation) | High | Medium | Shares P1's generation, plus audit time |
| 4 | P4 (confidence discrimination dominated by cost) | Medium | High (arithmetic) | 0 GPU |
| 5 | P5 (owned by T01) | High | Unknown | Not this thread |

**Why this order.** P1 has the largest observed effect, about 7.6 points, and it targets the Euler gap the directives name. Its first check costs nothing, and the fresh generation it needs also serves P2 and T03. P3 and P4 are 0-GPU checks that would sort out signals already in the ledger. P2 matters most but is the most expensive to resolve, so it rides on P1's runs.

## Process note
E-0049's `report.json` still says `"pass": true`, while its executor marked the registered endpoints infeasible. This phase cannot write files. The executor should mark `report.json` as infeasible / descriptive-only before anything reuses it.

## Parking lot
In E-0045 (the self-written checker), the false-positive rate was 0.95 and 58% of checks gave no verdict. This looks like a checker-execution artefact and not evidence about the model's ability to verify. It is a secondary setting (ii), so it is not pursued here.

Sources:
- [Deep Think with Confidence (arXiv:2508.15260)](https://arxiv.org/abs/2508.15260)
- [Don't Overthink it (arXiv:2505.17813)](https://arxiv.org/abs/2505.17813v2)
- [Between Underthinking and Overthinking (arXiv:2505.00127)](https://arxiv.org/html/2505.00127v1)