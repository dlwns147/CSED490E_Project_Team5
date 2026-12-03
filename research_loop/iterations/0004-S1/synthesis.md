I have what I need. Writing the synthesis now.

# Synthesis — iteration 4, S1 (resubmission after the faithfulness check)

**What this does.** It merges A and B under R1 and R2. It fixes all seven issues in `check_feedback.md` (the table below shows where each fix is). It also meets the operator directive of 2026-12-02: lock two minimal 0-GPU preregs. Both preregs are in one `prereg` block as Part I (computation) and Part II (proof). Each part runs and decides on its own. [OBS:process/directives.md] [OBS:check_feedback.md]

**What I did this session, read-only.**
- **Proof rows.** I recounted the stored proof rows and hashed the source files that the preregs freeze.
- **Labels and outcomes.** I made no labels and read no outcome under any new design.
- **Counts, all from `results/proof/lean_goedel_kitg_dev.jsonl`:**
  - 360 G1 rows at N ≥ 1e4;
  - 209 complete rows whose errors include maximum recursion depth: 75 at 1e4, and 184 where it is the only error;
  - 28 accepted G1 rows.
  - These match A's inventory and R2's check.
- **Code facts (OBS: poc/tir_submit.py:115, poc/tir_submit_fmt.py:84–85, poc/tir_native.py:157–163, poc/run_lean.py:61–136):**
  - `out_tokens` sums `usage.completion_tokens` over every request in an attempt.
  - The OWN-EF runner writes `out_tokens = 0` when an attempt raises an exception.
  - The MathConstruct grade is `run_compute._MC[id].parse_and_check`.
  - The Lean checker runs `lake env lean` with a 180 s single timeout and a 1,800 s batch timeout.

## Fixes for check_feedback.md

| # | Issue raised | Fix | Where |
|---|---|---|---|
| 1 | Grading bound invalid: Q_f excluded one-non-empty-plus-empty cases; a prevalence CI does not bound the defects that actually exist among unaudited problems | Q_f is now every problem except the provably immune ones: all attempts and comparator answers share one identical non-empty value, and then D does not depend on labels (shown below). An exact hypergeometric upper bound covers the defect count in the finite population Q_f. Each defect is charged its worst-case Δ, taken from the largest Δ values. Error is split jointly: α 0.04 to the bootstrap, 0.01 to the audit (union bound). Coverage is checked by simulation before use. Until that check passes the issue is **not** resolved. | Prereg I §Evaluation first; KA-6 |
| 2 | C-0039 equated prefix-oracle correctness with pass@3 | The accuracy identity is now stated for the **static** oracle only, where it holds pathwise. The prefix oracle reaches pass@K exactly when the attempts after the first total under 200 ktok (derived below). Otherwise prefix correctness is computed exactly. The seed-block estimator is written out. | C-0039; Prereg I §Model |
| 3 | B's complete-cost and conflicting-duplicate safeguards weakened | No row is ever excluded:<br>• A seed is eligible only if it fully covers the frozen population.<br>• Conflicting duplicates and unknown error-row costs enter as intervals at their worst case.<br>• Cost provenance must be shown before any utility decision; otherwise the family is accuracy-only.<br>• The "<1% exclusion" and "non-null out_tokens" rules are removed. | Prereg I §Cost provenance |
| 4 | Multiplicity and power did not match the nested procedure; no rule for cells with unknown effect | Each of the 9 decision cells has exactly **one** same-class comparator, so there is no within-cell correction. Bonferroni runs over 9 cells × 2 directions; power uses z = 2.845 + 0.842. There is an explicit rule for cells whose effect is unknown or whose power is low. | Prereg I §Inference, §Power |
| 5 | C-0037 update said R→L unmasking establishes invalidity | Removed. An exposed L is reported as a tactic failure at the tested setting. Any rejection applies only to the completed frozen ladder. | C-0037 update; Prereg II |
| 6 | Monotonicity in depth assumed; stop-at-first-L | Every artifact now runs every rung, with no early stop. Monotonicity is a **prediction** of the threshold model and is tested. | Prereg II |
| 7 | Not ready to execute (manifests, grader, stack, cap) | Frozen now:<br>• proof-row manifest rule and counts, with source sha256s;<br>• MathConstruct grader and parser;<br>• stack setting (unchanged);<br>• a completion rule that enforces the cap, with a worst-case projection of 1e4 work below the cap.<br>Two items cannot be frozen from this host: the computation row manifest (gpu-server only) and the driver code. Their hashes are produced in step 0 by a procedure fixed here. Code refuses to load outcome columns until those hashes are appended to the lock. That residual is stated, not hidden. | Both preregs §Manifest |

## 1. Convergent

These are points both candidates support. Agreement is not evidence.

- **Two 0-GPU diagnostics, with computation headroom ranked first and the G1 unchanged-artifact ladder second.** [OBS:candidates/A.md] [OBS:candidates/B.md]
- **Pricing the hindsight oracle.**
  - A same-class oracle must pay for every acquisition it buys. The prefix oracle is O^P_K = max_{k≤K}[100·max_{j≤k} y_j − 0.5·C_k]; the static oracle pays C_K.
  - The directive's literal max_{j≤K} u_ij pays only for the chosen attempt. In B's words, it "makes discarded attempts free".
  - A keeps the literal value as O^hi and uses it only in the support direction. [OBS:candidates/A.md §1.1] [OBS:candidates/B.md §1] [INFER]
- **ASC-2 (as implemented) is a K = 3 prefix policy.** It answers with the last non-empty answer. A K = 2 comparator therefore has to be defined separately. [OBS:poc/asc2_offline.py:11-18] [OBS:candidates/A.md] [OBS:candidates/B.md]
- **Comparator setup.**
  - Comparators are fixed before any row is read: PHP where stored, and ASC-2.
  - Inference uses a paired bootstrap clustered by problem, with 10,000 or more resamples and Holm across comparators.
  - Masked power is reported before means are unmasked.
  - Decisions use C-0033's rule with δ_U = 2.0. [OBS:candidates/A.md §1.4] [OBS:candidates/B.md §1]
