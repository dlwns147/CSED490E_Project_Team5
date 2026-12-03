# Phase C synthesis: S2 problem discovery, iteration 32 (main thread, Part A)

## Summary
Both candidates and both blind reviews were merged. This version fixes every issue the faithfulness checker raised on the previous synthesis. Both candidates agree on three points. E-0049 (the stored-row Euler second-attempt diagnostic) answered none of its registered questions: its endpoints were withdrawn as infeasible. Its `report.json` still says `pass: true`. Complete cost accounting and validated grading are prerequisites for any comparison. Candidate A adds a concrete Euler anomaly, Progressive-Hint Prompting (PHP) versus fresh resampling. One reviewer judged A's framing of it as a "contradiction" fatally overstated, so it is kept only as an exploratory question. Candidate B adds formal diagnostics: information timing, failure recoverability, an exact correction identity, and a lineage-collision model. Confidence that any of these problems is real is moderate at best. Nothing here is supported by an audited experiment.

## 1. Convergent (both candidates; agreement is not evidence)

- **E-0049 is descriptive only.** The executor withdrew E-0049's failure-partition and fully charged endpoints because failure semantics and retry costs could not be recovered. Stored outputs were cut to 300 characters, and retry calls were never logged [OBS:experiment/exec_stdout.md]. Its `report.json` still contains `"pass": true`, which contradicts that withdrawal [OBS:experiment/results/report.json]. Both candidates flag this; A asks the executor to relabel the file as infeasible / descriptive-only.
- **C-0047 vs C-0048 are both still open.** The two competing explanations of the gap between priced hindsight headroom (E-0035: 2.9–14.3 utility units, U = 100·acc − 0.5·ktok) and the absence of any measured gain over a single attempt both remain hypothesized [OBS:knowledge/claims.jsonl]:
  - C-0047 (late-arriving acquisition information): the useful information appears only after a second attempt is bought.
  - C-0048 (grading and accounting distortion): hindsight selection picks misgraded or undercharged attempts.
- **Accounting and grading validity comes first.** Comparisons are uninterpretable until every token is charged and disagreement labels are audited [INFER].
- **Shared fresh generation.** A fresh, fully logged collection, with finish reasons, all tool outputs, retries and per-token logprobs, could serve several diagnostics at once. Both candidates estimate it at roughly 3–8 GPU-h [SPEC]. Neither gives a throughput basis for that estimate.
- **Thread boundaries.** Label-free RL implications (TTRL, arXiv:2504.16084, reports gains beyond initial majority-vote accuracy [FACT:arXiv:2504.16084]) belong to T01, the Part B RL thread. Neither candidate proposes Part B work here.

## 2. Divergent (one candidate, survived review)

### A1 (A). Does a hint-conditioned second attempt behave differently from a fresh one on Euler?
**Descriptive numbers.** These are recorded labels on 170 Euler problems from E-0049. They are unaudited and descriptive only [OBS:experiment/results/report.json].

| Arm | Accuracy | Mean tokens | U | Provenance |
|---|---|---|---|---|
| ONE (single attempt) | 51.8% | 10.0k | 46.8 | seed 5 |
| PHP (second attempt conditioned on the first answer) | 59.4% | 23.5k | 47.6 | seed 5 |
| ONE | 51.5% | 10.5k | ≈46.3 | mean of 6 rotations |
| ASC-2 (two attempts plus a selector) | 54.8% | 27.2k | ≈41.2 | six rotations |

PHP and its ONE comparator come from seed 5. ASC-2 is reported over six rotations. The arms therefore do not share provenance, and this is not a matched causal contrast. A matched comparison is required before any hint-conditioning effect is interpreted.

PHP's advantage over ONE is +7.6 accuracy points but only about +0.8 U. That figure is an unaudited comparison of recorded costs. It is consistent with G-0007 (graveyard: provenance-gated PHP, about +1 U per seed against a minimum detectable effect (MDE) of about 4.7 U at n = 170, closed as imprecise rather than falsified).

