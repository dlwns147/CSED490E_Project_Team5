I've verified FrugalGPT's acceptance rule and QED-Nano's release statement against the papers. Now writing the final stage text.

# Iteration 63, stage P (propose), thread T07: gate response and final version

## Summary

The reviewer did not pass my draft. Its seven issues are mostly right, and I accept all of them. One is an ID collision: the draft reused C-0132, which already names the Euler late-restart hypothesis. The rest are mathematical or registration defects:
- yield curves were treated as if they identified a mechanism;
- the forcing inequality compared the wrong groups of attempts and mixed units;
- the cascade formulas dropped problem conditioning;
- several decision rules treated an interval containing 0 as a result.

None of these problems undoes the draft's main simplification. Every no-check budget policy except forcing can be computed exactly from ordinary independent attempts. One natural screen therefore remains the right first measurement. The final version renumbers the new claims to C-0138 to C-0142. It selects and compares policies on directly estimated population accuracy, charged tokens and utility, and treats yield as a diagnostic only. Forcing stays deferred. All claims stay `hypothesized`. No proof from our own generator has been graded, so I have no confidence about any effect size.

I checked two literature points myself in this session instead of taking the reviewer's word for them:
- **FrugalGPT** accepts a cheaper model's answer when a learned scorer g(q, a) passes a threshold; the case study uses a DistilBERT regression model [FACT:arXiv:2305.05176].
- **QED-Nano**'s abstract says the authors "release the full QED-Nano pipeline, including the QED-Nano and QED-Nano-SFT models" [FACT:arXiv:2604.04898].

## Response to the review

| # | Issue | Decision | What changes |
|---|---|---|---|
| 1 | The draft's C-0132 overwrites the existing Euler claim "Late restart beats continuing on Euler" | accept | The new claims are C-0138 to C-0142, renumbered in the draft's order (old 0132→0133, …, 0136→0137). The Euler claim is untouched. |
| 2 | The yield curve G/M does not identify progress or forced-proof validity, and the K-independence of yield holds within a problem, not in the population | accept | C-0142 becomes a descriptive claim about the population yield curve. Population yield is written E_i[N_i G_i]/E_i[N_i M_i], which depends on K. Policies are chosen and compared on utility U, never on yield. The mechanism reading of C-0107 stays unresolved. |
| 3 | The forcing inequality ignores attempts already writing their proof at b, mixes token units, and claims superiority over two baselines from one condition | accept | Section B now separates the thinking and writing states at b and uses thousands of tokens throughout. It defines two separate whole-policy contrasts: forcing minus restart, and forcing minus continuation. |
| 4 | "Exact replay" has no defined clock or failure handling, and the check that plug-in formulas agree with tuple replay is not an independent test | accept | Ordered-distinct-tuple replay is the primary estimator. Token-synchronous cancellation, ties, abnormal ends and missing proofs are defined. The plug-in agreement prediction is removed. Short-1@k is measured by thinking completion, with the write-up charged, and is kept apart from whole-proof first-finished. |
| 5 | The cascade formulas multiply population averages, and "active-parameter utility" is undefined | accept | The formulas are written per problem. The existing token-based U is kept. Active-parameter cost becomes a separate frontier coordinate. Accuracy maintenance and cost reduction are tested separately. |
| 6 | Intervals containing 0 are used as evidence of dominance or falsification | accept | Every contrast gets a positive region, an excluded region and an imprecise region, all defined by interval bounds. This is pilot tier, so no status changes. The C-0104 and C-0109 readouts keep their restricted scope. |
| 7 | "Decides" language is premature; the shortlist should lead with one policy comparison; QED-Nano's release question is already answered | accept | The shortlist now leads with the restart pilot plus the medium-effort and short-1@k baselines. The cascade is a separate arm and forcing is deferred. "Decides" becomes "estimates". QED-Nano's release is recorded as verified, and only artifact access remains open. |

