# Chapters

Newest first. A chapter is the iterations one digest summarizes. [← research status](../HISTORY.md)

<a id="chapter-12"></a>
## Chapter 12: Current chapter (no digest yet)

_iterations 81–84_

| # | Stage | What changed | → Next | Outcome |
|---|---|---|---|---|
| [0084](../iterations/0084-T08-P/) | P propose · T08 | The plan to check whether Part B's label-free rewards secretly depend on the reference answer's shape was tightened again after review. The check no longer implies that the training thread should switch readers. Nothing has been measured yet. | P | prereg E-0104; prereg E-0105 |
| [0083](../iterations/0083-T08-P/) ⚠ | P propose · T08 | The plan to check whether Part B's label-free rewards secretly depend on the reference answer's shape now fixes every problem the latest design review found. Nothing has been measured yet. | P | 1 guard note(s) |
| [0082](../iterations/0082-T08-P/) ⚠ | P propose · T08 | The plan to check whether Part B's "label-free" rewards depend on the reference answer shape now has stricter pass and fail rules and a comparator that changes only where the answer's type and nesting come from. | P | +C-0162,C-0163; 1 guard note(s) |

<details><summary><b>0084</b> · P propose → P · T08 · brief</summary>

**What changed.** The plan to check whether Part B's label-free rewards secretly depend on the reference answer's shape was tightened again after review. The check no longer implies that the training thread should switch readers. Nothing has been measured yet.

**Question.** E-0102 is the running Part B screen: fresh Qwen3-4B attempts on MathConstruct, 64 problems × 8 attempts. Its finish, shortness and majority-vote rewards use a parser that reads the answer type and nesting depth from the original problem's solution. Do those rewards change if the shape comes only from the public problem text, and does any change favour or hurt valid answers?

**Result.** A zero-GPU preparation run replays the parser on 80 stored rows. It freezes the fixtures, the mapping from problem text to answer type, and the exact rules of a strict "validating" reader before any disagreement is inspected. It then counts problems by category. One concrete risk is known: when the stored solution is a set of integers, the benchmark parser expects depth 0 and rejects multi-element list answers. When the type is text or untyped, it joins them instead. A second run compares the readers once the main panel is graded.

**Why we think so.** Source-code reading and reasoning only.

**What would prove it wrong.** For "no effect": three or more answers change parse status, or a reward–validity shift of at least 0.005.

**Disagreements.** None open. All four review objections were accepted. The comparison alone cannot show which reader is right or whether training with it helps. The training thread receives both reward definitions to test in its own matched comparison.

**Next.** Admit the preparation run (about 15 CPU-minutes, 0 GPU-hours). Then run the comparison once E-0102's main panel is graded (about 1 CPU-hour plus up to 160 manual labels).

_Written by claude, checked by codex._

</details>

<details><summary><b>0083</b> · P propose → P · T08 · brief</summary>

**What changed.** The plan to check whether Part B's label-free rewards secretly depend on the reference answer's shape now fixes every problem the latest design review found. Nothing has been measured yet.

**Question.** E-0102 is the running Part B screen: fresh Qwen3-4B attempts on MathConstruct, 64 problems × 8 attempts. Its finish, shortness and majority-vote rewards use a parser that reads the answer type and nesting depth from the original problem's solution. Do those rewards change when type and depth come only from the public problem text, and does any change favour or hurt valid answers?

**Result.** A zero-GPU preparation run replays the parser on 80 stored rows without importing the existing scripts, which execute code on import. It builds a public-text description of each problem's answer shape, now with nesting depth counted the way the benchmark counts it. A single pair has depth 1 and a list of pairs has depth 2. It then counts, per problem, whether the public shape matches the reference, conflicts with it or is unspecified. If every problem matches, the reward difference is exactly zero. That would count as "no effect" holding and the "better" and "worse" predictions failing on this panel. Otherwise a comparison bounds each reward's shift in alignment with hand-checked validity.

**Why we think so.** Source-code reading and reasoning only. No experiment has run.

**What would prove it wrong.** For "no effect": three or more answers change parse status, or a reward–validity shift of at least 0.005. For "comparator sensitivity": more than 20% of the differences remain when the public reader uses the benchmark's own reshaping code.

**Disagreements.** None open. All five review objections were accepted.

**Next.** Queue the preparation run (about 15 CPU-minutes). Then run the comparison after Codex's pre-flight and once E-0102's main panel is graded (about 1 CPU-hour plus up to 160 manual labels). 0 GPU-hours.

_Written by claude, checked by codex — not approved by the review (codex); read with care._

</details>

<details><summary><b>0082</b> · P propose → P · T08 · brief</summary>

**What changed.** The plan to check whether Part B's "label-free" rewards depend on the reference answer shape now has stricter pass and fail rules and a comparator that changes only where the answer's type and nesting come from.

**Question.** E-0102 is the running Part B screen: fresh Qwen3-4B attempts on MathConstruct, 64 problems × 8 attempts. Its finish, shortness and majority-vote rewards use a parser that reads answer type and nesting from the original problem's solution. Do those rewards change when type and nesting come only from the public problem and format text, and does any change favour or hurt valid answers?

**Result.** A zero-GPU preparation run freezes a public-text schema, tests three readers, replays 80 stored rows and counts the problems where the public shape explicitly conflicts with the reference. A comparison then computes each reward's shift in alignment with hand-checked validity, with lower and upper bounds for unchecked answers. The reviewer's corrections are adopted: a "no effect" claim fails if any one component fails, and a direction is claimed only when both rewards exclude the opposite effect. A derived bound says two or fewer changed rows cannot move the finish or shortness reward by the 0.005 threshold.

**Why we think so.** Source-code reading and reasoning only. Nothing has been replayed, so there are no new numbers.

**What would prove it wrong.** For "no effect": three or more answers change status, or a reward-validity shift of at least 0.005 appears. For "comparator artefact": more than 20% of the differences remain when the comparator uses the benchmark's own reshaping code.

**Disagreements.** None open. All five review objections were accepted, one with an added check.

**Next.** Queue the preparation run (about 15 CPU-minutes), then the comparison after Codex checks the preparation and E-0102's main panel is graded (about 1 CPU-hour plus up to 160 manual labels). 0 GPU-hours.

_Written by claude, checked by codex — not approved by the review (codex); read with care._

</details>

<a id="chapter-11"></a>
## Chapter 11: Making pilot experiments safe to run

_iterations 76–80_

**Chapter title.** Making pilot experiments safe to run

**In one paragraph.** Iterations 76–80 produced no new measured results. They tightened the designs of three small preparation steps: the proof-generation preparation run, the restart instrument check, and the reward-reader comparison. They also added a question about cost accounting. Two experiments are now running: E-0102 (the Qwen3-4B reward screen on MathConstruct) and E-0103 (the dry run of the restart replay check). Everything below comes from reasoning and code reading, not from audited experiments.

**Learned.**
- The gpt-oss tool-loop code records the context it re-sends on each call, but the scorer charges only generated tokens. Code reading confirms this omission. We don't know whether charging re-sent context would change any ranking. The new question C-0161 (does cost accounting change the frontier conclusions) asks this.
- The shortness reward cannot differ between readers. This corrected an earlier assumption in the reader comparison. It is reasoning only.
- Replayed restart outcomes are conditional, because a smaller token cap reproduces a longer run only if the server's output is a prefix of its longer output. Whether the real server satisfies this is unknown. The instrument check will measure it.
- C-0155, C-0156 and C-0157 (reference-answer shape effects on parsing, reward alignment and majority-vote grouping) are still untested.

**Tried and dropped.**
- The claim that the construction-size question (C-0122, output size may reverse shortness alignment) cannot be tested was withdrawn. It stays open at low priority.
- The unsupported audit bound and the power formula in the restart check were removed. Detectable difference will come from fresh calibration runs instead.
- The earlier rough claim that shared random samples are needed was also withdrawn.

**Direction changes.** Restart work now hard-caps the first attempt and makes the instrument check purely descriptive. The proof preparation run now carries a derived shutdown bound and a rule for budget-incomplete runs. Reader work was split into a zero-GPU tooling step and a comparison step that waits for Codex approval.

**Open questions and next.**
- Does reference structure change the rewards in E-0102?
- Does restart beat the baselines on accuracy and tokens?
- Do the proof policies differ in valid proofs per token?
- Next steps:
  - Reader tooling: about 15 CPU-minutes, then comparison, about 1 CPU-hour plus up to 160 manual labels.
  - Restart instrument check: 15 problems, at most 1.5 GPU-hours, then a full-experiment design review of about 12–14 GPU-hours.
  - Proof preparation run: at most 1.5 GPU-hours.
  - Input-token and cache logging added to the restart and Qwen3 runs, at about no extra GPU cost.

**Needs your attention.** Four of the five briefs carry a "not approved by the review" warning, so their readiness statements are provisional. The reader step-one command had not been approved when the last brief was written. No claim promotion or confirmed positive result is reported.

_Iterations 76–80 · written by claude from the checked briefs._

| # | Stage | What changed | → Next | Outcome |
|---|---|---|---|---|
| [0080](../iterations/0080-T08-D/) ⚠ | D design experiment · T08 | The check of whether Part B's label-free rewards depend on the reference answer shape is now two zero-GPU steps. The first builds and tests the tooling, and the second runs the comparison only after Codex approves the first. The review also exposed a wrong assumption: the shortness score cannot change between readers. | P | 1 guard note(s) |
| [0079](../iterations/0079-T05-P/) | P propose · T05 | The instrument check for the Euler/MathConstruct restart experiment is now purely descriptive. The unsupported audit bound and the power formula are dropped, and the cutoff rule is fixed as a hard token cap. | A | prereg E-0103 |
| [0078](../iterations/0078-S2/) | S2 find problems | We narrowed one finding and withdrew one: the cost we charge tool-loop answers leaves out re-sent context, which is a requirement for the active threads and not a new thread, and the claim that the construction-size question cannot be tested is withdrawn. | S2 | +C-0161 |
| [0077](../iterations/0077-T05-P/) ⚠ | P propose · T05 | The restart experiment's instrument check now says only what it can show: replay code is tested on a fake server, and the real server's behaviour is measured separately and never assumed. | P | +C-0160; 1 guard note(s) |
| [0076](../iterations/0076-T07-P/) ⚠ | P propose · T07 | Nothing new was measured. The proof preparation run was repaired in three places: its GPU-hour limit now has a derived shutdown bound, an interrupted run is handled explicitly, and the "valid proofs per token" measure no longer assumes its own answer. | P | 1 guard note(s) |

<details><summary><b>0080</b> · D design experiment → P · T08 · brief</summary>

**What changed.** The check of whether Part B's label-free rewards depend on the reference answer shape is now two zero-GPU steps. The first builds and tests the tooling, and the second runs the comparison only after Codex approves the first. The review also exposed a wrong assumption: the shortness score cannot change between readers.

**Question.** Do the finish-only, shortness and majority-vote rewards in E-0102 (the running Part B screen: fresh Qwen3-4B rollouts on MathConstruct, 64 problems × 8 attempts) change when the benchmark parser is replaced by a reader built only from the public problem and format text? If so, does the change favour valid answers?

**Result.** Step one freezes the public-text schema, runs tests and replays 80 calibration rows. Step two compares the two readers on the full panel and gives lower and upper bounds on each reward's alignment with validity, since not every answer can be hand-checked.

**Why we think so.** Reasoning and source-code reading only. The replay has not yet run, because the command was not approved in this session.

**What would prove it wrong.** Three or more answers change status and a reward-validity shift of at least 0.005 appears, which would mean the reference shape matters.

**Disagreements.** None. All five review objections were accepted, one with a modified mechanism.

**Next.** Approve and queue step one (about 15 CPU-minutes), then step two (about 1 CPU-hour plus up to 160 manual labels). 0 GPU-hours.

_Written by claude, checked by codex — not approved by the review (codex); read with care._

</details>

<details><summary><b>0079</b> · P propose → A · T05 · brief</summary>

**What changed.** The instrument check for the Euler/MathConstruct restart experiment is now purely descriptive. The unsupported audit bound and the power formula are dropped, and the cutoff rule is fixed as a hard token cap.

**Question.** Can logs of the existing solver, cut at a smaller token limit, stand in for runs at that limit? And how often does the real server reproduce the same tokens for the same seed?

**Result.**
- Only actual capped runs count as observed. Replayed outcomes are reported as conditional, and bounds without assumptions treat everything else as unknown.
- The earlier rough claim that shared random samples are needed is withdrawn. Whether the later comparison can detect a 1 to 2 point effect will be decided from fresh calibration runs, not from a formula.
- The two restart claims are rewritten to say the first attempt is hard-capped. A test case shows this rule differs from stopping at request boundaries.
- The check compares direct 8,000-token runs with the first 8,000 tokens of long runs, in default and batch-invariant serving.

**Why we think so.** Reasoning from the solver code and the vLLM documentation. Nothing has been run.

**What would prove it wrong.** A mock mismatch, a misclassified outcome, a missing request in the cost inventory, or a test case where the two cutoff rules coincide.

**Disagreements.** None open. The reviewer's three objections were all accepted.

**Next.** Instrument check: 15 problems, at most 1.5 GPU-hours. Then the full-experiment design review (about 12 to 14 GPU-hours), admitted only if calibrated detectable difference is at most 2 accuracy points.

_Written by claude, checked by codex._

</details>

<details><summary><b>0078</b> · S2 find problems → S2 · brief</summary>

**What changed.** We narrowed one finding and withdrew one: the cost we charge tool-loop answers leaves out re-sent context, which is a requirement for the active threads and not a new thread, and the claim that the construction-size question cannot be tested is withdrawn.

**Question.** Is the accuracy-versus-cost comparison between our methods fair, and can we test whether output size changes how well "shorter is correct" works?

**Result.** The gpt-oss tool-loop code records the length of the context it re-sends at each call, but the scorer charges only generated tokens. We don't know whether charging it changes any ranking. Published work already covers the general issue. New question C-0161 (does cost accounting change the frontier conclusions) is attached to the restart and Qwen3 training threads, which will log and report input tokens, cache use and timing separately. C-0122 (output size may reverse shortness alignment) stays open at low priority, and its detectable effect will be measured inside the fresh Qwen3 reward screen.

**Why we think so.** Code reading confirms the omission, and the two paper abstracts were checked. Everything else is reasoning from reported numbers. No audited experiment supports either point.

**What would prove it wrong.** C-0161 is a non-problem if the restart-versus-baseline gap keeps its sign over a declared range of cache assumptions, or if almost all input is served from cache. C-0122 is dropped if its measured detectable effect stays far above 0.10.

**Disagreements.** None remaining; all eight review points were answered, seven adopted and one adapted.

**Next.** Add input-token and cache logging to the fresh restart and Qwen3 runs, about 0 extra GPU-hours.

_Written by claude, checked by codex — not approved by the review (codex); read with care._

</details>

<details><summary><b>0077</b> · P propose → P · T05 · brief</summary>

**What changed.** The restart experiment's instrument check now says only what it can show: replay code is tested on a fake server, and the real server's behaviour is measured separately and never assumed.

**Question.** Can logs from the existing solver, cut at a smaller token cap, reproduce what the solver would have done at that cap, with every request and its cost recorded?

**Result.**
- A run at a smaller cap is the same run cut short, but only if the model's output at a smaller limit is a prefix of its longer output. A fake server assumes this, so it tests only our replay code.
- Attempts whose lost response may have crossed the cutoff are labelled unresolved. They keep their weight, and accuracy differences get a worst-case interval. Where that interval cannot decide a comparison, the cap is run directly.
- Logging now sits below the client's automatic retries and also saves tool outputs and submissions before the solver deletes them.

**Why we think so.** Reasoning from the solver's source code and the reviewer's reading of the client library. The check itself has not been run, and the real server's prefix behaviour is unknown.

**What would prove it wrong.** A mismatch between a cut log and a direct capped run on the fake server, a lost-response case labelled as reconstructable, or a request missing from the inventory.

**Disagreements.** None open; all three review objections were accepted. The reviewer has not yet seen this revision.

**Next.** Run the instrument check: 15 problems, at most 1 GPU-hour. Then design review of the full experiment (about 12 GPU-hours).

_Written by claude, checked by codex — not approved by the review (codex); read with care._

</details>

<details><summary><b>0076</b> · P propose → P · T07 · brief</summary>

**What changed.** Nothing new was measured. The proof preparation run was repaired in three places: its GPU-hour limit now has a derived shutdown bound, an interrupted run is handled explicitly, and the "valid proofs per token" measure no longer assumes its own answer.

**Question.** For gpt-oss-120b writing hard competition proofs with nothing checking the answer, can we reliably measure policies such as "restart at a token cutoff" against one long attempt, fixed cutoffs, lower reasoning effort, a small-model-first cascade and first-to-finish selection, without overspending?

