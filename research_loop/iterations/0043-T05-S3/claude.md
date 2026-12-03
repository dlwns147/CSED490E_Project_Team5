# S3 — Competing hypotheses for C-0100 (thread T05, Part A frontier, standard no-check setting)

## Summary
The target is C-0100. It asks whether RESTART, or a successor of it, sits above the accuracy–tokens frontier of measured baselines and their matched-cost mixtures on Euler and MathConstruct with gpt-oss-120b. RESTART caps each attempt at 38,000 tokens, stops at the first attempt that submits an answer, and allows at most 2 attempts.

The only confirmed fact is from E-0100 (the RESTART confirmation on fresh Euler seeds 21–26, 170 problems × 6 rotations). RESTART gains +2.65 accuracy points [+1.57, +3.82] over one attempt (ONE) for +3.75k tokens. The whole gain comes from replacing first attempts that never submitted an answer.

I propose six mechanistically distinct hypotheses for where that gain comes from. Each one implies a different answer to C-0100 and to whether the planned successors (a lower cap or a third attempt, a hint on the restart, early stopping of attempt 2) can move the frontier.

Using only recorded counts, two derivations already constrain the picture:
- Non-termination is strongly problem-level. The intra-class correlation (ICC) is about 0.44.
- The answers that restarts rescue are about 2.5× less likely to be right than ordinary finished answers.

Both point to a "difficulty-marker" mechanism (H2) rather than a "random runaway" one (H1). That is reasoning on recorded numbers, not a test.

The cheapest discriminating step needs 0 GPU-hours: a problem-stratified analysis of when attempts submit, plus a replay over cap and attempt count (M3). My confidence in the ranking is moderate.

## Facts this analysis rests on
- **The E-0100 counts.** Of 1,020 rotations, 242 first attempts did not submit within 38k tokens (23.7%). In 104 of those the restart submitted (43% of the 242). In 138 neither attempt submitted. [OBS:docs/prereg/PREREG_DIFF.md, E-0100]
- **The arms on the same rows.**

  | Arm | Accuracy | Mean tokens |
  |---|---|---|
  | ONE | 50.7% | 10.53k |
  | RESTART | 53.3% | 14.28k |
  | ASC-2 (stop at agreement) | 54.1% | 27.09k |
  | ALWAYS-SHORTER | 51.9% | 21.06k |

  [OBS:host/rloop/experiments/E-0100/results/jobs/score_20261202192942.log]
- **The two arms are read differently.** In the replay script, ONE credits an attempt's final answer whatever its finish status, and with no token cap. RESTART credits attempt 1 only if it submitted within 38k. The RESTART gain is therefore net of any correct answers ONE recovers from unfinished attempts. [OBS:poc/restart_confirm.py]
- **How PHP handles a first attempt with no answer.** PHP is Progressive-Hint Prompting (arXiv:2304.09797). On Euler it always runs at least one hinted round and at most two, without a 38k cap. If the base attempt has no answer, the hint text reads "The answer is near to unknown". If no hinted round submits, it falls back to the base answer. So PHP already contains an uncapped restart for unfinished bases. [OBS:poc/php_eul.py lines 35–46]
- **The pilot's choice of cap and attempt count.** In P01 (the stored-row pilot), cross-fitting chose (t = 38,000, m = 2) on Euler in every fold. On MathConstruct the grid reached down to 12,099 tokens, and m = 3 was chosen there. [OBS:host/rloop/pilots/P01/README.md]

### Derived quantities (all [INFER] from the counts above)
- **Within-problem persistence of non-termination.**
  - P(attempt 2 unfinished | attempt 1 unfinished) = 138/242 = 0.57, against a marginal rate of 0.237.
  - With ρ_i the per-problem non-submission probability: E[ρ] = 0.237, E[ρ²] = 0.135, and ICC = (0.135 − 0.056)/0.181 ≈ 0.44.
  - A Beta fit gives roughly Beta(0.31, 0.98).
- **Quality of rescued answers.**
  - +2.65 points × 1,020 rotations ≈ 27 net rescues.
  - So the 104 restart answers are right at a rate of at least 27/104 ≈ 0.26.
  - Finished attempts overall are right at a rate of about 0.507/0.763 ≈ 0.66, or slightly less if ONE's lenient reader adds credit.
