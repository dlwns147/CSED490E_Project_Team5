**What changed.** We separated shorter-output training into completion effects, accuracy-neutral compression, reward alignment, optimizer effects, and transfer to unseen families; no training benefit is established.

**Question.** C-0101 (label-free Qwen3-8B training on MathConstruct) asks whether training can reduce tokens while preserving accuracy on families excluded from training.

**Result.** Keep a fresh rollout screen, followed by adequately powered matched updates. Preserve both a finish-before-cap-only reward control and shuffled rewards. Add C-0103 (family-specific efficiency learning), because improvement on training families can coexist with accuracy loss on unseen families.

**Why we think so.** An audited historical experiment supports shorter-attempt discrimination on MathConstruct, but it used another model. Verified papers motivate compression and optimizer controls. The proposed mechanisms and transfer predictions remain reasoning only.

**What would prove it wrong.** Precise fresh measurements could eliminate residual reward alignment, show no removable redundancy, or show that apparent improvements disappear after grading and cost reconciliation. Successful unseen-family accuracy and token improvements would contradict the negative-transfer hypothesis.

**Disagreements.** The reviews disagree about the screen’s power. Historical variance does not yet certify the fresh design, and cap trends have no established replacement power calculation.

**Next.** Verify historical artifacts, freeze tool access and effect margins, and complete the proposed 10-row throughput dry run. One model estimates 2–4 GPU-hours for the later reward screen; that cost is unmeasured. We do not know yet whether the screen can discriminate the central mechanisms; endpoint-specific power calibration is the cheapest way to find out.

_Synthesis by codex, checked by claude._
