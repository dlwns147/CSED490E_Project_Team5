# Iteration 52, stage S3 (competing hypotheses), thread T07: where a no-check, generation-side saving on hard natural-language proofs could come from

## Summary

Thread T07 asks one question, recorded as problem C-0102: on hard competition proofs, with no checking or judging at answer time, can a method that only changes how gpt-oss-120b generates produce more valid proofs per token? I take the iteration-48 focus claims as given and rebuild them as six hypotheses with different mechanisms:

- **H1. Pure cap censoring.** The token cap cuts off attempts that would have been valid; it does nothing else.
- **H2. Degradation with thinking length.** Validity falls as an attempt runs longer, whatever its opening was.
- **H3. Early route lock-in.** The opening of an attempt largely decides whether it ends valid.
- **H4. Constant-hazard local errors.** Each reasoning step has the same small chance of a fatal error, so longer proofs fail more often.
- **H5. Validity is set by the problem.** Each problem is almost always solved or almost never solved, so there is little to gain by reallocating attempts.
- **H6. Grading or accounting artifact (the "boring" hypothesis).** Apparent structure in the results comes from grader noise or missing costs.

Two derivations repair the prediction flaws that reviewers raised in iteration 48:

1. **H3 vs H4 now has an exposure-conditional number.** Fork an attempt at a fraction φ of its length and sample sibling continuations. Under H4 (constant hazard, an error ends validity), the siblings' outcome correlation is ρ(φ) = p^{1−φ}(1−p^φ)/(1−p), where p is the problem's validity rate. That is only about 0.05–0.07 at φ = 0.1 for p between 0.3 and 0.5. A meaningful lock-in predicts about 0.2–0.3.
2. **Grader noise alone can push recorded mixedness past C-0109's falsification line.** C-0109 says few problems are mixed (some attempts valid, some not). Its recorded mixedness carries a pure-noise term f(1−f), where f is the grader's false-accept rate. At f = 0.10 that term is 0.09, above the 0.08 line, even when true mixedness is 0.

The best measurement per GPU-hour is still the fresh 8-attempt screen with coupled caps and two grader readings. It is a single ≤12 GPU-h generation run, and four of its readouts separate five of the six hypotheses. One part of its design needs changing. By my estimate, the late-minus-early validity contrast needs about 115–150 late completions to reach a minimum detectable effect (MDE) of 15 points, not the 60 in the iteration-48 draft. Forking, the only test that isolates H3, stays gated on the screen.

Confidence is low for every hypothesis. Our own generator has produced no natural-language proof data yet. Each prior below rests on reasoning, on papers about final-answer tasks, or on the Lean track.

## Target and shared notation

- **Target.** C-0102 (Part P problem): in the standard no-check setting, can a generation-side method raise valid-proof accuracy per token on hard natural-language proofs? Accuracy is measured offline on human-graded proof sets.
  - **Focus claims carried in:** C-0104 (cap censoring), C-0105 (early route lock-in), C-0106 (constant-hazard local errors), C-0107 (long thinking wastes tokens), C-0109 (few mixed problems), C-0110 (grading or accounting artifacts).
  - **Related claims used:** C-0108 (difficulty composition explains pooled length–validity links), C-0111 (grader errors differ by proof length), C-0119 (grader false accepts are proof-specific), C-0120 (late-finishing proofs are less often valid).
- **p_i** is the probability that one fresh attempt on problem i gives a valid proof.
- **Mixedness** of problem i is p_i(1−p_i). Its average over problems is Q. The same average computed from grader labels is the recorded mixedness Q′.
- **Coupled caps.** Each attempt runs to b1 = 16k tokens. Attempts truncated there are continued from their exact token IDs to b2 = 48k.
  - **Early completions** finish by b1; **late completions** finish between b1 and b2.
  - **R4** is the precision-weighted, within-problem mean of late-completion validity minus early-completion validity.
- **Fork fraction φ.** The fork position as a fraction of the problem's median completion length. This assumes reasoning steps are spread evenly over tokens, which is a stated assumption and is not measured.
- **ρ(φ)** is the intraclass correlation of validity between sibling continuations forked from the same prefix at φ. It equals the share of within-problem validity variance explained by the prefix.

## Hypotheses

