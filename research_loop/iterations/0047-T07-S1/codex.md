I reviewed the proof-thread ledger, previous decision, stored grading code and relevant papers. The highest-value diagnostic is a rubric-aware grading audit: the stored grader demands complete rigor, whereas the Open Proof Corpus permits some minor errors, so disagreement need not mean grader failure. [OBS:~/SJ/POSTECH/nlp/host/proof/opc_sel.py] [FACT:arXiv:2506.21621] A fresh capability screen should follow, but neither grading reliability nor target-generator proof accuracy is established yet. [OBS:knowledge/claims.jsonl]

**Scope and readiness**

These proposals address C-0102 (improving natural-language proof generation per token without answer-time checking), C-0109 (limited opportunity from two unchanged attempts), C-0110 (grading and accounting artifacts), and C-0111 (length-dependent grader errors). Their current statuses are open or hypothesized. [OBS:knowledge/claims.jsonl]

The previous decision explicitly records an unapproved synthesis and failed review; its hypotheses can organize questions but cannot supply experimental evidence. [OBS:prev/decision.yaml] This response proposes diagnostics only: no methods, measurements, claim promotions or graveyard revivals.

**1. First priority: distinguish rubric disagreement from length-dependent grading error**

**Question.** Can the stored offline grader measure the intended proof-validity endpoint, or does its disagreement with human labels reflect different grading standards? This directly addresses C-0111 and the evaluation component of C-0110. [INFER]