**Question (reframed after review).** The question is whether the hint changes how the second attempt terminates or submits, for example by turning timeouts into submitted answers [SPEC]. Two other explanations compete with that:
- selective preservation, meaning the first answer is kept only where the second attempt would be worse (the second reviewer's alternative);
- evaluation artefacts, such as different budgets or readers.

A's original claim that "adoption cannot explain the gain" is withdrawn, because preservation could explain it and has not been tested.

**Graveyard.** A mechanism with a termination component is effectively a second component beside adoption. Any test must therefore be framed as an attempt to meet G-0006's revive condition: "a two-component model (adoption + recomputation) predicts held-out PERT outcomes within 8 points". The check must state that prediction in advance.

**Cheapest checks:**
- (0 GPU) Cross-tabulate the stored PHP-versus-ONE difference by the first attempt's raw finish reason and by whether it submitted an answer. Verify that budgets and readers match.
- (About 3–4 GPU-h, A's estimate, no throughput basis) Run fresh no-hint, real-hint and random-number-hint arms with full logs.

A's figures ("most of the gain" in non-submitting first attempts; "at least half" reproduced by a random hint) are **exploratory targets with no derivation**, not predictions.

**Power is unknown.** The s_D ≈ 9.46 in `report.json` belongs to the failure-partition endpoint, not the PHP-versus-ONE contrast. It cannot show that the U contrast is underpowered, and nothing yet shows that the decomposition is powered. Endpoint-specific variance and MDE must be computed first.

### A2 (A). Does the sign of "shorter is right" depend on difficulty?
- On MathConstruct, the shorter attempt is the correct one in 0.661 of discordant pairs, interval [0.545, 0.770] (C-0054) [OBS:E-0040].
- On Euler, ALWAYS-SHORTER (two attempts, keep the shorter) gets 52.0% at 21.0k tokens, against ONE at 51.5% [OBS:experiment/results/report.json].
- Published work reports that shorter chains are more often correct within a question [FACT:arXiv:2505.17813].
- A suggests the sign flips with per-problem success probability p [SPEC].

The second reviewer notes that these numbers compare different quantities: a conditional within-pair rate against an overall accuracy increment, which also depends on how often pairs are discordant. They do not show a sign reversal.

**Check (0 GPU):** estimate p̂ cross-fitted on held-out seeds and stratify the within-pair shorter-is-right rate by p̂ tercile. Before running it:
- confirm that enough independent held-out seeds exist;
- compute the MDE first;
- coordinate with T03 (shortcut mode) and C-0073 (termination-matched shortness).

The result matters to T01, which lists shortness as a candidate reward.

### A3 (A). Selection gain is limited by discordance (arithmetic under stated assumptions)
Selection gain relative to a **random member of an exchangeable pair** is about 100·P(discordant)·(r − 0.5), where r is the selector's accuracy within discordant pairs. With r = 0.75 and a second-attempt cost of about 5.25 U (10.5k tokens × 0.5), break-even needs P(discordant) > 0.21 [INFER].

This is **not** a bound for every selector. It does not explain CONF-TAIL's (tail-confidence selector's) −0.87 U [−3.34, +1.53] against PROV2 (a provenance-based selector), which is a different baseline [OBS:knowledge/claims.jsonl C-0060 notes].

**Check (0 GPU):** count discordant Euler pairs in the stored rows.

### B1 (B). Information timing: C-0047 as a sequential problem
Here D = 100(Y_selected − Y₁) − 0.5·K₂ is a frozen selector's second-attempt payoff over keeping the first answer. Y is correctness, Y₁ that of the first attempt, and K₂ is the second attempt's tokens in thousands.

For nested checkpoint information sets F_s ⊆ F_t, the oracle partition values satisfy A_s ≤ A_t ≤ E[D₊], where A_t = E[(E[D|F_t])₊] (conditional Jensen) [INFER].

Caveats from the reviews:
- The inequality is an accounting check, not evidence for the mechanism.
- It is retrospective. A deployable decision must charge the prefix already paid at the later checkpoint.
- An early-versus-late gap may simply reflect better prediction from more of the trace, so a falsifying outcome for C-0047 still has to be named.
- DeepConf (arXiv:2508.15260) already filters during generation [FACT:arXiv:2508.15260], so the novelty needs sharpening. Every Rollout Counts (arXiv:2506.15707) covers allocation [FACT:arXiv:2506.15707].

**Proposed check:** fresh independent pairs with checkpoint logs, initially on MathConstruct. 4–8 GPU-h [SPEC].

### B2 (B). Failure recoverability: C-0059
The registered prediction is P(Y₂=1 | Y₁=0, F) − P(Y₂=1 | Y₁=0, N) ≥ 0.10, where F is an observable process failure and N is a submitted answer. B separates this from utility, which is E[100·S(Y₂ − Y₁) − 0.5·K₂ | F] and includes selection harm and cost [INFER].

The reviewers add that F and N need precedence rules (an attempt can both error and submit). One reviewer also corrects A's reading of E-0049's −2.76 / −2.00 U: these are population-weighted cell contributions E[1_F·D], not conditional means E[D|F] [OBS:experiment/results/euler_identification_diagnostic.py].

**Proposed check:** fresh Euler pairs with full logs. Do not replay timed-out code or raise runtime. 4–8 GPU-h [SPEC].

### B3 (B). Exact correction identity for C-0048
For a policy π and baseline b, let e be the **signed** recorded-minus-validated correctness (0/±1 per row) and m the omitted tokens in thousands. Then:

ΔU_recorded − ΔU_validated = 100·E[e_π − e_b] + 0.5·E[m_π − m_b].

The identity gives the exact correction once its components are observed. It predicts no positive correction unless errors or omissions differ between π and b. Any hindsight or oracle choice must be recomputed after the corrections are applied [INFER].

Review addition: auditing only discordant pairs cannot give A's discordant-versus-concordant comparison. Concordant rows and contribution weighting are needed.

### B4 (B). Lineage-dependent wrong-answer collisions: C-0052, parked
Under conditional independence given a shared state Z, the excess wrong-answer collision of shared-state descendants is Σ_{a wrong} Var_Z(w_{iZa}) ≥ 0 [INFER].

It has no effect-size target and no matched-state protocol, and B itself calls it not run-ready (6–12 GPU-h [SPEC]). It stays low priority.

## 3. Conflicts

| Conflict | Resolving action | Cost |
|---|---|---|
| Is the PHP-vs-resampling pattern a real contradiction (A) or an artefact of withdrawn, selector-specific endpoints plus selective preservation (second reviewer)? | 0-GPU cross-tab of stored PHP/ONE rows by finish reason, submission, and whether the final answer equals the first answer (preservation share); check budget/reader match | 0 GPU, ~1–2 h CPU |
| Ranking: A puts the PHP question first; B puts accounting validity first by information/cost and information timing first scientifically | Not resolved by argument. Compute endpoint-specific s_D and MDE for each candidate check on stored rows | 0 GPU, a few hours CPU |
| Does the PHP citation belong as closest work for accounting distortion (B) or not (first reviewer)? | Literature check for work on differential misgrading under selection | ~1 h search |

## 4. Dropped
- **A's claim that "no observable first-attempt cell makes a fresh second attempt pay"**, used as evidence. It relies on withdrawn, selector-specific E-0049 endpoints (fatal flaw, second reviewer).
- **A's claim that "hint adoption cannot explain the gain"** as stated. It ignores selective preservation (fatal flaw, second reviewer). It is reframed in A1.
- **A's characterization that TTRL-type papers "assume labels are valid".** Tool Verification for TTRL (arXiv:2603.02203) explicitly studies unreliable pseudo-labels [FACT:arXiv:2603.02203]. Its existence was confirmed, so there is no fabrication.
- **A's attribution of the PHP gain to termination as [INFER].** It is downgraded to [SPEC].
- **A's parking-lot item** (the E-0045 self-written checker): secondary setting (ii), out of the main scope.
- **The previous synthesis's numeric predictions** (tercile rates below 0.5 and above 0.6, discordance below 0.21 as a prediction, a correction of at least 1 U). Neither candidate supplied them.

## 5. Ranked shortlist
1. **The 0-GPU checks on stored rows:** the A1 cross-tab with preservation share, the A3 discordance count, and an MDE for each endpoint. They cost almost nothing, they settle whether A1 survives the preservation alternative, and their outputs feed the power gates for everything else.
2. **B3 / C-0048 accounting and grading validity:** attach it to any fresh collection. It is a prerequisite that determines whether every downstream comparison is interpretable.
3. **A1, hinted vs fresh second attempts (C-0085):** this is the Euler gap the directive names. Run it only if the cross-tab survives and the endpoint MDE is below a plausible effect.
4. **B1 information timing (C-0047):** scientifically the most fundamental. It needs a named falsifying outcome and a fully charged continuation payoff first.
5. **A2 difficulty-dependent shortness (C-0086):** 0 GPU, but it needs a seed-feasibility check and coordination with T03.
6. **B2 failure recoverability (C-0059):** it has a concrete prediction, but rare failures may leave it imprecise.
7. **B4 lineage collisions (C-0052):** not run-ready.

## 6. Knowledge updates

```claims-jsonl
{"op":"add","id":"C-0085","kind":"question","title":"Hinted versus fresh second attempts on Euler","statement":"On the 170 Euler problems with gpt-oss-120b in the no-check setting, it is unknown whether a second attempt conditioned on the first answer (Progressive-Hint Prompting, PHP) differs from a fresh second attempt through changed termination or answer submission, through selective preservation of the first answer, or only through evaluation artefacts; the recorded seed-5 PHP-versus-single-attempt difference (+7.6 accuracy points, about +0.8 utility units, unaudited) is not matched in provenance to the six-rotation two-attempt resampling result.","status":"open","evidence":[{"type":"log","ref":"experiment/results/report.json"}],"parents":["C-0047","C-0048"],"predictions":["Exploratory, not derived: a 0-GPU cross-tab of stored PHP and single-attempt rows by first-attempt finish reason, submission status and final-equals-first-answer share would show whether the PHP accuracy difference concentrates in first attempts without a submitted answer or in preserved first answers."],"falsified_by":"The question becomes moot if matched budgets and readers remove the PHP accuracy difference, or if the PHP-versus-single-attempt difference is fully accounted for by preserved first answers; any mechanism test must be framed against graveyard G-0006's revive condition (a two-component adoption-plus-recomputation model predicting held-out outcomes within 8 points).","source":"A"}
{"op":"add","id":"C-0086","kind":"question","title":"Difficulty-dependent sign of shorter-is-right","statement":"It is unknown whether the within-pair rate at which the shorter of two attempts is the correct one depends on estimated per-problem success probability, which could reconcile the 0.661 rate on MathConstruct with the near-zero accuracy gain of keep-the-shorter selection on Euler (52.0% versus 51.5% single-attempt, recorded labels).","status":"open","evidence":[{"type":"log","ref":"experiment/results/report.json"},{"type":"experiment","ref":"E-0040"}],"parents":["C-0054"],"predictions":["No numerical prediction was supplied by either candidate; the 0-GPU test stratifies the within-discordant-pair shorter-is-right rate by tercile of cross-fitted per-problem success probability on stored Euler and MathConstruct rows after computing its MDE."],"falsified_by":"The difficulty-dependence question is answered negatively if, with an MDE small enough to detect a tercile difference of practical size, the shorter-is-right rate shows no trend across difficulty terciles.","source":"A"}
{"op":"add","id":"C-0087","kind":"question","title":"Discordance rate limits random-baseline selection utility","statement":"Under exchangeable attempt pairs, a selector with within-discordant-pair accuracy r gains about 100·P(discordant)·(r−0.5) utility units over picking a random member, so with r=0.75 and a second-attempt cost of about 5.25 utility units it breaks even only if more than about 21% of Euler pairs are discordant; this bound does not apply to comparisons against the provenance-based PROV2 selector.","status":"open","evidence":[{"type":"log","ref":"knowledge/claims.jsonl"}],"parents":["C-0060"],"predictions":["No numerical prediction of the Euler discordance rate was supplied; the 0-GPU check counts pairs with exactly one correct attempt in stored Euler rows."],"falsified_by":"The arithmetic is not an empirical hypothesis; its relevance lapses if attempts are not exchangeable or the relevant baseline is not a random pair member.","source":"A"}
{"op":"update","id":"C-0047","notes":"Iteration 32: candidate B formalized late-arriving information as nested checkpoint partition values A_s <= A_t <= E[D+] for a frozen selector's payoff D; reviewers note this is retrospective, must charge the prefix paid to reach a later checkpoint, and still needs a named outcome that separates late information from better prediction with more trace."}
{"op":"update","id":"C-0048","notes":"Iteration 32: candidate B gave the exact identity ΔU_recorded − ΔU_validated = 100·E[e_π − e_b] + 0.5·E[m_π − m_b], with e the signed recorded-minus-validated correctness and m omitted thousands of tokens; hindsight choices must be recomputed after correction, and a valid audit needs concordant as well as discordant rows with contribution weighting."}
{"op":"update","id":"C-0059","notes":"Iteration 32: the failure and submitted-answer categories need explicit precedence rules; E-0049's −2.76 and −2.00 utility-unit figures are population-weighted cell contributions E[1_F·D], not conditional means, and the rescue contrast must be reported separately from selection harm and token cost."}
```

```refs-jsonl
{"id":"arXiv:2304.09797","title":"Progressive-Hint Prompting Improves Reasoning in Large Language Models"}
{"id":"arXiv:2508.15260","title":"Deep Think with Confidence"}
{"id":"arXiv:2504.16084","title":"TTRL: Test-Time Reinforcement Learning"}
{"id":"arXiv:2603.02203","title":"Tool Verification for Test-Time Reinforcement Learning"}
{"id":"arXiv:2506.15707","title":"Every Rollout Counts: Optimal Resource Allocation for Efficient Test-Time Scaling"}
{"id":"arXiv:2407.21787","title":"Large Language Monkeys: Scaling Inference Compute with Repeated Sampling"}
{"id":"arXiv:2505.17813","title":"Don't Overthink it. Preferring Shorter Thinking Chains for Improved LLM Reasoning"}
```

```matrix-csv
arXiv:2505.17813,"Don't Overthink it. Preferring Shorter Thinking Chains for Improved LLM Reasoning","LLM reasoning, multiple chains per question","shorter chains within a question are more often correct","length as correctness signal","empirical","may reverse on hard problems where short means giving up (unverified for our data)","bears on C-0086 and T01 shortness reward"
```

~~~brief
**What changed.** No new evidence. The open questions about Euler second attempts are now sharper: hinted second attempts are a separate question, fresh resampling is another, and a correction formula now covers grading and cost errors.

**Question.** What problems explain why priced hindsight headroom exists, while no measured way of buying a second attempt beats a single attempt on the utility score (100 × accuracy minus 0.5 × thousands of tokens)?

**Result.** One model raised an anomaly on the 170 Euler problems. Hint-conditioned second attempts (Progressive-Hint Prompting) recorded 59.4% against 51.8% for one attempt on the same seed. The utility advantage is only about +0.8, and that figure is an unaudited comparison of recorded costs. Fresh resampling with a selector recorded 54.8% over six rotations, so the two comparisons do not share provenance. The other model formalized three questions: whether useful information arrives too late, whether failed attempts are more recoverable, and an exact formula for how grading and cost errors bias the comparisons.

**Why we think so.** Reasoning only, on stored rows that are not audited. The stored Euler diagnostic's endpoints were withdrawn as infeasible.

**What would prove it wrong.** The hint anomaly disappears if matched budgets and graders remove it, or if keeping the first answer accounts for it.

**Disagreements.** One reviewer says keeping the first answer could explain the hint gain, and that still has to be tested. The models also rank differently: the hint question first, or accounting validity first.

**Next.** Zero-GPU checks on the stored rows: a breakdown by finish reason and submission, the share of final answers that kept the first answer, a count of pairs where exactly one attempt is correct, and a power calculation for each endpoint. A few hours of CPU, then possibly about 3–8 GPU-hours of fresh, fully logged generation.
~~~