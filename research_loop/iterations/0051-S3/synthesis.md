I merged both hypothesis sets and their cross-reviews, including the evidence and zero-GPU era comparison omitted from the rejected synthesis. The historical Euler advantage remains unexplained: control flow, answer preservation, submission, execution conditions, evaluation errors, and sampling variation remain distinguishable possibilities, but neither proposed measurement currently identifies all of them. The strongest conclusions concern what the tests can establish, not which mechanism is correct. [OBS:candidates/A.md] [OBS:candidates/B.md] [OBS:reviews/review_of_A.md] [OBS:reviews/review_of_B.md] [OBS:check_feedback.md]

## 1. Convergent

### Scope and historical target

This is Part A, inference-time answering in the **standard no-check setting**: correctness is assessed offline, never used to judge candidates at answer time. The focus is **C-0085 (how hints change Euler attempts)**, **C-0088 (execution confounding of the historical contrast)**, and **C-0048 (grading and omitted-cost distortion)**. [OBS:knowledge/claims.jsonl]

The historical target is a complete, multi-round Progressive-Hint Prompting (PHP) procedure, not a measured causal contrast between one hinted and one fresh second attempt. PHP uses earlier answers as hints across repeated interactions, as described in [*Progressive-Hint Prompting Improves Reasoning in Large Language Models*, arXiv:2304.09797](https://arxiv.org/abs/2304.09797). [FACT:arXiv:2304.09797]

The retained historical comparison covers 170 Euler problems with gpt-oss-120b:

| Procedure | Recorded accuracy | Recorded generated tokens per problem | Runs |
|---|---:|---:|---|
| ONE: retain one attempt | 51.47% | 10.50 thousand | Six seed rotations |
| ASC-2: agreement-based sampling, potentially purchasing a third attempt | 54.80% | 27.20 thousand | Six rotations |
| PHP | 59.41% | 23.54 thousand | One run; round seed 73, base seed 5 |
| ONE on PHP’s base seed | 51.76% | 9.99 thousand | One run |

These are recorded-label, recorded-cost summaries, not audited, fully charged performance estimates. The code distinguishes base seed 5 from round seed 73, explaining why both seed numbers appear in the record. [OBS:experiment/results/report.json] [OBS:~/SJ/POSTECH/nlp/poc/php_eul.py]

Candidate A reports PHP minus its seed-5 ONE comparator as **+7.65 accuracy percentage points for +13.56 thousand tokens**, giving approximately **+0.87 utility units** under \(U=100\,acc-0.5\,ktok\). Absolute utility values and paired uncertainty are missing from the retained report; they are not newly measured here. The comparison with the six-rotation ASC-2 mean is a different contrast. [OBS:candidates/A.md] [OBS:experiment/audit_codex.md]

### Evidence limitations are substantive

**E-0049 (the stored Euler acquisition diagnostic)** withdrew its failure-partition and fully charged endpoints because outputs were censored and discarded retries were never recorded. Its audit also identifies contradictory validity language in the machine-readable report. The retained numbers cannot establish an acquisition ceiling, a causal mechanism, or complete historical costs. [OBS:experiment/exec_stdout.md] [OBS:experiment/audit_codex.md]

Both candidates support separating:

- Parsed final text from an actual submitted answer.
- Raw branch correctness from the correctness of the returned answer after fallback.
- Generation effects from execution-condition differences.
- Recorded costs from all incurred costs.
- Infeasible execution, precise falsification, and imprecise results. [OBS:candidates/A.md] [OBS:candidates/B.md]

The historical PHP code takes its first hint from the base attempt’s parsed final even without submission. Hinted rounds count only submitted answers; the procedure returns the last submitted round answer, or falls back to the parsed base answer if no round submitted. The historical ONE reader also credits parsed finals without requiring submission. Therefore, base-answer credit is not uniquely available to PHP. [OBS:~/SJ/POSTECH/nlp/poc/php_eul.py] [OBS:experiment/results/euler_identification_diagnostic.py]

### Shared hypotheses

**Execution confounding — C-0088.** Let \(X\) denote execution conditions and \(\mu_T(x)\) validated returned-answer accuracy for hinted or fresh generation \(T\). The pure execution account imposes
\[
\mu_H(x)=\mu_F(x)=\mu(x),\qquad
\Delta acc_{\mathrm{historical}}
=\int\mu(x)[dP_H(x)-dP_F(x)],
\]
and predicts zero population accuracy contrast under common execution conditions and weights. A sufficiently precise nonzero matched contrast rejects that restriction. Conditional answer changes can cancel, so answer matching alone cannot reject it. [INFER]

**Evaluation and accounting distortion — C-0048.** For a fixed policy, let \(e_T\) be recorded-minus-valid correctness and \(m_T\) omitted thousands of tokens:
\[
\Delta U_{\mathrm{recorded}}-\Delta U_{\mathrm{valid}}
=100E[e_H-e_F]+0.5E[m_H-m_F].
\]
The hypothesis requires the signed correction to remove the useful margin; merely finding defects is insufficient. Hindsight selections must be recomputed after corrections. A contribution-weighted audit bounding the correction below the margin would contradict the artifact-only explanation. Missing historical retry usage prevents complete retrospective reconciliation. [OBS:knowledge/claims.jsonl] [OBS:experiment/exec_stdout.md] [INFER]

**Submission rather than answer-quality change.** Candidate B’s restricted model, for fixed problem and first-attempt context \(c\), is
\[
P(A_T=a,S_T=1\mid c)=s_T(c)v_c(a),
\qquad
\Delta acc_{\mathrm{raw}}=E_c[q(c)(s_H(c)-s_F(c))].
\]
Here \(S_T\) denotes submission, \(v_c\) a common conditional submitted-answer distribution, and \(q(c)\) its correctness probability. A changed conditional answer distribution, or insufficient submission contribution, contradicts the pure submission account. Pooled conditional accuracy is inadequate because the composition of submitting problems may change. [INFER]

Candidate A supplies the narrower content-independent hazard model
\[
s_H(c)=1-(1-s_F(c))^\kappa,\qquad \kappa>1.
\]
It predicts increased submission under both actual-answer and specified content-free hints. Equal hazard multipliers do **not** imply equal gains across first-attempt strata. Under an approximately constant hazard, submission time may shrink by approximately \(1/\kappa\), but this is a model implication, not observed token savings. [INFER]

The unfinished-base version belongs to **C-0116 (hint-assisted restart submission)** in T05, the inference-time frontier thread. No duplicate claim is registered. Both candidates assign medium plausibility, but no matched evidence establishes the effect. [OBS:knowledge/claims.jsonl] [OBS:candidates/A.md] [OBS:candidates/B.md]

## 2. Divergent contributions that survive review

### A — Hint-free control flow as an explanatory comparator

PHP combines additional sampling, agreement stopping, last-submitted selection, and fallback. A hint-free replay of those same rules, called **CLONE**, tests whether these procedural differences could explain part of the historical advantage. [OBS:candidates/A.md]

For independent attempts with correct-submission probability \(c\), wrong-submission probability \(w\), non-submission probability \(n=1-c-w\), no wrong-answer collisions, and no correct unsubmitted parsed finals, A derives
\[
A_{\mathrm{CLONE}}-A_{\mathrm{ONE}}
=c[(1-c)(1-w)+n^2]\ge0.
\]
Expected attempt count is \(3-P(\text{stop after first round})\); actual token cost additionally depends on attempt lengths and stopping. The formula does not derive a forecast of 59.4% accuracy or 26–27 thousand tokens. [OBS:candidates/A.md] [INFER]

Evidence against a complete control-flow explanation must remain visible: ASC-2 also uses agreement-based stopping and reaches **54.80% at 27.20 thousand tokens**, versus PHP’s **59.41% at 23.54 thousand**, on the historical panels above. Differences in fallback, last-submitted selection, and empty-answer handling could matter, so this comparison is suggestive rather than decisive. A’s **medium-low prior** rests on the difficulty of explaining the remaining approximately 4.6-point accuracy difference through these procedural details alone. [OBS:experiment/results/report.json] [OBS:candidates/A.md] [INFER]

A precise matched PHP–CLONE residual would reject the pure control-flow account. A historical replay can only assess compatibility under transport assumptions, including **C-0038 (exchangeability of stored seeds within problems)**. If the account holds, the relevant solution space concerns efficient allocation and stopping, without establishing that hints are universally useless. [OBS:knowledge/claims.jsonl] [INFER]

### A — Selective preservation, retained as a behavioral restriction

Let first attempts be submitted-correct \(C\), submitted-wrong \(W\), unsubmitted with nonempty parsed final \(N_f\), or unsubmitted with empty final \(N_0\). Let \(\alpha_C,\alpha_W\) be preservation probabilities and \(f_z\) fresh-branch correctness within stratum \(z\). A’s model gives
\[
E[(Y_H-Y_1)\mathbf1_{C\cup W}]
=P(W)(1-\alpha_W)f_W
-P(C)(1-\alpha_C)(1-f_C).
\]
Under the common independent attempt law, this becomes
\[
c\{w(\alpha_C-\alpha_W)-n(1-\alpha_C)\}.
\]
Thus \(\alpha_C>\alpha_W\) does not guarantee positive gain: non-submission can outweigh selective preservation. The sign-only falsifier is removed. Positive gain also does not uniquely establish copying, because improved recomputation or submission can produce it. [OBS:reviews/review_of_A.md] [INFER]

The earlier cancellation benchmark remains useful without becoming a revived mechanism. With common preservation probability \(\alpha\),
\[
\Delta match_z=\alpha(1-m_z^F),\quad
\Delta_C=\alpha(1-f_C),\quad
\Delta_W=-\alpha f_W.
\]
Here \(m_z^F\) is fresh answer-match probability; \(\Delta_C,\Delta_W\) are hinted-minus-fresh correctness contrasts. Under conditional independence, common attempt laws, and zero contribution from unsubmitted bases,
\[
\Delta acc=\alpha E[p(1-p)(1-s)],
\]
where \(p\) is fresh submission-required correctness and \(s\) the probability that an incorrect fresh attempt nevertheless submits. These restrictions explain how substantial matching could coexist with small accuracy change. [OBS:prev/synthesis.md] [INFER]

**G-0006 (the retired adoption-only or closeness-based hint explanation)** remains closed: no supplied evidence meets its requirement to predict held-out perturbed-hint outcomes within eight percentage points. Selective preservation stays an observable rescue-minus-breakage question under C-0085, not a new latent-adoption claim. [OBS:knowledge/graveyard.jsonl] [OBS:knowledge/claims.jsonl]

A assigns low plausibility. The verified paper [*Large Language Models Cannot Self-Correct Reasoning Yet*, arXiv:2310.01798](https://arxiv.org/abs/2310.01798), reports difficulties and degradation in intrinsic self-correction, but supplies no Euler-specific effect size or disproof of this restricted account. If validated, the relevant solution space would concern allocating useful answer-conditioned generation. [FACT:arXiv:2310.01798] [INFER]

### A — Relay of an unsubmitted parsed answer

On \(N_f\), an actual-answer hint may cause the new round to submit the previously parsed answer. With relay probability \(\beta\), parsed-base correctness \(\pi_B\), and fresh-branch correctness \(f_N\),
\[
acc_H=\beta\pi_B+(1-\beta)f_N.
\]
The contrast against fresh generation is \(\beta(\pi_B-f_N)\), whereas the contrast against ONE, which already credits the parsed base, is
\[
(1-\beta)(f_N-\pi_B).
\]
The latter can be negative; copying an already credited correct answer cannot improve its correctness. [OBS:reviews/review_of_A.md] [INFER]

The distinctive restricted signature is increased submission of the same parsed answer on \(N_f\), with no relay channel on \(N_0\). A precise absence of the required matching/submission contribution rejects relay as the explanation of the margin. Equal aggregate rescue rates alone do not identify or refute it without controlling base-answer quality. A assigns medium plausibility because the hint construction permits this behavior, not because its frequency has been established. If true, efficient generation of a committed answer becomes relevant to T05. [OBS:~/SJ/POSTECH/nlp/poc/php_eul.py] [OBS:candidates/A.md] [INFER]

### B — Exact fallback accounting

Let \(Y_T\) be raw submitted-answer correctness, zero without submission, and \(B\) correctness of the parsed base answer. For a one-round diagnostic policy returning the branch answer when submitted and otherwise the base,
\[
R_T=Y_T+(1-S_T)B.
\]
Consequently,
\[
E[R_H-Y_H]=P(S_H=0,B=1),
\]
and differential fallback contribution between two such policies is
\[
E[(S_F-S_H)B].
\]
Using \(B\) explicitly includes correct parsed-but-unsubmitted base answers. Historical multi-round PHP requires its actual last-submitted rule rather than substituting this one-round identity. [OBS:candidates/B.md] [OBS:~/SJ/POSTECH/nlp/poc/php_eul.py] [INFER]

The identity is accounting, not an empirical discovery. Fallback-only is contradicted if the relevant cases cannot account for the returned-answer margin or a material raw-generation gain remains. B assigns medium plausibility; verifying the code establishes that fallback exists, not that it explains the difference. The corresponding solution space concerns retention and acquisition costs. [OBS:candidates/B.md] [INFER]

### B — Computational-route redirection

Within a fixed context, B proposes two computational routes with submission-conditioned correctness \(\theta_1>\theta_0\), unchanged submission probability \(s\), and
\[
w_H=\operatorname{sigmoid}(\operatorname{logit}(w_F)+\beta),
\quad\beta>0,
\]
giving
\[
\Delta acc_{\mathrm{raw}}
=s(w_H-w_F)(\theta_1-\theta_0)>0.
\]
The distinctive joint restriction is a route-frequency shift, unchanged submission, and a corresponding raw-accuracy improvement. Route definitions must be independent of final correctness. Failure to measure routes makes this account unresolved, not falsified; residual accuracy improvement alone does not identify redirection. [OBS:candidates/B.md] [INFER]

B’s prior is low. **C-0014 (the perturbed-hint comparison)** did not separate its correctness contrasts, **C-0013 (adoption-mixture calibration)** failed its calibration requirement, and the charter records that computational distance did not predict the Euler residue. These are limitations or weak contrary evidence, not direct tests of the proposed route model. If supported, informative conditioning of generation would become a solution space. [OBS:knowledge/claims.jsonl] [OBS:CHARTER.md]

### A and review of B — Sampling variation

One PHP run is compared with multiple stored rotations. A chance explanation remains live: a future independent, matched comparison could regress toward the comparator without reproducing a stable submission or matching advantage. A problem-clustered interval quantifies problem sampling uncertainty but cannot turn one PHP run into independent run replication. This explanation has no uniquely identifying behavioral signature. [OBS:candidates/A.md] [OBS:reviews/review_of_B.md] [INFER]

## 3. Conflicts and cheapest resolving actions

| Unresolved issue | Surviving positions | Cheapest resolving action and limits |
|---|---|---|
| Replay versus fresh generation | A prioritizes zero-GPU replay; B prioritizes a fresh matched transition panel. | A bounded replay costs zero GPU-hours and estimated CPU minutes, if inputs suffice. It describes control flow but cannot remove execution confounding. A fresh three-arm block is estimated at about 3 GPU-hours for 170 problems; the estimate requires a dry run. |
| Plausibility of execution confounding | A assigns low plausibility; B assigns medium plausibility because the signed confound is unknown. | Restore A’s **M4 era calibration**: compare already logged E-0100 unhinted attempts with stored seeds, costing zero GPU-hours. Different solver paths limit transport. Same-path generation is estimated at 1–2 GPU-hours; a matched hint comparison is needed for a causal hint contrast. |
| Content-independent termination | A cites the charter’s “any number” shorthand; B and the review emphasize inconclusive registered contrasts. | A record check costs zero GPU-hours and establishes the disagreement in summaries. A fresh, frozen content-free control is required to resolve the mechanism. |
| Selective preservation versus changed recomputation | A proposes selective preservation; B emphasizes fallback, submission, and routes. | Stratified raw/returned transition and match tables from the same fresh panel test their restrictions. Matching alone does not identify internal copying. |
| Accuracy versus answer-match power | B recommends a fresh panel without using the available numerical planning ranges. A emphasizes submission and strata. | Endpoint-specific admission calculations cost zero GPU-hours if compatible records suffice. Neither submission nor matching is automatically powered. |

The costs above are candidate estimates, not newly measured runtime. [OBS:candidates/A.md] [OBS:candidates/B.md] [OBS:reviews/review_of_A.md] [OBS:reviews/review_of_B.md]

The weak evidence against a broad positive era shift must also remain visible: **E-0100 (fresh Euler RESTART comparison)** reports ONE at **50.7% and 10.53 thousand generated tokens**, versus stored ONE at **51.47% and 10.50 thousand**, across 170 problems with six overlapping fresh seed rotations. This does not show an improvement in the fresh baseline. However, E-0100 uses a newer solver path and does not recreate PHP’s historical execution conditions; these inspected records are not an independent audit. [OBS:RESEARCH.md] [OBS:candidates/A.md]

### Discrimination table

The entries below are predictions of restricted accounts, not mutually exclusive diagnoses. [INFER]

| Account | Historical replay / era comparison | Common reader and cost audit | Fresh submission and answer matching | Raw versus returned accuracy |
|---|---|---|---|---|
| Control flow | Hint-free replay may reproduce the margin, subject to transport. | Legitimate selection behavior remains. | Matched hints add no effect under the pure account. | Matched full-policy residual is zero. |
| Selective preservation benchmark | Historical patterns are noncausal. | Correctness strata require validated labels. | Correct- and wrong-base match/accuracy changes must satisfy the restricted equations. | Rescue and breakage may cancel. |
| Content-independent termination | Non-submission concentration is compatible but not unique. | Valid submission fields are required. | Both frozen hint controls increase submission; conditional answer law stays fixed. | Raw change follows the submission contribution. |
| Parsed-answer relay | Effects can concentrate on nonempty unsubmitted bases. | ONE already credits the parsed base. | Actual-answer hints increase submission of that same answer on \(N_f\). | Advantage over fresh need not imply advantage over ONE. |
| Fallback-only | Exact historical policy mapping is required. | Valid fallback is not a grading defect. | No raw-generation improvement is required. | Uplift equals the fallback contribution. |
| Route redirection | Replay cannot establish a route effect. | Corrected outcomes must retain the signal. | Submission is unchanged; independently defined route frequencies shift. | Raw gain follows the route model. |
| Execution confounding | M4 tests a limited transport implication. | Label correction need not explain the gap. | Conditional changes can cancel. | Matched population contrast is zero. |
| Evaluation/accounting distortion | Replay inherits defects. | Signed correction removes the margin. | Apparent patterns can change after validation. | Corrected performance loses the claimed advantage. |
| Sampling variation | Existing intervals remain limited by one PHP run. | No systematic correction is required. | No stable signature is required. | Independent replication does not sustain the apparent margin. |

### Precision and measurement choice

The earlier synthesis supplies these **speculative planning ranges**, not empirical power results:

| Endpoint | Proposed effect | Minimum detectable effect |
|---|---:|---:|
| Hinted-minus-fresh accuracy | 1.4–3.6 percentage points | 3.7–5.9 points for 170 problems and four blocks |
| Wrong-base answer matching | 0.18–0.27 probability units | 0.13–0.20 probability units |

The accuracy scenario assumes preservation probability 0.5 and \(E[p(1-p)]\) between 0.06 and 0.15. The match scenario uses different assumptions, including preservation probability 0.3. These scenarios must not be combined into a single calibrated forecast. [OBS:prev/synthesis.md]

Under the accuracy planning scenario, the proposed comparison is underpowered and must be redesigned before being run as an accuracy test. Matching may be feasible, but its range overlaps the planning detection threshold; submission and each conditional stratum need their own calculations. Historical PHP-related utility detection limits of approximately 4.7 utility units also do not justify a prospective utility claim. [OBS:prev/synthesis.md] [OBS:CHARTER.md] [INFER]

For each endpoint, use
\[
\mathrm{MDE}\approx2.80\,s_D/\sqrt n
\]
with whole-problem paired bootstrap uncertainty. Repeated attempts remain inside problem clusters, and stratum ratios require resampling numerator and denominator together. [INFER]

There is **no established single winner on discriminative power per GPU-hour**. The cheapest immediate measurement is A’s bounded hint-free replay; its claimed five-way identification is rejected. The broadest prospective measurement is B’s fresh transition panel, extended with A’s frozen content-free control; its scientific endpoints require admission checks. This preserves the disagreement rather than resolving it by assertion. [OBS:reviews/review_of_A.md] [OBS:reviews/review_of_B.md] [INFER]

A successor design should retain reset sessions, randomized branch order, all first-attempt strata, full outputs, token identities, available logits/log probabilities, finish reasons, truncation, failures, session lineage, and failed-call usage. Report raw and returned accuracy separately, fully charged tokens and utility, and active parameters multiplied by tokens. Audit disagreements plus a probability-sampled concordant component, preserving sampling probabilities and unresolved labels. Claude performs measurements; Codex reviews them. [OBS:candidates/B.md]

## 4. Dropped or corrected

- **Fatal mathematical flaw:** selective preservation’s nonpositive-gain falsifier is removed because non-submission can defeat positive gain despite \(\alpha_C>\alpha_W\). [OBS:reviews/review_of_A.md]
- **Fatal identification flaw:** equal execution-era effects across strata and five-way identification by replay are removed. Nonlinear stopping and fallback can create unequal stratum effects. [OBS:reviews/review_of_A.md]
- **Invalid stopping rule:** “no significant replay difference means no fresh panel is needed” is removed. Equivalence needs a frozen margin and an interval inside it. [OBS:reviews/review_of_A.md]
- **Fatal power omission:** B’s claim that no planning calculation exists is removed; the existing accuracy scenario is underpowered. [OBS:reviews/review_of_B.md]
- **Unsupported conversion:** the token-cost ratio is not an attempt count. [OBS:reviews/review_of_A.md]
- **Incorrect comparator claim:** relay’s gain over ONE is not necessarily approximately zero; the corrected expression is retained above. [OBS:reviews/review_of_A.md]
- **Unavailable endpoint:** historical full-cost rescoring is infeasible because retry usage was never logged. Reader/gold review remains possible; complete accounting requires fresh data or explicit defensible bounds. [OBS:experiment/exec_stdout.md]
- **Unsupported forecasts:** a two-point reader correction, CLONE’s proposed accuracy/token targets, and equal termination gains across strata are not derived predictions. [OBS:reviews/review_of_A.md]
- **Ambiguous intervention:** “true-answer hint” is replaced by “actual first-attempt answer hint.” A literal `unknown` and a random numeric hint are different controls; S1 must freeze one. [OBS:reviews/review_of_A.md]
- **Graveyard duplicate:** no adoption-mixture revival is proposed because G-0006’s held-out calibration condition remains unmet. [OBS:knowledge/graveyard.jsonl]

No citation fabrication was identified, and no whole mechanism is killed by these corrections. [OBS:reviews/review_of_A.md] [OBS:reviews/review_of_B.md]

## 5. Ranked shortlist

This ranks next information needs, not posterior probabilities of mechanisms. [INFER]

1. **Evaluation/accounting distortion and execution confounding:** both can invalidate the apparent target; bounded reader review and M4 offer cheap partial checks, while fresh matched data address what historical records cannot. [INFER]
2. **Control flow and deterministic fallback:** code-grounded explanations with exact accounting predictions, but historical replay remains descriptive. [INFER]
3. **Submission change and parsed-answer relay:** a shared fresh panel can distinguish their restricted signatures; coordinate submission evidence with T05. [INFER]
4. **Selective preservation as a behavioral benchmark:** stratified matching and rescue-minus-breakage are useful, but do not revive or identify latent adoption. [INFER]
5. **Computational-route redirection:** retain B’s distinct mechanism, with low priority until outcome-independent route measurement is feasible. [INFER]

Sampling variation accompanies every comparison; it is not a substitute for any mechanism test. No architecture or new answering method is designed in this synthesis. [INFER]

## 6. Knowledge updates

No claim is promoted, refuted, killed, or revived. The updates preserve existing questions and record review constraints; new latent mechanisms are not registered before their operational tests are specified. [INFER]

```claims-jsonl
{"op":"update","id":"C-0085","status":"open","notes":"Iteration 51 retains control flow, deterministic fallback, submission change, parsed-answer relay, selective preservation as a behavioral benchmark, computational-route redirection, and sampling variation as candidate explanations of the historical multi-round PHP comparison. Historical PHP used base seed 5 and round seed 73; the ONE reader already credits parsed finals without submission. Selective preservation does not imply positive gain over retaining a submitted base when fresh generation can fail to submit. Hint-free replay is descriptive and cannot distinguish execution confounding from hint mechanisms. Existing planning scenarios predict 1.4–3.6 accuracy percentage points against an MDE of 3.7–5.9 points at 170 problems and four blocks; endpoint-specific redesign is required. G-0006 remains unrevived."}
{"op":"update","id":"C-0088","status":"hypothesized","notes":"Iteration 51 retains zero validated population accuracy contrast under common execution conditions as the execution-only restriction; conditional matching effects can cancel. Uniform historical PHP-minus-replay effects across first-attempt strata are not implied. A zero-GPU comparison of existing E-0100 unhinted rows with stored seeds is a limited era-calibration diagnostic: fresh ONE at 50.7% versus stored ONE at 51.47% weakly opposes a broad positive shift, but different solver paths prevent identification of PHP's historical execution effect. The proposed 4-percentage-point contradiction target and 2-point equivalence margin remain provisional, not derived effect predictions."}
{"op":"update","id":"C-0048","status":"hypothesized","notes":"Iteration 51 retains the signed fixed-policy correction identity and requires contribution-weighted validation of both discordant and concordant outcomes. Missing retry accounting in E-0049 establishes incomplete measurement but not the direction or magnitude of differential distortion. Complete historical cost recovery is infeasible; reader and gold review must remain separate from unavailable accounting. Correcting a hindsight analysis requires recomputing selections after corrections. No validated headroom or mechanism conclusion follows from E-0049's contradictory retained report."}
```

```refs-jsonl
{"id":"arXiv:2304.09797","title":"Progressive-Hint Prompting Improves Reasoning in Large Language Models"}
{"id":"arXiv:2310.01798","title":"Large Language Models Cannot Self-Correct Reasoning Yet"}
{"id":"arXiv:2505.17813","title":"Don't Overthink it. Preferring Shorter Thinking Chains for Improved LLM Reasoning"}
```

The front-page mapping below concerns this thread’s open question; ownership and mappings of other threads are unchanged. [OBS:knowledge/claims.jsonl]

```threads
threads:
  - problem: C-0085
    key_hypothesis: C-0088
    key_solution: null
    why: "Execution confounding could remove the historical Euler hint advantage, so a matched comparison must establish the target before a mechanism-based solution is selected."
```

~~~brief
**What changed.** The Euler hint advantage now has a clearer set of competing explanations, while review removed invalid sign tests and overstated claims about what stored replay can identify.

**Question.** C-0085 (how hints change Euler attempts) asks why Progressive-Hint Prompting achieved 59.41% accuracy at 23.54 thousand recorded tokens per problem, versus its one-attempt baseline’s 51.76% at 9.99 thousand, in one historical run over 170 problems.

**Result.** Control flow, fallback, submission, relay of an unsubmitted answer, preservation, changed computation, execution differences, grading errors, and chance remain possible. No mechanism is established.

**Why we think so.** Code inspection supports the distinction between parsed and submitted answers. An audit documents incomplete historical traces and costs. The mechanism predictions are reasoning only. Existing planning assumptions put the fresh accuracy effect below its detection threshold.

**What would prove it wrong.** A sufficiently precise, fully logged matched comparison could reject particular accounts through their submission, matching, fallback, and accuracy predictions.

**Disagreements.** One model prioritizes cheap stored replay; the other prioritizes fresh generation. Replay cannot settle causal attribution, and the proposed fresh accuracy test needs redesign.

**Next.** Move to diagnostic design. Bound the zero-GPU reader, replay, and era comparisons; specify endpoint power and a dry run for fresh generation. The three-arm panel is estimated at about 3 GPU-hours per 170-problem block. We do not know yet whether its useful endpoints are adequately powered.
~~~

~~~research-md
# Efficient mathematics without answer-time checks — research overview

## Problem

The project seeks methods that maintain or improve mathematical accuracy while reducing computation. Part A studies inference-time answering, Part B reinforcement learning, and Part P hard natural-language proofs.

The standard setting excludes external verification, self-built tests, and model judging at answer time. Accuracy is measured offline. Comparisons report accuracy, fully charged tokens, utility \(U=100\,acc-0.5\,ktok\), and active parameters multiplied by tokens. Utility is secondary to the accuracy–cost frontier.

## What is established

- C-0042 (stored hindsight opportunity), backed by audited E-0035 (hindsight-headroom comparison), establishes scoped opportunity under recorded labels and tokens, not an implementable policy.
- C-0054 (shorter-attempt discrimination), backed by audited E-0040 (trace-signal comparison), records a 0.661 shorter-is-correct rate versus chance 0.5 on discordant MathConstruct comparisons, with simultaneous interval 0.545–0.770, using 276 problems and stored seeds 1–12.
- C-0058 (token-gated shorter selection) met its scoped MathConstruct efficiency criterion in audited E-0047 (no-check gating experiment). No corresponding Euler gain was established.
- C-0031 (corrected word-problem evaluation), backed by audited E-0026, did not establish a utility advantage over agreement sampling; discarded failed-attempt costs remained excluded.
- C-0002 (stored Lean proof baseline), backed by E-0002, records 17 of 120 G1 statements and zero of 116 G2 statements solved under eight attempts with a 16,000-token cap.
- The verified paper *Don't Overthink it. Preferring Shorter Thinking Chains for Improved LLM Reasoning* (arXiv:2505.17813) establishes shorter-completion selection as prior work. Its existence prevents treating that broad idea alone as novel.

## Current hypotheses

C-0085 (how hints change Euler attempts) remains open. Historical Progressive-Hint Prompting records 59.41% accuracy at 23.54 thousand tokens, versus its one-attempt base at 51.76% and 9.99 thousand, on 170 problems in one run. These are unaudited, incompletely charged historical summaries, not a matched single-round hint effect.

The live explanations are additional sampling and stopping, deterministic fallback, changed submission probability, relay of a parsed but unsubmitted answer, selective preservation, computational-route redirection, and sampling variation. These are reasoning-based candidates, not supported mechanisms. A common fresh transition panel could test restricted signatures, but matching alone cannot identify copying or establish accuracy gains.

C-0088 (execution confounding) predicts zero population accuracy difference after matching execution conditions. C-0048 (evaluation and accounting distortion) requires signed corrections large enough to remove the apparent margin. Both remain hypothesized.

E-0049 (stored Euler acquisition diagnostic) cannot supply fully charged or reliable failure-partition conclusions. Missing retry records cannot be recovered. Code inspection also shows that both the historical one-attempt reader and PHP fallback credit parsed finals without submission.

T05 owns C-0100 (the inference-time frontier question) and hypotheses about declining submission hazard, problem heterogeneity, completed-answer shortness, hint-assisted submission, baseline mixtures, and evaluation artifacts. E-0100 (fresh RESTART comparison) descriptively records 53.3% accuracy at 14.28 thousand tokens versus one attempt at 50.7% and 10.53 thousand, over 170 problems with six overlapping rotations. These records are not a new independent audit or proof of frontier superiority.

T06 owns C-0101 (fresh-rollout reinforcement learning efficiency). Current planning targets Qwen3-4B, with small-model screening and matched reward comparisons. T07 owns C-0102 (no-check natural-language proof generation); proof validity and generation capability remain unresolved. Earlier stored-row threads are stopped, and the shortcut-mode thread is paused.

## Tried and dropped

The graveyard retains reduction menus, timeout extensions, operator/witness interventions, constraint compilation, unidentified zero-inflated explanations, hint-adoption mixtures, provenance-gated hints, proof-refutation gates, donor recombination, single-hole repair, numerical-root hints, and the infeasible resource ladder.

G-0006 (retired hint-adoption explanations) remains closed because held-out perturbed-hint calibration within eight percentage points has not been demonstrated. This iteration drops invalid identification rules, not whole mechanisms.

## Open questions and next step

We do not know whether a fully charged, matched hint advantage remains or which mechanism explains it. Existing planning assumptions predict a 1.4–3.6-percentage-point accuracy effect against a 3.7–5.9-point detection threshold for 170 problems and four blocks, so that accuracy test needs redesign.

The next step is diagnostic design: bounded zero-GPU reader, control-flow, and era comparisons, followed by an endpoint-admitted fresh panel with complete logging and offline evaluation. The era comparison uses a different solver path and cannot settle causality. Fresh runtime is provisionally about 3 GPU-hours per three-arm block and requires a dry run. Infeasible, falsified, and imprecise outcomes remain separate.
~~~

Calibration is passed, and the main thread has neither inbox results nor its own pending experiment, so S1 is the appropriate next stage. [OBS:STATE.yaml]  
S1 should turn the corrected hypotheses into a bounded executable design, rather than claim that replay resolves causality or launch the underpowered accuracy scenario. [INFER]  
The replay and era comparison remain limited preparation; endpoint-compatible power, full logging, and fresh runtime remain unresolved prerequisites. [INFER]

```vote
next: S1
focus: [C-0085, C-0088, C-0048]
reason: "Design a bounded diagnostic for how hints change Euler attempts, retaining cheap reader and era checks while admitting fresh comparisons only for endpoints with defensible precision and complete costs."
est_cost_gpu_h: 0
unresolved_fatal:
  - "The existing fresh-panel accuracy planning scenario has a minimum detectable effect larger than its predicted effect and requires redesign."
  - "E-0049 retains contradictory validity records and cannot supply recovered historical retry costs or validated failure-partition endpoints."
  - "Fresh generation still requires endpoint-compatible precision evidence and a dry-run runtime estimate."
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