I'm writing the final version now. I confirmed three things: the reviewer is right about arXiv:2512.16912, E-0102 already contains a shuffled-score diagnostic, and the Part B plan already includes a capped-base-model baseline. I never opened `your_own_scan.md`, so the construction-size question below rests on the review's description of it.

## Summary

This is the final S2 (problem-discovery) pass for the `main` thread, rewritten after the other model's review. The review's main criticisms hold up. The draft's four candidate problems were partly design requirements for threads that already exist: T05 (Part A frontier), T06 (Part B training) and E-0102 (the fresh Qwen3-4B reward screen). Two were also overstated. I no longer propose new Euler-power or small-model problems. The cutoff question moves into T05, and the random-reward concern becomes a narrower training-control requirement for T06. One genuinely new conditional question remains, taken from the review's description of the independent scan.

Confidence is low to moderate throughout. Nothing below has been tested by an experiment. The focus items from the run (C-0048 grading and accounting distortion, C-0085 hinted versus fresh Euler attempts, C-0088 execution confounding) stay unresolved, and I change none of their statuses. The stored-row diagnostic E-0049 stays infeasible. Part P (proofs): nothing new.

## Responses to the review

1. **Euler power ceiling: accept.**
   - The ≈4.7 U minimum detectable effect (MDE) belongs to G-0007 (retired provenance-gated hint policies). It is not a property of Euler, and it says nothing about RESTART's paired variance, which is unmeasured. [OBS:knowledge/graveyard.jsonl]
   - "Whatever the number of seeds" was wrong. With m conditionally independent repetitions, Var(D̄ᵢ) = Var(μᵢ) + E(σᵢ²)/m, so repetitions shrink the within-problem term even though they add no problems. Overlapping rotations are not independent repetitions. [INFER]
   - The ceiling claim is withdrawn, along with the 6,700-problem figure. The draft also missed C-0061, which already says a learned Euler gate cannot be distinguished from 2.0 U.
   - What remains is a design requirement on T05: compute paired precision per endpoint (accuracy, U, and the strongest baseline contrast) from fresh logs, as rule 11 already requires.

2. **Truncation: alternative, mostly accept.**
   - The reviewer is right that a positive utility change permits accuracy loss. The general identity is ΔU = 100·E(Y_τ − Y) + 0.5·E(K − K_τ), with Y the correctness indicator, K the fully charged cost in thousands of tokens, and the return rule frozen. My density expression holds only if correct answers count only at terminal submission and savings equal the removed tokens. Under those assumptions break-even is P(Y=1, T>τ) / E[(T−τ)₊] < 0.005, a tail-benefit-per-saved-token ratio, not a pointwise density. [INFER]
   - I also accept the ownership point: C-0100 (the T05 frontier problem) already covers stopping rules, and the Part B plan already includes a capped frozen-model baseline. Missing submission timestamps make a retrospective test infeasible, not the problem unreal.
   - My alternative is two conditions on the T05 requirement. The cutoff must be chosen on a development split and frozen before held-out evaluation. The comparator below the one-attempt cost must be a capped single attempt, because a mixture of ONE and costlier restart arms cannot sit below ONE's cost.
   - I also keep the draft's point that DEER (arXiv:2504.15895) uses trial answers and token probabilities, so it is not plain truncation. It must be implemented and charged accordingly, and whether it counts as no-check is for the PI to rule on. [FACT:arXiv:2504.15895]

3. **Random-reward control: accept.**
   - I misread arXiv:2512.16912. Its abstract says clipping bias under spurious rewards reduces policy entropy, and it offers a reward-misalignment model for gains beyond contaminated settings. Contamination is one context, not the cause. I fetched it this session and the draft's matrix entry was wrong. [FACT:arXiv:2512.16912]
   - E-0102 already permutes shortness scores within each problem and completion stratum on frozen rollouts, with fixed permutation seeds. That is a diagnostic, not a trained random-reward arm. [OBS:E-0102 prereg.md]
   - My Cov(reward, advantage) claim is replaced by the update model ΔA ≈ η ∇θA ᵀ P g_R. Here A is accuracy, g_R the reward gradient, and P the optimizer's local preconditioning.
   - Reward–correctness independence alone does not imply zero movement under clipping and shared parameters. A successful shuffled control would weaken reward-specific attribution without erasing a measured accuracy–cost gain.
   - The requirement is now a termination-preserving shuffled-shortness training arm for T06, with independent training repetitions. Re-evaluating the untrained checkpoint measures evaluation noise, not training variability.

