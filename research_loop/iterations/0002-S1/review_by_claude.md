# Phase B: blind review, iteration 2, S1 (Diagnose)

**What I checked.** I read the bundle and checked the candidates' recorded-value claims against the project record:
- `docs/prereg/PREREG_DIFF.md`, lines 1735–2110;
- `host/proof/kit_gen/BRIEF.md`;
- `host/PROOF.md`, lines 602–753;
- `host/rloop/experiments/E-0012`, `E-0016` and `E-0026`;
- `host/rloop/iterations/0001-S2/claude.md`.

I also checked arXiv IDs by web search. I ran no measurement.

**A finding both candidates missed** [OBS: PREREG_DIFF lines 1974–2106]:
- **The record already contains a prospective, replicated gate-plus-selector policy: OWN-EF-GJ on MathConstruct.** OWN-EF-GJ runs one OWN-EF attempt. If that attempt used more than 7,536 generated tokens, it buys a second attempt and a code-running judge picks between the two.
- Against one OWN-EF attempt (ONE), its utility gain was:

  | seed pair | GJ − ONE utility |
  |---|---|
  | 7/8 | +3.31 [+1.36, +5.51] |
  | 9/10 | +2.34 [+0.65, +4.20] |
  | 11/12 | +1.34 [−0.16, +3.01] |
  | **pooled** | **+2.33 [+1.06, +3.73]** |

- The same gated judge transferred to MathConstraint: GJ-7536 − ONE pooled +0.88 [+0.03, +1.65] (line 2100).
- PROV-CONF tested "the PROV flag decides whether, tail confidence decides which" on Euler: −0.15 [−1.18, +0.88] against PROV2 (line 1984).
- GATE-JP's own registered rationale (line 1977) is the pooled-vs-within-pair split. That is, a difficulty signal decides *whether* to buy a second attempt, and an instance signal decides *which* attempt to keep.

None of this is in `claims.jsonl`, so C-0025 was written without it. On MathConstruct, C-0025 already has a positive answer for the gated-judge class, as long as that grader is valid. Under rule 14 (evaluation first), that grader still needs an audit, because the MathConstruct checker mismatches of E-0004 [OBS: CHARTER §6] may also affect these rows.

---

## Candidate A