- **Evaluation comes first.** Claude labels a sample of disagreements selected in hash order; Codex audits read-only. Traces are reported, not accuracy alone. [OBS:candidates/A.md] [OBS:candidates/B.md]
- **Headroom is opportunity, not an implementable selector.** C-0034 and C-0035 stay deferred. [OBS:candidates/A.md] [OBS:candidates/B.md]
- **Proof ladder.**
  - It changes only resource settings outside the body.
  - Body bytes are preserved.
  - Every acceptance is checked against standard axioms.
  - Controls: a planted positive, a c + 1 negative, and replay of accepted dev proofs.
  - A recovery supports only a local resource explanation, and finite-ladder non-recovery does not establish invalidity. (A states the second point in §2.7, row 5; B states both.) [OBS:candidates/A.md §2] [OBS:candidates/B.md §2]
- **Neither candidate revives a graveyard item or cites a paper.** [OBS:reviews/R1.md] [OBS:reviews/R2.md]

## 2. Divergent (survived review; corrected where the reviews required)

### From A
1. **Inventory that changes the proof design.** R2 verified it; this session recounted part of it.
   - Every dev header sets `maxHeartbeats 0`.
   - No heartbeat or timeout failures occur.
   - 209 complete G1 ≥ 1e4 attempts carry maxRecDepth: 75 at 1e4, and 184 where it is the only error.
   - A's "kit_fin" attribution of maxRecDepth 100000 is corrected to `amc12_2001_p5` (R1). [OBS:results/proof/lean_goedel_kitg_dev.jsonl] [OBS:host/proof/kit_gen/dev.jsonl] [OBS:host/PROOF.md:520]
2. **Oracle hierarchy O^S ≤ O^P ≤ O^hi, holding pathwise,** together with:
   - the identity B_b = B_ONE − (ū_b − ū_ONE);
   - the split of headroom into correctness and cost parts (selection gap vs stopping-detector gap). [OBS:candidates/A.md §1.1] [INFER]
3. **Utility convention.** U charges generated tokens only, and the same convention applies to every arm. [OBS:poc/tir_score.py:6-7]
4. **A pre-run power window.** Kept, but recomputed for the actual nested procedure (§Power). The table A gave, which R2 reproduced, used factor 2.80 and is superseded. [OBS:candidates/A.md §1.2] [OBS:reviews/R2.md]
5. **ASC-2 closed form, kept only in corrected form.**
   - It now includes the empty-answer fallback term e·p(1−p+e) (R2) and becomes C-0039.
   - Its seed-split test is re-scoped as a seed-block **homogeneity** test, C-0038 (R1 fatal 1, R2).
6. **Controls.** Accounting replay against E-0026 and Euler rows (kept, but separated from the averaged estimand per R1), plus:
   - brute-force enumeration cross-check;
   - body sha256 checks;
   - `#print axioms` excluding `ofReduceBool`;
   - the planted Lean statement (N₀ = 20,000, c = 2,857; arithmetic checked) and its c + 1 negative. [OBS:candidates/A.md]
7. **Error-unmasking transitions** are the main proof trace.

### From B
1. **The same-class objection, enforced in decisions.** PHP is a hinted acquisition path. Independent seeds cannot stand in for its continuations, so PHP contrasts are cross-recipe only. [OBS:candidates/B.md §1] [OBS:reviews/R1.md]
2. **Cost and duplicate safeguards.** Missing acquisition costs or conflicting duplicates are never silently dropped. The prereg turns this into worst-case intervals or infeasibility (fix 3).
3. **A deterministic accounting case.**
   - All-correct candidates, a 2-ktok first prefix and an 8-ktok comparator give planted prefix headroom of exactly 3 U.
   - An all-wrong, positive-cost case catches accounting that makes discarded attempts free.
   - R1 asked for the static-pool expectation; it is now stated.
4. **Outcome discipline.**
   - "A partial run cannot falsify."
   - Attempt recovery is kept separate from statement success.
   - Recovery outside 1e4 does not fulfil C-0036's registered 1e4 prediction (R1).
5. **Interval for the strongest comparator, [min_b L_b, min_b U_b].** It is kept for the cross-recipe report. In decision cells it reduces to the single comparator.

## 3. Conflicts (not resolved by argument)

| Conflict | A | B | Cheapest resolving action | Cost |
|---|---|---|---|---|
| Proof resource coordinates | maxRecDepth only | recursion / heartbeat / wall ×2, 4, 8, plus a joint ×8 | Read the headers and stored error strings. **Already done** by R2 and recounted here: maxHeartbeats is 0 everywhere, with 0 heartbeat or timeout errors. Prereg II manipulates depth only. | 0 (done) |
| Top of the ladder | 2,097,152 | 4,096 | The planted control at three N values locates the binding depth. Recorded evidence that ~1e5 is needed for a related `rfl` is at PROOF.md:520. | Part of Prereg II's controls |
| Proof CPU ceiling | 120 CPU-h | 8 CPU-h | Worst-case projection from the frozen manifest: one rung for the 75 artifacts at 1e4 is already 12.5 CPU-h at 600 s per check, so 8 CPU-h cannot finish 1e4. Prereg II adopts a 120 CPU-h hard cap with a completion rule. | 0 (computed) |
| Pre-run power | Window computed | Deferred to preflight | Both are kept: a planning window for the nested procedure, then masked `power.json` decides eligibility. | 0 |
| Euler expectation | "Imprecise expected" (anchored on the +5.4 perfect-flag value) | — (R2: likely falsification) | Masked s_D in `power.json`. The planning value from the stored pass@k table puts Euler at the boundary (§Power). | 0 |
| Grading-defect adjustment | q_U·C₊ (R1: invalid) | ≤ 20 per cell, "worst-case bounds" not formalised | Both are replaced by the finite-population bound (fix 1), which must pass its own coverage simulation (KA-6) first. | ≤ 1 CPU-h + 180 audit labels |
| Driver path name | `poc/headroom_k.py` | `poc/headroom_priced.py` | Administrative; the prereg uses `poc/headroom_k.py`. | 0 |

