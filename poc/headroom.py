"""HEADROOM-3 (rloop E-0035, registered 2026-12-02 before any outcome is read; replaces E-0030, E-0032 and E-0034, both stopped at Codex pre-flight).
Claim decided: C-0041 (a scoped version of C-0033). For each family, is the priced headroom of a perfect verifier with optimal stopping,
measured on RECORDED labels and RECORDED tokens over a FIXED a-priori comparator of the same class, below 2.0 U?  C-0033 itself
(correct evaluation, strongest comparator) stays open.  Zero GPU: stored attempt rows only, run in poc/ on gs15.

Model.  u(y, cost) = 100*y - 0.5*cost/1000 (tir_score.U).  For problem i and an ordered 3-tuple of distinct stored seeds (all tuples are
averaged; seeds are exchangeable), C_k = tokens of the tuple's first k attempts, and
  O_K = max_{k<=K} [100*max_{j<=k} y_j - 0.5*C_k/1000]   (prefix oracle: perfect verifier plus optimal stopping; a pathwise upper bound
                                                         for every policy that draws <= K of these attempts in order and returns one)
Comparators (same class, fixed a priori):
  K = 2: ONE (attempt 1).
  K = 3: ASC-2 (stop when attempts 1 and 2 agree and are non-empty, answer = attempt 2; else draw attempt 3, answer = last non-empty).
  ASC-2 is also reported against O_2, descriptive only.
  Agreement: Euler string equality; OR vsimpl_or.same on or_reader values (as E-0026); MathConstruct identical normalised boxed text.
  H_K(i) = tuple mean of O_K - comparator;  H_K = mean_i H_K(i).
Decision per (family, K), 6 cells.  Percentile bootstrap, B = 20000, clustered by problem (MathConstruct by source problem), simultaneous
quantiles 0.05/12:
  UCL < 2.0          -> NO USEFUL HEADROOM (C-0041 supported for that cell)
  LCL > 2.0          -> HEADROOM (C-0041 refuted)
  otherwise          -> IMPRECISE
Cost sensitivity: every zero-token or error-finish row is repriced at the family's maximum recorded attempt tokens; a decision that flips
under the sensitivity is reported IMPRECISE.
Descriptive: pass@1, pass@K, PHP (stored: Euler php_eul_s73, OR php_or_r_s73) and O_K - PHP.
Populations, asserted by size: Euler 170 (seeds 1-6; ma_effort.ans + RC.norm); OR 2,596 (seeds 1, 2, 5; or_reader); MathConstruct 276
(OWN-EF seeds 1-12; stored `correct`).  Each must have exactly one row per seed, else INFEASIBLE.  Graded-right MathConstruct rows with
empty stored boxed text are counted.
Known-answer test (`ka`, must PASS first; run() refuses otherwise): synthetic replicates of 6 cells analysed with the registered procedure,
truths from an independent vectorised simulation (truth_mc, 10^6 draws).  PASS iff all 6 intervals jointly cover in >= 184 / 200.
Not in this lock: grading bounds; PHP-class comparators as decision cells; signal-conversion policies (C-0034/35).
usage: python headroom.py ka | run.  ka writes host/rloop/experiments/E-0035/ka_result.json; run writes nothing."""
import json, os, sys, itertools, collections, random, re, hashlib
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
DELTA, B, SEED = 2.0, 20000, 20261202
KAFILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'host', 'rloop', 'experiments', 'E-0035', 'ka_result.json')
U = lambda y, t: 100.0 * y - 0.5 * t / 1000.0


def asc(y, v, t, same=lambda a, b: a == b):
    """ASC-2 on three attempts: (correct, cost).  v = answer values ('' / None = empty); same = the family's agreement test
    (OR: vsimpl_or.same tolerance, as E-0026; pre-flight fix)"""
    ne = lambda a: a not in (None, "")
    if ne(v[0]) and ne(v[1]) and same(v[0], v[1]):
        return y[1], t[0] + t[1]
    i = next((j for j in (2, 1, 0) if ne(v[j])), None)
    return (y[i] if i is not None else 0.0), t[0] + t[1] + t[2]