- **Where the tokens go.** If the 138 never-finished restarts ran to the cap, they alone cost up to 138 × 38k / 1,020 ≈ 5.1k tokens per rotation. That is more than the whole net +3.75k. Spending on problems that never finish is plausibly RESTART's largest cost item. This is conditional on cap hits, which are not tabulated.
- **Matched-cost mixtures.**
  - A ONE/ASC-2 mixture at 14.28k gives 51.5% (λ = 0.226). RESTART is about 1.8 points above it (descriptive, no interval).
  - The ONE→PHP chord on stored seed 5 (51.8% at 9.99k → 59.4% at 23.54k) has a slope of 0.56 points per thousand tokens. RESTART's slope is 2.65/3.75 = 0.71.
  - At RESTART's cost, the PHP chord predicts +2.10 points, against RESTART's +2.65. The 0.55-point gap mixes populations (stored seed 5 vs fresh seeds 21–26), and it is far below the minimum detectable effect below.
- **Minimum detectable effect (MDE).**
  - RESTART − ONE: standard error ≈ 2.25/3.92 = 0.57, so MDE ≈ 2.80 × 0.57 ≈ 1.6 accuracy points at n = 170 problem clusters.
  - Contrasts with single-rotation PHP have shown much wider intervals: E-0045's CHK − PHP interval was 12.9 points wide, implying an MDE near 9 points.
  - **Any frontier claim against PHP therefore needs PHP measured on the same fresh rotations.**

## Hypotheses

Notation: per problem i and cap t, ρ_i is the probability that an attempt does not submit within t, q_i is P(correct | submitted), and τ_i = E[min(T, t)], where T is the attempt's length in tokens. Under attempts that are independent given the problem:
- RESTART gain = E[ρ_i(1 − ρ_i) q_i]
- RESTART cost = E[τ_i (1 + ρ_i)]

### H1 — Attempt-level runaway with a falling submission hazard (renewal mechanism)
1. **Mechanism.** Some attempts on any problem enter a runaway mode (looping tool calls, endless re-verification). Once an attempt has run long, its chance of submitting soon is lower than a fresh attempt's. RESTART is then a renewal policy in the sense of Luby, Sinclair and Zuckerman (doi:10.1016/0020-0190(93)90029-9): for a known run-length distribution F, a fixed cap t* minimising E[min(T, t)] / F(t) is optimal. [FACT:doi:10.1016/0020-0190(93)90029-9]
2. **Unique prediction.** Within each problem (stratified, not pooled), the hazard of submitting falls with elapsed tokens past a knee. A cap t* well below 38k with m = 3 therefore reaches at least RESTART's accuracy for at least 2k fewer tokens per rotation.
3. **Falsified by.** A problem-stratified hazard that is flat or rising after the ramp-up, or a replay where every (t < 38k, m = 3) cell is at or below RESTART at matched tokens.
4. **Evidence.**
   - Against: the ICC of about 0.44 says much of the non-termination is problem-level. [INFER]
   - Against: P01's cross-fit chose t = 38,000 on Euler although lower caps were available on the grid (the grid reached 12,099 tokens on MathConstruct; the Euler grid itself is not quoted in the record). [OBS:host/rloop/pilots/P01/README.md]
   - Neutral: a falling pooled hazard alone would not support H1, because problem heterogeneity produces one too (see H2).
5. **Prior plausibility:** low to medium. Persistence and the pilot's cap choice both lean against it.
6. **If true:** a theory-derived restart schedule (a Luby-optimal cap per family) opens up.

### H2 — Non-termination is a problem-level difficulty marker
1. **Mechanism.** ρ_i is mostly a property of the problem: some problems need more computation than fits in the cap. Within a problem the hazard is roughly constant, and the pooled falling hazard is an artefact of mixing problems. A restart is then a difficulty-targeted second attempt that only pays on problems with mid-range ρ_i, where q_i is low (about 0.26).
2. **Unique prediction.** Under the fitted Beta(0.31, 0.98) with q ≈ 0.26:
   - A third attempt at 38k adds E[ρ²(1 − ρ)] · q ≈ 0.040 × 0.26 ≈ **+1.0 accuracy point** for about 3–5k tokens.
   - That is about 0.2–0.35 points per thousand tokens, below both the ONE→RESTART slope (0.71) and the ONE→PHP chord (0.56). So (38k, m = 3) falls below the frontier.
   - Lowering the cap loses accuracy roughly in proportion to the correct submissions that occur between t and 38k.