```response
- issue: "The draft's restart claim took ID C-0132, which already names the Euler late-restart hypothesis in the shared ledger."
  decision: accept
  reason: "The ledger index confirms that C-0132 is 'Late restart beats continuing on Euler' and Run info starts new claims at C-0138, so the five new claims are now C-0138 to C-0142 with all references updated."
- issue: "Yield curves G/M do not identify reasoning progress or forced-proof validity, and the within-problem K-independence of yield does not carry over to population yield or to utility."
  decision: accept
  reason: "Population yield is a ratio of expectations that depends on K, and lowering both accuracy and cost can raise utility, so restart policies are now selected and judged on directly estimated accuracy, tokens and U; C-0142 is a descriptive yield-curve claim and C-0107's mechanism reading stays open."
- issue: "The forcing inequality ignores attempts already writing at the cutoff, mixes token units, and claims superiority over both restart and continuation."
  decision: accept
  reason: "Restart stops writing attempts as well as thinking ones, so forcing is now defined only on the thinking state, all costs are in thousands of tokens, and forcing-minus-restart and forcing-minus-continuation are separate whole-policy contrasts."
- issue: "Exact replay lacks a clock and failure contract, and agreement between plug-in formulas and distinct-tuple replay is not an independent test."
  decision: accept
  reason: "Plug-in estimators reuse observations and are biased in small samples, so ordered-distinct-tuple replay is primary, token-synchronous rules are defined, the agreement prediction is removed, and short-1@k is measured by thinking completion separately from whole-proof first completion."
- issue: "The cascade equations drop per-problem conditioning and introduce an undefined active-parameter-weighted utility."
  decision: accept
  reason: "Difficulty drives both small-model completion and large-model success, so the gains are written per problem as E_i[G_s - F_s G_l] and E_i[M_s - F_s M_l], with U kept on tokens and active-parameter cost reported as its own coordinate."
- issue: "Intervals that include zero, or a failure to beat a baseline, are used as dominance or falsification criteria."
  decision: accept
  reason: "Each contrast now has positive, excluded and imprecise regions defined by interval bounds against a registered margin; pilot outputs promote nothing, and the C-0104 and C-0109 readouts keep their restricted scope."
- issue: "One unrun screen is presented as deciding several mechanisms, and the QED-Nano release question is left open although the paper announces releases."
  decision: accept
  reason: "No graded outputs exist yet, so the shortlist leads with one restart pilot plus medium-effort and short-1@k baselines, keeps the cascade separate and forcing deferred, and records the QED-Nano release as verified from the abstract, with artifact access still to be inspected."
```

## Analysis (final)

### Setting and notation

**Setting.** Part P, standard no-check setting (iii). The generator is gpt-oss-120b in harmony format: a thinking (analysis) channel, then a proof (final) channel. Validity V is graded offline with a frozen strict rubric, and a missing proof counts as V = 0. B = 48k tokens is the hard cap.

**Per problem i and one fresh attempt:**
- T is the generated tokens until the proof message ends naturally.
- G_i(b) = P(T ≤ b, V = 1) is the probability of a valid completion by b.
- F_i(b) = P(T ≤ b) is the probability of any completion by b.
- M_i(b) = E[min(T, b)] is the expected tokens spent by an attempt stopped at b.

**Costs** are always in thousands of charged tokens. U = 100·accuracy − 0.5·ktok [OBS:CHARTER.md]. Active-parameter tokens (active parameters × tokens) are reported as a separate coordinate, as the 12-03 directive requires [OBS:process/directives.md].

### A. Restart policies: per-problem identities, population estimands

**RESTART(b, K)** runs fresh attempts one after another, stops each at b tokens, submits the first one that completes, and gives up after K attempts. With s_i = 1 − F_i(b) and N_i = (1 − s_i^K)/F_i(b) expected runs, the per-problem quantities are:
- accuracy A_i = N_i·G_i(b);
- cost C_i = N_i·M_i(b)/1000;
- utility U_i = N_i·u_i(b), with u_i(b) = 100·G_i(b) − 0.5·M_i(b)/1000.

These are exact under independent fresh attempts [INFER]. Only the per-problem ratio A_i/C_i loses its dependence on K.

The population estimands are E_i[A_i], E_i[C_i] and E_i[U_i]. Population yield E_i[N_i G_i]/E_i[N_i M_i] depends on K and is a diagnostic only. Policies are selected on a development half by E_i[U_i], with accuracy and tokens reported beside it, and are never selected by yield [INFER]. Restarts raise U_i where u_i(b) > 0 and lower it where valid completions within b are rare. That trade-off is the method's real risk on hard proofs [INFER].

**Prior work.** The math is the same as fixed-cutoff restarts for Las Vegas algorithms [FACT:doi:10.1016/0020-0190(93)90029-9]. There, success is observable. Here, the policy submits the first completion without knowing whether it is valid, so validity among completions enters the accuracy term [INFER].

**Estimator.** The primary estimator is ordered-distinct-tuple replay over the 8 logged attempts per problem (K ≤ 8). Each tuple's submitted proof and every token it incurred are accounted explicitly. The closed forms above are population derivations, not a test [INFER]. The replay clock and failure handling are defined as follows:
- **Clock.** Replay is token-synchronous. A parallel first-finished policy is defined on generated-token counts, so deployment wall-clock equivalence needs a separate instrument check.
- **Ties.** Ties go to the lower attempt index.
- **Abnormal ends.** An attempt that stops abnormally (error or truncation) counts as not completed, and its tokens are charged.
- **Missing proof.** If no attempt completes, there is no submission and V = 0.

### B. Forcing, stated correctly

At cutoff b, an attempt that has not completed is in one of two states. With probability a_i it is still **thinking**; with probability w_i it is already **writing** its proof. FORCE-b closes the thinking channel of thinking attempts only and lets them write at most a bounded number of write-up tokens. Writing attempts continue unchanged.

