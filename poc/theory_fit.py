"""THEORY-ZIBB / THEORY-DIST (PREREG_DIFF registration 2026-12-01): zero-GPU fits on stored rows.
T1: zero-inflated beta-binomial p_i ~ (1-pi0) Beta(a,b) + pi0 delta_0, fitted by ML on seeds 1-3, predicting the all-seeds-zero count (Euler n=6,
MathConstruct n=12) vs a plain beta-binomial; fresh-OEIS pi0 vs 0.17.  T2: Euler computational distance D = log10 N - 7 vs never-solved.
usage (gs15, CPU): python theory_fit.py      No files written."""
import json, math, os, re, sys, random, collections
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from scipy.optimize import minimize
from scipy.special import betaln, gammaln
R = "/NAS/SJ/POSTECH/nlp/results/x44"


def euler_counts():
    import run_compute as RC, ma_effort as M
    gold = {(st, p["id"]): RC.norm(p["answer"]) for st in ("euler", "eulert") for p in RC.problems(st)}
    ans = lambda f: (lambda a: RC.norm(a) if a else "")(M.ans(f or "") or "")
    S = collections.defaultdict(dict)
    for st in ("euler", "eulert"):
        for s in range(1, 7):
            for l in open(f"{R}/tirsub3_S0_{st}_medium_s{s}.jsonl"):
                z = json.loads(l); a = ans(z.get("final")); S[(st, z["id"])][s] = int(bool(a) and a == gold[(st, z["id"])])
    return {k: v for k, v in S.items() if len(v) == 6}


def mcon_counts():
    S = collections.defaultdict(dict)
    for s in range(1, 13):
        for l in open(f"{R}/tirsubf_OWN_mcong_medium_s{s}.jsonl"):
            z = json.loads(l); S[z["id"]][s] = int(bool(z["correct"]))
    return {k: v for k, v in S.items() if len(v) == 12}


def oeis_counts():
    S = collections.defaultdict(dict)
    for s in (1, 2, 3):
        for l in open(f"{R}/tir_oeisf_medium_s{s}.jsonl"):
            z = json.loads(l); S[z["id"]][s] = int(bool(z["correct"]))
    return {k: v for k, v in S.items() if len(v) == 3}


def nll(theta, s, n, zi):
    th = np.clip(np.asarray(theta, float), -30, 30)
    a, b = math.exp(th[0]), math.exp(th[1]); pi0 = 1 / (1 + math.exp(-th[2])) if zi else 0.0
    lb = gammaln(n + 1) - gammaln(s + 1) - gammaln(n - s + 1) + betaln(a + s, b + n - s) - betaln(a, b)
    L = (1 - pi0) * np.exp(lb) + pi0 * (s == 0)
    return -np.sum(np.log(np.maximum(L, 1e-300)))


def fit(s, n, zi):
    best = None
    for x0 in ([0, 0, -1], [1, -1, -2], [-1, 1, 0], [0.5, 0.5, 1]):
        r = minimize(nll, x0 if zi else x0[:2], args=(s, n, zi), method="Nelder-Mead", options={"maxiter": 4000, "xatol": 1e-6, "fatol": 1e-8})
        if best is None or r.fun < best.fun:
            best = r
    x = np.clip(best.x, -30, 30)
    a, b = math.exp(x[0]), math.exp(x[1]); pi0 = 1 / (1 + math.exp(-x[2])) if zi else 0.0
    return a, b, pi0, best.fun


def p_zero(a, b, pi0, n):
    """P(0 successes in n attempts)"""
    return pi0 + (1 - pi0) * math.exp(betaln(a, b + n) - betaln(a, b))


def predict_zero_count(a, b, pi0, n, N, B=2000, seed=1):
    """parametric bootstrap: refit on simulated first-3-seed data would be ideal; here: sampling interval of the count given the fitted model"""
    rng = np.random.default_rng(seed); q = p_zero(a, b, pi0, n); cnt = rng.binomial(N, q, size=B)
    return N * q, np.percentile(cnt, 5), np.percentile(cnt, 95)


def predict_zero_count_refit(a, b, pi0, zi, n, N, B=400, seed=1):
    """audit fix (rloop import audit E-0012, 2026-12-02): the REGISTERED 90% parametric-bootstrap interval with refits.
    Each replicate simulates N problems from the fitted model (p_i, then first-3-seed successes and the all-n outcome
    with the same p_i), refits the same model family on the simulated first-3 counts, and records the all-n zero count
    predicted by the refit plus its binomial sampling noise.  Interval = 5th / 95th percentile."""
    rng = np.random.default_rng(seed); out = []
    for _ in range(B):
        p = rng.beta(a, b, N); p[rng.random(N) < pi0] = 0.0
        s3 = rng.binomial(3, p)
        a2, b2, q2, _f = fit(s3, 3, zi)
        out.append(rng.binomial(N, p_zero(a2, b2, q2, n)))
    return N * p_zero(a, b, pi0, n), np.percentile(out, 5), np.percentile(out, 95)


