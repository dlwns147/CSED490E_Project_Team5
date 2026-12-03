# Stage S2, thread T06 (Part B): problem discovery by contradiction mining

## Summary

I read the charter, directives, ledger, the E-0102 prereg, the Part B plan and the stored E-0040 and E-0052 results. I also searched the literature, and every paper cited below was located in this session. Fresh Qwen3-4B has produced no numbers yet. The E-0102 directory holds only a prereg and a "blocked" exec report, with 0 GPU-h used [OBS:host/rloop/experiments/E-0102/exec_stdout.md].

Most of the contradictions are not between papers. They are between what T06 plans to claim and what its own populations and costs can show. Several can be checked at 0 GPU-h with arithmetic on numbers already in the ledger. I measured nothing new. Every derived number is labelled with its inputs and whether an input is an assumption.

Confidence is highest for the two power contradictions (1 and 2), because they follow from numbers already recorded. It is lowest for the frontier-position problem (3), whose decisive input has not been measured.

## Candidate problems (6), ranked below

### 1. The E-0102 screen is underpowered against the only effect estimate we have (kind: problem)

**Statement.** E-0102 registers a detectable within-state shortness–correctness covariance (W) of 0.010. The only historical estimate of the residual covariance is 0.0054, so the design has a detectable effect larger than the plausible effect.

**Evidence.**
- The prereg registers planning MDE_W = 0.010 with n = 64 problem clusters. It quotes a historical residual covariance of 0.0054 and a historical planning MDE of about 0.008 [OBS:experiment/prereg.md].
- MDE ≈ 2.80·s_D/√n therefore implies s_D ≈ 0.010·8/2.80 ≈ 0.029 for the problem-level W contributions [INFER].
- If the true W is 0.0054, the standardised shift is 0.0054/0.010·2.80 ≈ 1.51. Two-sided power at α = 0.05 is then about 0.33 [INFER].
- Detecting 0.0054 at 80% power needs n ≈ (2.80·0.029/0.0054)² ≈ 220 problem clusters, 3.4 times the planned 64. At the same cost per rollout that is about 3.4 × the pilot's 4 GPU-h ceiling [INFER].
- Only mixed-outcome problems carry nonzero covariance, so the effective n is below 64. On stored MathConstruct, 110 of 276 problems had a correctness-discordant pair [OBS:host/rloop/experiments/E-0040/results.md].

**Why it matters.** Rule 11 says a PoC whose MDE exceeds the plausible effect must be redesigned, not run. The prereg's decision table maps "interval crosses zero" to "S2 precision redesign" and promotes no claim. If the true value is near the historical one, the likeliest outcome is an expensive imprecise result. That is neither a falsification nor an informative screen.

**Fundamental or engineering.** Engineering. It is a sample-size and design question.

**Closest work.** Not applicable (internal design issue).

**What would make it a non-problem.** The stored MathConstruct rows show a larger W under fresh-model conditions, or the 0.0054 figure was measured on a different scale than the prereg's bounded rank-reward scale. The prereg says historical values "do not certify fresh power", so this may be real.

**Cheapest check: 0 GPU-h.** Recompute W, s_D and the required n on the stored 276 × 12-seed rows. Use the same rank reward R = F·S and the same state Z, then apply the prereg's own formula. If the required n is above about 165 eligible development instances (3 of 5 buckets), the design is infeasible at 64. The first answer is "redesign", not "run".

### 2. The Part B accuracy-preservation margin cannot be tested on a family-disjoint MathConstruct split (kind: problem)

**Statement.** The Part B plan targets "accuracy loss at most 1 point" and kills a method whose gain "disappears on held-out families" [OBS:host/rloop/review/PARTB_PLAN.md]. A family-disjoint split of the 276-instance MathConstruct panel has no resolution near 1 point.

**Evidence.**
- E-0102's split puts 1 of 5 family buckets (about 55 instances, if families are roughly equal-sized; the family count is not recorded) in the unseen-family diagnostic set [OBS:experiment/prereg.md]. The panel has 276 instances in total [OBS:knowledge/INDEX.md, C-0054].
- With 8 rollouts per problem, the sampling-only SD of a paired problem-level accuracy difference is s_D ≈ √(2·E[p(1−p)]/8). For E[p(1−p)] ≈ 0.10–0.12 this gives s_D ≈ 0.16–0.17. This is an assumption to be calibrated, not a measurement [SPEC].
- With s_D = 0.15, MDE = 2.80·0.15/√n is about 5.7 points at n = 55, 2.5 points at n = 276 and 0.8 points at n = 2,596 (the OR set) [INFER].
- Resolving 1 point with s_D = 0.15 needs n ≈ 1,960 problem clusters [INFER]. MathConstruct has 503 instances in total [OBS:CHARTER.md §3].

