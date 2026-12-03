## Summary

This is an S2 problem-discovery pass for the `main` thread, with no assigned lens and no explicit targets. I treated all threads' open questions as given. I looked for problems nobody owns, using the ledger, `RESEARCH.md`, `STATE.yaml`, and four literature checks run this session.

I found four candidate problems, ranked below. None is a method proposal.

1. **Power ceiling.** Euler's 170 problems cannot certify the effects Part A is now chasing. This follows from the ledger's own minimum detectable effect (MDE).
2. **Token-saving side of the frontier.** Every Part A method so far spends more tokens than one attempt to buy accuracy, but the goal also asks for fewer tokens. A truncation-frontier test on fresh logs can settle this at zero GPU, if the logs carry the needed fields.
3. **Missing random-reward control in Part B.** The planned arms in T06 (the Part B thread) do not include one.
4. **Small-model cost bound.** At the charter's cost definition (active parameters × tokens), small models save very little per token.

Confidence: items 1 and 4 rest on arithmetic from verified numbers. Items 2 and 3 are genuinely uncertain.

Part P (proofs): this scan found nothing new. Thread T07 and claims C-0104 to C-0121 already cover the open proof questions.

## Analysis

### Problem 1 — The 170-problem Euler set cannot certify sub-2-utility-unit effects (evaluation gap, Part A)

**Statement.** Frontier claims on Euler cannot be decided at the effect sizes now observed, whatever the number of seeds. Seeds do not add problems, and the bootstrap is clustered by problem (rule 16).

**Evidence.**
- G-0007 (graveyard entry on provenance-gated PHP) records MDE ≈ 4.7 U at n = 170. [OBS:knowledge/graveyard.jsonl]
- Rule 11 gives MDE ≈ 2.80·s_D/√n. Inverting gives s_D ≈ 4.7·√170/2.80 ≈ 21.9 U, where s_D is the per-problem standard deviation of the paired utility difference. [INFER]
- E-0100 (fresh RESTART run) reports RESTART at 53.3% accuracy and 14.28k tokens against one attempt (ONE) at 50.7% and 10.53k. That is about +2.6 points for +3.75k tokens, so ΔU ≈ 2.6 − 0.5·3.75 ≈ +0.7 U. [OBS:RESEARCH.md]
- If s_D is similar to 21.9 U, the n needed to detect 0.7–0.8 U is about (2.80·21.9/0.75)² ≈ 6,700 problems. [INFER]
- Detecting 2.0 U would need about 940 problems. [INFER]
- MathConstruct has 276 problems, which gives MDE ≈ 3.7 U. OR has 2,596 problems and fresh-OEIS has 309. [INFER]
- s_D is not measured for RESTART specifically. It could be much smaller, because RESTART differs from ONE only on a minority of problems.

**Why it matters.** The charter's success criterion needs a paired CI excluding 0 on at least two families. T05 could burn GPU-hours on runs that can only end as "imprecise" (rule 15).

**Fundamental or engineering.** Fundamental for Euler, since the number of problems is fixed. For the frontier question it is partly engineering, because OR (2,596) has enough problems once its grader is repaired (E-0026).

**Closest work.** No paper addresses our populations. The relevant fact is local: G-0007 already hit this wall once.

**What would make it a non-problem.** A measured s_D for RESTART − ONE of about 5 U or less. That gives MDE ≈ 1 U at n = 170.

**Cheapest check.** Compute s_D and the paired MDE for each arm pair from the fresh E-0100/E-0101 logs, which carry per-problem accuracy and tokens. This needs 0 GPU-h and about 1 hour of Claude time. Then decide, before any new run, which family can power the claim.

### Problem 2 — Is there an accuracy-neutral token saving below ONE? (boundary / assumption mining, Part A)

**Statement.** Every Part A method measured so far (ASC-2, PHP, GATE-SHORT, RESTART) spends extra tokens to buy accuracy. The goal "increase or maintain accuracy while reducing tokens" also covers the left side of the frontier, below ONE's cost. That side has no measured baseline and no thread.