Let u^F_i, u^C_i and u^R_i be the conditional future utilities of a thinking attempt under forcing, continuing to B, and one fresh restart run. Let u^{C,w}_i and u^{R,w}_i be the same for a writing attempt under continuing and restarting. All are in U units, with costs in thousands of tokens. Then [INFER]:
- ΔU(FORCE − continue to B) = E_i[a_i·(u^F_i − u^C_i)];
- ΔU(FORCE − RESTART(b, 2)) = E_i[a_i·(u^F_i − u^R_i)] + E_i[w_i·(u^{C,w}_i − u^{R,w}_i)].

These are two separate contrasts. No single inequality establishes superiority over both. The natural screen estimates a_i, w_i, u^C_i, u^R_i and the writing terms. It cannot estimate u^F_i, so C-0131 and FORCE-b (C-0139) remain deferred policy questions [INFER].

### C. Hypotheses (P stage: claims, not designs)

| ID | Claim | Distinct prediction | What the screen can give |
|---|---|---|---|
| C-0104, pure censoring | Validity is independent of completion time within a problem | late-minus-early validity is flat | A restricted within-problem association readout, not proof of independence. Exact-zero exclusion and practical similarity are reported separately. |
| C-0120, late finishers less valid | Long attempts are on worse routes | validity among completions falls with b | the same readout |
| C-0107, long thinking is waste (mechanism unresolved) | Valid-completion hazard decreases | the population yield curve has an interior peak below 48k | descriptive only; does not identify the mechanism |
| **C-0142 (new): the yield curve peaks at the cap** | Descriptive | population yield E[G(b)]/E[M(b)] on the grid {8, 16, 24, 32, 40, 48}k is highest at 48k | diagnostic estimate |
| **C-0140 (new): medium effort matches cap policies (boring baseline)** | Lowering effort shortens thinking more cheaply than truncating | medium-effort ONE is non-inferior in U to the best high-effort replayed policy, at no more tokens | needs its own generated arm |
| C-0109, few mixed problems | Per-problem validity piles at 0 and 1 | recorded mixedness is low | Only for the unchanged sampling design. The ceiling is not extended to changed caps, changed models or larger attempt budgets. |
| C-0110 / C-0111, grading or accounting artifact (boring) | The judge errs differently by proof length | short-cap gains vanish under blinded adjudication | needs M5 |

The verified MATH result that continuing beats restarting at matched budget [FACT:arXiv:2609.03436] shows the contrast is worth testing. It does not establish any hazard restriction on proof generation [INFER].

### Discrimination table (estimates, not decisions)

The candidate measurements are:
- **M1:** natural high-effort screen, 8 attempts × 48k tokens.
- **M2:** medium-effort arm, 4 attempts.
- **M3:** gpt-oss-20b arm.
- **M4:** 16k fork (deferred).
- **M5:** blinded strict adjudication, stratified by proof length.

| Contrast | M1 | M2 | M3 | M4 | M5 |
|---|---|---|---|---|---|
| RESTART (C-0138) vs ONE@48k, matched-cost mixtures, short-1@k | estimates | – | – | – | required for any winning contrast |
| C-0140 effort baseline | – | estimates with M1 | – | – | required |
| C-0141 cascade | 120b side | – | estimates with M1 | – | required |
| C-0142 / C-0107 yield curve | diagnostic | – | – | – | – |
| C-0104 / C-0120 readouts | restricted readout | – | – | – | – |
| C-0139 / C-0131 forcing | estimates a_i, w_i and the restart and continue terms | – | – | estimates u^F | required |

**Best information per GPU-hour:** M1 + M2, then M3 as a separate arm. Whether each contrast has enough precision is unknown until the dry run measures completion rates and clustering. The design stage must compute MDE ≈ 2.80·s_D/√n per contrast from that dry run.

### D. Solutions

**1. C-0138: RESTART-b with a dev-selected cutoff.** Rank 1.
- **Minimal form.** Choose (b, K) on a development half of problems by maximising replayed E_i[U_i]. Freeze them, then evaluate on the held-out half.
- **Baselines:**
  - ONE@48k;
  - the matched-cost interpolation of ONE@16k and ONE@48k, recomputed inside each bootstrap replicate;
  - short-1@k by **thinking** completion, with the selected write-up charged [FACT:arXiv:2505.17813];
  - whole-proof first-finished, labelled as an adaptation;
  - medium-effort ONE.
- **Trivial explanations that could fake a gain.** Restarting may only cut attempts that would never have produced a proof; the matched-cost mixture catches this. A length-dependent false-accept rate in the judge could favour short proofs; M5 catches this.
- **Closest prior work:**
  - fixed-cutoff restarts for Las Vegas algorithms [FACT:doi:10.1016/0020-0190(93)90029-9];
  - Reset-and-Discard, which needs a verifier and targets final-answer and coding tasks [FACT:arXiv:2601.21522];
  - direct counter-evidence that continuing beat restarting on MATH [FACT:arXiv:2609.03436].
