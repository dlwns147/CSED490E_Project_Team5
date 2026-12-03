I reviewed both proposals, both blind reviews, and the supplied project history. The shared conclusion is that checker evaluation must measure **profitable recoveries**, including harmful replacements and every retry cost, rather than wrongness detection alone. [OBS:candidates/A.md] [OBS:candidates/B.md] [INFER] The reviewers disagree about whether fresh checker generation or stored-signal analysis should come first; neither proposal currently supplies the numerical power gate needed for execution. [OBS:reviews/R1.md] [OBS:reviews/R2.md]

## 1. Convergent

Both candidates address the gap between hindsight opportunity and an observable signal that can exploit it. C-0042 (stored hindsight headroom) establishes opportunity under recorded labels and tokens, not an achievable checker gain. C-0046 (selection benefit versus acquisition cost) and C-0047 (insufficient information before purchasing another attempt) remain hypotheses. [OBS:knowledge/claims.jsonl]

Both retain an exact replacement-accounting model. Let \(Y_1,Y_2\) denote first- and second-attempt correctness, \(F\) indicate a checker flag that triggers replacement, \(c_2=0.5\,\mathrm{ktok}_2\) denote retry cost, and \(C_v\) denote additional checker cost; \(\mathrm{ktok}\) means thousands of tokens. Then the utility gain over retaining the first attempt is: [OBS:candidates/A.md] [OBS:candidates/B.md] [INFER]

\[
G=E[F\{100(Y_2-Y_1)-c_2\}]-E[C_v].
\]

Writing \(p_{01}=P(Y_1=0,Y_2=1)\), \(p_{10}=P(Y_1=1,Y_2=0)\), \(t_{01}=P(F=1\mid Y_1=0,Y_2=1)\), and \(f_{10}=P(F=1\mid Y_1=1,Y_2=0)\) gives: [INFER]

\[
G=100p_{01}t_{01}-100p_{10}f_{10}-E[Fc_2]-E[C_v].
\]

Ordinary true-positive rate, \(P(F=1\mid Y_1=0)\), does not identify \(t_{01}\): a checker may preferentially detect errors another attempt also fails to solve. Both reviews retain this correction. [OBS:reviews/R1.md] [OBS:reviews/R2.md]

Both candidates require evaluation checks before interpreting gains: validate correctness, specifications, execution evidence, and whether a check concerns the submitted answer. Accuracy, tokens, utility, finish reasons, truncation, and missing trace information must remain separate outputs. [OBS:candidates/A.md] [OBS:candidates/B.md]

E-0042 (the previous stored-row accounting run) is recorded as infeasible as run because execution and audit evidence could not be recovered; its descriptive numbers cannot supply new confirmatory evidence. [OBS:process/directives.md]

## 2. Divergent

### A — fresh-checker pilot and instrument controls

Retain CHECK-PILOT, the proposed generation of small-instance brute-force or property checks for stored answers, as a deferred diagnostic. It directly measures a newly generated checker, whereas a detector over voluntary checks inside old sessions measures a different intervention. Its proposed Euler population is 170 first attempts; its MathConstruct population is 276 first attempts. These are proposed workloads, not measurements from this synthesis. [OBS:candidates/A.md] [OBS:reviews/R2.md]

Retain separate reporting for visible failures and “silent” wrong answers: answers submitted normally with recorded execution support but graded wrong. Recorded support may be censored, so unavailable or truncated evidence cannot establish genuine absence of support. [OBS:candidates/A.md] [OBS:knowledge/claims.jsonl]

Retain answer perturbation as an **instrument-sensitivity control**. Comparing a correct answer with an artificially corrupted answer can show sensitivity to that corruption; it cannot by itself establish detection of natural mathematical errors or identify solver–checker error correlation. MathConstruct needs answer-type-specific perturbation operators before this control is executable. [OBS:reviews/R1.md] [OBS:reviews/R2.md]