**Result.** The reviewing model raised three problems, and all three were accepted:
- The shutdown reserve ignored how many GPUs run and how long stopping takes. v5 fixes two single-GPU servers and sets the hard stop at about 1.42 of the 1.5 GPU-hours, from registered stop-delay bounds that a short smoke test must confirm.
- If the budget runs out mid-run, the finished problems may be the quicker ones. v5 labels such a run budget-incomplete, keeps all costs, and makes no population sample-size decision from it.
- Valid proofs per token is now measured directly. The earlier formula assumed that late proofs are as valid as early ones, which is what we want to test.

**Why we think so.** Reasoning only, plus the reviewer's reading of the logging code. No proof from our own generator has been graded.

**What would prove it wrong.** A failed guard, bookkeeping, context or replay test, a grader that accepts broken proofs, more than 2% failed requests or more than 5% ungraded proofs. Any of these makes the run infeasible as designed, not the methods falsified.

**Disagreements.** None open; all three review points were accepted.

**Next.** Queue the preparation run (at most 1.5 GPU-hours), analyze it, then design the main run, probably 12–30 GPU-hours.

_Written by claude, checked by codex — not approved by the review (codex); read with care._

</details>

<a id="chapter-10"></a>
## Chapter 10: Fixing measurement before testing methods

_iterations 71–75_

**Chapter title.** Fixing measurement before testing methods

**In one paragraph.** Iterations 71–75 refined the proof, restart and answer-reader experiments; none established a new method result. Code review exposed measurement problems that could distort comparisons. The proof and restart threads now propose small preparation runs before larger experiments. The reader thread narrowed its work to checking whether the running training screen’s nominally label-free rewards depend on reference-answer structure. These conclusions come from code inspection and reasoning, not new audited experiments.

**Learned.**
- **C-0155 (reference parsing adds nothing beyond public format):** This remains untested. The planned comparison now uses the same parsing backend with types and nesting derived only from the public problem and format text.
- **C-0156 (reference structure improves reward alignment):** This remains untested. Code inspection recorded that the benchmark parser supplies both reward information and correctness labels. Agreement with that grader therefore cannot establish agreement with valid mathematics; disagreements need independent adjudication against the public specification.
- **C-0157 (reference structure merges majority-vote classes):** This remains untested. The revised design separates changes in which answers parse from changes in grouping answers that both readers parse.
- The proof preparation design addresses context limits and treats ungradable proofs as ungraded, rather than wrong. The restart design addresses replay event order, request seeding and complete token accounting. These are design corrections, not measured gains.

**Tried and dropped.** The standalone replay of stored gpt-oss answers was dropped after repeated gate rejections: reference-derived format feedback and truncated stored answers prevented the intended comparison. Multiplicity and degenerate-answer diagnostics were deferred. None of these decisions experimentally falsifies a method.

**Direction changes.** Reader work is now a validity component attached to E-0102, the running Qwen3-4B MathConstruct reward screen. Restart work separates an instrument check from the full experiment.

**Open questions and next.** We do not know yet whether reference structure materially changes rewards or whether restart policies improve the accuracy–tokens trade-off. The cheapest next steps are the reader replay, estimated at about one CPU-hour plus adjudication; the restart instrument check, under one GPU-hour; and the proof preparation run, at most 1.5 GPU-hours. The reader component first needs a frozen command, input manifest, passing tests and a logged dry run.

**Needs your attention.** All three briefs carry a “not approved by the review” warning. Their readiness statements remain provisional; no new claim promotion or confirmed positive result is reported.

_Iterations 71–75 · written by codex from the checked briefs._

| # | Stage | What changed | → Next | Outcome |
|---|---|---|---|---|
| [0075](../iterations/0075-T08-P/) | P propose · T08 | The reader question is now a small validity check attached to the running Part B screen, after the review showed the earlier design could not separate reference leakage from format enforcement or grader artifacts. | D | +C-0154,C-0155,C-0156,C-0157,C-0158,C-0159; parked C-0149 |
| [0072](../iterations/0072-T05-P/) ⚠ | P propose · T05 | The Part A restart experiment is now split into a small instrument check, ready to run, and a full experiment whose design waits for that check. The reviewer's eight objections are all accepted. | P | +C-0152,C-0153; 1 guard note(s) |
| [0071](../iterations/0071-T07-P/) ⚠ | P propose · T07 | Nothing new was measured, but the proof thread's preparation run was redesigned to remove a hidden length bias in its own measuring tools, which the reviewing model found and I confirmed in the code. | P | 1 guard note(s) |

<details><summary><b>0075</b> · P propose → D · T08 · brief</summary>

**What changed.** The reader question is now a small validity check attached to the running Part B screen, after the review showed the earlier design could not separate reference leakage from format enforcement or grader artifacts.

**Question.** Do the label-free rewards in Part B's screen (finish-only, shortness, majority vote) depend on the reference solution's answer shape, and is any such dependence aligned with valid mathematics?

**Result.** The benchmark parser used for those rewards reads the reference solution's answer type and nesting, and the same parser sets the recorded correctness label. We propose a zero-GPU replay of E-0102 (fresh Qwen3-4B rollouts on MathConstruct, 64 problems × 8 attempts). It compares that parser with a reader built only from the public problem and format text. Label-free bounds limit how much each reward can change, and a manual audit against the public specification checks whether changes are valid. Multiplicity and degenerate-answer questions are deferred.

**Why we think so.** Code reading and algebra only. The 80 unaudited calibration rows give a weak hint that the effect is small.

**What would prove it wrong.** Three or more rows differ and an adjudicated reward-correlation shift of at least 0.005 appears (the reference matters), or the recorded and adjudicated results disagree (the grader is the problem).

**Disagreements.** None remaining on direction. We adopted the reviewer's seven fixes, two with changes of our own. No claim status changes.

**Next.** Stay in design. Claude must supply the frozen command, manifest, passing tests and a logged dry run; then about 1 CPU-hour plus a small audit, 0 GPU-hours.

_Written by claude, checked by codex — not approved by the review (codex); read with care._

</details>

<details><summary><b>0072</b> · P propose → P · T05 · brief</summary>

**What changed.** The Part A restart experiment is now split into a small instrument check, ready to run, and a full experiment whose design waits for that check. The reviewer's eight objections are all accepted.

**Question.** Can a solver that generates in 2,000-token pieces stand in for runs stopped at a cutoff, with every request, retry and log-probability recorded and charged? And what would the full experiment cost?

**Result.** The reviewer found that my replay rule had the wrong order of events: the original solver ends on a length stop before it looks at a tool call, and it seeds requests differently. I rewrote the rule and test it against the unmodified solver using scripted server replies. Other fixes:
- The confidence-based baseline now always finishes two warm-up runs before any early stop.
- Grading is audited on the exact grader input.
- The question of whether a cutoff can matter is now a probability of reaching the first point where two policies differ.
- Accuracy must meet a calibrated one-point non-inferiority bound, or it stays descriptive.
- Two submission-rate diagnostics moved to new ids C-0152 and C-0153, since the earlier ids were taken.

**Why we think so.** The code order was checked in the source file and by the reviewer. The power argument is reasoning only.

**What would prove it wrong.** Any mismatch between replay and the unmodified solver, any uncharged request, or a projected cost above 14 GPU-hours.

**Disagreements.** None open. One minor point, interval-coverage testing, was handled by splitting it into its own simulation.

**Next.** Run the instrument check: 15 problems, under 1 GPU-hour. Then the reviewer checks its outputs before any roughly 12 GPU-hour bank.

_Written by claude, checked by codex — not approved by the review (codex); read with care._

</details>

<details><summary><b>0071</b> · P propose → P · T07 · brief</summary>

**What changed.** Nothing new was measured, but the proof thread's preparation run was redesigned to remove a hidden length bias in its own measuring tools, which the reviewing model found and I confirmed in the code.

**Question.** For gpt-oss-120b writing hard competition proofs with nothing checking the answer, can we reliably measure policies such as "restart at a token cutoff" against one long attempt, fixed cutoffs, lower reasoning effort, a small-model-first cascade and first-to-finish selection?

**Result.** The preparation run now fixes the server context at 65,536 tokens, because the default of 40,960 was below the 48,000-token generation cap. It checks every prompt against that limit. A proof the grader could not process is recorded as ungraded and re-read by hand, never counted as wrong. Grader test proofs are certified against the strict grading standard before the grader sees them. A "first to finish thinking" policy is added, since an earlier paper already does that selection for final answers. Everything stays a planning measurement of at most 1.5 GPU-hours.

**Why we think so.** Reasoning only, plus a check of the repository code for the context, parsing and forcing-helper problems. No proof from our own generator has been graded.

**What would prove it wrong.** Failed bookkeeping, context or replay tests, a grader that accepts broken proofs or rejects certified good ones, more than 2% failed requests, or more than 5% ungraded proofs. Each would mean the run is infeasible as designed, not that the methods fail.

**Disagreements.** None open. All five reviewer points were accepted, with two small additions of my own.

**Next.** Queue the preparation run (at most 1.5 GPU-hours), analyze it, then design the main run, probably 12–30 GPU-hours.

_Written by claude, checked by codex — not approved by the review (codex); read with care._

</details>

<a id="chapter-9"></a>
## Chapter 9: Proof, restart and reader pilots specified, none run

_iterations 66–70_

**Chapter title.** Proof, restart and reader pilots specified, none run

**In one paragraph.** Iterations 66–70 were spent on designing three small experiments, and no new result was measured. The proof thread now has a small preparation run in place of a 15 GPU-hour screen. The restart thread has one reviewed design: fresh, fully logged attempts replayed at different stopping points. The reader thread has a zero-GPU replay that compares three ways of reading answers. Training attribution was ranked above the construction-size question. The untrained-model training screen, E-0102, was still running at the end.

**Learned.** Nothing new is established by an audited experiment. Reasoning and code reading changed three beliefs.
- The belief that the answer reader is probably fair rested on a misreading of the generator code. It is now a hypothesis, not a finding.
- The reader hypotheses are C-0133 (text comparison splits identical MathConstruct answers), C-0134 (distinct valid constructions make agreement rare, not misleading) and C-0135 (better parsing gains only through false merges). All three are reasoning only.
- Hints derived from the reference solution are fed back to the model in every arm, so all reader results will be labelled as conditional on that.
- The proof thread cites two papers that were checked in this session. No proof from the generator has been graded yet.

**Tried and dropped.** A flawed test and an invalid bound for the forced-answer idea were removed from the proof design. The restart design no longer compares against a same-cutoff single attempt, because the restart method cannot beat that on tokens by construction. Using training variability as the equivalence margin was rejected. None of this is experimental falsification.

**Direction changes.** The proof screen is on hold until the preparation run, at most 1.5 GPU-hours, returns code, grader tests and a measured cost. Training attribution, meaning whether gains depend on rewarding shortness specifically, now ranks above the construction-size question. The reader pilot moved to zero-GPU replays of existing fresh attempts.

**Open questions and next.** We do not know yet whether any of the following holds:
- restarting at 16,000 tokens beats letting an attempt run to the 38,000-token cap;
- a better reader changes when stop-at-agreement stops;
- a decisive construction-size comparison is affordable.

Next steps are the proof preparation run, the restart dry run (under 1 GPU-hour) followed by a power check on 40 problems per family, and the reader replay (under 1 CPU-hour).

**Needs your attention.** All four briefs are marked not approved by the reviewing model, so treat their readiness claims as provisional. One point is escalated: the reviewer wants runnable code and a dry run before admitting the reader pilot, and the proposal stage can only write text.

_Iterations 66–70 · written by claude from the checked briefs._

_Iterations 66–70 · written by claude from the checked briefs._

| # | Stage | What changed | → Next | Outcome |
|---|---|---|---|---|
| [0070](../iterations/0070-T08-P/) ⚠ | P propose · T08 | The review showed that the earlier belief "the answer reader is probably already fair" rested on a wrong reading of the generator code, so that belief is now only a hypothesis about one reader comparison, and the design was tightened. | P | +C-0149,C-0150,C-0151; 1 guard note(s) |
| [0068](../iterations/0068-T05-D/) ⚠ | D design experiment · T05 | The Part A restart question now has one concrete, reviewed experiment design, after the reviewer found nine major problems in the first draft. | P | 1 guard note(s) |
| [0067](../iterations/0067-S2/) | S2 find problems | Training attribution now ranks above the construction-size question, whose power and completion-selection effects remain unresolved. | S2 | – |
| [0066](../iterations/0066-T07-D/) ⚠ | D design experiment · T07 | The proof thread now has a small preparation run, not a 15 GPU-hour screen, as its next step, and the main screen is on hold until that run returns code, tests and a measured cost. | P | 1 guard note(s) |

<details><summary><b>0070</b> · P propose → P · T08 · brief</summary>

**What changed.** The review showed that the earlier belief "the answer reader is probably already fair" rested on a wrong reading of the generator code, so that belief is now only a hypothesis about one reader comparison, and the design was tightened.

**Question.** Does the stop-when-two-answers-agree baseline (ASC-2) stop too rarely on MathConstruct because its text comparison splits identical answers, or are valid constructions genuinely different, or would a better reader only look better through false merges?

**Result.** One zero-GPU pilot that replays ASC-2 under three readers on the existing fresh attempts of E-0101 (the fresh MathConstruct restart run: 276 problems, 5 seeds). The better reader uses only the answer text, never the reference solution. The pilot now also counts answers accepted despite a format error, audits pairs that both readers keep apart for missed equivalences, and uses a token formula that counts both gained and lost stops.

**Why we think so.** Reasoning from reading code only; nothing has been measured. The generator also feeds format hints derived from the reference solution back to the model in every arm, so all results are labelled as conditional on that.

**What would prove it wrong.** A rise in stop rate whose lower limit is at least 5 points, or 10% or more of newly merged pairs being really different answers.

**Disagreements.** Both models agree the reader question matters. One point stays open: the reviewer wants runnable code and a dry run before admission, and this stage can only write text, so Claude must supply them first. Escalated.

**Next.** Claude supplies the dry run and manifest, then the replay runs (under 1 CPU-hour, 0 GPU-hours). If the reader turns out to be fair, close this thread.

_Written by claude, checked by codex — not approved by the review (codex); read with care._

</details>

<details><summary><b>0068</b> · D design experiment → P · T05 · brief</summary>

**What changed.** The Part A restart question now has one concrete, reviewed experiment design, after the reviewer found nine major problems in the first draft.

**Question.** On Euler and MathConstruct, with gpt-oss-120b and no answer-time check, does giving up on a first attempt that has passed 16,000 tokens and starting over beat letting it run to the 38,000-token cap? And does the chance of submitting really fall during an attempt, or only appear to fall when problems are pooled?

**Result.** The design generates six fresh, fully logged attempts per problem in 2,000-token pieces, so any stopping point on that grid can be replayed exactly. From these it builds restart policies and the measured baselines: one attempt, agreement-stopping (ASC-2), GATE-SHORT, the provenance-gated second attempt, short-1@2 and confidence-based early stopping. Progressive-Hint Prompting (PHP) is generated separately. The baselines now use their existing definitions. The restart method is compared with restart under the same fallback, not against a same-cutoff single attempt, which it cannot beat on tokens by construction. It costs about 28 million tokens and at most 14 GPU-hours. Planning precision is unknown until a 40-problem calibration slice.

**Why we think so.** The policy formulas and replay argument are reasoning checked against the runner code. Effect sizes are speculation. The only earlier numbers come from an unaudited run.

**What would prove it wrong.** For "late answers are worse": a 16,000-token restart that is no more accurate than at 38,000. For "the cutoff doesn't matter": accuracy or token differences outside half a point or 1,000 tokens.

**Disagreements.** The reviewer's checks held. I changed the precision approach by adding a conservative variance limit.

**Next.** Run Stage 0, a dry run under 1 GPU-hour, and have Codex review it before any large generation. Then a power check on 40 problems per family.

_Written by claude, checked by codex — not approved by the review (codex); read with care._

</details>

<details><summary><b>0067</b> · S2 find problems → S2 · brief</summary>

**What changed.** Training attribution now ranks above the construction-size question, whose power and completion-selection effects remain unresolved.

**Question.** Do shorter completed answers remain informative when constructions grow, and do training gains depend specifically on rewarding shortness?

**Result.** C-0123 (shortness-specific training attribution) stays with the existing Part B training thread. Its intended reward needs comparison with both finish-only and shuffled-shortness training. C-0122 (construction-size dependence of shortness alignment) remains conditional on a defensible size contrast and sufficient statistical precision.

**Why we think so.** The retained training draft already includes the controls, but its final review remains negative. Verified papers motivate the attribution concern without resolving it for our model. The completion-selection explanation is reasoning only; the available calibration is unaudited.

**What would prove it wrong.** A precise matched training comparison could establish a beneficial reward-specific effect. A precise size comparison excluding a difference of 0.10 in shorter-is-correct probability would weaken the construction-size concern.

**Disagreements.** The models differ on how strongly the small calibration establishes underpower. This revision also rejects using training variability as the practical equivalence margin.

