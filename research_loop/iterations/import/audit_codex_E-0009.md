**Two experiments have blocking findings: E-0010 and E-0012.** The other six pass as records of their narrowly stated decision outcomes, with nonblocking qualifications below. “Pass” does not endorse their broader mechanistic interpretations.

I inspected code, registrations, results, reviews, launch scripts, and readable stored rows. I did not run project scripts, fit models, grade answers, or create files. Model-run raw rows for this batch are **raw not readable**: the relevant files are absent locally and the scripts’ `/NAS/...` location is unavailable. Arithmetic checks against result text are explicitly distinguished from raw verification.

**E-0009 — SWI and SWI-R**

The decision logic matches the amended rules: seed 21 requires HARD net ≥4; replication excludes seed 21, requires seeds 22/23, HARD net ≥6, positive accuracy/utility lower bounds, and CONTROL net ≥−2. Both bootstraps resample whole families, retaining paired arms and replication seeds together ([scorer](~/SJ/POSTECH/nlp/poc/mcop.py:103), lines 138–185).

The inference path supplies the statement and additional instruction; the official parser supplies format feedback, not correctness feedback. However, the shared harness can return an unsubmitted final, and MCOP grades it without requiring `finish == "submitted"` ([harness](~/SJ/POSTECH/nlp/poc/tir_submit_fmt.py:69), [grading](~/SJ/POSTECH/nlp/poc/mcop.py:77)). This is a **nonblocking endpoint qualification**, shared with OWN.

Findings:

- **Nonblocking — amended missing-cost handling.** Seed-21 OWN’s crash is assigned wrong/zero tokens; seed-22 OWN’s crash receives a post-run rerun, with wrong/zero fallback if it crashes again. Zero-cost imputation is conservative for SWI’s utility contrast, but does not establish actual resource use. The rerun replaces a failed session rather than preserving the original complete attempt history.
- **Nonblocking — guards are imperfect.** Initial scoring checks the `tokens_unknown` flag rather than finite numeric costs; replication improves this but checks required membership rather than rejecting extra IDs ([code](~/SJ/POSTECH/nlp/poc/mcop.py:94), lines 149–159). No readable rows demonstrate an actual violation.
- **Nonblocking — overclaims.** “The instruction barely changes what the sessions do” and “remain unsolved by every interface” exceed keyword counts and nonzero success rates ([results](~/SJ/POSTECH/nlp/host/rloop/experiments/E-0009/results.md:22)). These were subsequently corrected in [E-0010’s registration](~/SJ/POSTECH/nlp/host/rloop/experiments/E-0010/prereg.md:7), but remain in the imported result.

Fairness: same problems, per-problem seeds and harness; one session per arm. Realized tokens are not matched, but are charged in utility. OWN isolates the instruction’s effect; OWN-EF-GJ appearing only as context cannot establish superiority to the strongest contextual baseline.

Raw: **raw not readable**. Record arithmetic is consistent: +3/38 = +7.89 points; replication +3/76 = +3.95; CONTROL −4/58 = −6.90.

```verdict E-0009
pass: true
blocking: []
nonblocking:
  - "Crash imputation and rerun limit resource-accounting interpretation."
  - "Initial cost guards and exact-population validation are incomplete."
  - "Shared grading can accept unsubmitted finals."
  - "Keyword counts and failed gates do not establish unchanged behavior or a capability ceiling."
prereg_deviations:
  - "Pre-run amendment: seed-21 OWN crash scored wrong with zero tokens; keyword proxy and sensitivity clarified."
  - "Replication admission budget changed to 45 minutes per arm, with draining overrun."
  - "Post-run amendment: one seed-22 OWN crash rerun at the same seed, with zero-cost failure fallback."
licensed_claim: "SWI did not meet its exploratory or prospective improvement criteria on the selected MathConstruct panels."
```

**E-0010 — CPS-ORACLE**