## 4. Dropped

| Item | Reason |
|---|---|
| A: P(LCL > 2) = 0.80 ± 0.04 clause in the planted check | R2 fatal: the planted data give about 0.91 or 0.85, so a correct pipeline would fail. The coverage check is kept. |
| A: ENUM route class, R̂, Stage A scaling calibration | R2 fatal: 269/269 complete bodies contain `have`, so R̂ is empty. R1 and R2: beyond the minimal core. Scaling (r^{1/p}) stays untested this round. |
| A: "valid by construction"; R→L means invalid | R1 fatal 4 and R2: statement truth ≠ artifact validity ≠ tactic success. |
| A: q_U·C₊ grading adjustment | R1 fatal 3. Replaced (fix 1). |
| A: support via any comparator, including cross-class | R1 fatal 2 and R2: C-0033 is same-class. |
| A: ASC-2 closed form without fallback; seed split read as non-exchangeability | R1 fatal 1 and R2. Replaced by C-0038 and C-0039. |
| A: unconditional "no recovery at 1e9" | R1: A's own ~300 s example is below the limit. |
| A: Euler "imprecise" anchor (+5.4 U) | R2: wrong quantity. |
| A: MathConstruct decision row with n = 276 and deff = 1 | R2: decisions use the 95-cluster row; the 276 row is descriptive. |
| A: ">1% cost-uncertain" screen; error-row exclusion | R1 fixable: it cannot certify accounting. Replaced by provenance plus intervals. |
| A: dedupe by body hash alone; stack change bundled with depth | R1: dedupe by (statement, header, body, config); the stack stays unchanged. |
| A: statement-level Clopper–Pearson read as population intervals | R1: selected finite set. Counts are reported only. |
| A: Proposal 2 "stop at first accept or first L" | Checker 6. Every rung runs. |
| B: heartbeat and wall coordinates; ×2, 4, 8 ladder topping at 4,096 | R2 fatal 1: the coordinates are inactive and the top rung is below the binding depth. |
| B: 8 CPU-h proof ceiling | R2: infeasible by B's own rule. |
| B: "local proof results path absent" | R1 and R2: the file exists (960 rows). |
| B: deterministic known-answer check as sufficient alone | R1 and R2: zero variance. Kept, alongside stochastic and clustered controls. |

No fabrication finding. No graveyard revival. [OBS:reviews/R1.md] [OBS:reviews/R2.md]

## 5. Ranked shortlist (S1)

1. **Prereg I: priced same-class hindsight headroom (C-0033, C-0025, C-0038, C-0039).**
   - The only cell with an uncertain sign is OR (ONE 82.8%, ASC-2 83.78%).
   - Euler and MathConstruct sit near the decision boundary under the conservative variance bound.
   - Cost: 0 GPU-h, ≤ 8 CPU-h.
   - It gates the whole computation-method line.
2. **Prereg II: G1 dev single-coordinate recursion-depth ladder with error unmasking (C-0036, C-0037, C-0026).**
   - The 1e4 stratum is guaranteed to finish under the cap.
   - It separates local resource limits from non-recovery within this ladder.
   - Cost: 0 GPU-h, ≤ 120 Slurm CPU-h.
3. **Deferred by directive:**
   - C-0024 (reader-action bounds);
   - C-0034 and C-0035 (conversion, static W, donor control);
   - the scaling calibration (r^{1/p}).

## 6. Knowledge updates

