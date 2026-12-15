# Blocking issues from the engine's pre-audit check (round 0)

- the run deviates from the prereg in a way that changes the decision (evaluation outputs (arms, certificate, planner, DeepConf-style, audit): registered produced after the gate, ran not produced: gate stopped the run as imprecise (MDE 4.6 > 4.4 points)): run it as registered, or set `infeasible: true` and say why if it cannot be
