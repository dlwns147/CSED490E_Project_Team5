## Summary

The candidate proposes two diagnostics for C-0102, the Part P problem of efficient natural-language proof generation without answer-time checking. The first is a zero-GPU audit of the offline grader's false-accept rate by proof length on human-labelled Open Proof Corpus (OPC) proofs. The second is a fresh screen of 8 attempts on about 100 proof problems with gpt-oss-120b, estimating two-attempt opportunity q = E[p_i(1−p_i)], where p_i is the probability that one attempt at problem i is valid.

I found **no fatal flaw** and no fabricated citation. The candidate cites no papers, and I spot-checked its code and ledger references against the files.

The proposals are technically careful, but they have weaknesses. Neither proposal states a number for its minimum detectable effect (MDE). The ranking goes against the 12-03 directive to prefer fresh logged generation over stored-row diagnostics. It never says who grades our own proofs. The fresh screen ignores the ledger's own evidence about how mixed OPC problems already are.

## What I checked

- `JUDGE` (strict) and `OPCJ` (≥5 of 7 points) both exist in `host/proof/opc_sel.py`, with the quoted wording. [OBS:host/proof/opc_sel.py:10-30]
- The stored files `sel_S1`, `sel_S2test`, `sel_S3` and `sel_S4_judge1.jsonl` exist under `results/proof/`. The reader also merges `_rev` worker files, as the candidate says. [OBS:host/proof/opc_sel.py:74-75]
- The ledger's provisional thresholds are quoted correctly:
  - C-0111: 10 points differ, or under 5 points with the interval inside ±8.
  - C-0109: q ≤ 0.04 versus q ≥ 0.08 with a clustered lower bound above 0.04. [OBS:knowledge/claims.jsonl]
- The "4–8 GPU-hours" figure is a guess in `prev/synthesis.md`, and the candidate labels it speculative. [OBS:prev/synthesis.md]
- The estimator q̂_i = S_i(k−S_i)/(k(k−1)) is unbiased for p_i(1−p_i) under independent attempts, because E[S(k−S)] = k(k−1)p(1−p). The gain formula 100·q·(2r−1) is also correct: a discordant pair occurs with probability 2p(1−p), and picking the valid member with accuracy r beats the first attempt's 1/2 by (r−½). [INFER]

## Fixable weaknesses

1. **No MDE is stated for either experiment (rule 11).**
   - The candidate says it "cannot certify" power from a 10-row dry run, then leaves the number open.
   - A distribution-free bound exists. For k = 8, q̂_i lies in [0, 16/56 ≈ 0.29], so s_D ≤ ≈0.14 and MDE ≤ 2.8·0.14/√100 ≈ 0.04 at n = 100. This is a loose worst case, but it shows q = 0.04 versus 0.08 is borderline-detectable. [INFER]
   - For the grader audit, the ledger already estimates about 230 invalid proofs per tercile and a half-width of 6–7 points. The candidate dismisses this as not clustered, but it never reports what clustering does to it.
   - The cluster-level MDE needs a problem to contain invalid proofs in both the long and short strata. That shrinks the effective n well below the proof count.
2. **Within-problem length terciles are undefined for small pools.** C-0111's own definition says "within-problem" length strata. S3 only requires at least 2 labelled proofs per problem, and a tercile split needs at least 3. The candidate must say how problems with 2 proofs are handled (for example, a median split) and how many problems drop out.
3. **The "rubric confound" is somewhat overstated.**
   - `OPCJ` is used only with the OPC-R1-8B judge, whose output files carry an `_opc8` suffix. The `judge1.jsonl` files the manifest joins use only the strict `JUDGE` prompt. [OBS:host/proof/opc_sel.py:97]
   - So the live question is whether the human labels match `JUDGE`'s "complete and rigorous" standard, not a clash between two prompts inside the manifest.
   - The code comment also says `OPCJ` is a paraphrase of the OPC paper's judge rules, not the verbatim template. The candidate does not say this.
   - Which rubric the OPC human labels follow remains unverified here. The candidate correctly leaves it open, but it could be settled by reading the OPC paper (arXiv:2506.21621, cited in C-0110) before the audit.