```claims-jsonl
{"op":"add","id":"C-0038","kind":"hypothesis","statement":"Within each computation family, stored independent seeds are exchangeable given the problem, so any symmetric headroom statistic computed on disjoint equal-size seed blocks has equal expectation.","status":"hypothesized","evidence":[],"parents":["C-0033"],"predictions":["Derived: exchangeability implies E[H_i,A - H_i,B] = 0, where H_i,X is the all-ordered-K-tuple average of D_i within block X; blocks Euler {1,2,3} vs {4,5,6}, MathConstruct {1..6} vs {7..12} (eligible seeds, numeric order)."],"falsified_by":"The Bonferroni-adjusted (6 cells: 2 families x 3 classes) paired problem-clustered 95% CI of the mean block difference excludes 0; ordering-averaged headroom for that family is then reported per block only and is not a population quantity.","source":"A"}
{"op":"add","id":"C-0039","kind":"hypothesis","statement":"Under i.i.d. attempts per problem with answer law (p correct, e empty, s = non-empty collision probability, empties never collide), the correctness part of static-oracle headroom equals A_3 = 1-(1-p)^3 - p^2 - p(1-s) - e*p*(1-p+e) over ASC-2 at K=3 and A_2 = p(1-p-e) over the capped ASC-2|2 at K=2.","status":"hypothesized","evidence":[],"parents":["C-0033"],"predictions":["Static-oracle correctness equals pass@K pathwise; prefix-oracle correctness equals pass@K whenever the attempts after the first total < 200 ktok on every tuple, else it is computed exactly","Mean over problems of (direct kernel on all ordered tuples - closed form with degree<=3 U-statistic plug-ins on the same eligible seeds) = 0"],"falsified_by":"The Bonferroni-adjusted (6 cells: 3 families x K in {2,3}) paired problem-clustered 95% CI of that mean difference excludes 0: the i.i.d. answer-law model is rejected (within-problem dependence or order effects); this alone does not establish non-exchangeability (C-0038).","source":"A"}
{"op":"add","id":"C-0040","kind":"observation","statement":"In the stored KIT-G dev Goedel x8 rows, G1 at N >= 1e4 has 360 attempts (91 generation-truncated). 209 complete attempts record a maximum-recursion-depth error (75 at 1e4); for 184 it is the only error. No heartbeat or timeout errors occur. Every dev header sets maxHeartbeats 0, so heartbeats are not a resource coordinate. 28 G1 attempts are accepted.","status":"observed","evidence":[{"type":"log","ref":"~/SJ/POSTECH/nlp/results/proof/lean_goedel_kitg_dev.jsonl"},{"type":"log","ref":"~/SJ/POSTECH/nlp/host/proof/kit_gen/dev.jsonl"}],"parents":["C-0026"],"predictions":[],"falsified_by":"A recount of the frozen file (sha256 3fcda18e...) gives different numbers.","source":"A"}
{"op":"update","id":"C-0033","status":"hypothesized","notes":"Iter 4: decided only in same-class cells against the directive's frozen comparators: (S_2, ASC-2|2), (P_2, ASC-2|2), (P_3, ASC-2) on OR, Euler and MathConstruct. PHP and ONE are cross-recipe or descriptive. Bonferroni over 9 cells (bootstrap alpha 0.04) plus a finite-population grading bound (audit alpha 0.01), joint FWER <= 0.05. Scope excludes stronger recorded recipes outside that set (e.g. OWN-EF-GJ). Tested by Prereg I (E-0029)."}
{"op":"update","id":"C-0025","status":"open","notes":"Iter 4: answered per (family, class, K) cell of Prereg I only, against the directive's frozen comparator set; imprecise and infeasible outcomes are kept separate."}
{"op":"update","id":"C-0026","status":"open","notes":"Iter 4: heartbeats are inactive (maxHeartbeats 0 in every header; C-0040). The S1 design is now a single-coordinate maxRecDepth ladder on unchanged artifacts (Prereg II). The tactic curve, route labels, supplied-lemma stage and scaling calibration are deferred."}
{"op":"update","id":"C-0036","status":"hypothesized","notes":"Iter 4: Prereg II tests only the existence component: >= 1 accepted unchanged 1e4 artifact when only maxRecDepth is raised (stack, memory and wall time fixed). Recovery only at 1e6/1e9 shows local resource limitation but does not fulfil the 1e4 prediction. Scaling r^(1/p) is untested this round. Zero recoveries falsify only the frozen finite-ladder 1e4 prediction, and only if all 75 1e4 ladders complete and the controls pass."}
{"op":"update","id":"C-0037","status":"hypothesized","notes":"Iter 4: a non-resource error exposed after raising depth (R->L) is reported as a tactic failure at that tested setting. It does not establish artifact invalidity, semantic falsity or a missing lemma. Any rejection of C-0036 is scoped to the completed frozen ladder. Recovery of an artifact contradicts the invalidity component for that artifact only."}
```

No refs, matrix or graveyard blocks: nothing new is cited, killed or parked.

**Parking lot.** If step 0 confirms that MathConstruct's 12 OWN-EF seeds share one configuration, G-0005's precondition (≥ 12 seeds) is partly met. Its revive condition (the refit bootstrap separates ZIBB from BB) is not shown, so G-0005 is not revived. (A)

~~~prereg
# Preregistration — E-0029: (I) Priced same-class hindsight headroom; (II) G1 dev recursion-depth ladder

Two independent parts under one lock. Neither part's outcome gates the other. Claude writes the
code and runs everything; Codex reviews read-only. E-0027 and E-0028 locks and hashes are preserved.
They are superseded for execution, and step 0 records whether any of their outcomes had been read.

Frozen now: the source file sha256s below, the selection rules, the comparators, the inference, the
controls and the caps.
Frozen at step 0, by the fixed procedure here: the gpu-server computation row manifest and the driver code
sha256s. Both are appended to knowledge/prereg_locks.jsonl as an "E-0029 manifest" line. The outcome
loader aborts unless that line exists and matches. Any mismatch with a hash listed here is
"infeasible as designed".

Local source hashes (the gpu-server copies must match; recomputed in step 0):
- poc/tir_score.py 296590e8…; poc/tir_native.py 029bac86…; poc/run_compute.py 42b401ff…
- poc/or_reader.py 31047e11…; poc/vsimpl_or.py 0795e718…; poc/asc2_offline.py 4e2ef8cc…
- poc/run_lean.py 4043c60c…; host/proof/kit_gen/score.py 0035d5a2…
- results/proof/lean_goedel_kitg_dev.jsonl 3fcda18e1b4f2448abbb1ddf3f331c86adeeaf238a323b250cab332b290d3978
- host/proof/kit_gen/dev.jsonl 1dbe1c3e82c14a34f58aea6b368037b4a61771fb05b2a90cdcc39ac2bc025efb

=====================================================================
# PART I — Priced same-class hindsight headroom (computation)
=====================================================================
- Type: diagnostic
- Target claims: C-0033, C-0025, C-0038, C-0039 (C-0034/C-0035 deferred)
- Question: in each family and each class c ∈ {S_2, P_2, P_3}, is the priced hindsight headroom
  over the directive's same-class comparator below or above δ_U = 2.0 U?

## Hypotheses under test & predictions
| Claim | If true | If false |
|---|---|---|
| C-0033 (f, c) | UCL_sim(B'_c) + W⁺_c < 2 | LCL_sim(B'_c) − W⁻_c > 2 |
| C-0038 (Euler, MathConstruct) | E[H_A − H_B] = 0 | adjusted CI excludes 0 |
| C-0039 (OR, Euler, MathConstruct; K = 2, 3) | E[G − F] = 0 | adjusted CI excludes 0 |
An interval that does neither is IMPRECISE. A failed precondition is INFEASIBLE. These are never merged.

