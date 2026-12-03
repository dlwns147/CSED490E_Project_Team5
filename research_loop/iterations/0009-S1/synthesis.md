I reviewed both candidates, both blind reviews, the project ledger, and the previous synthesis. The shared conclusion is that detecting wrong answers is insufficient: a checker must identify errors that another attempt can repair, after charging every triggered retry. The reviews disagree about whether to inspect existing checks first or generate new checkers; neither proposal currently supplies a numerical power gate sufficient for execution. [OBS:candidates/A.md] [OBS:candidates/B.md] [OBS:reviews/R1.md] [OBS:reviews/R2.md]

## 1. Convergent

Both candidates address the gap between **hindsight opportunity** and **realizable checker utility**. C-0042 (recorded hindsight opportunity), supported by E-0035 (the stored hindsight-headroom experiment), does not establish that an available signal can capture that opportunity. C-0054 (within-pair trace discrimination), supported by E-0040 (the stored trace-signal experiment), establishes discrimination for particular signals and populations, not the absence of useful information in every free trace signal. [OBS:knowledge/claims.jsonl]

Both candidates support auditing correctness, specification validity, execution evidence, and token accounting before attributing gains to checking. They also distinguish visible failures from silent errors: wrong answers that were submitted normally and appear supported by the attempt’s own execution. Missing or truncated evidence must not become evidence that no check occurred. [OBS:candidates/A.md] [OBS:candidates/B.md]

The common exact accounting model is

\[
G=E[F\{100(Y_b-Y_a)-c_b\}]-E[C_v],
\]

where \(Y_a,Y_b\) indicate correctness, \(F\) is the first attempt’s checker flag, \(c_b\) is the retry’s token cost in utility units, and \(C_v\) is any additional checker cost. Utility is \(U=100\,accuracy-0.5\,ktok\), with \(ktok\) denoting thousands of tokens. [INFER]

B’s decomposition makes the required dependence explicit:

\[
G=100p_{01}t_{01}-100p_{10}f_{10}-E[Fc_b]-E[C_v],
\]

where \(p_{01}=P(Y_a=0,Y_b=1)\), \(t_{01}=P(F=1\mid Y_a=0,Y_b=1)\), \(p_{10}=P(Y_a=1,Y_b=0)\), and \(f_{10}=P(F=1\mid Y_a=1,Y_b=0)\). Ordinary true-positive rate cannot replace rescue-specific sensitivity \(t_{01}\) without additional assumptions. [INFER]

No new experimental result, method superiority, or claim-status promotion follows from this synthesis. [INFER]

## 2. Divergent

### A — retained as a deferred fresh-checker pilot

A proposes generating executable small-instance or property checks for stored answers, measuring false-positive and true-positive rates separately for visible and silent errors. This directly examines the newly generated checker requested in the project history, whereas the existing detector examined by B measures a different signal. [OBS:candidates/A.md] [OBS:reviews/R2.md]

Retain the following requirements for **CHECK-PILOT**, the deferred fresh-checker experiment:

- Start with Euler; extend to MathConstruct only after the staged feasibility review. The proposed checkable-fraction gate is 50%, a design threshold rather than an observed result. [OBS:reviews/R2.md]
- Require a zero-GPU count of silent wrong attempts and a cluster-aware power calculation before spending GPU time. Additional seeds do not automatically increase the number of independent source problems. [OBS:reviews/R1.md] [OBS:reviews/R2.md]
- Preserve the planted known-answer test: 20 synthetic Euler-style problems, ten correct answers and ten off-by-one answers, requiring true-positive rate at least 0.9 and false-positive rate at most 0.1. These are proposed control sizes and thresholds. [OBS:candidates/A.md]
- Freeze the break-even threshold before checker generation, using the corrected rescue, harm, and full-cost equation. The original ordinary-TPR threshold is not retained. [INFER]
- Keep the MathConstruct grader inaccessible to the generated checker to prevent oracle leakage. [OBS:candidates/A.md]
- Preserve answer-perturbation controls as tests of sensitivity to the specified perturbation. A fixed perturbation operator is still needed for each MathConstruct answer type; these controls do not identify shared misconceptions or establish natural-error detection. [OBS:reviews/R1.md] [OBS:reviews/R2.md]

