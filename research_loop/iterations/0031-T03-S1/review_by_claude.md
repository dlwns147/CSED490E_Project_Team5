# Blind review — iteration 31, thread T03 (C-0053, the latent "confident shortcut" hypothesis), stage S1

## Summary

Both candidates propose a fresh Euler generation panel with full token logging, and both describe the code correctly. I checked their main code claims against `poc/lp_session.py` and `poc/tir_dispute2.py`. Candidate A is careful and narrow. It cleanly separates the C-0083 confidence reversal from logging artefacts, but it cannot distinguish C-0053 (a latent shortcut mode) from the simpler view that correctness alone drives the signals, and it gives no number for the detectable effect. Candidate B targets the thread's actual claim with a conditional-correlation test that mode and non-mode explanations disagree on. Its main endpoint has two weaknesses: the confidence statistic may be degenerate, and confounders other than the mode can produce the same sign. Neither weakness is fatal. I prefer B, with repairs taken from A.

## Code claims I verified

- **The logger includes the `<|message|>` token in `final_lp`.** It finds index j where `toks[j]=="<|channel|>"` and `toks[j+1]` starts with `final`. It then takes `token_logprobs[j+2:]`, drops `None` values and keeps at most 64. Position j+2 is the `<|message|>` structural token in the `<|channel|>final<|message|>` sequence. So B's boundary-token hypothesis and A's "structural values" are real features of the instrument, not speculation.
- **A is right that `tir_dispute2.solve` cannot be reused unchanged.** That file starts referee sessions and a judge (`out["judge"]`, around line 118). Using it would bring in a checking procedure, which the standard no-check setting excludes.

---

## Candidate A

### 1. Fatal flaws
None.

### 2. Evidence problems
- The code observations hold up (see above). There are no external citations, so there is nothing to suspect of fabrication.
- The 0.20 planning effect is labelled as inherited from the previous design and as not an empirical estimate. That is honest labelling.

### 3. Fixable weaknesses
- **It does not tell the thread's hypothesis apart from simpler explanations.** All four rows of A's table are about whether final-content confidence reverses. None separates "a latent mode shifts both tool calls and confidence" from "correctness itself shifts them". A admits this ("marginal associations alone do not identify a shared latent mode"). The result is that C-0053, the thread's only scoped claim, stays hypothesized whatever the outcome. For a diagnose stage meant to discriminate between hypotheses, that is a large gap in information gain.
- **No detectable effect is stated, and the power is probably weak.** Rule 11 asks for the detectable effect before any run. A puts off the calculation of MDE (minimum detectable effect, ≈2.80·s_D/√n). With only K = 2 attempts per problem, only problems where exactly one attempt is right contribute. On a panel of 170 problems that is likely a few dozen clusters. The worst-case bound at n = 40 is 2.80·0.5/√40 ≈ 0.22, which is above A's own 0.20 planning effect. A should at least show this arithmetic and decide on K before generation, rather than leave the power gate open.
- **It offers one proposal where up to three were allowed.** A gives no follow-ups that would use the logged traces, for example the forking or teacher-forced scoring proposals that B includes.
- **"Identified structural tokens" is not defined.** A should list the token IDs, at minimum `<|message|>`, `<|end|>` and `<|return|>`.

### 4. Unique value (keep in the synthesis)
- The exact decomposition L_raw − c = b(a−c)/(m+b). It says how much a window's structural tokens shift the logger mean, and it is an instrument-level way to measure that contamination.
- Three confidence statistics computed on the same attempts: L (exact replay of the legacy rounded `final_lp`), C (unrounded mean over content tokens) and T (whole-trace mean).
- The test fixtures: structural tokens, missing values, rounding ties, window boundaries, a label-swap check where every rate must equal 0.5, and an orientation-invariance check.
- Reporting missingness over all scheduled attempts, with the calls endpoint restricted to pairs where both finish reasons are `"stop"`. Reporting ONE (keep the first attempt) and CONF-TAIL (tail-confidence selector) accuracy, tokens and U (100·accuracy − 0.5·thousands of tokens) as reference points.
- The ledger outcomes: it keeps imprecise, infeasible and falsified apart, and it does not "disprove" the historical endpoint of C-0083 using a new panel.

### 5. Clarity
The math is clear, but the summary is thin. C-0053 is never stated in plain words beyond its label. "CONF-TAIL" and "ONE" are not defined at first use.

---

## Candidate B

### 1. Fatal flaws
None. The main endpoint has the weaknesses below, but they can be repaired.