4. **Who grades our own fresh proofs is unspecified.**
   - Proposal 2 relies on a "probability-sampled expert-adjudication subset", but never says who the experts are.
   - Rule 9 bars Codex from labelling. The ledger itself notes that Claude-alone adjudication is not independent ground truth (C-0110's falsified_by field), and earlier Claude labelling found about 20 of 40 defects (E-0005, E-0006).
   - The resource line "unmeasured cost of expert review" hides this. Either name the labeller or say the label quality is the limiting factor.
5. **"Hard proof problems" and "without inspecting success" conflict.** The candidate does not say which human-graded set to draw from (OPC, ProofBench or IMO-GradingBench). It also does not say how difficulty is defined without looking at outcomes.
6. **The ledger's own evidence about mixedness is ignored.**
   - C-0109 cites "28 of 60 OPC S1 problems mixed for o4-mini" as evidence. [OBS:knowledge/claims.jsonl, C-0109 evidence]
   - That is about 47% mixed, against the claim's predicted "fewer than about 20%".
   - I do not know the number of attempts behind it. Still, the screen may be nearly predictable on OPC-like problems, so the choice of population decides how much it can teach us.
7. **The screen leaves information unused.**
   - It records token counts and finish reasons for all 800 attempts, but gives no predictions for C-0104 (generation cap censors valid proofs), C-0107 (long thinking wastes tokens) or C-0108 (difficulty composition explains the length–validity link).
   - These are exactly the generation-side stopping and restarting hypotheses behind the Part P headline. They cost almost nothing extra to analyse on the same data.
   - Adding a within-problem length-versus-validity prediction table would raise the information gain without more compute.
8. **The ranking is arguable.**
   - The stored-row grader audit is ranked first. It only tests other models' proofs, and the candidate admits the result "cannot certify grading on fresh gpt-oss-120b proofs".
   - It produces no new observation on our generators, which is the S1 goal. It is cheap and might be a precondition, but "Why the top proposal beats the others" never compares expected information per GPU-hour. There are only two proposals and no cost comparison.
9. **Model size is only partly handled.** The 12-03 directive asks for cost-normalised comparison across smaller models (gpt-oss-20b, Qwen3-1.7B or 4B). The candidate mentions active-parameter-weighted tokens but screens only gpt-oss-120b.

## Evidence-tag and clarity problems

- The opening paragraph attaches both `[OBS:…opc_sel.py]` and `[INFER]` to one sentence mixing a code observation with a recommendation. Split them.
- The text uses "the ledger" and the table's explanation labels as if the reader had them. The terms "false-accept" and "false-reject" are not defined where first used, and the MDE formula's s_D (the standard deviation of the paired per-problem difference) is not defined.
- Terms such as "S1, S2test, S3, S4 panels" and "reverse-worker files" are not explained. Say that the panels are sets of OPC problems with cross-model proof pools and human labels.
- Several predictions are tagged `[SPEC]` with the words "no magnitude is presently justified". These cannot contradict a prediction as written (rule 12). The rubric-mismatch row has no quantitative prediction at all.
- The wording "retain that only as a speculative planning envelope, with a maximum of 16 GPU-hours" conflates the candidate's own cap with the charter's 16 GPU-hour per-experiment cap.

## Unique value worth keeping

- The direct unbiased estimator of q, which avoids beta-binomial shape fitting and any claim about an atom of unsolvable problems.
- The warning that a 10-row dry run cannot certify between-problem variance, and the option of a separate calibration study.
- Sampling the adjudication subset over agreements as well as disagreements, so grading bias is estimable.
- The synthetic known-answer tests: planted length-dependent error, duplicated session lineages that must fail the independence check, and conflicting duplicate identifiers that must be rejected.
- Keeping infeasible, falsified and imprecise outcomes apart, and refusing to promote claims from a design document.

```verdict
fatal: []
fabrication_suspected: []
unique_value:
  - "Unbiased estimator q_hat = S(k-S)/(k(k-1)) for E[p(1-p)] from 8 attempts, replacing beta-binomial shape fitting"
  - "Probability-sampled adjudication covering grader agreements as well as disagreements, so population grading bias is estimable"
  - "Known-answer tests: planted length-dependent grader error, duplicated session lineages failing independence, conflicting duplicate verdict identifiers rejected"
  - "Check that human-label rubric matches the strict JUDGE prompt before calling disagreement grader error"
  - "Keeps infeasible, falsified and imprecise outcomes apart and refuses to promote claims from a design document"
```