### H1 — Pure cap censoring (C-0104)

1. **Mechanism.** An attempt's natural completion length T and the validity V of its proof are independent given the problem. A cap b only censors completions, so accuracy at the cap is A_i(b) = p_i·F_i(b), where F_i(b) = P(T ≤ b) [INFER].
2. **Unique prediction.** Late completions are exactly as valid as early ones: R4 = 0 and late-completion validity gap G = 0. The accuracy gain from 16k to 48k equals p_i times the rise in completion fraction. H1 is the only hypothesis in which the gap stays 0 before any length adjustment. H2 and H4 make it negative; H3 makes it negative whenever bad routes run longer [INFER].
3. **Falsified by.** Two conditions together falsify H1:
   - an R4 interval that excludes 0 on the negative side, with the power gate met (MDE ≤ 15 points);
   - completed-proof validity that varies with completion position within problems.

   An interval wider than ±8 points is imprecise, not a falsification.
4. **Evidence.**
   - *Against.* On final-answer tasks, shorter thinking chains for the same question are more often correct, by up to 34.5% over the longest chain sampled [FACT:arXiv:2505.17813]. That is a different task type, and it shows completion position is not ignorable there.
   - *Missing.* No measurement on proofs exists [OBS:knowledge/claims.jsonl C-0102 notes].
5. **Prior.** Medium-low. Censoring itself is certain whenever truncation occurs. Exact independence of length and validity is unlikely given the final-answer evidence.
6. **Solution space if true.** The only lever is budget allocation over the completion-time distribution. That means choosing between continuing and restarting from the shape of F_i, not from validity signals.

### H2 — Validity degrades with the thinking length reached (C-0107, C-0120; new form C-0121)

1. **Mechanism.** The damage comes from thinking long, not from the opening: drift, loops, or re-derivations that bring in errors. The validity of a completion therefore falls with the thinking length the attempt reaches, whatever its early prefix [SPEC].
2. **Unique prediction.** Fork fresh continuations at φ = 0.1 from two kinds of attempts: those that later finished late and those that finished early.
   - The two groups of forks are equally valid, within ±8 points, because the fate was not in the prefix.
   - Late completions are still at least 15 points less valid than early ones after matching the submitted proof's length.
   - H3 instead predicts that forks from late finishers inherit the deficit.
   - H4 predicts that the deficit disappears once submitted-proof length is matched.
3. **Falsified by.** Either of two results:
   - forks from the early prefixes of late finishers are at least 15 points less valid than forks from early finishers (the fate is inherited, as in H3);
   - the late-minus-early gap falls inside ±8 points once submitted-proof length is controlled (as in H4).
4. **Evidence.**
   - *For (indirect).* On final-answer tasks, shorter chains are more accurate within questions and contain fewer backtracks [FACT:arXiv:2505.17813].
   - *Missing.* No proof data.
5. **Prior.** Medium. The effect is documented for answers. Proofs might differ because a long attempt can still output a short, correct write-up.
6. **Solution space if true.** Generation-side capping and restarting at a length threshold, with the restart's tokens charged. This parallels thread T05's RESTART idea for Part A.

### H3 — Early route lock-in (C-0105)

1. **Mechanism.** Early in each attempt a latent route Z is chosen, with route 1 taken with probability π_i. Suffix validity is q_i1 after route 1 and q_i0 after route 0, with a large difference between them. After the early part, the remaining tokens add little [INFER].
2. **Unique prediction (exposure-conditional, repaired).**
   - *Early correlation.* At φ = 0.1, the sibling correlation is about π(1−π)(q1−q0)²/(p(1−p)). For π = 0.5, q1 = 0.6, q0 = 0.1 (illustrative values, not calibrated) and p = 0.35, that is ≈ 0.27, well above H4's ≈ 0.06 [INFER].
   - *Survives the exposure adjustment.* Regress each prefix family's validity on its mean remaining length. The leftover between-family variance stays above binomial noise.
   - *Flat profile.* The share is already near its plateau at φ = 0.1. Under H4 it keeps growing, to about 0.35 at φ = 0.5 for p = 0.3.
3. **Falsified by.** Either of two results:
   - the exposure-adjusted ρ(0.1) has a 95% upper bound below 0.12, about twice H4's prediction;
   - the excess correlation is fully explained by prefixes that already contain an annotated false claim, which H4 also predicts.
