I reviewed the proof hypotheses, previous decision, and existing grading code. The most useful first diagnostic is grader calibration: the code contains different definitions of a “correct” proof, which could confound a length-bias audit. I recommend that audit followed by a fresh repeated-attempt capability screen; neither currently has enough evidence for a numerical power or runtime certification. [OBS:~/SJ/POSTECH/nlp/host/proof/opc_sel.py] [INFER]

## Scope and readiness

These proposals address **C-0102 (efficient natural-language proof generation without answer-time checking)**. All grading happens offline, after generation is frozen; no verdict feeds back into generation or selects the submitted proof. These are diagnostic experiments, not proposed methods. [INFER]

The previous decision records an unapproved synthesis and unresolved review findings. Its hypotheses can supply competing predictions, but their appearance in the ledger is not evidence that they hold. No claim promotion or experiment execution is justified by this design document alone. [OBS:prev/decision.yaml]

## 1. Audit grading semantics before testing length-dependent error

**Targets:** C-0111 (offline grader errors vary with proof length) and the evaluation component of C-0110 (apparent gains arise from grading or accounting artifacts).

**Why first.** The existing `JUDGE` prompt requires a complete, rigorous proof with every nontrivial step justified. The separate `OPCJ` prompt accepts proofs described as earning at least five of seven points, allowing some minor slips and omissions. This establishes a difference between implemented rubrics; it does **not** establish which rubric matches the stored human labels. That correspondence must be checked before calling disagreement a grader error. [OBS:~/SJ/POSTECH/nlp/host/proof/opc_sel.py]

### Smallest setup and measurements

Claude should freeze a manifest joining the Open Proof Corpus proof records in `nlp_data/proof/opc/sel_items.json` to the first-reading, medium-effort verdict files `results/proof/sel_{set}_judge1.jsonl`, using problem and proof identifiers. The existing reader identifies these paths and joins; it also merges reverse-worker files, so conflicting duplicate records require explicit resolution rather than silent selection. [OBS:~/SJ/POSTECH/nlp/host/proof/opc_sel.py]

Use available records from the stored S1, S2test, S3 and S4 panels, reporting each panel separately before any pooled summary. Freeze inclusion independently of verdict, and retain missing or unparsable verdicts as a separate outcome. Do not regenerate missing judgements merely to complete this retrospective audit. [INFER]

The audit should establish:

- The human-label rubric, its provenance, and compatibility with the strict whole-proof endpoint.
- False-accept and false-reject rates by within-problem proof-length tercile, with length measured using one frozen tokenizer.
- The same contrasts within source-generator strata where coverage permits.
- Missing-verdict rates, context failures, truncation, retained raw responses, and available token accounting. Missing traces remain unknown. [INFER]

For compatible binary labels, let \(Y\) be human validity and \(G\) the parsed grader verdict. In length stratum \(\ell\), define
\[
f_\ell=P(G=1\mid Y=0,\ell),\qquad
g_\ell=P(G=0\mid Y=1,\ell).
\]
The primary contrast is \(d_f=f_{\mathrm{long}}-f_{\mathrm{short}}\); the false-reject contrast is a separately reported secondary endpoint. These measure association, not a causal effect of making a proof longer. [INFER]

### Competing predictions

| Explanation | Discriminating prediction |
|---|---|
| Length-dependent grading error | After rubric alignment, \(\lvert d_f\rvert\) reaches the ledger’s provisional 10-percentage-point effect; within-generator contrasts retain the association. [SPEC] |
| Rubric mismatch | Disagreement concentrates on proofs treated differently by the two validity definitions; a compatible endpoint materially changes the apparent error contrast. No magnitude is presently justified. [SPEC] |
| Source-generator composition | The pooled length contrast attenuates within source-generator strata; sparse overlap may prevent discrimination. [SPEC] |
| Practically length-invariant false acceptance | The absolute contrast is below five percentage points, with its 95% interval contained within ±eight percentage points—the existing provisional falsification criterion. [OBS:knowledge/claims.jsonl] |

**Power gate.** Before inferential analysis, Claude must compute the minimum detectable effect (MDE) for the paired length contrast using problem-clustered resampling and the corresponding cluster-level variance:
\[
\mathrm{MDE}\approx 2.80\,s_D/\sqrt n.
\]
Here \(n\) counts independent problems, not proofs. Unequal stratum sizes and missing strata must enter the estimator and bootstrap. The ledger’s approximate proof-count calculation does not certify this clustered design. If the MDE exceeds the provisional 10-percentage-point effect, retain a descriptive audit and redesign the inferential comparison. [INFER]

**Known-answer sanity check.** Claude should use synthetic records with planted length-independent errors, planted length-dependent errors, and known missing verdicts. The pipeline must recover the planted estimands, preserve the missing category, and reject conflicting duplicate identifiers. This tests accounting and estimation, not mathematical grading ability. [INFER]

**Estimated resources.** Zero additional GPU-hours if compatible human labels and stored verdicts are available. CPU work and any necessary expert review have unmeasured costs; absent rubric provenance makes the intended calibration infeasible until resolved. [SPEC]