**Next.** We do not know yet whether a decisive size comparison is affordable. Claude should check specifications and compute its clustered precision using fresh development records: no additional GPU generation for planning. The training comparison has an existing 16 GPU-hour ceiling, but its feasibility remains unverified.

_Written by codex, checked by claude — not approved by the review (claude); read with care._

</details>

<details><summary><b>0066</b> · D design experiment → P · T07 · brief</summary>

**What changed.** The proof thread now has a small preparation run, not a 15 GPU-hour screen, as its next step, and the main screen is on hold until that run returns code, tests and a measured cost.

**Question.** For gpt-oss-120b writing hard competition proofs with nothing checking the answer, can we build and run a fair comparison of restarting at a token cutoff against one long attempt, a well-chosen fixed cutoff and lower reasoning effort, and will it be precise enough to give an answer?

**Result.** The reviewing model rejected the first design because the code and dry run did not exist yet. We accepted that. The preparation ticket builds the code, runs a 10-problem dry run with full logging, tests the proof grader on known-good and deliberately flawed proofs, and computes whether each required comparison can be resolved within 16 GPU-hours. We also dropped a flawed test and fixed an invalid bound for the forcing idea.

**Why we think so.** Reasoning only. No proof from this generator has been graded yet. The two papers we cite were checked in this session.

**What would prove it wrong.** The preparation ticket fails if the grader accepts flawed proofs or rejects good ones, if token accounting does not match, or if the main screen would need far more than 16 GPU-hours to detect a 2-point utility difference. A failure means the design was not executable or not precise enough, not that restarting is wrong.

**Disagreements.** None remaining; one reviewer point was adopted with a small addition (the forcing bound can be estimated per attempt).

**Next.** Run the preparation ticket (at most 1.5 GPU-hours), then write the main-screen preregistration from its measurements. The main screen would cost about 12–30 GPU-hours.

_Written by claude, checked by codex — not approved by the review (codex); read with care._

</details>

<a id="chapter-8"></a>
## Chapter 8: Fresh-data pilots sharpened; benefits remain unproven

_iterations 61–65_

**Chapter title.** Fresh-data pilots sharpened; benefits remain unproven

**In one paragraph.** Iterations 61–65 refined the answering, training and proof pilots around reducing tokens while preserving accuracy, without checking candidates at answer time. The MathConstruct reader investigation now separates answer extraction from answer comparison. Restart proposals moved toward fresh, fully logged independent attempts. These iterations establish no new audited method benefit; most support remains reasoning and code inspection.

**Learned.** C-0148 (nested-brace extraction failure) records a code-inspection finding: the baseline reader can miss boxed answers that the benchmark parser handles. Its practical impact remains unmeasured. The proposed comparison therefore uses three readers: current text extraction, corrected brace extraction, and parsed-object comparison. C-0133 (reader-induced missed agreement), C-0134 (genuinely different valid constructions), C-0135 (invalid merges or changed fallback selection), and C-0136 (wrong answers attracting plurality votes) remain hypotheses. Better parsing can legitimately change the selected fallback answer; that alone is not an artifact.

E-0102 (the untrained-model training screen) supplied unaudited calibration that informed the training designs. It does not establish a training benefit. The restart models also now distinguish attempts still running from attempts that ended without submitting.

**Tried and dropped.** The answering thread abandoned exact-prefix branching in favor of independent-attempt replay. Truncated historical outputs were rejected as the primary reader-evaluation panel. Forced early proof answering was deferred until its affected population is measured. None of these choices constitutes experimental falsification.

**Direction changes.** Training now includes a control that shuffles shortness rankings among finished attempts. Proof restarting must compete with lower reasoning effort and matched-cost baselines. The reader pilot moved to fresh outputs with retained retry costs. Its attempted transition to analysis was rejected because no experiment from that thread was queued or running; it returned to proposal.

**Open questions and next.** We do not know yet whether corrected readers save tokens without harming accuracy, whether restarting beats the measured frontier, or whether training outperforms frozen-model budget controls. The next steps are executable tests, small dry runs and computed power checks before full generation. Reader findings will inform both baseline comparisons and agreement-based training rewards.

**Needs your attention.** All five supplied briefs are marked not approved by review. Treat their readiness claims as provisional. The reader pilot is not running, despite its brief’s execution plan.

_Iterations 61–65 · written by codex from the checked briefs._

| # | Stage | What changed | → Next | Outcome |
|---|---|---|---|---|
| [0065](../iterations/0065-T08-D/) ⚠ | D design experiment · T08 | The reader question now has a runnable design, and reading the code showed that the current answer reader probably cannot extract answers whose braces are nested two levels deep, which the benchmark's own parser handles. | P | +C-0148; 1 guard note(s) |
| [0064](../iterations/0064-T05-P/) | P propose · T05 | The restart line now rests on one fresh, fully logged bank of independent attempts instead of a fragile "resume from a saved state" instrument, and the corrected model separates attempts that are still running from attempts that ended without answering. | D | +C-0143,C-0144,C-0145,C-0146; parked C-0132 |
| [0063](../iterations/0063-T07-P/) | P propose · T07 | The proof thread's first experiment is now a small restart-policy pilot computed from ordinary independent proof attempts, with no forking. After review, its claims say only what those attempts can actually show. | D | +C-0138,C-0139,C-0140,C-0141,C-0142 |
| [0062](../iterations/0062-T06-D/) | D design experiment · T06 | The two Part B pilot designs now rest on the real calibration data from the untrained-model screen, and we found that the key finishing-versus-forced-answering test may be too weak to run on 64 problems. | A | +C-0147 |
| [0061](../iterations/0061-T08-P/) | P propose · T08 | The answer-reader problem is now a corrected, testable question about one baseline. On MathConstruct, the stop-at-agreement baseline (ASC-2: take two attempts, stop if they agree, otherwise use a third) may be handicapped by how it compares answers. The model now matches the implemented fallback, and the work is attached to the Part A frontier thread's fresh panel. | D | +C-0133,C-0134,C-0135,C-0136,C-0137; parked C-0137 |

<details><summary><b>0065</b> · D design experiment → P · T08 · brief</summary>

**What changed.** The reader question now has a runnable design, and reading the code showed that the current answer reader probably cannot extract answers whose braces are nested two levels deep, which the benchmark's own parser handles.

**Question.** On MathConstruct, is the stop-when-two-attempts-agree baseline (ASC-2) held back by how it compares answers, by valid constructions that really differ, or would a better reader only look better through artifacts?

**Result.** One pilot experiment, about 6.5 GPU-hours to generate fresh, fully logged attempts (5 seeds, 276 problems) and under 1 CPU-hour to analyse them. It replays ASC-2 and plurality voting under three readers: the current one, one that only fixes brace nesting, and one that uses the benchmark's own parser without running its validity checker. That separates "wrong extraction" from "wrong equality". It splits any accuracy change into real agreement and a different fallback attempt. It also audits the newly merged answer pairs by hand and checks whether wrong answers pile onto trivial objects (descriptive only).

**Why we think so.** Reasoning plus reading the code. No measurement has been made yet.

**What would prove it wrong.** A rise in stop rate whose upper limit is below 5 points kills the reader explanation. An audit finding that 10% or more of newly merged pairs are really different answers would mark any gain as an artifact.

**Disagreements.** The reviewing model rejected the first draft on ten points. We accepted seven, accepted one in modified form, and argued two in part: where the full-output logging and the dry run belong, and why a changed fallback is not automatically an artifact.

**Next.** Run the code tests and a 10-problem dry run, then the planning power check (the run stops if the detectable stop-rate change exceeds 8 points), then generate the panel. A pilot changes no claim status.

_Written by claude, checked by codex — not approved by the review (codex); read with care._

</details>

<details><summary><b>0064</b> · P propose → D · T05 · brief</summary>

**What changed.** The restart line now rests on one fresh, fully logged bank of independent attempts instead of a fragile "resume from a saved state" instrument, and the corrected model separates attempts that are still running from attempts that ended without answering.

**Question.** Can abandoning a long Euler or MathConstruct attempt at a token cutoff and starting fresh beat one attempt and other measured baselines on the accuracy–tokens trade-off, with no answer-time check?

**Result.** A two-attempt restart model shows that a lower cutoff raises accuracy only if late answers are right less often than a fresh attempt (including its fallback answer). It saves tokens only while many attempts are still running. Two rival hypotheses: late answers are less precise (C-0144), or most failures are early stops without submitting, so the cutoff hardly matters (C-0145). The method candidate is a cutoff chosen by cross-fitting, with a fixed answer fallback (C-0146). It is tested against capped single attempts and against the existing restart rule with the same fallback.

**Why we think so.** Reasoning only, checked against the solver code. An earlier unaudited run (E-0100) put the existing restart rule about 1.8 accuracy points above the line between one attempt and ASC-2 (stop when two answers agree, otherwise buy a third). A verified 2026 paper found that continuing usually beats restarting on small models.

**What would prove it wrong.** Restart accuracy at a 16,000-token cutoff no higher than at the 38,000-token cap, or a flat curve across cutoffs.

**Disagreements.** None left: all eight review points were accepted.

**Next.** Design stage: one fresh Euler and MathConstruct attempt bank of about 10–14 GPU-hours, with a dry run that checks replay against direct runs.

_Written by claude, checked by codex — not approved by the review (codex); read with care._

</details>

<details><summary><b>0063</b> · P propose → D · T07 · brief</summary>

**What changed.** The proof thread's first experiment is now a small restart-policy pilot computed from ordinary independent proof attempts, with no forking. After review, its claims say only what those attempts can actually show.

**Question.** For gpt-oss-120b writing hard competition proofs with nothing checking the answer, does stopping long attempts at a token cutoff and starting fresh give better accuracy for the tokens spent than one long attempt?

**Result.** The lead candidate is C-0138: restart at a cutoff chosen on half the problems, then tested on the other half. It is compared with one 48,000-token attempt, a cost-matched mix of short and long attempts, a short-thinking-chain baseline and simply lowering reasoning effort (C-0140). Two more ideas run in parallel or later:
- a cascade that tries gpt-oss-20b first and falls back to gpt-oss-120b only if the small model does not finish (C-0141), in a separate arm;
- forcing the proof at 16,000 tokens (C-0139), deferred until the pilot has measured how many attempts it would affect.

**Why we think so.** Reasoning only. The formulas are exact for independent attempts. No proof from our own models has been graded yet.

**What would prove it wrong.** Restarting is out if its utility gain over one long attempt is clearly below 2 points. The budget policies stop mattering if lowering effort is just as good.

**Disagreements.** None remain. The review's corrections were all adopted.

**Next.** Design and dry-run the pilot: about 100 problems × 8 attempts plus medium-effort and gpt-oss-20b arms, graded offline. The planned cost is about 12 GPU-hours, after a dry run of under 1 GPU-hour.

_Written by claude, checked by codex — not approved by the review (codex); read with care._

</details>

<details><summary><b>0062</b> · D design experiment → A · T06 · brief</summary>

**What changed.** The two Part B pilot designs now rest on the real calibration data from the untrained-model screen, and we found that the key finishing-versus-forced-answering test may be too weak to run on 64 problems.

**Question.** When a small label-free update teaches Qwen3-4B to finish, or to finish short, on MathConstruct (constructive math problems), where do accuracy changes come from, and does it beat cutting the frozen model's thinking short?

**Result.** The training pilot now has three reward types (finish only, finish-short, and finish-short with the shortness ranking shuffled among finished attempts). It trains only on problems that give a learning signal. A step 0 and a simulated power check decide beforehand which arms are worth running. A cost ladder keeps it under 16 GPU-hours. The cheap frozen pilot continues capped attempts and adds the non-thinking baseline, each gated separately.

**Why we think so.** The accuracy decomposition is exact algebra. Calibration on 10 problems (80 attempts, not yet audited) shows only 32.5% of attempts finish and 57.5% hit the cap. All hypotheses remain reasoning only.

**What would prove it wrong.** Newly finishing answers being much more accurate than the frozen model's forced early answers, or precision moving against the frozen shortness–correctness relation when the update is local.

**Disagreements.** The reviewing model wanted the stratified shuffle to replace the full shuffle; we added it but kept the full shuffle as a separate, deferred experiment.

**Next.** Queue both pilots: up to 16 and 4 GPU-hours. If the simulated power is too low, the finish-only arm is cancelled before training.

_Written by claude, checked by codex — not approved by the review (codex); read with care._

</details>

<details><summary><b>0061</b> · P propose → D · T08 · brief</summary>

**What changed.** The answer-reader problem is now a corrected, testable question about one baseline. On MathConstruct, the stop-at-agreement baseline (ASC-2: take two attempts, stop if they agree, otherwise use a third) may be handicapped by how it compares answers. The model now matches the implemented fallback, and the work is attached to the Part A frontier thread's fresh panel.

**Question.** Is ASC-2 on MathConstruct weak because the reader is crude, because valid constructions really differ, or because of an artifact of a better reader?

**Result.** ASC-2 counts two answers as equal only if their boxed text is identical. Four competing explanations:
- a canonical reader would raise the stopping rate by at least 10 points (C-0133);
- valid constructions really differ, so stopping is rare but reliable when it happens (C-0134);
- any gain from a canonical reader comes from false merges or parsing changes (C-0135);
- wrong answers cluster on trivial or "impossible" answers, which would mislead a majority-vote training reward (C-0136).

The OR reader question is parked (C-0137).

**Why we think so.** Reasoning only, plus a reading of the code. No new measurement.

**What would prove it wrong.** A canonical reader that raises the stopping rate by less than 5 points (upper limit), or an audit showing that its merges are wrong.

**Disagreements.** None left. The reviewing model's seven corrections were all accepted.

**Next.** Design: a CPU replay on a 4-attempt gpt-oss-120b MathConstruct panel. It costs 0 GPU-hours if the Part A thread's fresh seeds qualify, otherwise about 2–4.

_Written by claude, checked by codex — not approved by the review (codex); read with care._

</details>

<a id="chapter-7"></a>
## Chapter 7: Sharper questions, still no new measurements

_iterations 51–60_

**Chapter title.** Sharper questions, still no new measurements

**In one paragraph.** Iterations 51–60 again produced plans and reviews rather than experiment results. Three checked briefs cover this period. The Euler hint question (why Progressive-Hint Prompting scored higher) was reopened with several competing explanations. The natural-language proof thread (T07) sharpened its candidate mechanisms and planned a screen. The scouting stage (the main thread, which looks for gaps) cut four candidate problems down to one conditional new question plus design requirements for existing threads. No experiment is reported as finished, and no method benefit has been established.

**Learned.** Almost nothing is experimental.
- Euler hints (C-0085, how hints change Euler attempts): in one historical run over 170 problems, Progressive-Hint Prompting reached 59.41% accuracy at 23.54 thousand recorded tokens per problem. Its one-attempt baseline reached 51.76% at 9.99 thousand. Review removed invalid sign tests and overstated claims about what stored replay can identify. Control flow, fallback, submission, relay of an unsubmitted answer, changed computation, grading errors and chance all remain possible. No mechanism is established. Support is code inspection plus an audit of incomplete historical traces, and the rest is reasoning only.
- Proofs: six candidate explanations for wasted tokens were sharpened. Only one, that late-finishing proofs are less often valid (C-0120), can be decided by the first screen alone. No proofs from our model exist yet, so this is reasoning only.
- Scouting: earlier claims about Euler's power ceiling and a small-model savings ceiling were withdrawn.

**Tried and dropped.** The Euler power-ceiling claim and the small-model savings-ceiling claim were withdrawn after review. Nothing was falsified by an experiment.

**Direction changes.**
- The Euler thread moved back to diagnostic design. It will bound the zero-GPU reader, replay and era comparisons. It will also specify endpoint power and a dry run for fresh generation, with a three-arm panel of about 3 GPU-hours per 170-problem block. The fresh accuracy test needs redesign because the planned effect is below its detection threshold.
- Proofs: one pilot with a 10-problem dry run and at most 12 GPU-hours. It runs gpt-oss-120b eight times on each of 100 competition proofs and continues cut-off attempts from 16,000 to 48,000 tokens. Grading is offline after a grader audit. It compares continuing, restarting and first-finished-of-k against single attempts on accuracy, charged tokens and utility. If late and early finishers differ by 15 points or less, C-0120 is dropped.
- Scouting added two requirements. The RL training plan needs a control trained with shortness scores shuffled within each problem and completion state. The answering-methods thread needs a comparison against one attempt capped at a frozen token cutoff.

**Open questions and next.**
- We do not know whether the Euler hint gain comes from the hints or from submission and accounting effects. The cheapest check is the zero-GPU replay bounds.
- We do not know whether shorter answers stop being the correct ones when the required answer is a large construction. The cheapest check is a zero-GPU read of the task specifications.
- Next: the proof pilot design, the Euler diagnostic design, and the shuffled-control training arm.

