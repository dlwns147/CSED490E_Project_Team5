Both candidates read; now writing the review.

# Phase B: blind review, S2 problem discovery (iteration 32)

## Summary
Candidate A is the more useful of the two. It goes after the Euler gap that the latest directive names: PHP (Progressive-Hint Prompting) gains accuracy over one attempt on the 170 Euler problems, while fresh resampling does not. A checks its numbers against `experiment/results/report.json` (the stored-row summary from E-0049, the Euler second-attempt diagnostic). Each problem comes with a 0-GPU check and then a small fresh-generation check. Its main weakness is that it frames the PHP effect in accuracy points rather than utility, and it does not deal with two graveyard entries that already cover PHP. Candidate B is careful and correct but generic. It skips the Euler gap and gives few runnable pilots, even though the directives ask for several. I found no fatal flaw in B and one serious but fixable flaw in A. I am moderately confident in this ranking.

---

## Candidate A

### Fatal flaws
None that sink the whole candidate. The problem below seriously weakens P1, A's top-ranked problem, but it can be fixed.

**P1 leads with accuracy and drops the utility rule (project rule 10).** A describes PHP as "about +7.6 accuracy points". It uses A's own table: PHP gets 59.4% at 23.5k tokens and ONE (a single attempt) on seed 5 gets 51.8% at 10.0k. Recomputed with U = 100·acc − 0.5·ktok:
- PHP: U = 59.4 − 11.8 = 47.6.
- ONE: U = 51.8 − 5.0 = 46.8.

So PHP's advantage is about **+0.8 U** on one seed. That matches what the charter already records: P-PHP gains about +1 U per seed, with a minimum detectable effect (MDE) of about 4.7 U at n = 170. G-0007 (provenance-gated PHP, closed as *imprecise, not falsified*) holds exactly that result. ASC-2 (two attempts with a selector) gets U = 54.8 − 13.6 = 41.2, about −5 U against ONE. So "PHP beats resampling" holds on U. "PHP captures substantial headroom" does not. A needs to report P1 on U and say that a +0.8 U effect sits below the known MDE.

### Graveyard problem (rule 3)
P1's explanation is that a numeric hint turns would-be timeouts into submitted answers, a termination channel. That is a mechanism for how hints act. The graveyard already holds two related entries:
- **G-0006** (hint adoption as a closeness-based or adoption-only mixture). Its revive condition is "a two-component model (adoption + recomputation) predicts held-out PERT outcomes within 8 points".
- **G-0007** (P-PHP as a policy, closed as imprecise).

A's termination channel is in effect a second component next to adoption. A should say that P1 is an attempt to meet G-0006's revive condition and state the prediction it would test against held-out outcomes. As written, it reopens graveyard ground without saying so.

### Evidence problems
- **The numbers come from a report the audit flagged.** The table cites `report.json`, which still says `"pass": true` while the executor marked E-0049's registered endpoints infeasible. A does label the numbers "descriptive only" and raises the flag in its process note, which is good. Still, P1's headline rests on a single seed whose labels were never re-audited, under the C-0048 concern that recorded labels may be inflated.
- **An overstated inference.** A writes: "copying the first answer back cannot raise accuracy above the first attempt. A gain from 'any number' means the hint changes the second attempt's own behaviour." The second sentence follows from E-0013/E-0014. But putting the cause on *termination* is a guess with no stored finish-reason evidence behind it, and the text should be tagged [SPEC], not [INFER].
- **One citation I could not check.** I did not verify `arXiv:2603.02203` ("Tool Verification for TTRL") in this session. It may be real, but the synthesis should check it before the citation survives. The other citations are plausible, real papers: PHP (2304.09797), DeepConf (2508.15260), TTRL (2504.16084), 2505.17813 and 2505.00127.

### Fixable weaknesses
- **P1 gives no MDE.** P1's fresh three-arm run has no MDE stated, which rule 11 requires before any run. At n = 170 with s_D of roughly 9 U (the `sD_failure` value in `report.json` is 9.46), the MDE is about 2 U. That is larger than the +0.8 U effect, so P1 as an effect on U is underpowered. Its accuracy-decomposition question may still be powered and should be argued on its own terms.
- **P4's arithmetic is correct.** Selection gain is about 100·P(discordant)·(r − 0.5), and with r = 0.75 a second attempt at about 5.25 U breaks even only when P(discordant) > 0.21. This is a useful, cheap result.

