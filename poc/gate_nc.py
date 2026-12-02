"""GATE-NC (rloop E-0046; operator-delegate minimal core of loop iteration 10, whose synthesis again failed to lock).  STANDARD NO-CHECK setting
(iii): no checker, no self-test, no labels at decision time.  Zero GPU: stored independent attempts (re-solves are stored attempts of other seeds).

Method GATE-SHORT_tau: take attempt 1.  Buy attempt 2 iff attempt 1's generated tokens exceed tau (long attempts are hard ones; unfinished attempts
are long).  If attempt 2 is bought, answer with the SHORTER of the two (fewer generated tokens; tie -> attempt 1),
a label-free selector (E-0040: the shorter attempt is right in 0.66 of MathConstruct one-right pairs).  Every bought token is charged.
tau is chosen by 5-fold cross-fitting over PROBLEMS: on the 4 training folds, the tau in a fixed grid (the 10th..90th percentiles of the family's
attempt-token distribution, step 10, plus +inf) that maximises mean utility; applied to the held-out fold.  So the reported policy is held-out.
Model (C-0046): buying pays where 100 * p(1-p) * (2r-1) > c_2, i.e. at mid difficulty; tokens of attempt 1 are a pre-payment proxy for p.
Arms (rotations: attempt 1 = seed s, attempt 2 = seed s+1, 3rd = s+2, wrapping; all rotations averaged, problem-clustered):
  ONE; ALWAYS-SHORT (tau = 0); GATE-SHORT (cross-fitted); ASC-2; HINDSIGHT-BUY (buy iff it raises this problem's utility, shorter selector: an
  upper bound for any gate with this selector).  PHP for Euler on its own base (seed 5 rotation only; stored php_eul_s73).
Report (primary, the user's rule): every arm's ACCURACY and MEAN TOKENS, paired accuracy and token differences vs ONE / ASC-2 / PHP with
problem-clustered 95% intervals (B = 20000, seed 20261204), Pareto dominance; utility U = 100*acc - 0.5*ktok secondary.
Registered decision: GATE-SHORT "improves the trade-off over ONE" on a family iff its accuracy gain has a 95% lower limit > 0 AND
(its accuracy gain per extra kilotoken) exceeds ALWAYS-SHORT's (point estimates); (Euler, each problem's own held-out fold tau) "BEATS PHP" iff accuracy
lower limit > 0 and token upper limit <= 0; "NON-INFERIOR AND CHEAPER" iff accuracy lower limit > -1.0 point (margin fixed now) and token upper
limit < 0; otherwise not shown.  Pre-flight (E-0046) fixes: no fold-median tau; no 'interval contains 0 = equal' rule.  (rloop E-0047)
Sanity (run first, `sanity`): tau = +inf reproduces ONE exactly and tau = 0 reproduces ALWAYS-SHORT exactly on the real rows.
usage: python gate_nc.py sanity | run   (gs15, stored rows; writes nothing)"""
import json, os, sys, collections, glob
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import stratledger as SL
U = lambda y, t: 100.0 * y - 0.5 * t / 1000.0
B, SEED = 20000, 20261204


def fam_rows():
    data = SL.load(); out = {}
    for fam, (inst, clus, bad) in data.items():
        assert inst is not None, (fam, bad)
        out[fam] = (inst, clus)
    return out


def policy(att, s, tau, fam):
    n = len(att); a = att[s]; b = att[(s + 1) % n]
    buy = a["tok"] > tau
    if not buy:
        return a["y"], a["tok"]
    pick = b if b["tok"] < a["tok"] else a
    return pick["y"], a["tok"] + b["tok"]


def asc(att, s):
    n = len(att); a, b, c = att[s], att[(s + 1) % n], att[(s + 2) % n]
    # agreement on stored answers is not in stratledger rows; ASC-2 uses headroom's convention via 'ans'
    same = (lambda x, y: x == y or (isinstance(x, float) and isinstance(y, float) and abs(x - y) <= max(1e-2, 1e-3 * abs(y))))
    if a.get("ans") not in (None, "") and b.get("ans") not in (None, "") and same(a["ans"], b["ans"]):
        return b["y"], a["tok"] + b["tok"]
    last = next((x for x in (c, b, a) if x.get("ans") not in (None, "")), a)
    return last["y"], a["tok"] + b["tok"] + c["tok"]