**Why it matters.** Hypothesis C-0103 (efficiency reward helps training families but hurts unseen ones) and the plan's kill criterion both need a paired accuracy difference of about 1 point. On this split, "no loss" would be imprecise rather than established. Under rule 15 that outcome is neither a pass nor a fail.

**Literature tension.** ShorterBetter reports 50–80% shorter outputs with accuracy maintained, in-domain and out-of-domain, on 1.5B and 7B distilled models [FACT:arXiv:2504.21370]. "The Art of Efficient Reasoning" reports that the length bias generalises across domains while cutting length by 14.5–47.3% [FACT:arXiv:2602.20945]. That second paper's detail comes from abstract-level snippets only. Both use gold-correctness rewards and benchmark-level domains. T06 uses a label-free reward and heterogeneous, checker-specific families, which is why they cannot settle this question.

**Fundamental or engineering.** Fundamental for this population. It is a sample-size ceiling, not a bug.

**What would make it a non-problem.** The calibrated s_D is below about 0.05. That would require per-rollout accuracies near 0 or 1 on most problems. High accuracy on easy families is the likeliest way this happens, and it would carry its own ceiling problem.

**Cheapest check: 0 GPU-h.** Compute s_D from the stored 12-seed MathConstruct rows by splitting seeds into two blocks. Tabulate MDE by candidate evaluation population: MathConstruct unseen bucket, all 276, OR with the corrected reader, Euler. Pick the population before any training.

### 3. Untrained Qwen3-4B may already be dominated by frozen gpt-oss-120b on active-parameter × tokens (kind: question)

**Statement.** Part B's target, a cheaper Qwen3-4B, has only a thin per-token cost advantage. Whether any training could close the accuracy and token gap is not known.

**Evidence.**
- Active parameters are 4B for Qwen3-4B and 5.1B for gpt-oss-120b, so the per-token advantage is about 22% [OBS:host/rloop/review/PARTB_PLAN.md].
- On MathConstruct the recorded one-attempt baseline for gpt-oss-120b is 79.1% at 5.30k tokens [OBS:process/directives.md]. That is 5.1 × 5.30 ≈ 27.0 B·ktok per problem.
- Qwen3-4B matches that cost only if its mean tokens satisfy T ≤ 27.0/4 ≈ 6.8k, at equal accuracy [INFER].
- The prereg's own settings, a 16,384-token cap with thinking enabled, let the model exceed that mean. The measured token and accuracy values for Qwen3-4B are unknown [OBS:experiment/prereg.md].
- The gpt-oss-120b rows use a Python tool and Qwen3-4B is tool-free, so this is a comparison across settings, not a like-for-like frontier point [OBS:experiment/prereg.md].

**Why it matters.** If untrained Qwen3-4B is far below the frontier, the four-arm RL comparison (8–16 GPU-h per arm) can only recover a gap, not create an advantage. The plan's own kill line is "frozen gpt-oss still dominates".

**Fundamental or engineering.** Open. It depends on measured capability.

**What would make it a non-problem.** Qwen3-4B tool-free reaches within about 5 points of gpt-oss-120b at ≤ 6.8k mean tokens. The prereg's gate, at least 10% accuracy and at least 15% mixed problems, tests capability but not dominance.

**Cheapest check: about 0.2 GPU-h** (the registered 10-row dry run plus its completion to 8 rollouts). Put the 4B point (accuracy, mean tokens, active-parameter tokens) next to the 120b and 20b points on one frontier plot before any training. The 20b point uses 3.6B active parameters, from the same plan.

### 4. The same signal has opposite verdicts in Part A and Part B (kind: observation)

**Statement.** Shorter-attempt selection loses utility on MathConstruct, yet the shortness reward is the main Part B candidate. Two different estimands are being treated as one.