def oracle(y, t, K):
    best, c, hit = -1e9, 0.0, 0.0
    for k in range(K):
        c += t[k]; hit = max(hit, y[k]); best = max(best, U(hit, c))
    return best


def per_problem(att, K, same=lambda a, b: a == b):
    """att: list over seeds of (y, v, t).  Mean over ordered 3-tuples (both K share the tuples).  Same-class comparator (pre-flight fix):
    K = 3 -> ASC-2 (uses <= 3 attempts); K = 2 -> ONE (attempt 1; uses <= 2 attempts, fixed a priori).  ASC-2 is also reported for K = 2,
    descriptive only.  Returns (H decision, mean comparator U, pass@1, pass@K, H vs ASC-2 descriptive)."""
    h, ph1, phk, c_u, hasc = [], [], [], [], []
    for tup in itertools.permutations(range(len(att)), 3):
        y = [att[j][0] for j in tup]; v = [att[j][1] for j in tup]; t = [att[j][2] for j in tup]
        ay, ac = asc(y, v, t, same); ua = U(ay, ac); uc = ua if K == 3 else U(y[0], t[0]); o = oracle(y, t, K)
        h.append(o - uc); c_u.append(uc); ph1.append(y[0]); phk.append(max(y[:K])); hasc.append(o - ua)
    return np.mean(h), np.mean(c_u), np.mean(ph1), np.mean(phk), np.mean(hasc)


def boot(vals, clusters, rng, q):
    cl = collections.defaultdict(list)
    for x, c in zip(vals, clusters):
        cl[c].append(x)
    keys = list(cl); sums = np.array([sum(cl[k]) for k in keys]); ns = np.array([len(cl[k]) for k in keys])
    idx = rng.integers(0, len(keys), size=(B, len(keys)))
    m = sums[idx].sum(1) / ns[idx].sum(1)
    return float(np.mean(vals)), float(np.quantile(m, q)), float(np.quantile(m, 1 - q))


FLAG = set()   # (family, key, seed index) of zero-token or error-finish rows: repriced in the cost sensitivity (pre-flight 2 fix)


