# S1 — Diagnose, iteration 9

## Summary

I read the charter, the directives, the claims ledger, the graveyard and the iteration-7 synthesis. The newest operator directive says three things. E-0042 (the zero-GPU STRAT-LEDGER accounting run) is **infeasible as run**, so its numbers are descriptive only. The next step is one minimal method proof-of-concept (PoC): an execution-based **checker** that the model writes for its own answer. That PoC needs a model of gain whose true-positive rate (TPR) and false-positive rate (FPR) come from a stored-row pilot first. S1 forbids proposing methods, so all three proposals below are diagnostics. Each one pins down the quantities that the checker model or the gate model (C-0046, C-0047) needs, and each one gives different results under the competing hypotheses.

The top proposal measures the checker's discrimination, TPR and FPR, on stored first attempts from Euler and MathConstruct, at about 4–6 GPU-hours (an estimate, not measured). It also tests whether the checker's verdict tracks correctness or only how the answer looks. I am fairly confident about the ranking. I am not confident about the GPU-hour figures or about what fraction of attempts can be checked at all, and that fraction is itself a measured output.

**What is already established** (all from audited experiments in the ledger):
- **C-0042**: on recorded labels and recorded tokens, hindsight-oracle headroom at K=2 is above 2 U on all three families. The point estimates are +7.14 U (Euler), +2.85 U (OR) and +6.45 U (MathConstruct) over taking one attempt (ONE). [OBS:E-0035]
- **C-0054**: within-pair trace signals are weak. Choosing the shorter attempt picks the correct member 0.661 of the time on MathConstruct (interval [0.545, 0.770]). Token and call signals are near 0.5 on Euler and OR. [OBS:E-0040]
- Without a gate, every such signal loses to taking one attempt. [OBS:E-0040]

So the open question is whether some signal with discrimination r close to 1 exists, and what it costs. Free trace signals do not supply one.

---

## Proposal 1 (top): CHECK-PILOT — measure checker TPR, FPR and whether the verdict tracks correctness, on stored first attempts

**Targets.**
- C-0046: the value of buying attempt 2 is 100·p(1−p)(2r−1) − c_A. Here p is the problem's success rate per attempt, r is the selector's within-pair accuracy and c_A is the acquisition cost.
- The operator's checker model.
- The unresolved shared-misconception question carried over from iteration 7: does J_sil = (1−ρ)·J_ind hold? J_sil is the checker's discrimination on "silent" wrong answers (submitted normally, printed by own code, still wrong). J_ind is its discrimination for an independent solver. ρ is the error correlation between solver and checker within the same model.
- C-0049 (parked): trace-only conversion is bounded by the visible-failure fraction.

**Exact gain model** (exact, not factorised). F is the checker's flag, Y1 and Y2 are the correctness of attempts 1 and 2, c2 is attempt 2's cost and C_v is the checker's cost:

G = E[F·(100(Y2 − Y1) − c2)] − E[C_v]

Under constant rates this reduces to the operator's form:

G ≈ 100·P(Y1=0, Y2=1)·TPR − E[C_v] − FPR·P(Y1=1)·(c2 + 100·P(Y2=0 | Y1=1)) [INFER]

**What is measured.**
- Take every problem's seed-1 first attempt: Euler 170 problems and MathConstruct 276 instances (92 source clusters).
- gpt-oss-120b writes a small-instance brute force or property test for the attempt's answer. Its tokens are charged as C_v.
- For each attempt we record:
  - checkable or not, a measured feasibility outcome, because stored code is truncated at 3,000 characters (C-0050);
  - the flag F;
  - checker tokens and finish reason;
  - whether the checker code ran, and its exit status.
- From these we estimate TPR = P(F=1 | Y1=0) and FPR = P(F=1 | Y1=1), separately for the visible and silent wrong strata.

**Anchoring control** (what discriminates the hypotheses). For each correct attempt, also run the checker on (i) the true answer and (ii) a perturbed wrong answer with the same code. If the flag rate on perturbed answers is near FPR, the checker is not reading the answer. Only an answer-dependent flag can produce r close to 1.

**Predictions under each hypothesis**

| Hypothesis | Silent-stratum TPR − FPR | Flag rate on perturbed answers | Break-even check: G > 2 U? |
|---|---|---|---|
| Independent checker (ρ≈0) | ≈ visible-stratum J | high (≫ FPR) | possible, if TPR > TPR* |
| Shared misconception (ρ→1) | ≈ 0 even though visible J > 0 | high (the checker is answer-sensitive but carries the same error) | no on silent errors; the gain is bounded by the visible fraction |
| Surface checker (C-0049 extended) | ≈ 0 | ≈ FPR (answer-insensitive) | no |
| Infeasible | — | — | checkable fraction < 50% means "infeasible as designed" for that family |

TPR* is the break-even TPR from the gain model above. P(Y1=0, Y2=1) and P(Y1=1) are computed from the E-0035 stored panels **before** any checker call, so the threshold is frozen in advance. [INFER]

**Smallest setup.** One seed per problem (446 first attempts), plus 446 perturbed-answer controls on the correct subset only. There is no new solving; the answers are the stored ones. Euler and MathConstruct only, per the directive. The MathConstruct grader must not be exposed to the checker, because that would be test-time oracle leakage.

**Known-answer test.** Plant 20 synthetic Euler-style problems with closed-form answers (for example, counts of residues mod m up to N). Ten carry correct answers and ten carry off-by-one answers. The pipeline must recover TPR ≥ 0.9 and FPR ≤ 0.1 on them before the real rows are read.

