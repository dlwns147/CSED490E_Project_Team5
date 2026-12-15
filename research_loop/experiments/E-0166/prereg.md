# Preregistration — Paired break certification

**In plain words.** Compare a valid written proof with a copy missing one necessary inference, using exactly the same Lean theorem for both. A useful offline evaluator must distinguish the two while retaining valid closures and justifying its cost relative to a strict text judge.

- Type: discriminative
- Target claims: C-0304
- Code change: new
- Depends on: none
- Actions: win → inventory natural attempts for exact-ID Lean, judge, and human overlap and gate a calibration study; kill → drop the tested Lean translation protocol as a replacement for human calibration and retain the human-labelled text-judge audit.
- Retry because: none
- Rival mechanism: Extra search mainly fixes Lean syntax and library retrieval. It improves closure on valid originals without preferentially certifying broken copies. If dependency restrictions merely suppress all closures, valid closure falls alongside false certification.
- Threshold basis: Before confirmatory outcomes are opened, have the benchmark owner record the smallest worthwhile false-certification reduction and balanced-accuracy gain, the largest tolerable loss of valid closures, and the minimum absolute valid-closure rate. Express each in percentage points against the corresponding rival. Set an offline token budget under which the owner would actually use the evaluator, with separate limits for expert time and Lean CPU. Without signed-off margins and a feasible cost envelope, stop after preflight.
- Size: One valid/broken pair per independent theorem. Use a distinct development set or applicable stored paired data for planning only. For each decision contrast, estimate the paired theorem-level standard deviation \(s_D\) with a theorem-clustered bootstrap. With the corresponding decision distance \(d\), plan at least \(n=\lceil(2.80s_D/d)^2\rceil\) independent theorems. For win criteria, \(d\) is the distance from the predicted effect to the margin, including the valid-closure constraints. For kill criteria, size against the rival prediction. Use the largest requirement and verify operating power for the joint rule with the same clustered resampling. Do not scale if noise, plausible effects, or attainable size cannot be justified. Report the projected minimum detectable effect and the source of each planning assumption before execution.
- Inputs: `~/SJ/POSTECH/nlp_data/proof/opc/sel_items.json` for candidate problem statements, `~/SJ/POSTECH/nlp_side_ro/side/bipartite_matching` for the existing Lean pipeline and artifacts, and `~/SJ/POSTECH/nlp/host/rloop/experiments/E-0163/code` for the strict judge and rubric. These paths were located. The executor builds the pairing manifest, proof variants, adjudications, and smoke fixtures. Verify and record the actual model, Lean toolchain, and library revisions at preflight before committing any confirmatory calls.
- Start from: none for the new evaluation harness. Copy and cite the teammate's Lean artifacts and reuse the strict judge implementation.
- One-item command: none until the new harness exists. Record the exact smoke command before scaling.
- Expected fields: theorem and split IDs, proof and variant hashes, blinded adjudications, statement hash, arm and seed, dependencies and term provenance, acceptance or abstention, input and output tokens, finish reason, truncation, available logits, Lean CPU time, and human minutes.
- Question: Can preserving source dependencies improve offline discrimination of a valid proof from its broken copy at matched tokens without sacrificing usable valid-proof closure?

## Machine-readable predictions

```predictions
- claim: C-0304
  role: win
  metric: joint_win_lower_slack
  group: preserving
  direction: above
  threshold: 0.0
  why: "The simultaneous paired bounds clear all prelaunch decision margins within the matched resource envelope."
  p: 0.25
- claim: C-0304
  role: kill
  metric: joint_kill_slack
  group: preserving
  direction: above
  threshold: 0.0
  why: "At least one simultaneous upper bound rules out a required benefit or level of valid closure after preflight passed."
  p: 0.35
```

## Hypotheses under test & predictions

| Hypothesis | Quantitative prediction |
|---|---|
| C-0304 (dependency preservation reduces false certification) | For each theorem let \(B_U,B_P\) be broken-copy acceptances for unrestricted and preserving translation. The expected reduction \(E[B_U-B_P]=P(B_U=1,B_P=0)-P(B_U=0,B_P=1)\). If unrestricted candidate search repairs fraction \(q\) of broken inputs and the dependency restriction blocks fraction \(a\) of those repairs, the modeled reduction is \(qa-r\), where \(r\) is the probability of a preserving-only closure of a broken input and the model assumes no other source of unrestricted-only closure. The executor records numerical forecasts for these terms from independent development evidence before confirmation. A useful effect must clear the locked reduction margin with valid closure retained. |
| Generic translation friction | Removing the material inference gives no special advantage to dependency preservation. Any reduction in broken-copy acceptance comes with lost valid closures or yields no balanced-accuracy advantage over the text judge. |

## Design

