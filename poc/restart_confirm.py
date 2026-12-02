"""E-0100 RESTART confirmation (confirm tier; Part A; standard no-check setting).  Registered before any fresh row exists.
Policy frozen from pilot P01 (Euler cross-fit choice, all folds): cap t = 38000 generated tokens, at most m = 2 attempts; run attempts in seed order,
stop at the first attempt that finished 'submitted' within the cap, cost = sum of min(tokens, t); no completion = wrong.
Data: FRESH gpt-oss-120b S0 attempts on Project Euler (170 = euler + eulert), seeds 21-26 (generated after this registration).
Rotations: attempt 1 = seed s, attempt 2 = seed s+1 (cyclic over 21..26); ASC-2 uses s, s+1, s+2.
Arms: ONE, RESTART, ASC-2 (stop at agreement), ALWAYS-SHORTER.  Primary (accuracy-tokens trade-off, paired by problem, 95% problem-clustered bootstrap,
B = 20000, seed 20261205):
  (1) RESTART vs ONE: accuracy difference and token difference;
  (2) RESTART vs ASC-2: accuracy non-inferiority with margin 1.0 point (lower limit > -1.0) AND token difference upper limit < 0.
Decision: RESTART "improves on ONE" iff (1) accuracy lower limit > 0; "dominates ASC-2" iff (2).  PHP comparison is a separate later run.
Traces reported: completion rate per attempt, cap hits, finish reasons, tokens.  Completeness: every problem x seed exactly once, else INCOMPLETE.
usage (gs15, poc/): python restart_confirm.py"""
import json, os, sys, collections
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import run_compute as RC, ma_effort as M, tir_native as T
SEEDS = list(range(21, 27)); TCAP, MMAX = 38000, 2
U = lambda y, t: 100.0 * y - 0.5 * t / 1000.0
ans = lambda f: (lambda a: RC.norm(a) if a else "")(M.ans(f or "") or "")


def main():
    gold = {(st, p["id"]): RC.norm(p["answer"]) for st in ("euler", "eulert") for p in RC.problems(st)}
    rows = collections.defaultdict(dict)
    for st in ("euler", "eulert"):
        for s in SEEDS:
            f = f"{T.R}/tirsub3_S0_{st}_medium_s{s}.jsonl"
            if not os.path.exists(f):
                print("INCOMPLETE: missing", f); return
            for l in open(f):
                z = json.loads(l); k = (st, z["id"])
                if s in rows[k]:
                    print("INCOMPLETE: duplicate", k, s); return
                rows[k][s] = z
    if any(set(rows[k]) != set(SEEDS) for k in gold):
        print("INCOMPLETE:", sum(set(rows[k]) != set(SEEDS) for k in gold), "problems lack seeds"); return
    acc = collections.defaultdict(lambda: collections.defaultdict(list)); tr = collections.Counter()
    for k in gold:
        A = [{"y": float(bool(ans(rows[k][s].get("final"))) and ans(rows[k][s].get("final")) == gold[k]), "a": ans(rows[k][s].get("final")),
              "tok": int(rows[k][s]["out_tokens"]), "sub": rows[k][s].get("finish") == "submitted"} for s in SEEDS]
        for i in range(6):
            a, b, c = A[i], A[(i + 1) % 6], A[(i + 2) % 6]
            acc[k]["ONE"].append((a["y"], a["tok"]))
            cost, y = 0.0, 0.0
            for j, x in enumerate((a, b)[:MMAX]):
                cost += min(x["tok"], TCAP)
                if x["sub"] and x["tok"] <= TCAP:
                    y = x["y"]; tr[f"completed at attempt {j + 1}"] += 1; break
            else:
                tr["no completion"] += 1
            acc[k]["RESTART"].append((y, cost))
            acc[k]["ASC-2"].append((b["y"], a["tok"] + b["tok"]) if a["a"] and a["a"] == b["a"] else (next((x["y"] for x in (c, b, a) if x["a"]), a["y"]), a["tok"] + b["tok"] + c["tok"]))
            acc[k]["ALWAYS-SHORTER"].append((b["y"] if b["tok"] < a["tok"] else a["y"], a["tok"] + b["tok"]))
    keys = sorted(gold)
    def boot(d):
        d = np.array(d); idx = np.random.default_rng(20261205).integers(0, len(d), (20000, len(d))); m = d[idx].mean(1)
        return float(d.mean()), float(np.quantile(m, .025)), float(np.quantile(m, .975))
    for arm in ("ONE", "RESTART", "ASC-2", "ALWAYS-SHORTER"):
        print(f"  {arm:15s} accuracy {100 * np.mean([np.mean([y for y, _ in acc[k][arm]]) for k in keys]):.1f}%  tokens {np.mean([np.mean([t for _, t in acc[k][arm]]) for k in keys]) / 1000:.2f}k")
    d = lambda arm, base, f: [f(acc[k][arm]) - f(acc[k][base]) for k in keys]
    A_ = lambda L: 100 * np.mean([y for y, _ in L]); K_ = lambda L: np.mean([t for _, t in L]) / 1000
    a1, t1 = boot(d("RESTART", "ONE", A_)), boot(d("RESTART", "ONE", K_)); a2, t2 = boot(d("RESTART", "ASC-2", A_)), boot(d("RESTART", "ASC-2", K_))
    print(f"  RESTART - ONE: accuracy {a1[0]:+.2f} [{a1[1]:+.2f}, {a1[2]:+.2f}]  tokens {t1[0]:+.2f}k [{t1[1]:+.2f}, {t1[2]:+.2f}] -> {'IMPROVES ON ONE' if a1[1] > 0 else 'not shown'}")
    print(f"  RESTART - ASC-2: accuracy {a2[0]:+.2f} [{a2[1]:+.2f}, {a2[2]:+.2f}]  tokens {t2[0]:+.2f}k [{t2[1]:+.2f}, {t2[2]:+.2f}] -> {'DOMINATES ASC-2' if a2[1] > -1.0 and t2[2] < 0 else 'not shown'}")
    print("  traces:", dict(tr))


if __name__ == "__main__":
    main()