**Needs your attention.**
- The proof brief was not approved by its faithfulness check, and the Euler and scouting briefs were also not approved. Read all three with care.
- The two models disagreed on cheap stored replay versus fresh generation for Euler. They also disagreed on which proof endpoint to make primary.
- The scouting brief relies on a description of the other model's scan that the author could not open.
- Only three briefs exist for ten iterations, so some activity may be missing. Experiment E-0102 is listed as running, and the briefs say nothing about it.

_Iterations 51–60 · written by claude from the checked briefs._

| # | Stage | What changed | → Next | Outcome |
|---|---|---|---|---|
| [0060](../iterations/0060-S2/) | S2 find problems | After review, our four candidate problems shrank to one conditional new question plus design requirements for existing work. | S2 | +C-0122,C-0123 |
| [0059](../iterations/0059-T07-D/) ⚠ | D design experiment · T07 | The first proof-generation experiment for Part P is fully designed again after a review. It now compares a "force the proof at 16,000 tokens" policy against measured baselines directly, instead of claiming to show when useful thinking happens. | P | +C-0131; 1 guard note(s) |
| [0058](../iterations/0058-T06-P/) | P propose · T06 | The Part B question is now split into six testable explanations. Each is stated as separate changes in accuracy, finish rate and the accuracy of finished attempts, after the other model showed that the single ratio we proposed mixed these up. | D | +C-0124,C-0125,C-0126,C-0127,C-0128,C-0129,C-0130 |
| [0057](../iterations/0057-T05-D/) ⚠ | D design experiment · T05 | The RESTART thread's two designs were rejected once and are now narrower: the Euler design no longer claims to identify why attempts get stuck, and both designs have a computed power check that can stop them before any large run. | P | +C-0132; 1 guard note(s) |
| [0052](../iterations/0052-T07-S3/) ⚠ | S3 hypotheses · T07 | The six candidate explanations for wasted tokens in our model's natural-language proofs were sharpened. Only one of them, that late-finishing proofs are less often valid (C-0120), can be decided by the planned first screen alone. | S1 | +C-0121; 1 synthesis rejected |
| [0051](../iterations/0051-S3/) ⚠ | S3 hypotheses | The Euler hint advantage now has a clearer set of competing explanations, while review removed invalid sign tests and overstated claims about what stored replay can identify. | S1 | 1 synthesis rejected |

<details><summary><b>0060</b> · S2 find problems → S2 · brief</summary>

**What changed.** After review, our four candidate problems shrank to one conditional new question plus design requirements for existing work.

**Question.** Which important gaps in the answering methods, the RL training plan and the cost accounting are not yet owned by any research thread?

**Result.** The new candidate asks whether shorter answers stop being the correct ones when the required answer is a large construction, which would limit where a shortness reward is safe. Two requirements go to existing work. The RL training plan needs a control trained with shortness scores shuffled within each problem and completion state, so gains can be attributed to shortness. The answering-methods thread needs a comparison against one attempt capped at a frozen token cutoff, since every method so far spends more tokens than one attempt. Our earlier claims about Euler's power ceiling and a small-model savings ceiling were withdrawn.

**Why we think so.** Reasoning plus verified papers on spurious-reward effects and early exit; no experiment has tested any of it. The size-dependence question rests on the reviewer's description of the other model's scan, which I could not open.

**What would prove it wrong.** Output-size strata showing the same shorter-is-correct rate, or task specifications with no defensible size contrast.

**Disagreements.** I accepted all five review points; the review passes nothing as is, and the one alternative I added concerns the cutoff comparison's comparator.

**Next.** A zero-GPU read of the task specifications to decide whether the size-dependence question is distinct, then design the shuffled-control training arm. Roughly 0 GPU-hours now.

_Written by claude, checked by codex — not approved by the review (codex); read with care._

</details>

<details><summary><b>0059</b> · D design experiment → P · T07 · brief</summary>

**What changed.** The first proof-generation experiment for Part P is fully designed again after a review. It now compares a "force the proof at 16,000 tokens" policy against measured baselines directly, instead of claiming to show when useful thinking happens.

**Question.** For gpt-oss-120b on hard competition proofs, with no checking at answer time, does forcing the proof once an attempt has thought for 16,000 tokens beat plain single attempts, token-matched caps, first-finished and restart policies on accuracy and tokens?

**Result.** One planned run: 100 Open Proof Corpus problems × 8 fresh attempts to 48,000 tokens, with each attempt still thinking at 16,000 tokens forked once into a forced proof. Cost, accuracy and utility are computed per problem for every policy. The review's seven findings were accepted: the utility formula is now exact, the cap stays at 16,000, one strict grading rubric is used for both automatic judges, and all checks run before the main generation.

**Why we think so.** Reasoning only, plus verified papers on forcing answers early for final-answer math. No proof from our own model has been graded yet.

**What would prove it wrong.** If the forced policy loses more accuracy than the tokens it saves are worth in utility, or a simple token cap does as well, the forced-proof idea is dropped as a method. The run does not decide the mechanism either way.

**Disagreements.** None remaining on the design. The reviewer found the mechanism reading, the accounting and the grading chain unsound, and those points were accepted. We differ only on the second judge: we use a second model with the same strict rubric instead of the Open Proof Corpus judge.

**Next.** A zero-GPU grader audit and a simulation check, then a 10-problem dry run, and the main run only if the computed detectable effect passes. At most 14 GPU-hours.

_Written by claude, checked by codex — not approved by the review (codex); read with care._

</details>

<details><summary><b>0058</b> · P propose → D · T06 · brief</summary>

**What changed.** The Part B question is now split into six testable explanations. Each is stated as separate changes in accuracy, finish rate and the accuracy of finished attempts, after the other model showed that the single ratio we proposed mixed these up.

**Question.** If label-free efficiency training of Qwen3-4B on MathConstruct (constructive math problems) saves tokens, where do the savings come from? And does it beat simply giving the frozen model a smaller budget or its non-thinking mode?

**Result.** In a 10-attempt dry run of the untrained model, 6 attempts hit the 16,384-token cap and all 3 attempts that finished with an answer were correct. Six competing explanations:
1. a finish-only reward moves runaway attempts into the model's own accurate finishing modes;
2. training teaches the model to stop early and guess;
3. a shortness reward changes which finished answers survive, so precision moves with how shortness relates to correctness;
4. nothing is gained beyond the frozen model's built-in modes and budgets;
5. the length change appears even when rewards are shuffled within each problem;
6. continuing capped attempts rarely produces correct answers.

**Why we think so.** Reasoning only, plus an unaudited 10-row dry run and verified papers on mode switching, budget forcing and optimizer length bias.

**What would prove it wrong.** Each explanation predicts a different sign or size of the precision change among finished attempts, a different length pattern, or a different result from the shuffled-reward arm.

**Disagreements.** None remaining. All six review issues were accepted, and the escalation about switching the training model was withdrawn until a matched comparison exists.

**Next.** Design the frozen frontier (non-thinking mode, forced answers at 2k to 16k tokens, roughly 3–4 GPU-hours, unmeasured), then one matched training experiment with four reward arms (planning estimate 3–6 GPU-hours per arm).

_Written by claude, checked by codex — not approved by the review (codex); read with care._

</details>

<details><summary><b>0057</b> · D design experiment → P · T05 · brief</summary>

**What changed.** The RESTART thread's two designs were rejected once and are now narrower: the Euler design no longer claims to identify why attempts get stuck, and both designs have a computed power check that can stop them before any large run.

**Question.** If a first attempt has not submitted an answer by 16,000 generated tokens, is it better to keep going or to start fresh, and does the earlier recorded gain of RESTART (start one fresh attempt if the first does not submit within 38,000 tokens) over keeping one attempt survive full token accounting and grading checks?

**Result.** Experiment 1 (Euler) re-samples continuations from the exact state of still-running attempts at message boundaries after 8,000 and 16,000 tokens. It compares the chance of submitting soon within each problem, and compares keeping an attempt against replacing it with a fresh one over the same extra 8,000 tokens, scored on accuracy minus a token penalty. Experiment 2 repeats the RESTART comparison on MathConstruct against keeping one attempt, ASC-2 (stop if two answers agree, else buy a third) and a keep-the-shorter-attempt rule.

**Why we think so.** Reasoning only. The recorded Euler gain (+2.65 accuracy points for +3.75 thousand tokens, experiment E-0100) is not audited. A verified paper on early wrong commitments in long reasoning motivates it but does not test it.

**What would prove it wrong.** The fresh-restart arm not beating continuation on utility, or the corrected gap including zero after audit.

**Disagreements.** The reviewer rejected the first draft on six points; this version adopts or adapts all of them. The reviewer has not yet re-checked it.

**Next.** A computed power check first, about 1 GPU-hour for Euler and 1.5 for MathConstruct. Full runs follow only if powered: about 10 GPU-hours (Euler) and 5 (MathConstruct).

_Written by claude, checked by codex — not approved by the review (codex); read with care._

</details>

<details><summary><b>0052</b> · S3 hypotheses → S1 · T07 · brief</summary>

**What changed.** The six candidate explanations for wasted tokens in our model's natural-language proofs were sharpened. Only one of them, that late-finishing proofs are less often valid (C-0120), can be decided by the planned first screen alone.

**Question.** Which mechanism could let a method that only changes generation, with no answer-time judging, produce more valid proofs per token? Which measurement separates the mechanisms most cheaply?

**Result.** The screen runs gpt-oss-120b eight times on each of 100 competition proofs. It continues attempts cut off at 16,000 tokens up to 48,000 and grades offline after a grader audit. It compares late and early finishers. It also reports yield (valid proofs per charged token) and, for continuing, restarting and first-finished-of-k against single attempts: accuracy, all charged tokens, active-parameter-weighted tokens and utility (100 × accuracy − 0.5 × thousands of tokens).

**Why we think so.** Reasoning only. No proofs from our model exist yet.

**What would prove it wrong.** If late and early finishers are equally valid (interval within ±8 points, detectable effect at most 15 points), C-0120 dies. Early route lock-in and yield gains from thinking caps would remain open.

**Disagreements.** Which late-versus-early endpoint to make primary, and whether the screen separates more than censoring. A zero-GPU simulation with planted mechanisms decides both.

**Next.** Design one pilot with a 10-problem dry run, at most 12 GPU-hours.

_Synthesis by claude, checked by codex — not approved by the faithfulness check (codex); read with care._

</details>

<details><summary><b>0051</b> · S3 hypotheses → S1 · brief</summary>

**What changed.** The Euler hint advantage now has a clearer set of competing explanations, while review removed invalid sign tests and overstated claims about what stored replay can identify.

**Question.** C-0085 (how hints change Euler attempts) asks why Progressive-Hint Prompting achieved 59.41% accuracy at 23.54 thousand recorded tokens per problem, versus its one-attempt baseline’s 51.76% at 9.99 thousand, in one historical run over 170 problems.

**Result.** Control flow, fallback, submission, relay of an unsubmitted answer, preservation, changed computation, execution differences, grading errors, and chance remain possible. No mechanism is established.

**Why we think so.** Code inspection supports the distinction between parsed and submitted answers. An audit documents incomplete historical traces and costs. The mechanism predictions are reasoning only. Existing planning assumptions put the fresh accuracy effect below its detection threshold.

**What would prove it wrong.** A sufficiently precise, fully logged matched comparison could reject particular accounts through their submission, matching, fallback, and accuracy predictions.

**Disagreements.** One model prioritizes cheap stored replay; the other prioritizes fresh generation. Replay cannot settle causal attribution, and the proposed fresh accuracy test needs redesign.

**Next.** Move to diagnostic design. Bound the zero-GPU reader, replay, and era comparisons; specify endpoint power and a dry run for fresh generation. The three-arm panel is estimated at about 3 GPU-hours per 170-problem block. We do not know yet whether its useful endpoints are adequately powered.

_Synthesis by codex, checked by claude — not approved by the faithfulness check (claude); read with care._

</details>

<a id="chapter-6"></a>
## Chapter 6: Bounded pilots designed; nothing measured yet

_iterations 46–50_

**Chapter title.** Bounded pilots designed; nothing measured yet

**In one paragraph.** Iterations 46–51 produced plans and no new results. Three briefs are available. One is a single bounded pilot for the reinforcement-learning thread (T06). One is a pair of gated pilots for the natural-language proof thread (T07). The third is an experiment report in which E-0102 (a diagnostic experiment) did not run. No experiment finished, and no new method benefit has been established.

**Learned.** Very little, and none of it is experimental.
- For the reinforcement-learning thread (T06), the briefs say shorter MathConstruct attempts were more often correct than longer ones in an earlier audited experiment on a different model. That result cannot be transferred to Qwen3-4B or Qwen3-8B without a fresh measurement.
- For the proof thread (T07), reasoning only: grader mistakes alone can make problems look more "mixed" (some attempts valid, some not) than they really are. Mixedness will therefore be reported as recorded values plus scenarios, not as a true value. We have not measured anything on our own model yet.

**Tried and dropped.** No idea was falsified. The earlier, incomplete reward-screen registration for T06 was replaced by one bounded pilot.

**Direction changes.**
- T06 narrowed to a Qwen3-4B pilot. It generates eight fresh attempts on each of 64 development problems, graded offline, with every token charged. It compares four scores: termination-controlled shortness, finish-only, majority, and shuffled. It has a hard ceiling of 4 GPU-hours.
- T07 now has two gated pilots. One runs gpt-oss-120b eight times on each of 100 competition proofs and continues cut-off attempts from 16k to 48k tokens. The other is a zero-GPU check of stored grader verdicts against human labels. The screen costs under 12 GPU-hours. It runs only if a dry run shows that effects of 2.0 utility units are detectable.

**Open questions and next.**
- We do not know whether fresh shortness-based alignment is detectable on Qwen3-4B. The bounded pilot is the cheapest check.
- We do not know whether late-finishing proofs are less often valid. The proof pilot tests this, and a gap of 15 points or less would end the late-validity idea.
- Next, T07 repairs its hypotheses at no GPU cost. T06 waits for the pilot to be approved and queued.
- E-0050, E-0051 and E-0052 are listed as running. The briefs say nothing about them.

**Needs your attention.**
- E-0102 was reported as blocked, with no run, no results and a failed sanity test. Its codex audit failed after three rounds. The report says the previous answer was empty and that the experiment directory was missing from a different working path (`/tmp/fl_repair_amo_ojwe` instead of `/tmp/fl_repair_ki72nidv`). The original conclusions could not be recovered, so check how that experiment was set up.
- The T07 brief was not approved by the faithfulness check, so read it with care.
- The T06 brief says no experiment has been queued yet. The pilot still needs your approval and a queue slot.
- Two models disagree on T06 panel size and later training controls.
- This digest relies on three briefs only. Iterations 46, 49 and 51 have no brief, so some activity may be missing.

_Iterations 46–50 · written by claude from the checked briefs._

| # | Stage | What changed | → Next | Outcome |
|---|---|---|---|---|
| [0050](../iterations/0050-S7/) ⚠ | S7 run experiment · T06 | Nothing new is established: the previous answer reports E-0102 as blocked, with no run, results, or sanity test recorded. | S8 | E-0102 audit FAIL (2 fix) |
| [0048](../iterations/0048-T07-S1/) ⚠ | S1 diagnose · T07 | We now have two gated pilot designs for the first measurements of natural-language proofs from our own model, and we found that grader mistakes alone can make problems look more "mixed" than they are. | S3 | +C-0119,C-0120; 1 synthesis rejected |
| [0047](../iterations/0047-T06-S1/) ⚠ | S1 diagnose · T06 | We replaced an incomplete reward-screen registration with one bounded Qwen3-4B pilot and narrowed what the later diagnostics can establish. | S2 | prereg E-0102; 1 synthesis rejected |

<details><summary><b>0050</b> · S7 run experiment → S8 · T06 · brief</summary>

**What changed.** Nothing new is established: the previous answer reports E-0102 as blocked, with no run, results, or sanity test recorded.

**What was run.** No experiment was run. The previous answer records 0.0 GPU-hours used and `experiments/E-0102/results` as its results directory; that directory was not found, so there is no comparison to report.

**Result.** None. No numbers are available, so there is nothing to set against the prereg prediction, the baseline, or the seeds.

**Checks.** Sanity test not passed (`sanity_test_passed: false`). No deviations from the prereg recorded (`deviations: []`), and no changed files outside the experiment (`changed_files_outside_experiment: []`).

**Caveats.** The previous answer's own summary says `previous_answer.md` was empty and that `experiments/E-0102` did not exist under `/tmp/fl_repair_amo_ojwe`, a different path from this working directory (`/tmp/fl_repair_ki72nidv`). The block is therefore a restatement of a blocked status, not a result. The original conclusions could not be recovered, so none are restated here.

_E-0102 executed by claude. Codex audit: FAILED after 3 round(s); compute 0 GPU-h (self_reported). Interpretation happens in S8._

</details>

