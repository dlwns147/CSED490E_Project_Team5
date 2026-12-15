# Audit E-0226

## Recomputed verdict

**KILL on the registered end-to-end comparison.** GUIDED, DIRECT and GOEDEL closed exactly the same two lemmas, P02 and P05. Both whole-proof baselines used fewer charged tokens than GUIDED. At GUIDED’s mean of 28,557.125 tokens per lemma, the comparator hull therefore reaches 2/16. GUIDED also reaches 2/16, giving a gain of **0/16 = 0**. Each of the 16 individual gain rows is zero.

| Decision row | Locked single-run rule | Value | Reference scorer’s 95% interval | Result |
|---|---|---:|---|---|
| WIN | Gain ≥ 0.1875 | 0 | [0, 0] | Misses by 0.1875. The machine-readable row uses > 0.1874 and also misses. |
| KILL | Gain < 0.001 | 0 | [0, 0] | Meets by 0.001. One additional GUIDED-only closure would move the result to HOLD. |

Neither threshold lies inside the scorer’s interval. That interval is degenerate because every resampled lemma contributes zero. The final amendment specifies one run on a fixed panel, so **run-to-run uncertainty is unmeasured**. The KILL applies to this run.

| Arm | Closed / 16 | Total charged tokens |
|---|---:|---:|
| GUIDED | 2 | 456,914 |
| BLIND | 0 | 45,651 |
| TEAM-SEARCH | 0 | 45,651 |
| DIRECT | 2 | 447,250 |
| DIRECT-LONG | 1 | 316,096 |
| GOEDEL | 2 | 294,200 |
| BIG-GUIDED, measurement only | 2 | 396,916 |
| BIG-DIRECT, measurement only | 2 | 266,865 |

The closure identities, token totals, hull value and gain agree with `metrics.json`. DIRECT-LONG closed P05. Neither route closed a lemma unique to that route. GOEDEL is the cheapest tied decision baseline **by charged tokens**.

## Validity

