## Cross review of candidate.md (iteration 49, stage S1, thread T05)

**Summary.** The candidate proposes three zero-GPU diagnostics for C-0100, the question of whether the RESTART policy sits above the accuracy–tokens frontier. C-0100 is a claim about gpt-oss-120b on Project Euler and MathConstruct in the no-check setting. The diagnostics are an accounting and grading audit of E-0100 (the fresh Euler RESTART comparison), a baseline-mixture frontier test, and a submission-hazard model. I read `poc/restart_confirm.py`, `poc/tir_submit.py`, the E-0100 directory, `prev/synthesis.md` and the ledger.

I found no fatal flaw. Its code-level observations check out and its mathematics is sound. Its fit to the standing directives and to the thread's own scope is weak. All three proposals are stored-row, 0-GPU work, and the candidate supplies no MDE (minimum detectable effect) number. MathConstruct and the successor policies are not covered. I am fairly confident in these judgments. The one thing I could not confirm is whether the retry-cost logs the candidate relies on exist.

### 1. Fatal flaws
None. Every code claim I checked is true:
- **Cap and replay charging.** RESTART charges `min(tok, 38000)` per attempt. Replay credits an attempt only if `finish=='submitted'` and `tok<=38000`. The cap is 38,000 tokens and at most two attempts are allowed. [OBS:poc/restart_confirm.py]
- **Retry handler.** `tir_submit.py` runs `for _ in range(2): try … except Exception → zero-token error record`. The tokens of a first failed call are never recorded. A second failure leaves a zero-token record with `finish="error …"`. [OBS:poc/tir_submit.py lines 180–184]
- **Rotations.** The six cyclic rotations over seeds 21–26 are not independent. [OBS:poc/restart_confirm.py]

The accounting identity in Proposal 1 is correct. If validated accuracy is recorded minus ε and full cost is recorded plus m, then ΔU_validated = ΔU_recorded − 100Δε − 0.5Δm. [INFER]

### 2. Evidence problems
- **Mis-tag.** "The supplied records do not provide the required variance" is tagged `[OBS:prev/decision.yaml]`. That file holds votes and budget, not variance data. The statement is an absence claim and should be `[INFER]`.
- **Unverified logs.** Proposal 1 relies on "retained request/job logs" for the exact E-0100 manifest. `experiments/E-0100/results/jobs.jsonl` contains one row, the scoring job (`restart_confirm.py`, rc 0, 1 s). There is no generation-job record, so the logs may not exist at that location. [OBS:host/rloop/experiments/E-0100/results/jobs.jsonl] The candidate did not check this. The 12-03 directive also says stored rows lack retry costs (E-0049/50/51), so the likely outcome is "infeasible", which the candidate does name as a possibility.
- **No fabrication.** The candidate cites no papers, so there is nothing to misattribute.