**Theory.**
- Let T be an attempt's generated tokens and S(t) the event that it submits a correct answer by token t.
- Cutting every attempt at token τ and returning the parsed answer, or nothing, changes utility by
  ΔU(τ) = 0.5·E[(T−τ)₊] − 100·P(correct submission occurs after τ), with tokens in thousands. [INFER]
- A cut at τ pays exactly when the density of correct submissions per thousand tokens beyond τ is below 0.005 per attempt (0.5 utility units per 100 accuracy points). [INFER]
- This is the Las Vegas restart setting, where cutoff and restart beat waiting if the runtime is heavy-tailed. The ledger holds doi:10.1016/0020-0190(93)90029-9, and its search lens is already attached to C-0100 (the T05 frontier problem).
- The new element is the cut-only branch (no restart), which T05 does not own.

**Evidence.**
- Mean cost is dominated by long attempts. ONE averages about 10.5k tokens on Euler, and C-0113 (declining submission hazard) and C-0116 (hint-assisted restart) both presuppose runaway non-submitting attempts. [OBS:RESEARCH.md]
- The share of tokens spent in attempts that never submit is not measured anywhere in the ledger. [INFER]

**Closest work.**
- DEER (arXiv:2504.15895, *Dynamic Early Exit in Reasoning Models*) reports 19.1–80.1% shorter reasoning with +0.3–5.0% accuracy across 10 benchmarks and 11 models. It exits at "Wait" markers when a trial answer's confidence is high. [FACT:arXiv:2504.15895]
- Short-m@k (arXiv:2505.17813) saves tokens by stopping parallel samples early. [FACT:arXiv:2505.17813]
- Both were evaluated on generic reasoning benchmarks, not on gpt-oss-120b with tool use on Euler / MathConstruct. Neither charges an accuracy-versus-token frontier against matched-cost mixtures of our baselines. That is the unresolved part.

**Why DEER's own-answer-confidence rule could stay inside the no-check setting.** It uses token probabilities, not a judge. That is arguable under CHARTER §3e and I flag it rather than settle it.

**What would make it a non-problem.**
- Correct-submission density beyond the median attempt length is at or above 0.005 per thousand tokens at every τ, so no cut pays.
- Alternatively, the logs do not carry the token position of the final submission.

**Cheapest check.**
- Use the fresh E-0100/E-0101 attempt logs (170 Euler problems × 6 seeds).
- Compute the cut-only frontier A(τ) and mean tokens(τ) on a τ grid, with a problem-clustered bootstrap.
- Compare it with ONE and with ONE-with-restart (a matched-cost mixture of the existing arms).
- Cost: 0 GPU-h if the logs carry the submission token position. If they do not, a 10-row dry run plus a fully logged rerun costs about 3 GPU-h, using the directive's estimate for three-arm Euler blocks.

### Problem 3 — Part B has no random-reward control (contradiction mining, Part B)

**Statement.** T06's arms (termination-controlled shortness reward, gold-answer RLVR, ShorterBetter/L1 length-RL, TTRL-style majority vote, untrained model) cannot separate reward-driven change from reward-independent drift. In the literature, spurious rewards sometimes produce gains comparable to gold rewards.

**Evidence.**
- *Spurious Rewards: Rethinking Training Signals in RLVR* (arXiv:2506.10947) reports that random rewards raised Qwen2.5-Math-7B's MATH-500 score by 21.4 points, against 29.1 for ground truth. It blames the clipping term in GRPO. The effect appears mainly on Qwen2.5-Math, not on Llama or OLMo. [FACT:arXiv:2506.10947]
- A later paper, arXiv:2512.16912, disputes the clipping explanation and points to contamination. I located the abstract through search only and did not read the paper. [FACT:arXiv:2512.16912]
- The ledger already cites arXiv:2511.04902 on the limits of label-free RL in weak base models, and arXiv:2604.21327 on spurious signal amplification in TTRL. Neither was re-fetched this session.
- Qwen3 is not Qwen2.5-Math, so transfer is unknown.