The candidate estimates 4–6 GPU-hours with an 8 GPU-hour cap, but the workload and generation protocol remain unresolved; these are planning estimates, not measured costs. [OBS:candidates/A.md] [SPEC]

### A — retained evaluation audit

A proposes a blinded random audit of 40 discordant and 40 concordant pairs per family, with ten planted grader-error controls. This targets C-0048 (grading or cost defects that distort apparent opportunity). Preserve it as a separate audit design, not as an automatically appended workload for the minimal experiment. Correcting defects can increase or decrease rescue mass; all affected quantities must be recomputed. [OBS:candidates/A.md] [OBS:reviews/R1.md]

### B — retained stored-check diagnostic

B proposes inspecting the existing CHECK-GATE detector on the stored MathConstruct OWN-EF solver recipe: 276 instances and seeds 1–12. These are the candidate’s specified panel dimensions, not newly counted records. Its main contribution is measuring whether flags identify profitable recoveries rather than wrongness alone. [OBS:candidates/B.md]

The reviews report that the detector searches execution-output text, including exception text, and originated on a different selected panel. They do not establish that the proposed panel contains compatible, complete `codes` and `outs` fields. Availability is therefore a prerequisite, not an assumption. [OBS:reviews/R1.md] [OBS:reviews/R2.md]

This is a narrow sub-test related to C-0035 (free-trace conversion), which remains parked: it neither evaluates held-out performance across two families nor compares against every strongest supported baseline. Furthermore, checks exist only where the solver chose to perform them. Every outcome therefore concerns the stored, endogenously selected checking behavior, not a universally applied fresh checker. [INFER]

## 3. Conflicts

| Conflict | Positions preserved | Cheapest resolving action and cost |
|---|---|---|
| Which experiment comes first? | A and R2 favor fresh checker generation; B and R1 favor stored-check recovery accounting. [OBS:candidates/A.md] [OBS:candidates/B.md] [OBS:reviews/R1.md] [OBS:reviews/R2.md] | Claude first verifies trace availability, lineage, and cost fields on the proposed stored panel. Zero GPU; included in B’s proposed four CPU-hour processing cap. This resolves feasibility, not whether the legacy signal substitutes for a fresh checker. [INFER] |
| Is A’s reduced gain model usable? | R1 calls its omissions fatal; R2 treats rescue-specific sensitivity as a repair. [OBS:reviews/R1.md] [OBS:reviews/R2.md] | Execute synthetic tables with identical ordinary sensitivity but different rescue-specific sensitivity and retry costs. Zero GPU, within the same CPU cap. Until then, retain the exact identity only. [INFER] |
| Do perturbations identify shared misconceptions? | A proposes estimating a solver/checker correlation; R1 rejects identification, while R2 retains the control’s answer-sensitivity value. [OBS:candidates/A.md] [OBS:reviews/R1.md] [OBS:reviews/R2.md] | First review an explicit joint-error model and an independent-checker reference. This requires no GPU; a reliable duration is not supplied. Perturbation measurements alone cannot resolve the causal interpretation. [INFER] |
| Does this iteration satisfy the requested method PoC? | Both candidates provide diagnostics, while the supplied project history requests a fresh execution-checker method against measured baselines. [OBS:candidates/A.md] [OBS:candidates/B.md] [OBS:process/directives.md] | Preserve the diagnostic scope rather than relabel it a method result. A method registration still requires the fresh-checker protocol, matched baselines, complete costs, and computed power; its cost is not established. [INFER] |

## 4. Dropped or deferred

