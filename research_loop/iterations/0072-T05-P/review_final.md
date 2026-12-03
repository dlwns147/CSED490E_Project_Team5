I reviewed the proposal, the claim ledger, and the reference solver code. Separating instrument validation from efficacy testing is appropriate, but the instrument ticket still contains conflicting replay and baseline rules that could make its tests pass or fail for the wrong reason. I recommend revising the ticket before queue admission; no scientific claim is supported or refuted by this review. [OBS:draft.md] [INFER]

**C-0113 — within-problem submission hazard declines.** The narrowed interpretation is appropriate: a negative within-problem slope describes the observed submission process but does not distinguish deterioration during an attempt from a mixture of fast and slow attempt types. Retain that restriction and leave the claim hypothesized. [OBS:knowledge/claims.jsonl]

**C-0114 — problem heterogeneity explains pooled hazard.** The proposed equivalence band supports “compatible with composition,” rather than identification of problem heterogeneity as the explanation. Report slope sign and practical negligibility separately, because both can hold simultaneously. The revised claim largely does this already. [OBS:draft.md] [INFER]

**C-0117 — baseline mixtures explain apparent frontier gain.** Including capped single attempts and allowing mixtures whose expected cost is *at most* the candidate’s cost fixes the comparator definition. However, frontier validity still depends on executable baseline definitions and a validated inference procedure; refitting the frontier inside bootstrap samples does not itself establish interval coverage. [OBS:draft.md] [INFER]

The following issues affect the proposed instrument check.

**1. Major: distinguish chunk exhaustion from attempt termination, and validate replay against the correct runner.**

The reference `solve()` terminates immediately on a response with `finish_reason == "length"`. The proposed chunked runner must instead continue after an internal 2,000-token request exhausts its allowance. The draft specifies a persistent buffer but also says finalization follows the reference’s length-first rule; it does not give an explicit transition distinguishing these events. Literal application would terminate attempts at their first exhausted chunk. [OBS:~/SJ/POSTECH/nlp/poc/tir_submit.py] [OBS:draft.md] [INFER]

Moreover, exact replay of the chunked runner and equivalence to the unmodified runner are different properties. A persistent buffer and changed request seeds already make the chunked runner a distinct process. [OBS:draft.md] [INFER]

**Counter-proposal:** define an explicit internal-chunk event that appends generated tokens and continues the same message without incrementing calls or nudges. Separately define policy-cap exhaustion, context exhaustion, and natural message completion. Preserve raw server finish reasons alongside the derived policy termination reason. Make the primary exact test compare **replay of the long-cap chunked run with directly executing the same chunked runner at each cutoff**, using request-aware deterministic mocks. Use the unmodified solver to verify inherited message and tool transitions, with intended chunking departures listed explicitly. Include a fixture that crosses an internal chunk boundary before submitting. [INFER]

**2. Major: DeepConf-6’s stopping rule contradicts its required fixtures.**

The specification checks consensus only “after each completed trace beyond warm-up,” but the fixture requires agreeing warm-up traces to stop at two. Those requirements cannot both hold. Also, disagreement alone does not guarantee that confidence-weighted consensus is below 0.95: one trace can dominate the weight. [OBS:draft.md] [INFER]

**Counter-proposal:** finish both warm-up traces, compute the frozen threshold, then check consensus immediately; repeat after each subsequent trace. Specify the vote-weight formula and eligible-answer rule. Give the disagreeing-warm-up fixture equal positive weights so it necessarily continues, and separately test unequal weights against the actual threshold. Define scores for traces shorter than the 2,048-token window and handling of missing logprobs before running the fixtures. [INFER]

I verified that confidence-based filtering is part of *Deep Think with Confidence*, arXiv:2508.15260; the six-trace implementation should remain explicitly labelled an adaptation. [Paper](https://arxiv.org/abs/2508.15260). [FACT:arXiv:2508.15260]

I also verified *Don't Overthink it. Preferring Shorter Thinking Chains for Improved LLM Reasoning*, arXiv:2505.17813, which motivates retaining the short-m@k comparator. [Paper](https://arxiv.org/abs/2505.17813). [FACT:arXiv:2505.17813]

**3. Major: estimator validation is not executable as an exact test.**

The known-answer hazard tests require recovery of planted coefficients, but finite random samples need not yield their generating coefficients exactly. Separating coverage simulations helps, yet the ticket still leaves their generating scenarios, estimator details, interval construction, numerical tolerances, and fitting-failure handling unspecified. Fixed seeds and a coverage acceptance interval do not resolve those omissions. [OBS:draft.md] [INFER]

**Counter-proposal:** keep Stage 0 focused on runner transitions, request accounting, logprob availability, and deterministic policy arithmetic. Move statistical coverage validation to the full-bank design review, before efficacy admission. If estimator tests remain in Stage 0, freeze explicit synthetic datasets with independently known fitted solutions for deterministic tests, and separately freeze the stochastic generators and interval procedures. Include tied or nearly tied frontier arms, sparse late risk sets, and competing terminations. Report numerical fitting failures separately from interval noncoverage. [INFER]

**4. Minor: unresolved accounting needs a conditional outcome.**

The accounting criterion can pass when lost-response requests are merely listed as unresolved, although the narrative describes passing as demonstrating that every request is charged. Recording an unknown cost prevents silent omission but does not establish its value. [OBS:draft.md] [INFER]

**Counter-proposal:** distinguish “complete accounting” from “all requests inventoried, some usage bounded.” For unresolved requests, retain explicit lower and upper token bounds and propagate them into cost projections and descriptive utility, \(U=100\,acc-0.5\,ktok\). Do not label accounting complete until the usage is recovered; permit readiness for subsequent design review only with the uncertainty carried forward. [INFER]

The cheapest next step is revision of the transition table and deterministic fixtures, followed by the already proposed bounded fresh dry run. The full bank should remain outside the queue until that instrument evidence is reviewed. [INFER]

```verdict
pass: false
issues:
  - issue: "The chunked runner lacks an explicit distinction between internal request-length exhaustion and terminal attempt exhaustion, and the primary replay oracle conflates the chunked runner with the unmodified solver."
    counter_proposal: "Define separate internal-chunk, policy-cap, context-limit, and natural-completion transitions. Test long-cap chunked replay against direct execution of the same chunked runner at each cutoff using request-aware deterministic mocks. Use the unmodified solver only to validate inherited transitions and document intended departures."
    severity: major
  - issue: "DeepConf-6 checks consensus only beyond warm-up while requiring agreeing warm-ups to stop at two traces; disagreement alone also does not determine confidence-weighted consensus."
    counter_proposal: "Check consensus immediately after both warm-up traces finish and after every subsequent trace. Freeze eligibility, vote weights, short-trace scores, and missing-logprob handling. Use equal weights in the disagreeing-warm-up continuation fixture and separately test unequal weights."
    severity: major
  - issue: "The estimator gate mixes exact recovery of generating parameters with stochastic estimation and leaves the simulation scenarios and inference procedures unspecified."
    counter_proposal: "Defer statistical coverage validation to the full-bank design review while retaining deterministic instrument and policy tests in Stage 0. Alternatively, freeze exact fitted-solution fixtures, stochastic generators, interval procedures, tolerances, and fitting-failure rules before executing the estimator gate."
    severity: major
  - issue: "The accounting criterion permits unresolved usage while the narrative describes passing as complete charging."
    counter_proposal: "Report complete accounting separately from inventoried but unresolved usage. Bound every unresolved request and propagate those bounds into cost projections and descriptive utility."
    severity: minor
endorse: []
```