4. **Evidence.**
   - *For (indirect).* On long chain-of-thought final-answer tasks, the first reasoning step has an outsized effect on the final answer. Pruning weak first steps with a reward model cut inference cost by up to 70% without loss of accuracy [FACT:arXiv:2506.22058]. That pruning uses a check, and the task type differs.
   - *Neutral.* The Lean track found that the unit of error is an attempt's first false claim and that false steps cascade [OBS:CHARTER.md §6, E-0023]. That fits both H3 and H4, and it comes from a different model and a formal setting.
5. **Prior.** Low to medium. Plausible, but the only direct evidence uses a check and is not about proofs.
6. **Solution space if true.** Early restarts or diversified openings triggered by generation-side signals. Choosing among openings by judging them would be a check, so it is excluded from the headline.

### H4 — Constant-hazard local errors (C-0106)

1. **Mechanism.** A proof needs M steps. Each step independently introduces a false claim with probability ε_i, and a false claim is absorbing: it cascades to invalidity. Then P(V = 1 | M) = (1−ε_i)^M, and no latent early state exists [INFER].
2. **Unique prediction (repaired, quantitative).** Forking at φ gives:
   - prefix error-free with probability s = p^φ;
   - continuation validity c = p^{1−φ} when the prefix is clean, and 0 otherwise.

   Hence the sibling correlation is **ρ(φ) = p^{1−φ}(1−p^φ)/(1−p)**. Predicted values:

   | φ | p = 0.3 | p = 0.5 |
   |---|---|---|
   | 0.10 | 0.055 | 0.072 |
   | 0.25 | 0.150 | — |
   | 0.50 | 0.354 | — |

   The correlation rises steadily from 0 [INFER]. If the remaining length varies across prefixes, the extra correlation is fully absorbed by regressing family validity on exp(−λ·mean remaining length). Within problems, log P(V) falls linearly in the submitted proof's step count with slope ln(1−ε). Late-minus-early validity is negative but goes to about 0 once submitted-proof length is matched.
3. **Falsified by.** Any of three results:
   - exposure-adjusted ρ(0.1) with a 95% lower bound above 0.15;
   - a flat ρ profile between φ = 0.1 and φ = 0.5;
   - a late-minus-early gap that persists at matched submitted-proof length.

   Step-count tests need two annotation passes that agree at a preregistered level. Token positions are not step indices.
4. **Evidence.**
   - *For (indirect).* The Lean track: a first false claim cascades [OBS:CHARTER.md §6].
   - *Missing.* No natural-language proof data.
5. **Prior.** Medium. It is the simplest model consistent with error cascades, but a constant ε across steps is a strong assumption.
6. **Solution space if true.** Generation or training toward fewer necessary steps, for example Part B-style reinforcement learning toward shorter valid proofs. It also explains why restarting cannot beat continuing except through length.

### H5 — Validity is set by the problem, so mixedness is low (C-0109; contamination as one cause)

1. **Mechanism.** The p_i pile up near 0 and 1, either because capability is all-or-nothing per problem or because public competition problems are memorized. A two-attempt selector or stopping rule then gains at most 100·Q·(2r−1) points, where r is the selector's accuracy on discordant pairs [INFER].
2. **Unique prediction.**
   - Recorded Q̂′ ≤ 0.04. The beta-binomial fit to the 8-attempt counts has both shape parameters below 0.3.
   - Blind adjudication also gives low direct mixedness, which separates H5 from a merely clean-looking grader.
   - Contamination variant: the high-p problems come from before the model's training cutoff. Whether problem dates and the cutoff are recorded: we don't know yet. The cheapest check is a zero-GPU metadata lookup [SPEC].
3. **Falsified by.** Q̂′ ≥ 0.08 with a problem-clustered lower bound above 0.04, together with adjudicated mixedness within ±0.05 of the recorded value. The second condition is needed because of H6.
4. **Evidence.**
   - *Against.* 28 of 60 Open Proof Corpus (OPC) S1 problems were mixed for o4-mini, about 47% against the predicted fewer than 20%. The attempt count behind that figure is unknown, and it is a different generator [OBS:knowledge/claims.jsonl C-0109].
   - *Context.* OPC holds over 5,000 human-judged LLM proofs, about 43% of them correct [FACT:arXiv:2506.21621]. Mixedness per generator is not given there.
