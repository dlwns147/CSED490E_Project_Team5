Recommend two diagnostics, in this order. Both require **0 GPU-hours**, so their information-per-GPU-hour ratios do not distinguish them; the ranking uses expected decision value and CPU cost. These are experiment designs, not new results or method proposals. No code, labels, measurements, or files were produced. [SPEC]

**1. Fully priced hindsight headroom on stored computation trajectories**

**Targets.** C-0025 and C-0033. This determines whether further investigation of C-0029 and C-0034–C-0035 has useful headroom to explain; it does not test signal conversion itself. [OBS:knowledge/claims.jsonl]

**Mathematical model and measurement.** For a fixed family, trajectory class, and \(K\in\{2,3\}\), let \(y_{i\ell}\) denote correctness of candidate \(\ell\), and \(T_{ij}\) the cumulative ktokens charged through prefix \(j\), including retries and discarded work. Define

\[
u_{ij}=100\max_{\ell\le j}y_{i\ell}-0.5T_{ij},
\qquad
O_{iK}=\max_{j\le K}u_{ij},
\qquad
B_{K,b}=\frac1n\sum_i[O_{iK}-U_i(b)].
\]

This is a prefix hindsight oracle: selecting an answer requires paying for every preceding acquisition. For a static bought pool, use \(100\max_{\ell\le K}y_{i\ell}-0.5T_{iK}\) instead, and report that class separately. Maximizing individually priced attempts would incorrectly make discarded attempts free. [INFER]

Every feasible policy restricted to the same recorded acquisition path satisfies \(U_i(\pi)\le O_{iK}\). Thus a sufficiently small upper bound can exclude useful improvement within that class; a large bound establishes opportunity, not an implementable selector. [INFER]

| Competing explanation | Quantitative prediction | Consequence |
|---|---|---|
| C-0033: insufficient useful headroom | \(B_{K,*}<2\), where \(B_{K,*}=\min_b B_{K,b}\) over eligible fixed comparators | A covered upper bound below 2 supports the scoped hypothesis. |
| Useful headroom exists | \(B_{K,*}>2\) | A covered lower bound above 2 contradicts scoped C-0033. |
| Headroom exists but signals cannot exploit it | Same headroom prediction as useful signals | This experiment cannot distinguish C-0034 from C-0035; both remain deferred. |

[OBS:knowledge/claims.jsonl] [INFER]

**Smallest setup and manifest.** Claude should freeze the following source manifest before computing contrasts. Paths below are relative to the project root, except the NAS data root. The filenames are source specifications, not a claim that their contents were inventoried here. [OBS:context/code_pointers.md]

| Population | Frozen source specification |
|---|---|
| Euler | `/NAS/SJ/POSTECH/nlp/results/x44/tirsub3_S0_{euler,eulert}_medium_s{1..6}.jsonl`; problem key `(set,id)`. |
| MathConstruct | Same root, `tirsubf_OWN_mcong_medium_s{1..12}.jsonl`; keep the OWN-EF population separate from other harnesses and model sizes. |
| OR | Same root, S0 files for seeds `1,2,5`, with sets defined by `poc/vsimpl_or.py`; corrected PHP from the E-0026 `poc/php_or_r.py` recipe. |
| OEIS-REF | Same root, `agg/oeisref_REF_s*.jsonl`; include only matching REF configurations with sufficient independent seeds. Uncorrected OEIS rows cannot fill missing REF seeds. |

[OBS:~/SJ/POSTECH/nlp/poc/theory_fit.py] [OBS:~/SJ/POSTECH/nlp/poc/oeis_ref.py] [OBS:~/SJ/POSTECH/nlp/host/rloop/experiments/E-0026/prereg.md]

Freeze all eligible ordered independent-seed tuples, average their contrasts within each problem, and bootstrap problems—not tuples. PHP continuations remain separate acquisition paths. Freeze file hashes, row offsets, model/settings, session provenance, comparator support, token fields and grading versions. Conflicting duplicate rows or missing acquisition costs make the affected comparison infeasible; do not silently discard expensive failures. [SPEC]

**Comparators fixed in advance:** PHP where stored, and ASC-2, reported separately. There are two necessary compatibility checks:

