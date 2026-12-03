# Results — E-0018

Source: `docs/prereg/PREREG_DIFF.md` lines [2732]

### Gap G2-2 — on Euler, does provenance separate right from wrong agreement beyond agreement multiplicity and effort? (written 2026-12-01 23:04 UTC; Claude, zero GPU, host/collab/data/g2_agree_prov.py; descriptive)
300 distinct answer values from six independent S0 attempts on 164 problems (112 right). Right rate by multiplicity m (how many of 6 attempts gave the value): m = 1 6.4% (156), 2 18.8% (32), 3 55.0% (20), 4 71.4% (14), 5 95.5% (22), 6 96.4% (56). Within each m, values mostly printed by the attempts' own code are right more often (m = 1: 8.3% vs 2.1%; m = 2: 20.8% vs 12.5%; m = 3: 61.1% vs 0 / 2). Held-out log-loss per value (5-fold problem-grouped): multiplicity + effort 0.314 → + provenance **0.298 (+0.016 nats)**. Reading: agreement multiplicity carries most of the information; provenance adds a small, consistent increment on Euler beyond it — the open part of G-a answered at the descriptive level. Not causal; the detector is "value printed", not "value verified".