Retain A’s blinded, random concordant-versus-discordant grading audit as a separate candidate validity study. Its proposed sample is 40 pairs of each type per family, with planted grading errors. Corrections may increase or decrease estimated rescue mass; the utility must be recomputed rather than assumed to decline. [OBS:candidates/A.md] [OBS:reviews/R1.md]

### B — stored checker failures and recovery-specific accounting

Retain the zero-GPU diagnostic of the unchanged CHECK-GATE detector on the stored MathConstruct OWN-EF solver recipe, seeds 1–12. The candidate specifies 276 instances and source-problem clustering; the source-cluster count remains unverified here. [OBS:candidates/B.md] [OBS:reviews/R2.md]

The reviews report that CHECK-GATE uses output-text patterns, including exceptions, rather than a validated semantic verdict. They also report that its original panel differs from the proposed OWN-EF panel; availability of matching `codes` and `outs` records must therefore be checked before analysis. These are review-reported implementation properties, not newly inspected code findings in this synthesis. [OBS:reviews/R1.md] [OBS:reviews/R2.md]

Retain B’s synthetic dependence control: identical ordinary true-positive and false-positive rates can coexist with different rescue-specific flag rates and different utility. Also retain separate states for `PASS`, `FAIL`, `NO-CHECK`, and unavailable evidence. [OBS:candidates/B.md]

This diagnostic is a narrow sub-test relevant to C-0035 (conversion using free trace information), not a revival of that claim’s full held-out, multiple-family prediction. C-0035 remains parked. [OBS:knowledge/claims.jsonl] [OBS:reviews/R2.md] [INFER]

## 3. Conflicts

| Conflict | Positions retained | Cheapest resolving action and cost |
|---|---|---|
| Which diagnostic leads? | A and review R2 prefer fresh checker generation because it measures the intended intervention. B and review R1 prefer stored recovery accounting because it tests whether existing flags identify worthwhile retries. | Claude checks whether the proposed stored panel contains usable detector inputs and reconciled costs. Zero GPU; within B’s proposed four CPU-hour processing cap. Availability would establish feasibility, not equivalence to a fresh checker. [OBS:reviews/R1.md] [OBS:reviews/R2.md] |
| Is A’s reduced utility model repairable without changing its decision? | Review R1 calls the omitted retry cost and sensitivity substitution fatal; review R2 calls the conditional-independence issue fixable. | Run B’s synthetic accounting and dependence controls against both expressions. Zero GPU; no empirical checker calls. Do not use A’s reduced threshold pending that check. [OBS:reviews/R1.md] [OBS:reviews/R2.md] |
| Do perturbations identify shared misconceptions? | A proposes correlation-based conclusions; review R2 retains discriminatory value, while review R1 rejects identification of the correlation parameter. | Specify and test synthetic joint-error models with the same observed perturbation responses but different natural-error dependence. Zero GPU; analyst time unestimated. Retain only perturbation sensitivity until identification is established. [OBS:candidates/A.md] [OBS:reviews/R1.md] [OBS:reviews/R2.md] |
| Can either design pass a power gate? | A proposes counting silent errors and possibly adding seeds; B requests endpoint-specific clustered variance. Neither provides a numerical minimum detectable effect or an established plausible effect. | Claude performs a separately logged variance preflight after the instrument is frozen. Zero GPU for stored rows; a fresh checker endpoint additionally needs pilot evidence. Additional seeds are not additional independent problem clusters. [OBS:reviews/R1.md] [OBS:reviews/R2.md] |

The supplied history requests a method proof-of-concept, while both candidates submitted diagnostics. This synthesis preserves that mismatch: neither diagnostic is represented as a completed method comparison against Progressive-Hint Prompting (PHP) and ASC-2. [OBS:process/directives.md] [OBS:candidates/A.md] [OBS:candidates/B.md]

## 4. Dropped