The readable status rows reconcile exactly with the 29-instance manifest: **4 final-status solved_valid, 7 timeout, 18 unsupported**, and **2/11 families** whose final statuses are all valid. The three BMO rows retain their initial `solved_invalid` verdicts ([rows](~/SJ/POSTECH/nlp/host/collab/data/cps_oracle_claude.jsonl:1)). These are stored verdicts, not independently revalidated witnesses.

Findings:

- **Blocking — “valid” does not satisfy the registered dual validation.** Registration requires validity against both checker and statement. The corrected BMO encoding explicitly assumes **one arbitrary swap per step**, while the stored statement allows “many”; the result itself acknowledges that under its literal reading no valid answer exists. Nevertheless, BMO supplies three of the four successes and one of the two successful families ([encoding](~/SJ/POSTECH/nlp/host/collab/data/cps/fam_bmo_fix.py:1), [result](~/SJ/POSTECH/nlp/host/rloop/experiments/E-0010/results.md:6)). Thus **2/11 is a checker-acceptance count, not the registered statement-and-checker-valid count**. The stop decision remains supported.
- **Nonblocking — post-feedback encoding change.** The BMO encoding was repaired after checker rejection. This is disclosed, but differs from a single fixed encoding evaluated once.
- **Nonblocking — resource definition changed.** `max_time_in_seconds=60` with eight workers implements a solver elapsed-time limit, not a 60 aggregate CPU-second budget ([solver configuration](~/SJ/POSTECH/nlp/host/collab/data/cps/common.py:15)). Model construction is outside that timer.
- **Nonblocking — excessive scope.** Six unsupported families make the ≥6/11 gate unattainable under this implementation. Timeouts from these encodings do not establish that every perfect model-written encoding would fail. “The two easiest ones” also lacks a registered difficulty comparison ([result](~/SJ/POSTECH/nlp/host/rloop/experiments/E-0010/results.md:6)).

Correctness: the finite encodings and C2’s lazy violation checking are inspectable; checker exceptions become recorded invalid outcomes. There is no model prompt or answer-key leakage issue here. Independent statement validation is not implemented in the common result emitter.

Fairness: this is a backend feasibility gate, not a token/sample-matched model comparison. It supports stopping this implementation, not constraint compilation generally.

```verdict E-0010
pass: false
blocking:
  - "BMO successes violate the registered statement-and-checker validation requirement; 2/11 is only checker acceptance."
nonblocking:
  - "BMO encoding was repaired after checker feedback."
  - "Eight-worker elapsed-time limits differ from 60 aggregate CPU-seconds."
  - "Unsupported representations and particular timeouts do not bound all constraint encodings."
prereg_deviations:
  - "Post-feedback BMO encoding replacement, with initial failures retained."
  - "Six unsupported families rather than the five anticipated."
  - "Solver elapsed-time budget substituted for CPU-time wording."
  - "BMO counted despite the newly acknowledged statement/checker dispute."
licensed_claim: "The implemented CP-SAT pipeline failed the advancement gate, with checker-accepted final outputs on two families but unresolved statement validity for one."
```

**E-0011 — OEIS-REF**

The scorer enforces the 55 target IDs exactly once per arm, finite costs, paired sequence-level bootstrap, net ≥5, and positive accuracy lower bound ([code](~/SJ/POSTECH/nlp/poc/oeis_ref.py:38)). Both arms use identical per-target seeds. The grader tests all available terms up to 20, matching the amendment.

REF appends cited names, not target gold terms. Names can contain formulas or initial values; the earlier [cache review](~/SJ/POSTECH/nlp/host/collab/reviews/preflight_c12_ref.md:7) found no direct target back-reference. That cache is unavailable here, so this is corroborating review evidence rather than my independent cache inspection. Exceptions produce missing costs and prevent a passing verdict.

Findings:

