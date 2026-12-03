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
