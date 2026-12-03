~~~prereg
# Preregistration — Matched Euler diagnostic pending specification

Status: Blocked; not executable. No experiment is authorized, run, or queued. All claim statuses remain unchanged.

## Proposed comparison
Part A: frozen gpt-oss-120b inference on the existing 170-problem Euler population in the standard no-check setting. Compare hinted and fresh second attempts from shared first attempts under matched execution. Correctness validation remains offline.

Primary contrast:
Δa = E[Y_H − Y_F] = (1 − p)(r_H − r_F) + p(b_F − b_H).

Missing final answers count as incorrect. Repeated attempts remain clustered within problems. A zero overall contrast does not establish execution confounding because rescue and preservation effects may cancel.

## Required specifications before execution
- Freeze checkpoint, sampling, seeds, branch-order randomization, generation and tool limits, reader, backend, and session resets.
- Specify hinted prompts for first attempts without submitted answers.
- Freeze complete ONE, PHP, ASC-2, PROV2, and CONF-TAIL trajectories, including stopping, ties, fallback, missing signals, and retries.
- Establish a bounded calibration budget and complete serving-resource accounting before assessing feasibility under the proposed 16 GPU-hour cap.
- Specify calibration reuse, repetition selection, expansion and stopping rules, justified effect targets, and endpoint-specific clustered precision.
- Freeze validation sampling, inclusion probabilities, unresolved-case handling, and propagation of validation uncertainty.
- Require complete tool traces, call-level usage, retry costs, session lineage, and run-bound instrument checks.

## Reporting and interpretation
Report accuracy, mean thousands of tokens, paired contrasts, and U = 100 × accuracy − 0.5 × ktok, charging every purchased stage and retry.

Retain signed evaluation-distortion analysis as a companion. Failure-rescue and restricted information-timing analyses remain descriptive until their separate specifications and precision requirements are fixed. Historical audits are accuracy-only because missing retry costs cannot be recovered.

The proposed 40-problem calibration with two first attempts per problem remains a design option. Its six-percentage-point expansion target and token/GPU-hour estimates are unverified; they do not establish precision or feasibility.

Missing required evidence means infeasible; insufficient precision means imprecise. Pilot outcomes do not change claim statuses. No executable preregistration is established until the operational contract is completed and reviewed.
~~~