## Model (rule 12)
u_j = 100·y_j − 0.5·t_j/1000, with t = generated tokens (tir_score.py:6). C_k = Σ_{l≤k} t_l.
- O^S_K = 100·max_{j≤K} y_j − 0.5·C_K/1000. Its correctness part is pass@K, pathwise.
- O^P_K = max_{k≤K}[100·max_{j≤k} y_j − 0.5·C_k/1000]. Let j* be the first correct index. The oracle
  forgoes j* iff 0.5·(C_{j*} − C_1)/1000 > 100, i.e. iff Σ_{l=2}^{j*} t_l > 200,000. So its
  correctness part equals pass@K iff no tuple has Σ_{l=2}^{K} t_l > 200 ktok. This is checked on
  the token columns before unmasking; otherwise the correctness part is computed exactly.
- O^hi_K = max_{j≤K} u_j: the directive's literal B_K. Not same-class; descriptive. Pathwise,
  O^S ≤ O^P ≤ O^hi.
- Comparators. Answers use the family's reader; "agree" uses the family's equality; empties never agree.
  - ASC-2|2 (K = 2): buy attempts 1 and 2; answer = attempt 2 if non-empty, else attempt 1;
    cost C_2. It is a member of S_2 and of P_2.
  - ASC-2 (K = 3): asc2_offline.py:11-18, "last" rule. Stop at 2 if attempts 1 and 2 agree and
    are non-empty; else buy attempt 3; answer = last non-empty. Member of P_3.
- Decision cells: (S_2, ASC-2|2), (P_2, ASC-2|2), (P_3, ASC-2). D_i ≥ 0 pathwise in every cell.
- Under i.i.d. attempts (C-0039):
  - acc(ASC-2) = p² + p(1−s) + e·p(1−p+e); A_3 = 1−(1−p)³ − acc(ASC-2);
  - acc(ASC-2|2) = p(1+e); A_2 = p(1−p−e).
- Identity reported per cell: B_b = B_ONE − (ū_b − ū_ONE), split into correctness and cost parts.

## Design
### Populations, frozen rows and graders
| Family | Population (task list, not row presence) | Attempt files (gpu-server /NAS/SJ/POSTECH/nlp/results/x44) | Reader / correctness / equality | Cluster |
|---|---|---|---|---|
| OR | problems of tir_native.task(s) for s in vsimpl_or.SETS (2,596, as E-0026) | tirsub3_S0_{set}_medium_s{1,2,5}.jsonl | or_reader.read / or_reader.correct / vsimpl_or.same on read values | problem |
| Euler | RC.problems('euler') ∪ RC.problems('eulert') (170) | tirsub3_S0_{euler,eulert}_medium_s{1..6}.jsonl | RC.norm(ma_effort.ans(final)); correct iff non-empty and == RC.norm(gold); string equality (asc2_offline.py:41-53) | problem |
| MathConstruct | RC.problems('mcong'): 276 instances / 95 problems | tirsubf_OWN_mcong_medium_s{1..12}.jsonl | correctness = tir_native.task('mcong') grade = RC._MC[id].parse_and_check, re-run on the stored final (mismatches with the stored `correct` reported; the re-run grade is used); agree iff both RC._MC[id].parse succeed (non-None) and the parsed objects are == | id.split('__')[0] |
| OEIS-REF (diagnostic only) | the 55 REF sequences | agg/oeisref_REF_s{4,5,6}.jsonl | exact equality of the prediction vector; empty or error never agree | sequence |

- Cross-recipe comparators (descriptive only):
  - PHP-OR: the E-0026 PHP-OR-R rows. Their cost is incomplete (C-0031), so B vs PHP-OR is reported
    as a lower bound.
  - PHP-Euler: agg/php_eul_s73_*.jsonl.
  - ONE: attempt 1.
  - Holm over {PHP, ASC-2} per (family, K, oracle) and direction, as the directive asks.
- Seed eligibility (decided before any y is read):
  - (i) the file exists;
  - (ii) it has exactly one row per population problem, or byte-identical duplicates in
    (final, out_tokens, finish);
  - (iii) if rows carry config fields (model, effort, prompt hash), the fingerprint equals the
    family's modal fingerprint, with ties going to lower seeds.
  - A family with fewer than K eligible seeds is INFEASIBLE for that K.
- Estimator: for each problem, average D_i over all ordered K-tuples of distinct eligible seeds; the
  comparator is evaluated on the same tuple. The cell estimate is the mean over problems.
  MathConstruct uses an instance mean with cluster resampling.
- Step 0 manifest: ids, seeds, file sha256s, row offsets, duplicates, error rows and code hashes. It is
  hashed and appended to the lock before outcome columns are loaded.

### Cost provenance (B's safeguards, made operational)
- Attempt cost = out_tokens, the sum of completion_tokens over every request (tir_submit.py:115).
  Before any utility decision, Claude checks two things.
  - (a) The frozen runner code adds every request's tokens.
  - (b) Request retries: the client's retry setting is read at its installed version. If retries are
    possible, the job logs for the manifest runs must show none. If logs are missing, the family is
    ACCURACY-ONLY (no utility decision).
- Error rows (finish starts with "error"; out_tokens may be 0, tir_submit_fmt.py:84-85): cost is the
  interval [recorded, T_cap], with T_cap = tir_native.CAP at the frozen hash. If there is no finite
  cap, the family is accuracy-only.
- Conflicting duplicates: D_i enters as the interval [min, max] over versions.
- These intervals give deterministic widenings W_cost and W_dup. No row is excluded.

