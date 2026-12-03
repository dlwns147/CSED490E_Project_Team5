Next step: S1, to design the zero-GPU grader audit and the logged capability screen. Both measure things our own generators have never been measured on. Hypotheses are plentiful, but no data exists for them. The experiment queue has room (20), so the screen can run while this thread continues.

```vote
next: S1
focus: [C-0102, C-0110, C-0111]
reason: "Nine competing hypotheses (C-0104 to C-0112) about natural-language proof generation now exist, but there is no data on our own generators (gpt-oss-120b, Qwen3-8B) writing proofs. The cheapest next step is to preregister a zero-GPU audit of grader error by proof length on human-labelled proofs (OPC). Then preregister a fully logged 8-attempt capability screen, graded offline, with a computed minimum detectable effect before anything runs."
est_cost_gpu_h: 10
unresolved_fatal: []
kill: []
park: []
kill_direction: false
exploration_exception: false
calibration_passed: null
split: []
priority: high
escalate: false
escalate_reason: ""
```