**Evidence motivating the experiment.** The default `JUDGE` prompt in the stored grading implementation requires complete rigor, every claim true and all cases covered. Its alternative `OPCJ` prompt explicitly tolerates some small errors. [OBS:~/SJ/POSTECH/nlp/host/proof/opc_sel.py] The verified paper *The Open Proof Corpus: A Large-Scale Study of LLM-Generated Mathematical Proofs*, arXiv:2506.21621, likewise describes a human acceptance rubric allowing minor computational mistakes and easily repaired omissions. [Paper and grading instructions](https://arxiv.org/html/2506.21621v3#A8). [FACT:arXiv:2506.21621]

Consequently, agreement with corpus labels calibrates **corpus-rubric acceptance**, not automatically strict whole-proof validity. This is a specification mismatch to investigate, not a measured explanation of past disagreements. [INFER]

**Smallest setup.** Claude performs one bounded CPU-only audit using:

- Human labels and proof texts from `~/SJ/POSTECH/nlp_data/proof/opc/sel_items.json`, with source annotations from the adjacent `opc.jsonl`.
- Stored first-reading verdicts in `~/SJ/POSTECH/nlp/results/proof/sel_{S1,S2test,S3,S4}_judge1.jsonl`.
- The parser and prompt definitions in `~/SJ/POSTECH/nlp/host/proof/opc_sel.py`.

These input paths are present; label lineage, join completeness and duplicate consistency remain to be checked by Claude. [OBS:~/SJ/POSTECH/nlp_data/proof/opc/README.md] [OBS:~/SJ/POSTECH/nlp/host/proof/opc_sel.py]

Freeze the input hashes and join keys before analysis. Use all eligible proofs, with length terciles defined within problems before consulting correctness. Preserve length ties; report problems lacking usable short–long contrasts separately. Separate source-model strata where identifiable, because within-problem comparisons alone do not remove source-model composition. [INFER]

**Measurements and model.** Let \(Y\) denote the human corpus label, \(\widehat Y\) the stored verdict, and \(\ell\) the within-problem length stratum. Estimate false accepts \(f_\ell=P(\widehat Y=1\mid Y=0,\ell)\), sensitivity \(s_\ell=P(\widehat Y=1\mid Y=1,\ell)\), and signed grading bias:

\[
B_\ell=E[\widehat Y-Y\mid\ell]
      =(1-a_\ell)f_\ell-a_\ell(1-s_\ell),
\qquad a_\ell=P(Y=1\mid\ell).
\]

A shift in length composition can therefore change measured accuracy through both false accepts and false rejects; overall agreement alone cannot identify that effect. [INFER]

Keep absent records, explicit no-verdict responses and recorded negative verdicts distinct. The legacy code records some request failures with zero tokens and retains only an output tail, so these records cannot establish complete execution costs or complete trace provenance. [OBS:~/SJ/POSTECH/nlp/host/proof/opc_sel.py]

| Competing explanation | Discriminating prediction |
|---|---|
| Length-dependent grader error | A material short–long error contrast remains after aligning the rubric and accounting for problem and source-model composition. [INFER] |
| Rubric disagreement | Human-accepted, grader-rejected proofs disproportionately involve omissions or slips allowed by the corpus rubric; aligned adjudication reduces that disagreement. [SPEC] |
| Composition rather than within-problem length dependence | The pooled contrast diminishes under within-problem and source-model standardization. [INFER] |
| Uninformative evaluation | Missing lineage, unresolved annotations or wide intervals prevent choosing among these explanations. [INFER] |

Existing human feedback may identify rubric discrepancies. Where it does not, the strict-validity endpoint remains unknown; Claude’s interpretation alone must not be treated as independent human ground truth. [INFER]

**Power and sanity checks.** Before interpreting C-0111’s provisional 10-percentage-point false-accept contrast, Claude computes the minimum detectable effect using paired problem-clustered resampling:

\[
\mathrm{MDE}\approx2.80\,s_D/\sqrt{n}.
\]

Here \(D\) is the problem-level paired contrast, or the cluster influence contribution for a weighted rate difference; \(n\) counts independent problems, not proofs. The earlier suggestion of roughly 230 invalid proofs per tercile does not establish clustered precision. [INFER] If the MDE exceeds the prespecified effect, report the audit as imprecise rather than interpreting a small estimate as equivalence.

Known-answer fixtures should recover zero error for copied gold labels, a planted length-specific error contrast, and an explicit missing-record category. A fixture that violates the corpus’s strict-validity equivalence should demonstrate that corpus acceptance cannot silently become strict validity. These are proposed checks, not completed results.

**Cost.** Estimated **0 GPU-hours**, because the initial audit uses stored verdicts. CPU time and any independent adjudication time are unmeasured. No fresh judging is included.

**What changes next.** A material aligned contrast would motivate a scoped observation relevant to C-0111 after audit. Rubric disagreement would require redefining or independently validating the measurement endpoint before fresh proof claims. A precise small contrast would weaken only the narrow stored-corpus length-bias hypothesis; it would not falsify C-0110 or establish transfer to our generator. [INFER] The next stage remains S1 for instrument repair, or proceeds to the capability diagnostic below.

**2. Second priority: fresh capability and two-attempt opportunity screen**

**Question.** Does the unchanged target generator produce sufficiently variable proof validity within problems to contradict C-0109’s small-opportunity hypothesis? This measures an opportunity, not an achievable selector or a new method. [INFER]

**Smallest setup.** Use one frozen gpt-oss-120b configuration on a proposed panel of 100 hard natural-language proof problems, with eight independent fresh sessions per problem. Select the panel reproducibly from statement metadata before viewing target-generator outcomes; exclude dry-run problems from the analysis panel. The proposed scale follows the previous screen design and is not a measured feasibility result. [OBS:prev/synthesis.md]

Each session receives only the problem and the frozen generation instructions. No judge, reference solution, other attempt or correctness feedback enters generation. Every attempt is scored offline. Eight attempts are repeated measurements of one baseline distribution, not a best-of-eight submission policy.

**Measurements and mathematical prediction.** Let \(p_i\) be validity probability for problem \(i\), \(k=8\), and \(S_i\) the number of valid attempts. Under conditionally independent, identically distributed attempts,

\[
\widehat m_i=\frac{S_i(k-S_i)}{k(k-1)},
\qquad
E[\widehat m_i\mid p_i]=p_i(1-p_i).
\]

Thus \(\widehat m=n^{-1}\sum_i\widehat m_i\) estimates the mixedness relevant to C-0109 without fitting an unreachable-problem mixture. [INFER]

For two unchanged attempts and symmetric discordant-pair selection accuracy \(r\), the accuracy contrast is

\[
\Delta\mathrm{accuracy}_{pp}=100m(2r-1),
\]

before charging additional tokens. Even the perfect-selection ceiling is an offline diagnostic, not a no-check policy. This expression does not bound training, changed generation distributions or larger attempt budgets. [INFER]

| Competing explanation | Discriminating prediction |
|---|---|
| C-0109’s restricted small-opportunity hypothesis | Human-validity mixedness is at most the provisional \(0.04\) threshold. [OBS:knowledge/claims.jsonl] |
| Material two-attempt opportunity | The estimate reaches the ledger’s provisional \(0.08\) alternative, with a clustered lower confidence bound above \(0.04\). [OBS:knowledge/claims.jsonl] |
| Apparent mixedness from grading errors | Mixedness based on grader verdicts changes materially under independent adjudication or uncertainty bounds. [INFER] |
| Completion limitations | Failures concentrate in truncation or missing submissions; mixedness still describes only the frozen cap and submission specification. [INFER] |

A noisy grader can manufacture mixedness: if its false-positive rate is \(f\) and sensitivity is \(s\), independent grading errors yield apparent success probability \(q_i=f+(s-f)p_i\), so verdict-based mixedness estimates \(q_i(1-q_i)\), not \(p_i(1-p_i)\). [INFER] Therefore a representative, blinded human audit must include grader agreements as well as disagreements. If adjudication remains partial, propagate uncertainty into bounds on mixedness rather than treating all remaining verdicts as true labels. [INFER]

**Accuracy, costs and traces.** Report the one-attempt baseline’s problem-weighted accuracy, mean charged tokens and

\[
U=100\,\mathrm{accuracy}-0.5\,\mathrm{ktok}.
\]

Record input, thinking and final-output tokens separately, with every incurred attempt and retry accounted for. Report offline grading cost separately from deployment cost while retaining it in research expenditure. Store full outputs, available token log-probabilities, finish reasons, truncation, failure kinds, session identity, configuration and job provenance. Missing fields remain missing. [INFER]

**Power and admission.** The proposed primary separation is the ledger’s \(0.04\)-versus-\(0.08\) mixedness contrast. Claude must calculate the detectable effect before the screen, using independent problem clusters and propagating grading uncertainty. A conservative variance bound is available because

\[
0\leq\widehat m_i\leq\frac{k}{4(k-1)}.
\]

The nominal sample size alone does not establish adequate power once grading uncertainty is included. [INFER] If the computed MDE exceeds the proposed separation, redesign the screen before running it.

A separate 10-row end-to-end dry run checks instrumentation and throughput; it does not establish target-population variance or grader validity. Synthetic fixtures with planted \(p_i\) values check the mixedness estimator, while forced truncation and request-failure fixtures check denominators and cost accounting.

**Cost.** The previous synthesis’s **4–8 GPU-hour** estimate is speculative. [OBS:prev/synthesis.md] Retain it only as a planning estimate, with a **16 GPU-hour maximum** for this experiment, including local GPU grading and calibration. Admission requires dry-run throughput to show that the complete design fits the cap; otherwise reduce or redesign before launch. [SPEC]

**What changes next.** Large, reliably measured mixedness would contradict the narrow low-opportunity prediction and motivate S2 gap analysis. Small mixedness would constrain only two-attempt selection from this unchanged generator. Wide intervals mean imprecise; missing valid evaluation or execution provenance means infeasible. None closes the broader proof-generation question, and pilot results do not promote claims. [INFER]

**Why the top proposal beats the others**

The grading audit uses existing artifacts and addresses a concrete specification mismatch before GPU expenditure. [INFER] The fresh screen then answers the unresolved capability question, but its central statistic is itself vulnerable to grading error. [INFER] Coupled-cap and prefix-branching experiments should wait: they cost more and cannot yet be interpreted reliably without a validated endpoint and a measured baseline. [INFER]