- The inspected ASC-2 implementation can buy a third attempt after disagreement. Its full recipe belongs in \(K=3\); a capped \(K=2\) version must be explicitly named and defined as such.
- PHP uses hinted acquisitions. Comparing an independent-path oracle against PHP is a useful cross-recipe contrast, but is not a same-class bound. A PHP-path oracle must use its stored hinted prefixes. Missing counterfactual continuations cannot be supplied by independent seeds.

[OBS:~/SJ/POSTECH/nlp/poc/asc2_offline.py] [OBS:~/SJ/POSTECH/nlp/poc/php_eul.py] [INFER]

Use `poc/or_reader.py` for OR answer reading throughout. The old ASC-2 script documents an OR grading defect, and the gold-dependent corrected PHP implementation is superseded; neither should be executed unchanged as the diagnostic scorer. Claude should implement a dedicated analysis driver, proposed path `poc/headroom_priced.py`, using the verified recipe definitions. That driver does not yet constitute a verified executable artifact. [OBS:~/SJ/POSTECH/nlp/poc/asc2_offline.py] [OBS:~/SJ/POSTECH/nlp/host/rloop/experiments/E-0026/prereg.md] [SPEC]

**Evaluation and inference.**

- Claude audits a deterministic hash-selected sample of up to 20 oracle–comparator answer disagreements per cell against the statement and gold/checker. Unresolved labels receive worst-case sensitivity bounds; the audit sample does not estimate population defect prevalence. [SPEC]
- Use 10,000 paired problem-cluster bootstrap resamples. Freeze the supported contrast family before outcome analysis; apply Holm correction to directional tests against 2 U. Report conservative simultaneous bootstrap intervals using Bonferroni allocation over that same family. Bounds for \(B_{K,*}\) are \([\min_b L_b,\min_b U_b]\). [SPEC] [INFER]
- Before interpreting means, Claude reports \(n,s_D\), bootstrap SE, and \(\mathrm{MDE}\approx2.80s_D/\sqrt n\), plus the multiplicity-adjusted detectable effect. The design resolution is 2 U; detecting departure from the 2-U boundary requires power for the distance from that boundary. Actual power is unknown until this preflight. Underpowered cells cannot support an absence-of-headroom claim or launch a method PoC. [INFER]
- Report accuracy, fully charged U, tokens, finish reasons, truncation, execution provenance and failure kinds. Summarize stored logits only where available; do not fabricate missing confidence traces. [SPEC]

**Known-answer check.** Use a synthetic population in which every candidate is correct, the first prefix costs 2 ktokens, and the fixed comparator costs 8 ktokens. The prefix oracle’s planted headroom is exactly \(0.5(8-2)=3\) U. Require the estimate and interval to recover 3 U. Add an all-wrong, positive-cost case to catch free-discarded-attempt accounting. These are synthetic design values, not measurements. [SPEC] [INFER]

**Cost and decisions.** Proposed ceiling: 0 GPU-hours and 8 CPU-hours; feasibility remains unmeasured. Covered upper bound below 2 → scoped support for C-0033; covered lower bound above 2 → scoped falsification. Either informative outcome proceeds to S2 gap review. An interval spanning 2 is imprecise; missing costs, incompatible classes or failed sanity checks are infeasible. Neither outcome updates C-0034/C-0035 or establishes superiority over baselines outside the frozen comparator set. [SPEC] [INFER]

**2. G1 development unchanged-artifact resource ladder**

**Targets.** C-0036 versus the invalid-artifact component of C-0037, addressing C-0026. Missing-general-lemma explanations remain outside this experiment. [OBS:knowledge/claims.jsonl]

**Mathematical model.**

\[
Y_i(\mathbf H)=V_i\prod_q\mathbf1\{h_{iq}\le H_q\},
\]

where \(V_i\) indicates a valid artifact and \(h_{iq}\) its required recursion, heartbeat or wall-time resource. Raising limits can recover a valid artifact; it cannot repair an invalid proof. Valid artifacts beyond the entire ladder also remain unaccepted. [INFER]

