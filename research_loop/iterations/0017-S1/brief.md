**What changed.** We separated whether Euler’s opportunity can be identified from whether it can be estimated precisely; no new experiment result changed a scientific claim.

**Question.** Can stored attempts on 170 Project Euler problems, with six seeds each, reveal useful second attempts when answering with no external checker or self-built test?

**Result.** The proposed diagnostic bounds the acquisition ceiling: the best average utility gain from buying a second attempt when purchasing depends only on whether the first attempt failed, then keeping the shorter answer. The failure group contains first attempts with timeout, truncation, code error, or no parsable final answer. Utility is U = 100*accuracy − 0.5*thousands of tokens. The 2-unit threshold is measured against keeping the first attempt, historically 51.5% accuracy at 10.50 thousand tokens.

**Why we think so.** An audited experiment established that the previous diagnostic stopped during calibration. The replacement’s justification is reasoning only; we do not know Euler’s ceiling or precision yet.

**What would prove it wrong.** Validated finite-panel bounds below 2 units would exclude useful opportunity on these stored attempts; population conclusions require a powered test.

**Disagreements.** Whether to trust unaudited grades and whether to retire Euler after inconclusive preparation remain disputed.

**Next.** Cap preparation at zero GPU-hours, four CPU-hours, and four validation hours. The fallback, on 276 stored MathConstruct problems, measures retrospective value added by knowing whether attempt two is shorter, beyond first-attempt length and finish status, under the same payoff.

_Synthesis by codex, checked by claude._