### Fatal flaws
1. **The premise of Proposal 1 is contradicted by the record, which it missed.** A says "about 15 selectors tie PHP" and puts measured free-signal policies at about +0.4 to +1.2 U.
   - It takes ONE as the strongest MathConstruct baseline ("+SUBMIT-F, to be re-based"), sets its MathConstruct prior to H1 ("no signal can claim it"), and states an oracle margin of "≈ +6 over that baseline".
   - But the MathConstruct recipe is OWN-EF-GJ: +2.33 [+1.06, +3.73] over ONE, prospective and replicated. Its selector has within-pair rates of 0.76–0.80, so its instance signal is δ > 0, bought with judge tokens.
   - Re-based on OWN-EF-GJ, the MathConstruct oracle margin falls to about +3.6 [INFER: 5.9 − 2.3, using A's own OWN-E pass@k; the OWN-EF pass@2 is not in the lines I read]. That is close to any reasonable MDE, so the sign predictions in A's discrimination table change on the family A expected to be most informative.
   - A also presents its difficulty/instance decomposition as new, but it is the stated rationale of GATE-JP. That is the same "rediscovery" process failure A correctly charges to iteration 1's P5.
   - This invalidates Proposal 1's predicted outcome on MathConstruct and its headline explanation ("everything ties PHP = small instance part"). It does not invalidate the measurement itself, which is still runnable once re-based.

### Evidence problems
- **The Beta parameters belong to the model A says it rejects.** A says "I use the plain BB, not ZIBB" but integrates over Beta(0.66, 0.27). Those are the beta-component parameters of the **ZIBB** fit, which carries a zero mass π0 = 0.26 [OBS: E-0012/results.md line 6]. The "≈ +1 U difficulty part" on Euler therefore uses the zero-inflated model's component without its zero atom.
- **The MDE 4.7 is mis-tagged and belongs to another contrast.** A tags it `[OBS:E-0017]`, but it comes from the P-PHP − PHP contrast in E-0015/E-0016 (CHARTER §6). It is not the MDE for an oracle-minus-PROV2 contrast. A does defer the contrast-specific MDE to step 3, so this is a placeholder that is labelled wrongly.
- **The "difficulty part" already contains instance information.** The difficulty part 100·p(1−p)·(2w−1) − 0.5t assumes a selector with w = 0.70–0.75. But w is the within-pair rate, which A itself says identifies δ. So the "difficulty part" is really gate-without-instance-information plus selector-with-instance-information. With w = 0.5, A's own formula gives −0.5t. The decomposition needs to be restated as gate-level versus selector-level instance information. Otherwise the H1 row ("instance part ≈ 0, within-pair ≤ 0.6") contradicts the w that A uses to explain the measured +1 U.
- **Two arXiv IDs are unverified.** arXiv:2506.12721 could not be located by my search. The title of arXiv:2506.15707 ("Every Rollout Counts: Optimal Resource Allocation for Efficient Test-Time Scaling") appears in a secondary citation, but its ID is unconfirmed. A honestly marks both "seen in search, not checked" and does not tag them FACT, but lists them under "Sources". Under rule 2 they should be dropped or marked "unverified recollection".
- **Verified as correct:**
  - The CONF-E2 numbers: ONE 45.6% at 9.30k, ORACLE2 53.5%, CONF-TAIL − PROV2 −0.87 [−3.34, +1.53], within-pair 0.70 (lines 1873, 1885).
  - The JUDGE-MC2 and DIFF-T phase-1 numbers.
  - All three oracle computations (+5.4, +5.9, +3.1).
  - The BRIEF facts: `decide +kernel` 9/9 at 10⁴ and 0/9 at 10⁶; Goedel 6/15 at 10³, exactly the periodic statements; 0/45 at ≥ 10⁴; recursion depth 236; gpt-oss 0/36 at the period lemma.
  - E-0026: rounds = 2 on 107 problems.
  - DeepConf, arXiv:2508.15260, "Deep Think with Confidence".

### Fixable weaknesses
- **Proposal 2, stage B, needs clustered power.** The 27 periodic statements come from only 3 condition kinds (divisibility, squares, gcd), and success under H_lemma is predicted to be constant across N. A problem-clustered bootstrap (rule 11) therefore has far fewer than 27 effective units.
  - With 9 template-level clusters, the MDE is about 2.80·0.46/√9 ≈ 0.43. That exceeds the predicted H_lemma − H_apply gap of 0.3.
  - A's stated MDE of 0.25 assumes independence. Fix: add templates (several moduli per kind), and compute the MDE clustered by kind.
- **Proposal 2, A3, mixes two causes.** Swapping the closing tactic changes the artifact. A recovery then cannot tell "Goedel's skeleton was right, but the resource limit was too low" apart from "a different tactic would have worked". B's unchanged-artifact resource ladder fixes this and should run first.
- **Proposal 3's H_cens is mis-specified.** "Continued rate ≈ σ̂ of finished attempts" assumes σ(T) is flat in T. A fixed cap is non-informative censoring by construction, so the real question is whether σ(T > 16k) equals σ(T < 16k). Stage 0's hazard-by-length estimate should set the H_cens prediction, rather than the ratio thresholds of 1 and 0.3.
- **Step 0 (C-0024) is called "bounded by 107", but 107 is the number of PHP problems with two rounds,** not the number whose trajectory changed between readers. State the bound correctly.

### Unique value (should survive)
- **The verified correction that logits have been measured.** Iteration 1's P5 said "Answer-token logits have never been measured" [OBS: iterations/0001-S2/claude.md:156], but CONF-E2 had measured them. The answer's own token log-probabilities are even anti-informative (AUROC 0.437/0.378, line 1735). It also adds the pooled-AUROC versus within-pair caution. Recommendation: import the 11-27/11-28 window (CONF-E2, the selection map, GATE-J, JUDGE-MC2, DIFF-T, SUBMIT-F, **and GATE-JP/GATE-JP3, MCST, PROV-CONF**) as `fact` claims.
- **The oracle-gate formula** (1 − pass@1)·(100r − 0.5t), with recorded per-family numbers. This is the right quantity to put against the MDE.
- **Proposal 2, stage B:** a supplied general lemma, splitting H_lemma from H_apply, with a power calculation. It is the only design in either candidate that discriminates the ≥ 10⁶ part of C-0026, and it bears on G-0010's `revive_if` condition.
- **Proposal 3's feasibility gates:** at least 40 truncated attempts in strata with σ̂ > 0, a check of `max_position_embeddings`, and a `</think>` marker check.

---

## Candidate B

### Fatal flaws
- None that invalidate its conclusions. B asserts little, so it has little that could be invalidated.

### Evidence problems
- **It does not engage with the record.** No recorded number appears anywhere, even though the record holds the pass@k, oracle and within-pair figures that Proposal 1's bound and power gate need.
  - B states that "neither quantity [s_D, δ] has been established". s_D can in fact be computed from stored CIs: GATE-JP pooled gives SE ≈ 0.68, so MDE ≈ 1.9 U.
  - Like A, it misses GATE-JP, PROV-CONF and the static judge arms. JUDGE − ONE −1.70 n.s. and the τ-curve showing break-even as τ → 0 (line 1988) already answer Proposal 1's class 1 (static selection, whole pool charged) for the judge on MathConstruct. So Proposal 1 would largely re-measure known quantities.
- **No fabricated citations.** B cites no papers at all, so the closest work (DeepConf; library-learning failure, arXiv:2504.03048) goes unmentioned.

### Fixable weaknesses
- **Proposal 2 cannot discriminate where C-0026 matters.**
  - For an enumeration artifact at 10⁶ or 10⁹, "valid but h_i beyond the ladder" and "structural failure, V_i = 0" both predict zero recoveries. B concedes this ("does not prove structural reasoning is the cause").
  - At 10⁴ the hypotheses do differ, but BRIEF already shows that a correct enumeration skeleton closes the periodic statements in seconds. So the answer there is half known.
  - The stage rule says an experiment is worthless where all hypotheses predict the same outcome. The ≥ 10⁶ arm should be dropped, or replaced with something like A's lemma-supplied stage B.
- **The predictions are qualitative.** "Some unchanged artifacts switch", and δ_U is left unspecified. Rule 12 requires a derived quantitative prediction. The resource model N*(H) = (H/a)^{1/p} could provide one, for example from BRIEF's brute-force timings, but B never instantiates it.
- **The ranking is not quantified,** even though it is supposed to rank by information per GPU-hour.

### Unique value (should survive)
- **The rule that the comparator must belong to the same feasible action class,** with the hindsight bound E[u(π) − u(b)] ≤ E[B_i]. Also the prefix-stopping class, with its rule that information arriving after the stopping decision cannot enter it. That rule guards against leakage in A's gate replay.
- **Proposal 2's unchanged-artifact resource ladder:** recovery under a larger budget with the tactic unchanged. It is a cleaner test of the execution component at 10⁴ than A's A3 tactic swap. It also comes with a known-answer check: a resource-limited valid proof should recover, and a type-invalid one should never validate.
- **Proposal 3's break-even condition** P(L < T ≤ L′) > 0.005·E[Δktok], derived correctly from U. It separates censoring that matters for accuracy from censoring that matters for utility. Its plumbing check (truncate an accepted proof, restore its suffix, re-check) is also useful.

---

## Head-to-head

A is more useful for the next step. It is grounded in verified recorded numbers, and it supplies the only design that discriminates C-0026 at ≥ 10⁶ (lemma-supplied stage B). It also catches a real ledger gap: logits have already been measured. However, A's Proposal 1 must be re-based on OWN-EF-GJ before it runs, because A missed the record's one replicated gate-plus-selector win and built its "everything ties" premise on that omission. B is careful and leakage-aware, but abstract: its Proposal 1 largely re-measures known quantities, and its Proposal 2 cannot separate the hypotheses beyond 10⁴. The synthesis should combine:
- A's oracle frontier and stage B;
- B's same-class comparator, prefix rule and unchanged-artifact ladder;
- importing GATE-JP/GATE-JP3, MCST and PROV-CONF as facts, with a MathConstruct grader audit, before anyone acts on C-0025.

```verdict
preferred: A
fatal:
  A: ["Proposal 1 premise ('~15 selectors tie PHP', MathConstruct baseline = ONE, prior H1) contradicted by missed in-house GATE-JP/GATE-JP3: gated judge OWN-EF-GJ +2.33 [+1.06,+3.73] U over ONE, prospective, replicated; its difficulty/instance decomposition is GATE-JP's registered rationale (rediscovery)"]
  B: []
fabrication_suspected:
  A: []
  B: []
```

Sources:
- [arXiv:2508.15260, Deep Think with Confidence](https://arxiv.org/abs/2508.15260) (verified)
- [Rollout-efficiency survey citing "Every Rollout Counts"](https://arxiv.org/pdf/2609.25463) (supports the title only; the arXiv ID 2506.15707 is unconfirmed)
- arXiv:2506.12721: no page located by search