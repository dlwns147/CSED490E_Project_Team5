"""ADOPT-FIT (PREREG_DIFF registration, cycle 14): hint-adoption mixture vs independence on HINT-PROBE Euler; zero GPU, stored rows only.
Q(a | h) = c_arm 1[a = h] + (1 - c_arm) pi_i(a), logit c_arm = alpha_arm + beta log(1 + T_base/1000); classes {=h, =Y (!= h), none, other};
pi_i from independent attempts that did not produce h (S0 seeds 1,2,3,4,6 + NONE), Jeffreys Dirichlet(1/2).  5-fold problem-grouped CV, Random(14).
usage (gs15): python adopt_fit.py      No files written."""
import json, math, os, random, sys, collections
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from scipy.optimize import minimize
import run_compute as RC, ma_effort as M
R = "/NAS/SJ/POSTECH/nlp/results/x44"
norm = lambda a: RC.norm(str(a)) if a not in (None, "") and str(a).strip() not in ("", "None") else ""
ans = lambda f: (lambda a: RC.norm(a) if a else "")(M.ans(f or "") or "")


def data():
    L = {a: {(z["set"], z["id"]): z for z in map(json.loads, open(f"{R}/agg/hintprobe_euler_{a}.jsonl")) if "correct" in z} for a in ("NONE", "BASE", "PERT")}
    ks = sorted(set(L["NONE"]) & set(L["BASE"]) & set(L["PERT"])); assert len(ks) == 127
    gold = {(st, p["id"]): RC.norm(p["answer"]) for st in ("euler", "eulert") for p in RC.problems(st)}
    S = collections.defaultdict(dict); T5 = {}
    for st in ("euler", "eulert"):
        for s in (1, 2, 3, 4, 5, 6):
            for l in open(f"{R}/tirsub3_S0_{st}_medium_s{s}.jsonl"):
                z = json.loads(l); S[(st, z["id"])][s] = ans(z.get("final"))
                if s == 5:
                    T5[(st, z["id"])] = int(z.get("out_tokens") or 0)
    rows = []
    for k in ks:
        indep = [S[k][s] for s in (1, 2, 3, 4, 6) if s in S[k]] + [norm(L["NONE"][k]["pred"])]
        for arm in ("BASE", "PERT"):
            h = norm(L[arm][k]["hint"]); a = norm(L[arm][k]["pred"]); y = gold[k]
            cls = lambda v: 0 if v and v == h else (1 if v and v == y else (2 if not v else 3))
            cnt = np.bincount([cls(v) for v in indep], minlength=4).astype(float)
            pi = (cnt + 0.5) / (cnt.sum() + 2.0)
            rows.append({"k": k, "arm": arm, "obs": cls(a), "pi": pi, "x": math.log(1 + T5.get(k, 0) / 1000), "h_right": h == y})
    return rows


def probs(r, th):
    if th is None:
        return r["pi"]
    z = th[0 if r["arm"] == "BASE" else 1] + th[2] * r["x"]; c = 1 / (1 + math.exp(-z))
    p = (1 - c) * r["pi"]; p[0] += c; return p


def nll(th, R_):
    return -sum(math.log(max(probs(r, th)[r["obs"]], 1e-12)) for r in R_)


if __name__ == "__main__":
    rows = data(); keys = sorted({r["k"] for r in rows}); rng = random.Random(14); rng.shuffle(keys); fold = {k: i % 5 for i, k in enumerate(keys)}
    ll_a = ll_i = 0.0; n = 0; pred = collections.defaultdict(lambda: np.zeros(4)); obs = collections.defaultdict(lambda: np.zeros(4)); cnt = collections.Counter()
    for f in range(5):
        tr = [r for r in rows if fold[r["k"]] != f]; te = [r for r in rows if fold[r["k"]] == f]
        th = minimize(nll, [0.0, 0.0, 0.0], args=(tr,), method="Nelder-Mead").x
        for r in te:
            pa, pi = probs(r, th), probs(r, None)
            ll_a += -math.log(max(pa[r["obs"]], 1e-12)); ll_i += -math.log(max(pi[r["obs"]], 1e-12)); n += 1
            pred[r["arm"]] += pa; obs[r["arm"]][r["obs"]] += 1; cnt[r["arm"]] += 1
    print(f"ADOPT-FIT: {n} held-out responses (127 problems x BASE / PERT); mean log-loss adoption {ll_a/n:.4f} vs independence {ll_i/n:.4f}; improvement {(ll_i-ll_a)/n:+.4f} nats/response (gate >= 0.02)")
    worst = 0
    for arm in ("BASE", "PERT"):
        p, o = pred[arm] / cnt[arm], obs[arm] / cnt[arm]
        e = np.abs(p - o)[:3]; worst = max(worst, e.max())
        print(f"  {arm}: predicted vs observed  P(A=h) {100*p[0]:.1f} / {100*o[0]:.1f}   P(A=Y≠h) {100*p[1]:.1f} / {100*o[1]:.1f}   P(none) {100*p[2]:.1f} / {100*o[2]:.1f}   P(other) {100*p[3]:.1f} / {100*o[3]:.1f}")
    th = minimize(nll, [0.0, 0.0, 0.0], args=(rows,), method="Nelder-Mead").x
    cb = lambda a: 1 / (1 + math.exp(-(th[a] + th[2] * np.median([r["x"] for r in rows]))))
    qy = np.median([r["pi"][0] for r in rows if r["arm"] == "BASE" and r["h_right"]]); qw = np.median([r["pi"][0] for r in rows if r["arm"] == "BASE" and not r["h_right"]])
    c = cb(0); LR = (c + (1 - c) * qy) / (c + (1 - c) * qw)
    print(f"  full fit: alpha_BASE {th[0]:+.2f}, alpha_PERT {th[1]:+.2f}, beta {th[2]:+.2f}; c at median base tokens: BASE {cb(0):.2f}, PERT {cb(1):.2f}; median q_y {qy:.2f}, q_w {qw:.2f}; LR of hinted agreement {LR:.2f} (independent agreement: {qy/max(qw,1e-9):.1f})")
    ok = (ll_i - ll_a) / n >= 0.02 and worst <= 0.08
    print(f"  REGISTERED: {'SUPPORTED' if ok else 'NOT SUPPORTED'} (worst calibration error {100*worst:.1f} points, gate <= 8)")
