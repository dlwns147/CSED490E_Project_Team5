"""E-0101 RESTART confirmation on MathConstruct (confirm tier; Part A; standard no-check setting).  Registered before any fresh seed-21..25 row
exists (lanes rm3..rm7 queued minutes earlier).  Policy frozen from pilot P01 (MathConstruct folds chose m = 3, cap 12099 or 38000; frozen here:
t = 12099 generated tokens, m = 3): run attempts in seed order, stop at the first that finished 'submitted' within the cap; cost = sum of min(tokens,t);
no completion = wrong.  Data: fresh OWN-EF attempts (tirsubf_OWN_mcong_medium_s21..25), 276 instances, clustered by source problem.
Rotations: attempts s, s+1, s+2 (cyclic over 21..25).  Arms: ONE, RESTART, ASC-2 (agreement = identical normalised boxed text), ALWAYS-SHORTER.
Decisions (paired, problem-clustered bootstrap 95%, B = 20000, seed 20261206): RESTART "improves on ONE" iff the accuracy lower limit > 0;
"dominates ASC-2" iff accuracy lower limit > -1.0 point AND token difference upper limit < 0.  Completeness enforced.
usage (gs15, poc/): python restart_confirm_mc.py"""
import json, os, sys, collections, re
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import run_compute as RC, tir_native as T
SEEDS = list(range(21, 26)); TCAP, MMAX = 12099, 3


def main():
    pop = {p["id"] for p in RC.problems("mcong")}; rows = collections.defaultdict(dict)
    for s in SEEDS:
        f = f"{T.R}/tirsubf_OWN_mcong_medium_s{s}.jsonl"
        if not os.path.exists(f):
            print("INCOMPLETE: missing", f); return
        for l in open(f):
            z = json.loads(l)
            if s in rows[z["id"]]:
                print("INCOMPLETE: duplicate", z["id"], s); return
            rows[z["id"]][s] = z
    if len(pop) != 276 or any(set(rows[k]) != set(SEEDS) for k in pop):
        print("INCOMPLETE"); return
    norm = lambda f: re.sub(r"\s+", "", RC.boxed(f or ""))
    acc = collections.defaultdict(lambda: collections.defaultdict(list)); tr = collections.Counter(); n = len(SEEDS)
    for k in pop:
        A = [{"y": float(bool(rows[k][s]["correct"])), "a": norm(rows[k][s].get("final")), "tok": int(rows[k][s].get("out_tokens") or 0),
              "sub": rows[k][s].get("finish") == "submitted"} for s in SEEDS]
        for i in range(n):
            a, b, c = A[i], A[(i + 1) % n], A[(i + 2) % n]
            acc[k]["ONE"].append((a["y"], a["tok"]))
            cost, y = 0.0, 0.0
            for j, x in enumerate((a, b, c)[:MMAX]):
                cost += min(x["tok"], TCAP)
                if x["sub"] and x["tok"] <= TCAP:
                    y = x["y"]; tr[f"completed at attempt {j + 1}"] += 1; break
            else:
                tr["no completion"] += 1
            acc[k]["RESTART"].append((y, cost))
            acc[k]["ASC-2"].append((b["y"], a["tok"] + b["tok"]) if a["a"] and a["a"] == b["a"] else (next((x["y"] for x in (c, b, a) if x["a"]), a["y"]), a["tok"] + b["tok"] + c["tok"]))
            acc[k]["ALWAYS-SHORTER"].append((b["y"] if b["tok"] < a["tok"] else a["y"], a["tok"] + b["tok"]))
    keys = sorted(pop); cl = {k: k.split("__")[0] for k in keys}
    def boot(d):
        g = collections.defaultdict(list)
        for v, k in zip(d, keys):
            g[cl[k]].append(v)
        cs = list(g); S = np.array([sum(g[c]) for c in cs]); N = np.array([len(g[c]) for c in cs], float)
        idx = np.random.default_rng(20261206).integers(0, len(cs), (20000, len(cs))); m = S[idx].sum(1) / N[idx].sum(1)
        return float(np.mean(d)), float(np.quantile(m, .025)), float(np.quantile(m, .975))
    A_ = lambda L: 100 * np.mean([y for y, _ in L]); K_ = lambda L: np.mean([t for _, t in L]) / 1000
    for arm in ("ONE", "RESTART", "ASC-2", "ALWAYS-SHORTER"):
        print(f"  {arm:15s} accuracy {np.mean([A_(acc[k][arm]) for k in keys]):.1f}%  tokens {np.mean([K_(acc[k][arm]) for k in keys]):.2f}k")
    d = lambda arm, base, f: [f(acc[k][arm]) - f(acc[k][base]) for k in keys]
    a1, t1 = boot(d("RESTART", "ONE", A_)), boot(d("RESTART", "ONE", K_)); a2, t2 = boot(d("RESTART", "ASC-2", A_)), boot(d("RESTART", "ASC-2", K_))
    print(f"  RESTART - ONE: accuracy {a1[0]:+.2f} [{a1[1]:+.2f}, {a1[2]:+.2f}]  tokens {t1[0]:+.2f}k [{t1[1]:+.2f}, {t1[2]:+.2f}] -> {'IMPROVES ON ONE' if a1[1] > 0 else 'not shown'}")
    print(f"  RESTART - ASC-2: accuracy {a2[0]:+.2f} [{a2[1]:+.2f}, {a2[2]:+.2f}]  tokens {t2[0]:+.2f}k [{t2[1]:+.2f}, {t2[2]:+.2f}] -> {'DOMINATES ASC-2' if a2[1] > -1.0 and t2[2] < 0 else 'not shown'}")
    print("  traces:", dict(tr))


if __name__ == "__main__":
    main()