| Item | Disposition and reason |
|---|---|
| A’s simplified gain equation and original break-even threshold | Dropped because retry costs on flagged wrong answers are omitted and ordinary sensitivity is substituted for rescue-specific sensitivity. R1 identifies a fatal accounting flaw; R2 also requests the dependence correction. [OBS:reviews/R1.md] [OBS:reviews/R2.md] |
| Estimating shared-misconception correlation or killing the checker family from low silent discrimination | Dropped because the proposed observations do not identify that mechanism. No graveyard entry follows. [OBS:reviews/R1.md] |
| Unweighted acquisition ceiling and its claimed ordering against a difficulty oracle | Dropped. The finite-partition quantity requires cell probabilities: \(A_Z=\sum_zP(z)(E[V\mid z])_+\). The asserted ordering against a latent-difficulty gate is unsupported. [OBS:reviews/R1.md] |
| A’s leave-pair-out difficulty-quintile diagnostic | Deferred, specifically because the remaining seeds provide a noisy difficulty estimate, and the proposal does not specify a calibrated curvature test or its power. The intended discriminator—an inverted-U rescue pattern under C-0046 (difficulty-dependent acquisition value), versus insufficient pre-payment information under C-0047—remains a later diagnostic. A monotone empirical plot alone will not trigger refutation. [OBS:candidates/A.md] [OBS:reviews/R1.md] [INFER] |
| A’s acquisition-partition accounting as new science | Deferred as an extension or job-wrapped rerun of C-0055 (restricted checker and acquisition-ceiling accounting). R2 explicitly notes its overlap with E-0042 (the accounting run recorded as infeasible as run). That earlier failure is not scientific falsification. [OBS:reviews/R2.md] [OBS:process/directives.md] |
| Immediate fresh-checker execution | Deferred because generation limits, verdict extraction, retry pairing, control workload, and numerical power remain unspecified. Its surviving controls are retained above. [OBS:reviews/R1.md] [OBS:reviews/R2.md] |
| ASC-2 described as two-attempt plurality | Dropped. The reviewed implementation stops after two agreeing nonempty answers; otherwise it buys a third attempt and returns the last available nonempty answer. [OBS:reviews/R1.md] |
| MathConstraint PHP substituted for a MathConstruct baseline | Dropped because the populations differ. PHP means Progressive-Hint Prompting; a compatible measured baseline remains necessary for a later method claim. [OBS:reviews/R1.md] |

G-0012 (the G1 proof resource ladder) remains in the graveyard; no supplied evidence meets its revival condition. No proof experiment is added. Neither review alleges fabricated citations. [OBS:knowledge/graveyard.jsonl] [OBS:reviews/R1.md] [OBS:reviews/R2.md]

## 5. Ranked shortlist

1. **Stored CHECK-GATE recovery diagnostic, beginning with feasibility and power preparation.** It has the lowest proposed GPU cost and directly evaluates the missing rescue–harm–cost relationship; the preference over fresh checking remains disputed. [INFER]
2. **Fresh CHECK-PILOT, staged on Euler first.** It directly measures the intended new checker, but requires the retained controls, a frozen protocol, and a numerical power gate before generation. [INFER]
3. **Blinded concordant-versus-discordant validity audit.** It protects interpretation of rescue estimates; its broader population comparison requires its own inferential specification. [INFER]

The first proposal ranks highest for immediate preparation because it can establish whether existing evidence supports a recoverability analysis without purchasing new generations. It cannot settle the value of a newly generated checker or fulfill the method-paper objective by itself. [INFER]

## 6. Knowledge updates

Add C-0056 (stored-check recovery accounting) as an **open question**. Unlike C-0055, which concerns restricted homogeneous-checker quantities and oracle acquisition ceilings, this question evaluates the realized joint flag–correctness–cost distribution of a particular existing detector. C-0055 is therefore a parent, not a replaced question. [INFER]