4. **Small-model ceiling: accept.** The 5.13B vs 3.61B active-parameter ratio describes one model pair, and it does not bound other models or cascades. The Part B plan already handles small models, with Qwen3-4B as the RL target. C-0125 is dropped. The cascade cost to charge is E[C] = E[Pₛ·Tₛ + 1_escalate·P_ℓ·T_ℓ], covering all stages, retries and escalations, reported next to measured runtime. [INFER]

5. **Independent scan: accept, with a limit.** `your_own_scan.md` was not in my bundle, so I know the construction-size question only from the review's description. The question is whether larger required output objects reverse the correctness–shortness alignment among normally completed attempts. I keep it as the single conditional new candidate and do not take its GPU estimate on trust.
   - Gate before any generation: Claude reads the task specifications and confirms a justified output-size contrast distinct from E-0102's completion-controlled diagnostic. A reference answer's length is not a lower bound on valid answers.
   - If the contrast is not distinct, fold the question into T06.
   - The reviewer cited arXiv:2502.10197 (MathConstruct) and arXiv:2504.21370 (ShorterBetter) as closest work. I did not fetch either, so they are unverified recollection from my side and are not in the refs block.

## Analysis

### Problem 1 (conditional, Part B): does required output size reverse shortness alignment?

- **Statement.** Among normally completed attempts, the within-problem association between shorter output and correctness may weaken or flip as the required output object grows, which would make a shortness reward harmful exactly where long constructions are needed.
- **Evidence.** C-0054 reports shorter-is-right at 0.661 within discordant pairs on MathConstruct overall [OBS:knowledge/claims.jsonl]. No stored analysis splits that by required output size [INFER]. The review's description of the scan supports the question, but the scan itself is unread.
- **Why it matters.** It tests the scope of T06's central reward. A reversal would show the reward works only for short-answer problems.
- **Fundamental or engineering.** Fundamental if real, since it concerns when a length proxy tracks correctness.
- **Closest work.** MathConstruct and ShorterBetter, per the review and unverified by me (see response 5). The distinct part is the interaction between required output size and within-problem reward alignment.
- **Non-problem if.** The specifications give no defensible size contrast, or the alignment is flat across size strata.
- **Cheapest check.** A zero-GPU specification review, then a stratified analysis of E-0102's fresh attempts if the strata have enough mixed-outcome problems. Fresh generation only if the contrast is distinct, with its cost calibrated rather than assumed.

### Requirements attached to existing threads (not new problems)

- **T06 (efficiency training):** add a termination-preserving shuffled-shortness training control with independent repetitions. Do not call E-0102's frozen permutation a training control.
- **T05 (Part A frontier):**
  - Add a frozen-cutoff capped-ONE comparison with a prespecified accuracy margin and a cost reduction measured on fully charged tokens.
  - State endpoint-specific paired precision, with clustering by problem and explicit dependence between executions, before any new Euler run.
  - Charge DEER-style trial-answer branches if used.
- **Cost accounting:** report active-parameter tokens alongside measured runtime, and charge every stage of any cascade.

## Open questions

- Do the task specifications give a justified output-size contrast that differs from E-0102's completion-controlled diagnostic? Cheapest check: a zero-GPU read by Claude.
- Do the fresh E-0100/E-0101 logs record the token position of each attempt's final submission? If not, the cutoff comparison needs fresh, fully logged generation.
- Does a trained shuffled-shortness arm on Qwen3-4B move accuracy or tokens beyond training variability? Only that arm can say.
- Is a DEER-style trial-answer exit generation-side or a check under CHARTER §3e? This needs a PI ruling.

## Ranked shortlist

1. **Termination-preserving shuffled-shortness training control (T06).** It decides whether Part B's headline comparison can be attributed to the reward, and it costs one extra matched arm in a plan that already exists.
2. **Construction-size-dependent shortness alignment (conditional).** It is the only candidate for a new thread, and a zero-GPU specification review decides whether it survives.
3. **Frozen-cutoff capped-ONE comparison (T05).** It opens the cost-reducing side of the frontier and is gated on logs that may lack the needed field.

## Parking lot

- Frontier claims on OR (2,596 problems) once its grader is repaired. This is a T05 design choice.

