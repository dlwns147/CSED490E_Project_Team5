**What changed.** The Euler hint advantage now has a clearer set of competing explanations, while review removed invalid sign tests and overstated claims about what stored replay can identify.

**Question.** C-0085 (how hints change Euler attempts) asks why Progressive-Hint Prompting achieved 59.41% accuracy at 23.54 thousand recorded tokens per problem, versus its one-attempt baseline’s 51.76% at 9.99 thousand, in one historical run over 170 problems.

**Result.** Control flow, fallback, submission, relay of an unsubmitted answer, preservation, changed computation, execution differences, grading errors, and chance remain possible. No mechanism is established.

**Why we think so.** Code inspection supports the distinction between parsed and submitted answers. An audit documents incomplete historical traces and costs. The mechanism predictions are reasoning only. Existing planning assumptions put the fresh accuracy effect below its detection threshold.

**What would prove it wrong.** A sufficiently precise, fully logged matched comparison could reject particular accounts through their submission, matching, fallback, and accuracy predictions.

**Disagreements.** One model prioritizes cheap stored replay; the other prioritizes fresh generation. Replay cannot settle causal attribution, and the proposed fresh accuracy test needs redesign.

**Next.** Move to diagnostic design. Bound the zero-GPU reader, replay, and era comparisons; specify endpoint power and a dry run for fresh generation. The three-arm panel is estimated at about 3 GPU-hours per 170-problem block. We do not know yet whether its useful endpoints are adequately powered.

_Synthesis by codex, checked by claude — not approved by the faithfulness check (claude); read with care._