```claims-jsonl
{"op":"add","id":"C-0056","kind":"question","statement":"On stored MathConstruct OWN-EF attempts covering 276 instances and seeds 1–12, does the frozen CHECK-GATE failure detector identify replacement opportunities exceeding 2.0 utility units over retaining the first attempt, where U = 100*accuracy - 0.5*thousands of tokens and every incurred stage is charged?","status":"open","evidence":[{"type":"log","ref":"candidates/A.md"},{"type":"log","ref":"candidates/B.md"},{"type":"log","ref":"reviews/R1.md"},{"type":"log","ref":"reviews/R2.md"}],"parents":["C-0035","C-0042","C-0046","C-0047","C-0048","C-0050","C-0055"],"predictions":["For a frozen flag F and stored correctness pair (Ya,Yb), exact incremental utility equals 100*E[F*(1-Ya)*Yb] - 100*E[F*Ya*(1-Yb)] - E[F*cb], with any additional checker cost subtracted separately.","After validity and power gates pass, a paired source-clustered 95% confidence interval wholly above 2.0 U establishes useful retrospective replacement utility only for the frozen detector and stored panel; an interval wholly below 2.0 U excludes that threshold only within the same scope."],"falsified_by":"This open question is resolved by a valid powered interval relative to 2.0 U; an interval touching the threshold is imprecise, and missing traces, unreconciled costs or failed controls make the relevant endpoint infeasible. Every outcome concerns checks selected by the original solver and cannot establish performance of a newly generated checker or a population-wide method.","source":"both"}
```

No existing hypothesis is promoted, refuted, or revived. No reference or graveyard block is warranted. [INFER]

~~~prereg
# Preregistration — Stored CHECK-GATE recovery diagnostic

Status: draft; not lockable until the numerical power fields and manifest below are completed. Claude implements and measures; Codex reviews. No experiment ID is invented. [INFER]

- Type: diagnostic.
- Target claims: C-0056 (stored-check recovery accounting), with relevance to C-0035 (free-trace conversion), C-0046 (difficulty-dependent acquisition value), C-0047 (pre-payment information), C-0048 (evaluation defects), and C-0055 (restricted checker accounting).
- Question: Does the existing executed-check text flag identify profitable replacement opportunities on the frozen MathConstruct panel? [INFER]

## Hypotheses under test & predictions

Let R = 100*p01*t01, H = 100*p10*f10, and C = E[F*cb]. The exact recorded-panel contrast is G = R-H-C, with additional checker costs subtracted if incurred. [INFER]

| Explanation | Predicted outcome if applicable | Contrary evidence |
|---|---|---|
| Flags identify recoverable errors | Rescue-specific flags yield R > H+C+2.0 U. | A powered upper confidence limit for G below 2.0 U excludes useful conversion by this detector. |
| Flags identify persistent errors, damaging replacements, or costly retries | Ordinary wrongness detection can be positive while R < H+C+2.0 U. | A powered lower confidence limit above 2.0 U contradicts insufficient net value on this panel. |
| Flags reflect incomplete or irrelevant execution evidence | Validation shows flags concern exceptions, incomplete logs, or an object different from the final answer. | Valid final-object evidence weakens that explanation for the audited records, without certifying every record. |

These explanations can coexist. They are scoped alternatives, not identified causal mechanisms. All outcomes concern checking selected by the original solver; they do not estimate the effect of requiring every attempt to generate a checker. [INFER]

## Design

- Manipulated variable: none on real attempts; synthetic controls manipulate flags, transitions and costs.
- Controlled variables: frozen detector semantics, row population, seed ordering, grading, normalization, cost convention and source clustering.
- Model/data: stored MathConstruct OWN-EF solver-recipe attempts, 276 instances, seeds 1–12, as specified by the candidates. Model and recipe identifiers must be verified from execution metadata rather than assumed.
- Seeds: all twelve specified stored seeds; they are not twelve independent population replications. [OBS:candidates/B.md] [INFER]

### Manifest and implementation

