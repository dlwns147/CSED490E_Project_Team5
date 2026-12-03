# S3 — Competing hypotheses (iteration 6)

**Target.** Focus claims C-0029, C-0034, C-0035 and C-0042. E-0035 established priced hindsight headroom over fixed comparators [OBS:E-0035]:
- Euler: +7.14 U at K=2 and +14.30 U at K=3.
- OR: +2.85 U and +3.89 U.
- MathConstruct: +6.45 U and +12.32 U.

Yet every observable-signal policy in the record has converted about 2 U or less [OBS:C-0032]:
- PROV2 on Euler: +0.88 to +1.93.
- GATE-J: +2.17 [−0.21, +4.69].
- JUDGE-MC2: −1.70 [−4.05, +0.64].
- CONF-TAIL − PROV2: −0.87 [−3.34, +1.53].
- P-PHP: about +1 [OBS:C-0015, C-0016].

**Phenomenon to explain:** why is the gap between oracle headroom and achieved conversion so large, and is it structural?

**Quantities derived from E-0035's printed values** [INFER; rounding of pass@k to 0.1 points]:

| Family | Mean cost per attempt c̄ = pass@1 − U(ONE) | q = P(Y₁=0) | Rescue mass a = pass@2 − pass@1 |
|---|---|---|---|
| Euler | 5.28 U (≈10.6 ktok) | 0.485 | 0.076 |
| OR | 0.62 U | 0.170 | 0.028 |
| MathConstruct | 2.59 U | 0.198 | 0.067 |

Consistency check: 100a − a·c̄ = 7.2 / 2.78 / 6.53, against the reported O₂ − ONE of 7.14 / 2.85 / 6.45.

**Trace availability.** The E-0035 panels (`tirsub3_S0`, `tirsubf_OWN`) store `final`, `out_tokens`, `calls`, `finish`, `codes`, `outs` (300 characters per call), `subs`, `tool_tokens` and `prefill_tokens` [OBS:poc/tir_submit.py:147]. They store **no logprobs**. Every confidence number in C-0032 comes from different seed panels, and rule 16 forbids carrying them over to this population.

---

## H1 — Hindsight accounting (boring: an estimand artifact)

1. **Mechanism.** O_K learns Y₂ before deciding whether to pay for attempt 2. It therefore never pays c₂ on double failures. A causal policy, even one with a perfect verifier of attempt 1, must pay c₂ before seeing Y₂. Part of the headroom is unreachable by construction, not lost through bad signals.
2. **Unique prediction.** The causal perfect-verifier ceiling is CPV₂ − ONE = E[(1−Y₁)(100Y₂ − c₂)]. The unreachable part is O₂ − CPV₂ = E[(1−Y₁)(1−Y₂)c₂]. If c₂ does not depend on Y₁, this part is about (q−a)c̄:
   - Euler ≈ 2.2 U (about 30% of the K=2 headroom);
   - OR ≈ 0.1 U;
   - MathConstruct ≈ 0.3 U.

   CPV₂ − ONE is then about 5.0, 2.7 and 6.2 U [INFER]. If wrong-problem attempts run longer, CPV is lower. On OR, reaching 2 U then needs gate TPR ≥ about 0.74 at zero false positives [INFER].
3. **Falsified if** the exact stored-row CPV₂ − ONE and CPV₃ − ASC-2 stay above about 4 U on all three families. Hindsight would then explain little and signals must carry the gap.
4. **Evidence.** For: the arithmetic above [INFER from OBS:E-0035]. Against: as a *full* account it already looks insufficient on Euler and MathConstruct, where even the rough CPV of about 5–6 U is far above observed policy values [INFER].
5. **Plausibility.** High as a partial account on OR; low as the main account on Euler and MathConstruct.
6. **If true,** the headroom target for policy work shrinks to the CPV, and OR leaves the K=2 conversion agenda.

## H2 — Free signals encode difficulty only (within-problem conditional independence)