3. **Falsified by.** A flat problem-stratified hazard together with a third attempt that delivers at least 0.6 points per thousand tokens, or rescued answers whose accuracy matches that of the same problems' ordinary finished attempts by less than the plug-in formula E[ρ(1 − ρ)q] predicts.
4. **Evidence.**
   - For: ICC ≈ 0.44, and rescued answers are right at about 0.26 against about 0.66 for finished attempts. [INFER]
   - For: P01 chose m = 2 on Euler. [OBS:host/rloop/pilots/P01/README.md]
   - For: C-0012 (the zero-inflated versus plain beta-binomial difficulty fit) supports U-shaped difficulty, although a zero atom is not identifiable. [OBS:knowledge/INDEX.md C-0012]
5. **Prior plausibility:** medium to high. It fits every recorded count without extra assumptions.
6. **If true:** the frontier question becomes one of pre-payment difficulty gating, in the spirit of C-0046 (the inverted-U value of buying attempt 2), applied to termination rather than to answer choice.

### H3 — Commitment failure: the answer is found but never submitted
1. **Mechanism.** Many unfinished attempts have already computed the right value in a tool output or in their reasoning, but keep verifying and never commit. A restart recovers some of these by re-deriving the answer from scratch at full cost.
2. **Model and unique prediction.**
   - Let κ be the fraction of unfinished attempts whose trace already holds the answer, and a the fidelity of a short forced-final-answer continuation (about 1k generated tokens) at recovering it.
   - The restart's per-unfinished rescue rate is about 27/242 ≈ 0.11.
   - H3 predicts κ·a ≥ 0.11: a forced commit on the 242 unfinished first attempts yields at least 27 right answers for less than 1/5 of the restart's +3.75k tokens.
   - On the stored rows it also predicts that the gold value appears among printed tool outputs in at least 15% of unfinished attempts. This is a lower bound, because stored outputs keep only 300 characters (C-0050, the censored-provenance hypothesis).
3. **Falsified by.** Gold present in fewer than 5% of unfinished traces even after removing the censoring, or a forced commit that recovers fewer than 10 of 242.
4. **Evidence.**
   - For: PHP's Euler gain works through fallback copying and adoption, and even a wrong hint helps by supplying any number at all, which looks like a commitment anchor (E-0013/E-0014 in CHARTER §6). [OBS:CHARTER.md §6]
   - Against: giving timed-out Euler sessions 30 more minutes in clean-state replays produced 0 hits in 84 (G-0002). That speaks against "nearly done", although it is a different intervention. [OBS:knowledge/graveyard.jsonl G-0002]
5. **Prior plausibility:** low to medium.
6. **If true:** a generation-side forced-commit stopping rule opens up, with no check involved.

### H4 — The hint aids termination, so PHP and RESTART harvest overlapping rotations
1. **Mechanism.** Hint text in the prompt, even "near to unknown" or a number taken from a partial final answer, raises the chance that the new attempt submits. If so, part of PHP's Euler advantage is the restart mechanism plus a termination aid, and a hinted restart differs from a fresh one through termination, not through better computation. This overlaps the main thread's C-0085 (hinted versus fresh second attempts on Euler); I would read the main thread's result rather than redo it.
2. **Unique prediction.**
   - Take problems whose seed-5 base did not submit within 38k.
   - H4 predicts PHP's first hinted round submits within 38k at a rate at least 0.15 higher (absolute) than the fresh seed-6 attempt on the same problems, which is about 0.43 in E-0100.
   - PHP's gain on these bases also exceeds what a 2-round uncapped fresh restart achieves under the H2 plug-in.
3. **Falsified by.** Equal submission rates (difference below 0.05) between hinted and fresh restarts on unfinished bases.
4. **Evidence.**
   - For: the PHP code paths above. [OBS:poc/php_eul.py]
   - For: "any number helps" (E-0014). [OBS:CHARTER.md §6]
   - Against: none measured.
   - Power is the weak point: about 40 unfinished bases on one seed gives an MDE near 0.25–0.3 in proportion. [INFER]
5. **Prior plausibility:** medium.
6. **If true:** a hinted restart is a real successor. If false, PHP's surplus sits on finished-but-wrong bases, which suggests composing RESTART on unfinished attempts with PHP on finished ones.

### H5 (boring) — Replay, accounting or infrastructure artefact
1. **Mechanism.** Part of the "non-submission" is infrastructure failure: sandbox or executor errors, server errors, wall-clock timeouts. These depend on load and lane, not on the model, and a restart rescues them at the problem's finish rate. Separately, the offline replay's cost model (generated tokens, capped after the fact) may differ from an online kill at 38k. Selection or variance in choosing (t, m) is a third component, already largely excluded by the fresh confirmation.
2. **Unique prediction.**
   - At least 25% of the 242 unfinished first attempts carry non-length finish codes with fewer than 20k tokens.
   - These cluster by generation lane or time more than by problem.
   - An online RESTART run (a real kill and restart) gives a gain more than 1 point lower than the replay, or more than 15% different in tokens.