def t1(name, C, n_all):
    keys = sorted(C); N = len(keys)
    s3 = np.array([sum(C[k][s] for s in sorted(C[k])[:3]) for k in keys]); obs0 = sum(1 for k in keys if sum(C[k].values()) == 0)
    print(f"[T1] {name}: {N} problems; first-3-seed success counts {dict(collections.Counter(s3.tolist()))}; observed all-{n_all}-seed zeros {obs0}")
    out = {}
    for zi in (True, False):
        a, b, pi0, f = fit(s3, 3, zi)
        m, lo, hi = (predict_zero_count_refit(a, b, pi0, zi, n_all, N) if os.environ.get("BOOT") == "refit" else predict_zero_count(a, b, pi0, n_all, N))
        inside = lo <= obs0 <= hi; out[zi] = inside
        pk = [(1 - pi0) * (1 - math.exp(betaln(a, b + k) - betaln(a, b))) for k in (1, 2, 3, n_all)]
        print(f"   {'ZIBB ' if zi else 'BB   '} a={a:.3f} b={b:.3f} pi0={pi0:.3f} NLL={f:.2f}; predicted all-{n_all} zeros {m:.1f} [{lo:.0f}, {hi:.0f}] -> {'inside' if inside else 'OUTSIDE'}; pass@1,2,3,{n_all} = {', '.join(f'{100*x:.1f}' for x in pk)}; ceiling 1-pi0 = {100*(1-pi0):.1f}%")
    obs_pk = [100 * np.mean([max(C[k][s] for s in sorted(C[k])[:kk]) for k in keys]) for kk in (1, 2, 3, n_all)]
    print(f"   observed pass@1,2,3,{n_all} = {', '.join(f'{x:.1f}' for x in obs_pk)}")
    return out


def t2(C):
    import run_compute as RC
    P = {(st, p["id"]): p for st in ("euler", "eulert") for p in RC.problems(st)}
    def target_n(text):
        t = text.replace("\\,", "").replace("{,}", "").replace(",", "")
        sent = re.split(r"(?<=[.?!])\s+", t.strip()); last = " ".join(s for s in sent if re.search(r"(?i)\bfind\b|\bcompute\b|\bwhat is\b|\bhow many\b|\bdetermine\b", s))[-400:] or sent[-1]
        vals = []
        for m in re.finditer(r"10\s*\^\s*\{?\s*(\d+)\s*\}?", last):
            vals.append(int(m.group(1)))
        for m in re.finditer(r"(?<![\d.])(\d{2,})(?![\d.])", last):
            if int(m.group(1)) > 0:
                vals.append(math.log10(int(m.group(1))))
        return max(vals) if vals else None
    rows = []; skipped = 0
    for k, v in C.items():
        d = target_n(P[k]["problem"])
        if d is None:
            skipped += 1; continue
        rows.append((d - 7, int(sum(v.values()) > 0)))
    D = np.array([r[0] for r in rows]); y = np.array([r[1] for r in rows])
    pos, neg = D[y == 0], D[y == 1]      # never-solved vs solved
    auroc = np.mean([1.0 if a > b else 0.5 if a == b else 0.0 for a in pos for b in neg])
    from scipy.optimize import minimize as mn
    f = lambda w: np.sum(np.logaddexp(0, -(2 * y - 1) * (w[0] - w[1] * D)))
    w = mn(f, [0, 0], method="Nelder-Mead").x
    print(f"[T2] Euler: {len(rows)} problems with a parsed target size ({skipped} without); D median solved {np.median(neg):.1f}, never-solved {np.median(pos):.1f}; "
          f"logistic alpha={w[0]:.2f} beta={w[1]:.3f}; AUROC(D -> never-solved) {auroc:.3f} -> {'H3 holds' if w[1] > 0 and auroc >= 0.70 else 'H3 fails'}")
    for lo, hi in ((-9, 0), (0, 3), (3, 6), (6, 9), (9, 30)):
        m = (D > lo) & (D <= hi)
        if m.sum():
            print(f"     D in ({lo},{hi}]: {m.sum()} problems, solved-in-6 {100*y[m].mean():.0f}%")


if __name__ == "__main__" and os.environ.get("ONLY_T2"):
    t2(euler_counts()); sys.exit()
if __name__ == "__main__":
    E, Mc, O = euler_counts(), mcon_counts(), oeis_counts()
    r1 = t1("Euler (n=6)", E, 6); r2 = t1("MathConstruct (n=12)", Mc, 12)
    h1 = r1[True] and r2[True] and ((not r1[False]) or (not r2[False]))
    print("   H1:", "HOLDS" if h1 else "FAILS", "(ZIBB inside on both AND plain BB outside on at least one)")
    keys = sorted(O); s3 = np.array([sum(O[k].values()) for k in keys]); a, b, pi0, _ = fit(s3, 3, True)
    print(f"[T1] fresh OEIS (n=3, {len(keys)}): ZIBB a={a:.3f} b={b:.3f} pi0={pi0:.3f} -> H2 {'HOLDS' if pi0 >= 0.17 else 'FAILS'} (pi0 >= 0.17)")
    t2(E)