1. **Mechanism.** The stored free signals X (log tokens, calls, finish, provenance) depend on the problem's solve rate pᵢ but not on which attempt is correct: X_j ⊥ Y_j | pᵢ. Pooled AUROC (0.77–0.83) then measures difficulty. At K=2, a gate g(X₁) changes only which problems are acquired, and for each acquired problem the rescue mass pᵢ(1−pᵢ) is exactly cancelled by the harm mass. The model gives E[W] = 0 and G = −E[g·c₂] ≤ 0 for every trace-only rule (B's conditional result [OBS:prev/synthesis.md §2]).
2. **Unique prediction.**
   - On discordant (one-right) pairs, every stored free signal picks the right attempt at a rate of 0.5 (problem fixed effects; the coefficient is 0).
   - This holds equally whether the wrong member failed visibly or silently.
   - Any K=2 trace gate realises G ≈ −π·c̄_acquired.
3. **Falsified if** the problem-clustered within-pair CI for any stored free signal excludes 0.5 on that family.
4. **Evidence.**
   - For: the within-pair "shorter is right" rate is 0.53 on Euler (286 pairs) and 0.47 on competition answers. MathConstruct confidence within-pair is 0.33–0.55 [OBS:PREREG_DIFF.md L1876–1881, L1905–1907].
   - Against:
     - Euler provenance adds beyond agreement multiplicity: at m=1, 8.3% vs 2.1% right; +0.016 nats [OBS:E-0018].
     - MathConstruct "shorter is right" is 0.62 on 248 pairs [OBS:PREREG_DIFF.md L1880].
     - Euler tail confidence is 0.70–0.79, but on another panel [OBS:C-0032].
5. **Plausibility.** Medium for OR and MathConstruct; low for Euler.
6. **If true,** no trace-only policy can work at K=2. Conversion must buy within-problem information (independent verification or agreement at K≥3), which reframes C-0035 as false for traces and C-0034 as structurally true.

## H3 — U-shaped difficulty with inverted-U acquisition value (gate-side bottleneck)

1. **Mechanism.** Suppose a selector does carry within-problem information (a judge, or tail confidence; within-pair accuracy r). Buying attempt 2 on problem i is then worth 100·pᵢ(1−pᵢ)(2r−1) − c_A. This is inverted-U in pᵢ. Per-problem difficulty is U-shaped [OBS:E-0012: a U-shaped Beta with b ≈ 0.1–0.3 fits; plain BB, no zero atom, consistent with G-0005]. So the profitable mid-band is thin. Monotone difficulty signals cannot separate mid-p problems from p≈0 problems, so gates spend on unrescuable problems.
2. **Unique prediction.**
   - Gain is bounded by G_band(r) = E[(100·pᵢ(1−pᵢ)(2r−1) − c_A)⁺] for any difficulty-based gate.
   - For MathConstruct GATE-J (r ≈ 0.76, c_A ≈ 4.2 U), only p ∈ (0.09, 0.91) can pay. For an Euler judge (c_A ≈ 10 U), only p ∈ (0.27, 0.73) can pay [INFER from L1891–1900].
   - Rescue rate among acquisitions is inverted-U in a leave-pair-out estimate p̂, so the best monotone-threshold gate captures strictly less than the band gate.
   - G_band(0.76) < 2 U on at least one family.
3. **Falsified if** the rescue rate is monotone in p̂, or G_band(r) on stored rows exceeds the observed GATE-J by several U with the extra mass in low-p̂ problems.
4. **Evidence.**
   - For: GATE-J bought on 57% of first attempts and spent 2.07× ONE's tokens for +2.17 U [OBS:L1896].
   - Published analogue: the optimal static allocation is inverted-U in difficulty, and the best rule recovers at most 13% of attainable gain on mostly-failed workloads [FACT:arXiv:2611.06372, conclusion section].
   - Against: none measured on our panels.
5. **Plausibility.** Medium–high. The mechanism is published, so it carries a novelty risk, not a validity risk.
6. **If true,** the bottleneck is locating mid-p problems cheaply (a problem-level prior), not attempt-level selection. Per 2611.06372 this is a known direction, so a new solution would need an information source that prior work does not have.

## H4 — Silent versus visible errors (within-problem information exists only for visible failures)