- **Delta from prior work.** No-check restarts on natural-language proofs, scored on strict validity with all tokens charged.
- **Diagnostic.** Valid proofs per thousand charged tokens, alongside the population yield curve.
- **PoC cost.** About 8.5 GPU-h for M1 (a planning figure from the previous sizing [OBS:prev/synthesis.md]).

**2. C-0141: completion-gated 20b → 120b cascade.** Rank 3; qualitatively different. Run gpt-oss-20b with cap b_s. If it completes a proof, submit that proof. Otherwise run one 120b attempt at 48k. Write s for the small model and ℓ for the large one, and take conditionally independent fresh attempts within each problem. Relative to the 120b single attempt [INFER]:
- ΔA = E_i[G_{s,i}(b_s) − F_{s,i}(b_s)·G_{ℓ,i}(B)];
- ΔC_tok = E_i[M_{s,i}(b_s) − F_{s,i}(b_s)·M_{ℓ,i}(B)]/1000;
- ΔC_active = E_i[a_s·M_{s,i} − a_ℓ·F_{s,i}·M_{ℓ,i}].

U uses the token cost. Accuracy maintenance and cost reduction are tested separately. FrugalGPT accepts answers with a learned scorer g(q, a) [FACT:arXiv:2305.05176]. That scorer would count as a check in our setting; the completion-only gate is the precise delta. The extra cost is M3, at most about 1.5 GPU-h (planning). The active-parameter figures a_ℓ ≈ 5.1B and a_s ≈ 3.6B are to be re-checked in D.

**3. C-0139: FORCE-b.** Rank 4; deferred.
- **Form.** A policy endpoint defined as in section B, with the two contrasts kept separate.
- **Prior work.** It is the budget forcing of s1 applied to proofs [FACT:arXiv:2501.19393].
- **Timing.** It is queued only after M1 has estimated a_i, w_i and the restart and continue terms.

**Decision regions for all contrasts** (pilot tier, so outputs are descriptive and no status changes):
- **Utility improvement.** Positive if the lower 95% bound is above 0. Excluded if the upper bound is below the useful effect δ_U = 2.0 U, which is the project's earlier threshold [OBS:process/directives.md]. Imprecise otherwise.
- **Accuracy maintenance.** Maintained if the whole interval lies above −m, where the margin m is fixed in D before any data. Not maintained if the whole interval lies below −m. Imprecise otherwise.

**Killed by me:**
- **FF-k as a headline method.** It is prior work, so it stays a baseline only.
- **Per-problem effort routing.** Early difficulty signals are mostly difficulty proxies [FACT:arXiv:2609.03436].

**Deferred:**
- **A learned stopping rule.** It needs the logged signals from M1 first.

## Open questions

- **How often are attempts still thinking at 16k, writing at 16k, or truncated at 48k?** Unknown. The cheapest check is a 10-problem dry run, under 1 GPU-h. Every precision calculation depends on it.
- **Can the design gate be passed?** The gate needs implemented code and dry-run artifacts. Claude must be allowed to build them before D review. This is escalated below.
- **What are the judge's error rates on our own generator's proofs?** Unknown until M5 runs. Disagreement with the Open Proof Corpus labels is rubric disagreement, not an error rate [FACT:arXiv:2506.21621].
- **Can QED-Nano run in a compliant no-check configuration?** The release is verified [FACT:arXiv:2604.04898], but the artifacts need inspection. This is not a prerequisite for the restart pilot.

## Ranked shortlist

1. **C-0138, RESTART-b pilot.** Run against ONE@48k, the matched-cost mixture, short-1@k (thinking completion) and medium-effort ONE (C-0140). It is directly replayable and is the cheapest real policy comparison.
2. **C-0140, medium-effort baseline.** It is the simplest way the whole budget-policy line could turn out pointless, so it must run in the same pilot.
3. **C-0141, 20b → 120b cascade.** It is qualitatively different, needs about 1.5 GPU-h extra, and has a separate arm.
4. **C-0142 / C-0107 yield curve.** It is a free diagnostic from the same run and settles no mechanism.
5. **C-0139, FORCE-b.** Deferred until M1 has estimated how many attempts it would act on.

## Knowledge updates