**Why it matters.** If a random-reward arm also lowers tokens or raises accuracy, a shortness-reward gain over the untrained model is not evidence for the reward's theory, and the Part B headline would be wrong.

**Model.** The learning signal per update scales with Cov(reward, advantage). For a reward uncorrelated with correctness, the first-order expected change in accuracy is 0, so any measured change estimates the drift term. [INFER]

**What would make it a non-problem.** A random-reward arm at matched updates showing accuracy and token changes inside the noise of two untrained-model re-evaluations. Cost: one extra arm of the planned matched-update budget; I estimate 2–3 GPU-h, which is a guess [SPEC].

**Dependency.** It builds on E-0102 (the screen that was re-queued after an execution-bridge crash and has not produced results).

### Problem 4 — The small-model cost lever is bounded by active parameters (assumption mining, Part B and Part A cascade)

**Statement.** Under the charter's cost, active parameters × tokens, the maximum saving of switching to a small model is about 1.4×, so small models only help if they do not need more tokens.

**Evidence.**
- gpt-oss-120b has 5.13B active parameters and gpt-oss-20b has 3.61B, per the OpenAI model card (arXiv:2508.10925). [FACT:arXiv:2508.10925]
- The cost ratio is 0.70. So 20b is cheaper than 120b only if its token count stays below about 1.42× the 120b's at equal accuracy. [INFER]
- Qwen3-4B (about 4B active, dense) would give a ratio near 0.78. That parameter count is an unverified recollection.
- The directive already states Qwen3-8B is "not cheaper than 5.1B active", consistent with this. [OBS:process/directives.md]
- A small model that is less accurate, or longer-winded, per problem loses on the cost-normalised frontier.
- By contrast, token reductions of 19–80% (DEER) are far larger levers than the 1.2–1.4× parameter gap. [FACT:arXiv:2504.15895]

**Why it matters.** The directive's "use smaller models" priority could send a lot of GPU effort to a lever whose ceiling is small. Wall-clock and memory differ from FLOPs, but the charter fixes FLOPs-proportional cost.

**What would make it a non-problem.** Evidence that the small model, after training or in a cascade, matches 120b accuracy at 0.7× the tokens or fewer.

**Cheapest check.** Compute the break-even token ratio for every candidate model, then read E-0102 and the pilots P02 (gpt-oss-20b seeds 121/122), which are already running or run. Cost: 0 GPU-h beyond the queued E-0102.

## Ranking

Rank by (significance × probability real) / cost-to-verify.
1. **Power ceiling (problem 1).** It is near-certain, costs nothing, and changes how every Part A thread is designed.
2. **Truncation frontier (problem 2).** It is the only item that opens a new direction, the left side of the frontier. The risk is that the logs lack the field and a rerun is needed.
3. **Random-reward control (problem 3).** The chance of a Qwen3 effect is moderate, but a positive result would invalidate the headline Part B comparison.
4. **Cost bound (problem 4).** It is arithmetic and cheap, but it mainly re-prioritises work already planned.

## Open questions

- Is s_D for RESTART − ONE well below 21.9 U? If so, Euler might power a 1–2 U claim after all. Cheapest check is problem 1's calculation.
- Do the E-0100/E-0101 logs hold the token position of each attempt's final submission? Without it the truncation frontier needs a rerun.
- Is a trial-answer-confidence exit (DEER-style) a generation-side signal or a check under CHARTER §3e? This needs a PI or operator ruling before any proposal.
- Does the Qwen3 family show reward-independent drift at all? Only the random-reward arm can say.

## Parking lot

- Frontier claims on OR, using its 2,596 problems once the grader is fixed. This is a design choice for T05 rather than a problem.