1. **Mechanism.** A wrong attempt is either **visible** (V: not submitted, empty or unparseable final, truncated, or answer not printed by its own code) or **silent** (S: a normal-length, executed, printed, submitted wrong answer, e.g. a misread statement). Traces separate V from correct attempts. S attempts are trace-indistinguishable from correct ones. With v = P(V | Y₁=0), any trace gate has TPR ≤ v + f(1−v), and G ≤ v·q·(100ρ_V − c̄_V) plus a false-positive term.
2. **Unique prediction.**
   - The within-pair signal rate is high (≥ 0.8) in discordant pairs whose wrong member is V and about 0.5 when it is S.
   - The overall rate is roughly a v_d-weighted mixture.
   - OR, where only 3.7% of answers are uncomputed, shows the least conversion.
3. **Falsified if** the within-pair rate in the S stratum differs from 0.5, or the V stratum is also near 0.5.
4. **Evidence.**
   - For:
     - Euler uncomputed answers are 24% right vs 74% for computed ones; on OR, uncomputed answers are rare [OBS:E-0017].
     - MathConstruct errors "sit in the encoding of the statement", and no certificate, back-translation or self-check separates them [OBS:PREREG_DIFF.md L2141].
     - SUBMIT-F already removed most unparseable finals (56 → 18), shrinking V [OBS:L1924].
   - Caveat: outputs are truncated to 300 characters, so "unprinted" is over-counted and V is contaminated [OBS:poc/tir_submit.py].
5. **Plausibility.** High.
6. **If true,** conversion beyond v needs information about the *semantics* of attempt 1 (an independent check against the statement), and the trace-only ceiling is v-limited and computable.

## H5 — Evaluation artifacts concentrated in discordant pairs (boring)

1. **Mechanism.** Grader or gold defects, and grades that are not a function of the answer, inflate the discordant mass. Model: recorded Y = Y* with flips at a rate δ_d in discordant pairs, much larger than in concordant pairs. Part of a (the headroom) is spurious, and observed within-pair rates shrink toward 0.5 as r_obs = 0.5 + (1−2δ_d)(r* − 0.5).
2. **Unique prediction.** Discordant pairs with identical normalised answers exist (the grade is not a function of the answer), or discordant pairs whose "right" member has an empty final. A blinded audit finds a much higher defect rate in discordant than in concordant pairs.
3. **Falsified if** there are zero same-answer discordant pairs and the audit defect rate in discordant pairs is ≤ the concordant rate.
4. **Evidence.**
   - For:
     - 43 MathConstruct rows are graded right with empty boxed text [OBS:E-0035].
     - The MathConstruct checker mismatch moved verifier AUROC from 0.44 to 0.83 [OBS:E-0004].
     - OR had 20/40 defects under the old grader [OBS:E-0006].
   - Against: E-0035 uses the gold-independent `or_reader`, and Euler is exact-number graded.
5. **Plausibility.** Medium for MathConstruct, low–medium for OR, low for Euler.
6. **If true,** corrected headroom must be re-estimated before any method work (rule 14), and some "conversion failure" is a measurement failure.

## H6 — Confident-wrong generation mode (anti-informative signals)

1. **Mechanism.** Each attempt is drawn from a latent mode: compute (C) or recall/shortcut (R). Given the problem, P(Y=1|R) < P(Y=1|C). R attempts make fewer tool calls and are more confident in the answer, so naive confidence or effort signals point the wrong way within a problem.
2. **Unique prediction.** In discordant pairs, the wrong member has fewer `calls` and higher answer confidence. A sign-reversed selector has a within-pair rate above 0.5, concentrated in the S stratum.
3. **Falsified if** the within-pair rate for "more calls = right" is ≤ 0.5, or lowest-group confidence on a logprob-stored panel from the same population is ≥ 0.5.
4. **Evidence.**
   - For: lowest-group confidence within-pair is 0.33 on Euler (24 pairs) and MathConstruct (42 pairs). Answer-token logprob AUROC is 0.437 and 0.378 [OBS:C-0032, L1907].
   - Against: Euler tail confidence points the right way (0.70–0.79). "Shorter is right" is 0.53–0.62, not reversed [OBS:L1874–1880]. The samples are small and from different panels (rule 16).