Proposed entry point: `poc/check_recovery_diag.py` under the project root. Reuse the reviewed `poc/headroom.py` loader conventions and files `tirsubf_OWN_mcong_medium_s{seed}.jsonl`. Before locking, resolve and hash every input, task-ID list, dependency, grading version and unique instance/seed key. [INFER]

Freeze a side-effect-free copy of the existing `host/collab/data/checkgate.py` detector and verify output equivalence on synthetic cases. Do not import its unrelated selected-panel analysis. [OBS:reviews/R1.md] [INFER]

Verify that the target rows carry compatible code/output records: the detector originated on a different panel. Missing or mismatched evidence is unavailable, not NO-CHECK. Preserve PASS, FAIL and NO-CHECK as distinct operational outputs. [OBS:reviews/R2.md] [INFER]

Average all ordered distinct seed pairs within each instance, then average instances. Resample source-problem clusters identified by the prefix before `__`, preserving associated instances and seeds. Verify execution lineage; distinct seed numbers alone do not establish independent retries. [INFER]

### Fixed comparators

Primary: retain the first attempt, termed ONE. The replacement counterfactual returns the second attempt only when the first attempt is flagged FAIL and charges that retry. [INFER]

Secondary: ASC-2, which stops after two agreeing nonempty answers, otherwise purchases the third and follows the existing return rule. Average over all ordered distinct seed triples; evaluate the replacement counterfactual on each triple’s first two entries. This preserves the primary pair weighting while fixing the third-attempt ambiguity. [INFER]

No MathConstraint PHP result substitutes for a MathConstruct comparator. This diagnostic cannot establish superiority over the strongest measured method baseline. [OBS:reviews/R1.md] [INFER]

### Validity audit

For flagged rescues, flagged harms and unflagged discordances, select up to ten source problems per stratum by ascending SHA-256 of `check-recovery-v1|stratum|source_id`. Within a source, use the lexicographically first eligible instance/seed pair. These are fixed proposed sampling rules, not observed counts. [INFER]

Claude reviews statements, final answers and grading with flags hidden, then checks whether execution evidence concerns the submitted object. Correct systematic defects across their affected scope before interpreting results. A clean small sample does not certify population validity. [INFER]

### Known-answer / sanity tests

1. Enumerated flags, correctness transitions and costs must reproduce direct utility differences through the rescue-minus-harm-minus-cost identity.
2. Two synthetic populations with identical ordinary true-positive and false-positive rates but different rescue-specific flag rates must produce the different utilities predicted by the identity.
3. Explicit rejection, successful checking, exceptions, absent checks, truncation, and checks preceding a changed answer must preserve operational output separately from semantic validity. [INFER]

## Metrics

Primary: paired mean G in U relative to ONE. [INFER]

Secondary: accuracy, thousands of tokens, utility for each comparator, rescue contribution, harm contribution, retry cost, ordinary and transition-specific flag rates, and the ASC-2 contrast. Undefined conditional rates remain undefined. [INFER]

Record finish reasons, truncation, execution lineage, check/submission ordering and logit availability. Do not infer confidence from normal completion. [INFER]

Reconcile all incurred stage costs, including failed work and embedded checking. If only `out_tokens` are recoverable, label results recorded-output-token utility and retain zero-token/error-row sensitivity analyses; the full-cost endpoint remains infeasible. Do not assume embedded checks are fully charged without evidence. [OBS:reviews/R1.md] [INFER]

## Inference and pre-execution power gate

Use 20,000 paired source-cluster bootstrap resamples, fixed random seed 20261202, and a two-sided 95% percentile interval for the primary mean. Resampled cluster multiplicities retain the instance-weighted estimand. Secondary contrasts are descriptive and cannot trigger independent success claims. [INFER]

