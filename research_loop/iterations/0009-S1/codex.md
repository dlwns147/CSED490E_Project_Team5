I reviewed the claims ledger, previous synthesis, and existing checker and accounting code. The strongest next diagnostic is whether an executed self-check failure identifies **recoverable errors**, rather than merely identifying wrong answers; the existing checker summary does not answer that question. [OBS:~/SJ/POSTECH/nlp/host/collab/data/checkgate.py] [INFER] I propose one zero-GPU experiment, with no new method claim or numerical measurement in this response. [INFER]

The supplied project history requests a method PoC, but PROMPT.md explicitly restricts this phase to diagnostics and prohibits proposing methods; the proposal below follows that phase restriction. [OBS:PROMPT.md] [OBS:process/directives.md]

### 1. Ranked first: Do stored self-check failures identify profitable recoveries?

**Target question.** Does the model’s existing executed self-check flag the errors that another independent attempt can repair, after charging the retry? This addresses C-0046 (selection benefits must exceed acquisition costs), C-0047 (information available before acquisition may be insufficient), and C-0042 (stored hindsight opportunity does not establish achievable gains). C-0035 (conversion using free trace signals) remains parked. [OBS:knowledge/claims.jsonl] [INFER]

**Why this remains unresolved.** The earlier CHECK-GATE diagnostic reports wrongness detection on a selected MathConstruct panel, but its implementation computes neither retry recoverability nor paired utility. Its detector also treats `Traceback` as failure and searches output text for words such as “invalid”; that is an operational text signal, not a validated semantic verdict about the submitted answer. [OBS:~/SJ/POSTECH/nlp/host/collab/data/checkgate.py] The cheapest useful next observation is the joint distribution of that frozen signal, correctness transitions, and retry cost. [INFER]

#### Mathematical model and quantitative predictions

Let \(Y_a,Y_b\in\{0,1\}\) denote correctness of two distinct stored attempts on the same problem. Let \(F_a=1\) mean that the **existing, unchanged** CHECK-GATE detector returns `FAIL` on attempt \(a\), and let \(c_b=0.5\,\mathrm{ktok}_b\) be the retry cost in utility units. The counterfactual replacement diagnostic has exact incremental utility over retaining attempt \(a\): [INFER]

\[
G=100E[F_a(1-Y_a)Y_b]
 -100E[F_aY_a(1-Y_b)]
 -E[F_ac_b].
\]

This is an accounting diagnostic of an existing signal, not a proposed inference method. Checking already performed inside attempt \(a\) remains charged in that attempt’s total tokens; a newly generated checker would require an additional cost term and a separate evaluation. [INFER]

Define rescue-specific sensitivity \(t_{01}=P(F_a=1\mid Y_a=0,Y_b=1)\), harm-specific flag rate \(f_{10}=P(F_a=1\mid Y_a=1,Y_b=0)\), and transition probabilities \(p_{01},p_{10}\). Then: [INFER]

\[
G=100p_{01}t_{01}-100p_{10}f_{10}-E[F_ac_b].
\]

Ordinary true-positive rate \(P(F_a=1\mid Y_a=0)\) cannot replace \(t_{01}\) without an additional conditional-independence assumption. A checker can detect many errors while preferentially detecting errors that retries also fail to solve. [INFER]

| Competing explanation | Registered quantitative prediction | Interpretation |
|---|---|---|
| Existing failures identify useful recoveries | \(G>2.0\) U over retaining the first attempt. | The stored signal contains actionable acquisition information on this panel. [SPEC] |
| Existing failures identify persistent errors or costly retries | \(G<2.0\) U despite positive wrongness detection. | Detection quality alone does not establish useful conversion. [SPEC] |
| The operational detector mostly reflects execution or logging artifacts | The utility classification changes after validating whether flagged checks concern the final submitted object. | Semantic interpretation of the raw detector is unsupported. [SPEC] |

The third explanation can coexist with either of the first two; it is an evaluation-validity alternative, not a mutually exclusive mechanism. [INFER]

#### Smallest setup

Use only the **276 MathConstruct instances with OWN-EF seeds 1–12** specified by E-0035, the stored hindsight-headroom experiment. Its loader names the files `tirsubf_OWN_mcong_medium_s{seed}.jsonl` and clusters instances by source problem before `__`. These population sizes and seed counts come from the existing implementation, not a new count. [OBS:~/SJ/POSTECH/nlp/poc/headroom.py]

Claude should implement one diagnostic entry point, proposed as `poc/check_recovery_diag.py`, with the following frozen specification: [INFER]