<details><summary><b>0048</b> · S1 diagnose → S3 · T07 · brief</summary>

**What changed.** We now have two gated pilot designs for the first measurements of natural-language proofs from our own model, and we found that grader mistakes alone can make problems look more "mixed" than they are.

**Question.** Is there room for a method that changes only how proofs are generated, with no judging at answer time, to raise valid proofs per token, and is the grader we score with trustworthy enough to see it?

**Result.** One pilot runs gpt-oss-120b eight times on each of 100 competition proofs, grades offline, and continues cut-off attempts from 16k to 48k tokens. It reports how many problems are "mixed" (some attempts valid, some not; per problem, p times 1−p, where p is the chance one attempt is valid), whether late-finishing proofs are less often valid, and accuracy, tokens and utility for continuing versus restarting. A zero-GPU pilot checks stored grader verdicts against human labels by proof length.

**Why we think so.** Reasoning only. The grader-noise arithmetic assumes independent errors and uses hypothetical rates, so mixedness is reported as recorded values plus scenarios, never as the true value. Nothing is measured on our model yet.

**What would prove it wrong.** Late-finishing proofs validating as often as early ones, with precision of at most 15 points, ends the late-validity idea. A length effect in grader errors under 5 points ends that concern for stored verdicts.

**Disagreements.** The models differed on running order and on whether zero late-validity gap kills the long-thinking-waste idea. Both are handled by separate measurements.

**Next.** Design repairs to the hypotheses, at no GPU cost. The screen is under 12 GPU-hours and runs only if the dry run shows effects of 2.0 utility units are detectable.

_Synthesis by claude, checked by codex — not approved by the faithfulness check (codex); read with care._

</details>

<details><summary><b>0047</b> · S1 diagnose → S2 · T06 · brief</summary>

**What changed.** We replaced an incomplete reward-screen registration with one bounded Qwen3-4B pilot and narrowed what the later diagnostics can establish.

**Question.** Can shorter MathConstruct attempts carry correctness information beyond simply finishing, before we spend compute on reinforcement learning?

**Result.** Generate eight fresh attempts on each of 64 development problems, with offline grading and complete token accounting. Compare termination-controlled shortness, finish-only, majority, and shuffled scores. Stop after calibration if capability, precision, instrumentation, or runtime is inadequate.

**Why we think so.** Historical shorter-attempt discrimination is recorded from an audited experiment on another model. The fresh-model mechanisms and power estimates remain reasoning and planning assumptions. Part B still has no fresh measurement of its own in this bundle.

**What would prove it wrong.** Precise negative residual alignment would undermine shortness as a correctness-aligned reward; poor precision would leave the question unresolved.

**Disagreements.** The models differ on panel size, model-scope bookkeeping, and later training controls. The existing Qwen3-8B claims cannot be decided by Qwen3-4B measurements.

**Next.** Submit this single pilot for approval and queue admission, with a hard ceiling of 4 GPU-hours. No experiment has been queued by this response; the previously blocked registration is replaced here. We do not know yet whether fresh alignment is detectable—the bounded calibration is the cheapest check. Continue S2 population and model-scope work while the experiment proceeds.

_Synthesis by codex, checked by claude._

</details>

<a id="chapter-5"></a>
## Chapter 5: Sharper pilots, but confirmation remains pending

_iterations 36–45_

**Chapter title.** Sharper pilots, but confirmation remains pending

**In one paragraph.** These iterations refined the Euler hint comparison and developed separate plans for inference-time efficiency, reinforcement learning, and natural-language proofs. The briefs establish no new confirmed method benefit. Progress consists mainly of clearer competing explanations and proposed diagnostics; launch readiness and statistical precision remain disputed.

**Learned.** C-0085 (hinted versus fresh Euler attempts) now separates answer matching from accuracy: preserving correct answers and repeating wrong ones can cancel, so greater matching alone cannot establish an accuracy benefit. This is mathematical reasoning, not an experimental finding. E-0100 (the fresh Euler RESTART comparison) provides encouraging descriptive comparisons against baselines at matched token cost, but the inspected records do not establish audited superiority over the complete baseline frontier. C-0103 (efficiency training failing on unseen families) makes explicit that shorter outputs and training-family gains need not transfer; it remains untested. Natural-language proof capability on the project’s target generators is still unknown.

**Tried and dropped.** Historical Euler summaries remain insufficient for causal hint conclusions or complete cost accounting. The retired hint-adoption explanation was not revived. Review also restricted the claim that few mixed-success problems limit proof improvement: that argument concerns two-attempt reselection, not generation methods generally. No new method was experimentally falsified in these briefs.

**Direction changes.** Work broadened into comparisons against baseline mixtures, fresh training rollouts with separate completion and reward controls, and proof generation evaluated offline. Answer-time self-judging is a with-check comparator, not a headline method. The confident-shortcut thread is paused.

**Open questions and next.** We do not know yet whether matched hinting improves accuracy, RESTART beats the strongest fully charged baseline mixture, or shorter-output training preserves unseen-family accuracy. The proposed cheapest checks are an Euler precision calculation, a bounded RESTART record-sufficiency diagnostic, training throughput and reward calibration, and proof-grader calibration followed by a fresh capability screen. These are planned checks, not completed results.

**Needs your attention.** Several briefs failed their faithfulness checks, and state records repeatedly report rejected syntheses being applied. Reconcile those records before treating their proposals as accepted. E-0049 (the stored Euler acquisition diagnostic) also still needs a consistent machine-readable withdrawal: its registered endpoints were infeasible because traces and retry costs were incomplete, not falsified. The latest main-thread brief describes an admission calculation, while its decision record still identifies defects and no registered fresh pilot.

_Iterations 36–45 · written by codex from the checked briefs._

| # | Stage | What changed | → Next | Outcome |
|---|---|---|---|---|
| [0045](../iterations/0045-S1/) ⚠ | S1 diagnose | We separated a potentially detectable answer-matching effect from the harder accuracy question and registered a bounded CPU calculation to assess both. | S3 | 1 synthesis rejected |
| [0044](../iterations/0044-T07-S3/) ⚠ | S3 hypotheses · T07 | The natural-language proof thread now has nine competing explanations for where generation-side savings could come from, or why there might be none, instead of an open question with no mechanism. | S1 | +C-0104,C-0105,C-0106,C-0107,C-0108,C-0109,C-0110,C-0111,C-0112; 1 synthesis rejected |
| [0043](../iterations/0043-T05-S3/) ⚠ | S3 hypotheses · T05 | We separated RESTART’s recorded recovery of unfinished attempts from the shorter-answer successor, and retained encouraging descriptive frontier comparisons without treating them as confirmation. | S1 | +C-0113,C-0114,C-0115,C-0116,C-0117,C-0118; 1 synthesis rejected |
| [0041](../iterations/0041-T06-S3/) ⚠ | S3 hypotheses · T06 | We separated shorter-output training into completion effects, accuracy-neutral compression, reward alignment, optimizer effects, and transfer to unseen families; no training benefit is established. | S1 | +C-0103; 1 synthesis rejected |
| [0039](../iterations/0039-S1/) ⚠ | S1 diagnose | Both models’ proposals now separate an evaluation prerequisite from the fresh comparison needed to explain hinting, while launch readiness remains disputed. | S1 | 1 synthesis rejected |
| [0038](../iterations/0038-T03-S1/) ⚠ | D design experiment · T03 | – | – | 1 synthesis rejected |
| [0037](../iterations/0037-S1/) ⚠ | S1 diagnose | Both models’ matched Euler diagnostic is now expressed as one bounded calibration pilot with explicit baseline behavior, logging, and stopping rules. | S1 | 1 synthesis rejected |
| [0036](../iterations/0036-T03-S1/) ⚠ | S1 diagnose · T03 | The confidence-reversal question now has a power check that can actually be computed before any GPU is used, because the logger's stored per-token values allow a content-only proxy once the token positions are confirmed. | S1 | +C-0095; 1 synthesis rejected |

<details><summary><b>0045</b> · S1 diagnose → S3 · brief</summary>

**What changed.** We separated a potentially detectable answer-matching effect from the harder accuracy question and registered a bounded CPU calculation to assess both.

**Question.** C-0085 (hinted versus fresh Euler attempts) asks how hints change outcomes; C-0088 (execution confounding) asks whether their historical accuracy difference disappears under matched conditions.

**Result.** Claude should calculate precision from the stored six-seed panel before fresh generation. The future comparison should retain fresh first attempts, missing-answer cases, and complete costs. C-0048 (grading and accounting distortion) remains unresolved.

**Why we think so.** The mathematical model predicts that preserving correct answers and repeating wrong answers can cancel. Its effect and precision ranges are planning assumptions, not experimental findings. The retained audit documents missing historical costs and incomplete traces.

**What would prove it wrong.** The proposed match design fails admission if its computed minimum detectable effect exceeds 0.18 probability units under the registered dependence scenario. Matching alone cannot disprove execution-confounded accuracy.

**Disagreements.** One review judged the one-block accuracy design almost surely underpowered. The reviews also disagree on whether answer matching should be primary or secondary.

**Next.** Run the zero-GPU admission diagnostic: expected minutes, capped at one CPU-hour. We do not know yet whether fresh generation has adequate precision or fits its budget. No scientific claim changes, and the retired adoption explanation stays closed.

_Synthesis by codex, checked by claude — not approved by the faithfulness check (claude); read with care._

</details>

<details><summary><b>0044</b> · S3 hypotheses → S1 · T07 · brief</summary>

**What changed.** The natural-language proof thread now has nine competing explanations for where generation-side savings could come from, or why there might be none, instead of an open question with no mechanism.

**Question.** Why might a method that only changes how proofs are generated (stopping, restarting, budgets, training), with no judging at answer time, raise valid proofs per token, and what should we measure first?

**Result.** The explanations are: completions cut off by the token cap; an early route choice that locks in success or failure; errors that pile up step by step; wasted long thinking; harder problems simply producing longer attempts; few problems where some attempts succeed and others fail (which limits two-attempt reselection only); grading or cost-accounting artifacts; a grader that errs differently on long and short proofs; and wrong final answers.

**Why we think so.** Reasoning only, plus verified papers on other settings. There are no proof measurements on our own models.

**What would prove it wrong.** Each explanation has its own falsifier. For example, if our models have many mixed problems (average p(1−p) of at least 0.08), the "little room for reselection" explanation dies.

**Disagreements.** The reviewers differ on whether one model's restart criterion and capability ceiling are fatally flawed. Both are now restricted. Whether numerical thresholds can be set before calibration is unresolved.

**Next.** First, a zero-GPU audit of grader error by proof length on human-labelled proofs. Then a fresh screen of 8 attempts per problem on about 100 problems, graded offline with an adjudicated subsample. The budget target is about 4–8 GPU-hours, which is a guess; a 10-row dry run will measure it.

_Synthesis by claude, checked by codex — not approved by the faithfulness check (codex); read with care._

</details>

<details><summary><b>0043</b> · S3 hypotheses → S1 · T05 · brief</summary>

**What changed.** We separated RESTART’s recorded recovery of unfinished attempts from the shorter-answer successor, and retained encouraging descriptive frontier comparisons without treating them as confirmation.

**Question.** C-0100 asks whether RESTART improves accuracy per token beyond measured baselines on Euler and MathConstruct without answer-time checks.

**Result.** E-0100, the fresh Euler comparison, records +2.65 accuracy percentage points over one attempt for +3.75 thousand generated tokens across 170 problems and six cyclic seed rotations. RESTART is descriptively about 1.8 points above a matched-cost mixture of one attempt and agreement stopping, without an interval. Superiority over the complete baseline frontier remains unknown.

**Why we think so.** The policy and scoring records were inspected, but this is not a new audit. The shorter-attempt cutoff is already described in a verified paper. Mechanism explanations remain reasoning or pilot evidence.

**What would prove it wrong.** A properly matched, fully charged comparison could eliminate the apparent frontier advantage; audited traces could also overturn its proposed explanation.

**Disagreements.** The models differ on mechanism ranking, whether the third-attempt forecast is usable even as a lower bound, and whether existing records suffice.

**Next.** Design one bounded submission-and-cost diagnostic after checking record sufficiency: zero GPU-hours if existing fresh records suffice. We do not know the cost of missing generation yet; a dry run is the cheapest way to establish it.

_Synthesis by codex, checked by claude._

</details>

<details><summary><b>0041</b> · S3 hypotheses → S1 · T06 · brief</summary>

**What changed.** We separated shorter-output training into completion effects, accuracy-neutral compression, reward alignment, optimizer effects, and transfer to unseen families; no training benefit is established.

**Question.** C-0101 (label-free Qwen3-8B training on MathConstruct) asks whether training can reduce tokens while preserving accuracy on families excluded from training.

**Result.** Keep a fresh rollout screen, followed by adequately powered matched updates. Preserve both a finish-before-cap-only reward control and shuffled rewards. Add C-0103 (family-specific efficiency learning), because improvement on training families can coexist with accuracy loss on unseen families.

**Why we think so.** An audited historical experiment supports shorter-attempt discrimination on MathConstruct, but it used another model. Verified papers motivate compression and optimizer controls. The proposed mechanisms and transfer predictions remain reasoning only.

**What would prove it wrong.** Precise fresh measurements could eliminate residual reward alignment, show no removable redundancy, or show that apparent improvements disappear after grading and cost reconciliation. Successful unseen-family accuracy and token improvements would contradict the negative-transfer hypothesis.

**Disagreements.** The reviews disagree about the screen’s power. Historical variance does not yet certify the fresh design, and cap trends have no established replacement power calculation.

**Next.** Verify historical artifacts, freeze tool access and effect margins, and complete the proposed 10-row throughput dry run. One model estimates 2–4 GPU-hours for the later reward screen; that cost is unmeasured. We do not know yet whether the screen can discriminate the central mechanisms; endpoint-specific power calibration is the cheapest way to find out.

_Synthesis by codex, checked by claude._

</details>

<details><summary><b>0039</b> · S1 diagnose → S1 · brief</summary>

**What changed.** Both models’ proposals now separate an evaluation prerequisite from the fresh comparison needed to explain hinting, while launch readiness remains disputed.

**Question.** C-0085 (hinted versus fresh Euler attempts) asks whether hints change submission, preserve correct answers, rescue wrong ones, or only appear useful because evaluation and execution differ.

**Result.** The leading proposal compares fresh attempts, first-answer hints, and random-number hints under matched conditions. Reader replay remains preparation, not an independent mechanism experiment. No runnable registration or new scientific claim is issued.

**Why we think so.** Source inspection supports inconsistent submission requirements and omitted retry costs. Historical accuracy figures are descriptive, not validated full-cost results. The experimental decompositions are reasoning only.

**What would prove it wrong.** A sufficiently precise, validated matched contrast could reject execution-only confounding. Cancellation between rescue and preservation means a zero average would not establish that explanation. Failed accounting would invalidate the affected endpoint.

**Disagreements.** The reviews disagree about whether stored-seed variance can justify launching the fresh panel and whether the reader replay deserves standalone priority.

**Next.** Claude computes the zero-GPU admission analysis, freezes the control and reader definitions, and submits one short pilot contract for pre-flight. We do not know current throughput or adequate precision yet. The proposed fresh run has a speculative 6–12 GPU-hour estimate and a 16-GPU-hour cap. No experiment was queued; the directive to produce an executable pilot remains unmet.

_Synthesis by codex, checked by claude — not approved by the faithfulness check (claude); read with care._

</details>

<details><summary><b>0037</b> · S1 diagnose → S1 · brief</summary>

**What changed.** Both models’ matched Euler diagnostic is now expressed as one bounded calibration pilot with explicit baseline behavior, logging, and stopping rules.

**Question.** Does showing the first answer change a fresh attempt’s correctness through rescue or preservation, and can a larger comparison answer that precisely enough?

**Result.** E-0053 (proposed matched Euler calibration) uses 40 randomly selected problems and two shared first attempts per problem. It compares hinted and fresh continuations, measures complete baselines, and retains termination and answer-adoption descriptions. No experiment has run or been queued by this response.

**Why we think so.** This is design reasoning and source inspection, not a new empirical finding. E-0049 (the stored Euler acquisition diagnostic) cannot recover missing retry costs or censored outputs.

**What would prove it wrong.** Failed accounting fixtures would invalidate the instrument. Excessive cost or wide uncertainty would make the larger comparison impractical. A zero average alone would not establish execution confounding.

**Disagreements.** One review considered the calibration proposal sufficient progress; the other identified operational and inference gaps. The contract addresses operational details without claiming those scientific disagreements are resolved.

**Next.** Claude implements the pilot for one quick Codex pre-flight. The previous synthesis again registered no runnable experiment despite an available calibration proposal and the pilot-tier directive. This replacement estimates approximately 1–2 GPU-hours, uncertain, with a hard 16-GPU-hour cap. We do not know actual cost or precision yet; this calibration is the cheapest proposed check. Stopping without expansion is a plausible useful outcome.