Required before locking:
- Verified source-cluster count and input manifest.
- Endpoint-specific variance or bootstrap standard-error estimate, with its provenance.
- An independently justified plausible planning gain G_plan.
- Numerical MDE = 2.80*SE_cluster, equivalently 2.80*s_D/sqrt(n) under the appropriate cluster representation.
- A recorded decision that G_plan > 2.0 U and MDE does not exceed G_plan-2.0 U. [INFER]

These numbers are not supplied in the reviewed material. A Claude-run preparatory stored-row analysis must be separately recorded; it does not become a confirmatory result or retroactively satisfy a pre-run gate. If the margin cannot be justified or detected, redesign rather than execute the inferential diagnostic. [INFER]

## Decision rule (outcome → next action)

| Outcome | Interpretation | Claim status change | Next stage |
|---|---|---|---|
| Validity and power gates pass; lower limit > 2.0 U | Useful retrospective utility for this frozen detector on this panel. | Add an audited scoped observation; leave broad conversion hypotheses unchanged. | S2 gap review. |
| Validity and power gates pass; upper limit < 2.0 U | The specified useful-effect threshold is excluded for this detector and panel. | Add a scoped negative observation; do not kill fresh checkers. | S2 gap review. |
| Interval touches 2.0 U or precision is inadequate | Imprecise. | No broad support/refutation. | S1 redesign. |
| Required records, costs, controls or audit evidence fail | Relevant endpoint infeasible. | Record feasibility failure, not scientific falsification. | S1 instrument repair. |

Every row is limited to the solver-selected existing checks and the stored panel. No outcome automatically authorizes a paid fresh-checker PoC. [INFER]

## Budget

- Max GPU-hours: 0.
- Max processing CPU-hours: 4, excluding manual review, following B’s proposed cap.
- Max wall-clock: proposed 8 hours including manual review; stop at the cap and report unfinished work.
- These are design caps, not measured runtimes. [OBS:candidates/B.md] [SPEC]

## Pseudocode

```text
Claude completes separately recorded feasibility and power preparation.
If required numerical fields or manifest are absent:
    do not lock or execute the inferential diagnostic.

Freeze registration and implementation hashes.
Run through python -m rloop job using its verified interface.
Retain jobs.jsonl entries with t, cmd, rc, secs and log location.

Validate manifest, costs, lineage and detector equivalence.
Run synthetic controls.
Join trace evidence without imputing missing checks.
Perform the fixed blinded validity audit.
Compute ordered-pair accounting and ordered-triple ASC-2 comparison.
Bootstrap source clusters using the frozen seed and interval rule.
Report scoped accuracy, tokens, utility, decomposition and limitations.
Retain all audit evidence and execution artifacts under results/.
```
~~~

~~~brief
**What changed.** Checker evaluation now distinguishes detecting wrong answers from detecting errors that a retry can repair, while charging every triggered retry.

**Question.** Can an execution-check signal convert existing hindsight opportunity into useful accuracy and token savings?

**Result.** The leading preparation is a zero-GPU analysis of existing checks on stored MathConstruct attempts. Fresh checker generation remains a separate, deferred pilot. Neither design yet has the numerical power calculation needed for execution.

**Why we think so.** Audited E-0035 (the stored hindsight-headroom experiment) establishes recorded opportunity, not an achievable method. The new rescue–harm–cost distinction is mathematical reasoning; no new experiment was run.

**What would prove it wrong.** A validated, sufficiently precise upper confidence limit below 2.0 utility units over keeping the first attempt would exclude useful conversion by the frozen existing detector on this panel. It would not exclude fresh checkers.

**Disagreements.** One review favors existing-check analysis; the other favors generating new checks. Existing checks were selected by the original solver and may not represent a checker applied to every answer.

**Next.** Claude should verify trace availability, costs, execution lineage and power. The proposed diagnostic uses zero GPU-hours, at most four processing CPU-hours and eight elapsed hours. We do not know yet whether it is executable or adequately powered; those checks are the cheapest way to find out.
~~~

~~~research-md
# Execution checking for mathematical reasoning — research overview