### 2. Evidence problems
- **A misattributed source.** B tags its selection caveat `[OBS:CHARTER.md rule 16]`. Rule 16 ("selection is not population") is in the project rules in the prompt, not in `CHARTER.md`, where a grep finds no such rule. The rule itself is applied correctly.
- **C-0084 is mislabelled.** B lists C-0084 under "H-artefact" together with the boundary-token hypothesis. C-0084 is a different claim: lowest-group confidence, a minimum over 1,024-token windows, penalises longer traces. It has nothing to do with the `<|message|>` token. Merging the two blurs what the Q_64 − Q_content contrast actually tests.
- **The derived formula for r_C is incomplete.** It is written "r_C = ½ + ½·Δ_C·(a_D − a_S)/(…)", so the denominator is missing. The text calls the predictions "derived" but does not finish the derivation. The conditional-correlation magnitude, −π(1−π)δ_Cδ_Q/(σ_Cσ_Q), is also stated without derivation. It holds only for the correct stratum, and the wrong stratum needs its own mixing weight.
- No external citations, so nothing is suspected of fabrication.

### 3. Fixable weaknesses
- **The conditional-correlation test does not uniquely point to a mode.** ρ(C, Q | problem, Y) < 0 is predicted by any latent variable that shifts both tool calls and confidence and is not fully captured by correctness. Examples are the solution method chosen, the problem sub-case attempted, or verbosity. Length adjustment removes only one such variable. So ρ < 0 supports "there is a shared latent factor", which is broader than a confident shortcut mode. The table should add an "other shared latent" column, or the conclusion should be worded more weakly. It also cannot be "≈ 0 under H-artefact": the artefact explanation says nothing about the relation between calls and confidence.
- **Q_content may be degenerate.** The log-probability of "the final-answer number's own tokens" is usually close to 0 once the analysis channel has settled the value, because the model is just copying it. Little variance means ρ and r_Q are near zero for measurement reasons, not because a hypothesis is false. The cheapest check is to read the distribution of Q_content on the five real attempts already planned for the `<|message|>` check. A's C, the mean over all content tokens in the window, is a more robust alternative and should be computed as well.
- **The power gate is incomplete.** The rate MDE arithmetic is right: 2.80·0.5/√60 ≈ 0.18. But the primary endpoint is ρ, and the 0.15 threshold for ρ comes with no derivation. The fallback, "enlarge K to 12", has no costing against the 16 GPU-hour cap: at about 11k tokens per attempt it is roughly 50% more than the estimate of 8–12 GPU-hours. The fallback is also invalid as written. Increasing K adds attempts within the same problems, so with only about 60 problem clusters the problem-level variance does not shrink in proportion to K.
- **The falsification rule mixes up imprecise and falsified.** "Every rate's interval contains 0.5 with MDE ≤ 0.15 → C-0053 falsified" is an equivalence claim, and it needs a declared equivalence margin. An interval that contains 0.5 is not evidence that the effect is absent.
- **The known-answer check for Proposal 3 is trivial.** On a right attempt's trace, the gold answer equals the attempt's own answer, so it almost always wins. A better check would score the gold answer on wrong-attempt traces against a random integer.
- **The selection effect on the stratum needs care.** Choosing mid-difficulty problems using stored ONE seeds is declared and limited to that stratum, which is good. But the same models' stored outcomes then define the stratum, so problems are chosen partly by the outcome being measured. Using different seeds is fine, and B should say explicitly that the seeds used for selection are disjoint from the generated ones.

### 4. Unique value (keep in the synthesis)
- **The only design that targets C-0053 itself.** It does so through a prediction about conditional correlation, and it points out that within-pair rates alone cannot separate "mode" from "correctness drives the signals", which is what every earlier iteration tried.
- The direct read of the log-probability of `<|message|>`, which settles the boundary-token question at the instrument level.
- K = 8 attempts per problem, which raises the number of discordant pairs and makes the within-stratum correlation estimable.
- The position of the first tool call as an extra behavioural signal.
- Proposal 2 (fork from the prefix before the first tool call: does an early prefix fix correctness?) and Proposal 3 (teacher-forced belief margin over sibling answers). Both are cheap follow-ups on the same logged panel.
- Synthetic two-mode and one-mode generators as a known-answer check for the ρ analysis.

### 5. Clarity
Generally clear, with a good summary. The elided formula, "δ", "a_S"/"a_D" and "ICC" are defined only loosely or late. "gpu-server" and `rloop job` are not explained for an outside reader.

---

## Head-to-head

B is more useful for the next step. It is the only candidate whose primary endpoint can move C-0053, the thread's scoped claim. It measures C-0082, C-0083 and C-0084 on the same panel, and its logged traces make two further cheap diagnostics possible. A's work on instrument correctness should be merged into B: the exact L/C/T replay, the structural-token identity, the fixtures, and the missingness and finish-reason accounting. A is the more rigorous measurement plan, but by its own admission it cannot discriminate the hypothesis the thread exists to test. The synthesis should fix B's main problems: an "other shared latent" column, a check on whether Q_content varies at all, a derived MDE for ρ with a properly costed fallback, and an equivalence margin before anything is called falsified.

```verdict
preferred: B
fatal:
  A: []
  B: []
fabrication_suspected:
  A: []
  B: []
```