| Item | Review reason and disposition |
|---|---|
| A’s factored break-even threshold | Review R1 identifies omitted retry costs on flagged wrong answers; both reviews identify the unsupported substitution of ordinary sensitivity for rescue-specific sensitivity. Remove the threshold; retain the exact identity. [OBS:reviews/R1.md] [OBS:reviews/R2.md] |
| Estimating shared-misconception correlation or killing checker methods from perturbation results | Review R1 finds the mechanism unidentifiable. Remove those ledger consequences; retain the bounded instrument control. [OBS:reviews/R1.md] |
| A’s unweighted acquisition ceiling and asserted ordering against a latent-difficulty gate | Review R1 identifies missing cell probabilities and an unsupported ordering. Defer the proposal; the population expression is \(\sum_zP(z)\max(0,E[V\mid z])\), without the asserted ordering. [OBS:reviews/R1.md] |
| Claim that tested trace results exclude all free signals | Review R1 identifies scope overreach. Retain conclusions only for tested signals and panels. [OBS:reviews/R1.md] |
| Description of ASC-2 as two-attempt plurality | Both B and review R1 report that the implementation stops after two agreeing nonempty answers and otherwise buys a third attempt. The third-attempt rule must be specified. [OBS:candidates/B.md] [OBS:reviews/R1.md] |
| Immediate execution of the full fresh-checker workload | Both reviews identify missing protocol details and power information; review R2 also flags workload size. Defer generation, preserving its proposed 4–6 GPU-hour estimate and eight GPU-hour cap as speculative planning figures. [OBS:reviews/R1.md] [OBS:reviews/R2.md] |
| Treating recorded output tokens as verified full cost | Review R1 requires cost reconciliation and sensitivity to error/zero-token rows. Missing costs preclude a full-utility claim. [OBS:reviews/R1.md] |
| Substitution of a MathConstraint PHP implementation for MathConstruct | B and review R1 identify a population mismatch. No such baseline substitution is retained. [OBS:candidates/B.md] [OBS:reviews/R1.md] |

Neither review alleges fabricated citations. No graveyard proposal is revived, including G-0012 (the unsuccessful proof-resource-ladder instrument); no supplied evidence establishes its revival condition. [OBS:reviews/R1.md] [OBS:reviews/R2.md] [OBS:knowledge/graveyard.jsonl]

## 5. Ranked shortlist

1. **Stored CHECK-GATE recovery diagnostic — provisional first.** It is the cheapest way to examine the shared recovery-specific accounting question, conditional on trace availability; review R2’s preference for fresh checking remains unresolved. Proposed cost: zero GPU and at most four CPU-hours of processing, excluding review. [OBS:candidates/B.md] [INFER]
2. **Fresh CHECK-PILOT — deferred.** It directly measures the intended generated checker, but needs a frozen protocol, controls, valid utility model, and numerical power gate. Review R2 recommends Euler first, with MathConstruct expansion conditional on feasibility. [OBS:reviews/R2.md]
3. **Random grading-validity audit — retained separately.** It addresses whether recorded correctness transitions are trustworthy, but cannot establish checker usefulness by itself. A estimates about two hours of labeling; that estimate is unverified. [OBS:candidates/A.md]

The provisional top proposal wins on immediate cost and the correctness of its accounting question, not on evidence that its legacy signal represents a fresh checker. Its advantage disappears if the necessary stored traces or costs are unavailable. [INFER]

## 6. Knowledge updates

Add one open question capturing the shared recovery-specific issue. No supported/refuted status changes, new literature entries, or graveyard entries are justified. C-0048 (evaluation and cost artifacts) remains hypothesized; C-0049 (visible-versus-silent trace limitation) remains parked. [OBS:knowledge/claims.jsonl] [INFER]