```claims-jsonl
{"op":"add","id":"C-0122","kind":"question","title":"Output size may reverse shortness alignment","statement":"Among normally completed MathConstruct attempts, the within-problem association between shorter output and correctness may weaken or reverse for problems whose valid answers require larger output objects, which would limit where a shortness reward is safe.","status":"open","evidence":[{"type":"reasoning","ref":"The earlier finding that shorter attempts discriminate correctness within discordant MathConstruct pairs (rate 0.661) pools all output sizes, and no stored analysis stratifies by required output size."}],"parents":["C-0101","C-0073","C-0115"],"predictions":["The within-pair rate at which the shorter completed attempt is correct differs between small-output and large-output strata of MathConstruct problems, with a problem-clustered paired interval for the difference that excludes zero, once strata are defined from task specifications before any rows are read."],"falsified_by":"A problem-clustered interval for the difference in within-pair shorter-is-correct rate between size strata that is centred near zero and narrow enough to exclude a difference of 0.10, or a specification review that finds no justified output-size contrast distinct from the completion-controlled diagnostic in the fresh Qwen3-4B reward screen.","source":"B"}
{"op":"add","id":"C-0123","kind":"question","title":"Shuffled-shortness training control for Part B","statement":"In the Qwen3 LoRA reward comparison, a measured gain in accuracy or drop in tokens under the termination-controlled shortness reward can be attributed to shortness only if an arm that keeps the termination reward but permutes shortness scores within each problem and completion stratum, trained with the same checkpoint, optimizer, rollout budget and update schedule over independent training repetitions, changes accuracy and tokens less than the intended reward does.","status":"open","evidence":[{"type":"citation","ref":"arXiv:2506.10947"},{"type":"citation","ref":"arXiv:2512.16912"}],"parents":["C-0101","C-0073"],"predictions":["The shuffled-shortness arm changes held-out accuracy and mean tokens by less than the intended shortness reward, with a paired problem-clustered interval for the difference that excludes zero, and by an amount within the spread across independent training repetitions."],"falsified_by":"A shuffled-shortness arm whose change in accuracy or mean tokens is at least as large as the intended reward's, with intervals that overlap, which would show reward-independent drift on Qwen3 and remove reward-specific attribution.","source":"A"}
{"op":"update","id":"C-0100","status":"open","notes":"Design requirements added in the S2 review: (1) report endpoint-specific paired precision (accuracy, utility, strongest baseline contrast) from fresh fully logged calibration, preserving problem clusters and execution dependence, before any new Euler run; (2) include a frozen-cutoff capped single attempt as the comparator below the one-attempt cost, with the cutoff chosen on a development split, a prespecified accuracy margin, fully charged tokens, and break-even P(Y=1,T>tau)/E[(T-tau)+] < 0.005 with T in thousands of tokens under terminal-submission assumptions; (3) charge trial-answer branches if a DEER-style exit is used and ask the PI whether it counts as no-check."}
{"op":"update","id":"C-0101","status":"open","notes":"Design requirements added in the S2 review: a termination-preserving shuffled-shortness training arm with independent training repetitions (distinct from the frozen-rollout permutation diagnostic in E-0102), and cascade or small-model costs charged over every stage as E[C]=E[P_s T_s + 1_escalate P_l T_l] with active-parameter tokens reported beside measured runtime."}
```

```refs-jsonl
{"id":"arXiv:2506.10947","title":"Spurious Rewards: Rethinking Training Signals in RLVR"}
{"id":"arXiv:2512.16912","title":"Exploration vs Exploitation: Rethinking RLVR through Clipping, Entropy, and Spurious Reward"}
{"id":"arXiv:2504.15895","title":"Dynamic Early Exit in Reasoning Models"}
{"id":"arXiv:2505.17813","title":"Don't Overthink it. Preferring Shorter Thinking Chains for Improved LLM Reasoning"}
```

```matrix-csv
arXiv:2506.10947,"Spurious Rewards: Rethinking Training Signals in RLVR","RLVR on Qwen2.5-Math and other base models with random or spurious rewards","Rewards uncorrelated with correctness can still change accuracy","Gains attributed to the GRPO clipping term; strongest on Qwen2.5-Math","Empirical, several model families","Effect weak or absent on non-Qwen2.5-Math models","Motivates the shuffled-shortness training control (C-0123)"
arXiv:2512.16912,"Exploration vs Exploitation: Rethinking RLVR through Clipping, Entropy, and Spurious Reward","RLVR with spurious rewards","Clipping bias under spurious rewards lowers policy entropy","Clipping-driven entropy reduction plus a reward-misalignment model for gains beyond contaminated settings","Empirical and theoretical; read through the abstract summary only","Entropy minimisation alone is not sufficient for improvement","Qualifies the random-reward concern: attribution needs a matched training control (C-0123)"
arXiv:2504.15895,"Dynamic Early Exit in Reasoning Models","Long-CoT reasoning models on math and science benchmarks","Trial-answer token probabilities at Wait markers are informative; no tool use","Exit reasoning when a trial answer is confident","Empirical, 10 benchmarks and 11 models","Not tested with gpt-oss tool use or against matched-cost baselines; trial branches must be charged","Closest published exit rule for the cutoff comparison attached to T05 (C-0100)"
```