3. **Falsified by.** Non-submissions that are mostly cap hits or model-side no-submit outcomes spread across problems, and an online run that reproduces the replay within ±1 point and ±10% in tokens.
4. **Evidence.**
   - Against: stored older seeds in P01 gave +2.55 and fresh seeds in E-0100 gave +2.65. Similar gains across separate runs argue against load-specific failure. [OBS:host/rloop/pilots/P01/README.md; OBS:docs/prereg/PREREG_DIFF.md E-0100]
   - Neutral: the lenient reader for ONE biases the comparison against RESTART, not for it. [OBS:poc/restart_confirm.py]
   - Unknown: the finish-code breakdown has never been tabulated.
5. **Prior plausibility:** low to medium.
6. **If true:** a restart is an infrastructure-robustness step and not a method contribution. The frontier comparison must then exclude infrastructure failures from all arms.

### H6 — RESTART uses termination information only; selection information decides the frontier by family
1. **Mechanism.** RESTART exploits only whether an attempt submitted. Parallel first-to-finish selection, short-m@k (arXiv:2505.17813), and online confidence stopping, DeepConf (arXiv:2508.15260), exploit termination too, and in addition exploit length or confidence among finished attempts. Which method sits on the frontier therefore depends on two family properties: the within-problem correlation of runaway attempts, and whether "shorter is right" among finished attempts. [FACT:arXiv:2505.17813] [FACT:arXiv:2508.15260]
2. **Unique prediction** (a family-specific sign flip).
   - **Euler.** Shorter-is-right is near chance there (C-0054). Short-1@2 (two attempts in parallel, keep the first to finish) matches RESTART's accuracy within ±1 point but costs at least about 16k tokens per rotation, against RESTART's 14.28k. The 13.5% of rotations where both attempts run away cost up to 2 × 38k on their own, so RESTART dominates on Euler.
   - **MathConstruct.** Shorter-is-right is 0.661 there. Short-1@2 reaches ALWAYS-SHORTER's accuracy (82.3%) at 2·E[min(T1, T2)] tokens and sits at least +0.5 points above RESTART (82.0% at 6.29k) at matched tokens.
3. **Falsified by.** RESTART at or above short-m@k on MathConstruct at matched tokens, or short-1@2 more than 1 point above RESTART on Euler.
4. **Evidence.**
   - For: C-0054 (shorter-is-right 0.661 on MathConstruct; imprecise on Euler). [OBS:knowledge/INDEX.md C-0054]
   - For: GATE-SHORT is useful only on MathConstruct (E-0047). [OBS:docs/prereg/PREREG_DIFF.md E-0047]
   - Against: P01 RESTART on MathConstruct (82.0% at 6.29k) already beats GATE-NC (82.1% at 7.05k) on tokens at equal accuracy. [OBS:host/rloop/pilots/P01/README.md]
5. **Prior plausibility:** medium.
6. **If true:** the method space becomes a combined termination-plus-selection stopping rule per family.

**A note outside the hypotheses.** The successor "stop attempt 2 once it can no longer be the shorter one" needs no hypothesis. Its selections are identical to ALWAYS-SHORTER's, and it costs E[T1 + min(T1, T2)], so it dominates ALWAYS-SHORTER by construction. Its exact frontier point comes from an exact stored-row replay at 0 GPU-hours. [INFER]

## Discrimination table

The candidate measurements:
- **M1** — Decompose stored seed-5 PHP rows by whether the base submitted within 38k, against the fresh seed-6 attempt (0 GPU; overlaps C-0085 in the main thread).
- **M2** — Anatomy of the 242 unfinished first attempts in E-0100: finish codes, tokens, lane/time clustering, non-empty final answers (0 GPU).
- **M3** — Problem-stratified submission hazard (Kaplan–Meier within problem, or a frailty model) plus a replay grid over t ∈ {16, 20, 24, 28, 32, 38}k × m ∈ {2, 3} on seeds 21–26 (0 GPU).
- **M4** — Scan unfinished traces for the gold value; then a forced-commit continuation on those traces (0 GPU for the scan; about 1 GPU-hour for the continuation if the transcripts can be rebuilt).
- **M5** — Replay short-1@2, short-m@k and the sequential early-stop variant on Euler seeds 21–26 and on stored MathConstruct rows (0 GPU).
- **M6** — Online RESTART with a real kill at 38k on fresh seeds (about 3–4 GPU-hours).