## Problem

The project seeks inference-time methods for mathematical computation and formal proof that improve accuracy while paying for their token use. Utility is U = 100 × accuracy − 0.5 × thousands of tokens, including every incurred stage.

A successful method must outperform strong measured baselines with audited, preregistered evidence. Diagnostics serve that goal; an analysis-only paper is not the intended endpoint.

## What is established

C-0042 (recorded hindsight opportunity), supported by audited E-0035 (the stored hindsight-headroom experiment), establishes opportunity above the registered 2.0-utility threshold on its specified stored comparisons. The result uses recorded labels and tokens. It does not establish an implementable selector or stopping rule.

C-0054 (within-pair trace discrimination), supported by audited E-0040 (the stored trace-signal experiment), establishes useful discrimination by shorter attempts on its MathConstruct comparison. It does not establish that every free signal fails or that acquiring another attempt pays for itself.

C-0031 (corrected OR baseline comparison), supported by audited E-0026 (the gold-independent reader evaluation), does not establish a utility advantage for Progressive-Hint Prompting. Evaluation validity and complete cost accounting remain central constraints.

C-0022 (selected single-hole proof repair), supported by audited E-0022 (the development proof-repair experiment), did not produce accepted whole proofs under its recorded budget. Conditional intermediate certificates must not be treated as unconditional proofs.

## Current hypotheses

C-0046 (difficulty-dependent acquisition value) models when buying another attempt pays under conditional independence, symmetric selection accuracy and specified costs. A later leave-pair-out difficulty diagnostic must account for noisy difficulty estimates and have a calibrated test before a monotone plot can refute the model.

C-0047 (information arriving too late) proposes that useful terminal information may be unavailable when deciding whether to buy another attempt. A restricted finite-partition ceiling can test only the information represented by that partition.

C-0048 (evaluation defects) proposes that grading and cost errors distort apparent opportunity. Blinded audits and recomputation after systematic corrections are necessary before attributing gains.

C-0050 (censored provenance) proposes that truncated execution logs hide genuine output support. Complete evidence is needed to distinguish unsupported answers from missing logs.

C-0051 (execution-state confounding) and C-0053 (confident shortcut errors) remain live explanations requiring appropriately matched records. Seed identifiers alone do not establish independent replications or comparable execution states.

C-0055 (restricted checker accounting) remains an open question about homogeneous-checker quantities and acquisition ceilings. E-0042 (the attempted accounting run) is recorded as infeasible as run because execution and audit evidence could not be recovered.

C-0056 (stored-check recovery accounting) is the proposed narrower question: whether an existing check-failure detector identifies profitable replacements. Its exact accounting includes successful rescues, damage from replacing correct answers, and all triggered retry costs. This is reasoning only, not a measured finding.

## Tried and dropped

The graveyard retains unsuccessful reduction menus, runtime extensions, construction interventions, constraint compilation, hint-based approaches, proof-refutation gates, donor-lemma recombination, single-hole repair and numerical-root hints, each with a specific revival condition.

The G1 resource ladder remains parked after repeated instrument and budget failures; it was not scientifically falsified. Provenance-gated prompting remains inconclusive at the required useful-effect scale. Zero-inflated failure models were not distinguishable from the alternative under the corrected registered analysis.

No revival condition is established in this iteration.

## Open questions and next step

We do not know whether the stored MathConstruct panel contains complete compatible checking traces, reconciled costs and sufficient precision. The cheapest next action is a recorded zero-GPU feasibility and power assessment.

The proposed diagnostic concerns checks the solver chose to perform. Even a positive result would not demonstrate a fresh checker applied to every answer, prospective retry performance, or superiority over the strongest measured baseline.

A later fresh-checker pilot must preserve planted-answer controls, answer-sensitivity checks, grader isolation, rescue-specific accounting and a numerical power gate. The two reviews disagree about its priority relative to stored-check analysis; that disagreement remains unresolved.
~~~