5. **Prior.** Low to medium, given the o4-mini record.
6. **Solution space if true.** Accuracy cannot be bought by reallocating attempts. The remaining levers are cost cuts on problems the model already solves (lower caps at equal accuracy) and training for problems it never solves.

### H6 — Grading or accounting artifact (C-0110, C-0111, C-0119; the boring hypothesis)

1. **Mechanism.** The grader's false accepts (rate f) and false rejects (rate g) create apparent mixedness and apparent length–validity links. Uncharged costs create apparent utility gains.
   - Under independent errors, E[p′(1−p′)] = Δ²Q + f(1−f) + (g−f)ΔE[p], where Δ = 1−f−g [INFER].
   - The f(1−f) term is present even when Q = 0. At f = 0.10 it is 0.09, above C-0109's 0.08 falsification line.
2. **Unique prediction.** Recorded minus adjudicated mixedness on the blindly adjudicated problems is above 0.05. Reading-1 and reading-2 verdicts on the same proof text disagree at a rate of 0.10 or more.
   - *Caution.* Requiring both readings to accept does not remove the noise. Using the iteration-48 synthesis's illustrative rates (f = 0.10, g = 0.15, Q = 0.03, E[p] = 0.33):
     - the AND rule takes f to about 0.01 but raises g to about 0.28;
     - recorded mixedness only moves from about 0.12 to about 0.09 [INFER];
     - so the single-reading versus AND comparison does not separate H6 from real mixedness.
3. **Falsified by.** Adjudicated and recorded mixedness agree within ±0.05, and the reading disagreement is below 0.05. Two limits apply:
   - Claude's adjudication is not independent ground truth. The hidden human-labelled OPC proofs serve as the smoke test.
   - Finding no length-dependent false accepts does not falsify the broader H6, because other forms of grading error and missing costs remain.
4. **Evidence.**
   - *For.* The stored gpt-oss-120b grader agrees with human labels 85.6% of the time at medium effort and about 79% at low effort [OBS:knowledge/claims.jsonl C-0111, from host/PROOF.md].
   - *For.* Even the strongest judge in OPC, GPT-5, reaches only about 90.8% judgment accuracy [FACT:arXiv:2506.21621].
   - *Project history.* Evaluation defects carried much of the apparent signal in the computation track [OBS:CHARTER.md §6].
5. **Prior.** High that it contributes. Whether it dominates: we don't know yet.
6. **Solution space if true.** No method follows from H6. Better grading has to come first, through a calibrated grader and an adjudicated subsample, before any arm comparison.

**Not listed separately: difficulty composition (C-0108).** Every length readout above is computed within problems, which removes composition by construction. C-0108 therefore acts as a control and does not compete as a mechanism.

## Discrimination table

The measurements are:

- **A**: recorded mixedness Q̂′ from the 8-attempt screen.
- **B**: raw R4 (late minus early validity) from coupled caps.
- **C**: R4 at matched submitted-proof length (within-problem adjustment).
- **D**: exposure-adjusted sibling correlation ρ(0.1), plus the ρ profile up to φ = 0.5.
- **E**: origin swap: fresh forks at φ = 0.1 from late finishers versus early finishers.
- **F**: recorded minus adjudicated mixedness, plus disagreement between the two grader readings.