5. **Plausibility.** Low–medium.
6. **If true,** a latent-mode model, rather than monotone confidence, becomes the object to identify. Signs learned from pooled data are wrong within problems.

---

## Discrimination table

The table uses these candidate measurements:
- **M1** — exact causal-ceiling decomposition, O_K vs CPV_K, per family.
- **M2** — within-discordant-pair rate of each stored free signal (finish, log tokens, calls, provenance), with its sign, stratified by whether the wrong member is V or S.
- **M3** — G_band(r) from leave-pair-out p̂, and rescue rate against p̂.
- **M4** — count of same-answer discordant pairs, plus a blinded audit of 40 discordant and 10 concordant pairs per family.
- **M5** — new S0 attempts with logprobs stored on the E-0035 populations.

| | M1 (0 GPU) | M2 (0 GPU) | M3 (0 GPU) | M4 (0 GPU, ~8 h labelling) | M5 (≈4–8 GPU-h [SPEC]) |
|---|---|---|---|---|---|
| H1 | O−CPV ≈ 2 U Euler, ≤ 0.4 OR/MC; OR CPV₂−ONE ≲ 2.8 | — | — | — | — |
| H2 | CPV large (no constraint) | 0.5 in V and S, all signals | Rescue curve irrelevant at K=2; trace G ≈ −πc̄ | Not enriched | Tail confidence about 0.5 on OR/MC |
| H3 | — | Any | Inverted-U; G_band(0.76) < 2 on ≥ 1 family | — | — |
| H4 | — | ≥ 0.8 in V, ≈ 0.5 in S; OR V stratum tiny | — | S-stratum errors confirmed genuine | Confidence ≈ 0.5 in S |
| H5 | — | Attenuated toward 0.5 in both strata | — | Same-answer discordant > 0; δ_d ≫ δ_c | — |
| H6 | — | "More calls = right" > 0.5 (sign reversal), mainly in S | — | — | Lowest-group and answer logprob < 0.5 |

**Highest discriminative power per GPU-hour: M2**, the stratified within-pair contrast on the E-0035 stored panels. It costs 0 GPU-h and a few CPU-minutes on gpu-server, where the rows live on the NAS. It separates H2, H4, H5 and H6 in one pass. M1 settles H1 and is computed in the same pass at no extra cost, so I recommend running them together.

**Gate before running M2 (rule 11).** The effective sample is the number of problems with mixed outcomes, not the number of pairs. Assuming s_D ≈ 0.4 per cluster [SPEC], MDE ≈ 2.8·0.4/√n_c:
- with about 50 mixed Euler problems, MDE ≈ 0.16;
- with about 300 mixed OR problems, MDE ≈ 0.065.

So Euler can resolve 0.5 vs 0.75 (H2 vs H4) but not 0.5 vs 0.6. The OR V stratum may be too small: report it as infeasible or imprecise, never as a null (rule 15). The cheapest preflight is counting mixed-outcome problems and V/S stratum sizes per family. V/S labels inherit the 300-character truncation bias, which must be reported.

M4 is the required evaluation-first gate (rule 14) before any gain is attributed, but it labels rather than discriminates mechanisms. M5 is deferred unless M2 leaves H4 vs H6 open in the S stratum.

No architecture or method changes are proposed.

## Claims block