```claims-jsonl
{"op":"add","id":"C-0056","kind":"question","statement":"On a frozen computation panel, do execution-check flags identify wrong answers that another attempt repairs often enough to exceed 2.0 utility units over retaining the first attempt after charging harmful replacements, every triggered retry, and any additional checking?","status":"open","evidence":[{"type":"log","ref":"candidates/A.md"},{"type":"log","ref":"candidates/B.md"},{"type":"log","ref":"reviews/R1.md"},{"type":"log","ref":"reviews/R2.md"}],"parents":["C-0035","C-0042","C-0046","C-0047","C-0048"],"predictions":["For a frozen flag F, the incremental utility equals 100*P(Y1=0,Y2=1)*P(F=1|Y1=0,Y2=1)-100*P(Y1=1,Y2=0)*P(F=1|Y1=1,Y2=0)-E[F*c2]-E[Cv].","A validated, adequately powered lower confidence limit above 2.0 utility units establishes useful retrospective conversion only for the registered detector and panel; an upper limit below 2.0 excludes that threshold only within the same scope."],"falsified_by":"This open question is resolved only by audited scoped evidence; failed trace or cost validation is infeasible, insufficient power or an interval crossing 2.0 utility units is imprecise, and neither outcome falsifies execution-based checking generally.","source":"both"}
```

~~~prereg
# Preregistration — Stored CHECK-GATE recovery diagnostic

This is a preregistration draft for the provisional top proposal, not a declaration that execution gates have passed. Neither candidate supplies the required numerical power calculation or justified planning effect; those omissions prevent locking a confirmatory run. Claude performs implementation, preflight, labeling, and measurement; Codex reviews retained artifacts. [OBS:reviews/R1.md] [OBS:reviews/R2.md] [INFER]

- Type: diagnostic.
- Target claims: C-0056 (profitable recovery identification), C-0046 (benefit versus acquisition cost), C-0047 (information before acquisition), and C-0048 (evaluation/cost artifacts). C-0035 (free-trace conversion) is contextual and remains parked.
- Question: Does the unchanged stored CHECK-GATE signal identify replacements worth more than 2.0 utility units over retaining the first attempt, on the declared MathConstruct panel? [INFER]

## Hypotheses under test & predictions

Let p01 and p10 denote wrong-to-right and right-to-wrong transition probabilities; t01 and f10 are flag rates conditional on those transitions. Let c_b be retry cost. No new checker is generated in this diagnostic. [INFER]

| Alternative | Quantitative prediction | Contrary result |
|---|---|---|
| Flags identify profitable recoveries | 100*p01*t01 exceeds 100*p10*f10 + E[F*c_b] + 2.0 U. | A validated upper interval limit for net gain below 2.0 U excludes the useful-effect threshold. |
| Flags identify persistent errors or expensive retries | Ordinary wrongness sensitivity can be positive while the preceding inequality fails. | A validated lower interval limit above 2.0 U excludes subthreshold utility for this detector and panel. |
| Flags reflect logging or check-target artifacts | Semantic validation changes which flags concern the final answer, potentially changing utility classification. | Stable classification after the bounded audit weakens this explanation but does not exclude unsampled defects. |

These alternatives are scoped accounting and validity questions, not mutually exclusive causal mechanisms. [OBS:candidates/B.md] [INFER]

## Design

- Manipulated variable: none in real records; synthetic controls manipulate correctness, flags, costs, and missingness.
- Model/data: the existing MathConstruct OWN-EF solver-recipe panel of 276 instances, seeds 1–12, specified in the candidate.
- Manifest: `tirsubf_OWN_mcong_medium_s{seed}.jsonl`, resolved using the existing `poc/headroom.py` loader. Freeze resolved paths, file hashes, instance IDs, dependency hashes, and unique instance/seed keys before outcome analysis.
- Proposed code path: `~/SJ/POSTECH/nlp/poc/check_recovery_diag.py`.
- Detector dependency: `~/SJ/POSTECH/nlp/host/collab/data/checkgate.py`. Isolate its unchanged signal function without executing its module-level analysis; require fixture equivalence before use.
- Required join: explicitly match detector code/output records to loader rows. Missing or mismatched records remain unavailable, never `NO-CHECK`.
- Population weighting: average all ordered distinct seed pairs within each instance, then average instances. Bootstrap source-problem clusters, defined by the existing loader’s prefix-before-`__` convention, preserving associated instances and seeds.
- Lineage: distinct seeds are not presumed independent sessions or prospective retries. Without supporting lineage evidence, conclusions remain finite-panel retrospective accounting. [OBS:candidates/B.md] [OBS:reviews/R1.md] [OBS:reviews/R2.md]