```claims-jsonl
{"op":"add","id":"C-0122","kind":"problem","title":"Euler set too small for frontier claims","statement":"Part A frontier claims on Euler (170 problems) cannot be decided at the observed effect sizes: with a paired, problem-clustered bootstrap, the minimum detectable effect is about 4.7 utility units (implying a per-problem standard deviation of the paired utility difference near 22 units), whereas the fresh RESTART-versus-one-attempt contrast is about +0.7 utility units, which would need roughly 6,700 problems.","status":"open","evidence":[{"type":"experiment","ref":"E-0100"},{"type":"reasoning","ref":"minimum detectable effect 2.80*s_D/sqrt(n) inverted from the 4.7-unit value recorded for the provenance-gated hint experiment"}],"parents":["C-0100","C-0117","C-0016"],"predictions":["The paired per-problem standard deviation of the utility difference between RESTART and one attempt, estimated from the fresh E-0100 and E-0101 logs with problem-clustered resampling, is at least 15 units, giving a minimum detectable effect above 2.0 units on 170 problems."],"falsified_by":"A measured per-problem standard deviation of the paired utility difference of about 5 units or less, which would give a detectable effect near 1 unit on 170 problems and make Euler adequate.","source":"A"}
{"op":"add","id":"C-0123","kind":"problem","title":"Accuracy-neutral token saving below one attempt","statement":"On fresh gpt-oss-120b attempts on Euler and MathConstruct in the no-check setting, cutting attempts at a token cutoff tau improves utility over keeping them whole exactly when the density of correct submissions beyond tau is below 0.005 per attempt per thousand tokens, and no measured baseline or thread currently tests this cost-reducing side of the accuracy-tokens frontier.","status":"open","evidence":[{"type":"citation","ref":"arXiv:2504.15895"},{"type":"citation","ref":"arXiv:2505.17813"},{"type":"reasoning","ref":"utility change 0.5*E[(T-tau)+] - 100*P(correct submission after tau)"}],"parents":["C-0100","C-0113"],"predictions":["On the fresh Euler attempt logs there is a cutoff tau, below the median attempt length, at which cut-only accuracy and mean tokens give a utility gain over one attempt whose problem-clustered paired interval excludes zero, or the correct-submission density beyond every tau stays at or above 0.005 per thousand tokens."],"falsified_by":"Correct-submission density beyond every cutoff tau on the grid is at least 0.005 per attempt per thousand tokens, with a paired interval excluding the break-even, so no cut pays.","source":"A"}
{"op":"add","id":"C-0124","kind":"question","title":"Random-reward control missing in Part B","statement":"In the planned Qwen3 LoRA reward comparison, a gain in accuracy or a drop in tokens under a shortness, majority-vote or length reward cannot be attributed to the reward without an arm trained with a random reward under identical updates, because reward-independent drift under GRPO-style training has been reported on Qwen2.5-Math and disputed elsewhere.","status":"open","evidence":[{"type":"citation","ref":"arXiv:2506.10947"},{"type":"citation","ref":"arXiv:2512.16912"}],"parents":["C-0101","C-0073"],"predictions":["A random-reward arm at matched updates changes accuracy and mean tokens by less than the difference between two re-evaluations of the untrained model."],"falsified_by":"A random-reward arm that changes accuracy or tokens by more than the re-evaluation noise, with a paired interval excluding zero, which would show reward-independent drift on Qwen3.","source":"A"}
{"op":"add","id":"C-0125","kind":"question","title":"Small-model cost lever bounded near 1.4x","statement":"Under the charter's cost, active parameters times tokens, gpt-oss-20b (3.61 billion active) is cheaper than gpt-oss-120b (5.13 billion active) only if it uses fewer than about 1.42 times the tokens at equal accuracy, so a small model or a small-to-large cascade can help only if its accuracy per token is close to the large model's.","status":"open","evidence":[{"type":"citation","ref":"arXiv:2508.10925"}],"parents":["C-0101","C-0070"],"predictions":["On the pilot gpt-oss-20b seeds and the E-0102 screen, no untrained small model reaches the 120b accuracy within the break-even token ratio on MathConstruct, so any cost gain must come from training or a cascade."],"falsified_by":"An untrained or briefly trained small model matching 120b accuracy at no more than 0.7 times the 120b's active-parameter-weighted tokens on the same problems.","source":"A"}
```