```claims-jsonl
{"op":"add","id":"C-0044","kind":"hypothesis","statement":"Part of E-0035 headroom is hindsight-only: O_K avoids paying c2 on double failures, so the causal perfect-verifier ceiling CPV_K is lower, by about (q-a)*c_bar at K=2 (about 2 U Euler, <=0.4 U OR/MathConstruct).","status":"hypothesized","evidence":[{"type":"experiment","ref":"E-0035"}],"parents":["C-0042"],"predictions":["Exact stored-row O_2 - CPV_2 = E[(1-Y1)(1-Y2)c2]; OR CPV_2 - ONE <= about 2.8 U"],"falsified_by":"Exact CPV_2 - ONE and CPV_3 - ASC-2 exceed about 4 U on all three families.","source":"claude"}
{"op":"add","id":"C-0045","kind":"hypothesis","statement":"Stored free trace signals are conditionally independent of correctness given problem difficulty (X_j indep. Y_j | p_i), so every K=2 trace-only rule has E[W]=0 and G=-E[g c2]<=0.","status":"hypothesized","evidence":[{"type":"log","ref":"~/SJ/POSTECH/nlp/docs/prereg/PREREG_DIFF.md"}],"parents":["C-0029","C-0034","C-0035"],"predictions":["Problem-clustered within-discordant-pair rate = 0.5 for finish, log tokens, calls and provenance, in both visible and silent strata"],"falsified_by":"The within-pair CI for any stored free signal excludes 0.5 on that family.","source":"claude"}
{"op":"add","id":"C-0046","kind":"hypothesis","statement":"With a within-informative selector of accuracy r and acquisition cost c_A, acquisition value 100 p(1-p)(2r-1) - c_A is inverted-U in p while difficulty is U-shaped, so difficulty-based gates are bounded by G_band(r)=E[(100 p(1-p)(2r-1)-c_A)^+].","status":"hypothesized","evidence":[{"type":"experiment","ref":"E-0012"},{"type":"citation","ref":"arXiv:2611.06372"}],"parents":["C-0035","C-0042"],"predictions":["Rescue rate among acquisitions is inverted-U in leave-pair-out p_hat; G_band(0.76) < 2 U on at least one family"],"falsified_by":"Rescue rate monotone in p_hat, or G_band far above observed GATE-J with the excess in low-p_hat problems.","source":"claude"}
{"op":"add","id":"C-0047","kind":"hypothesis","statement":"Trace signals separate only visibly failed attempts (unsubmitted, empty, truncated, unprinted) from correct ones; silent wrong attempts are trace-indistinguishable, so trace conversion is bounded by the visible fraction v of first-attempt errors.","status":"hypothesized","evidence":[{"type":"experiment","ref":"E-0017"}],"parents":["C-0029","C-0035"],"predictions":["Within-pair signal rate >= 0.8 when the wrong member is visible and about 0.5 when it is silent"],"falsified_by":"The silent-stratum within-pair CI excludes 0.5, or the visible stratum is about 0.5.","source":"claude"}
{"op":"add","id":"C-0048","kind":"hypothesis","statement":"Discordant attempt pairs are enriched for grader/gold defects or answer-independent grades, inflating headroom and shrinking within-pair signal rates toward 0.5.","status":"hypothesized","evidence":[{"type":"experiment","ref":"E-0004"},{"type":"experiment","ref":"E-0035"}],"parents":["C-0042"],"predictions":["Same-normalised-answer discordant pairs exist, or the blinded audit defect rate is higher in discordant than concordant pairs"],"falsified_by":"Zero same-answer discordant pairs and discordant defect rate <= concordant defect rate.","source":"claude"}
{"op":"add","id":"C-0049","kind":"hypothesis","statement":"Wrong attempts arise partly from a latent confident shortcut mode (fewer tool calls, higher answer confidence), making confidence and effort signals anti-informative within problems.","status":"hypothesized","evidence":[{"type":"log","ref":"~/SJ/POSTECH/nlp/docs/prereg/PREREG_DIFF.md"}],"parents":["C-0029","C-0035"],"predictions":["Within discordant pairs, more calls = right at a rate > 0.5, concentrated in the silent stratum"],"falsified_by":"Within-pair rate of more-calls-right <= 0.5, and lowest-group confidence >= 0.5 on a logprob-stored panel of the same population.","source":"claude"}
```

## Parking lot
- K=3 agreement as the only within-problem information under H2 (ASC-2 already uses it). This is an S4 question if H2 holds.

Sources:
- [Give Up to Get More: Priors, Not Policies, Govern Test-Time Compute Allocation (arXiv:2611.06372)](https://arxiv.org/pdf/2611.06372)
- [Deep Think with Confidence (arXiv:2508.15260)](https://arxiv.org/abs/2508.15260)