| Hypothesis | M1 | M2 | M3 | M4 | M5 | M6 |
|---|---|---|---|---|---|---|
| H1 random runaway | uninformative | mostly cap hits, spread over problems | **stratified hazard falls; (t < 38k, m = 3) ≥ RESTART for ≥ 2k fewer tokens** | low gold presence | Euler: RESTART dominates | matches replay |
| H2 difficulty marker | hinted restart submits ≈ fresh | cap hits concentrated on few problems | **flat stratified hazard; m = 3 adds ≈ +1.0 pt for 3–5k (≤ 0.35 pt per ktok)** | low gold presence | Euler: RESTART dominates | matches replay |
| H3 commitment failure | PHP rescue higher when the base has a partial final answer | many no-submit endings with a non-empty final answer | uninformative | **gold in ≥ 15% of traces; forced commit rescues ≥ 27/242** | uninformative | matches replay |
| H4 hint aids termination | **hinted submission rate ≥ fresh + 0.15** | uninformative | uninformative | weakly consistent | uninformative | uninformative |
| H5 infrastructure / replay | uninformative | **≥ 25% non-length codes, clustered by lane/time** | non-monotone hazard spikes | uninformative | uninformative | **gain more than 1 pt below the replay** |
| H6 selection information | uninformative | uninformative | uninformative | uninformative | **Euler: RESTART dominates; MathConstruct: short-1@2 ≥ RESTART + 0.5 pt** | uninformative |
| GPU-hours | 0 | 0 | 0 | 0 to ~1 | 0 | ~3–4 |

## The single most discriminative measurement per GPU-hour: M3
M3 is the problem-stratified submission-hazard analysis plus the (t, m) replay grid on fresh Euler seeds 21–26. Its finish-code tabulation (M2) comes out of the same pass over the rows.

Why M3:
- It costs 0 GPU-hours on fully logged fresh rows.
- It separates the two most plausible mechanisms, H1 and H2, which make opposite predictions about the hazard shape and about the value of a third attempt.
- It tests a quantitative prediction from recorded counts alone (+1.0 point at no better than 0.35 points per thousand tokens for m = 3).
- It locates the frontier point for the cheapest successor family directly.

Its power for differences against RESTART should be better than the 1.6-point MDE of RESTART − ONE, because the two arms differ only on about 24% of rotations. This is not computed yet: the paired bootstrap should be run before any decision.

Runner-up: M1 is equally cheap, but it overlaps C-0085 in the main thread, and with about 40 eligible bases it detects only large effects. The result that would change other threads' picture is H4. If hinted restarts submit more often, the main thread's C-0085 and C-0088 (whether execution conditions explain the hinted Euler contrast) gain a termination channel.

## Parking lot (out of scope here)
- Infrastructure-robust retry as an engineering default. It applies only if H5 holds.

## References verified this session
- doi:10.1016/0020-0190(93)90029-9 — Luby, Sinclair, Zuckerman, "Optimal speedup of Las Vegas algorithms", Information Processing Letters 47(4), 1993.
- arXiv:2401.10480 — "Escape Sky-high Cost: Early-stopping Self-Consistency for Multi-step Reasoning" (the ESC baseline named in C-0100).
- Already in refs.jsonl: arXiv:2505.17813 (short-m@k), arXiv:2508.15260 (DeepConf), arXiv:2304.09797 (PHP).

One process note: an attempt to tabulate finish codes and hazards directly from the fresh rows needed approval and was not run. Every number above comes from recorded results, code reading, or arithmetic on recorded counts.

Sources:
- [Optimal speedup of Las Vegas algorithms (UT Austin PDF)](https://cs.utexas.edu/~diz/Sub%20Websites/Research/optimal_speedup_of_las_vegas_algorithms.pdf)
- [Crossref record](https://api.crossref.org/works/10.1007%2F3-540-57785-8_163)
- [ESC, arXiv:2401.10480](https://arxiv.org/pdf/2401.10480)
- [ESC, ICLR 2024 proceedings](https://proceedings.iclr.cc/paper_files/paper/2024/hash/3fe2a777282299ecb4f9e7ebb531f0ab-Abstract-Conference.html)