- **PASS — Coverage.** All eight arms have closure records for P01–P16 in `r1`. Both BIG arms are excluded from the decision hull. Their dev projection was 0.201 GPU-hours against the 4-hour admission limit.
- **PASS — Production scoring.** The main jobs used the production generation and Lean scoring paths. Closure required a committed statement, a faithful verdict, a successful intended-proposition bridge and an accepted ProofAudit over the amended `MatchingProofs.Basic` base. The review record covers 16 statements with two arm-blind reviews each and zero adjudications. The final reference-scorer log agrees with the recomputation. I inspected the code and records without rerunning Lean.
- **FAIL — Independence of fit and evaluation propositions.** The freeze used 12 dev IDs, the panel used 16 different IDs, and the leak scan reported zero hits across 112 prompts. There is nevertheless mathematical overlap. Dev `disjoint_matching_union` and panel P09 both ask whether two matchings with disjoint left and right endpoint images have a matching union. P09 contributed zero gain. The freeze chronology supports the registered public-panel comparison, while the overlap precludes describing every panel proposition as unseen.
- **FAIL — Matched baseline budgets.** The shared statement charge and actual token costs are included correctly. The frozen settings were eight GUIDED expansions, three DIRECT draws and two GOEDEL draws. BLIND and TEAM received a 30-second allowance despite measured dev GUIDED CPU of 0.59 seconds. DIRECT-LONG also used a fixed output cap derived from an average prompt length, so its input-plus-output allowance was approximate. These deviations leave the observed hull intact because DIRECT and GOEDEL each independently attain 2/16 below GUIDED’s token spend.
- **PASS — Registered rival included.** The search and whole-proof comparators were present. DIRECT and GOEDEL support the rival’s prediction of the same easy subset at lower token cost. BLIND and TEAM closed zero, so the literal prediction that *every* arm closes that subset did not hold.
- **FAIL — Exit reconciliation.** The main generation, scoring, BIG, commit and finalization records match their log stamps. Earlier started cancellations have Slurm cancellation messages, and some dependency-cancelled jobs have only manifest notes. At the snapshot, diagnostic generation had START only. Diagnostic scoring and commit also lacked terminal records.
- **PASS — Preregistration lock.** The SHA-256 of `prereg.md` matches `prereg.lock` and the final scorer record: `1c81eb40d1b1daecffa4fe9e9ab6293b678be20e84c2867980961c7d71b00f10`.
- **PASS — Sanity and smoke.** The final sanity rejected forbidden imports, accepted the control proof, and charged the invented lemma exactly one rejection while preserving closure at expansion two. `results/dev_smoke3/` contains the two-task end-to-end smoke for all six decision arms. Its reference-scorer HOLD reflects two units against the production requirement of 16. Smoke and main report the same frozen implementation hash prefix, `0a60cbc669df019e`.
- **FAIL — Proof-stage diagnostic.** The intended-statement diagnostic had started, but no committed results were supplied. Seven shared statements failed faithfulness and four further statements failed the bridge. Only five statements qualified for end-to-end credit. The proof-stage comparison on all 16 intended statements is **unscorable**.
- **FAIL — Figure verification.** `fig226.py` takes the plotted points from the cost table, and finalization logged `figures r1`. Neither rendered panel figure is in the supplied results, so visual agreement could not be checked.
- **FAIL — Complete citation verification.** Five named works resolve to primary records. ReProver is the system introduced in the LeanDojo paper. The bare citation “BIND” lacks enough information to identify the intended work reliably. The earlier internal experiments and imported E-0220 reviewer dependency were outside the supplied packet. [LeanDojo](https://arxiv.org/abs/2306.15626) · [DeepSeek-Prover-V2](https://arxiv.org/abs/2504.21801) · [Goedel-Prover-V2](https://arxiv.org/abs/2508.03613) · [Logic-LM](https://aclanthology.org/2023.findings-emnlp.248/) · [SatLM](https://arxiv.org/abs/2305.09656)

## Code affecting interpretation

Whole-proof generation stops at the first `repl_full_check` pass. The production ProofAudit runs later on the selected body. If the REPL accepts a body that ProofAudit rejects, the implementation can forgo a remaining registered draw. That discrepancy could undercount a whole-proof baseline. The two independently accepted 2/16 baselines already suffice for KILL, and recovering another baseline closure could only strengthen it.

The resource ledger also treats arms differently. `model_arm` records ProofAudit elapsed time separately, but `cmd_commit` excludes that field from model-arm CPU cost. A successful TEAM export instead includes ProofAudit elapsed time in `lean_cpu`. GPU time per arm is apportioned from measured phase totals by request duration. These details matter when choosing a prover on resource cost.

```audit
pass: true
verdict: kill
interval: "WIN and KILL gain = 0, scorer 95% [0, 0] across 16 zero contributions. Run-to-run 95% interval unavailable under the one-run amendment."
blocking: []
nonblocking:
  - class: V
    flip: "kill -> kill for the end-to-end pipeline; proof-stage verdict on intended statements remains unscorable"
    bound: "One additional GUIDED-only closure at the observed hull gives +1/16 = 0.0625 (HOLD); three give +3/16 = 0.1875 (WIN). Eleven shared statements failed a prerequisite for credit. On P09, GOEDEL passed ProofAudit and the reviewers accepted faithfulness, yet the bridge failed."
    finding: "The tie establishes the result for the shared translation-and-proof pipeline. It does not establish that proof search and whole-proof generation perform equally on the 16 intended propositions."
    fix: "Record KILL for the end-to-end estimand. Use the already registered given-statement diagnostic before attributing the tie to the proof methods or classifying the hard lemmas as unresolved within proof budget."
  - class: V
    flip: "kill -> kill; the choice of cheapest tied prover depends on the cost measure"
    bound: "For the same two closures, GOEDEL used 294,200 tokens versus DIRECT's 447,250, but 2,152,735.6 versus 1,610,100 parameter-weighted billion-token units. Reported GPU-plus-CPU seconds were 891.2 for GOEDEL, 674.1 for DIRECT and 255.8 for GUIDED."
    finding: "The registered token comparison selects GOEDEL among tied baselines. A claim that GOEDEL is also cheapest in compute would reverse the recorded ordering, and the resource totals omit model-arm ProofAudit work."
    fix: "Qualify the baseline choice as cheapest by charged tokens. Apply one ProofAudit accounting rule across arms and label the per-arm GPU allocation before using resource totals for a deployment choice."
```