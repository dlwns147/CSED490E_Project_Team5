The synthesis leaves four hypotheses about confidence and effort signals on Euler competing, and none has support from an audited experiment. Its recommended first measurement is cheap and comes before everything else. It compares the legacy confidence statistic with a content-only one on the same freshly logged pairs of attempts. That one comparison would show whether C-0083 (wrong attempts look more confident) is just a logging artefact.

Going to S5 (adversarial review) now would be premature. Nothing is concrete enough to attack yet: the numerical lower bounds that make the covariance test a real falsifier are still deferred, and the panel has no computed MDE (minimum detectable effect). S1 is the stage that fixes both. It should preregister the panel with a computed MDE (≈ 2.80·s_D/√n from a paired bootstrap over problems), set bounds on the loadings α and β and on the mode overlap, and include the filtered-versus-unfiltered contrast for the eligibility-collider alternative (C-0092). If the MDE turns out larger than the plausible effect, S1 must redesign the panel rather than run it.

The experiment queue has plenty of room: 20 free slots, nothing in the inbox, and none of this thread's experiments pending. Calibration has passed, since the thread is already past S0. No fatal flaw remains open; the synthesis repaired the one fatal sign error. All four claims stay alive, so none is killed or parked, and nothing is split off because a single panel can tell them apart.

```vote
next: S1
focus: [C-0053, C-0082, C-0083, C-0084]
reason: "Preregister a fresh, fully logged two-attempt Euler panel with a computed minimum detectable effect, with the legacy-minus-content confidence contrast as its first endpoint. Using the same trajectories, it cheaply tests whether 'wrong attempts look more confident' (C-0083) is a logging artefact. The panel also measures the tool-call rate (C-0082) and the length effect (C-0084), and it fixes numerical bounds so the covariance test for the latent shortcut mode (C-0053) can actually falsify it."
est_cost_gpu_h: 0
unresolved_fatal: []
kill: []
park: []
kill_direction: false
exploration_exception: false
calibration_passed: null
split: []
priority: normal
escalate: false
escalate_reason: ""
```