```claims-jsonl
{"op":"add","id":"C-0138","kind":"solution","title":"Dev-selected restart cutoff for proof generation","statement":"For gpt-oss-120b at high reasoning effort on hard natural-language competition proofs in the no-check setting, the policy that runs fresh attempts sequentially, stops each at b generated tokens, submits the first attempt whose proof message completes and gives up after K attempts, with (b, K) frozen on a development half of problems by maximising replayed mean utility U = 100*accuracy - 0.5*thousands of charged tokens, achieves higher held-out utility than a single 48k-capped attempt and than the matched-cost interpolation of 16k-capped and 48k-capped single attempts, with accuracy reported separately against a noninferiority margin fixed at design.","status":"hypothesized","evidence":[{"type":"citation","ref":"doi:10.1016/0020-0190(93)90029-9"},{"type":"reasoning","ref":"per-problem renewal identities A_i=N_i*G_i(b), C_i=N_i*M_i(b), iteration 63 P"}],"parents":["C-0102","C-0107","C-0120"],"predictions":["On the held-out half of a fresh natural 8-attempt 48k screen, estimated by ordered-distinct-tuple replay with a problem-clustered bootstrap, the utility difference of RESTART(b*,K*) minus the single 48k attempt and minus the matched-cost 16k/48k interpolation both have lower 95% bounds above 0."],"falsified_by":"The held-out utility difference of RESTART(b*,K*) minus the single 48k attempt or minus the matched-cost interpolation has an upper 95% bound below the useful effect of 2.0 utility units; intervals that are neither above 0 nor below 2.0 are imprecise, and pilot-tier results change no status.","source":"A"}
{"op":"add","id":"C-0139","kind":"solution","title":"Forced proof at a thinking cap (policy)","statement":"For gpt-oss-120b on hard natural-language proofs in the no-check setting, closing the thinking channel of attempts still thinking at 16k generated tokens and letting them write a bounded proof from the same prefix, while attempts already writing continue unchanged, changes utility relative to continuing to 48k by E_i[a_i(u^F_i - u^C_i)] and relative to restarting at 16k by E_i[a_i(u^F_i - u^R_i)] + E_i[w_i(u^{C,w}_i - u^{R,w}_i)], where a_i and w_i are the per-problem probabilities of thinking and writing at 16k and u terms are conditional future utilities in units with costs in thousands of tokens; the claim is that the forcing-minus-continuation contrast is positive.","status":"hypothesized","evidence":[{"type":"citation","ref":"arXiv:2501.19393"}],"parents":["C-0102","C-0131"],"predictions":["In a 16k fork run that depends on the natural screen, the problem-clustered forcing-minus-continuation utility contrast has a lower 95% bound above 0, with the forcing-minus-restart contrast reported separately."],"falsified_by":"The forcing-minus-continuation utility contrast has an upper 95% bound below 2.0 utility units in the fork run; intervals between are imprecise.","source":"A"}
{"op":"add","id":"C-0140","kind":"hypothesis","title":"Medium reasoning effort matches cap policies","statement":"For gpt-oss-120b on hard natural-language proofs in the no-check setting, a single attempt at medium reasoning effort is non-inferior in utility, at no more mean charged tokens, to the best replayable high-effort budget policy (fixed caps, restarts, short-1@k and their matched-cost mixtures) chosen on a development half of problems, because lowering effort shortens thinking at a smaller validity cost than truncating or restarting high-effort attempts.","status":"hypothesized","evidence":[{"type":"log","ref":"host/PROOF.md (gpt-oss-120b used at low and medium effort in earlier proof work)"}],"parents":["C-0102"],"predictions":["On held-out problems, the utility of the medium-effort single attempt minus the best dev-selected high-effort policy has a lower 95% bound above -2.0 utility units, with mean charged tokens no higher."],"falsified_by":"The held-out utility difference of the medium-effort single attempt minus the best dev-selected high-effort policy has an upper 95% bound below -2.0 utility units; other intervals are imprecise.","source":"A"}
{"op":"add","id":"C-0141","kind":"solution","title":"Completion-gated 20b-to-120b proof cascade","statement":"For hard natural-language proofs in the no-check setting, running one gpt-oss-20b attempt capped at b_s tokens, submitting its proof if it completes and otherwise running one gpt-oss-120b attempt at a 48k cap, keeps accuracy within a design-fixed noninferiority margin of the 120b single attempt while reducing charged tokens and active-parameter tokens, where per problem the accuracy change is G_s,i(b_s) - F_s,i(b_s)*G_l,i(48k) and the token change is M_s,i(b_s) - F_s,i(b_s)*M_l,i(48k), averaged over problems.","status":"hypothesized","evidence":[{"type":"citation","ref":"arXiv:2305.05176"}],"parents":["C-0102"],"predictions":["On the same problems, the problem-clustered accuracy difference of the replayed cascade minus the 120b single attempt lies wholly above the registered noninferiority margin and the charged-token difference has an upper 95% bound below 0, with active-parameter tokens and token-based utility reported."],"falsified_by":"The cascade's accuracy difference against the 120b single attempt lies wholly below the noninferiority margin, or its charged-token difference has a lower 95% bound at or above 0; other outcomes are imprecise.","source":"A"}
{"op":"add","id":"C-0142","kind":"hypothesis","title":"Proof valid-yield curve peaks at the cap","statement":"For gpt-oss-120b at high effort on hard natural-language proofs in the no-check setting, the population valid-proof yield E_i[G_i(b)]/E_i[M_i(b)] over the cutoff grid 8k, 16k, 24k, 32k, 40k and 48k tokens is highest at 48k; this is a descriptive statement about the completion-outcome distribution and does not identify whether long thinking makes progress or wastes tokens.","status":"hypothesized","evidence":[{"type":"citation","ref":"arXiv:2609.03436"}],"parents":["C-0102","C-0107"],"predictions":["On a fresh natural 8-attempt 48k screen, the problem-clustered 95% interval of the yield difference between the best cutoff below 48k and 48k includes or lies below 0."],"falsified_by":"Some cutoff below 48k has population valid-proof yield above the 48k yield with a problem-clustered 95% interval excluding 0.","source":"A"}
{"op":"update","id":"C-0107","notes":"Iteration 63 P (after review): the shape of the population yield curve E[G(b)]/E[M(b)] is a diagnostic of the completion-outcome distribution and cannot identify whether long thinking is waste or progress, because mixtures of solution routes reproduce any shape; the mechanism interpretation stays unresolved, and restart policies are judged only on directly estimated accuracy, tokens and utility (C-0138). The descriptive yield-curve counterpart is C-0142."}
{"op":"update","id":"C-0131","notes":"Iteration 63 P (after review): a deferred policy-effect question about attempts still thinking at 16k; attempts already writing at 16k are left unchanged, and forcing-minus-continuation and forcing-minus-restart are separate contrasts (C-0139). The natural screen estimates the eligible fraction but cannot answer it."}
{"op":"update","id":"C-0104","notes":"Iteration 63 P: the natural screen gives only a restricted within-problem association readout (late-minus-early validity among completion groups up to 48k), reported as two outputs, exact-zero exclusion and practical similarity; it cannot prove independence of validity and completion time."}
{"op":"update","id":"C-0109","notes":"Iteration 63 P: recorded mixedness from natural attempts is called low only if its upper 95% bound is at most 0.04, high only if its lower bound is at least 0.08, and intermediate or imprecise otherwise; the ceiling is not extended to changed caps, changed models or larger attempt budgets."}
{"op":"update","id":"C-0121","notes":"Iteration 63 P: removed from any forcing ticket; read only as an associational, length-adjusted late-minus-early validity readout of the natural screen."}
{"op":"update","id":"C-0102","notes":"Iteration 63 P (after review): the first measurement is one pilot-tier natural, fully logged screen of gpt-oss-120b at high effort (8 attempts, 48k cap) with a medium-effort arm and a separate gpt-oss-20b arm, graded offline with a frozen strict rubric and a blinded length-stratified adjudication subset. Policies are estimated by ordered-distinct-tuple replay with token-synchronous cancellation and compared on accuracy, charged tokens, active-parameter tokens and utility. Claims: restart C-0138 (lead), medium-effort baseline C-0140, cascade C-0141, descriptive yield curve C-0142; forcing C-0139 is deferred until the screen exists."}
```