- **Nonblocking — extrapolation beyond the experiment.** The result’s statements that earlier absolute levels “are understated” and three-seed never-right headroom “shrinks accordingly” are not established for every earlier method or seed by one seed-4 intervention. Old paired comparisons remain measurements under the old prompt; their effects under REF are untested ([result](~/SJ/POSTECH/nlp/host/rloop/experiments/E-0011/results.md:6)).
- **Nonblocking — selected residual audit generalized to 309.** Three complementary cases among the 16 residual failures in the selected 55 do not establish only approximately 3/309 opportunities across the entire dataset. “Largest residual class” also omits the 5–5 tie between convention and underdetermination labels ([result](~/SJ/POSTECH/nlp/host/rloop/experiments/E-0011/results.md:9)).
- **Nonblocking — import contamination.** The cycle-15 resume note belongs to E-0015, not this experiment ([line 11](~/SJ/POSTECH/nlp/host/rloop/experiments/E-0011/results.md:11)).

Fairness: same population, samples and seeds; additional prompt information and realized tokens are intentionally unmatched. BASE is appropriate for this intervention, but no retrieval-method superiority is tested.

Raw: main arm rows are **raw not readable**. The readable residual file confirms **16 unique IDs, label counts 5/5/4/2, complementary 3, retrievable 4** ([stored labels](~/SJ/POSTECH/nlp/host/collab/data/oeisref_residual_claude.jsonl:1)). This checks aggregation, not label correctness.

```verdict E-0011
pass: true
blocking: []
nonblocking:
  - "Effects on historical methods, seeds, and never-right rates are not directly established."
  - "Residual labels on the selected 55 do not establish population-wide opportunity counts."
  - "The imported result includes an unrelated cycle-15 resume note."
prereg_deviations:
  - "Pre-run amendment clarified available-term grading, completeness guards, and prompt-information scope."
  - "Residual failure classification was a post-hoc addition."
licensed_claim: "The recorded seed-4 comparison supports a prompt-information benefit from cited sequence names on the selected 55 targets."
```

**E-0012 — THEORY-ZIBB / THEORY-DIST**

The fitting code uses first-three-seed success counts and compares ZIBB with plain BB on the same data. However, it does not implement the registered uncertainty procedure.

Findings:

- **Blocking — registered H1 uncertainty test was not performed.** `predict_zero_count()` draws binomial counts at fixed fitted parameters, without simulated training-data refits ([code](~/SJ/POSTECH/nlp/poc/theory_fit.py:65)). The result acknowledges this, then asserts that verdicts hold under both interval procedures without supplying the second procedure or its output ([result](~/SJ/POSTECH/nlp/host/rloop/experiments/E-0012/results.md:6)). The registered H1 conclusion cannot be certified from these intervals.
- **Nonblocking — parser differs from registration.** The code concatenates several kinds of question sentences, truncates to 400 characters, and extracts large numerals; it does not restrict extraction to an argument in the last “find” sentence ([parser](~/SJ/POSTECH/nlp/poc/theory_fit.py:89)). H3 therefore concerns this heuristic proxy.
- **Nonblocking — completeness and reporting omissions.** Seed dictionaries overwrite duplicate rows and silently discard incomplete instances; expected panel sizes are not asserted. The registered token-based optimal budget \(k^*\) is not implemented or reported ([loaders](~/SJ/POSTECH/nlp/poc/theory_fit.py:13), [main](~/SJ/POSTECH/nlp/poc/theory_fit.py:121)).
- **Nonblocking — overclaims.** Rejecting one fitted mixture prediction cannot refute every atom at zero, establish a continuous success-probability distribution, or explain why selection methods tie. AUROC 0.554 for a heuristic parser cannot establish that Euler difficulty “is not the size of N” ([results](~/SJ/POSTECH/nlp/host/rloop/experiments/E-0012/results.md:8)).

The logistic implementation uses `alpha − beta*D`, resolving the registration’s otherwise ambiguous positive-beta wording. The H1 code additionally requires ZIBB coverage on both datasets; that stricter interpretation should have been explicit.

Fairness: BB is the registered simple comparator, fitted on the same seeds. This is prediction/model comparison, not matched inference-budget evaluation.

Raw: **raw not readable**. Reported zero counts are arithmetically consistent with the reported coverage percentages, but neither fitted parameters nor interval coverage could be checked against rows.