### Evaluation first (rule 14): finite-population grading bound
- Q_f = all problems in the family except the provably immune: every manifest attempt and every
  comparator answer is the same non-empty canonical value. Then D_i does not depend on labels in
  every cell: S_2 gives 0; P_k gives a cost-only difference.
- Audit: the first a_f = min(60, |Q_f|) problems of Q_f in sha256(id‖"E-0029") order, one sample per
  family shared by all its cells. Claude determines the true correct set over each problem's distinct
  answer values, reading the statement, the gold and the checker. Codex audits read-only.
  Defect = any recorded label differs from the audit. Unresolved = counted as a defect, with its
  worst-case interval applied directly. If the defect rate is > 25% of a_f, the family is
  EVALUATION-UNRESOLVED.
- Δ⁻_{i,c} and Δ⁺_{i,c}: the largest decrease and increase of D_i over all relabelings, where the true
  correct set is any subset of the problem's distinct canonical values. Computed exactly when there
  are ≤ 10 distinct values; otherwise the envelope D_i^true ∈ [0, M_i] (valid because D ≥ 0 in-class).
- K_U = max{K : HypergeomCDF(d; |Q_f|, K, a_f) > α_f}, with α_f = 0.01/3. This is an exact upper
  bound on the defects in finite Q_f; unaudited defects ≤ K_U − d.
- W⁻_c = (1/n_c)·(sum of the K_U − d largest Δ⁻ among unaudited i ∈ Q_f) + W⁻_dup + W⁻_cost.
  W⁺ is symmetric. B'_c = the cell mean with audited labels corrected.
- Assumption: hash order is independent of defect status.
- Validity needs no assumption about where defects fall: the bound takes the worst Δ values.

### Inference
- Percentile bootstrap: 100,000 resamples, clustered as in the table, RNG seed 20261202.
- Decision cells: 3 families × 3 classes = 9. Simultaneous intervals at quantiles
  (0.04/18, 1 − 0.04/18). The audit uses α = 0.01 split over 3 families. Union bound: joint
  FWER ≤ 0.05 over all decisions in both directions.
- One comparator per cell, so no within-cell correction is needed.
- C-0038 and C-0039 are separate families: two-sided, α = 0.05/6 each. Their decisions are separate
  from C-0033's.
- OEIS-REF and all cross-recipe contrasts are descriptive (pointwise 95%).

### Power (rule 11), planning and then masked
- Planning, factor 3.687 = 2.845 + 0.842, with s_D² ≤ M·μ and M = 110; W is excluded here and added
  at preflight.
  | Family (unit) | Support decidable if μ ≤ | Falsification decidable if μ ≥ |
  |---|---|---|
  | OR (2,596) | 1.18 | 3.40 |
  | Euler (170) | 0.32 | 12.5 |
  | MathConstruct (95 clusters) | 0.20 | 19.5 |
  | MathConstruct, 276 instances (descriptive only) | 0.45 | 8.97 |
- Plausible effects (INFER; order of magnitude; different configs; PREREG_DIFF:1703-1707 via R2):
  - Euler B^S_3 vs ONE ≈ 15.7 − 8.3 = 7.4 U. With ASC-2 − ONE ≈ −5 to −6 U (from PREREG_DIFF:2465,
    2469-2472), B^P_3 vs ASC-2 is ≳ 12, at the boundary.
  - MathConstruct B^S_3 vs ONE ≈ 8.6 U; ASC-2 is unmeasured, so the effect is unknown.
  - OR: unknown.
- Masked step: before any mean is shown, write power.json per cell: n, clusters, s_D, SE_cluster,
  deff, M, MDE_basic = 2.80·s_D/√n, and MDE_adj = 3.687·SE + max(W⁻, W⁺). Codex reviews it read-only;
  then means are unmasked.
- Eligibility rule:
  - (a) Cells with a known plausible effect and MDE_adj > |plausible − 2| are LOW-POWER, declared
    before unmasking.
  - (b) Cells with an unknown effect are UNKNOWN-POWER.
  - Both kinds still compute (0 GPU, and error control does not depend on power). Any decision they
    reach is valid at FWER 0.05. A non-decision is IMPRECISE, reported with
    n_required = (3.687·s_D/Δ)², and is never read as absence of headroom.
  - No PoC launches from a cell that has not decided.

### Known-answer / sanity tests (any failure means INFEASIBLE)
- KA-1 Planted 3.0 U: D_i = 100·Bern(0.03) + N(0,1), at each family's n and real cluster sizes.
  - The directive's fixed-seed dataset must fall inside its interval.
  - Pointwise 95% coverage must be ≥ 92% over 1,000 datasets (2,000 resamples each).
  - There is no power-equality clause.
- KA-2 Clustered control: a planted cluster effect with intra-cluster ρ = 0.5. Clustered coverage
  must be ≥ 92%; naive coverage is reported, and it should be lower.
- KA-3 Deterministic (B):
  - All correct, every attempt 2 ktok, comparator 8 ktok: P_K headroom = 3.0 exactly; O^S_2 = 98,
    so the S_2 contrast vs a 96-U comparator = 2.0.
  - All wrong, 2-ktok attempts: O^P = −1, O^S_2 = −2, O^hi = −1.
- KA-4 Exact cases with zero tokens and 3 seeds:
  - (W, W, R) with an identical W value: ASC-2 accuracy 0 over all 6 orders; B^P_3 = 100;
    B^P_2 vs ASC-2|2 = 66.67 − 33.33 = 33.33.
  - (R, R, R): every B = 0.
  - An independent brute-force action enumerator must agree to 1e-9.