| Hypothesis | A: Q̂′ | B: raw R4 | C: R4 at matched proof length | D: ρ(0.1), profile | E: origin swap | F: recorded − adjudicated, reading disagreement |
|---|---|---|---|---|---|---|
| H1 censoring | any value | ≈ 0 (±8) | ≈ 0 | no specific prediction | equal | ≈ 0 |
| H2 length-reached degradation | any value | ≤ −15 | stays ≤ −15 | ≈ H4 value, small | **equal (±8)** | ≈ 0 |
| H3 lock-in | > 0 needed | ≤ 0 | may stay | **≈ 0.2–0.3, flat profile** | **late-finisher forks ≥ 15 points worse** | ≈ 0 |
| H4 constant hazard | any value | < 0 | **≈ 0** | **≈ 0.05–0.07, rising to ≈ 0.35** | inherited only through prefix errors and remaining length | ≈ 0 |
| H5 problem-set validity | **≤ 0.04** | mostly ineligible | mostly ineligible | ineligible (few mixed problems) | ineligible | ≈ 0, low |
| H6 artifact | **inflated, can be ≥ 0.08 with Q = 0** | spurious if grader errs by length | spurious | spurious only if grader errs by length | — | **> 0.05, ≥ 0.10** |
| **Cost** | screen, ≤ 12 GPU-h planning envelope (throughput not measured) | same run | same run, plus a 0-GPU step annotation | about 4–8 GPU-h more (speculative), gated | about 2–4 GPU-h more (speculative), gated | grading tokens inside the screen, plus Claude adjudication of about 120 proofs |

Measurements A, B, C and F all come from a single generation run.

### Best measurement per GPU-hour

**The fresh 8-attempt coupled-cap screen with two grader readings and blind adjudication.** This is the iteration-48 PSCREEN-C design, with the power fix below.

- One generation budget yields readouts A, B, C and F together.
- Those four readouts separate H1, H2, H4, H5 and H6 from each other.
- H3 is the only hypothesis it leaves open, and the screen's results decide whether forking (D and E) is worth paying for.
- It also satisfies the operator directive: the thread must lock one fresh-generation pilot with a 10-problem dry run [INFER].

### Power fix the S1 prereg needs

1. **More late completions.** Assume a per-proof validity variance of about 0.21 (validity near 0.3; this is not measured) and ignore clustering. The R4 standard error is about √(0.21·(1/E + 1/L)), where E and L are the early and late completion counts. With E = 200 and L = 60, as in the iteration-48 gate, the MDE is about 2.80 × 0.068 ≈ 19 points, which misses the 15-point threshold. Reaching an MDE of 15 points needs L ≈ 115 (with E = 200) to 146 (with E = L). That means roughly 15–19% of the 800 attempts must truncate at 16k and then finish by 48k [INFER].
2. **The truncation rate is unknown.** We don't know yet whether 15–19% of attempts will truncate at 16k and finish by 48k. The cheapest check is the 10-problem dry run.
3. **Balance early and late completions per problem.** Precision weights m_E·m_L/(m_E+m_L) peak at a 4/4 split, with weight 2.0, against 0.875 at a 7/1 split. A first cap near the dry-run median completion length therefore roughly doubles the information per problem. Changing b1 also changes the continue and restart policy readouts, so S1 must choose which matters more [INFER].
4. **Mixedness power is already at its limit.** The distribution-free worst-case MDE for Q̂′ is ≤ 0.040 at 100 problems [OBS:prev/synthesis.md]. That is exactly the gap between 0.04 and 0.08, so the problem count should not be cut below 100.

### Redesigned fork test, gated

The gate is the iteration-48 condition: at least 20 problems with 2–6 valid proofs out of 8. Its readouts are:

- ρ(φ) at φ ∈ {0.1, 0.5}, using fresh sibling continuations only, never the original completions;
- family validity regressed on mean remaining length, to absorb exposure;
- the origin swap E, on the same families.

**How many families.** The prediction gap between H3 (about 0.27) and H4 (about 0.06) is about 0.21. Separating them at 2.80·SE needs SE ≤ 0.075, which means about 160 two-sibling families. With four siblings per family, fewer families are needed [INFER, assuming the pair-ICC standard error is about (1−ρ²)/√n].

**Bias in the length adjustment.** If bad routes are also longer, the remaining-length adjustment absorbs part of a true lock-in. The test is then conservative against H3, which the registration must state [INFER].

## Implications for other threads

If H2 holds on proofs, it is the proof-side counterpart of thread T05's RESTART (Part A frontier). T05 should be told, but the evidence would not transfer automatically, because the task types differ.

## Parking lot

Lean (KIT-G, Goedel-Prover-V2-8B) is out of this thread's scope. The step-hazard model H4 could later be checked against the Lean first-false-claim data (E-0023), but that is a different setting.

## Knowledge updates (proposed)

