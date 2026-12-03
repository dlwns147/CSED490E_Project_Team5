# Phase B blind review: S1 diagnose, thread T01 (Part B, label-free reinforcement learning)

## Summary

Both candidates propose a zero-GPU diagnostic on stored attempts as their top item, and both target C-0073 (the hypothesis that termination state explains the shorter-attempt correctness signal). Candidate A is broader. It uses one replicator-model quantity, the within-problem covariance Cov_i(R, Y) between a reward and correctness, to address five of the six focus claims, and it adds two GPU follow-ups. Candidate B is narrower and more careful about the measurement itself. It correctly finds defects in the E-0040 loader that A proposes to reuse "as written". I checked those defects in `poc/discord.py` this session, and they are real. I prefer A as the base for the synthesis, with B's loader and validation requirements merged in. A has one sub-design flaw, a majority-vote reward on MathConstruct construction problems, which must be fixed or removed. I am moderately confident in this ranking.

**What I checked directly:**
- `poc/discord.py`, the E-0040 stored-pair script, lines 93–103:
  - It loads rows with `rows[z["id"]][s] = z`, so a duplicate instance–seed row silently overwrites the earlier one.
  - For MathConstruct it sets `"tok": int(z.get("out_tokens") or 0)`, so a missing token count becomes zero.
  - It sets `"fin": z.get("finish") == "submitted"`, which reduces the finish reason to a Boolean.
  - It normalizes MathConstruct answers only by removing whitespace.
- The claims C-0054 and C-0070–C-0079 in the ledger.
- The graveyard: neither candidate revives a buried idea.

---

## Candidate A: covariance census, then gradient alignment, then run-to-run variance

### 1. Fatal flaws

- **The MAJ (TTRL-style majority-vote) reward is ill-defined on MathConstruct, which undermines the C-0072 and C-0076 cells there.**
  - MathConstruct problems ask for a construction (an object that meets constraints). They usually have many valid answers, and correctness comes from a checker, not from matching a single gold answer.
  - A "leave-one-out mode" over answers that the loader normalizes only by stripping whitespace will mostly find no agreement between attempts. The mode would then be an artifact of string identity, not of answer equivalence.
  - As a result, S(MAJ)/S(GOLD) (the majority reward's summed covariance relative to the gold reward's), the "wrong-mode share" (C-0072: majority reward reinforcing a wrong answer) and the "degenerate share" (C-0076: reward going to malformed answers) are not interpretable on MathConstruct.
  - These cells are meaningful only on Euler, where answers are single numbers. A does not draw this distinction.
  - Fix: restrict the MAJ parts to Euler (and to OR, if needed), or freeze a semantic equivalence rule for constructions in advance.
- **"It reuses the E-0040 code path, so it can be executed as written" is false for the SHORT and SHORT|FIN endpoints.** (SHORT is a within-problem length-rank reward. SHORT|FIN is the same reward computed only within strata where both attempts have the same finish state.)
  - On MathConstruct, the loader turns a missing `out_tokens` into 0. A corrupted attempt would then rank as the shortest, which inflates or deflates SHORT in an unknown direction.
  - The loader also collapses the finish reason to submitted / not submitted, so A's "equal truncation status" matching cannot be computed from its output.
  - This is fixable, but A states executability as an advantage over B. The four earlier S1 iterations failed to lock precisely because designs could not be run as written.

### 2. Evidence problems

- **The MDE is derived from a simultaneous interval.** ("Simultaneous" means the interval is adjusted for multiple comparisons; MDE is the minimum detectable effect.)
  - A computes s_D/√n ≈ 0.056 from C-0054's interval [0.545, 0.770] by treating its half-width as about 2 standard errors.
  - That interval is a simultaneous interval across signals and problem families, so its critical value is larger than 2. The implied standard error, and therefore the MDE of about 0.16, are overstated.
  - The direction is conservative, but the number should not be carried into a prereg.
- **"Leave-one-out mode … answer normalization frozen in advance."** No normalization exists for constructions (see the first fatal flaw).
- **The citations are clean.** A flags TTRL ("arXiv:2504.16084") as an unverified recollection and keeps it out of any refs block. That is the correct handling.
- **The OBS tags are accurate.** The tags on discord.py's fields and on the absence of `outs` (stored tool outputs) for MathConstruct are borne out by the code.

### 3. Fixable weaknesses

- **Which model generated the stored rows is not known.** A flags that the OWN-EF rows may come from gpt-oss-120b while training would use gpt-oss-20b. That makes the census a statement about a different sampling distribution than the one being trained. The cheapest check is to read the recipe or config metadata of the OWN-EF rows before running the census.
- **The 30-problem hand audit is presented as giving a "bound" on the C-0075 correction** (C-0075: apparent reward value coming from label or accounting errors). A sample chosen by largest |Ĉov(MAJ) − Ĉov(GOLD)| is a selected subset, so it can find faults but cannot bound a population correction (rule 16). B states this correctly.
- **Proposal 2's predictions cell for C-0074 is mis-filled.** C-0074 is cross-problem interference in shared parameters. A writes "diagonal positive" where the discriminating prediction is that the off-diagonal sum is negative. A also gives no MDE for slope versus curvature at n = 80 problems, and it does not say how the GOLD-reward check (at least 90% positive alignment) handles teacher-forced log-probs on a mixture-of-experts model.
- **Proposal 3's cost is not credible as stated.** A estimates 14 GPU-h for four LoRA RL runs of 50 steps each plus 4 × 1,600 evaluation generations. A admits throughput is unmeasured, so this is not a cost estimate. A correctly defers Proposal 3.
- **Bundling risk.** Proposal 1 carries seven measured quantities. The operator directive warns that oversized designs failed to lock. The synthesis should register the C-0073 endpoint and the S(R)/S(GOLD) census, and leave the rest as descriptive.