- KA-5 Invariants: O^S ≤ O^P ≤ O^hi; D ≥ 0 in decision cells; K = 1 vs ONE ≡ 0.
  Accounting replay, run separately with the historical fixed-order recipes:
  - E-0026 OR ASC-2 (83.78%, 2.54k, U 82.51), within ±0.01;
  - Euler ASC-2 − PHP rows (PREREG_DIFF:2469-2472), within ±0.05 U.
- KA-6 Grading-bound coverage. 2,000 synthetic families at the real n, with defects planted:
  (i) uniformly, (ii) on the largest-Δ problems, (iii) on one-non-empty-plus-empty problems.
  Pass rule: the adjusted bound covers the true B in ≥ 94% of runs for each scenario.

## Metrics
- Primary: B^P_2, B^S_2 and B^P_3 against their same-class comparator; correctness and cost parts.
- Secondary:
  - B^hi and cross-recipe PHP contrasts with Holm;
  - accuracy and U per arm;
  - token quantiles; finish reasons; truncation (finish = length);
  - tool calls; execution provenance (submit() via own code); failure kinds;
  - stored logprobs where they exist (tirsublp rows), descriptive;
  - per-contributor answer structure (p̂, ê, ŝ);
  - C-0038 and C-0039 differences.

## Decision rule
| Outcome | Interpretation | Claim change | Next |
|---|---|---|---|
| UCL_sim + W⁺ < 2 in cell (f, c) | Headroom excluded vs the frozen comparator | C-0033 supported for (f, c) after audit; C-0025 "no" for that cell | S2 |
| LCL_sim − W⁻ > 2, correctness-dominated | Selection opportunity | C-0033 falsified for (f, c); C-0034/C-0035 become eligible | S2 → conversion prereg |
| LCL_sim − W⁻ > 2, cost-dominated | Stopping opportunity | C-0033 falsified; C-0029 re-scoped to a stopping detector | S2 |
| Neither | Imprecise (labelled low-power or unknown-power) | none | no PoC on that cell |
| C-0038 CI excludes 0 | Seeds not exchangeable | C-0038 refuted for the family; report per block | S2 |
| C-0039 CI excludes 0 | i.i.d. model rejected | C-0039 refuted for the cell | S2 |
| Accuracy-only family, evaluation unresolved, < K seeds, KA failure, cap hit | Infeasible | none | repair, re-register |

## Budget
- GPU-h: 0. CPU: ≤ 8 CPU-h hard (gpu-server CPU job, `python -m rloop job --`, time limit enforced).
  Exceeding the limit means INFEASIBLE (budget).
- Audit labelling: ≤ 180 problems.
- Wall-clock: ≤ 24 h.

## Pseudocode
```
verify_source_hashes_on_gpu-server(); load_id_token_finish_columns_only()
eligible_seeds(); build_manifest(); append_manifest_and_code_hash_to_lock()
run KA-1..KA-6 (synthetic + replay)        # any failure -> INFEASIBLE
cost_provenance()                          # -> accuracy-only flags, W_cost, W_dup
check_prefix_identity_condition(tokens)
assert lock_contains(manifest_hash)        # loader refuses otherwise
load_outcomes(); regrade(frozen graders)
audit_sample = hash_order(Q_f)[:a_f]; claude_labels(); codex_audit_readonly()
compute Delta±, K_U, W±
for cell in 9 decision cells + descriptive cells:
    D_i = mean over ordered K-tuples (oracle - same-class comparator)
    write power.json (s_D, SE, deff, M, MDE_basic, MDE_adj, eligibility label)
codex_review(power.json); unmask()
simultaneous bootstrap; apply decision table; C-0038/C-0039 tests; traces report
```

=====================================================================
# PART II — G1 dev unchanged-artifact recursion-depth ladder (proof)
=====================================================================
- Type: discriminative (existence)
- Target claims: C-0036 (existence component), C-0037 (invalidity component), C-0026
- Question: are any unchanged complete G1 ≥ 1e4 dev artifacts that failed on maxRecDepth accepted
  when only maxRecDepth is raised?

## Model
Y_i(D) = V_i · 1{d_i ≤ D} · 1{τ_i ≤ 600 s} · 1{no stack or memory failure}.
- (P1) Threshold model: once accepted at D, the computation never reaches the limit, so the accepting
  set of rungs is upward-closed. This is tested, not assumed.
- (P2) C-0036: ≥ 1 accept among the 1e4 manifest artifacts.
- (P3) C-0037 invalid component: 0 accepts.
- (P4) Valid but beyond the ladder: 0 accepts, with R/T/S/M at the top rung. Not distinguishable from
  P3 by this design.

## Hypotheses & predictions
| Stratum | C-0036 | C-0037 (invalid) | Beyond ladder |
|---|---|---|---|
| 1e4 R-only (69) and R+L (6) | ≥ 1 accept | 0 accepts | 0 accepts, R/T/S/M at rung 5 |
| 1e6, 1e9 (134) | descriptive | descriptive | descriptive |
| All accepted artifacts | upward-closed acceptance (P1) | — | — |

## Design
- Manifest (frozen now): rows of results/proof/lean_goedel_kitg_dev.jsonl (sha256 3fcda18e…) with:
  - name ∈ g1_dev_015…g1_dev_059 (dev.jsonl tiers: 015–029 = 1e4, 030–044 = 1e6, 045–059 = 1e9);
  - finish == "stop" and ok == false;
  - an errors entry containing "maximum recursion depth".
  Expected: 209 (1e4: 75), with 184 R-only (errors == ["maximum recursion depth has been reached"]).
  A different count means INFEASIBLE. Key = (name, sample).
  - Statement and header come from dev.jsonl (sha256 1dbe1c3e…); the body is the row's `body`, and its
    sha256 is recorded.
  - Dedupe key = sha256(header‖formal_statement‖body‖rung config); results are attributed to all
    members.
  - Bodies containing `set_option` are flagged (expected 0).