```claims-jsonl
{"op":"add","id":"C-0121","kind":"hypothesis","title":"Proof validity degrades with thinking length reached, not prefix origin","statement":"For gpt-oss-120b on hard natural-language proof problems in the no-check setting, the validity of a completed proof falls with the thinking length the attempt reaches, independently of its early prefix: late completions (finishing between 16k and 48k generated tokens) are less valid than early completions (finishing by 16k) even at matched submitted-proof length, while fresh continuations forked at 10% of the problem's median completion length from attempts that later finished late are as valid as forks from attempts that finished early.","status":"hypothesized","evidence":[{"type":"citation","ref":"arXiv:2505.17813"}],"parents":["C-0107","C-0120","C-0105","C-0106"],"predictions":["The within-problem late-minus-early validity difference is at most -15 points after adjusting for submitted-proof length, under a power gate with MDE at most 15 points.","Fresh forks at 10% of median completion length from late-finishing and early-finishing attempts of the same problems differ in validity by less than 8 points."],"falsified_by":"Fresh forks from the early prefixes of late-finishing attempts are at least 15 points less valid than forks from early-finishing attempts (fate inherited from the prefix, as in route lock-in), or the late-minus-early validity gap lies inside plus or minus 8 points after adjusting for submitted-proof length (as in constant-hazard error accumulation); a wider interval is imprecise, not a falsification.","source":"claude"}
{"op":"update","id":"C-0106","notes":"Iteration 52 S3: exposure-conditional prediction derived. With absorbing errors and fork at fraction phi of the steps, the sibling intraclass correlation of continuation validity is rho(phi) = p^(1-phi)*(1-p^phi)/(1-p), about 0.055 at phi=0.1 and 0.35 at phi=0.5 for p=0.3, rising from 0; extra correlation from prefixes with different remaining exposure must be absorbed by regressing family validity on exp(-lambda*mean remaining length). Fork fractions assume steps are spread evenly over tokens."}
{"op":"update","id":"C-0105","notes":"Iteration 52 S3: discriminating prediction against constant hazard is the exposure-adjusted sibling correlation at a fork at 10% of median completion length: lock-in with pi=0.5, q1=0.6, q0=0.1, p=0.35 (illustrative values) gives about 0.27 with a flat profile at later forks, against about 0.06 rising to about 0.35 at 50% under constant hazard; about 160 two-sibling families are needed to separate 0.06 from 0.27. Remaining-length adjustment is conservative against lock-in if bad routes are also longer. An origin-swap fork (forks from late versus early finishers) separates lock-in from thinking-length degradation (C-0121)."}
{"op":"update","id":"C-0104","notes":"Iteration 52 S3: power for the late-minus-early validity contrast R4 under an assumed per-proof variance of 0.21 and no clustering needs about 115 to 146 late completions for MDE 15 points; the iteration-48 minimum of 60 late completions gives MDE about 19 points. The truncation-then-completion rate is unknown; the 10-problem dry run measures it."}
{"op":"update","id":"C-0110","notes":"Iteration 52 S3: under independent grader errors, recorded mixedness contains a pure-noise term f(1-f), 0.09 at false-accept rate 0.10, which exceeds C-0109's 0.08 falsification line even at zero true mixedness. Requiring two accepting readings lowers f but raises false rejects (g of about 0.15 per reading becomes about 0.28), so with illustrative rates recorded mixedness only falls from about 0.12 to about 0.09; the single-versus-double-reading comparison does not separate grading noise from real mixedness, while blind adjudication plus reading-disagreement rate does."}
{"op":"update","id":"C-0109","notes":"Iteration 52 S3: contamination of public competition problems is one possible cause of near-0/1 validity rates; whether problem dates and the model's training cutoff are recorded is unknown, and a zero-GPU metadata lookup is the cheapest check. A low recorded mixedness supports this hypothesis only if blind adjudication also gives low mixedness."}
```

Sources:
- [Lost at the Beginning of Reasoning (arXiv:2506.22058)](https://arxiv.org/abs/2506.22058v3)
- [Don't Overthink it. Preferring Shorter Thinking Chains for Improved LLM Reasoning (arXiv:2505.17813)](https://arxiv.org/abs/2505.17813v2)
- [The Open Proof Corpus: A Large-Scale Study of LLM-Generated Mathematical Proofs (arXiv:2506.21621)](https://arxiv.org/pdf/2506.21621)