- Manipulated variable: Source dependency preservation versus unrestricted Lean translation. For the preserving arm, lock local obligations and their permitted source dependencies, block shortcuts around missing material steps, and check term provenance. Reuse the published dependency rules where applicable.
- Controlled variables: Identical theorem statement, libraries, model, inference settings, and token and Lean CPU caps for the two translators. The judge receives the same proof texts under its frozen rubric. Randomize order and isolate sessions. Use a fixed common offline token budget and report realized tokens, including repeated context, all translation stages, retries, and failed calls. If realized costs differ, evaluate prespecified matched-cost points or randomized mixtures on overlap using development choices only. No confirmatory extrapolation beyond measured cost overlap.
- Strongest simple baselines: Strict text judge for offline classification, unrestricted Lean for isolating the dependency intervention. Audit whether the strict judge and a frozen stronger text verifier already have comparable cached decisions at the common budget. If so, lock the stronger measured text rival using development evidence before opening confirmatory outcomes, retaining the strict judge for reporting.
- Model and data: Build eligible pairs from faithfully mapped theorems and independently adjudicated valid source proofs. An editor removes or replaces one necessary inference. A separate human reviews randomized texts for validity and verifies that the broken proof lacks an alternative argument under the common rubric. Statement faithfulness is audited separately. Freeze eligibility before observing comparator outputs.
- Seeds and independent items: A prespecified shared seed per arm and theorem suffices for the first comparison. If repeated seeds are required for stable instrumentation, average them inside theorem. Separate development and confirmation by theorem family and cluster related statements together for inference.
- Known-answer and sanity test: On one or two development pairs, include a valid replay and a broken variant whose theorem is independently provable by a forbidden library shortcut. The harness must record the shortcut as unrestricted closure and reject it or abstain in the preserving arm. Verify that identical inputs produce a paired contrast of zero when the same outputs are injected. Require `smoke_passed: true`.

## Metrics

- Primary: Broken-copy false certification, valid-original acceptance, and balanced accuracy \([V+(1-B)]/2\), where \(V\) and \(B\) are acceptance rates for valid and broken texts. Treat abstention as withholding certification and report its rate separately, so a method that always abstains cannot pass the valid-closure guard. Compare paired differences at matched offline tokens.
- Decision metrics: Form four margins as signed slacks in proportions. These are the reduction in false certification versus unrestricted translation minus its required margin, the preserving-minus-unrestricted valid-closure difference plus the allowable loss, preserving valid closure minus its absolute floor, and the balanced-accuracy difference versus the locked text rival minus its required gain. Publish the minimum simultaneous lower confidence bound as `joint_win_lower_slack` and the negative minimum simultaneous upper bound as `joint_kill_slack`. Withhold both decision metrics if feasibility fails. Use paired 95% simultaneous bounds with theorem-clustered resampling and avoid degenerate zero-width intervals for rare discordances.
- Secondary: Report per-arm accuracy, false certification, valid closure, abstention, charged tokens, Lean CPU time, and independent expert minutes. Record disagreement provenance, including unsupported dependencies, timeouts, compilation errors, and truncation. Audit a blind disagreement sample before interpreting any gain. Generation tokens are common to all arms because inputs are fixed. The verifier is offline.

## Decision rule

| Outcome | Interpretation | Claim status change | Next action |
|---|---|---|---|
| All lower bounds clear their locked margins within budget | Source preservation adds useful discrimination on the controlled panel | Eligible for support after audit | Inventory naturally generated attempts before designing calibration |
| Any upper bound rules out a required slack after feasibility passes | The tested translator does not meet the certification decision | Eligible for refutation after audit | Keep human-labelled judge calibration |
| Feasible execution with intervals spanning decision margins | Imprecise | Hold | Redesign only if identified noise or cost can be reduced |
| Missing eligible pairs, invalid fixtures, inadequate development closure, insufficient power, or no comparable cost overlap | Infeasible as designed | No change | Report the specific missing prerequisite |

## Budget

- Max GPU-hours: 2 as a proposed hard cap. The initial inventory uses 0 GPU-hours. Charge serving startup, smoke, all inference arms, and retries to the cap.
- Max wall-clock: One active executor day, excluding turnaround for independent adjudication. Time the first adjudicated batch and require a credible expert-time and token projection before releasing the confirmatory run.

## Pseudocode

```text
inventory theorem mappings, proof identities, and cached verdicts
construct and independently adjudicate valid and broken pairs
freeze development and confirmation splits by theorem family
verify toolchain, smoke fixtures, cost overlap, margins, and power
stop as infeasible if any prerequisite fails
run all locked arms on both variants in blinded randomized order
audit grader behavior, source dependencies, and disagreements
compute paired bounds and publish costs, coverage, and decision metrics
```