```refs-jsonl
{"id":"doi:10.1016/0020-0190(93)90029-9","title":"Optimal speedup of Las Vegas algorithms"}
{"id":"arXiv:2601.21522","title":"More Bang for the Buck: Improving the Inference of Large Language Models at a Fixed Budget using Reset and Discard (ReD)"}
{"id":"arXiv:2609.03436","title":"It's the Problem, Not the Path: Budget and Difficulty Confounds in LLM Reasoning Trajectories"}
{"id":"arXiv:2604.04898","title":"QED-Nano: Teaching a Tiny Model to Prove Hard Theorems"}
{"id":"arXiv:2305.05176","title":"FrugalGPT: How to Use Large Language Models While Reducing Cost and Improving Performance"}
{"id":"arXiv:2501.19393","title":"s1: Simple test-time scaling"}
{"id":"arXiv:2505.17813","title":"Don't Overthink it. Preferring Shorter Thinking Chains for Improved LLM Reasoning"}
{"id":"arXiv:2506.21621","title":"The Open Proof Corpus: A Large-Scale Study of LLM-Generated Mathematical Proofs"}
```

```matrix-csv
doi:10.1016/0020-0190(93)90029-9,"Optimal speedup of Las Vegas algorithms","randomized algorithms with random runtime and observable success","success is observable; runs are independent","a fixed restart cutoff is optimal when the runtime distribution is known; a universal sequence is within a log factor otherwise","theorem","success unobservable at run time changes the objective: validity among completions enters accuracy","same renewal identities as C-0138; delta is submit-first-completed without knowing validity"
arXiv:2601.21522,"More Bang for the Buck: Improving the Inference of Large Language Models at a Fixed Budget using Reset and Discard (ReD)","coding, GSM8K, MMLU-Pro, SWE-bench Lite","verifiable tasks; coverage needs a verifier","reset-and-discard querying raises coverage per cost","benchmark coverage curves","needs a verifier; not proofs","closest LLM restart work; ours is no-check and scored on strict proof validity"
arXiv:2609.03436,"It's the Problem, Not the Path: Budget and Difficulty Confounds in LLM Reasoning Trajectories","MATH, small open models","matched total-token budgets; restart-controlled truncation probe","continuing the own prefix beats restarting at matched budget; early signals mostly proxy difficulty","controlled experiment","final-answer tasks, small models","motivates testing restart vs continue on proofs; does not establish a hazard restriction for proofs (C-0142 is descriptive)"
arXiv:2604.04898,"QED-Nano: Teaching a Tiny Model to Prove Hard Theorems","olympiad natural-language proofs, 4B model","SFT plus RL; released models, data and code per abstract","small prover reported to surpass gpt-oss-120b proof generation","benchmark scores (numbers unread)","test-time scaffolds and no-check compliance uninspected","candidate small-model cost baseline for Part P after artifact inspection"
arXiv:2305.05176,"FrugalGPT: How to Use Large Language Models While Reducing Cost and Improving Performance","LLM API cascades on QA and classification","learned scorer g(q,a) (DistilBERT regression) with per-stage thresholds decides acceptance","small-to-large cascade cuts cost","benchmark cost-accuracy","scorer is a check in our setting","closest cascade work; C-0141 gates on completion only, with no scorer"
```