def load():
    """Each family: (attempts or None, clusters, note, same, cost-gap rows).  Completeness is checked against the task population
    (pre-flight fix): every population id must have exactly one row per seed and the population size must equal the expected count."""
    import tir_native as T, run_compute as RC, ma_effort as M, vsimpl_or as V, or_reader as OR
    F = {}; eq = lambda a, b: a == b
    zero = lambda z: int(z.get("out_tokens") or 0) == 0 or str(z.get("finish", "")).startswith("error")
    FLAG.clear()
    # Euler
    gold = {(st, p["id"]): RC.norm(p["answer"]) for st in ("euler", "eulert") for p in RC.problems(st)}
    ans = lambda f: (lambda a: RC.norm(a) if a else "")(M.ans(f or "") or "")
    rows = collections.defaultdict(dict); dup = 0
    for st in ("euler", "eulert"):
        for s in range(1, 7):
            for l in open(f"{T.R}/tirsub3_S0_{st}_medium_s{s}.jsonl"):
                z = json.loads(l); k = (st, z["id"])
                dup += s in rows[k]; rows[k][s] = z
    ok = len(gold) == 170 and all(len(rows[k]) == 6 for k in gold) and dup == 0
    gap = sum(zero(rows[k][s]) for k in gold for s in rows[k])
    FLAG.update(("Euler", k, s - 1) for k in gold for s in rows[k] if zero(rows[k][s]))
    F["Euler"] = (None if not ok else {k: [(float(bool(ans(rows[k][s].get("final"))) and ans(rows[k][s].get("final")) == gold[k]),
                                              ans(rows[k][s].get("final")), int(rows[k][s]["out_tokens"])) for s in range(1, 7)] for k in gold},
                  {k: k[1] for k in gold}, f"population {len(gold)} (expected 170), rows complete {ok}, duplicates {dup}", eq, gap)
    # OR
    att, clus, bad, gap = {}, {}, 0, 0
    for st in V.SETS:
        os.environ["NLOPT_SET"] = st; P, _, _ = T.task(st); PP = {p["id"]: p for p in P}
        A = {}
        for s in (1, 2, 5):
            A[s] = {}
            for l in open(f"{T.R}/tirsub3_S0_{st}_medium_s{s}.jsonl"):
                z = json.loads(l); bad += z["id"] in A[s]; A[s][z["id"]] = z
        for k in PP:
            if not all(k in A[s] for s in (1, 2, 5)):
                bad += 1; continue
            a = []
            for s in (1, 2, 5):
                v, c = OR.correct(PP[k], A[s][k].get("final")); gap += zero(A[s][k])
                if zero(A[s][k]): FLAG.add(("OR", (st, k), (1, 2, 5).index(s)))
                a.append((float(bool(c)), v, int(A[s][k]["out_tokens"])))
            att[(st, k)] = a; clus[(st, k)] = (st, k)
    ok = bad == 0 and len(att) == 2596
    F["OR"] = (att if ok else None, clus, f"population {len(att)} (expected 2,596), missing/duplicate rows {bad}",
               lambda a, b: V.same({"one_pred": a}, {"one_pred": b}), gap)
    # MathConstruct (OWN-EF 12 seeds)
    rows = collections.defaultdict(dict); dup = 0
    for s in range(1, 13):
        for l in open(f"{T.R}/tirsubf_OWN_mcong_medium_s{s}.jsonl"):
            z = json.loads(l); dup += s in rows[z["id"]]; rows[z["id"]][s] = z
    pop = {p["id"] for p in RC.problems("mcong")}
    norm = lambda f: re.sub(r"\s+", "", RC.boxed(f or ""))
    ok = len(pop) == 276 and all(len(rows[k]) == 12 for k in pop) and dup == 0
    gap = sum(zero(rows[k][s]) for k in pop for s in rows[k])
    FLAG.update(("MathConstruct", k, s - 1) for k in pop for s in rows[k] if zero(rows[k][s]))
    emptyright = sum(bool(rows[k][s]["correct"]) and not norm(rows[k][s].get("final")) for k in pop for s in rows[k])
    F["MathConstruct"] = (None if not ok else {k: [(float(bool(rows[k][s]["correct"])), norm(rows[k][s].get("final")), int(rows[k][s]["out_tokens"])) for s in range(1, 13)] for k in pop},
                          {k: k.split("__")[0] for k in pop},
                          f"population {len(pop)} (expected 276), rows complete {ok}, duplicates {dup}; graded-right rows whose stored boxed text is empty {emptyright}", eq, gap)
    PHP = {}
    for f in ("php_eul_s73_0", "php_eul_s73_1"):
        for l in open(f"{T.R}/agg/{f}.jsonl"):
            z = json.loads(l); PHP[("Euler", (z["set"], z["id"]))] = U(float(z["correct"]), z["tokens"])
    for st in V.SETS:
        for l in open(f"{T.R}/agg/php_or_r_{st}_s73.jsonl"):
            z = json.loads(l); PHP[("OR", (st, z["id"]))] = U(float(z["correct"]), z["tokens"])
    return F, PHP