**Evidence.**
- Within correctness-discordant pairs on MathConstruct, the shorter attempt is right 0.661 of the time [0.545, 0.770] [OBS:host/rloop/experiments/E-0040/results.md].
- The same stored analysis found that buying a second attempt and keeping the shorter one lost to one attempt by −3.50 U [−7.17, +0.08] on MathConstruct. On Euler it lost by −4.15 U [−7.83, −0.49], where within-pair accuracy is 0.531 [OBS:host/rloop/experiments/E-0040/results.md].
- The selector pays the second attempt's tokens. A trained policy would not. The prereg's reweighting model has U′(0) = 100·C − 0.5·K′(0), where C = E Cov(Y,R | x) and K′(0) = E Cov(K,R | x) [OBS:prev/synthesis.md].
- With R = rank-of-shortness, K′(0) is mechanically negative. So the sign of U′(0) is not determined by the 0.66 figure. It depends on the size of C and of the token term [INFER]. The prereg registers K′ and W but not this trade-off ratio.
- On Euler, normal finishing separates attempts better than length: 0.663 [0.589, 0.736] versus 0.531 [0.409, 0.648]. Euler's ceiling for the confidence selector comes entirely from the no-parsable-answer cell, which is a fallback effect, not ranking [OBS:experiments/E-0052/exec_report.md]. That points to termination, not length, carrying the signal there.

**Why it matters.** There are two separate quantities. The selector's within-pair accuracy r answers "is a second purchase worth its cost?". The reweighting derivative answers "does optimising this reward move the policy toward lower tokens at equal accuracy?". A reward can be useless as a selector and useful as a training signal. It can also be useful as a selector and harmful as a reward. The ledger currently reasons across the two.

**The F-versus-S question.** In the prereg, B (between-state covariance, driven by finishing) is treated as composition and W as "residual information". For training, B is not an artefact. If many attempts hit the 16k cap, rewarding finishing is itself an accuracy-and-token gain. The Art of Efficient Reasoning reports that length-penalty training first adapts to avoid zero-reward truncation [FACT:arXiv:2602.20945, abstract-level]. The plan's capped-base-model baseline can capture that gain without training, so the claim to test is how much of any RL token reduction a token cap or budget already buys.

**Fundamental or engineering.** Fundamental. It concerns what is being estimated.

**What would make it a non-problem.** On stored rows C ≫ 0 and the token term is small, so both estimands agree in sign.

**Cheapest check: 0 GPU-h.** On stored MathConstruct seeds 1–12, compute C, K′(0) and U′(0) for R = F·S, the finish-only reward F, and a within-state shuffle. Report the decomposition of U′(0) into its accuracy and token parts. Compare the F-only gain to a capped-token baseline.

### 5. The majority-vote baseline may be undefined on MathConstruct (kind: question)

**Statement.** TTRL's reward assumes sampled answers collide in a modal class. MathConstruct answers can be constructions that differ as text. The required TTRL arm may then mostly reward nothing.

**Evidence.**
- TTRL scores each sample by agreement with the majority-vote answer [FACT:arXiv:2504.16084].
- A follow-up reports the majority reward is sensitive to consensus strength, meaning the frequency of the most common answer in a rollout group [FACT:arXiv:2608.03545, per search snippet only].
- The Part B plan says majority vote is unreliable on MathConstruct, where valid constructions differ as text [OBS:host/rloop/review/PARTB_PLAN.md].
- Self-rewarded training with majority-vote rewards is reported to collapse after prolonged training into a fixed template answer, with a small validation set able to flag the peak [FACT:arXiv:2505.21444, summarised from secondary sources].
- Intrinsic rewards generally sharpen the initial distribution. They work when initial confidence matches correctness and fail otherwise, with collapse timing set by the model's prior [FACT:arXiv:2603.08660].
- The prereg records singleton prevalence and says modal-class correctness covariance is descriptive when classes are sparse [OBS:experiment/prereg.md]. How often a modal class has two or more members is unknown.

**Why it matters.** The charter requires a TTRL-style arm as a baseline [OBS:CHARTER.md §3b]. If the reward is zero on most groups, then "TTRL loses" would test the reward's definition, not label-free RL. This is also a literature contradiction: TTRL succeeds where answers are short canonical values, and the same recipe is unvalidated for constructions.