```graveyard-jsonl
```

~~~brief
**What changed.** The proof thread's first experiment is now a small restart-policy pilot computed from ordinary independent proof attempts, with no forking. After review, its claims say only what those attempts can actually show.

**Question.** For gpt-oss-120b writing hard competition proofs with nothing checking the answer, does stopping long attempts at a token cutoff and starting fresh give better accuracy for the tokens spent than one long attempt?

**Result.** The lead candidate is C-0138: restart at a cutoff chosen on half the problems, then tested on the other half. It is compared with one 48,000-token attempt, a cost-matched mix of short and long attempts, a short-thinking-chain baseline and simply lowering reasoning effort (C-0140). Two more ideas run in parallel or later:
- a cascade that tries gpt-oss-20b first and falls back to gpt-oss-120b only if the small model does not finish (C-0141), in a separate arm;
- forcing the proof at 16,000 tokens (C-0139), deferred until the pilot has measured how many attempts it would affect.

**Why we think so.** Reasoning only. The formulas are exact for independent attempts. No proof from our own models has been graded yet.

**What would prove it wrong.** Restarting is out if its utility gain over one long attempt is clearly below 2 points. The budget policies stop mattering if lowering effort is just as good.

**Disagreements.** None remain. The review's corrections were all adopted.

**Next.** Design and dry-run the pilot: about 100 problems × 8 attempts plus medium-effort and gpt-oss-20b arms, graded offline. The planned cost is about 12 GPU-hours, after a dry run of under 1 GPU-hour.
~~~

~~~research-md
# Efficient mathematics without answer-time checks — research overview

## Problem
The project seeks methods that keep or raise accuracy on mathematical computation and proofs while reducing cost. There are three parts:
- **Part A:** inference-time answering.
- **Part B:** reinforcement-learning training.
- **Part P:** hard natural-language proofs.

In the standard setting nothing checks an answer at answer time: no external verifier, no self-built test and no model judging. Accuracy is measured offline. Results are reported as accuracy, fully charged tokens, active-parameter tokens (active parameters times tokens) and the secondary utility U = 100·accuracy − 0.5·thousands of tokens, always next to measured baselines.

## What is established
- **C-0042 (stored hindsight opportunity).** The audited experiment E-0035 shows sizeable hindsight headroom over fixed baselines on Euler, word problems and MathConstruct, under recorded labels and tokens. It is an opportunity, not an implementable policy.
- **C-0054 (the shorter attempt tends to be the correct one).** In the audited E-0040 on MathConstruct, the shorter of two disagreeing gpt-oss-120b attempts was correct 66.1% of the time, against 50% chance (276 problems, 12 stored seeds).
- **C-0058 (token-gated keep-the-shorter selection).** It met its efficiency criterion on MathConstruct in the audited E-0047. It falls back to one attempt on Euler and word problems and does not beat Progressive-Hint Prompting on Euler.
- **C-0031 (corrected word-problem evaluation).** The audited E-0026 showed no utility advantage of hint prompting over agreement sampling.
- **C-0002 (stored Lean proof baseline).** 17 of 120 G1 statements and 0 of 116 G2 statements were solved with eight attempts at a 16,000-token cap.
- **Verified papers:**
  - shorter thinking chains are preferred for final-answer math (arXiv:2505.17813);
  - on school-level math with small models, continuing a model's own reasoning beats restarting at a matched budget (arXiv:2609.03436);
  - the FrugalGPT cascade accepts answers with a learned scorer, which would count as a check here (arXiv:2305.05176);
  - QED-Nano, a 4-billion-parameter proof model, has released weights (arXiv:2604.04898).

## Current hypotheses
**Part A (thread T05, C-0100: inference-time frontier).** Do restart-style policies beat measured baselines and their matched-cost mixtures on Euler and MathConstruct? The fresh comparison E-0100 recorded 53.3% accuracy at 14.28 thousand tokens, against one attempt at 50.7% and 10.53 thousand tokens. These are descriptive records, not an audited result.