### Fixed comparators

The primary comparator, ONE, retains the first attempt. The diagnostic retains that answer unless the frozen detector returns `FAIL`, in which case it returns the second stored answer and charges both attempts. [INFER]

ASC-2 is secondary: stop after two agreeing nonempty answers; otherwise acquire a third and use the existing implementation’s answer rule. Average all ordered distinct triples, using the first two positions for the diagnostic and all three where ASC-2 requires them. Verify equivalence of the diagnostic’s triple-marginal and ordered-pair means. This completes the third-attempt detail requested by review R1 without changing B’s primary estimand. [OBS:reviews/R1.md] [INFER]

PHP is not a comparator in this draft because a matched MathConstruct implementation and panel are not established by the supplied reviews. No strongest-baseline method claim follows. [OBS:candidates/B.md] [OBS:reviews/R1.md]

### Evaluation audit

Claude reviews ten source problems from each available stratum: flagged rescues, flagged harms, and unflagged discordances, using all source problems when a stratum contains fewer than ten. Freeze deterministic sampling by ascending SHA-256 of the stratum name and source ID; choose the first instance/seed-pair key within each selected source. Hide flags during correctness review. This deterministic rule is a proposed completion of B’s audit specification. [OBS:candidates/B.md] [INFER]

Inspect the statement, final answer, grading, check target, and whether the final answer changed after checking. Systematic defects require correction across the affected scope and a versioned rerun. A clean sample does not certify the population. [INFER]

### Known-answer / sanity tests

1. Enumerate correctness, flag, and cost cases; direct utility differences must equal rescue minus harm minus retry cost.
2. Construct populations with equal ordinary true-positive and false-positive rates but different rescue-specific rates; direct and decomposed utility must agree within each population and differ between populations.
3. Test explicit rejection, successful checking, exception, absent check, truncated output, mismatched records, and checks preceding changed answers. Preserve the frozen detector output separately from semantic validity.
4. Verify pair/triple marginal equivalence for the primary diagnostic and manually enumerable ASC-2 stopping examples.

Controls are implementation tests, not observations about model performance. [OBS:candidates/B.md] [OBS:reviews/R1.md] [INFER]

## Metrics

Primary:
G = 100*p01*t01 - 100*p10*f10 - E[F*c_b].

Report accuracy, tokens, and U = 100*accuracy - 0.5*ktok for ONE and diagnostic replacement. Report rescue, harm, and retry costs separately. [INFER]

Secondary: ASC-2 differences; ordinary true-positive/false-positive rates; transition-specific flag rates; PASS/FAIL/NO-CHECK/unavailable states; finish reasons; generation and stored-output truncation; execution provenance; check timing relative to submission; and available logits. Missing logits remain missing. [OBS:candidates/B.md]

Existing checking costs must be reconciled within first-attempt totals. If only recorded output tokens are available, label results recorded-token utility and retain zero-token/error-row sensitivity; full-cost utility remains unidentified. Unavailable detector evidence makes the registered full-panel endpoint infeasible rather than licensing silent complete-case substitution. [OBS:reviews/R1.md] [INFER]

## Inference and unresolved power gate

Proposed inference completion: use 20,000 paired source-cluster bootstrap resamples, random seed 20261202, with a two-sided 95% percentile interval for the sole primary endpoint. Recompute the instance-weighted mean within each resample. ASC-2 and decompositions are descriptive secondary outputs. [OBS:candidates/B.md] [INFER]

