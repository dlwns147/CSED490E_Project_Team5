# S1 diagnostic proposals for thread T06 (C-0101: can label-free RL make Qwen3 cheaper on MathConstruct?)

## Summary

I read the charter, the directives, the T06 ledger entries and the iteration-41 synthesis, and checked the project tree for any fresh Qwen3 MathConstruct data. Part B still has no measurement of its own. Every number the thread relies on comes from gpt-oss-120b stored rows (C-0054: the shorter attempt is right 0.661 of the time in discordant pairs) or from reasoning.

I propose three diagnostics, ranked by information per GPU-hour:

1. **P1, a fresh, fully logged rollout panel.** It tests the capability floor and splits the shortness signal into a termination part and a residual part.
2. **P3, a forced-answer prefix probe on P1's own traces.** It measures how much of each trace can be cut without losing accuracy.
3. **P2, a small matched-update transfer probe for C-0103.** It is gated on P1.

The most important result of the planning is negative. On the roughly 276 validated MathConstruct instances, a 1-point accuracy non-inferiority test for C-0103 cannot be powered. P2 can only detect gross transfer failures (about 3 points or more) [INFER].

## Prerequisites to freeze before any run

- **Which model.** C-0101 says Qwen3-8B. The newer operator decision (directives, 12-03, and `host/rloop/review/PARTB_PLAN.md`) makes **Qwen3-4B the RL target** and keeps Qwen3-8B only as a capability reference, because 8B costs no less per token than gpt-oss-120b's 5.1B active parameters [OBS:process/directives.md]. I design for Qwen3-4B as the primary model and Qwen3-8B as the reference. The ledger statement of C-0101 should be restated to match; I cannot edit it in this phase.
- **Tool access.** I recommend no tools: text-only thinking mode, with one final construction in a fixed answer block. Tools would add an execution path whose semantics differ from the eventual RL rollouts, and tool access is the unresolved item the iteration-41 synthesis flagged. Whichever way it is decided, freeze it in P1 and keep it fixed for P2 [INFER].
- **Population.** Use the statement- and checker-validated 276-instance MathConstruct set that E-0040 used, with a family split fixed before any rollout. I could not find the family count here; the cheapest check is to count families in the manifest, at 0 GPU-h. Rule 14 (audit the grader before attributing anything) favours the validated set over the raw 503 instances.
- **Existing Qwen3-8B runs.** Earlier Qwen3-8B MathConstruct RL server logs exist from the other session's GRL work (`results/server_vllm_mathq8base{gold,perm,noisy,check}mc_*.log`). They show vLLM generation throughput between 1.4k and 8.3k tokens/s per server [OBS:results/server_vllm_mathq8basecheckmc_eval.log]. I use that only to estimate cost. Their accuracies belong to the other session and are not reused.

---

## P1 (rank 1): fresh rollout panel for the capability floor and the termination/residual split