- Freeze file hashes, task IDs, dependency hashes, and unique `(instance, seed)` keys before analysis. Join trace metadata explicitly to the existing loader’s rows.
- Apply the existing CHECK-GATE `signal` function unchanged. Preserve `PASS`, `FAIL`, and `NO-CHECK` separately; missing or mismatched code/output records are unavailable evidence, not `NO-CHECK`.
- Average all ordered distinct seed pairs within each instance, then average instances. Resample source-problem clusters, preserving all associated instances and seeds.
- Report accuracy, tokens, and \(U=100\,acc-0.5\,ktok\) for retaining attempt \(a\) and for the diagnostic replacement counterfactual. Report rescue, harm, and retry-cost contributions separately.
- Record finish reasons, truncation, check location relative to submission, execution provenance, and whether logits exist. Missing logits remain missing; do not infer confidence from normal termination.
- Retain execution logs and manifests under the experiment’s `results/` directory.

These are proposed execution requirements; I have not run extraction, labeling, or analysis. [INFER]

**Comparator scope.** The primary comparator is retaining the first attempt. As a secondary comparison, use the existing ASC-2 function, which stops after two agreeing nonempty answers or otherwise acquires a third attempt. [OBS:~/SJ/POSTECH/nlp/poc/headroom.py] Do not silently substitute the inspected PHP implementation: `mcst_php.py` explicitly targets **MathConstraint**, not this MathConstruct panel. A strongest-baseline method claim therefore remains outside this diagnostic. [OBS:~/SJ/POSTECH/nlp/poc/mcst_php.py] [INFER]

#### Evaluation audit and known-answer checks

Before interpreting utility, Claude should inspect a deterministic sample of ten source problems from each available transition stratum: flagged rescues, flagged harms, and unflagged discordances; use every source problem if a stratum has fewer than ten. Review the statement, grading, final answer, and whether the check actually concerns that answer, with checker flags hidden during correctness review. These are proposed sample sizes, not observed counts. [INFER]

Any discovered systematic grading or extraction defect requires correction across its affected scope before inference. A clean small sample does not certify the full population. [INFER]

The implementation must pass three synthetic controls: [INFER]

1. **Exact accounting:** enumerate correctness, flags, and costs; direct utility differences must equal the rescue-minus-harm-minus-cost identity.
2. **Dependence control:** construct two populations with identical ordinary true-positive and false-positive rates but different rescue-specific flag rates. Their utilities must differ as the exact identity predicts.
3. **Extractor control:** include explicit rejection, successful checking, exception, absent check, truncated output, and a check preceding a changed final answer. Preserve the distinction between the frozen detector’s output and semantic validity.

#### Power, cost, and decisions

The minimum detectable effect is currently **unknown**: neither an applicable paired variance nor a numerical power calculation is supplied for this endpoint. Reusing hindsight-headroom variance would not establish power for this diagnostic. [INFER]

Claude’s first stored-row pass should estimate the problem-clustered bootstrap standard error and report

\[
\mathrm{MDE}\approx2.80\,SE_{\rm cluster},
\]

equivalently \(2.80s_D/\sqrt n\) under an appropriate cluster-level variance representation. For testing usefulness beyond \(2.0\) U, power concerns the margin \(G-2.0\), not simply detecting a difference from zero. No GPU PoC should follow without a plausible effect and a computed power gate. [INFER]

Use 20,000 paired cluster-bootstrap resamples for the primary interval. The primary endpoint is \(G\); the ASC-2 comparison and decomposition are secondary. [INFER]

**Estimated cost:** 0 GPU-hours; proposed cap of 4 CPU-hours for processing, excluding human review. This is a planning estimate, not measured runtime. [SPEC]

| Outcome | Ledger consequence and following stage |
|---|---|
| Validated lower confidence limit exceeds \(2.0\) U | Record scoped evidence of useful acquisition information; proceed to S2 gap review. Paid checker generation does not follow automatically. [INFER] |
| Validated upper confidence limit is below \(2.0\) U | Exclude useful conversion by this frozen detector on this panel; retain the broader checker question and proceed to S2. [INFER] |
| Interval crosses \(2.0\) U, or power is inadequate | Record **imprecise**; do not falsify broad information or checker hypotheses. [INFER] |
| Required traces, accounting, or audit evidence are unavailable | Record **infeasible**; repair the instrument in S1 without interpreting missingness as a negative result. [INFER] |

### Why the top proposal beats the others

This proposal measures the missing connection between an observed check failure and a **profitable recovery**, using existing attempts and a frozen detector. Another hindsight ceiling would still leave that connection unresolved, while fresh checker generation would add cost before establishing what the available evidence supports. [INFER] No graveyard proposal is revived, and no claim status changes are justified before execution and audit. [OBS:knowledge/graveyard.jsonl] [INFER]