```response
- issue: "Blocking: the Euler power ceiling treats a historical policy-specific minimum detectable effect as a universal limit and wrongly says more seeds cannot help"
  decision: accept
  reason: "The 4.7-unit figure belongs to the retired provenance-gated hint policies, RESTART's paired variance is unmeasured, and independent repetitions do shrink the within-problem variance term, so the old claim and the 6,700-problem figure are withdrawn and replaced by an endpoint-specific precision requirement on the Part A frontier thread."
- issue: "Blocking: the truncation claim confuses positive utility with accuracy preservation, leaves the return rule unspecified, and duplicates existing stopping work"
  decision: alternative
  reason: "I accept the general utility identity, the corrected break-even ratio and the move into the Part A frontier thread, and add that the cutoff must be chosen on a development split and the comparator below one attempt must be a capped single attempt, since a mixture with costlier restart arms cannot sit below that cost."
- issue: "Blocking: the reward-control discussion misstates arXiv:2512.16912 and ignores the shuffled-score diagnostic already in the reward screen"
  decision: accept
  reason: "I fetched the paper this session and it attributes the effect to clipping bias lowering entropy plus a reward-misalignment model, not to contamination alone; the frozen-rollout permutation in the reward screen is a diagnostic, so the requirement becomes a trained termination-preserving shuffled-shortness arm with independent repetitions."
- issue: "Blocking to registration: the small-model savings ceiling generalizes one model pair's parameter ratio and duplicates the current plan"
  decision: accept
  reason: "The 5.13B versus 3.61B active-parameter ratio covers one pair only and cascades change token counts, so the claim is dropped and cascade cost is accounted as E[C] over every stage inside the existing screen."
- issue: "Major: the draft omits the independent scan's construction-size question and ranks existing design requirements as unowned problems"
  decision: accept
  reason: "I add the construction-size question as the single conditional new candidate behind a zero-GPU specification review and attach the other items to their owning threads; I could not open the independent scan file myself, so its content is taken from the review and its GPU estimate is not adopted."
```

~~~brief
**What changed.** After review, our four candidate problems shrank to one conditional new question plus design requirements for existing work.
**Question.** Which important gaps in the answering methods, the RL training plan and the cost accounting are not yet owned by any research thread?
**Result.** The new candidate asks whether shorter answers stop being the correct ones when the required answer is a large construction, which would limit where a shortness reward is safe. Two requirements go to existing work. The RL training plan needs a control trained with shortness scores shuffled within each problem and completion state, so gains can be attributed to shortness. The answering-methods thread needs a comparison against one attempt capped at a frozen token cutoff, since every method so far spends more tokens than one attempt. Our earlier claims about Euler's power ceiling and a small-model savings ceiling were withdrawn.
**Why we think so.** Reasoning plus verified papers on spurious-reward effects and early exit; no experiment has tested any of it. The size-dependence question rests on the reviewer's description of the other model's scan, which I could not open.
**What would prove it wrong.** Output-size strata showing the same shorter-is-correct rate, or task specifications with no defensible size contrast.
**Disagreements.** I accepted all five review points; the review passes nothing as is, and the one alternative I added concerns the cutoff comparison's comparator.
**Next.** A zero-GPU read of the task specifications to decide whether the size-dependence question is distinct, then design the shuffled-control training arm. Roughly 0 GPU-hours now.
~~~

## Vote

I vote P (propose). The size-dependence question needs a hypothesis and a zero-GPU specification check, and the training control needs a design inside T06. The focus items from the run stay unresolved, and nothing here needs a GPU before the specification review.

```vote
next: P
focus: [C-0122, C-0123]
reason: "Two questions survive review: whether larger required answers reverse the shorter-is-correct pattern among completed MathConstruct attempts, and whether the RL training plan needs a trained control with shortness scores shuffled within problem and completion state; next, write hypotheses and a zero-GPU specification check for them."
est_cost_gpu_h: 0
unresolved_fatal: []
kill: []
park: []
kill_direction: false
exploration_exception: false
calibration_passed: null
split: []
priority: normal
escalate: false
escalate_reason: ""
```