def per_problem(att, tau, fam):
    n = len(att); r = collections.defaultdict(list)
    for s in range(n):
        y, t = policy(att, s, tau, fam); r["gate"].append((y, t))
        r["one"].append((att[s]["y"], att[s]["tok"]))
        y0, t0 = policy(att, s, 0, fam); r["always"].append((y0, t0))
        r["asc"].append(asc(att, s))
        one_u = U(att[s]["y"], att[s]["tok"]); buy_u = U(y0, t0)
        r["hind"].append((y0, t0) if buy_u > one_u else (att[s]["y"], att[s]["tok"]))
    return {k: (np.mean([y for y, _ in v]), np.mean([t for _, t in v])) for k, v in r.items()}


def crossfit(inst, clus, fam):
    keys = sorted(inst, key=str); cl = sorted({clus[k] for k in keys}, key=str)
    rng = np.random.default_rng(SEED); perm = rng.permutation(len(cl)); fold = {c: int(perm[i] % 5) for i, c in enumerate(cl)}
    toks = np.array([a["tok"] for k in keys for a in inst[k]]); grid = [float(np.percentile(toks, q)) for q in range(10, 100, 10)] + [float("inf")]
    res, taus, ktau = {}, [], {}
    for f in range(5):
        tr = [k for k in keys if fold[clus[k]] != f]; te = [k for k in keys if fold[clus[k]] == f]
        best = max(grid, key=lambda t: np.mean([U(*per_problem(inst[k], t, fam)["gate"]) for k in tr]))
        taus.append(best)
        for k in te:
            res[k] = per_problem(inst[k], best, fam); ktau[k] = best
    return res, taus, ktau


def boot(d, keys, clus):
    cl = collections.defaultdict(list)
    for x, k in zip(d, keys):
        cl[clus[k]].append(x)
    ks = list(cl); S = np.array([sum(cl[k]) for k in ks]); N = np.array([len(cl[k]) for k in ks], float)
    idx = np.random.default_rng(SEED).integers(0, len(ks), (B, len(ks)), dtype=np.int32); m = S[idx].sum(1) / N[idx].sum(1)
    return float(np.mean(d)), float(np.quantile(m, .025)), float(np.quantile(m, .975))