### Unique value (keep in the synthesis)
- **P1's 0-GPU cross-tab.** Split the PHP gain by the first attempt's finish reason and by whether it submitted an answer, and check that budgets and readers match. This directly targets the directive's Euler gap.
- **P1's random-number-hint arm.** It also serves the termination question.
- **P3's difficulty-stratified shortness test**, with p̂ (estimated per-problem success rate) cross-fitted on held-out seeds. It reconciles C-0054 (shorter attempt right 0.661 of the time on MathConstruct) with the flat result on Euler, and it matters to T01's reward choice.
- **P4's break-even condition.**
- **The process note** that `report.json`'s `pass: true` must be corrected.

### Clarity
- "PERT" never appears. "P-PHP" and "PROV2" are used without definitions.
- P2's "A between 0 and 43 U" needs a definition of A (the partition ceiling) at that point.

---

## Candidate B

### Fatal flaws
None.

### Evidence problems
None found. B's FACT tags are all on real papers: 2508.15260 DeepConf, 2506.15707 Every Rollout Counts, 2407.21787 Large Language Monkeys, 2304.09797 PHP and 2504.16084 TTRL. B's OBS tags correctly report that E-0049's endpoints were infeasible.

### Fixable weaknesses
- **It skips the directive's target.** The 12-02 directive says "find the Euler gap", meaning PHP's gain against resampling on Euler. B never takes up the PHP-versus-resampling contradiction, which is the most concrete, cheaply checkable anomaly in the bundle.
- **Few pilotable ideas.** The 12-03 directives ask every S2 output to propose several pilotable ideas. B's four questions cost 4–12 GPU-hours each. B leaves out MDE inputs for all of them and calls its own fourth candidate "not run-ready". No 0-GPU check is offered, even where one exists, such as counting discordant pairs or running a finish-reason cross-tab.
- **Problem 1 may not separate the hypotheses.** Its nested-partition inequality A_s ≤ A_t ≤ E[D₊] is true by Jensen's inequality, and B says so. But a gap between early and late partition value cannot tell C-0047 (late-arriving information) apart from plain predictive improvement with more of the trace. B does not name an outcome that would falsify the late-information story.
- **The PHP citation is in the wrong place.** In Problem 3, PHP is cited as the "closest work" to accounting and grading distortion, and it is not related work there.
- **No ranking scores.** B declines to give probability-of-reality scores, which the stage instructions ask for at least qualitatively.

### Unique value (keep in the synthesis)
- **The exact correction identity** ΔU_recorded − ΔU_validated = 100·E[e_π − e_b] + 0.5·E[m_π − m_b]. Here e is recorded-minus-validated correctness and m is omitted thousands of tokens, for the policy π and the baseline b. It also notes that an oracle choice must be recomputed after correction. This is the right frame for C-0048.
- **Problem 2's separation** of the rescue contrast (the registered +10-point prediction) from the selection-harm-plus-cost payoff.
- **The wrong-answer collision model** Σ Var_Z(w_iZa) ≥ 0 for lineage dependence, a clean, testable prediction.
- **It keeps the three outcomes apart** throughout: infeasible, falsified and imprecise.

### Clarity
- The opening is dense with hedges.
- "the project's 2.0-utility-unit threshold" is not explained.
- The 4–8 GPU-h budgets are stated with no throughput basis.

---

## Head-to-head
A is more useful for the next step. It targets the anomaly the directive names, ties each problem to stored numbers, and offers 0-GPU checks before fresh generation, so it gains more information per unit cost. Before synthesis it has to restate P1 in utility (about +0.8 U, inside G-0007's imprecise band) and frame P1 as an attempt at G-0006's revive condition. B's correction identity and failure-recovery payoff formula should be merged into A's P2 and P1 checks.

```verdict
preferred: A
fatal:
  A: []
  B: []
fabrication_suspected:
  A: ["arXiv:2603.02203 (Tool Verification for TTRL) not verified in this session; check before keeping"]
  B: []
```