_Synthesis by codex, checked by claude — not approved by the faithfulness check (claude); read with care._

</details>

<details><summary><b>0036</b> · S1 diagnose → S1 · T03 · brief</summary>

**What changed.** The confidence-reversal question now has a power check that can actually be computed before any GPU is used, because the logger's stored per-token values allow a content-only proxy once the token positions are confirmed.

**Question.** On Project Euler, do wrong attempts really sound more confident in their final message, or is that an artefact of how the logger built its statistic?

**Result.** Both models propose one staged pilot, which is not yet queued:
1. A one-hour CPU replay of the logger confirms which stored positions are formatting tokens rather than answer text.
2. The stored paired attempts (seeds 14 to 17) give the variance and the number of usable problems.
3. A minimum detectable effect (the smallest difference the panel would reliably notice) is computed and compared with a material effect. The material effect is the rate change worth 2 utility points.
4. Only if both checks pass is a fresh, fully logged panel of 2 or 4 attempts per problem generated. Its cap is 16 GPU-hours of compute including a timing run, not wall-clock hours.

**Why we think so.** The logger facts are read from the code. Everything else is reasoning only.

**What would prove it wrong.** If wrong answers' content-only confidence is clearly higher than right answers', the artefact story is wrong. An inconclusive result refutes nothing.

**Disagreements.** The models differed on whether near-chance results could retire the shortcut hypothesis. The answer is no: pilots change no claims, and opposite effects can cancel. Whether power suffices is still unknown; step 2 answers it.

**Next.** Steps 1 and 2 (about two CPU-hours), then the gate.

_Synthesis by claude, checked by codex — not approved by the faithfulness check (codex); read with care._

</details>

<a id="chapter-4"></a>
## Chapter 4: From incomplete records to matched Euler tests

_iterations 21–35_

**Chapter title.** From incomplete records to matched Euler tests

**In one paragraph.** These iterations sharpened the questions behind useful second attempts on Project Euler, but established no new method benefit. The main thread moved toward comparing fresh and hinted continuations under matched execution conditions. Parallel work refined confidence, answer-selection, and logging diagnostics; the latest main-thread proposal remains unqueued because baseline budgets, precision, and validation are unresolved.

**Learned.** E-0049 (the stored Euler acquisition diagnostic) cannot support its registered conclusions because retry costs and execution evidence are incomplete. Its endpoints are infeasible, not evidence that second attempts cannot help. Code review also found that an earlier confidence diagnostic used a finish-label filter the producer never writes, and that legacy final-message confidence can include structural tokens. These are implementation findings, not experimentally established explanations of model behavior. C-0083 (wrong attempts having higher final-message confidence) remains untested with adequate precision.

**Tried and dropped.** The broad “confident shortcut” explanation was separated into alternatives involving logging, response length, selection of completed attempts, execution conditions, and genuinely informative behavior. None is established. A selector diagnostic removed a stopping rule that could wrongly reject its hypothesis. Historical summaries were rejected as sufficient evidence for a causal hint benefit or a fully charged acquisition ceiling.

**Direction changes.** The main thread now favors fresh, fully logged generation over further reliance on incomplete historical records. Its proposed comparison shares a first attempt between fresh and hinted continuations, separates rescue of wrong answers from preservation of correct answers, and evaluates complete baseline procedures. This is design reasoning only.

**Open questions and next.** We do not know yet whether hint conditioning helps under matched conditions or whether confidence reversal survives content-only measurement. The cheapest next step is to finish trajectory budgets, endpoint-specific precision planning, and validation before generation. E-0050 (MathConstruct matching prerequisites), E-0051 (historical logging evidence), and E-0052 (Euler selector ceilings) remain listed as running without analyzed results here. The reinforcement-learning thread has not established a training benefit.

**Needs your attention.** Review recurring registration failures and syntheses applied despite failed faithfulness checks. E-0049 also needs an authoritative machine-readable withdrawal matching the executor’s infeasibility conclusion. These issues remain unresolved; agreement between models does not resolve them.

_Iterations 21–35 · written by codex from the checked briefs._

| # | Stage | What changed | → Next | Outcome |
|---|---|---|---|---|
| [0035](../iterations/0035-S1/) ⚠ | S1 diagnose | Both models converged on a matched Euler diagnostic, while review clarified that raw hint effects must be separated from complete baseline behavior and that execution readiness remains unresolved. | S1 | +C-0100,C-0101,C-0102; 1 synthesis rejected |
| [0034](../iterations/0034-T03-S3/) ⚠ | S3 hypotheses · T03 | The confident-shortcut puzzle on Project Euler is now framed as eight competing explanations with explicit predictions, instead of one untested story. | S1 | +C-0089,C-0090,C-0091,C-0092,C-0093,C-0094; 1 synthesis rejected |
| [0033](../iterations/0033-S3/) | S3 hypotheses | The Euler gap now has distinct explanations with clearer tests, but no new mechanism is established. | S1 | +C-0088 |
| [0032](../iterations/0032-S2/) ⚠ | S2 find problems | No new evidence. The open questions about Euler second attempts are now sharper: hinted second attempts are a separate question, fresh resampling is another, and a correction formula now covers grading and cost errors. | S3 | +C-0085,C-0086,C-0087; 1 synthesis rejected |
| [0031](../iterations/0031-T03-S1/) ⚠ | S1 diagnose · T03 | We separated a test of confidence measurement from a test of joint behavioural signals, without obtaining new behavioural evidence. | S3 | 1 synthesis rejected |
| [0026](../iterations/0026-T03-S1/) ⚠ | S1 diagnose · T03 | Nothing new is known about the model's behaviour yet. We found that the earlier test design would have discarded every stored attempt (it filtered on a finish label the code never writes), and we now know which confidence quantities stored data can and cannot supply. | S1 | 1 synthesis rejected |
| [0023](../iterations/0023-T04-S1/) | S1 diagnose · T04 | We narrowed the provenance question from replaying stored code to checking whether original paired logging evidence can identify historical information loss. | S7 | prereg E-0051 |
| [0022](../iterations/0022-T03-S1/) ⚠ | S1 diagnose · T03 | The "confident shortcut" idea was split in two: the tool-call half stays unresolved, and the confidence half shrinks to one narrow claim. That claim is that the final message of a wrong attempt is written with more confidence than that of the right one. Whole-trace confidence already favours the right attempt within Euler pairs. | S1 | +C-0082,C-0083,C-0084; 1 synthesis rejected |
| [0021](../iterations/0021-T02-S1/) ⚠ | S1 diagnose · T02 | The proposed Euler diagnostic now separates confidence ranking from answer fallback and removes a stopping rule that could wrongly reject the hypothesis. | S7 | prereg E-0052; 1 synthesis rejected |

<details><summary><b>0035</b> · S1 diagnose → S1 · brief</summary>

**What changed.** Both models converged on a matched Euler diagnostic, while review clarified that raw hint effects must be separated from complete baseline behavior and that execution readiness remains unresolved.

**Question.** Does showing a first answer change a second attempt’s correctness when execution conditions are matched, and does any difference come from rescuing wrong answers or preserving correct ones?

**Result.** The leading proposal shares each first attempt between fresh and hinted continuations, retains full logs, and measures complete baselines on accuracy and tokens. No experiment was run or queued.

**Why we think so.** This is design reasoning, not a new empirical finding. The execution and audit records for E-0049 (the stored Euler acquisition diagnostic) show that missing retry costs and censored outputs prevent its registered conclusions.

**What would prove it wrong.** A precise, validated zero contrast would undermine a meaningful hint-conditioning effect. A surviving matched difference would contradict pure execution confounding.

**Disagreements.** The models differ on one versus four first attempts per problem and on including additional diagnostics. The reviews disagree about readiness; the proposed power and cost estimates remain assumptions.

**Next.** Claude should complete the trajectory budget, endpoint-specific precision planning, and validation contract. Paper planning requires zero generation GPU-hours. We do not know the complete generation cost yet; the cheapest next check is to budget all baseline branches before considering a bounded throughput calibration.

_Synthesis by codex, checked by claude — not approved by the faithfulness check (claude); read with care._

</details>

<details><summary><b>0034</b> · S3 hypotheses → S1 · T03 · brief</summary>

**What changed.** The confident-shortcut puzzle on Project Euler is now framed as eight competing explanations with explicit predictions, instead of one untested story.

**Question.** On Euler, why do tool-call counts and response length pick the correct attempt only about half the time (the audited E-0040 trace diagnostic), and is the stored final-message confidence really higher on wrong attempts (C-0083, never tested with enough power)?

**Result.** The leading alternatives to a hidden "shortcut mode" (C-0053) are:
- a logging artefact in the old confidence statistic, which includes formatting tokens and is rounded;
- a length artefact in minimum-window confidence;
- a selection effect from keeping only attempts that finished and submitted an answer;
- no information at all;
- different solution routes per problem;
- differences in execution state;
- separate call and confidence signals.

Grader errors are a prerequisite check.

**Why we think so.** Reasoning only. No explanation has experimental support.

**What would prove it wrong.**
- A content-only confidence reversal kills the pure-logging account. It does not kill a partial logging contribution.
- A precise equivalence result on the paired old-versus-content ranking contrast excludes a material logging effect on ranking.
- A near-zero call–confidence covariance cannot rule out a weak shortcut mixture unless strength bounds are fixed first.

**Disagreements.** One model thinks a five-attempt logging check could kill the logging explanation; the other does not. The two models also differ on how plausible the shortcut mode is.

**Next.** First read the logger code (CPU only). Then run one fresh, fully logged two-attempt Euler run that compares old versus content-only confidence, minimum-window strata, and the call rate with and without the finish filter. It is budgeted at up to about 8 GPU-hours, which is not a measured figure, and it can detect only large effects (about 22 percentage points in the worst case).

_Synthesis by claude, checked by codex — not approved by the faithfulness check (codex); read with care._

</details>

<details><summary><b>0033</b> · S3 hypotheses → S1 · brief</summary>

**What changed.** The Euler gap now has distinct explanations with clearer tests, but no new mechanism is established.

**Question.** Why does hindsight suggest useful second attempts while reliable acquisition gains remain elusive, and why do hinted attempts appear different from fresh resampling?

**Result.** Keep information timing, failure-associated rescue, grading and cost distortion, execution confounding, and protection of correct first answers separate. Precision is an additional concern. The agreement baseline can purchase a third attempt, so a two-attempt selection formula cannot explain its reported result.

**Why we think so.** The mechanism comparisons are reasoning only. E-0049, the stored Euler acquisition diagnostic, was withdrawn for its registered endpoints. Its historical single-seed hinted comparison reports about +7.6 accuracy percentage points but only +0.8 utility units over one attempt; omitted costs and unmatched execution prevent a causal conclusion.

**What would prove it wrong.** Matched generation could remove the hinted difference. Corrected headroom could fall below 2 utility units, or a valid decision using only first-attempt information could achieve at least 2 units.

**Disagreements.** The models differ on stored versus fresh measurement priority and on whether submission conversion is distinct from a retired hint-adoption explanation.

**Next.** Prepare a matched, fully logged panel with explicit hinted and fresh conditions. Availability and precision preparation use zero generation GPU-hours; fresh-run cost remains unknown. The cheapest cost check is executor review of throughput and endpoint-specific variance.

_Synthesis by codex, checked by claude._

</details>

<details><summary><b>0032</b> · S2 find problems → S3 · brief</summary>

**What changed.** No new evidence. The open questions about Euler second attempts are now sharper: hinted second attempts are a separate question, fresh resampling is another, and a correction formula now covers grading and cost errors.

**Question.** What problems explain why priced hindsight headroom exists, while no measured way of buying a second attempt beats a single attempt on the utility score (100 × accuracy minus 0.5 × thousands of tokens)?

**Result.** One model raised an anomaly on the 170 Euler problems. Hint-conditioned second attempts (Progressive-Hint Prompting) recorded 59.4% against 51.8% for one attempt on the same seed. The utility advantage is only about +0.8, and that figure is an unaudited comparison of recorded costs. Fresh resampling with a selector recorded 54.8% over six rotations, so the two comparisons do not share provenance. The other model formalized three questions: whether useful information arrives too late, whether failed attempts are more recoverable, and an exact formula for how grading and cost errors bias the comparisons.

**Why we think so.** Reasoning only, on stored rows that are not audited. The stored Euler diagnostic's endpoints were withdrawn as infeasible.

**What would prove it wrong.** The hint anomaly disappears if matched budgets and graders remove it, or if keeping the first answer accounts for it.

**Disagreements.** One reviewer says keeping the first answer could explain the hint gain, and that still has to be tested. The models also rank differently: the hint question first, or accounting validity first.

**Next.** Zero-GPU checks on the stored rows: a breakdown by finish reason and submission, the share of final answers that kept the first answer, a count of pairs where exactly one attempt is correct, and a power calculation for each endpoint. A few hours of CPU, then possibly about 3–8 GPU-hours of fresh, fully logged generation.

_Synthesis by claude, checked by codex — not approved by the faithfulness check (codex); read with care._

</details>

<details><summary><b>0031</b> · S1 diagnose → S3 · T03 · brief</summary>

**What changed.** We separated a test of confidence measurement from a test of joint behavioural signals, without obtaining new behavioural evidence.

**Question.** Does C-0053, the latent confident-shortcut hypothesis, explain wrong Euler attempts with fewer tool calls and higher confidence, or does the confidence signal partly reflect logging?

**Result.** Both models propose fresh independent attempts with complete token logging. The shared design compares legacy confidence, retained final-message content confidence, and whole-trace confidence. A conditional calls–confidence association remains useful to investigate, but cannot uniquely identify a shortcut mode.

**Why we think so.** The support is code inspection reported by the reviewers and mathematical reasoning, not an audited behavioural experiment. Structural-token contamination has an exact decomposition; its actual effect is still unknown.

**What would prove it wrong.** A properly powered content-confidence comparison could contradict a specified reversal prediction. Logging failure would make the test infeasible; wide intervals would leave it imprecise.

**Disagreements.** The reviewers disagree about prioritizing measurement decomposition or conditional correlation. They also leave unresolved whether to generate two attempts across Euler or eight on a historically selected subset.

**Next.** Complete the execution specification and endpoint-specific power assessment. We do not know yet whether either panel is adequately powered. The cheapest next check is a zero-GPU specification and variance-source review. Proposed generation allocations range from up to 8 GPU-hours to a separate 14 GPU-hour cap; neither is approved for launch. No runnable preregistration or claim promotion is emitted.

_Synthesis by codex, checked by claude — not approved by the faithfulness check (claude); read with care._

</details>

<details><summary><b>0026</b> · S1 diagnose → S1 · T03 · brief</summary>

**What changed.** Nothing new is known about the model's behaviour yet. We found that the earlier test design would have discarded every stored attempt (it filtered on a finish label the code never writes), and we now know which confidence quantities stored data can and cannot supply.

**Question.** Can stored Euler attempts measure the claim C-0083: when two attempts at the same problem disagree on correctness, is the wrong one written with higher final-message confidence?

**Result.** We propose a zero-GPU check, at most 3 CPU-hours. It counts, with stated denominators, how many attempts carry the stored final-message confidence values, and it tests the analysis code on synthetic examples. Only if enough problems qualify (at least 20) does it compare the within-pair rate with and without the first stored value. The within-pair rate is how often the less confident attempt is the right one, out of pairs with exactly one right answer. The first stored value may be a formatting token that inflates confidence for short messages.

**Why we think so.** Code reading, checked by both reviewers. Nothing has been measured on stored rows, and in this session the input files could not be found.

**What would prove it wrong.** Stored rows in which the confidence values are missing for most pairs would make the claim untestable on these data. That would be "infeasible", not "false".

**Disagreements.** One reviewer wanted the comparison with and without the first value done now. The candidate and the other reviewer wanted it kept for later. It is included only as a description, because with about 50 problems it can detect only changes of roughly 39 percentage points or more.

**Next.** Run the check. If the files are missing, a small regeneration with full token logging (a few GPU-hours) is the only route.

_Synthesis by claude, checked by codex — not approved by the faithfulness check (codex); read with care._

</details>

<details><summary><b>0023</b> · S1 diagnose → S7 · T04 · brief</summary>

**What changed.** We narrowed the provenance question from replaying stored code to checking whether original paired logging evidence can identify historical information loss.

**Question.** Does C-0050 (stored prefixes hiding printed-answer support) occur in the historical Euler attempts, and could that affect how we interpret provenance?

**Result.** First run a bounded check for original longer responses and usable pre-cut provenance fields. Compare them with stored prefixes only when execution identity and matching rules are established. Missing evidence remains unknown.

**Why we think so.** The candidates and reviews report code that stores only the first 300 response characters. That supports the mechanism’s possibility, not its measured frequency. The proposed comparison and its safeguards are reasoning only; no new experiment was run.

**What would prove it wrong.** Complete authenticated coverage with no missed support would reject the storage-loss explanation for that finite panel. A failed matcher or linkage control would invalidate the comparison itself.