**1. Targets.** C-0101 (the thread's problem). The listed claims it discriminates: C-0077 (difficulty limits the correctness signal), C-0073 (termination explains the shortness signal; owned by T01, so we report to it), C-0071 (correctness-aligned reward transfer), and the mode-membership proxy from the iteration-41 synthesis. It also gives a cheap first look at C-0103 (efficiency learning fails on unseen families) through family heterogeneity.

**2. What is measured.** Qwen3-4B and Qwen3-8B each produce 8 rollouts per instance on the 276 instances, with a 16k-token cap. Every row logs prompt and output tokens, finish reason, truncation, the parsed answer, the offline checker verdict, and top-5 logprobs on the final segment.

| Metric | Definition |
|---|---|
| Capability | Accuracy; fraction of *mixed* problems (1–7 of 8 rollouts correct); mean p̂(1−p̂) |
| Termination split | Finish rate; accuracy among finished vs truncated rollouts; Cov(Y,S) = W_R + B_R, where W_R is the covariance within termination state and B_R the covariance between states; S = shortness rank within the problem |
| Residual alignment | r_fin = how often the shorter attempt is correct, among discordant pairs where **both** attempts finished (problem-weighted). r_all is the same rate over all pairs |
| Mode proxy | Cov(S, M), where M = membership in the modal normalised answer; r_fin within the modal class |
| Family heterogeneity | Random-effects variance τ² of r_fin across families |
| Accounting | U = 100·acc − 0.5·ktok, plus active-parameters × tokens |

**3. Predicted outcomes.**

| Hypothesis | Accuracy / mixed fraction | r_all vs r_fin | W_R | τ² across families |
|---|---|---|---|---|
| Capability floor (C-0077) | acc < 10% **or** < 15% of problems mixed | not estimable (too few pairs) | — | — |
| Termination explains shortness (C-0073) | adequate | r_all > 0.5, r_fin ≈ 0.5 | ≈ 0; B_R carries the signal | any |
| Residual alignment (C-0071) | adequate | r_fin > 0.5 by at least the MDE | > 0 | small |
| Shortness tracks modal membership | adequate | r_fin > 0.5 overall but ≈ 0.5 within the modal class; Cov(S,M) > 0 | > 0 only through M | any |
| Family-specific signal (C-0103 precursor) | adequate | r_fin varies in sign across families | mixed | τ² > 0, resolved |
| Grading artifact (C-0075) | apparent signal disappears after the grader audit | — | — | — |

Each hypothesis predicts a different cell pattern, so the panel discriminates [INFER].

**Power (rule 11).** The primary endpoint is r_fin − 0.5, with a paired bootstrap clustered by problem. Suppose about 35% of the 276 instances are mixed and roughly 100 of them have at least one discordant pair in which both attempts finished. With a per-problem s_D of about 0.35, MDE ≈ 2.80·0.35/√100 ≈ 0.10, so the panel detects r_fin ≥ 0.60 [INFER]. The gpt-oss value (r_all = 0.661) is an upper plausible bound, and a termination-adjusted residual near 0.55 would be **imprecise, not falsified**.

This is a population limit, not a design choice. More rollouts per problem reduce s_D only modestly, and more problems are not available. The prereg must therefore fix 0.60 as the smallest effect P1 claims to detect. The real s_D is recomputed after the dry run.

**4. Smallest setup.** First a 10-row dry run on Qwen3-4B, which measures throughput, parse rate and token reconciliation. Then 276 × 8 rollouts for each model. There is no training.

**5. Known-answer checks.**
- The checker accepts the benchmark's reference constructions (target ≥ 99%) and rejects seeded mutations.
- Claude labels 40 outputs: 15 accepted, 15 rejected and 10 unparsed. This catches false acceptances too.
- A synthetic panel with planted r_fin = 0.60 and planted B_R must be recovered within its interval.
- On the 10 dry-run rows, vLLM's usage counts must equal a tokenizer recount.

**6. Cost.** About 276 × 8 × 8k ≈ 18M output tokens per model. At about 4k tokens/s per GPU with a 2× tail factor, that is about 2.5 GPU-h for 8B and less for 4B. **Total about 4–5 GPU-h**, within the 16 GPU-h per-experiment cap [INFER].

**7. Ledger and next stage.**
- **Floor:** record an observation supporting C-0077 for Qwen3-4B, and treat the PARTB_PLAN kill rule (valid answers near zero) as met for that model. The thread moves to S2 to choose the model or add teacher SFT.
- **Termination only:** report to T01 as evidence for C-0073. The shortness reward reduces to the finish-before-cap reward, and the finish-only arm becomes the label-free reward to beat.
- **Residual ≥ 0.60:** a new observation claim. Move to P2 and S3.
- **Large τ²:** raise the prior on C-0103 and require a family-clustered analysis in P2.

---

## P3 (rank 2): forced-answer prefix probe — how much of each trace can be cut?

**1. Targets.** The *accuracy-neutral compression* mechanism (iteration-41 synthesis, divergent B; no ledger id yet). It also checks how plausible C-0101's "fewer tokens at stable accuracy" goal is.

**2. What is measured.** For each P1 rollout, cut the thinking trace at fractions f ∈ {0.25, 0.5, 0.75} of its length, and at the cap for truncated rollouts. Then force finalization: close the thinking block, add a fixed "final answer:" prefix, decode greedily for at most 256 tokens, and grade offline. From this we get:
- the curve A(f) of accuracy against prefix fraction;
- for each eventually correct rollout, the earliest prefix at which the forced answer is already correct (the first-correct fraction);
- the "overthinking flip" rate: rollouts that end wrong but had a correct forced answer at an earlier prefix.

All forced-answer tokens are charged.

This is an offline diagnostic, not an answer-time check: no candidate is judged. Using forced-answer probes to study early exit is something I recall from the early-exit literature, but that recollection is **unverified** and I cite nothing.

**3. Predicted outcomes.**

| Hypothesis | A(0.75) − A(1) | Median first-correct fraction (correct rollouts) | Flip rate |
|---|---|---|---|
| Neutral compression (redundant tail) | ≈ 0, within the MDE | ≤ 0.6, i.e. ≥ 15% of tokens removable | low |
| Late computation (the answer is built at the end) | < 0 by more than the MDE | ≈ 1 | ≈ 0 |
| Overthinking harm (shortness aligned with correctness) | ≥ 0 | ≤ 0.6 | clearly > 0 |
| Termination composition | Recovery concentrated in truncated rollouts forced at the cap | — | — |

**Power.** The paired per-problem difference A(f) − A(1) over 276 problems, with s_D ≈ 0.15, gives MDE ≈ 2.80·0.15/√276 ≈ 2.5 accuracy points [INFER]. The PARTB_PLAN target is 15% fewer tokens at a loss of at most 1 point. The probe can therefore resolve *where* the trace can be cut, but it cannot certify a 1-point non-inferiority.

**4. Smallest setup.** Use the P1 traces. The probe is mostly prefill and can use prefix caching. Qwen3-4B only.

**5. Known-answer check.** At f = 1, the forced answer must reproduce the rollout's own parsed answer in at least 95% of finished rollouts. On a toy arithmetic set where the answer is written at a known position, the probe must recover that position.

**6. Cost.** About 276 × 8 × 4 probes, each with ≤ 256 decoded tokens plus cached prefill: **about 1 GPU-h**.

**7. Ledger and next stage.** Neutral compression adds an observation claim and makes "compress without changing the answer process" a concrete S3 target (it is generation-side and needs no check). Late computation lowers the prior that any label-free length reward can keep accuracy, and the thread moves to S2. A high flip rate supports C-0071 independently of P1.

---

## P2 (rank 3): small matched-update transfer probe for C-0103 (gated on P1)

**1. Targets.** C-0103 (efficiency learning fails across unseen families) and the optimizer-driven movement alternative.

**2. What is measured.**
- **Training.** Qwen3-4B with LoRA and GRPO on training families only, in two arms: (a) the termination-controlled shortness reward; (b) the same reward shuffled within groups, as the optimizer-bias control. Checkpoints at two step counts, η₁ and η₂ = 3η₁.
- **Evaluation.** Base model and checkpoints on held-out instances from the training families and on all unseen-family instances, with 16 samples each. Measured: ΔA and ΔK (change in accuracy and in thousands of tokens) for each population, and the gap ΔA_train − ΔA_new.
- **First-order check.** The η₂/η₁ ratio of ΔK should be about 3 if the first-order model holds.

**3. Predicted outcomes.**

| Hypothesis | ΔA_train | ΔA_new | ΔK (both) | Shuffled arm |
|---|---|---|---|---|
| C-0103 family-specific learning | > 0 | < 0 | < 0 | ΔK ≈ 0 |
| Transferable alignment (C-0071) | > 0 | > 0 | < 0 | ΔK ≈ 0 |
| Neutral compression | ≈ 0 (within margin) | ≈ 0 | < 0 | ΔK ≈ 0 |
| Optimizer-driven movement | any | any | < 0 | **ΔK < 0 as well** |

**Power (the key finding).** The per-instance paired difference has variance ≈ p(1−p)·(1/16 + 1/16) + τ²_Δ. With mean p(1−p) ≈ 0.12, that gives s_D ≳ 0.12 [INFER]. With about 138 unseen-family instances, MDE ≈ 2.80·0.12/√138 ≈ **2.9 accuracy points**, and more once family clustering is included.

A 1-point non-inferiority margin would need about (2.80·0.12/0.01)² ≈ 1,100 independent instances, roughly four times the validated population [INFER]. So P2 can resolve only **gross** negative transfer (≥ 3 points). The +0.27-point first-order effect from the iteration-41 synthesis is far below detection.

By rule 11, P2 runs **only if** the s_D re-estimated from P1 gives an MDE ≤ 3 points **and** P1 passes the capability floor. Otherwise the C-0103 test is redesigned. The likely redesign is a second problem population as the unseen side, which is a scope decision for S2.

**4. Smallest setup.** Two arms, two checkpoints, one seed each. The seed is labelled a pilot and not a replication. Gold-answer RLVR is left out here because it is a baseline for the later method stage, not a discriminator.

**5. Known-answer check.** A planted-reward run whose reward is a constant minus output length must reduce ΔK in both populations. The shuffled arm's realized reward–outcome covariance must average about 0 across permutations.

**6. Cost.** Training about 2 × 4 GPU-h, evaluation about 4 policies × 276 × 16 × 7k ≈ 124M tokens ≈ 8 GPU-h: **about 14–16 GPU-h**, at the per-experiment cap. The estimate is refreshed from P1's measured throughput.

**7. Ledger and next stage.** A resolved ΔA_new < 0 with ΔA_train > 0 supports C-0103. A resolved ΔA_new ≥ 0 with ΔK_new < 0 contradicts its negative-transfer version. An interval crossing 0 leaves C-0103 imprecise; it is not falsified. If the shuffled arm reproduces ΔK, the claimed reward effect is attributed to the optimizer, and Dr.GRPO-style aggregation becomes a required control in S3.

---

## Why the top proposal beats the others

- **P1 is required by everything else.** It decides whether Qwen3-4B has a usable correctness signal at all (C-0077). It gives the real s_D that sets P2's power and whether P2 may run. It produces the traces P3 probes. It separates termination from residual alignment, the central open question since iteration 41.
- **P1 is cheap for what it settles.** At about 4–5 GPU-h it moves four ledger hypotheses.
- **P3 has the best ratio but cannot come first.** At about 1 GPU-h it is the highest information per GPU-hour, but it has no input until P1 exists.
- **P2 is the most expensive and the weakest.** It costs about 15 GPU-h and, as designed, can only detect transfer failures of 3 points or more.

Its most useful outcome is already visible from the arithmetic: MathConstruct alone cannot confirm C-0101's "stable accuracy" at a 1-point margin. That should be stated before anyone trains.

## Parking lot

- Using a second computation family (OR or Euler) as the unseen-transfer population, to get C-0103 the population it needs. This is a scope question for S2.