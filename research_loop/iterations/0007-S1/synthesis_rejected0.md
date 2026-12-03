## 1. Convergent

[INFER] Retain a **zero-GPU stored-row diagnostic**, combining B’s visible/silent accounting with A’s restrictions on interpretation. Neither candidate establishes an achievable method gain. Agreement between candidates is not evidence.

- [OBS:candidates/A.md] [OBS:candidates/B.md] Both use the E-0035 panels: Euler, 170 problems and seeds 1–6; OR, 2,596 problems and seeds {1,2,5}; MathConstruct, 276 instances and OWN-EF seeds 1–12. Both average ordered distinct attempt pairs within problems and cluster MathConstruct by source problem.
- [INFER] Both distinguish hindsight opportunity from its conversion into useful decisions. Report accuracy, charged tokens, and \(U=100\,acc-0.5\,ktok\), keeping recorded-cost conclusions separate from full-cost claims.
- [OBS:candidates/A.md] [OBS:candidates/B.md] Both require reconciliation with E-0035, evaluation-validity checks, and inspection of finish reasons, truncation, provenance, and execution lineage.
- [INFER] Missing metadata or failed controls means **infeasible**; a wide interval means **imprecise**. Neither outcome falsifies a mechanism.

[OBS:STATE.yaml] The top-level stage is **S1**. Its latest history transition records S1→S3. A’s assertion that the top-level state says S3 is incorrect; the history inconsistency remains an administrative issue.

## 2. Divergent

**A — retain mathematical safeguards.**

[INFER] For
\[
V=100(1-Y_1)Y_2-c_2,\qquad c_2=0.5\,ktok_2,
\]
and a fixed first-attempt partition \(Z\),
\[
m_z=E[1\{Z=z\}V],\quad
A_Z=\sum_z(m_z)_+,\quad
\max(0,E[V])\le A_Z\le E[V_+].
\]
This is a ceiling for acquisition restricted to \(Z\), with free perfect terminal selection. It is not a ceiling for richer information or evidence of feasible conversion.

[INFER] Preserve A’s interval propagation whenever this ceiling is reported:
\[
L(A_Z)=\sum_z\max(0,L(m_z)),\qquad
U(A_Z)=\sum_z\max(0,U(m_z)).
\]
The cell-mean intervals must be simultaneous.

[INFER] Preserve A’s discordance-weighted reconciliation:
\[
G_{\mathrm{TOK}}
=100E[d_i(r_i-\tfrac12)]-E[c_2].
\]
An unweighted mean discrimination rate cannot replace the weighted term. [OBS:reviews/R2.md] E-0040’s descriptive utility uses the first two attempts, whereas A’s proposed reconciliation averages all ordered pairs; agreement must be checked on matching pair distributions.

**B — retain stratified accounting, with restricted interpretation.**

[INFER] Let \(Q=1\) denote B’s recorded silent stratum. Retain:
\[
\begin{aligned}
H_{\mathrm{vis}}&=E[(1-Q)V_+],&
H_{\mathrm{sil}}&=E[Q(1-Y_1)V_+],\\
S_1&=E[Q(1-Y_1)(100Y_2-c_2)],&
S_0&=E[QY_1(100(1-Y_2)+c_2)],\\
\pi_u&=E[Q].
\end{aligned}
\]
Then \(H=H_{\mathrm{vis}}+H_{\mathrm{sil}}\). These are accounting quantities, not tests of shared misconceptions or universal checker ceilings.

[OBS:reviews/R2.md] For an actual checker flag \(F\), retain the exact policy contrast:
\[
G=E[QF\{100(Y_2-Y_1)-c_2\}]-E[QC_v].
\]
The reduced expression
\[
G=tS_1-fS_0-c_v\pi_u
\]
remains a **conditional model**, requiring the reward-weighted factorization challenged by R2.

[OBS:candidates/B.md] [OBS:reviews/R1.md] Retain B’s MathConstruct sensitivity diagnostics: submitted-only pairs, suspicious-answer and zero-token exclusions, and within/across execution blocks. [INFER] These are sensitivity analyses, not a grader audit; mechanisms may coexist, and an interval containing chance does not establish equivalence.

[OBS:candidates/B.md] Retain execution checking as a deferred diagnostic direction, including its proposed 50-call pilot. [OBS:reviews/R1.md] The pilot should separate statement-plus-answer inputs from inputs also exposing the attempt’s code, so code anchoring is not conflated with same-model error dependence.