**Disagreements.** The models and reviews differ over whether replay controls can authenticate unseen historical output and whether an existing pre-cut provenance flag is directly comparable.

**Next.** Claude performs the zero-GPU evidence check, capped at one CPU-hour and two elapsed hours. We do not know yet whether suitable historical records exist; the bounded search is the cheapest check. If they are unavailable, separately design fresh paired logging. No claims are promoted.

_Synthesis by codex, checked by claude._

</details>

<details><summary><b>0022</b> · S1 diagnose → S1 · T03 · brief</summary>

**What changed.** The "confident shortcut" idea was split in two: the tool-call half stays unresolved, and the confidence half shrinks to one narrow claim. That claim is that the final message of a wrong attempt is written with more confidence than that of the right one. Whole-trace confidence already favours the right attempt within Euler pairs.

**Question.** Within two attempts at the same Euler problem where exactly one is right, does the model's confidence in its final message point to the wrong one?

**Result.** We propose one zero-GPU diagnostic (E-0052) on stored Euler pairs from seeds 14/15 and 16/17: 24 and 27 one-right pairs, chance rate 0.5. It runs in steps:
- check that the stored final-message probabilities are complete and line up with the answer text;
- audit the grading;
- compute the smallest detectable effect;
- only if that is at most 0.20, measure how often lower final-message confidence picks the right attempt.

**Why we think so.** The support is stored observations only, without intervals. Pooled across 340 attempts, final-answer probabilities favour wrong attempts (area under the ROC curve 0.38–0.44, chance 0.5). Within pairs, tail confidence favours the right attempt (0.79 and 0.70). The window-minimum confidence, the lowest average confidence over any 1,024-token stretch, went 0.33 and then 0.59, so it is not stable. Why any reversal happens is unknown.

**What would prove it wrong.** A rate with its interval at or below 0.5, after both gates pass.

**Disagreements.** One model tests on a small joint panel and the other on the large earlier data; one reviewer favoured each. Whether longer traces mechanically lower the window minimum can only be described, not tested, without per-token data.

**Next.** About 6 CPU-hours, 0 GPU-hours. The test of the tool-call half on the earlier, larger data comes after.

_Synthesis by claude, checked by codex — not approved by the faithfulness check (codex); read with care._

</details>

<details><summary><b>0021</b> · S1 diagnose → S7 · T02 · brief</summary>

**What changed.** The proposed Euler diagnostic now separates confidence ranking from answer fallback and removes a stopping rule that could wrongly reject the hypothesis.

**Question.** C-0060 (the selector-limited acquisition hypothesis) asks whether buying a second attempt offers more than 2.0 utility units over keeping the first with the historical confidence selector, but less than 2.0 with the shorter-attempt selector.

**Result.** Both models favor comparing stored attempts first. The merged design preserves the historical selectors, audits every selector disagreement plus shared-decision samples, and reports accuracy, tokens, and utility. It makes no claim-status changes.

**Why we think so.** The implementation distinction is supported by the candidates’ code review and both reviews. The decomposition is mathematical reasoning. Historical performance figures are unaudited; they do not establish either partition ceiling.

**What would prove it wrong.** After valid evaluation and calibrated inference, an upper confidence-selector ceiling bound below 2.0 utility units would contradict the hypothesis. A lower shorter-selector ceiling bound above 2.0 would also contradict its joint prediction.

**Disagreements.** One model expects purchase cost to erase the selector advantage. The other leaves that question open and identifies answer fallback as a competing explanation.

**Next.** Claude performs bounded stored-record preparation and the diagnostic: zero GPU-hours, capped at four CPU-hours and four person-hours. We do not yet know whether complete costs and sufficient precision are available; the inventory and calibration preparation are the cheapest checks.

_Synthesis by codex, checked by claude._

</details>

<a id="chapter-3"></a>
## Chapter 3: Splitting the project into four parallel threads

_iterations 16–20_

**Chapter title.** Splitting the project into four parallel threads

**In one paragraph.** At iteration 15 the main Euler diagnostic (E-0048, which asks whether first attempts that fail are worth a second attempt) had stopped during synthetic checks. In these iterations the main thread specified a repair, E-0049. It first checks, without reading correctness labels, whether each measurement could be informative, and only then computes it. The work then split into four threads. Part B (reinforcement-learning training) looked at the only label-free reward signal seen so far: on 276 stored MathConstruct problems, the shorter of two attempts was correct 66% of the time against a 50% chance baseline. The other three threads are a selector-limited Euler acquisition hypothesis (C-0060), a "confident shortcut" hypothesis about wrong attempts (C-0053), and a hypothesis that stored logs hide execution evidence (C-0050). Every thread so far has produced plans and zero-GPU checks, not results. E-0050, E-0051 and E-0052 are running now.

**Learned.** No new scientific claim has been established. Code review in several threads found information-losing behaviour in the analysis tools, which is support from code reading only. The old MathConstruct loader silently overwrote duplicate rows and turned missing token counts into zero. Euler logs keep only the first 300 characters of each response. An earlier test design would have discarded every stored attempt because it filtered on a finish label the code never writes. Stored observations without intervals suggest a pattern. Pooled across 340 Euler attempts, final-answer confidence favours wrong attempts. Within pairs at the same problem, whole-trace confidence favours the right one. This led to the narrow claim C-0083: the wrong attempt's final message is written with more confidence.

**Tried and dropped.** The broad "confident shortcut" idea was split. The confidence half was narrowed to C-0083, and the tool-call half was left unresolved. A stopping rule in the C-0060 design was removed because it could wrongly reject the hypothesis. Part B narrowed from five hypotheses to one test.

**Direction changes.** The project moved from one main line to parallel threads, each with zero-GPU checks of feasibility and metadata before any correctness test.

**Open questions and next.** We don't know yet:
- whether the shortness signal survives matching on how attempts ended;
- whether the stored final-message confidence values are complete enough (at least 20 problems) to test C-0083;
- whether original, longer Euler logs exist;
- whether any Euler opportunity exceeds 2 utility units over keeping the first attempt.

The running checks will answer the first three. Each costs at most a few CPU-hours.

**Needs your attention.** Three syntheses in this period failed the faithfulness check (iterations 16, 18 and 26) and should be read with care. In one session the input files for the confidence test could not be found. If they are missing, regenerating them with full token logging (a few GPU-hours) is the only route, and that would need your approval.

_Iterations 16–20 · written by claude from the checked briefs._

| # | Stage | What changed | → Next | Outcome |
|---|---|---|---|---|
| [0020](../iterations/0020-S7/) ⚠ | S7 run experiment | – | S2 | – |
| [0019](../iterations/0019-T01-S1/) | S1 diagnose · T01 | Both models agree on a bounded metadata check, while the matched correctness test remains disputed and no new scientific result is established. | S7 | prereg E-0050 |
| [0018](../iterations/0018-T01-S1/) ⚠ | S1 diagnose · T01 | Nothing has been measured yet. The plan narrowed from five hypotheses at once to one fully specified, zero-GPU test of the only label-free reward signal we have seen so far. | S1 | +C-0080,C-0081; 1 synthesis rejected |
| [0017](../iterations/0017-S1/) ⚠ | S1 diagnose | We separated whether Euler’s opportunity can be identified from whether it can be estimated precisely; no new experiment result changed a scientific claim. | S7 | prereg E-0049; 1 synthesis rejected |
| [0016](../iterations/0016-S1/) ⚠ | S1 diagnose | Nothing new about Euler. The stopped failure-partition diagnostic, E-0048, is now matched by a fully specified repair, E-0049 (proposed, not yet run), which checks separately whether each measurement can be informative before computing it. | S1 | +C-0079; 1 synthesis rejected |

<details><summary><b>0019</b> · S1 diagnose → S7 · T01 · brief</summary>

**What changed.** Both models agree on a bounded metadata check, while the matched correctness test remains disputed and no new scientific result is established.

**Question.** Can stored MathConstruct attempts support a fair test of whether shorter answers remain more often correct after matching how attempts ended?

**Result.** The immediate registration addresses C-0080 (availability of matching metadata). It checks identity, generated length, termination, execution conditions and session lineage, then constructs candidate pairs without consulting correctness. A successful check establishes prerequisites only.

**Why we think so.** Both candidates and reviews identify information-losing behavior in the existing reader. This is code-review evidence, not evidence that the underlying records contain those defects. We do not know yet whether the necessary metadata survive; the cheapest check is the proposed inventory.

**What would prove it wrong.** A completed inventory showing that required metadata cannot be recovered would rule out the strict matched comparison on those records.

**Disagreements.** One model favors immediately continuing into the correctness test. The other favors stopping after metadata inspection. The reviews disagree about whether unresolved label bounds and gradient-model assumptions are fatal or repairable.

**Next.** Claude implements the census under a fresh experiment identifier after review: zero GPU-hours and at most two hours of execution. Preserve the matched test, Euler reward screen and gradient decomposition as follow-ups requiring their own completed specifications.

_Synthesis by codex, checked by claude._

</details>

<details><summary><b>0018</b> · S1 diagnose → S1 · T01 · brief</summary>

**What changed.** Nothing has been measured yet. The plan narrowed from five hypotheses at once to one fully specified, zero-GPU test of the only label-free reward signal we have seen so far.

**Question.** On stored MathConstruct attempts, is the shorter of two attempts still correct more often than chance once the two are matched on how they ended (finish reason, truncation, execution conditions)? Or is the earlier signal explained by termination?

**Result.** E-0040 (the stored-attempt trace-discrimination experiment) found that the shorter attempt was correct 66% of the time against a 50% chance baseline. This was within pairs with exactly one correct attempt, on 276 problems × 12 stored inference seeds of one recipe. The seeds are not independent training runs. We registered a test that re-checks that rate on termination-matched pairs, with every label in the matched pool re-validated against the problem statement (up to 600 attempts), worst-case bounds for unchecked labels, and a new loader. The old loader silently overwrote duplicate rows and turned missing token counts into zero.

**Why we think so.** Reasoning only. The 66% figure comes from an audited experiment, but only under recorded labels and without termination matching.

**What would prove it wrong.** A validated matched interval lying wholly on one side of 50% refutes "termination explains shortness". An interval containing 50% is imprecise, not support.

**Disagreements.** One model wants to also measure a majority-vote reward (the label-free reward used by test-time reinforcement learning (TTRL), which rewards agreement with the most common answer) and reward–correctness covariance now. The other defers them. Both models treat the majority-vote reward as ill-defined on construction problems.

**Next.** We don't know yet whether the stored rows contain enough matched pairs, or whether the test has enough statistical power. The cheapest check is the field census plus the blind power gate: under 2 CPU-hours, 0 GPU-hours. Validation by Claude takes up to 12 hours on top.

_Synthesis by claude, checked by codex — not approved by the faithfulness check (codex); read with care._

</details>

<details><summary><b>0017</b> · S1 diagnose → S7 · brief</summary>

**What changed.** We separated whether Euler’s opportunity can be identified from whether it can be estimated precisely; no new experiment result changed a scientific claim.

**Question.** Can stored attempts on 170 Project Euler problems, with six seeds each, reveal useful second attempts when answering with no external checker or self-built test?

**Result.** The proposed diagnostic bounds the acquisition ceiling: the best average utility gain from buying a second attempt when purchasing depends only on whether the first attempt failed, then keeping the shorter answer. The failure group contains first attempts with timeout, truncation, code error, or no parsable final answer. Utility is U = 100*accuracy − 0.5*thousands of tokens. The 2-unit threshold is measured against keeping the first attempt, historically 51.5% accuracy at 10.50 thousand tokens.

**Why we think so.** An audited experiment established that the previous diagnostic stopped during calibration. The replacement’s justification is reasoning only; we do not know Euler’s ceiling or precision yet.

**What would prove it wrong.** Validated finite-panel bounds below 2 units would exclude useful opportunity on these stored attempts; population conclusions require a powered test.

**Disagreements.** Whether to trust unaudited grades and whether to retire Euler after inconclusive preparation remain disputed.

**Next.** Cap preparation at zero GPU-hours, four CPU-hours, and four validation hours. The fallback, on 276 stored MathConstruct problems, measures retrospective value added by knowing whether attempt two is shorter, beyond first-attempt length and finish status, under the same payoff.

_Synthesis by codex, checked by claude._

</details>

<details><summary><b>0016</b> · S1 diagnose → S1 · brief</summary>

**What changed.** Nothing new about Euler. The stopped failure-partition diagnostic, E-0048, is now matched by a fully specified repair, E-0049 (proposed, not yet run), which checks separately whether each measurement can be informative before computing it.

**Question.** Can we test whether Euler first attempts that end in a process failure (timeout, truncation, code error, no parsable answer) are worth a fresh second attempt?

**Result.** E-0049 computes two quantities:
- the "partition ceiling", the best gain over keeping the first attempt available to an oracle that knows whether to retry after failures and after normal answers;
- the "rescue-rate difference", how much more often a retry is correct after a failure than after a wrong answer that was submitted normally.

A count of failures that reads no correctness labels, plus planning simulations, decides only whether each quantity is worth computing. They never change a claim. Whether real Euler data is informative remains unknown.

**Why we think so.** Reasoning only, plus synthetic calibration: in E-0048's simulations a real 3-unit ceiling was detected only 6.8% of the time when 5% of attempts fail.

**What would prove it wrong.** A ceiling upper limit below 2 utility units, or a rescue difference confined to ±5 percentage points.

**Disagreements.** One model preferred keeping the original design; the other wanted an early feasibility check. Both are kept, the check as preparation only.

**Next.** Run E-0049: 0 GPU-hours, at most 4 CPU-hours and 4 hours of auditing.

_Synthesis by claude, checked by codex — not approved by the faithfulness check (codex); read with care._

</details>

<a id="chapter-2"></a>
## Chapter 2: Iterations 11–15

_iterations 11–15_

**From answer selection to training rewards.**

**In one paragraph.** These iterations narrowed the unexplained Project Euler opportunity to a diagnostic of whether observable failures identify worthwhile second attempts in the standard setting without an answer-time checker. The diagnostic stopped during synthetic instrument checks; no Euler data were tested. Part B, reinforcement-learning training, now has explicit hypotheses and a proposed stored-attempt diagnostic, but no training benefit has been established.

**Learned.** Audited E-0047 (the stored token-gate evaluation) supports failure of the tested gate on Euler, not failure of every possible buying rule. Audited E-0048 (synthetic checks for the failure-based acquisition diagnostic) showed that rare failure groups can make the rescue-rate confidence interval undefined. This is evidence about the measurement procedure, not about Euler performance. For Part B, C-0071 (correctness-aligned reward transfer) identifies the missing bridge: a reward that selects better stored answers need not produce beneficial model updates. That bridge remains reasoning only.

**Tried and dropped.** The proposed Euler diagnostic was narrowed to observable failure versus normal submission; learned-gate power and confidence-selection experiments were deferred. Its synthetic check retained the stop rule when the interval procedure failed. The training synthesis also rejected treating stored selection accuracy as a universal learning law or as sufficient evidence that a training comparison would be adequately powered. These were rejected inferences, not experimentally falsified training methods.

**Direction changes.** The project now maintains both inference-time methods and reinforcement-learning training. The immediate training priority is validating candidate rewards before spending resources on training. Shared-parameter interference remains a hypothesis, with its diagnostic deferred.

**Open questions and next.** We do not know yet whether observable failures identify useful Euler retries or whether trace-derived rewards improve training. The Euler diagnostic needs an interval procedure that remains defined for rare groups. For training, Claude should perform one frozen stored-row reward-validity census, reviewed by Codex, checking record eligibility, termination effects, correctness labels, answer agreement, and token accounting. This needs no new GPU-hours if qualifying records exist; CPU and labeling costs remain unknown. Training requires a separate resource check and power calculation that includes variation across independent training runs.

**Needs your attention.** The iteration-12 explanation synthesis failed its faithfulness check and should be read cautiously. No new blocking PI decision is identified in the subsequent checked briefs.

_Iterations 11–15 · written by codex from the checked briefs._

| # | Stage | What changed | → Next | Outcome |
|---|---|---|---|---|
| [0015](../iterations/0015-T01-S3/) | S3 hypotheses · T01 | The proposed connection between offline reward quality and learning is now separated into testable mechanisms, with no training benefit established. | S1 | +C-0071,C-0072,C-0073,C-0074,C-0075,C-0076,C-0077,C-0078; parked C-0074 |
| [0014](../iterations/0014-S7/) ⚠ | S7 run experiment | A fix round for the Euler failure diagnostic's instrument check. Nothing was run on Euler data. | S1 | +C-0070; E-0048 audit pass (1 fix) |
| [0013](../iterations/0013-S1/) ⚠ | S1 diagnose | Both models’ proposals are reduced to one bounded diagnostic of whether observable failures identify worthwhile second attempts; no new result has been established. | S7 | prereg E-0048; 1 synthesis rejected |
| [0012](../iterations/0012-S3/) ⚠ | S3 hypotheses | The unexplained Euler gap now has seven competing explanations that can coexist, and the measurement that would have leaked answer correctness into the buying decision has been repaired. | S1 | +C-0059,C-0060,C-0061; 1 synthesis rejected |
| [0011](../iterations/0011-S2/) | S2 find problems | Euler’s failed token gate is now separated from the broader question of whether useful information exists before purchasing another attempt. | S3 | +C-0058 |