- Rungs, run for EVERY artifact (no early stop):
  - rung 1 = byte-identical replay (no inserted line; Lean default 512);
  - rungs 2–5 insert one header line `set_option maxRecDepth D` after `set_option maxHeartbeats 0`,
    with D ∈ {4096, 32768, 262144, 2097152}.
- Fixed at every rung:
  - single-artifact file, `lake env lean`, Lean v4.15.0 + Mathlib from $POC_DATA/mf2f
    (run_lean.py:1,11,17), `lean --version` and the lake-manifest sha256 recorded;
  - timeout 600 s; Slurm `sbatch --wrap -c 1 --mem=16G`;
  - thread stack UNCHANGED (no flag); maxHeartbeats 0 as in the header.
- Acceptance: exit 0, no error lines, and `#print axioms` ⊆ {propext, Classical.choice, Quot.sound}
  (no sorryAx, no ofReduceBool).
- Outcome classes: A, R, T (timeout), S (stack overflow), M (out of memory), L (other; first message
  kept).
- Controls (known-answer; any failure means INFEASIBLE):
  - C1 planted positive: `(Finset.filter (fun n => n % 7 = 3) (Finset.range N)).card = c := by rfl`
    for (N, c) ∈ {(2000, 286), (20000, 2857), (200000, 28571)}. At least one N must show R at rung 1
    and A at some higher rung. The KIT-G-form variant (the S-characterisation `have` then `rfl`) is
    descriptive.
  - C2 negative: the same with c + 1, never A at any rung.
  - C3 the 28 accepted G1 rows: A at rungs 1 and 5.
  - C4 brute_dev_1e4.jsonl rows marked ok: A at rung 1.
  - C5 drift: rung 1 reproduces an R error for ≥ 95% of manifest artifacts.
  - C6 body sha256 equals the stored body.
- Processing order and completion rule (cap enforced):
  - Order: controls, then 1e4, then 1e6, then 1e9. Within a tier, sha256(name‖sample‖"E-0029") order.
    An artifact's five rungs complete before the next artifact starts.
  - Worst-case projection for controls plus 1e4: 75×5×600 s + 28×2×600 s + 6×5×600 s + 9×600 s
    ≈ 79 CPU-h, below the 120 CPU-h hard cap, so 1e4 is guaranteed to complete.
  - Later strata run until the cap. Artifacts cut by the cap are INCOMPLETE; artifacts never started
    are NOT RUN. Neither ever counts as non-recovery.
  - After 10% of the queue, write a projection; it is informative only.

## Metrics
- Per artifact and rung: outcome class, the transition from rung 1, wall time, peak RSS, and the
  first error message.
- Per stratum (tier × kind × R-only / R+L): counts of artifacts and distinct statements that are
  accepted, R, T, S, M, L, incomplete or not run.
- Statement success is reported separately from attempt recovery.
- No population intervals (selected finite set).
- Generation tokens are unchanged, so ΔU = 100·Δacc on G1 dev; CPU-h is reported separately.

## Decision rule
| Outcome | Interpretation | Claim change | Next |
|---|---|---|---|
| ≥ 1 accept at 1e4, controls pass | Local resource limitation for those artifacts | C-0036 existence component supported (after audit), scoped to (tier, kind); C-0037 invalidity contradicted for those artifacts only | S2 |
| Accepts only at 1e6/1e9 | Local resource limitation there | 1e4 prediction not fulfilled; no C-0036 support | S2 |
| 0 accepts at 1e4, all 75 complete, controls pass | Finite-ladder 1e4 prediction falsified | C-0036 refuted for this ladder only; no invalidity or lemma conclusion; L rows reported as exposed tactic failures | S2 |
| Upward-closure violated | Threshold model fails for those artifacts | report; P1 falsified | S1 redesign |
| Mostly R/T/S/M at rung 5 | Valid but beyond the ladder, unresolved | none | S1 only with a justified higher ladder |
| Any 1e4 artifact incomplete, or a control fails | Infeasible | none | repair, re-register |

## Budget
- GPU-h: 0. Slurm CPU: ≤ 120 CPU-h hard. Wall-clock: ≤ 72 h.
- Dev statements only; KIT-G test material is never touched or shown to the teammate.

## Pseudocode
```
assert sha256(rows)==3fcda18e… and sha256(dev)==1dbe1c3e…
M = select(rows, names 015..059, finish=="stop", ok==false, "maximum recursion depth" in errors)
assert len(M)==209 and count(M,tier=1e4)==75; record body sha256; dedupe
record lean --version, lake-manifest sha256
queue = controls + order(M by tier, sha256(name|sample|"E-0029"))
for item in queue while cpu_used + 5*600s <= 120h:
    for D in [replay, 4096, 32768, 262144, 2097152]:   # all rungs, no early stop
        r = check_single(header(+maxRecDepth D), stmt, body, timeout=600, axioms=True)
        log(item, D, class(r), wall, rss, first_error)
mark INCOMPLETE / NOT_RUN; evaluate controls C1-C6; test upward closure
report per stratum; apply decision table; cleanup tmp files on node
```
~~~

## Why Part I is first

- **Reach and cost.**
  - Part I gates every computation-method line (C-0025, C-0029, C-0033 to C-0035) for ≤ 8 CPU-h.
  - Part II informs one proof boundary for ≤ 120 CPU-h.
- **Outcome is open.**
  - OR is the cell whose sign is truly uncertain, and it can decide either way at the adjusted window (≤ 1.18 / ≥ 3.40, before W).
  - Euler sits at the boundary by planning arithmetic.
- **Assumption checks.** C-0038 and C-0039 cheaply test the exchangeability and independence assumptions under every ordering-averaged number in this record.

Part II's main information is in the 1e4 existence result and the error transitions. Its zero-recovery branch cannot separate invalidity from requirements beyond the ladder, so it ranks second.