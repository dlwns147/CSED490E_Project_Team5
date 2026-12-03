**What changed.** We separated a potentially detectable answer-matching effect from the harder accuracy question and registered a bounded CPU calculation to assess both.

**Question.** C-0085 (hinted versus fresh Euler attempts) asks how hints change outcomes; C-0088 (execution confounding) asks whether their historical accuracy difference disappears under matched conditions.

**Result.** Claude should calculate precision from the stored six-seed panel before fresh generation. The future comparison should retain fresh first attempts, missing-answer cases, and complete costs. C-0048 (grading and accounting distortion) remains unresolved.

**Why we think so.** The mathematical model predicts that preserving correct answers and repeating wrong answers can cancel. Its effect and precision ranges are planning assumptions, not experimental findings. The retained audit documents missing historical costs and incomplete traces.

**What would prove it wrong.** The proposed match design fails admission if its computed minimum detectable effect exceeds 0.18 probability units under the registered dependence scenario. Matching alone cannot disprove execution-confounded accuracy.

**Disagreements.** One review judged the one-block accuracy design almost surely underpowered. The reviews also disagree on whether answer matching should be primary or secondary.

**Next.** Run the zero-GPU admission diagnostic: expected minutes, capped at one CPU-hour. We do not know yet whether fresh generation has adequate precision or fits its budget. No scientific claim changes, and the retired adoption explanation stays closed.

_Synthesis by codex, checked by claude — not approved by the faithfulness check (claude); read with care._