### 3. Fixable weaknesses
1. **Proposal 1 misses where the artifact risk sits.**
   - The recorded RESTART−ONE difference is +2.65 accuracy points for +3.75k tokens. By my arithmetic on the rounded log values, that is U ≈ +0.8, well below the 2.0 U useful-effect threshold. [OBS:experiments/E-0100/results/jobs/score_20261202192942.log] [INFER]
   - A differential unrecorded cost of only about 1.5k tokens would erase that gap. Omitted cost grows with the number of attempts, and RESTART averages about 1.35 attempts against ONE's 1, so the bias runs against RESTART's gain over ONE.
   - The recorded difference against ASC-2 (the project's agreement-stopping baseline) is −0.78 points and −12.8k tokens, a U gap near +5.6. It is robust to cost omission, because ASC-2 runs about 2.6 attempts and under-charging it flatters ASC-2, so the true gap could only grow.
   - The candidate treats "the apparent utility gap" as one quantity. It should split the audit by comparator and report the sign of the bias.
2. **Cheapest check not used.** Zero-token and `error`-finish rows can be counted directly in the 12 stored seed files. The generator already prints a `zero-token` count. That would bound the second-failure cost loss before any log recovery. The first-failure loss stays unobservable.
3. **The "capped replay is not evidence" concern is overstated for generated tokens.** For a prefix-stopped generation, replay cost is exactly `min(tok, cap)` in distribution. The real unpriced quantities are input and prefill tokens across tool turns, tool wall-time and retries. The candidate mentions prefill separately but weights replay too heavily.
4. **ONE and RESTART eligibility asymmetry not analysed.** ONE credits any parsed answer regardless of finish status and without a cap. RESTART credits only `submitted` answers within the cap. The candidate says to preserve both rules but never states that this makes the recorded RESTART gain conservative on that axis. [OBS:poc/restart_confirm.py]
5. **Proposal 2 omits a number already available.** At RESTART's cost of 14.28k tokens, the ONE–ASC-2 chord (50.7% at 10.53k, 54.1% at 27.09k) gives about 51.5%, so the restricted-panel gap is about 1.8 points. ALWAYS-SHORTER (51.9% at 21.06k) lies below that chord. This descriptive screen needs no variance estimate, and its absence makes the stated "falsification screen" look more open than it is. The simultaneous-bounds point (a mixture chosen on the evaluation rows needs a simultaneous confidence region) is correct and valuable.
6. **Proposal 3 has identifiability limits.**
   - Per-problem rates a_i are 170 nuisance parameters with six attempts each, which invites the incidental-parameter bias. The candidate defers this to simulation.
   - A two-piece hazard with a split fixed at 19,000 tokens is a strong shape assumption.
   - Per-problem rates cannot separate within-attempt decline from attempt-level latent frailty. C-0113 is worded as "attempt-level runaway".
   - For the thread's actual decision, a model-free replay of RESTART over caps already answers the policy question. The hazard fit is an indirect route.
7. **Directive misfit.**
   - The 12-03 directives say to prefer fresh, fully logged generation over stored-row diagnostics. They ask T05 to lock one executable pilot-tier prereg with measured baselines and a 10-row dry run.
   - All three proposals are 0 GPU on stored rows, and none specifies fresh baseline arms. Short-m@k, online DeepConf, PHP and PROV2 are listed in C-0100 as comparators, and the candidate mentions them only generically.
   - MathConstruct, C-0115, C-0116 and the "stop attempt 2 once it cannot be shorter" successor are absent.
   - The thread title treats Euler and MathConstruct as equal targets.
8. **No MDE number.** The candidate says the records lack the variance for the corrected frontier or hazard endpoints, yet the E-0100 per-problem rows would give s_D for RESTART−ONE directly. Rule 11 asks for the detectable effect before a run, even a rough one.

### 4. Unique value to keep
- The explicit accounting identity B = 100Δε + 0.5Δm.
- The generator's silent discard of failed-call tokens. This is a real, verified code risk.
- Keeping actual incurred cost separate from counterfactual online-cap cost.
- Optimising the mixture gap over a simultaneous confidence region, and the planted known-answer chord tests.
- Using each of the six fresh attempts once for hazard work rather than the cyclic pairings.
- Treating crashes and context exhaustion as competing events rather than censoring.

### 5. Clarity
- "Audits both directions of correctness disagreement" does not say which two things disagree. It could be recorded versus validated labels, or one arm versus another.
- "ASC-2", "ONE", "ALWAYS-SHORTER", "eulert" and the E-0100 seeds are used without definition.
- The U formula is given, but no recorded utility is stated anywhere to compare against.
- Proposal 3's table row "Neither restricted model fits" lacks a numerical criterion.
- The Neyman–Scott concern is never named.

```verdict
fatal: []
fabrication_suspected: []
unique_value:
  - "Accounting identity ΔU_validated = ΔU_recorded − 100Δε − 0.5Δm separating label error from omitted cost"
  - "Verified code risk: tir_submit.py retry loop discards first-failure tokens and can leave zero-token error records; scorer charges capped replay min(tok, 38000)"
  - "Optimise the baseline-mixture frontier gap over a simultaneous confidence region, so a mixture selected on the evaluation rows is not treated as fixed"
  - "Planted known-answer chord tests for the frontier calculation (candidate on a chord gives gap 0; a third baseline above it shows the candidate below the frontier)"
  - "Hazard diagnostic uses each fresh attempt once with competing-risk handling of crashes and context exhaustion, not the cyclic rotations"
```