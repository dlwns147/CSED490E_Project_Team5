# 1. Convergent

[INFER] Retain one zero-GPU stored-row diagnostic combining B’s visible/silent accounting with A’s restricted acquisition ceiling and weighting checks. This is a diagnostic preregistration, not a method claim or authorization for GPU generation. [OBS:candidates/A.md] [OBS:candidates/B.md]

Both candidates support:

- [INFER] Reusing the E-0035 panels: Euler 170 problems, seeds 1–6; OR 2,596 problems, seeds 1, 2, 5; MathConstruct 276 instances, OWN-EF seeds 1–12. Average ordered distinct pairs within each problem and preserve source-problem clustering.
- [INFER] Separating acquisition cost from terminal selection quality, reporting accuracy and \(U=100\,acc-0.5\,ktok\), and distinguishing oracle opportunity from achievable utility.
- [INFER] Auditing labels, specifications, and cost accounting before attributing opportunity to a mechanism. Finish reasons, truncation, execution provenance, and unavailable logits must remain explicit.
- [INFER] Keeping infeasible, falsified, and imprecise outcomes separate. Stored seeds do not establish replication on new sessions.

[OBS:STATE.yaml] The top-level stage is **S1**; the latest history transition records S3. Both reviews correct A’s claim that the top-level state says S3. This synthesis follows the S1 run information in `PROMPT.md`.

# 2. Divergent

**A — retained**

[INFER] For \(V=100(1-Y_1)Y_2-c_2\), and the fixed first-attempt partition \(Z=\mathbf1\{\text{finish=submitted}\}\),

\[
m_z=E[\mathbf1\{Z=z\}V],\qquad
A_Z=\sum_z(m_z)_+,\qquad
\max(0,E[V])\le A_Z\le E[V_+].
\]

Retain \(E[V],m_0,m_1,A_Z\) as registered secondary metrics. Propagate simultaneous intervals for the linear means through the positive part; do not bootstrap the kink directly. Conclusions concern this partition with free perfect terminal selection only. [OBS:candidates/A.md] [OBS:reviews/R2.md]

[INFER] Retain the matched-pair identity

\[
G_{\rm TOK}=100E[d_i(r_i-\tfrac12)]-E[c_2].
\]

E-0040’s unweighted mean discrimination cannot be substituted for the discordance-weighted expression. Its original first-two-attempt descriptive utility must also remain distinct from the all-ordered-pair estimand. [OBS:reviews/R1.md] [OBS:reviews/R2.md]

**B — retained with restricted interpretation**

[INFER] Retain the visible/silent headroom decomposition and

\[
\begin{aligned}
S_1&=E[Q(1-Y_1)(100Y_2-c_2)],\\
S_0&=E[QY_1(100(1-Y_2)+c_2)],\\
\pi_u&=E[Q],
\end{aligned}
\]

where \(Q\) denotes B’s operational silent stratum. These are accounting quantities. The expression

\[
tS_1-fS_0-c_v\pi_u
\]

is retained only for a restricted model whose flag probabilities are constant within the relevant correctness strata and whose expected checking cost is \(c_v\). Its extension to arbitrary checkers remains disputed. [OBS:candidates/B.md] [OBS:reviews/R2.md]

[INFER] Retain B’s MathConstruct sensitivity proposal: submitted-only pairs, suspicious-row exclusions, and within-versus-across seed blocks. Exclusions are sensitivity analyses, not replacement gold-label audits; mechanisms may coexist. [OBS:reviews/R1.md] [OBS:reviews/R2.md]

[OBS:reviews/R1.md] R1 retained B’s approximate cost/slack calculations but identified inconsistent conventions in the \(J^*\) column. [INFER] Preserve the qualitative cost constraint, especially for OR, without using those approximate thresholds or headroom-derived MDEs as new-policy power gates.

# 3. Conflicts