| Explanation | Prediction under the frozen ladder |
|---|---|
| C-0036 finite-ladder resource explanation | At least one unchanged eligible artifact recovers; report the \(N=10^4\) stratum separately. |
| Universal structural invalidity within the selected artifacts | Zero recoveries, potentially with non-resource errors exposed. |
| Validity with requirements beyond the ladder | Zero recoveries with persistent resource failures; observationally unresolved. |

[OBS:knowledge/claims.jsonl] [INFER]

**Smallest setup and manifest.** Use stored `lean_goedel_kitg_dev.jsonl` attempts matched to `host/proof/kit_gen/dev.jsonl`: G1, \(N\ge10^4\), complete stored proof body, and recorded recursion/heartbeat/timeout failure. Exclude generation-truncated bodies and keep exclusions explicit. Freeze `(statement ID, sample ID, body hash, source row)`, original limits, Lean/Mathlib versions and original failure strata. The expected local results path was absent here; Claude must resolve the archived source rather than substitute another run. [OBS:context/code_pointers.md] [OBS:~/SJ/POSTECH/nlp/host/PROOF.md] [SPEC]

**Frozen intervention.** Replay the original limits first. Then test each resource coordinate separately at multipliers 2, 4 and 8, holding the others fixed, followed by a joint \(8\times\) endpoint. Stop checking an artifact once accepted. Preserve theorem and proof-body bytes; record resource settings outside the body. If an internal option overrides the intervention, classify that coordinate as unmanipulable under this unchanged-artifact design. Use identical hardware allocation and memory limits. [SPEC]

Claude’s proposed driver is `host/proof/kit_gen/resource_ladder.py`, using `poc/run_lean.py` and the acceptance rules in `host/proof/kit_gen/score.py`. Every accepted result needs the frozen statement and standard-axiom check, including any timeout fallback path. No proof repair, new lemma, tactic substitution or model generation is permitted in this diagnostic. [OBS:~/SJ/POSTECH/nlp/poc/run_lean.py] [OBS:~/SJ/POSTECH/nlp/host/proof/kit_gen/score.py] [SPEC]

**Known-answer checks.** A planted valid proof deliberately blocked by a low resource setting must recover; a false-count counterpart must remain rejected. Previously accepted development artifacts must reproduce acceptance. All controls use the same checker and resource-setting mechanism as experimental artifacts. [SPEC]

**Metrics and inference.** Report recoveries and denominators by original error, G1 kind and size tier; also report error transitions, CPU time, peak memory and effective limits. Keep attempt recovery separate from statement success. On an identical generation portfolio, unchanged token expenditure implies \(\Delta U=100\Delta\mathrm{acc}\); CPU cost is reported separately, not treated as free operationally. [INFER]

The primary claim is finite-set existence, so a complete census needs no sampling MDE to establish that an artifact recovered. It does not license a population recovery rate. Any later population comparison requires the prescribed paired problem-clustered MDE preflight. The scaling prediction \(N_{\max}(rH)=r^{1/p}N_{\max}(H)\) remains untested without separately calibrated route-specific \(p\). [INFER]

**Cost and decisions.** Proposed ceiling: 0 GPU-hours and 8 Slurm CPU-hours. Claude must calculate the worst-case manifest runtime before submission; if it exceeds the ceiling, the complete ladder is infeasible under this allocation. A partial run cannot falsify the at-least-one-recovery prediction. [SPEC]

A recovery supports a local resource explanation and contradicts universal invalidity for that artifact → S2. Zero recoveries after complete execution and passing controls falsifies only the frozen finite-ladder recovery prediction. It does not establish invalidity, a missing lemma, or impossibility at larger limits. Persistent resource censoring remains unresolved → S1 redesign. [INFER]

**Why the top proposal beats the others**

The computation diagnostic can eliminate or justify further work across several families before paying for new generations or signal-policy fitting. The proof ladder supplies sharper artifact-level causal evidence, but finite-ladder non-recovery leaves important explanations indistinguishable. Neither diagnostic revives a graveyard method, and neither by itself constitutes the methods-paper result required by the charter. [OBS:CHARTER.md] [OBS:knowledge/graveyard.jsonl] [INFER]