def run():
    """Scope (pre-flight fix): every number is RECORDED-LABEL, RECORDED-TOKEN utility — labels from each family's stored grader, costs from
    stored out_tokens.  Rows with zero tokens or an error finish are counted; if any exist, a sensitivity recomputes H with those rows
    charged the family's maximum recorded attempt tokens, and a decision that flips under it is reported IMPRECISE."""
    me = hashlib.sha256(open(os.path.abspath(__file__), "rb").read()).hexdigest()
    try:
        kr = json.load(open(KAFILE))
    except OSError:
        kr = {}
    if not (kr.get("pass") is True and kr.get("script_sha") == me):
        raise SystemExit("REFUSED: the known-answer test has not passed for this exact script (run `ka` first)")
    F, PHP = load(); rng = np.random.default_rng(SEED); q = 0.05 / 12
    for fam, (att, clus, note, same, gap) in F.items():
        print(f"[{fam}] {note}; zero-token / error rows {gap}")
        if att is None:
            print("   INFEASIBLE (population or rows incomplete / duplicated)"); continue
        keys = sorted(att)
        tmax = max(a[2] for k in keys for a in att[k])
        att2 = {k: [(a[0], a[1], tmax if (fam, k, j) in FLAG else a[2]) for j, a in enumerate(att[k])] for k in keys}
        for K in (2, 3):
            comp = "ASC-2" if K == 3 else "ONE"
            pp = {k: per_problem(att[k], K, same) for k in keys}
            h = [pp[k][0] for k in keys]; m, lo, hi = boot(h, [clus[k] for k in keys], rng, q)
            verdict = "NO USEFUL HEADROOM (C-0041 supported)" if hi < DELTA else ("HEADROOM (C-0041 refuted)" if lo > DELTA else "IMPRECISE")
            if gap:
                h2 = [per_problem(att2[k], K, same)[0] for k in keys]; m2, lo2, hi2 = boot(h2, [clus[k] for k in keys], rng, q)
                v2 = "NO" if hi2 < DELTA else ("YES" if lo2 > DELTA else "IMPRECISE")
                if (v2 == "NO") != (hi < DELTA) or (v2 == "YES") != (lo > DELTA):
                    verdict = f"IMPRECISE (flips under the cost sensitivity: {m2:+.2f} [{lo2:+.2f}, {hi2:+.2f}])"
            cu = np.mean([pp[k][1] for k in keys]); p1 = 100 * np.mean([pp[k][2] for k in keys]); pk = 100 * np.mean([pp[k][3] for k in keys])
            ha = [pp[k][4] for k in keys]; ma, loa, hia = boot(ha, [clus[k] for k in keys], rng, q)
            print(f"   K={K}: H = O_K - {comp} = {m:+.2f} [{lo:+.2f}, {hi:+.2f}] (simultaneous)  -> {verdict}")
            print(f"        descriptive: U({comp}) {cu:.2f}, mean O_K {cu + m:.2f}; pass@1 {p1:.1f}%, pass@{K} {pk:.1f}% (+{pk - p1:.1f}); O_K - ASC-2 {ma:+.2f} [{loa:+.2f}, {hia:+.2f}]")
            ph = [k for k in keys if (fam, k) in PHP]
            if ph:
                d = [pp[k][1] + pp[k][0] - PHP[(fam, k)] for k in ph]; m3, lo3, hi3 = boot(d, [clus[k] for k in ph], rng, q)
                print(f"        descriptive: O_K - PHP = {m3:+.2f} [{lo3:+.2f}, {hi3:+.2f}] on {len(ph)} problems; U(PHP) {np.mean([PHP[(fam, k)] for k in ph]):.2f}")


def truth_mc(a, b, tok, nvals, K, sd=0.0, n=10**6, seed=5):
    """INDEPENDENT truth (pre-flight 2 fix): vectorised simulation written separately from per_problem.  Seeds are exchangeable, so the
    ordered-tuple average equals the expectation over three i.i.d. attempts; compute E[O_K - comparator] directly from 10^6 draws."""
    r = np.random.default_rng(seed); p = r.beta(a, b, n)
    if sd:
        p = np.clip(p + r.normal(0, sd, n), 0.0, 1.0)
    y = (r.random((n, 3)) < p[:, None]).astype(float); w = r.integers(0, nvals, (n, 3)); emp = r.random((n, 3)) < 0.05
    y[emp] = 0.0; t = r.gamma(2.0, tok / 2.0, (n, 3)).astype(int).astype(float)
    val = np.where(y == 1, -1, w); val[emp] = -2            # -1 = right answer, -2 = empty, >= 0 = a wrong value
    c1, c2, c3 = t[:, 0], t[:, 0] + t[:, 1], t[:, 0] + t[:, 1] + t[:, 2]
    o2 = np.maximum(100 * y[:, 0] - 0.5 * c1 / 1000, 100 * np.maximum(y[:, 0], y[:, 1]) - 0.5 * c2 / 1000)
    o3 = np.maximum(o2, 100 * y.max(1) - 0.5 * c3 / 1000)
    agree = (val[:, 0] != -2) & (val[:, 1] != -2) & (val[:, 0] == val[:, 1])
    last = np.where(val[:, 2] != -2, y[:, 2], np.where(val[:, 1] != -2, y[:, 1], y[:, 0]))
    ascu = np.where(agree, 100 * y[:, 1] - 0.5 * c2 / 1000, 100 * last - 0.5 * c3 / 1000)
    oneu = 100 * y[:, 0] - 0.5 * c1 / 1000
    return float(np.mean(o2 - oneu)) if K == 2 else float(np.mean(o3 - ascu))