| Conflict | Positions preserved | Cheapest resolving action and cost |
|---|---|---|
| A’s information gain | [OBS:reviews/R1.md] R1 calls A’s principal negative branch effectively precluded by existing point estimates. [OBS:reviews/R2.md] R2 considers the restricted ceiling sound but unfinished. | [INFER] Register exact \(E[V]\), \(m_z\), and propagated \(A_Z\) intervals as secondary outputs of the same stored-row pass. Zero GPU; included in the CPU budget. No broad C-0047 decision follows. |
| Universal checker frontier | [OBS:reviews/R1.md] R1 treats \(S_1\) as a class-wide feasibility ceiling. [OBS:reviews/R2.md] R2 rejects that interpretation under heterogeneous recoverability and costs. | [INFER] Execute homogeneous and heterogeneous synthetic verdict tables in the preregistration. Compare exact reward-weighted utility with the factored expression. Zero GPU. Until reviewed, retain only the restricted-model interpretation. |
| Whether \(J=t-f\) identifies utility | [OBS:candidates/B.md] B proposes a \(J^*\) gate. [OBS:reviews/R2.md] R2 requires separate \(t,f\), reward weighting, and expected costs. | [INFER] Execute matched-\(J\), different-\(f\) synthetic tables, reporting both exact utility and the restricted formula. Zero GPU, scheduled below. |
| Learned gates versus ceilings | [OBS:candidates/B.md] B uses cross-fitted gates and empirical difficulty bands for exclusions. [OBS:reviews/R2.md] R2 rejects those exclusions. | [INFER] Execute a finite-cell gate-recovery control comparing a deliberately misspecified gate with the enumerated optimum. Zero GPU. Realistic-selector evaluation requires a later preregistration. |
| ALGO benchmark attribution | [OBS:reviews/R1.md] R1 disputes B’s “88% on code-contest problems”; R2 accepts the abstract-level attribution. | [FACT:arXiv:2305.14591] The resolving literature check was completed this session: Table 1 reports 88.5% for LeetCode and 72.0% for CodeContests. Use the benchmark-specific figures from [*ALGO: Synthesizing Algorithmic Programs with LLM-Generated Oracle Verifiers*](https://arxiv.org/html/2305.14591v3). Zero GPU. |

[OBS:reviews/R1.md] R1 also reports that PROV2’s unseen-seed result is \(+1.85[-0.43,+4.31]\) U and that the arms are independent samples. [INFER] The historical \(+1.93\) U result is not an established paired comparator advantage. The preregistration evaluates the frozen visible gate directly on its declared ordered-pair distribution.

# 4. Dropped

| Item | Disposition and review reason |
|---|---|
| A’s ceiling as the sole top experiment | [INFER] Demoted to secondary accounting because R1 disputes its information gain; retained mathematically as requested by R2. |
| Universal checker exclusion from \(UCL(S_1)<2\), and its proposed graveyard entry | [INFER] Removed because R2 identifies a fatal factorization/scope problem. A negative result excludes only the explicitly restricted model. |
| \(J\)-only utility thresholds and conversion of an existing judge’s pairwise accuracy into \(J\) | [INFER] Removed because the required selector convention and weighting are unspecified. |
| Six-cell \(A_{\rm early}\), noisy \(D_p\), and BB comparison as primary exclusion tests | [INFER] Deferred: R1 identifies low incremental information; R2 identifies invalid ceiling interpretations and a mismatch with C-0046’s actual falsifier. |
| Immediate realistic-selector replacement of C-0047 | [INFER] Deferred, not silently substituted. R1’s recommendation requires a separately frozen gate/selector, pair distribution, full costs, and clustered power. The current synthesis does not rewrite the hypothesis after inspecting outcomes. |
| R1’s fixed-realistic-selector cells for directive class (b) | [INFER] Assigned to the next S1 design after this accounting diagnostic and validity review. A’s ceiling and TOK reconciliation remain here, but neither is presented as a feasible pre-payment method. |
| Immediate CHECK-J GPU run | [INFER] Deferred because R2 identifies an invalid utility gate and unsupported power calculation. R1 additionally requests an anchoring pilot and a derived shared-misconception model. |
| B’s proposed \(J_{\rm sil}\le0.2\) hypothesis | [INFER] Not added: R1 identifies an asserted, rather than derived, threshold. A later model may examine \(J_{\rm sil}=(1-\rho)J_{\rm ind}\), but must identify or predict \(\rho\). |
| Mechanism conclusions from headroom location or a CI covering chance | [INFER] Removed: neither establishes same-model correlation, disappearance of signal, or a unique explanation. |
| Mutated-answer checker control as evidence of semantic checking | [INFER] Retained only for a later CHECK-J plumbing test; R2 notes that unchanged code exposes an easier answer/code mismatch. |

[INFER] No graveyard item is revived. No new proof experiment is introduced because neither candidate supplies one for this synthesis.

# 5. Ranked shortlist

1. **Restricted STRAT-LEDGER, with A’s secondary ceiling and reconciliation.** [INFER] One stored-row pass preserves the reviewed accounting contributions and directly schedules the disputed-model controls. Zero GPU; highest priority by decision relevance and incremental CPU cost.
2. **DISCORD-STRAT plus specification audit.** [INFER] B’s submitted-only, suspicious-row, and seed-block sensitivities can clarify C-0054’s scope, but require separate registration before execution.
3. **Repaired CHECK-J.** [INFER] Deferred until exact reward-weighted utility, expected checking cost, anchoring controls, and problem-clustered power are specified. B estimates 3–5 GPU-hours with an 8 GPU-hour cap; that estimate remains speculative, and its proposed 50-call pilot requires separate authorization through registration.

[INFER] The top proposal beats the others because it reuses the established panels, retains both candidates’ surviving contributions, and resolves model-accounting disagreements before new generation. No division by zero GPU cost is used to rank zero-GPU alternatives.

# 6. Knowledge updates

[INFER] Add an open question, not an unmeasured observation. Keep C-0035 and C-0049 parked, C-0046 and C-0047 hypothesized, and C-0054’s existing supported status and recorded-label scope unchanged. No new supported/refuted claims are justified by synthesis.

```claims-jsonl
{"op":"add","id":"C-0055","kind":"question","statement":"On the frozen E-0035 panels, what are the visible/silent headroom decomposition, the restricted homogeneous-checker quantities S1, S0 and pi_u, and the submitted-status acquisition ceiling with free perfect terminal selection?","status":"open","evidence":[{"type":"log","ref":"candidates/A.md"},{"type":"log","ref":"candidates/B.md"},{"type":"log","ref":"reviews/R1.md"},{"type":"log","ref":"reviews/R2.md"}],"parents":["C-0046","C-0047","C-0048","C-0049","C-0054"],"predictions":["Under the explicitly restricted constant-rate checker model, incremental utility is t*S1-f*S0-c_v*pi_u; arbitrary checker utility must instead retain reward-weighted flag expectations.","For the frozen submitted-status partition, max(0,E[V]) <= A_Z <= E[max(V,0)]; this is an oracle-selection opportunity, not achieved policy utility."],"falsified_by":"This is an open accounting question. Failed controls or missing required records are infeasible; intervals crossing the registered boundary are imprecise. No universal checker or pre-payment-gate exclusion follows.","source":"both"}
```

[INFER] No duplicate reference entry or literature-matrix row is needed; the verified ALGO reference already exists in the ledger.

~~~prereg
# Preregistration — Restricted STRAT-LEDGER

[INFER] This specification incorporates the repairs requested in check_feedback.md. Claude implements and executes it; Codex reviews the implementation and resulting artifacts. The orchestrator assigns the experiment ID and records hashes through its normal registration process.

- Type: diagnostic.
- Target claims: C-0055; contextual relevance to C-0046, C-0047, C-0048, C-0049 and C-0054.
- Question: How much recorded utility opportunity lies in the operational silent stratum, and what do the restricted checker model and submitted-status acquisition partition permit?

## Hypotheses under test & predictions

[INFER] These are scoped quantitative alternatives for the diagnostic, not new method claims.

| Alternative | Prediction | Contrary result |
|---|---|---|
| Restricted silent-checker opportunity exceeds the useful-effect threshold | S1 > 2 U for a perfect, free checker that flags every silent wrong attempt and replaces it | S1 < 2 U |
| Submitted-status oracle opportunity exceeds the threshold | A_Z > 2 U | A_Z < 2 U |
| Factored checker accounting under constant rates | Exact expected reward equals t*S1-f*S0-c_v*pi_u | A discrepancy indicates an implementation failure under the planted assumptions |

[INFER] Heterogeneous checker controls test the disputed extension of the factorization. They do not test whether real checkers satisfy its assumptions.

## Design

### Manipulated variable

[INFER] None on real data. Recompute frozen accounting functionals on stored attempts. Synthetic controls manipulate correctness, costs, flag dependence and gate recovery.

### Controlled variables and manifest

[INFER] Use the E-0035 population and headroom.load() validation conventions:

| Family | Population and seeds | Files |
|---|---|---|
| Euler | 170 problems; seeds 1–6 | tirsub3_S0_{set}_medium_s{seed}.jsonl for set in {euler,eulert} |
| OR | 2,596 problems; seeds {1,2,5} | tirsub3_S0_{set}_medium_s{seed}.jsonl for the frozen vsimpl_or.SETS |
| MathConstruct | 276 instances; seeds 1–12 | tirsubf_OWN_mcong_medium_s{seed}.jsonl |

[INFER] Resolve files through the same tir_native.R configuration as E-0035. Before outcome analysis, freeze the sorted file list, file hashes, task-population hashes, dependency hashes and row-key conventions. Missing population rows, duplicate problem/seed rows, nonfinite or negative costs, or missing required metadata make the affected endpoint infeasible; do not substitute another panel.

[INFER] Proposed implementation: ~/SJ/POSTECH/nlp/poc/stratledger.py. Reuse headroom.load() for correctness, normalized answers, costs and cluster maps. Join raw metadata by family/problem/seed. Reuse discord.py's existing FIN and PROV definitions after strict validation, without adopting its weaker duplicate handling.

[INFER] Euler clusters follow the E-0035 problem-ID map; OR clusters are (set,id); MathConstruct clusters are source IDs before "__". Preserve every attempt and instance belonging to a resampled cluster. Instance weighting remains E-0035's weighting.

### Fixed comparators

[INFER] ONE is attempt 1. VISIBLE-REPLACE buys attempt 2 exactly when attempt 1 is visibly flagged and returns attempt 2; otherwise it returns attempt 1. There is no terminal oracle in this comparator.

[INFER] These are fixed accounting comparators. No claim of superiority over the strongest measured research baseline is permitted. Historical PHP, ASC-2 and PROV2 results supply context only.

### Strata and pair distribution

[INFER] Average all ordered distinct seed pairs within each problem, then average problems/instances with the frozen clustering.

[INFER] Visible means:
- Euler/OR: finish is not "submitted", or normalized final is absent, or stored PROV is false.
- MathConstruct: finish is not "submitted".

[INFER] Q=1-visible. This is an operational partition, not proof that a MathConstruct attempt executed a valid self-check. Missing finish metadata is not "not submitted." Missing Euler/OR output metadata is not negative provenance. Stored truncated output remains censored provenance, explicitly reported.

[INFER] Independently define Z=1{finish=="submitted"} for A's secondary partition.

## Metrics

[INFER] Let c_j=0.5*recorded_out_tokens_j/1000 and V=100(1-Y1)Y2-c2.

### Primary accounting endpoints

[INFER] Report S1, S0 and pi_u for each family:

S1 = E[Q(1-Y1)(100Y2-c2)]
S0 = E[QY1(100(1-Y2)+c2)]
pi_u = E[Q].

[INFER] Decisions against 2 U concern S1 only. S0 and pi_u parameterize the restricted frontier; they are not themselves utility gains.

[INFER] For an actual flag F and check cost C_v, retain the exact expression:

G_exact = E[QF{100(Y2-Y1)-c2}] - E[Q C_v].

[INFER] Use t*S1-f*S0-c_v*pi_u only under the registered constant-rate assumptions. Do not infer utility from J alone.

### Registered secondary endpoints

[INFER] Report:
- E[V], m0, m1 and A_Z=max(0,m0)+max(0,m1).
- H=E[V_+], H_vis=E[(1-Q)V_+], H_sil=E[Q V_+].
- Rescue probability, acquisition cost, and accuracy separately.
- Accuracy, recorded tokens and U for ONE and VISIBLE-REPLACE.
- All-ordered-pair shorter-attempt selection utility, ties retaining attempt 1, and its discordance-weighted algebraic reconciliation.
- Raw finish/error categories, token distributions, generation truncation, stored code/output truncation, and available lineage metadata. Unavailable logits are reported as unavailable.

[INFER] Check H=H_vis+H_sil. Do not equate the all-pair TOK result with E-0040's first-two-attempt descriptive result.

## Inference and numerical power gate

[INFER] Use 20,000 paired cluster-bootstrap resamples per family, preserving all endpoints jointly within each resample. Seed: 20261202. Resample clusters uniformly with replacement and compute the ratio of resampled instance-contribution sums to resampled instance counts.

[INFER] Allocate familywise alpha:
- Primary: 0.04 across nine linear endpoints, giving percentile tails 0.04/18.
- Secondary: 0.01 across six m_z endpoints, giving tails 0.01/12.

[INFER] For the secondary ceiling propagate:
L(A_Z)=sum_z max(0,L(m_z));
U(A_Z)=sum_z max(0,U(m_z)).
Obtain the E[V] interval by summing the m_z interval endpoints. Other secondary quantities are descriptive unless explicitly covered above.

[INFER] Before inferential reporting, Claude performs a variance-only preflight for S1. Let SE_boot be the standard deviation of its cluster-bootstrap means and define s_D=sqrt(n_clusters)*SE_boot. Report MDE≈2.80*s_D/sqrt(n_clusters).

[INFER] The fixed planning alternative is S1=3 U, a 1-U margin above the 2-U boundary. A family proceeds to threshold inference only if BOTH:
1. 2.80*SE_boot <= 1.0 U;
2. z_(1-0.04/18)*SE_boot <= 1.0 U.

[SPEC] This planning margin is an assumption, not a measured effect. R1's approximate silent-error-share break-evens—Euler 0.40, OR 0.72, MathConstruct 0.32—motivate testing a modest margin rather than assuming the entire hindsight gap is recoverable. They do not establish actual power or homogeneous costs.

[INFER] Freeze the gate before preflight. Do not relax it after inspecting means. A failed gate yields "underpowered; redesign before inferential run." Adding seeds is not automatically adding independent clusters. E-0035 headroom intervals are not substituted for S1 variance.

## Known-answer / sanity tests

[INFER] All numeric values below define synthetic controls; none are new empirical measurements.

### KA-0: stored-result reproduction

[INFER] Reproduce E-0035 K=2 headroom, matching the reported two-decimal values +7.14 / +2.85 / +6.45 U. Compare the pair implementation with headroom.py's ordered-triple implementation within 1e-9 on identical inputs; the third position is irrelevant to K=2. Verify H_vis+H_sil=H within 1e-9.

### KA-1: fully specified clustered generator

[INFER] Generate 200 replicates. Family configurations:
- Euler-like: 170 clusters, one instance per cluster, six attempts.
- OR-like: 2,596 clusters, one instance per cluster, three attempts.
- MathConstruct-like: 92 clusters, three instances per cluster, twelve attempts.

[INFER] For every cluster set p_i=1/2. Independently draw each attempt's Y~Bernoulli(1/2) and Q~Bernoulli(0.6), with constant c=40 U. For the MathConstruct-like configuration, copy the cluster's complete attempt table to its three instances, deliberately creating perfect within-cluster dependence.

[INFER] The analytic truths are:
S1=0.6*(1/2)*(50-40)=3 U;
S0=0.6*(1/2)*(50+40)=27 U;
pi_u=0.6.

[INFER] Run a second configuration with c=60 U:
S1=-3 U; S0=33 U; pi_u=0.6.
These high synthetic costs are stress tests, not estimates of real token usage.

[INFER] Use NumPy PCG64; generator seed 700000+1000*configuration+10*replicate+family_index. Use a separate bootstrap stream seeded 800000+1000*configuration+10*replicate+family_index.

[INFER] Apply the registered nine-endpoint primary interval procedure. Each configuration passes if all nine truths are jointly covered in at least 184/200 replicates. Require the planted 3-U endpoint to be inside its interval at that same joint-coverage rate; do not require every replicate to reject the 2-U boundary.

### KA-2: A's finite-cell controls

[INFER] At cluster level generate independent Z~Bernoulli(1/2) and epsilon taking -1,+1 with equal probability. Use the same family cluster sizes and copied-instance convention as KA-1.

[INFER] Test three configurations:
1. V=6+epsilon when Z=0 and -6+epsilon when Z=1:
   m0=3, m1=-3, E[V]=0, A_Z=3.
2. V=-6+epsilon in both cells:
   m0=m1=-3, A_Z=0.
3. V=epsilon when Z=0 and -6+epsilon when Z=1:
   m0=0, m1=-3, A_Z=0.

[INFER] Use 200 replicates and the registered six-endpoint secondary intervals, with generator seeds starting at 900000 and bootstrap seeds at 1000000 using KA-1's indexing formula. Require joint coverage of the linear means and propagated ceilings in at least 184/200 replicates per configuration.

### KA-3: scheduled conflict-resolving tables

[INFER] Enumerate these synthetic tables exactly; use tolerance 1e-9.

1. Homogeneous factorization: use the four equally weighted (Y1,Y2) combinations, Q=1 and c2=2. Apply constant t,f by fractional flag weights. Exact utility must equal the factored expression.
2. Heterogeneous flagging: two equally weighted silent-wrong rows, c2=10, Y2 respectively 1 and 0; flag only the first. Record exact reward and t*S1 separately. Require the implementation to reproduce the separately enumerated values rather than force equality.
3. Matched J: on control 1 compare (t,f)=(0.5,0) with (1,0.5), zero checking cost. Both have J=0.5. Report each exact utility and check its own factored expression.
4. Gate recovery: use KA-2 configuration 1. Enumerate all four binary cell gates. The optimum has value 3 U; an always-acquire gate has value 0. Verify that the implementation does not label the latter an upper bound.
5. Correctness-independent selector: average both selection positions equally. Before acquisition cost the matched selection advantage is zero.

[INFER] These controls run before any real-data conclusion, within this preregistration. They are not deferred unscheduled work.

## Evaluation validity and cost sensitivity

[INFER] Preserve the recorded-label/cost result as such. Before substantive interpretation, Claude audits up to 30 distinct contributing disagreement pairs per family, selecting the largest absolute per-pair S1 contributions first, with ties broken by sorted problem ID and seeds. If fewer exist, audit all. Inspect statement, final answer, gold/checker behavior and available execution records; unresolved cases remain unresolved.

[INFER] This targeted audit is not a representative defect-rate estimate. A clean sample does not certify the whole panel. Record corrections separately; do not silently replace original labels.

[INFER] Repeat accounting with E-0035's cost sensitivity: zero-token or error-finish rows receive the family's maximum recorded attempt-token charge. A changed threshold classification becomes imprecise.

[INFER] Every incurred generation stage must be charged when available. Missing input, discarded-work or other stage costs restrict the report to recorded-output-token utility; no full-cost method-success claim follows.

## Decision rule

| Outcome | Interpretation | Claim status change | Next stage |
|---|---|---|---|
| Required metadata, reproduction or synthetic controls fail | Infeasible implementation or endpoint | No mechanism change | S1 repair |
| Numerical power gate fails | Underpowered before threshold inference | No support/refutation | S1 redesign |
| S1 lower simultaneous limit >2 | Opportunity for the restricted perfect/free silent-error replacement model | Record scoped accounting result after audit; no universal checker claim | S2 gap review |
| S1 upper simultaneous limit <2 | Restricted model cannot clear 2 U | No class-wide graveyard entry | S2 gap review |
| S1 interval includes 2 | Imprecise | Keep question open | S1 or S2 according to remaining uncertainty |
| A_Z interval wholly above/below 2 | Opportunity/exclusion only for submitted-status acquisition with oracle terminal selection | Do not directly support/refute broad C-0047 | S2 |
| Label/cost uncertainty can change interpretation | Recorded-data finding only | Preserve C-0054's existing scope | Evaluation repair before method attribution |

[INFER] Class (b) remains assigned to a later S1 preregistration with a fixed realizable selector and held-out gate evaluation. CHECK-J remains deferred until its exact utility model, expected cost and clustered power are repaired.

## Budget

- Max GPU-hours: 0.
- Max wall-clock: 1 hour for automated controls and stored-row analysis; 1 additional hour for the bounded manual audit.
- [SPEC] Completion within these caps is unmeasured. Exceeding a cap produces an incomplete/infeasible stage, not permission to reduce resamples or change acceptance thresholds.

## Pseudocode

```text
Claude freezes implementation, dependency hashes and manifest
run KA-1, KA-2 and KA-3
stop if any registered control fails

load exact E-0035 populations with strict validation
join required raw metadata by explicit keys
run KA-0
stop affected endpoint on missing metadata or reproduction failure

form per-instance ordered-pair contributions
run variance-only cluster-bootstrap preflight
record fixed power-gate outcomes before reporting means

for passing families:
    compute primary simultaneous intervals
    compute m-cell intervals and propagate A_Z
    report descriptive accounting and trace summaries
    repeat fixed cost sensitivity

Claude performs bounded specification/accounting audit
classify infeasible, underpowered, imprecise or scoped finding
Codex reviews artifacts without producing new measurements
```
~~~