**Evidence corrections.**

[OBS:candidates/B.md] [OBS:reviews/R1.md] B’s plug-in quantities remain useful provisional context:

| Family | Reported rescue-mass proxy | Recorded attempt cost | Reported hindsight-derived MDE proxy |
|---|---:|---:|---:|
| Euler | 0.076 | 5.28 U | 2.2 U |
| OR | 0.029 | 0.62 U | 0.5 U |
| MathConstruct | 0.067 | 2.59 U | 2.4 U |

[INFER] These are inherited approximations, not newly measured checker-policy variances. B’s checker-cost slack and \(J^*\) calculations require explicit assumptions; they do not establish class-wide infeasibility.

[OBS:~/SJ/POSTECH/nlp/docs/prereg/PREREG_DIFF.md:1511] PROV2’s pooled contrast is \(+1.93\,[+0.15,+3.81]\) U; the unseen-seed contrast is \(+1.85\,[-0.43,+4.31]\). [OBS:reviews/R1.md] The samples are independent, not paired. This does not establish B’s free visible gate as a strongest validated comparator.

[FACT:arXiv:2305.14591] *ALGO: Synthesizing Algorithmic Programs with LLM-Generated Oracle Verifiers* reports 88.5% semantic oracle correctness on LeetCode and 72% on CodeContests. B attached the higher figure to the wrong benchmark. This was verified in the paper’s body during this session. [Paper](https://arxiv.org/html/2305.14591v2)

[FACT:arXiv:2603.02203] *Tool Verification for Test-Time Reinforcement Learning* uses tool evidence to weight rollouts in voting for training pseudo-labels. It is relevant prior art, not evidence that the proposed inference-only checker yields useful priced gains. [Paper](https://arxiv.org/abs/2603.02203)

## 3. Conflicts

[INFER] The reviews’ opposite preferences remain unresolved. The operational shortlist below retains their common surviving material without declaring either original proposal valid in full.

| Conflict | Positions retained | Cheapest resolving action and cost |
|---|---|---|
| Information value of A’s ceiling | R1 says its useful negative branch is already disfavored by stored descriptive values; R2 accepts its mathematical scope but requires completed inference and power specifications. | Claude computes \(E[V]\), the two cell contributions, and their uncertainty on the identical ordered-pair distribution. **0 GPU-h**; part of the stored-row diagnostic. |
| B’s universal checker frontier | B and R1 treat \(S_1,S_0,\pi_u\) as sufficient for checker economics; R2 disputes factorization under heterogeneous recoverability and costs. | Claude runs a synthetic heterogeneous-stratum check comparing exact policy utility with the reduced formula. **0 GPU-h**; runtime unmeasured. Until resolved, no universal exclusion. |
| \(J\)-only success threshold | B uses \(J^*(c_v)\); R1 identifies inconsistent conventions; R2 requires separate \(t,f\) and cost accounting. | Check synthetic verdict tables with matched \(J\) and differing \(f\), using exact charged utility. **0 GPU-h**. Freeze the convention before any GPU experiment. |
| Acquisition ceilings versus learned gates | A restricts exclusions to a fixed partition. B proposes exclusions from cross-fitted gates and noisy difficulty bands; R2 rejects that interpretation. | Synthetic gate-recovery check against the known partition optimum. **0 GPU-h**. No broad C-0047 update meanwhile. |
| Shared misconception versus code anchoring | B attributes low silent-stratum checking quality to inherited errors; R1 identifies exposure to the attempt’s code as a confound. | B’s proposed **50-call pilot**, split by code exposure, after separate model and power repair. GPU cost unknown; measure timing before the full proposal. |

[OBS:reviews/R1.md] R1 reports approximate always-buy, oracle-selection values of \(+2.3/+2.2/+4.1\) U for Euler/OR/MathConstruct. [INFER] These are existing review calculations, not confidence-bound decisions or a refutation of feasible-gating claims.

## 4. Dropped

| Item removed from the executable core | Review reason |
|---|---|
| A’s claim that top-level STATE says S3 | Both reviews identify a factual misreading. |
| A’s ceiling as the sole ledger-changing experiment | R1 identifies low discrimination; R2 identifies unfinished inference and power specifications. Its mathematics survives as a secondary diagnostic. |
| B’s six \(A_{\mathrm{early}},D_p\) primary cells | R1 identifies limited information gain; R2 identifies invalid ceiling exclusions and unspecified fitting choices. |
| Universal checker exclusion or graveyard entry from \(UCL(S_1)<2\) | R2’s fatal factorization objection. A low value for retrying every silent wrong attempt does not exclude every selective checker. |
| \(J\)-only GPU gate and automatic \(r=(1+J)/2\) transfer | R1’s convention mismatch and R2’s fatal identification objection. |
| \(J_{\mathrm{sil}}\le0.2\) as an established shared-error prediction | R1: threshold lacks a derived quantitative model. Do not register B’s proposed C-0056. |
| CHECK-J execution now | Unresolved reward model, paired clustered power, code-exposure confounding, and expected-cost accounting. Its 3–5 GPU-h estimate remains speculative; the proposed cap was 8 GPU-h. |
| B’s mechanistic prediction table and automatic C-0046/C-0047 decisions | Accounting decomposition does not imply those mechanism predictions; the stated C-0046 comparison is not its ledger falsifier. |
| Treating suspicious-row exclusion as a grading audit, or chance coverage as signal disappearance | R2: sensitivity is not validation; equivalence requires a prespecified criterion. |
| Mutated-answer control as evidence about coherent wrong solutions | R2: retaining original code makes it an answer/code-mismatch plumbing control only. |
| “Terminal selection is the binding limitation” from \(A_Z>2\) | R2: learning acquisition and validating evaluation remain possible obstacles. |

[OBS:reviews/R1.md] [OBS:reviews/R2.md] Neither review alleges fabrication. [INFER] No graveyard condition is shown to have been met; no killed direction is revived.

## 5. Ranked shortlist

1. **B’s STRAT-LEDGER, restricted to accounting, with A’s safeguards.** [INFER] Both reviews retain its decomposition; it locates recorded opportunity without requiring disputed class-wide exclusions.
2. **B’s DISCORD-STRAT sensitivity diagnostic.** [INFER] Cheap and relevant to C-0054, but it cannot independently validate labels or identify a unique mechanism.
3. **B’s execution-checker diagnostic, deferred.** [INFER] Potentially generates new correctness information, but requires repaired utility predictions, input controls, and computed clustered power before execution.

[INFER] Zero-GPU proposals are ranked by decision relevance and CPU effort, not by dividing information gain by zero GPU-hours.

### Why the top proposal beats the others

[INFER] It preserves the most material accepted by both reviews and supplies exact stored-panel accounting before checker expenditure. The second proposal only diagnoses sensitivity of an existing observation. The third still lacks an identified utility gate.

~~~prereg
# Preregistration — STRAT-LEDGER: recorded visible/silent opportunity

[INFER] Registration candidate, not an executed or locked experiment.
Claude owns implementation, synthetic checks, extraction, and measurements.
No E-id or completed power gate is claimed here.

- Type: diagnostic
- Target claims: C-0035, C-0046, C-0047, C-0048, C-0049, C-0054; proposed C-0055
- Question: How is recorded K=2 opportunity distributed across B's fixed visible/silent strata, and what is the value of retrying every recorded silent wrong attempt?

## Hypotheses under test & predictions

[INFER] This is an accounting diagnostic, not a causal mechanism test.

| Restricted alternative | Predicted outcome if true | Contrary outcome |
|---|---|---|
| Retrying every recorded silent wrong attempt has value above 2 U, before checker cost | Simultaneous LCL(S1) > 2 | UCL(S1) < 2 excludes this particular idealized retry value; crossing 2 is imprecise |
| Candidate accounting is implemented consistently | H = H_vis + H_sil; K=2 H reproduces E-0035 | Failure is infeasible, not a scientific falsification |
| A's matched-pair reconciliation is implemented consistently | Direct TOK utility equals its discordance-weighted expression | Failure requires implementation or pair-distribution repair |

[INFER] No prediction about arbitrary checkers, same-model misconceptions,
true difficulty, or feasible C-0047 conversion follows from these quantities.

## Design

- Manipulated variable: none; frozen stored-row stratification.
- Controlled variables: recorded graders/readers, costs, population, seeds,
  ordered-pair weighting, comparator, and source clusters.
- Strongest simple baseline: ONE for the registered K=2 accounting.
  Also report B's fixed free visible gate. Neither is asserted to be the
  strongest measured method; no baseline-superiority claim is tested.
- Model/data: E-0035/E-0040 panels:
  Euler 170, seeds 1–6; OR 2,596, seeds {1,2,5};
  MathConstruct 276, seeds 1–12.
- Code path proposed by B: poc/stratledger.py.
  Reuse headroom.load() population and duplicate checks.
  Join discord.load() trace definitions by family/problem/seed only after
  validating the raw manifest; its permissive duplicate handling is not used.
- Manifest:
  Euler: tirsub3_S0_{euler,eulert}_medium_s{1..6}.jsonl.
  OR: tirsub3_S0_{set}_medium_s{1,2,5}.jsonl for the frozen vsimpl_or.SETS,
  with the frozen or_reader.py.
  MathConstruct: tirsubf_OWN_mcong_medium_s{1..12}.jsonl.
  Resolve under the frozen tir_native.R; record absolute paths and SHA256
  hashes of rows, task data, readers, helper modules, and analysis code.
  Missing, duplicate, or mismatched required rows stop the affected family.
- Visible flag:
  Euler/OR: finish != submitted OR no parsed final OR recorded PROV is false.
  MathConstruct: finish != submitted; PROV is unavailable.
  Preserve the original parsing/provenance definitions.
  Missing required finish metadata is infeasible.
  Recorded absence of provenance is not latent absence of execution support.
- Comparators:
  ONE returns attempt j and pays its tokens.
  Free visible gate buys k and returns k iff j is visible;
  otherwise it returns j. Charge every purchased attempt.
  No outcome-based comparator selection.
- Sampling convention:
  Average all ordered distinct pairs within each problem, then average
  problems. Euler clusters follow headroom.py; OR uses (set,id);
  MathConstruct uses the stored source-problem key.
  Seeds are not new population replications.

## Metrics

[INFER] For each ordered pair:
  c_k = 0.5 * recorded_out_tokens_k / 1000
  V = 100*(1-Y_j)*Y_k - c_k
  Q = 1 - visible_j

Primary:
  S1 = E[Q*(1-Y_j)*(100*Y_k-c_k)]
  Three primary cells, one per family.

Secondary:
  H, H_vis, H_sil, S0, pi_u;
  accuracy, tokens, and U of ONE and the fixed free visible gate;
  direct versus discordance-weighted TOK utility on identical pairs;
  finish reasons, truncation, provenance censoring, execution lineage,
  failure kinds, and available logprobs. Unavailable fields stay unavailable.

[INFER] All primary values are explicitly recorded-label/recorded-cost
quantities. Retain E-0035's cost sensitivity: reprice zero-token or
error-finish attempts at the family's maximum recorded attempt cost.
A threshold classification that changes is imprecise.
No audited full-cost or specification-valid method gain is claimed.

Inference:
  Paired cluster bootstrap, 20,000 replicates, fixed RNG seed 20261202.
  Resample whole clusters with all their instances and attempts.
  Preserve instance-weighted means using resampled sums / instance counts.
  Primary simultaneous intervals: percentile tails 0.05/6 and 1-0.05/6.
  Secondary summaries do not enter primary decisions.

Power preflight:
  Before the inferential run, Claude reports endpoint-specific clustered
  standard errors and MDE ≈ 2.80*s_D/sqrt(n_clusters), plus the
  multiplicity-adjusted detectable effect.
  Do not substitute hindsight-headroom variance or count pairs as clusters.
  The plausible margin from 2 U must be documented before authorization
  of an inferential run. If the detectable effect exceeds that margin,
  redesign; do not run the inferential analysis.
  Numerical MDE and a defensible plausible margin are currently unknown.

Known-answer / sanity tests:
  KA-0: reproduce E-0035's displayed K=2 values
  +7.14 / +2.85 / +6.45 U to their published rounding precision;
  compare full precision where the stored artifact provides it.
  Require H_vis + H_sil = H to numerical tolerance 1e-9.
  Check TOK direct and weighted identities on identical ordered pairs.

  KA-1: use an explicitly frozen synthetic joint distribution and source
  clustering; analyze it with the registered procedure and require joint
  coverage in at least 184/200 repetitions, as B proposed.
  B's requested planted S1=3, S0=1, pi_u=0.6 was not accompanied by
  that joint distribution. Claude must supply and independently verify
  the generator and analytic truths before locking; the discarded
  A_early/D_p targets are not included.

Evaluation validity:
  Before interpreting opportunity as specification-valid, Claude audits
  contributing disagreements against statements, gold labels, checkers,
  and execution records. Suspicious-row exclusion alone is insufficient.
  Any corrected-label analysis requires a documented audit design;
  this registration supplies no population-wide correction guarantee.

## Decision rule (outcome → next action)

| Outcome | Interpretation | Claim status change | Next stage |
|---|---|---|---|
| Powered LCL(S1)>2, robust to cost sensitivity | Useful value for the restricted idealized retry intervention | Record scoped observation only after audit; no general checker promotion | S2 gap/model review |
| Powered UCL(S1)<2, robust to sensitivity | Restricted intervention falls below threshold | No class-wide rejection or graveyard entry | S2 |
| Interval crosses 2 or sensitivity changes classification | Imprecise | No hypothesis promotion | S1 |
| Missing manifest, failed controls, or unresolved accounting | Infeasible | No falsification | S1 |
| Power gate fails | Underpowered design; no inferential run | No update | S1 redesign |

## Budget

- Max GPU-hours: 0.
- Max wall-clock: B's proposed 1 CPU-hour for the analysis.
  Feasibility is unmeasured; stop and report if exceeded.
- No checker generation, training, or proof experiment is authorized.

## Pseudocode

```text
Claude freezes manifest, code, synthetic generator, and controls
validate population, joins, duplicates, metadata, readers, and costs
run synthetic controls
compute variance-only preflight and publish endpoint-specific MDEs
stop unless controls and the predeclared power gate pass
reproduce E-0035 accounting
compute per-problem ordered-pair contributions
bootstrap whole problem/source clusters
repeat recorded-cost sensitivity
report scoped accounting, traces, and unresolved validity
submit artifacts for Codex read-only audit
```

[INFER] Lock prerequisites remain the exact resolved manifest/code hashes,
the specified synthetic joint distribution, and numerical power preflight.
This text must not be represented as already executable or locked.
~~~

## 6. Knowledge updates

[INFER] Add one open diagnostic question. No new empirical observation, supported/refuted status, or graveyard entry is warranted. C-0035 and C-0049 remain parked; C-0046 and C-0047 remain hypothesized; C-0054 retains its recorded-label scope.

```claims-jsonl
{"op":"add","id":"C-0055","kind":"question","statement":"On the frozen E-0035 panels, how is recorded K=2 hindsight headroom distributed across the fixed visible/silent strata, and what are S1, S0 and pi_u for the restricted silent-stratum replacement accounting?","status":"open","evidence":[{"type":"file","ref":"candidates/B.md"},{"type":"file","ref":"reviews/R1.md"},{"type":"file","ref":"reviews/R2.md"}],"parents":["C-0042","C-0046","C-0048","C-0049"],"predictions":["H equals H_vis plus H_sil under the fixed recorded-stratum definitions.","Powered simultaneous intervals can locate S1 relative to 2 U for the restricted idealized retry intervention; they do not exclude arbitrary selective checkers."],"falsified_by":"This is an open diagnostic question. Failed accounting identities imply an implementation or feasibility failure; threshold-crossing intervals are imprecise.","source":"B"}
```

```refs-jsonl
{"id":"arXiv:2305.14591","title":"ALGO: Synthesizing Algorithmic Programs with LLM-Generated Oracle Verifiers"}
{"id":"arXiv:2603.02203","title":"Tool Verification for Test-Time Reinforcement Learning"}
```

```matrix-csv
arXiv:2305.14591,"ALGO: Synthesizing Algorithmic Programs with LLM-Generated Oracle Verifiers","Algorithmic program synthesis on LeetCode and CodeContests","Generated reference programs and test inputs provide useful correctness evidence","Exhaustive-search oracles verify candidate programs","Method and empirical evaluation; body checked this session","Oracles can be semantically wrong; reported correctness differs by benchmark","Prior art for B's deferred execution-checker diagnostic; no established priced silent-stratum gain here"
arXiv:2603.02203,"Tool Verification for Test-Time Reinforcement Learning","Tool-grounded pseudo-label construction for test-time RL","External tool evidence improves voting reliability","Upweight verified rollouts in voting","Method paper; abstract checked this session","Does not establish this project's inference-only checker utility","Relevant verification-weighted aggregation prior art; training component remains outside charter scope"
```