```verdict E-0012
pass: false
blocking:
  - "Fixed-parameter count intervals replaced the registered bootstrap; claimed robustness to the unperformed procedure is unsupported."
nonblocking:
  - "Target-size extraction differs from the stated rule."
  - "Loaders silently overwrite duplicates and exclude incomplete panels."
  - "Registered token-based optimal-budget reporting is absent."
  - "Finite-seed fits do not refute an atom at zero or establish the proposed mechanisms."
prereg_deviations:
  - "Fixed-parameter binomial simulation substituted for the registered uncertainty procedure."
  - "Expanded and truncated sentence heuristic substituted for last-find-sentence argument extraction."
  - "H1 implemented as ZIBB coverage on both datasets plus BB failure on at least one."
  - "Implied optimal sampling budget was not reported."
licensed_claim: "The recorded exploratory fits did not support the proposed failure model, and the implemented target-size proxy failed its discrimination threshold."
```

**E-0013 — ADOPT-FIT**

The implementation excludes seed 5 from the independent-attempt distribution, groups both responses from each problem into the same CV fold, uses `Random(14)`, and evaluates the stated log-loss and calibration gates ([code](~/SJ/POSTECH/nlp/poc/adopt_fit.py:15), lines 49–71). Using held-out problems’ historical independent attempts is explicitly part of the registered prediction setup; it is not leakage of held-out hinted responses.

Findings:

- **Nonblocking — fragile input validation.** Dictionary construction overwrites duplicates; intersection size 127 does not verify a frozen ID manifest. Missing independent attempts are silently omitted and missing base tokens become zero ([code](~/SJ/POSTECH/nlp/poc/adopt_fit.py:16)).
- **Nonblocking — structural calibration limitation.** When \(h=Y\), the separate “gold distinct from hint” class is impossible, but still receives Jeffreys prior mass. This follows the registered four-class recipe but limits mechanistic interpretation ([code](~/SJ/POSTECH/nlp/poc/adopt_fit.py:31)).
- **Nonblocking — mechanism and LR overclaims.** Better log-loss does not establish copying, and residual miscalibration does not prove a wrong hint “changes the computation.” The reported LR is a plug-in calculation from the model that failed calibration, not independently validated evidence weight ([result](~/SJ/POSTECH/nlp/host/rloop/experiments/E-0013/results.md:7)). The “eighth” comparison uses raw LR ratios; the stated log-evidence values do not have that ratio.

Fairness: adoption and independence score the same held-out responses with the same historical data. This satisfies the registered simple-model comparison; no policy advantage over PHP/ASC is measured.

Raw: **raw not readable**. Record arithmetic checks: 0.902−0.728 = 0.174, and 66.9−49.1 = 17.8 points, supporting the recorded failed calibration gate.

```verdict E-0013
pass: true
blocking: []
nonblocking:
  - "Input loading lacks duplicate, exact-membership, and complete-history checks."
  - "Four-class smoothing allocates mass to an impossible class when hint equals gold."
  - "Predictive fit and miscalibration do not identify copying or changed computation."
  - "The failed model's plug-in likelihood ratio is not validated evidence weight."
prereg_deviations: []
licensed_claim: "The adoption mixture improved recorded held-out log-loss over independence but failed the registered calibration requirement on the selected 127 problems."
```

**E-0014 — HINT-DIST**

The amended scorer checks the 127-problem population and unchanged base answers, requires complete unique successful rows and finite costs, and implements the near-versus-extreme decision order ([code](~/SJ/POSTECH/nlp/poc/hint_far.py:26), lines 63–94). Pairing is by `(set,id)`; one paired difference per problem enters the bootstrap. Fresh answers are graded only when submitted.

Findings:

- **Nonblocking — gold-conditioned experimental intervention.** Gold is consulted to exclude a FAR hint equal to the answer; it is not inserted into the prompt ([code](~/SJ/POSTECH/nlp/poc/hint_far.py:18)). This is a registered diagnostic intervention, not a deployable gold-free hint-generation policy.
- **Nonblocking — retry cost accounting.** Error rows are superseded by successful rows; failed-attempt costs are not retained in scored utility ([code](~/SJ/POSTECH/nlp/poc/hint_far.py:54), lines 74–79). Whether such costs occurred cannot be verified.
- **Nonblocking — overclaims despite failed contrasts.** Similar copy counts do not establish independence from plausibility, and copying does not prove the session could not compute. “Any hint,” “content-free,” and “exactly where … computation fails” exceed this selected, underpowered comparison ([result](~/SJ/POSTECH/nlp/host/rloop/experiments/E-0014/results.md:12)).

Fairness: same selected problems, seed 81, template and harness; one session per arm. Realized tokens differ and are charged. PERT and NONE are appropriate diagnostic controls; the experiment does not compare acquisition policies against PHP/ASC.

Raw: **raw not readable**. The record’s +3.94 and +2.36 contrasts both fall below the registered +5-point threshold, independently of their nonpositive lower bounds.

```verdict E-0014
pass: true
blocking: []
nonblocking:
  - "Gold-conditioned hint exclusion limits deployment interpretation."
  - "Successful-row scoring omits any superseded failed-attempt costs."
  - "Similar copying counts do not establish plausibility independence or a fallback mechanism."
prereg_deviations:
  - "Pre-run interpretation narrowed from distance/any-number mechanisms to near-versus-extreme contrasts."
  - "Pre-run guards, error supersession, and 45-minute per-lane admission windows added."
licensed_claim: "Neither registered correctness contrast separated the near, extreme, and no-hint conditions at the tested sample size."
```

**E-0015 — LOSSY-HINT and P-PHP**

LOSSY’s scorer uses paired problem differences and the registered numeric threshold. P-PHP shares the actual PHP trajectory, charges the additional independent attempt, and changes the answer only after a submitted output-token match ([LOSSY scorer](~/SJ/POSTECH/nlp/poc/lossy_hint.py:78), [P-PHP policy](~/SJ/POSTECH/nlp/poc/pphp_eul.py:46)).

Findings:

- **Nonblocking — changed population and resumed budgets.** Exact integer parsing produced 107 rather than the registered 111. The frozen manifest is unavailable, so pre-run freezing cannot be independently verified. The resume note records LCTRL 102/107 and P-PHP 130/170 before continuation; launchers add fresh 45- and 60-minute admission windows ([misfiled resume note](~/SJ/POSTECH/nlp/host/rloop/experiments/E-0011/results.md:11), [LCTRL resume](~/SJ/POSTECH/nlp/host/gpu-server/lossy6b.sh:5), [P-PHP resume](~/SJ/POSTECH/nlp/host/gpu-server/pphp7b.sh:5)).
- **Nonblocking — “computed” is a proxy.** Exact equality with printed numeric tokens can count echoed hints and miss numerically equivalent formatting. It establishes printed-token occurrence, not independent computation ([predicate](~/SJ/POSTECH/nlp/poc/pphp_eul.py:23)). The implemented definition is consistent with the amendment.
- **Nonblocking — overclaims.** Nine constraint-satisfying outputs do not estimate \(\gamma\approx0\); LCTRL constraints are not necessarily false for every problem. The wide LOSSY contrast cannot establish that hints help “almost entirely” through copyability ([result](~/SJ/POSTECH/nlp/host/rloop/experiments/E-0015/results.md:13)). Similarly, conditional correctness percentages do not establish a stable likelihood ratio ([line 16](~/SJ/POSTECH/nlp/host/rloop/experiments/E-0015/results.md:16)).
- **Nonblocking — retry accounting.** Error rows are excluded after successful retries, without accounting for their consumed tokens; completeness guards do not resolve this cost issue.

Fairness: LOSSY/LCTRL have matched samples, seeds and sentence format, but different realized costs. NONE/BASE are useful contextual controls; this is not full-PHP superiority. P-PHP uses the stated strong simple baseline, PHP, with identical shared samples until triggering. It intentionally uses extra samples/tokens, charged in utility.