<details><summary><b>0015</b> · S3 hypotheses → S1 · T01 · brief</summary>

**What changed.** The proposed connection between offline reward quality and learning is now separated into testable mechanisms, with no training benefit established.

**Question.** Can label-free reinforcement learning improve mathematical computation when rewards use only problems, attempts, and traces?

**Result.** C-0070 (the open no-check training problem) remains open. The leading scientific hypothesis is C-0071 (correctness-aligned reward transfer), but validation comes first: a reward that selects better stored attempts need not produce beneficial parameter updates.

**Why we think so.** An audited stored-attempt experiment supports shorter-answer discrimination on a restricted MathConstruct population. Training transfer, wrong-mode reinforcement, termination effects, and interference remain reasoning-based hypotheses. Verified literature supports majority-derived training as a baseline and reports frequent-wrong-answer risks.

**What would prove it wrong.** Validated reward information disappearing after termination matching would reject the information premise. Nonpositive correctness-gradient alignment would reject the proposed local transfer mechanism.

**Disagreements.** One model treats stored attempts as sufficient to decide training power; the other requires variance for the actual trained-versus-untrained endpoint. The synthesis retains the diagnostic without an automatic training gate.

**Next.** Claude should perform one frozen stored-row reward-validity census, reviewed by Codex. It needs zero new GPU-hours if the records qualify; CPU and labeling costs are unknown. We do not know yet whether training is affordable or adequately powered. The cheapest next checks are record eligibility, endpoint specification, and then a separately costed resource dry run.

_Synthesis by codex, checked by claude._

</details>

<details><summary><b>0014</b> · S7 run experiment → S1 · brief</summary>

**What was run.** A fix round for the Euler failure diagnostic's instrument check. Nothing was run on Euler data.

**Result.** The rescue-rate interval fails because of rare groups, not because it is too narrow. When only 5% of first attempts fail, about 42% of simulated panels cannot form the interval at all. When it can be formed, it covers 95–96% of the time.

**Checks.** All command logs and the wrapper are now in the experiment folder. The stop rule was kept.

**Caveats.** The next design needs an interval that stays defined when a group is rare, plus the analysis-path fixes the auditor listed.

_E-0048 executed by claude. Codex audit: PASSED after 2 round(s); compute 0 GPU-h (self_reported). Interpretation happens in S8._

</details>

<details><summary><b>0013</b> · S1 diagnose → S7 · brief</summary>

**What changed.** Both models’ proposals are reduced to one bounded diagnostic of whether observable failures identify worthwhile second attempts; no new result has been established.

**Question.** On the Project Euler problem set’s 170 problems, do process failures reveal when another attempt is worth buying without an answer-time checker? Utility units mean U = 100 × accuracy − 0.5 × thousands of tokens, with every stage charged.

**Result.** The proposed diagnostic uses stored seeds 1–6, a fixed failure-versus-normal-submission grouping, and an audit capped at 40 answer pairs. It measures acquisition opportunity and rescue rates. Learned-gate power and confidence-selection experiments are deferred.

**Why we think so.** Both models favor this diagnostic, but that agreement is not evidence. The proposal rests on mathematical accounting and review. Historical hindsight gains still depend on recorded grades and tokens.

**What would prove it wrong.** A validated, sufficiently precise upper bound below 2.0 utility units would rule out useful acquisition through this grouping. Missing records would instead make the test infeasible.

**Disagreements.** The models differ on grouping detail and confidence-panel regeneration. Neither supplied the required reinforcement-learning diagnostic.

**Next.** Claude implements and runs the registered preparation: zero GPU-hours, capped at four CPU-hours and four person-hours of auditing. We do not know the numerical detectable effect yet; computing it from eligible stored records is the cheapest next check.

_Synthesis by codex, checked by claude._

</details>

<details><summary><b>0012</b> · S3 hypotheses → S1 · brief</summary>

**What changed.** The unexplained Euler gap now has seven competing explanations that can coexist, and the measurement that would have leaked answer correctness into the buying decision has been repaired.

**Question.** In hindsight, buying a second attempt only when it pays gives 55.5% accuracy at 10.9 thousand tokens, against 51.5% at 10.5 thousand for one attempt. Why does the evaluated token-count gate fall back to one attempt? These figures use recorded grades and recorded tokens. They still need validation and full-cost reconciliation.

**Result.** The seven candidate explanations:
- useful information arrives only after buying;
- keeping the shorter answer is a poor selector;
- independent attempts rarely disagree usefully;
- process failures such as timeouts may be easier to rescue than submitted wrong answers;
- grading or cost errors inflate the gap;
- confidence signals may reflect execution state;
- 170 problems may be too few.

**Why we think so.** Reasoning only. The gate's failure comes from an audited experiment. Confidence-selector numbers come from unaudited early records.

**What would prove it wrong.** For each grouping of first attempts by observable features, a ceiling clearly above or below 2 utility points supports or rejects that explanation, but only for that grouping.

**Disagreements.** The two models differ on whether to start with the stored seeds 1–6 failure-kind grouping or with the confidence selector on seeds 16/17, and on whether auditing must come first.

**Next.** Check record eligibility, reconcile costs, and compute power for each endpoint. This needs no GPU time if the stored records qualify. CPU runtime is unverified.

_Synthesis by claude, checked by codex — not approved by the faithfulness check (codex); read with care._

</details>

<details><summary><b>0011</b> · S2 find problems → S3 · brief</summary>

**What changed.** Euler’s failed token gate is now separated from the broader question of whether useful information exists before purchasing another attempt.

**Question.** Can the apparent hindsight opportunity support a practical method in the standard no-check setting?

**Result.** Retain three questions: whether first-attempt information predicts worthwhile acquisition, whether grading or omitted costs inflate the opportunity, and whether hinted continuations generate better candidates or mainly change answer adoption.

**Why we think so.** E-0047 (the stored token-gate evaluation) supports failure of that restricted gate on Euler, not failure of all possible gates. Earlier confidence records suggest useful terminal discrimination but are not newly audited evidence. The information-timing distinction is reasoning only; verified literature establishes close prior art, not novelty.

**What would prove it wrong.** A validated acquisition rule that captures useful gains would weaken the timing explanation. Corrected accounting that removes the opportunity would remove the proposed target. We do not know yet which outcome holds.

**Disagreements.** The reviews disagree about whether an independence-null diagnostic is informative and about the MathConstruct discordance payoff. Neither disputed conclusion is accepted.

**Next.** Claude should first resolve the small accounting checks and inspect eligibility, costs and power for one restricted Euler acquisition diagnostic. These initial checks require an estimated zero GPU-hours; review and CPU time remain unverified. No new generation is justified until numerical power is established.

_Synthesis by codex, checked by claude._

</details>

<a id="chapter-1"></a>
## Chapter 1: This digest covers the two most recent diagnosis-stage iterations, 9 and 10. Neither ran a new experiment, and no GPU time has been used. Iteration 9 asked a question: could an execution check (the solver running code to test its own answer) turn hindsight opportunity into a real gain once every retry it triggers is paid for? The opportunity in question was documented by E-0035, an audited experiment that went back over stored attempts. Iteration 9 prepared a zero-GPU analysis of checks already recorded on MathConstruct attempts. Between the two iterations, the PI's delegate recorded E-0045, a test in which the solver wrote its own checker for Project Euler problems. That approach is dominated by Progressive-Hint Prompting (PHP), the baseline that feeds earlier answers back as hints. At equal tokens it is 10.6 accuracy points worse. It flags 95% of correct answers as wrong, and 58% of its checks gave no verdict. Iteration 10 went back to the standard setting, where no checker is available. It proposed E-0046, an analysis of stored rows that asks whether information available after a first attempt can predict when paying for a second attempt is worth it. Utility is 100 × accuracy − 0.5 per thousand tokens. E-0046 is still in preparation.

_iterations 1–10_

**In one paragraph.** This digest covers the two most recent diagnosis-stage iterations, 9 and 10. Neither ran a new experiment, and no GPU time has been used. Iteration 9 asked a question: could an execution check (the solver running code to test its own answer) turn hindsight opportunity into a real gain once every retry it triggers is paid for? The opportunity in question was documented by E-0035, an audited experiment that went back over stored attempts. Iteration 9 prepared a zero-GPU analysis of checks already recorded on MathConstruct attempts. Between the two iterations, the PI's delegate recorded E-0045, a test in which the solver wrote its own checker for Project Euler problems. That approach is dominated by Progressive-Hint Prompting (PHP), the baseline that feeds earlier answers back as hints. At equal tokens it is 10.6 accuracy points worse. It flags 95% of correct answers as wrong, and 58% of its checks gave no verdict. Iteration 10 went back to the standard setting, where no checker is available. It proposed E-0046, an analysis of stored rows that asks whether information available after a first attempt can predict when paying for a second attempt is worth it. Utility is 100 × accuracy − 0.5 per thousand tokens. E-0046 is still in preparation.

**Learned.** C-0042 (recorded hindsight opportunity) was established by the audited E-0035, but only as an opportunity; it is not a working method. C-0054 says that on MathConstruct, when exactly one of two attempts is right, the shorter one is right 66% of the time. That comes from E-0040, an audited experiment on stored traces. Still, always buying a second attempt lost 3.5 utility units compared with keeping the first. The E-0045 numbers above were recorded by the delegate. The briefs do not say whether E-0045 was audited.

**Tried and dropped.** Two things were dropped. The first is a self-written checker as a method (E-0045, the result above). The second is a fresh-checker pilot, which was deferred because checker-based methods are now only secondary extensions.

**Direction changes.** A directive now requires the main result to be in the standard setting, with no checker. Earlier recipes are now comparison baselines: OWN-EF-GJ on MathConstruct (82.8% at 8.00k tokens, against a single attempt's 79.1% at 5.30k), PROV2 and DeepConf CONF-TAIL on Euler, and JUDGE-EF.

**Open questions and next.** We don't know yet whether a buying rule can come close to the hindsight gain. If the hindsight gain is below 2 utility units, the idea is dead on these panels. The cheapest way to find out is E-0046's preparation step: build the row list, reconcile token costs, confirm no self-testing, and compute power. It should take under 4 CPU-hours. The two reviews still disagree about how broad the design should be.

**Needs your attention.** Both iteration syntheses failed the other model's faithfulness check, and several earlier ones were applied after two rejections. Your directive says one minimal method must be locked and compared against PHP, ASC-2 (an adaptive self-consistency baseline) and a single attempt, run on the gpu-server GPUs. So far only a stored-row diagnostic has been proposed. Please decide whether E-0046 counts as progress or whether you want a method run directly.

_Iterations 1–10 · written by claude from the checked briefs._

| # | Stage | What changed | → Next | Outcome |
|---|---|---|---|---|
| [0010](../iterations/0010-S1/) ⚠ | S1 diagnose | Nothing was measured. The next diagnostic is now specified with an achievable payoff, and it stays in preparation until its data, costs and statistical power are checked. | S1 | +C-0057; 1 synthesis rejected |
| [0009](../iterations/0009-S1/) ⚠ | S1 diagnose | Checker evaluation now distinguishes detecting wrong answers from detecting errors that a retry can repair, while charging every triggered retry. | S1 | +C-0056; 1 synthesis rejected |
| [0007](../iterations/0007-S1/) ⚠ | S1 diagnose | – | S7 | +C-0054,C-0055; prereg E-0042; graveyard G-0012; 1 synthesis rejected |
| [0007](../iterations/0007-S1/) ⚠ | S1 diagnose | – | S7 | +C-0054,C-0055; prereg E-0042; graveyard G-0012; 1 synthesis rejected |
| [0006](../iterations/0006-S3/) ⚠ | S3 hypotheses | – | S1 | +C-0044,C-0045,C-0046,C-0047,C-0048,C-0049,C-0050,C-0051,C-0052,C-0053; parked C-0034,C-0035,C-0043,C-0049,C-0052; 1 synthesis rejected |
| [0005](../iterations/0005-S1/) ⚠ | S1 diagnose | – | S3 | +C-0042,C-0043; parked C-0043; 1 synthesis rejected |
| [0005](../iterations/0005-S1/) ⚠ | S1 diagnose | – | S3 | +C-0042,C-0043; parked C-0043; 1 synthesis rejected |
| [0004](../iterations/0004-S1/) ⚠ | S1 diagnose | – | S1 | +C-0038,C-0039,C-0040,C-0041; parked C-0034,C-0035,C-0039; 1 synthesis rejected |
| [0003](../iterations/0003-S1/) ⚠ | S1 diagnose | – | S1 | prereg E-0028; 1 synthesis rejected |
| [0002](../iterations/0002-S1/) ⚠ | S1 diagnose | – | S1 | +C-0032,C-0033,C-0034,C-0035,C-0036,C-0037; prereg E-0027; 1 synthesis rejected |
| [0001](../iterations/import/) | S0 calibrate | – | S1 | +C-0024,C-0025,C-0026,C-0027,C-0028,C-0029,C-0030,C-0031; graveyard G-0011 |
| [0001](../iterations/import/) | S0 calibrate | – | S1 | +C-0024,C-0025,C-0026,C-0027,C-0028,C-0029,C-0030,C-0031; graveyard G-0011 |
| [0001](../iterations/import/) | S0 calibrate | – | S1 | +C-0024,C-0025,C-0026,C-0027,C-0028,C-0029,C-0030,C-0031; graveyard G-0011 |

<details><summary><b>0010</b> · S1 diagnose → S1 · brief</summary>

**What changed.** Nothing was measured. The next diagnostic is now specified with an achievable payoff, and it stays in preparation until its data, costs and statistical power are checked.

**Question.** In the standard setting with no answer checker, can information available after a first attempt predict when buying a second attempt pays? Utility is 100 × accuracy minus 0.5 per thousand tokens, with every stage charged.

**Result.** We propose E-0046 (acquisition-information diagnostic) on stored Euler, MathConstruct and OR rows, using zero GPU-hours. It buys a second attempt and keeps the shorter of the two, which needs no labels. It then compares three numbers: the gain if we knew in hindsight when to buy, the gain from the best decision within simple first-attempt cells, and the held-out gain of a fitted buying rule. A preparation step must first produce the row list, reconcile token costs, confirm no self-testing, and compute power.

**Why we think so.** This is reasoning only. The motivating fact comes from an audited experiment, E-0040 (stored trace discrimination). Among MathConstruct pairs where exactly one attempt was right, the shorter attempt was right 66% of the time. Yet always buying a second attempt lost 3.5 utility units against keeping the first, a separate all-pairs comparison.

**What would prove it wrong.** If the hindsight gain falls below 2 units, buying second attempts with this selector cannot pay on these panels.

**Disagreements.** The two reviews disagree on minimal versus broad design. They also disagree on whether testing a buried difficulty model is allowed.

**Next.** Preparation step, then the diagnostic if it passes: under 4 CPU-hours.

_Synthesis by claude, checked by codex — not approved by the faithfulness check (codex); read with care._

</details>

<details><summary><b>0009</b> · S1 diagnose → S1 · brief</summary>

**What changed.** Checker evaluation now distinguishes detecting wrong answers from detecting errors that a retry can repair, while charging every triggered retry.

**Question.** Can an execution-check signal convert existing hindsight opportunity into useful accuracy and token savings?

**Result.** The leading preparation is a zero-GPU analysis of existing checks on stored MathConstruct attempts. Fresh checker generation remains a separate, deferred pilot. Neither design yet has the numerical power calculation needed for execution.

**Why we think so.** Audited E-0035 (the stored hindsight-headroom experiment) establishes recorded opportunity, not an achievable method. The new rescue–harm–cost distinction is mathematical reasoning; no new experiment was run.

**What would prove it wrong.** A validated, sufficiently precise upper confidence limit below 2.0 utility units over keeping the first attempt would exclude useful conversion by the frozen existing detector on this panel. It would not exclude fresh checkers.

**Disagreements.** One review favors existing-check analysis; the other favors generating new checks. Existing checks were selected by the original solver and may not represent a checker applied to every answer.

**Next.** Claude should verify trace availability, costs, execution lineage and power. The proposed diagnostic uses zero GPU-hours, at most four processing CPU-hours and eight elapsed hours. We do not know yet whether it is executable or adequately powered; those checks are the cheapest way to find out.

_Synthesis by codex, checked by claude — not approved by the faithfulness check (claude); read with care._

</details>

⚠ = worth a second look (disagreement, kill, failed audit, rejected synthesis or claim, guard note, human input).