**Power.**
- With n_w wrong first attempts in a stratum, SE(TPR) ≤ 0.5/√n_w. Clustering is by problem; for MathConstruct, by source.
- The minimum detectable effect is MDE ≈ 2.80·s_D/√n_clusters, computed from a problem-clustered bootstrap.
- The silent-wrong counts per family are unknown here. The cheapest check is to count them on the stored rows (0 GPU) before locking.
- If the silent-stratum count gives an MDE on J above 0.25, pool seeds 1–2. Seeds are not independent clusters, so the clustering stays by problem.

**Cost.** About 1,300 checker calls on gpu-server GPUs 6–7, estimated at 4–6 GPU-hours with a hard cap of 8 [SPEC]. Every run goes through `python -m rloop job`.

**Ledger consequences.**
- If silent J ≥ the TPR* gap: add an observation, and the next stage is S3 → a preregistered CHECK PoC that compares paired U against PHP and ASC-2 (ASC-2 is the two-attempt plurality-vote baseline).
- If silent J ≈ 0 with high answer sensitivity: support the shared-misconception model and add a hypothesis with an estimated ρ. The checker method then goes to the graveyard, with revive_if "a cross-model checker has ρ < 0.5".
- If the perturbed-answer rate ≈ FPR: the checker is a surface signal, and C-0049 is un-parked.
- If the checkable fraction is too low: record "infeasible as designed". This is not a falsification.

---

## Proposal 2: is the rescue mass shaped as an inverted U in difficulty? (C-0046 vs C-0047, 0 GPU)

**Targets.**
- C-0046: rescue mass P(Y1=0, Y2=1 | p) = p(1−p), so it peaks at intermediate difficulty.
- C-0047: information available before the acquisition decision predicts poorly whether buying attempt 2 pays.

**What is measured.** On the E-0035 panels (Euler seeds 1–6, MathConstruct seeds 1–12, OR seeds 1, 2, 5):
- Compute a leave-pair-out estimate p̂ per problem, using the seeds outside the pair.
- Bin into fixed quintiles and report the rescue mass in each bin.
- Report the ceiling A_early = Σ_cells (E[V | cell])₊ over a frozen 3×3 partition of the information available before buying attempt 2 (F1): first-attempt finish status × a log-token tercile. V = 100(1−Y1)Y2 − c2 is the net value of buying attempt 2.
- Use the finite-cell propagation already registered: the interval is taken on each cell mean, then the positive part.

**Predictions under each hypothesis**

| Hypothesis | Rescue mass vs p̂ | A_early (F1 partition) | Oracle band gate G_band |
|---|---|---|---|
| C-0046 | inverted U, peak at p̂ ≈ 0.5 | ≥ G_band | > 2 U |
| C-0047 | inverted U possible | upper limit < 2 U while H₂ > 2 U | not attainable from F1 |
| Monotone (both wrong) | decreasing in p̂ | — | C-0046 falsified |

**Known-answer test.** A synthetic beta-binomial population with the plain-BB fit's shape parameters. The bins must recover p(1−p) within interval.

**Cost.** 0 GPU, under 1 CPU-hour. It must run through the job wrapper, because E-0042 failed on provenance.

**Ledger consequences.** A monotone result refutes C-0046. An A_early upper limit below 2 U supports C-0047 within the scope of that partition, and pushes method effort toward checkers (Proposal 1) and away from gates.

**Weakness.** Leave-pair-out p̂ from 1–4 remaining seeds is very noisy. On Euler and OR, binning attenuates the curvature, so the result may be imprecise. That is why this ranks below Proposal 1.

---

## Proposal 3: label audit of discordant pairs before attributing any rescue (C-0048, 0 GPU, manual)

**Target.** C-0048: hindsight maximisation picks out misgraded attempts. This is a precondition for interpreting P(Y1=0, Y2=1) in Proposal 1's model (project rule 14).

**What is measured.**
- Draw a blinded random sample of 40 discordant pairs and 40 concordant pairs on each of Euler and MathConstruct. The sample is random, not ranked by contribution.
- For each pair, record the defect rate (gold, grader or specification) and same-normalised-answer discordance.

**Predictions**

| Hypothesis | Defect rate, discordant vs concordant | Same-answer discordant pairs |
|---|---|---|
| C-0048 true | discordant ≫ concordant | > 0 |
| C-0048 false | equal | 0 |

**Known-answer test.** 10 pairs with planted grader errors, mixed in blind, must all be found.

**Cost.** 0 GPU, about 2 hours of labelling (Claude does it).

**Ledger consequences.** A confirmed C-0048 deflates P(Y1=0, Y2=1) and the TPR* computation. Proposal 1's threshold would then be recomputed on corrected labels before the PoC.

---

## Why the top proposal beats the others

Proposal 1 is the only one that measures the quantity that decides the operator-mandated method: whether some signal reaches r close to 1 on **silent** errors, at what token cost. It also separates three mechanisms (independent, shared-misconception and surface checking) that predict different TPR − FPR and perturbed-answer patterns. Proposals 2 and 3 are cheaper and should run alongside it on CPU, but they only bound or clean the opportunity. They cannot show that a realisable signal exists, and Proposal 2 is likely to come back imprecise on Euler and OR.

## Parking lot
- Proof track: the G1 resource ladder is in the graveyard (G-0012), and no revive_if condition is met. I propose nothing on proofs this iteration.