**Consequences and next stage.** A reliable length contrast would motivate confirmatory testing of C-0111; a sufficiently precise near-zero contrast would count against its narrow false-accept prediction. Neither result resolves C-0110’s broader accounting and distribution-shift alternatives. Pilot findings leave claim statuses unchanged; proceed to S2 with the calibrated endpoint, or remain in S1 if endpoint compatibility is unresolved. [INFER]

## 2. Fresh eight-attempt screen of two-attempt opportunity

**Targets:** C-0109 (little opportunity from two unchanged independent attempts) and C-0102 (the underlying proof-generation question). C-0110 and C-0111 remain measurement threats.

### Smallest setup and measurements

Use one frozen gpt-oss-120b generation configuration on a predeclared sample of hard proof problems. A provisional design is **100 problems with eight independent attempts each**, conditional on power and throughput calibration. Select problems without inspecting generated success, retain dataset strata, and draw every attempt from a fresh session with an independently assigned seed. [SPEC]

Submit each attempt as generated. Do not rank proofs, ask for self-evaluation, or feed offline grading into subsequent attempts. The empirical baseline is single-attempt accuracy and cost, averaged across the repeated draws; eight-attempt any-valid coverage is diagnostic only. [INFER]

Record prompts, model revision, sampling settings, complete outputs, thinking and final-output token counts, available token log probabilities, finish reasons, context limits, retries, execution lineage, and failure kinds. Freeze a probability-sampled expert-adjudication subset covering grader agreement as well as disagreement; disagreement-only adjudication cannot estimate population grading bias. [INFER]

### Mathematical discriminator

Let \(Y_{ij}\) denote validity of attempt \(j\) on problem \(i\), and assume attempts are independent with success probability \(p_i\). With \(k=8\) and \(S_i=\sum_jY_{ij}\), define
\[
\widehat q_i=\frac{S_i(k-S_i)}{k(k-1)}.
\]
Then \(E[\widehat q_i]=p_i(1-p_i)\), so averaging across problems estimates the two-attempt opportunity \(q=E_i[p_i(1-p_i)]\) without fitting a latent difficulty distribution. [INFER]

For a symmetric selector with constant within-discordant-pair accuracy \(r\), the accuracy gain over one attempt is \(100q(2r-1)\) percentage points, before additional cost. This is a restricted model identity, not an implementable selector or a bound on training and changed generation distributions. [INFER]

### Competing predictions

| Explanation | Discriminating prediction |
|---|---|
| Restricted low-opportunity hypothesis | Adjudication-adjusted \(q\leq0.04\), using the ledger’s provisional threshold. [OBS:knowledge/claims.jsonl] |
| Substantial two-attempt opportunity | Estimated \(q\geq0.08\), with a problem-clustered lower confidence bound above 0.04. This contradicts the registered low-opportunity prediction. [OBS:knowledge/claims.jsonl] |
| Grading creates apparent opportunity | Grader-based and adjudication-adjusted opportunity estimates differ materially; uncertainty in adjudication can prevent deciding between the preceding alternatives. [SPEC] |

Do not make beta-binomial shape fitting or the fraction of mixed problems a primary gate. Neither is equivalent to the directly estimated opportunity, and eight draws cannot establish a population atom of unsolvable problems. [INFER]

### Power, controls and cost

Before the main screen, Claude should compute the MDE for \(q\) using independent calibration evidence and a problem-clustered bootstrap, targeting the separation between the provisional low- and high-opportunity values. Label uncertainty must also be propagated. A ten-row operational dry run can establish logging and throughput, but cannot by itself reliably certify between-problem variance. If adequate calibration is unavailable, run only a separately identified calibration study, not an allegedly powered hypothesis test. [INFER]

The known-answer test should use synthetic independent Bernoulli attempts with specified problem-level probabilities. It must recover \(E[p_i(1-p_i)]\); deliberately duplicated session lineages must fail the independence check. [INFER]

Report accuracy, fully charged thousands of tokens \(K\), and
\[
U=100\,\mathrm{accuracy}-0.5K.
\]
Also report active-parameter-weighted tokens. Charge retries and discarded generation to deployment cost; report offline grading separately as research cost. Do not compare historical judging-only costs with full generation costs. [INFER]

**Estimated resources.** The previous synthesis proposed four to eight GPU-hours, explicitly without measured throughput. Retain that only as a speculative planning envelope, with a maximum of 16 GPU-hours for this experiment including calibration and offline grading. Launch requires a dry-run projection that fits the envelope and an adequate power calculation; otherwise redesign before the main run. [OBS:prev/synthesis.md] [SPEC]

**Consequences and next stage.** High opportunity would justify S2 gap analysis for this proof population, without establishing that any no-check signal captures it. Low opportunity would narrow only the unchanged two-attempt model. Wide intervals mean **imprecise**; failed execution or unavailable trustworthy labels mean **infeasible**. Pilot results do not promote or refute ledger claims. [INFER]

## Why the top proposal beats the others

The grading audit can resolve an identifiable measurement ambiguity without new generation: the stored implementation already exposes incompatible acceptance language. A capability screen would otherwise risk measuring grader behavior as proof variability. The audit’s limitation is equally important: calibration on other generators cannot certify grading on fresh gpt-oss-120b proofs, so the second proposal still needs its own adjudicated sample. [OBS:~/SJ/POSTECH/nlp/host/proof/opc_sel.py] [INFER]