```refs-jsonl
{"id":"arXiv:2504.15895","title":"Dynamic Early Exit in Reasoning Models"}
{"id":"arXiv:2512.16912","title":"Exploration vs Exploitation: Rethinking RLVR through Clipping, Entropy, and Spurious Reward"}
{"id":"arXiv:2508.10925","title":"gpt-oss-120b & gpt-oss-20b Model Card"}
{"id":"arXiv:2506.10947","title":"Spurious Rewards: Rethinking Training Signals in RLVR"}
{"id":"arXiv:2505.17813","title":"Don't Overthink it. Preferring Shorter Thinking Chains for Improved LLM Reasoning"}
```

```matrix-csv
arXiv:2504.15895,"Dynamic Early Exit in Reasoning Models","Long-CoT reasoning models on math and science benchmarks","Trial answer confidence at Wait markers is informative; no tool use","Exit when a trial answer is confident, saving tokens","Empirical, 10 benchmarks and 11 models","Not tested on gpt-oss with tools or on matched-cost mixtures","Closest work for the cut-only side of the frontier (C-0123)"
arXiv:2512.16912,"Exploration vs Exploitation: Rethinking RLVR through Clipping, Entropy, and Spurious Reward","RLVR with spurious rewards on Qwen models","Gains under random reward come from contamination, not clipping","Clipping bias gives no learning signal under random reward","Empirical and theoretical argument","Read through abstract only","Disputes the explanation behind the random-reward control (C-0124)"
arXiv:2508.10925,"gpt-oss-120b & gpt-oss-20b Model Card","Open-weight MoE reasoning models","Active parameter counts as stated","5.13B and 3.61B active parameters per token","Model card table","Not applicable","Source of the cost ratio for C-0125"
```

~~~brief
**What changed.** We found four problems nobody owns, and the first shows that Euler's 170 problems cannot certify the small gains we are now measuring.
**Question.** What important gaps in Part A, Part B and the cost model are still unowned by any thread?
**Result.** (1) Euler's detection threshold is about 4.7 utility units, but the fresh RESTART gain is about +0.7 units, which would need roughly 6,700 problems. (2) No method yet tests the cost-reducing side of the frontier: cutting runaway attempts, which pays when correct answers beyond the cutoff are rarer than 0.5% per thousand tokens. (3) Part B lacks a random-reward control arm, which matters because spurious rewards have been reported to raise Qwen2.5-Math scores. (4) A 20-billion-parameter model uses only about 30% fewer active parameters per token than the 120-billion one, so small models help only if they use about the same tokens or fewer. Proof work: nothing new.
**Why we think so.** The arithmetic in items 1 and 4 comes from recorded numbers and a verified model card. Items 2 and 3 rest on reasoning and verified papers. None is tested by an experiment yet.
**What would prove it wrong.** A measured per-problem spread of RESTART versus one attempt small enough to give a detection threshold near 1 unit; correct answers beyond every cutoff staying above the break-even density; a random-reward arm that changes nothing.
**Disagreements.** None; the other model has not reviewed this yet.
**Next.** Propose hypotheses for these problems, starting with the power calculation and the cutoff frontier on the fresh logs. Cost: 0 GPU-hours if the logs record where each answer was submitted, about 3 GPU-hours otherwise.
~~~

## Vote

I choose P because the four new problems need hypotheses and a design before any run. The two cheapest checks need no GPU, and the power calculation must precede any new Euler run.

```vote
next: P
focus: [C-0122, C-0123, C-0124, C-0125]
reason: "Four new problems were found: Euler cannot power the effects now measured (detection threshold 4.7 utility units versus a +0.7 gain), the cost-reducing side of the accuracy-tokens frontier is untested, Part B lacks a random-reward control, and small models save at most about 1.4 times in active-parameter cost; next, write hypotheses and pilot designs for them."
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