### 4. Unique value

- **The replicator identity dE_q[Y]/dt = Cov_q(R, Y)** links the Part A selection quantity p(1−p)(2r−1) to the first-order training signal of Part B. It turns "which reward?" into a measurable ratio, S(R)/S(GOLD), that any reward can be scored on. The identity itself is textbook replicator dynamics and should not be claimed as novel. Its use as a pre-training reward screen is the useful part.
- **The closed form for a wrong-mode majority reward, Cov = −p·q_m** (q_m is the modal answer's probability mass), gives C-0072 a number the census can contradict.
- **The replicator model and C-0071's logit model predict different difficulty profiles**: the alignment scales with Cov_i in one and with [p(1−p)]² in the other. Proposal 2 can therefore tell the two models apart.
- **The trace term Cov(R, tokens)** predicts how much each reward will change output length (rules 10 and 13).
- **A declares in advance** that the C-0073 cell is "imprecise" if fewer than about 60 finish-concordant problems remain.

### 5. Clarity

- The terms "replicator", "SHORT|FIN" and "S(R)" are defined. "a_i = g_Y,i · g_R" is not explained for an outsider: it is the dot product of the correctness gradient on problem i with the reward gradient.
- The table thresholds ("≥ ⅓") are labelled descriptive. The synthesis must replace them with prereg rules.

---

## Candidate B: one validated, termination-matched shortness test

### 1. Fatal flaws

None. The design is internally sound, and every claim it makes about the old loader is true (I verified each one above).

### 2. Evidence problems

- **No fabricated citations; B cites no papers.**
- The design alternative "r_matched = 0.60" is honestly tagged as speculation (SPEC).
- One caution: B cites `E-0040/audit.json` for the statement that "raw rows were unavailable for verification". I did not confirm that wording in the audit file. The synthesis should quote the audit's actual text.

### 3. Fixable weaknesses

- **The validation cost is unbounded, which risks a fifth S1 that cannot be executed.**
  - B requires validating *all* attempts that can enter matched pairs, including concordant ones.
  - On MathConstruct that can be up to 276 × 12 = 3,312 attempts against a checker with known statement–checker mismatches (E-0004).
  - B says the cost is "unmeasured" and gives no fallback endpoint. The operator directive treats a prereg that cannot be executed as written as a fatal flaw. B should name a bounded scope, for example matched pairs only plus a sensitivity bound for unvalidated cases.
- **There is no numerical power estimate.** B explicitly declines to provide one. A's rough figure, a pooled-rate MDE of about 0.16 (overstated, as noted), suggests that a 0.10 design effect may already be underpowered on the matched subset. B should have computed at least the count of finish-concordant discordant problems as the zero-cost first check.
- **B's link to Part B is thin.**
  - It tests only whether shortness is informative for selection. It has no model of how that information becomes a training update, beyond deferring to S2.
  - It drops C-0072, C-0076 and C-0077 entirely. Those are the claims that separate the majority-vote (TTRL) baseline from a shortness reward.
  - The thread title requires comparing against majority-vote RL, so this leaves the thread's main contrast unaddressed.

### 4. Unique value

- **The loader-defect inventory**: duplicate rows overwrite silently, missing tokens become zero, and the finish reason is reduced to a Boolean. This must be a precondition of any stored-row prereg in this thread, including A's.
- **Label corrections can create discordance as well as remove it,** so the validation population must include pairs that are currently concordant. A misses this.
- **A problem-weighted ratio estimator,** with pair eligibility recomputed inside each bootstrap replicate and a preregistered rule for replicates that are undefined.
- **A known-answer test that exercises the implementation itself**: conflicting duplicates, missing fields, ties, and label corrections that create discordance. This is stronger than A's test, which plants effects but not defects.
- **Generated length is kept separate from total charged tokens,** and utility is marked unavailable rather than computed with zero costs.
- **A clean outcome table** that keeps infeasible, falsified and imprecise apart (rule 15).

### 5. Clarity

- B is clear and self-contained.
- Some sentences are abstract ("documented execution conditions", "frozen execution and termination conditions") without saying which fields of the stored rows those are. The synthesis should name the fields: `finish`, truncation flag, `calls`.

---

## Head-to-head

Candidate A is more useful for the thread's next step. Its covariance census scores every candidate reward, including the TTRL-style majority-vote baseline, on one first-order scale that also predicts length drift. It does this at 0 GPU-hours, and it supplies the effect size that any later RL power gate needs. Candidate B's top proposal is a strictly better-built version of A's C-0073 endpoint. Its validation scope, however, has no cost bound, and it leaves the majority-vote-versus-shortness contrast untouched.

The synthesis should take A's census, apply B's loader rules, B's known-answer defect cases and B's label-validation scope to it, and restrict MAJ to Euler unless an equivalence rule for constructions is frozen.

```verdict
preferred: A
fatal:
  A: ["MAJ (majority-vote) reward and the C-0072/C-0076 wrong-mode and degenerate-share cells are ill-defined on MathConstruct construction problems, which have many valid answers and whitespace-only normalization", "claims executability by reusing the E-0040 loader, which zero-fills missing MathConstruct token counts, overwrites duplicate rows and collapses finish to a Boolean, corrupting SHORT and SHORT|FIN"]
  B: []
fabrication_suspected:
  A: []
  B: []
```