**Part B (thread T06, C-0101: label-free training of Qwen3-4B on MathConstruct).** E-0102, the fresh untrained capability and reward screen, is running. Hypotheses C-0124 to C-0129 (reasoning only) cover:
- finish-only and shortness rewards;
- early forced answering;
- a frozen-policy null;
- shuffled-reward controls;
- continuation of capped attempts.

**Part P (thread T07, C-0102: no-check proof generation).** The earlier fork design was never run. The plan is now one pilot built from ordinary independent attempts, which lets every policy except forcing be computed exactly by replay. All candidates are reasoning only, and no proof from our own generator has been graded:
- **C-0138 (lead).** Restart attempts at a token cutoff chosen on half the problems, judged on accuracy, tokens and utility.
- **C-0140.** The boring rival: lowering reasoning effort is just as good.
- **C-0141.** A gpt-oss-20b-first cascade that falls back to gpt-oss-120b when the small model does not finish.
- **C-0142.** A descriptive claim that valid proofs per token peak at the 48,000-token cap. It says nothing about whether long thinking is waste (C-0107) or progress.
- **C-0139 and C-0131.** Forcing the proof at 16,000 tokens, deferred.
- **Other live hypotheses:** C-0104 (cap censoring, restricted readout only), C-0120 (late finishers less valid), C-0109 (few mixed problems), and C-0110 / C-0111 (grading artifacts).

## Tried and dropped
The graveyard holds:
- Euler reduction menus and longer runtimes;
- operator or witness interventions and constraint compilation on MathConstruct;
- unidentifiable zero-inflated failure models;
- hint-adoption mixtures and provenance-gated hints;
- proof-refutation gates, donor-lemma recombination, single-hole repair and numerical-root hints;
- the infeasible Lean resource ladder.

The stored-row diagnostics in threads T01, T02 and T04 were stopped because the stored data lack the needed metadata. In Part P:
- first-finished selection is kept only as a baseline, because it is prior work;
- per-problem effort routing was dropped, because early signals mostly reflect difficulty;
- the claim that yield curves decide restart versus forcing was withdrawn at review.

## Open questions and next step
- **Part P.** We don't know yet how often proof attempts are still thinking at 16,000 tokens, already writing, or truncated at 48,000. The cheapest check is a dry run of under 1 GPU-hour. The pilot follows: about 100 problems × 8 attempts plus medium-effort and gpt-oss-20b arms, with a frozen strict grader and a blinded adjudication stratified by proof length. Planned cost is about 12 GPU-hours.
- **Part B.** The frozen policy-class frontier comes first, then one matched training experiment.
- **Part A.** Work continues against measured baselines on fresh, fully logged generation.

Infeasible, falsified and imprecise outcomes are kept apart throughout.
~~~

```threads
threads:
  - problem: C-0102
    key_hypothesis: C-0140
    key_solution: C-0138
    why: "Restarting at a token cutoff (C-0138) is the cheapest real no-check proof policy, and simply lowering reasoning effort (C-0140) is the rival that could make all budget policies pointless; one pilot measures both."
```

## Parking lot
- Inspect the QED-Nano release (arXiv:2604.04898) for weights and a no-check inference configuration. If both are usable, it is the small-model cost baseline for Part P.
- A learned no-check stopping rule from logged token statistics, once the pilot exists.

## Vote

- Next is D: one pilot-tier natural screen (C-0138 restart with the C-0140 effort baseline and short-1@k, plus a separate C-0141 cascade arm).
- Forcing (C-0139) is a dependent later ticket.
- The review's corrections remove the remaining mathematical objections at the P level.
- The D gate needs an implemented entry point and a dry run. Claude must be allowed to build them first, so I escalate non-blocking.
- Priority stays high because the pilot can cheaply make restarting, or the whole budget-policy line, look pointless.
- No split: one screen serves all the focus claims.

```vote
next: D
focus: [C-0138, C-0140, C-0141, C-0142, C-0107, C-0139]
reason: "Design one pilot of fresh gpt-oss-120b proof attempts (high and medium effort, plus a gpt-oss-20b arm, graded offline) that tests restarting at a token cutoff (C-0138) against one long attempt, matched-cost mixtures, short-chain and lower-effort baselines (C-0140), with the 20b-to-120b cascade (C-0141) as a separate arm and forcing (C-0139) deferred."
est_cost_gpu_h: 0
unresolved_fatal: []
kill: []
park: []
kill_direction: false
exploration_exception: false
calibration_passed: null
split: []
priority: high
escalate: true
escalate_reason: "The proof thread's design gate requires implemented code and dry-run outputs before an experiment can be queued, but the propose and design stages can only write text. Please let Claude implement and dry-run the natural proof-attempt pilot (10 problems, under 1 GPU-hour, pilot tier) before the next design review."
```