Before a confirmatory run, Claude must retain an endpoint-specific variance preflight and compute:
MDE ≈ 2.80*SE_cluster = 2.80*s_D/sqrt(n_clusters).

For a planning alternative G_plan above 2.0 U, the relevant margin is G_plan - 2.0 U. Neither G_plan nor the numerical standard error is supplied. They must be documented and reviewed before locking; the synthesis does not invent them or borrow hindsight-headroom variance. If the MDE exceeds the justified margin, redesign before execution. [OBS:reviews/R1.md] [OBS:reviews/R2.md] [INFER]

## Decision rule (outcome → next action)

| Outcome | Interpretation | Claim status change | Next stage |
|---|---|---|---|
| Required records, cost evidence, or controls fail | Infeasible for the affected endpoint. | No hypothesis falsification. | S1 instrument repair. |
| Numerical power gate fails | Underpowered; do not execute the confirmatory analysis. | No support or refutation. | S1 redesign. |
| Audited lower limit exceeds 2.0 U | Useful retrospective conversion for this frozen detector and panel. | Add scoped evidence; do not promote a fresh-checker method or the broad free-trace claim. | S2 gap review. |
| Audited upper limit is below 2.0 U | Useful-effect threshold excluded for this detector and panel. | Add scoped negative evidence; retain broader checker questions. | S2 gap review. |
| Interval includes 2.0 U | Imprecise. | No binary mechanism conclusion. | Review power and redesign. |

[INFER]

## Budget

- Max GPU-hours: 0.
- Proposed processing cap: 4 CPU-hours, excluding audit work.
- Max wall-clock: not specified by the candidates; must be fixed before locking.
- Execution provenance: use `python -m rloop job` or an equivalent wrapper retaining jobs.jsonl entries with time, command, return code, duration, and log location. Retain manifests, controls, audit evidence, and outputs under results/. [OBS:candidates/B.md] [OBS:reviews/R1.md]

## Pseudocode

```text
Claude freezes detector, loader, manifest, and proposed inference details
run synthetic accounting, dependence, extraction, and ASC-2 controls
validate panel membership, joins, lineage evidence, and cost coverage
stop affected endpoint if required evidence is unavailable

Claude performs and logs the separately reviewed variance preflight
document numerical MDE and independently justified planning margin
do not lock or run confirmatory analysis until the power gate passes

Claude performs the registered correctness and check-target audit
correct systematic defects across the affected scope
form ordered-pair contributions and secondary ordered-triple comparisons
run frozen source-cluster bootstrap
report accuracy, cost, utility, decomposition, and trace limitations
retain all provenance and audit artifacts
Codex reviews artifacts without producing new measurements
```
~~~

~~~brief
**What changed.** Checker evaluation now distinguishes detecting wrong answers from detecting errors that another attempt can repair profitably.

**Question.** Can execution-check failures identify worthwhile retries after charging checking, retries, and damage from replacing correct answers?

**Result.** The provisional first step is a zero-GPU diagnostic of an existing checker signal on stored MathConstruct attempts. A fresh generated-checker pilot remains a competing proposal. Neither is ready for confirmatory execution because the numerical power gate is missing.

**Why we think so.** The accounting correction is reasoning only. C-0042 (stored hindsight opportunity), supported by audited E-0035, establishes potential opportunity but does not demonstrate checker utility. Both models retain the distinction between ordinary error detection and recovery-specific detection.

**What would prove it wrong.** An adequately powered, audited upper confidence limit below 2.0 utility units over retaining the first attempt would exclude useful conversion by the frozen detector on that panel. Missing traces would instead make the test infeasible.

**Disagreements.** One model prioritizes fresh checking; the other prioritizes existing records. The reviews also disagree about the severity of flaws in the fresh-checker proposal.

**Next.** Check stored trace availability, costs, and detector validity, then compute endpoint-specific power. Estimated processing cost is zero GPU-hours and up to four CPU-hours, excluding audit work. We do not know yet whether the stored panel supports the required test.
~~~

