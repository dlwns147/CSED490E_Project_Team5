# Preregistration — PROBE-SKIP CPU screen (medium-effort probe skips cap-bound high-effort proof attempts)

- Type: poc
- Target claims: C-0252
- Code change: new (about 150-line script; E-0142's `abort_replay.py` supplies the bank loader and replay-subset definition only, not a bootstrap utility)
- Depends on: none
- Inputs (under ~/SJ/POSTECH/nlp/host/rloop/experiments/; existence was checked in the draft):
  - `E-0114/results/bank.jsonl` (high-effort rows; replay subset is 30 problems x 4 attempts)
  - `E-0124/results/medium.jsonl` (60 medium rows, j=0,1 per problem; fields pid, j, T, think, prompt_tokens, finish)
  - `E-0138/results/census_labels.json` and `E-0138/results/census_key/key.json` (Claude validity labels; secondary and provisional)
  - `E-0142/code/abort_replay.py` (loader and replay-subset definition)
- Start from: `E-0142/code/abort_replay.py` (`load_bank`, `replay_rows`). Per problem compute H̄_i (mean thousand tokens of j=0..3) and c_i (completed share), and join medium j=0 (primary) and j=1 (replicate) by pid.
- One-item command: pending implementation: `python3 code/probe_skip.py one-item --pid BMOSL_2021_9 --out results/one_item.json`
- Expected fields: pid, m_ktok (medium j=0 thousand tokens from field T, after confirming T is generated tokens; medium mean should be about 6.28), prompt_tokens, Hbar_ktok, c_rate, census validity per attempt where labelled.
- Question: Does one medium-effort attempt's length identify cap-bound proof problems well enough that skipping their high-effort attempt gives a label-free utility certificate of at least +2.0 U over one 48k high-effort attempt, beyond what statement-length routing gives?
- Size: 30 independent problems. Per-problem certificate SD is a planning assumption of 15–25 U if any completing problem is skipped (each costs about 66 U), so MDE ≈ 2.80·s_D/√30 ≈ 7.7–12.8 U against the 2 U threshold. A pass cannot confirm the effect and only licenses a fresh test design. In the kill direction, if nothing is skipped safely L ≈ −3.1 with SD of about 1–2 U (probe-cost variation only); this is conditional on that planning assumption.

## Machine-readable predictions
```predictions
- claim: C-0252
  role: win
  metric: crossfit_L
  group: probe_skip
  direction: above
  threshold: 2.0
  why: "A cross-fitted certificate of at least 2 utility units over one 48k high-effort attempt, after paying the probe, licenses the design of a fresh held-out test."
- claim: C-0252
  role: win
  metric: crossfit_L_diff_vs_statement_route
  group: probe_skip
  vs: statement_route
  direction: above
  threshold: 1.0
  why: "Certificate comparison: the probe must exceed the executable statement-length routing policy by at least 1 certificate unit, otherwise it is only a length proxy."
- claim: C-0252
  role: kill
  metric: crossfit_L_ub90
  group: probe_skip
  direction: below
  threshold: 2.0
  why: "If the one-sided 90 percent upper bound is below 2 units, this certificate-based configuration cannot reach the derived pass condition on this pool (parks it only)."
```

## Hypotheses under test & predictions
| Hypothesis | Predicted outcome if true | Predicted outcome if false |
|---|---|---|
| C-0252: probe length reveals cap-bound problems | cross-fitted L ≥ 2.0; threshold flags ≥ 21% of problems, almost all with c_i = 0 | L near −3.1 (probe paid, no safe skips) or negative from false skips |
| Trivial: probe length is a statement-length proxy | STATEMENT-ROUTE certificate within 1 U of PROBE-SKIP | PROBE-SKIP exceeds it by ≥ 1 U |
| No effect or noise | L ≈ −3.1 with small spread; ub90 < 2 | none |

## Design
- Manipulated variable: routing rule. PROBE-SKIP routes on medium generated tokens. STATEMENT-ROUTE routes on prompt_tokens, generating the medium proof on skipped problems and ONE-HIGH otherwise, with no fallback, and charging generation: L_prompt = mean_i a_i[0.5(H̄_i − m_i) − 100c_i]. ONE-HIGH has L = 0 by definition. MED is reported only in the label-dependent secondary reading.
- Controlled: the same 30 problems, the same stored attempts, gpt-oss-120b, the 48k cap, and U = 100·acc − 0.5·ktok with all generated tokens charged.
- Threshold selection: leave-one-problem-out. For each held-out problem ID, fit τ on the other 29. The grid is the deciles of the signal plus always-skip and never-skip, with deterministic tie-breaking (the largest τ among maximisers). In each bootstrap replicate, every occurrence of the held-out original ID is excluded from fitting, and multiplicities enter as weights only.
- Known-answer tests:
  1. A synthetic 30-problem bank with planted problem-level cap-hitting (φ = 0.35, probe monotone in c_i plus noise, d′ = 2.5) is recovered within ±2 U of the analytic value (median over 200 banks).
  2. Null banks (probe independent of c_i) fail the win row in ≥ 90% of 200 banks.
  3. The never-skip replay reproduces mean H̄ = 33.80 thousand tokens per attempt (E-0142's stored total).
  4. A synthetic duplicate-ID test confirms that no copy of the held-out problem enters threshold fitting.
- Model and data: stored rows only; CPU.

## Metrics
- Primary: cross-fitted L per problem in utility units, with a problem-bootstrap one-sided 90% upper bound (2,000 resamples, cross-fitting redone in each) for PROBE-SKIP and STATEMENT-ROUTE, and the paired difference.
- Secondary: tokens saved per problem; the share and count of skipped problems whose high-effort attempts include a completion (potentially usable completions lost), reported separately from the certificate; φ̂ (share of problems with c_i = 0); probe AUC for c_i = 0; flagged and false-skip shares; the medium j=1 replicate; a direct paired worst-case contrast of PROBE-SKIP against STATEMENT-ROUTE over shared validity variables (identical submitted proofs treated identically); label-based U for PROBE-SKIP, ONE-HIGH and MED using E-0138 census labels (provisional, with C-0243's reader caveat).

## Decision rule (outcome → next action)
| Outcome | Interpretation | Claim status change | Next stage |
|---|---|---|---|
| Both win rows met; kill row not met | The certificate passes and beats statement routing; this does not establish accuracy preservation | none (screen only) | P/D: design a fresh held-out test on unseen pool problems, sized from the measured spread, ≤ 8 GPU-h |
| L ≥ 2.0 but statement routing within 1 certificate unit | Statement length carries the signal; the probe is unnecessary | none; note the simpler STATEMENT-ROUTE as the live variant | P: reformulate as STATEMENT-ROUTE |
| Kill row met (ub90 < 2.0) | This certificate-based configuration is ruled out; actual utility, accuracy and the proof direction are untouched | C-0252 → parked | A, then decide with the PI's labels; no automatic STOP |
| L < 2.0 but ub90 ≥ 2.0 | Imprecise | none | Do not extend this screen; revive only with a larger probe bank |

## Budget
- Max GPU-hours: 0 (CPU only). Max wall-clock: 1 hour.

## Pseudocode
```
high = replay_rows(load_bank(E0114)); med = medium.jsonl by pid
Hbar[pid]=mean(T_j)/1000; c[pid]=mean(completed_j); m[pid]=med[pid][j0].T/1000
def L_probe(i, skip): return -0.5*m[i] + skip*(0.5*Hbar[i] - 100*c[i])
def L_prompt(i, skip): return skip*(0.5*(Hbar[i]-m[i]) - 100*c[i])
def crossfit(signal, L):
    for k in pids:
        train = [p for p in pids if p != k]       # in bootstrap: drop every copy of k's original ID
        tau = argmax over grid(deciles(signal[train]) + always/never) of weighted mean L(p, signal[p] >= tau)
        out.append(L(k, signal[k] >= tau))
ub90 = quantile_0.9 of problem-bootstrap with crossfit redone per replicate
run known-answer tests 1-4; write metrics.json
```