def ka():
    """Known-answer test of the REGISTERED procedure (pre-flight 2 fix).  One synthetic replicate = three family-like configurations x
    K in {2, 3} = 6 cells, analysed with the registered per_problem + clustered bootstrap (B = 20000, simultaneous quantiles 0.05/12);
    truth from the independent truth_mc.  PASS iff the 6 intervals JOINTLY cover their truths in >= 184 / 200 replicates (nominal joint
    coverage >= 95%; 184 is the 5% lower binomial quantile at 0.95).  Writes ka_result.json with the script sha; run() refuses without it."""
    rng = np.random.default_rng(7); q = 0.05 / 12
    CFG = [(0.66, 0.27, 9000, 3, 6, 170, 1), (2.0, 0.3, 3500, 6, 4, 95, 3), (3.0, 0.6, 1200, 4, 3, 400, 1)]
    truth = {(c, K): truth_mc(*CFG[c][:4], K, sd=0.05 if CFG[c][6] > 1 else 0.0) for c in range(3) for K in (2, 3)}

    def synth(a, b, tok, nvals, S, ncl, per, r):
        att, clus = {}, {}
        for c in range(ncl):
            p0 = r.beta(a, b)
            for i in range(per):
                p = p0 if per == 1 else min(1.0, max(0.0, p0 + r.normal(0, 0.05)))
                row = []
                for s_ in range(S):
                    y = float(r.random() < p); v = "R" if y else f"W{r.integers(nvals)}"
                    if r.random() < 0.05: v = ""; y = 0.0
                    row.append((y, v, int(r.gamma(2.0, tok / 2.0))))
                att[(c, i)] = row; clus[(c, i)] = c
        return att, clus
    joint = 0; per_cell = collections.Counter()
    for d in range(200):
        allc = True
        for c, cfg in enumerate(CFG):
            att, clus = synth(*cfg, np.random.default_rng(10**4 * c + d))
            for K in (2, 3):
                h = [per_problem(att[k], K)[0] for k in att]
                m, lo, hi = boot(h, [clus[k] for k in att], rng, q); ok = lo <= truth[(c, K)] <= hi
                per_cell[(c, K)] += ok; allc &= ok
        joint += allc
    passed = joint >= 184
    print("KA truths (independent):", {f"{c}/K{K}": round(v, 3) for (c, K), v in truth.items()})
    print("KA per-cell coverage /200:", {f"{c}/K{K}": v for (c, K), v in per_cell.items()}, "| joint", joint, "/200 ->", "PASS" if passed else "FAIL")
    os.makedirs(os.path.dirname(KAFILE), exist_ok=True)
    json.dump({"pass": passed, "joint": joint, "per_cell": {f"{c}/K{K}": v for (c, K), v in per_cell.items()},
               "script_sha": hashlib.sha256(open(os.path.abspath(__file__), "rb").read()).hexdigest()}, open(KAFILE, "w"), indent=1)


if __name__ == "__main__":
    {"ka": ka, "run": run}[sys.argv[1]]()