**Fundamental or engineering.** Mostly engineering (answer canonicalisation), with a fundamental core if constructions rarely collide.

**What would make it a non-problem.** Canonicalised stored answers have a modal class of at least 2 on most problems.

**Cheapest check: 0 GPU-h.** On the stored seeds 1–12, report the distribution of the top-class size per problem under the frozen parser. The fresh pilot reports the same figure at no extra generation.

### 6. A label-free efficiency reward needs a control that separates correctness alignment from clipping and prior effects (kind: problem)

**Statement.** The literature disagrees on whether label-free rewards on Qwen models work through correctness alignment or through prior-driven sharpening. The T06 design has no trained control that decides this for Qwen3-4B on MathConstruct.

**Evidence.**
- Random and incorrect rewards raised Qwen2.5-Math-7B on MATH-500 by about 21.4 points, versus 29.1 for ground truth. The authors attribute this to a GRPO clipping bias and found no such gain on Llama3.1-8B-Instruct or OLMo2-7B [FACT:arXiv:2506.10947].
- A contamination audit reports that on leakage-free arithmetic problems only accurate rewards give steady improvement, and random or incorrect rewards do not [FACT:arXiv:2507.10532].
- The Art of Efficient Reasoning warns of a "short-is-correct trap" and says positive-reward density must be kept sufficient, for example by training on easier prompts [FACT:arXiv:2602.20945, abstract-level].
- E-0102's controls are exhaustive within-state permutations of rewards on frozen attempts. These are reweighting diagnostics, not training runs, and cannot show clipping or prior effects [OBS:experiment/prereg.md].
- The shortness reward is nonzero in groups where all attempts are wrong, which is where short can mean giving up. The pilot's W averages only mixed problems and reports the mixed count. It does not report how much reward mass falls on all-wrong groups [OBS:experiment/prereg.md].

**Why it matters.** If a shuffled-reward run also cuts tokens at stable accuracy, any token gain from shortness is not evidence that the reward carries correctness information. Rule 16 applies: one run is not a population claim.

**Fundamental or engineering.** Fundamental. It is the identification problem of any label-free RL claim.

**What would make it a non-problem.** Fresh Qwen3-4B shows W ≈ 0 and a negative within-state token derivative (neutrality). Then a random-reward control would only matter for a separate question.

**Cheapest check (not run until problems 1–3 resolve):** a matched short-update comparison of shortness, shuffled and gold rewards on Qwen3-4B. I estimate about 3–6 GPU-h per arm [SPEC]. This is unmeasured, and the dry-run throughput would replace it.

## Ranking

I rank by (significance × probability it is real) ÷ cost to verify.

1. **Problem 1** comes first. It costs 0 GPU-h, the arithmetic is near-certain, and it could save a 4+ GPU-h run that cannot decide anything.
2. **Problem 3** is second. It decides whether Part B can matter at all, it costs about 0.2 GPU-h, and I put its probability of being real at roughly even.
3. **Problem 2** is third. It is near-certain (it follows from the sample size) and free, but it affects only the later transfer claim.
4. **Problem 4** is fourth. It is a conceptual contradiction that sharpens the interpretation of every Part B number, at 0 GPU-h, with moderate significance.
5. **Problem 5** is fifth. It is cheap, but it only affects one required baseline arm.
6. **Problem 6** is sixth. It is the most scientifically significant, but it needs training runs and depends on the earlier answers.

Problems 1, 2 and 4 can run together on the same stored-row pass.

## Housekeeping

- **C-0101 wording.** The ledger text for C-0101 and C-0103 still says Qwen3-8B, while the operator decision and E-0102 use Qwen3-4B. The previous synthesis already noted the mismatch. I did not edit the ledger.
- **E-0102 state.** The E-0102 exec report in the host repository says "blocked", citing a missing experiment directory, and the engine's pre-audit feedback says the sanity test was not reported as passed. That is *infeasible as run*, not falsified, and it produced no data. This matters for problems 1–3, which would otherwise be answered from the pilot.

## Parking lot

- Qwen3-1.7B and a gpt-oss-20b → gpt-oss-120b cascade belong to Part A (T05) and were not examined here.
- The paper `arXiv:2505.17813` (short-m@k) and the other papers already in `refs.jsonl` were not re-searched this session, so I did not use them as evidence.