Raw: **raw not readable**. Record arithmetic reconciles the +1/107 LOSSY contrast and +3/170 P-PHP accuracy gain; neither recorded utility/accuracy gate passes.

```verdict E-0015
pass: true
blocking: []
nonblocking:
  - "The 107-ID manifest and pre-run freezing cannot be independently checked."
  - "Resume windows extend the originally stated admission schedule."
  - "Printed-token provenance is not proof of computation."
  - "Constraint counts do not identify gamma or near-total copying mediation."
  - "Conditional precision does not establish a stable likelihood ratio."
  - "Superseded failed-attempt costs are not retained."
prereg_deviations:
  - "LOSSY population changed from 111 to 107 under exact positive-integer parsing."
  - "Pre-run amendments fixed comparator handling, submitted-only P-PHP bases, provenance definition, and scoring guards."
  - "Incomplete LCTRL and P-PHP panels resumed with unchanged seeds and longer additional admission windows."
licensed_claim: "Neither LOSSY-HINT's information contrast nor P-PHP's utility contrast met its registered gate on the completed reported panels."
```

**E-0016 — P-PHP-R**

The amendment is implemented correctly: **seed 91 alone is confirmatory**, and pooled seeds 90/91 are exploratory. Both policy differences remain paired within rows; bootstrap clusters use `(set,id)` and retain both seeds together. Successful-row duplicate rejection, expected membership, and finite nonnegative cost checks are present ([scorer](~/SJ/POSTECH/nlp/poc/pphp_eul.py:109)).

Findings:

- **Nonblocking — provenance and replication scope.** The same printed-token proxy is reused. Reported correctness conditional on provenance does not itself estimate the claimed LR. These are repeated runs on the same problems and stored seed-5 bases, not “three populations” ([result](~/SJ/POSTECH/nlp/host/rloop/experiments/E-0016/results.md:6)).
- **Nonblocking — cost summary discrepancy.** The displayed per-seed increments are approximately 1.60k and 2.54k tokens; their equally weighted pooled increment is approximately **2.07k**, not the stated 2.3k. The stated break-even price near 0.9 inherits this inconsistency. This does not change the failed confirmatory gate.
- **Nonblocking — inherited retry accounting limitation.** Scoring excludes superseded error rows and their unknown costs. No readable raw rows establish whether this affected either seed.
- **Nonblocking — runtime schedule clarification.** Seed-91 launchers specify 75-minute admission windows per lane, rather than seed 90’s amended 45-minute window ([launcher](~/SJ/POSTECH/nlp/host/gpu-server/pphpr6.sh:5)). Per-session policy code remains unchanged.

Fairness: PHP and P-PHP share trajectories, problems, bases and seed-specific generation until the intervention. Extra independent attempts are charged; this is not sample-matched or token-matched, and does not establish superiority to every equal-budget allocation.

Raw: **raw not readable**. Record arithmetic checks: seed 91’s +6/−2 flips imply +4/170 = +2.35 points; pooled +9/−2 implies +7/340 = +2.06. The recorded negative utility lower bounds support “not shown.”

```verdict E-0016
pass: true
blocking: []
nonblocking:
  - "Printed-token association does not validate the claimed likelihood ratios."
  - "Repeated seeds on shared problems and bases are not independent populations."
  - "Pooled extra-token and break-even summaries conflict with the displayed per-seed costs."
  - "Superseded failed-attempt costs are not retained."
  - "Seed-91 launchers use longer admission windows than the preceding amended run."
prereg_deviations:
  - "Pre-run amendment changed confirmation from pooled seeds to seed 91 alone; pooling became exploratory."
  - "Pre-run amendment added exact-membership, duplicate, token, and problem-cluster guards."
  - "Seed-91 admission windows set to 75 minutes per lane."
licensed_claim: "The prospective seed-91 comparison did not establish a utility benefit for P-PHP, while both recorded seeds had positive point estimates."
```