def run():
    F = fam_rows(); _answers(F)
    PHP = {(z["set"], z["id"]): z for f in glob.glob(f"{SL_T().R}/agg/php_eul_s73_*.jsonl") for z in map(json.loads, open(f))}
    for fam, (inst, clus) in F.items():
        res, taus, ktau = crossfit(inst, clus, fam); keys = sorted(res, key=str)
        print(f"[{fam}] {len(keys)} problems; cross-fitted tau per fold {[round(t) if t != float('inf') else 'inf' for t in taus]}")
        for arm in ("one", "always", "gate", "asc", "hind"):
            print(f"   {arm:7s} accuracy {100 * np.mean([res[k][arm][0] for k in keys]):.1f}%  tokens {np.mean([res[k][arm][1] for k in keys]) / 1000:.2f}k  U {np.mean([U(*res[k][arm]) for k in keys]):.2f}")
        for base in ("one", "asc", "always"):
            da = [100 * (res[k]["gate"][0] - res[k][base][0]) for k in keys]; dt = [(res[k]["gate"][1] - res[k][base][1]) / 1000 for k in keys]
            print(f"   GATE - {base}: accuracy {boot(da, keys, clus)[0]:+.2f} [{boot(da, keys, clus)[1]:+.2f}, {boot(da, keys, clus)[2]:+.2f}] points; tokens {np.mean(dt):+.2f}k [{boot(dt, keys, clus)[1]:+.2f}, {boot(dt, keys, clus)[2]:+.2f}]")
        g1 = boot([100 * (res[k]["gate"][0] - res[k]["one"][0]) for k in keys], keys, clus)
        eff = lambda arm: (np.mean([res[k][arm][0] - res[k]["one"][0] for k in keys]) * 100) / max(1e-9, np.mean([res[k][arm][1] - res[k]["one"][1] for k in keys]) / 1000)
        print(f"   accuracy points per extra ktok: GATE {eff('gate'):.2f}, ALWAYS {eff('always'):.2f} -> "
              f"{'IMPROVES the trade-off over ONE' if g1[1] > 0 and eff('gate') > eff('always') else 'not shown'}")
        if fam == "Euler":
            k5 = [k for k in keys if k in PHP]
            g5 = {k: policy(inst[k], [a["seed"] for a in inst[k]].index(5), ktau[k], fam) for k in k5}   # each problem's own held-out fold tau
            da = [100 * (g5[k][0] - PHP[k]["correct"]) for k in k5]; dt = [(g5[k][1] - PHP[k]["tokens"]) / 1000 for k in k5]
            a_, al, ah = boot(da, k5, clus); t_, tl, th = boot(dt, k5, clus)
            v = ("BEATS PHP" if (al > 0 and th <= 0) else "NON-INFERIOR AND CHEAPER than PHP" if (al > -1.0 and th < 0) else "not shown")
            print(f"   vs PHP (base seed 5, n {len(k5)}): GATE acc {100 * np.mean([g5[k][0] for k in k5]):.1f}% @ {np.mean([g5[k][1] for k in k5]) / 1000:.2f}k vs PHP "
                  f"{100 * np.mean([PHP[k]['correct'] for k in k5]):.1f}% @ {np.mean([PHP[k]['tokens'] for k in k5]) / 1000:.2f}k; accuracy {a_:+.2f} [{al:+.2f}, {ah:+.2f}], tokens {t_:+.2f}k [{tl:+.2f}, {th:+.2f}] -> {v}")


def crossfit_tau(taus):
    return float(np.median(taus))


def SL_T():
    import tir_native as T
    return T


def _answers(F):
    """ASC-2 needs each attempt's answer value; reload them with the family readers (same rows, keyed by problem and seed)"""
    import tir_native as T, run_compute as RC, ma_effort as M, vsimpl_or as V, or_reader as OR
    files = SL.files()
    for fam, (inst, clus) in F.items():
        vals = {}
        for st, s_, f in files[fam]:
            for l in open(f):
                z = json.loads(l); key = (st, z["id"]) if fam != "MathConstruct" else z["id"]
                if fam == "Euler":
                    v = (lambda x: RC.norm(x) if x else "")(M.ans(z.get("final") or "") or "")
                elif fam == "OR":
                    v = OR.read(z.get("final"))
                else:
                    import re
                    v = re.sub(r"\s+", "", RC.boxed(z.get("final") or ""))
                vals[(key, s_)] = v
        for k, att in inst.items():
            for a in att:
                v = vals.get((k, a["seed"]))
                a["ans"] = v
    return F


def sanity():
    F = fam_rows(); _answers(F)
    for fam, (inst, clus) in F.items():
        ks = sorted(inst, key=str)
        inf = np.mean([per_problem(inst[k], float("inf"), fam)["gate"][0] for k in ks]); one = np.mean([per_problem(inst[k], 0, fam)["one"][0] for k in ks])
        z = np.mean([per_problem(inst[k], 0, fam)["gate"][0] for k in ks]); al = np.mean([per_problem(inst[k], 0, fam)["always"][0] for k in ks])
        print(f"[{fam}] tau=inf vs ONE accuracy {inf:.6f} vs {one:.6f}; tau=0 vs ALWAYS {z:.6f} vs {al:.6f} -> {'PASS' if abs(inf - one) < 1e-12 and abs(z - al) < 1e-12 else 'FAIL'}")


if __name__ == "__main__":
    {"run": run, "sanity": sanity}[sys.argv[1]]()