~~~research-md
# Execution checking for cost-effective mathematical reasoning — research overview

## Problem

The project seeks inference-time methods for mathematical computation and formal proof that improve both accuracy and token-priced utility. Utility is U = 100 × accuracy − 0.5 × thousands of tokens, with every stage charged. The intended outcome is a methods contribution, not a measurement-only paper.

The current computation question is whether execution checking can identify errors worth retrying. A checker can detect many wrong answers yet lose utility when retries remain wrong, cost too much, or replace correct answers with wrong ones.

## What is established

C-0042 (stored hindsight opportunity), supported by audited E-0035, establishes useful hindsight headroom on specified stored computation panels under recorded labels and tokens. It does not establish an implementable policy or full-cost benefit.

C-0054 (within-pair trace discrimination), supported by audited E-0040, establishes that shorter attempts discriminate correctness on the evaluated MathConstruct discordant pairs. The corresponding difficulty-only hypothesis remains unresolved on Euler and OR. This result does not exclude other signals or prove profitable acquisition.

C-0006 (grading defects in sampled OR errors), supported by audited E-0006, establishes that evaluation defects affected the selected error sample. Grader and specification checks therefore precede new mechanism claims.

C-0022 (single-hole proof repair), supported by audited E-0022, records no accepted whole proofs from the evaluated repair arms on the selected development statements. C-0021 (conditional donor certificates), supported by audited E-0021, does not establish successful recombination of fully discharged proofs.

E-0042 (the previous stored-row accounting run) is recorded as infeasible as run because provenance and audit evidence were not recoverable. Its descriptive numbers are not confirmatory evidence.

## Current hypotheses

C-0046 (selection value versus acquisition cost) models why intermediate-difficulty problems may offer the best retry opportunity under specific independence and cost assumptions. C-0047 (information arriving too late) asks whether available first-attempt information predicts worthwhile acquisition. Both remain hypotheses.

C-0048 (evaluation and cost artifacts) asks whether misgrading or omitted costs inflate apparent opportunity. Validating correctness and accounting is required to interpret a checker result.

C-0050 (censored execution support) asks whether retained output prefixes hide evidence that an answer was printed by code. Missing support must not automatically be treated as absent support.

C-0051 (recipe or execution-state confounding) and C-0053 (confident shortcut errors) remain unresolved explanations for trace patterns. C-0035 (useful conversion using free traces) and C-0049 (visible-versus-silent trace limitation) remain parked.

The proposed C-0056 (profitable recovery identification) asks whether checker flags select wrong-to-right transitions strongly enough to cover harmful replacements, retry costs, and additional checking. This is an open question, supported by reasoning only.

## Tried and dropped

The graveyard retains unsuccessful reduction menus, runtime extensions, construction interventions, constraint compilation, hint-mechanism explanations, and provenance-gated hinting. Their recorded revival conditions have not been established here.

Proof approaches involving generic refutation gates, sibling-lemma recombination, single-hole repair, and numerical-root hints also remain restricted by their recorded failures and revival conditions.

G-0012 (the proof-resource-ladder instrument) remains parked because feasibility and budget enforcement were not cleared. Instrument failure is not evidence against the underlying resource hypothesis.

## Open questions and next step

The reviews disagree about whether to generate fresh checks or first analyze existing check failures. The provisional first diagnostic uses stored MathConstruct attempts and an unchanged detector. It asks whether flags identify profitable recoveries, with accuracy, utility, execution traces, and grading validity reported together.

We do not know yet whether the required traces and complete costs exist or whether the endpoint is adequately powered. The cheapest check is a logged, zero-GPU feasibility and variance preflight. Estimated processing is at most four CPU-hours, excluding review.

A fresh-checker pilot remains deferred. It needs a frozen generation protocol, valid controls, full costs, and a computed power gate. Neither candidate currently establishes superiority over the measured research baselines or satisfies the project’s method-success criterion.
~~~