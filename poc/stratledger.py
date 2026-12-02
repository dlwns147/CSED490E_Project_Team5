"""STRAT-LEDGER (rloop E-0042, locked by the loop's iteration-7 synthesis; claim C-0055).  Implements host/rloop/experiments/E-0042/prereg.md.
Zero GPU: stored attempt rows (E-0035 populations, headroom.load() validation), run in poc/ on gs15.

Per ordered distinct seed pair (attempt 1 = a, attempt 2 = b) of a problem / instance, with c_j = 0.5*tokens_j/1000 and
Q = 1 - visible (Euler / OR: visible = finish != 'submitted' or no final answer or no provenance; MathConstruct: finish != 'submitted'),
Z = 1{finish == 'submitted'} of attempt 1, V = 100(1-Y1)Y2 - c2:
  S1 = E[Q1 (1-Y1)(100 Y2 - c2)],  S0 = E[Q1 Y1 (100(1-Y2) + c2)],  pi_u = E[Q1]           (primary; decision on S1 vs 2 U)
  m_z = E[1{Z1=z} V] (z = 0, 1),  E[V] = m0 + m1,  A_Z = max(0, m0) + max(0, m1)             (secondary)
  H = E[V_+],  H_vis = E[(1-Q1) V_+],  H_sil = E[Q1 V_+]  (descriptive; H = H_vis + H_sil checked)
  ONE / VISIBLE-REPLACE accuracy, tokens, U;  all-ordered-pair shorter-attempt selection utility (descriptive).
Primary family: S1, S0, pi_u per family = 9 linear endpoints, cluster bootstrap B = 20000, seed 20261202, tails 0.04/18.
Secondary: m0, m1 per family = 6 endpoints, tails 0.01/12; L(A_Z) = sum max(0, L(m_z)), U(A_Z) = sum max(0, U(m_z)).
Power gate (S1, per family, frozen): proceed to threshold inference only if 2.80*SE_boot <= 1.0 U and z_(1-0.04/18)*SE_boot <= 1.0 U.
Pre-flight (Codex, E-0042) fixes: KA-1 / KA-2 use the registered 20,000 resamples; explicit family / problem / seed joins with strict metadata
validation (missing finish / outs / tokens, negative or non-finite costs -> the family's endpoint is INFEASIBLE); KA-0 checks the stored
two-decimal E-0035 values; failed power gates get no intervals or threshold decisions; the cost sensitivity reprices zero-token AND error-finish
rows, recomputes intervals and downgrades a changed classification to IMPRECISE; the required descriptive reporting and an input manifest
(`freeze`, written before `run`, verified by `run`).  Known-answer suites KA-1 (clustered generator, truths S1 = +-3, S0 = 27 / 33, pi_u = 0.6), KA-2 (finite-cell A_Z), KA-3 (exact enumerations),
KA-0 (reproduce E-0035 K = 2 headroom to two decimals and H = H_vis + H_sil).  usage: python stratledger.py ka | run"""
import json, os, sys, collections, itertools, hashlib
import numpy as np
from scipy.stats import norm
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
SEED, B = 20261202, 20000
QP, QS = 0.04 / 18, 0.01 / 12
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "host", "rloop", "experiments", "E-0042")


def pair_terms(att):
    """att: list of dicts with y, c (cost in U), q (silent: 1 = not visible), z (submitted).  Returns the mean over ordered distinct pairs
    of each per-pair term (one instance)."""
    acc = collections.defaultdict(float); n = 0
    for i, j in itertools.permutations(range(len(att)), 2):
        a, b = att[i], att[j]; y1, y2, c1, c2 = a["y"], b["y"], a["c"], b["c"]; V = 100 * (1 - y1) * y2 - c2
        acc["S1"] += a["q"] * (1 - y1) * (100 * y2 - c2); acc["S0"] += a["q"] * y1 * (100 * (1 - y2) + c2); acc["pi"] += a["q"]
        acc["m0"] += (1 - a["z"]) * V; acc["m1"] += a["z"] * V; acc["EV"] += V
        acc["H"] += max(V, 0.0); acc["Hvis"] += (1 - a["q"]) * max(V, 0.0); acc["Hsil"] += a["q"] * max(V, 0.0)
        acc["U_one"] += 100 * y1 - c1
        vr = (100 * y2 - c1 - c2) if (1 - a["q"]) else (100 * y1 - c1); acc["U_vr"] += vr
        pick = b if b["tok"] < a["tok"] else a; acc["U_tok"] += 100 * pick["y"] - c1 - c2
        n += 1
    return {k: v / n for k, v in acc.items()}


def cluster_boot(inst, clusters, keys, rng, nboot=B):
    """inst: list of per-instance dicts; returns matrix (nboot, len(keys)) of resampled means (ratio of sums to counts) and point means"""
    cl = collections.defaultdict(list)
    for t, c in zip(inst, clusters):
        cl[c].append(t)
    cks = list(cl); S = np.array([[sum(t[k] for t in cl[c]) for k in keys] for c in cks]); N = np.array([len(cl[c]) for c in cks], float)
    idx = rng.integers(0, len(cks), size=(nboot, len(cks)), dtype=np.int32)
    M = S[idx].sum(1) / N[idx].sum(1)[:, None]
    pt = S.sum(0) / N.sum()
    return M, pt


def intervals(M, q):
    return np.quantile(M, q, axis=0), np.quantile(M, 1 - q, axis=0)


# ------------------------------------------------------------------------------------------------ known-answer suites
def ka1():
    res = {}
    for ci, cost in enumerate((40.0, 60.0)):
        truth = {"S1": 0.6 * 0.5 * (50 - cost), "S0": 0.6 * 0.5 * (50 + cost), "pi": 0.6}
        cover = 0
        for r in range(200):
            Ms, pts = [], []
            for fi, (ncl, per, S) in enumerate(((170, 1, 6), (2596, 1, 3), (92, 3, 12))):
                g = np.random.Generator(np.random.PCG64(700000 + 1000 * ci + 10 * r + fi))
                bs = np.random.Generator(np.random.PCG64(800000 + 1000 * ci + 10 * r + fi))
                inst, clus = [], []
                for c in range(ncl):
                    att = [{"y": float(g.random() < 0.5), "q": float(g.random() < 0.6), "c": cost, "z": 1.0, "tok": 0} for _ in range(S)]
                    t = pair_terms(att)
                    for _ in range(per):
                        inst.append(t); clus.append(c)
                M, pt = cluster_boot(inst, clus, ["S1", "S0", "pi"], bs, nboot=B)
                Ms.append(M); pts.append(pt)
            lo, hi = intervals(np.hstack(Ms), QP); tv = np.array([truth[k] for _ in range(3) for k in ("S1", "S0", "pi")])
            cover += bool(np.all((lo <= tv) & (tv <= hi)))
        res[f"KA1 c={cost:.0f}"] = (cover, cover >= 184)
    return res


def ka2():
    res = {}
    cfgs = {1: (6, -6, 3.0, -3.0, 3.0), 2: (-6, -6, -3.0, -3.0, 0.0), 3: (0, -6, 0.0, -3.0, 0.0)}
    for k, (v0, v1, m0t, m1t, azt) in cfgs.items():
        cover = 0
        for r in range(200):
            Ms = []
            for fi, (ncl, per) in enumerate(((170, 1), (2596, 1), (92, 3))):
                g = np.random.Generator(np.random.PCG64(900000 + 1000 * k + 10 * r + fi)); bs = np.random.Generator(np.random.PCG64(1000000 + 1000 * k + 10 * r + fi))
                inst, clus = [], []
                for c in range(ncl):
                    z = float(g.random() < 0.5); e = 1.0 if g.random() < 0.5 else -1.0; V = (v1 if z else v0) + e
                    t = {"m0": (1 - z) * V, "m1": z * V}
                    for _ in range(per):
                        inst.append(t); clus.append(c)
                M, _ = cluster_boot(inst, clus, ["m0", "m1"], bs, nboot=B); Ms.append(M)
            lo, hi = intervals(np.hstack(Ms), QS); ok = True
            for f in range(3):
                l0, h0, l1, h1 = lo[2 * f], hi[2 * f], lo[2 * f + 1], hi[2 * f + 1]
                ok &= l0 <= m0t <= h0 and l1 <= m1t <= h1 and (max(0, l0) + max(0, l1)) <= azt <= (max(0, h0) + max(0, h1))
            cover += ok
        res[f"KA2 cfg{k}"] = (cover, cover >= 184)
    return res


def ka3():
    out = {}
    rows = [(y1, y2) for y1 in (0, 1) for y2 in (0, 1)]; c2 = 2.0
    S1 = np.mean([(1 - y1) * (100 * y2 - c2) for y1, y2 in rows]); S0 = np.mean([y1 * (100 * (1 - y2) + c2) for y1, y2 in rows])
    for t, f in ((0.5, 0.0), (1.0, 0.5), (0.3, 0.2)):
        exact = np.mean([((t if y1 == 0 else f)) * (100 * (y2 - y1) - c2) for y1, y2 in rows])
        out[f"KA3.1/3 t={t} f={f}"] = (round(exact, 9), round(t * S1 - f * S0, 9), abs(exact - (t * S1 - f * S0)) < 1e-9)
    het = [(0, 1, 10.0, 1), (0, 0, 10.0, 0)]
    exact = np.mean([F * (100 * (y2 - y1) - c) for y1, y2, c, F in het]); tS1 = 0.5 * np.mean([(1 - y1) * (100 * y2 - c) for y1, y2, c, _ in het])
    out["KA3.2 heterogeneous"] = (exact, tS1, abs(exact - 45.0) < 1e-9 and abs(tS1 - 20.0) < 1e-9)   # separately enumerated: 45 vs t*S1 = 0.5*40
    cells = {0: 6.0, 1: -6.0}; best = max(sum(cells[z] * 0.5 for z in (0, 1) if g[z]) for g in ({0: a, 1: b} for a in (0, 1) for b in (0, 1)))
    always = sum(cells[z] * 0.5 for z in (0, 1))
    out["KA3.4 gate"] = (best, always, abs(best - 3.0) < 1e-9 and abs(always - 0.0) < 1e-9)
    sel = np.mean([0.5 * (y1 + y2) - y1 for y1, y2 in rows] + [0.5 * (y1 + y2) - y2 for y1, y2 in rows])
    out["KA3.5 independent selector"] = (sel, 0.0, abs(sel) < 1e-9)
    return out


def ka():
    r = {**ka1(), **ka2(), **ka3()}
    for k, v in r.items():
        print(k, v)
    passed = all(v[-1] for v in r.values())
    print("KA overall:", "PASS" if passed else "FAIL")
    os.makedirs(OUT, exist_ok=True)
    json.dump({"pass": passed, "detail": {k: list(map(str, v)) for k, v in r.items()},
               "script_sha": hashlib.sha256(open(os.path.abspath(__file__), "rb").read()).hexdigest()}, open(os.path.join(OUT, "ka_result.json"), "w"), indent=1)


# ------------------------------------------------------------------------------------------------ real data
LINEAGE = {}
REF = {"Euler": 7.14, "OR": 2.85, "MathConstruct": 6.45}


def files():
    import tir_native as T, vsimpl_or as V
    F = {"Euler": [(st, s_, f"{T.R}/tirsub3_S0_{st}_medium_s{s_}.jsonl") for st in ("euler", "eulert") for s_ in range(1, 7)],
         "OR": [(st, s_, f"{T.R}/tirsub3_S0_{st}_medium_s{s_}.jsonl") for st in V.SETS for s_ in (1, 2, 5)],
         "MathConstruct": [("mcong", s_, f"{T.R}/tirsubf_OWN_mcong_medium_s{s_}.jsonl") for s_ in range(1, 13)]}
    return F


DEPS = ("headroom.py", "discord.py", "or_reader.py", "run_compute.py", "ma_effort.py", "hint_probe.py", "tir_native.py", "vsimpl_or.py",
        "tir_score.py", "run_nlopt.py", "stratledger.py")


def populations():
    import run_compute as RC, tir_native as T, vsimpl_or as V
    orp = []
    for st in V.SETS:
        os.environ["NLOPT_SET"] = st; P, _, _ = T.task(st); orp += [f"{st}|{p['id']}" for p in P]
    return {"Euler": hashlib.sha256(json.dumps(sorted(f"{st}|{p['id']}" for st in ("euler", "eulert") for p in RC.problems(st))).encode()).hexdigest(),
            "OR": hashlib.sha256(json.dumps(sorted(orp)).encode()).hexdigest(),
            "MathConstruct": hashlib.sha256(json.dumps(sorted(p["id"] for p in RC.problems("mcong"))).encode()).hexdigest()}


def freeze():
    import run_compute as RC
    fh = lambda f: hashlib.sha256(open(f, "rb").read()).hexdigest()
    here = os.path.dirname(os.path.abspath(__file__))
    deps = {d: fh(os.path.join(here, d)) for d in DEPS}
    man = {"files": {fam: [[st, s_, os.path.basename(f), fh(f)] for st, s_, f in sorted(L)] for fam, L in files().items()},
           "population": populations(),
           "deps": deps, "row_key": "(family, problem id [Euler: (set, id); OR: (set, id)], seed)"}
    os.makedirs(OUT, exist_ok=True); json.dump(man, open(os.path.join(OUT, "manifest.json"), "w"), indent=0)
    print("manifest frozen:", {k: len(v) for k, v in man["files"].items()})


def load():
    """Strict loader keyed by (family, problem, seed).  A family is INFEASIBLE (returned as None with the reason) if any population row is
    missing or duplicated, or any required field (final, out_tokens, finish; Euler / OR also outs) is missing, or a cost is negative / non-finite."""
    import tir_native as T, run_compute as RC, ma_effort as M, vsimpl_or as V, or_reader as OR, hint_probe as HP
    nums = lambda outs: HP.WNUM.findall(" ".join(map(str, outs)))
    out, raw = {}, {}
    for fam, L in files().items():
        rows, bad = collections.defaultdict(dict), []
        for st, s_, f in L:
            for l in open(f):
                z = json.loads(l); key = (st, z["id"]) if fam != "MathConstruct" else z["id"]
                if s_ in rows[key]:
                    bad.append(f"duplicate {key} s{s_}")
                rows[key][s_] = z
        raw[fam] = rows
        LINEAGE[fam] = sorted({k_ for r in rows.values() for z in r.values() for k_ in z if k_ in ("parent", "lineage", "base_seed", "continuation", "seed", "prefill_tokens", "unsubmitted_messages")})
        need = ["final", "out_tokens", "finish"] + (["outs"] if fam != "MathConstruct" else ["correct"])
        seeds = sorted({s_ for _, s_, _ in L})
        if fam == "Euler":
            gold = {(st, p["id"]): RC.norm(p["answer"]) for st in ("euler", "eulert") for p in RC.problems(st)}; pop = sorted(gold)
        elif fam == "OR":
            pop, PP = [], {}
            for st in V.SETS:
                os.environ["NLOPT_SET"] = st; P, _, _ = T.task(st)
                for p in P:
                    if all(p["id"] in {k[1] for k in rows if k[0] == st and s_ in rows[k]} for s_ in seeds):
                        pass
                    pop.append((st, p["id"])); PP[(st, p["id"])] = p
            miss_pop = [k for k in pop if not all(s_ in rows.get(k, {}) for s_ in seeds)]
            if miss_pop:
                bad.append(f"OR task rows missing for {len(miss_pop)} problems (e.g. {miss_pop[:2]})")
        else:
            pop = sorted(p["id"] for p in RC.problems("mcong"))
        exp = {"Euler": 170, "OR": 2596, "MathConstruct": 276}[fam]
        if len(pop) != exp:
            bad.append(f"population {len(pop)} != {exp}")
        inst = {}
        for k in pop:
            if set(rows[k]) != set(seeds):
                bad.append(f"missing seeds {k}"); continue
            att = []
            for s_ in seeds:
                z = rows[k][s_]
                miss = [x for x in need if x not in z]
                tok = z.get("out_tokens")
                if miss or not isinstance(tok, int) or tok < 0 or not isinstance(z.get("finish"), str) or not z["finish"]:
                    bad.append(f"metadata {k} s{s_} {miss} tok={tok}"); continue
                if fam == "Euler":
                    a = (lambda v: RC.norm(v) if v else "")(M.ans(z["final"] or "") or ""); y = bool(a) and a == gold[k]
                    prov = bool(a) and any(RC.norm(t) == a for t in nums(z["outs"])); has = bool(a)
                elif fam == "OR":
                    v, c = OR.correct(PP[k], z["final"]); y = bool(c); has = v not in (None, "")
                    prov = isinstance(v, float) and any(abs(float(t) - v) <= max(1e-2, 1e-3 * abs(v)) for t in nums(z["outs"]))
                else:
                    y, prov, has = bool(z["correct"]), None, True
                sub = z["finish"] == "submitted"
                vis = (not sub) or (fam != "MathConstruct" and (not has or not prov))
                att.append({"seed": s_, "y": float(y), "tok": tok, "c": 0.5 * tok / 1000, "q": 0.0 if vis else 1.0, "z": float(sub),
                            "flag": tok == 0 or str(z["finish"]).startswith("error"), "finish": z["finish"],
                            "trunc_out": fam != "MathConstruct" and any(len(str(o)) >= 290 for o in z["outs"])})
            inst[k] = att
        clus = {k: (k[1] if fam == "Euler" else k if fam == "OR" else k.split("__")[0]) for k in inst}
        out[fam] = (None if bad else inst, clus, bad[:5])
    return out


def run():
    me = hashlib.sha256(open(os.path.abspath(__file__), "rb").read()).hexdigest()
    kr = json.load(open(os.path.join(OUT, "ka_result.json")))
    if not (kr.get("pass") and kr.get("script_sha") == me):
        raise SystemExit("REFUSED: KA suites have not passed for this exact script")
    man = json.load(open(os.path.join(OUT, "manifest.json")))
    fh = lambda f: hashlib.sha256(open(f, "rb").read()).hexdigest()
    for fam, L in files().items():
        cur = [[st, s_, os.path.basename(f), fh(f)] for st, s_, f in sorted(L)]
        if cur != man["files"][fam]:
            raise SystemExit(f"REFUSED: {fam} input files differ from the frozen manifest")
    here = os.path.dirname(os.path.abspath(__file__))
    if man["population"] != populations() or man["deps"] != {d: fh(os.path.join(here, d)) for d in DEPS if d != "stratledger.py"} | {"stratledger.py": man["deps"]["stratledger.py"]}:
        raise SystemExit("REFUSED: task populations or dependency hashes differ from the frozen manifest")
    if man["deps"]["stratledger.py"] != me:
        raise SystemExit("REFUSED: this script differs from the one frozen in the manifest")
    import headroom as HR
    data = load(); rng = np.random.default_rng(SEED)
    PK, SK = ["S1", "S0", "pi"], ["m0", "m1"]; DK = ["EV", "H", "Hvis", "Hsil", "U_one", "U_vr", "U_tok", "resc", "acq", "acc_one", "acc_vr", "tok_one", "tok_vr", "dr"]
    ok = {}
    for fam, (inst, clus, bad) in data.items():
        if inst is None:
            print(f"[{fam}] INFEASIBLE: {bad}"); continue
        keys = sorted(inst); T = [pair_terms2(inst[k]) for k in keys]; C = [clus[k] for k in keys]
        o2 = np.mean([t["O2"] - t["U_one"] for t in T])
        hs = np.mean([HR.per_problem([(r["y"], None, r["tok"]) for r in inst[k]], 2, lambda x, y: False)[0] for k in keys])
        hsum = max(abs(t["H"] - t["Hvis"] - t["Hsil"]) for t in T)
        rec = max(abs((t["U_tok"] - t["U_one"]) - (100 * t["dr"] - t["acq"])) for t in T)
        ka0 = abs(o2 - hs) < 1e-9 and hsum < 1e-9 and round(o2, 2) == REF[fam] and rec < 1e-9
        print(f"[{fam}] {len(keys)} instances, {len(set(C))} clusters")
        print(f"   KA-0: O2-ONE {o2:+.4f} (stored E-0035 {REF[fam]:+.2f}; headroom.py {hs:+.4f}); |H-Hvis-Hsil| {hsum:.1e}; shorter-selector reconciliation {rec:.1e} -> {'PASS' if ka0 else 'FAIL'}")
        if not ka0:
            print("   INFEASIBLE (KA-0 failed)"); continue
        M, pt = cluster_boot(T, C, PK + SK + DK, rng); se = M[:, 0].std(); nc = len(set(C))
        g = 2.80 * se <= 1.0 and norm.ppf(1 - QP) * se <= 1.0
        print(f"   power gate S1: SE_boot {se:.3f}, s_D {np.sqrt(nc) * se:.2f}, MDE 2.80*SE {2.80 * se:.2f}, z*SE {norm.ppf(1 - QP) * se:.2f} -> {'PASS' if g else 'UNDERPOWERED (no intervals, no threshold decisions)'}")
        tmax = max(r["tok"] for k in keys for r in inst[k])
        T2 = [pair_terms2([{**r, "c": 0.5 * tmax / 1000} if r["flag"] else r for r in inst[k]]) for k in keys]
        ok[fam] = (pt, M, g, T2, C, keys, inst)
    fams = list(ok)
    if not fams:
        return
    Mp = np.hstack([ok[f][1][:, :3] for f in fams]); Ms = np.hstack([ok[f][1][:, 3:5] for f in fams])
    lo, hi = intervals(Mp, QP); slo, shi = intervals(Ms, QS)
    rng2 = np.random.default_rng(SEED)
    M2s = {f: cluster_boot(ok[f][3], ok[f][4], PK + SK, rng2)[0] for f in fams}
    lo2, hi2 = intervals(np.hstack([M2s[f][:, :3] for f in fams]), QP); slo2, shi2 = intervals(np.hstack([M2s[f][:, 3:5] for f in fams]), QS)
    cls = lambda l, h: ">2" if l > 2 else "<2" if h < 2 else "imprecise"
    for i, fam in enumerate(fams):
        pt, M, g, T2, C, keys, inst = ok[fam]; p = dict(zip(PK + SK + DK, pt))
        print(f"[{fam}] descriptive: pi_u {p['pi']:.3f}; rescue P(Y1=0,Y2=1) {p['resc']:.3f}; acquisition cost {p['acq']:.2f} U; "
              f"ONE acc {100 * p['acc_one']:.1f}% tok {p['tok_one'] / 1000:.2f}k U {p['U_one']:.2f}; VISIBLE-REPLACE acc {100 * p['acc_vr']:.1f}% tok {p['tok_vr'] / 1000:.2f}k U {p['U_vr']:.2f}; "
              f"shorter-of-pair U {p['U_tok']:.2f} (= ONE + 100*E[d(r-1/2)] - E[c2] = {p['U_one'] + 100 * p['dr'] - p['acq']:.2f}); H {p['H']:.2f} = Hvis {p['Hvis']:.2f} + Hsil {p['Hsil']:.2f}")
        fins = collections.Counter(r["finish"] for k in keys for r in inst[k]); toks = np.array([r["tok"] for k in keys for r in inst[k]])
        print(f"   traces: finish (all categories) {dict(fins)}; tokens p10/p50/p90/max {np.percentile(toks, 10):.0f}/{np.percentile(toks, 50):.0f}/{np.percentile(toks, 90):.0f}/{toks.max()}; "
              f"generation truncation (finish 'length') {fins.get('length', 0)}; stored tool-output truncation rows (an output >= 290 chars) {sum(r['trunc_out'] for k in keys for r in inst[k])}; "
              f"lineage fields present: {sorted(LINEAGE.get(fam, []))}; logits: not stored")
        if not g:
            print(f"   S1 point {p['S1']:+.2f} (UNDERPOWERED: no interval / decision); m0 {p['m0']:+.2f}, m1 {p['m1']:+.2f} (no A_Z decision)"); continue
        l, h = lo[3 * i:3 * i + 3], hi[3 * i:3 * i + 3]; c1, c2_ = cls(l[0], h[0]), cls(lo2[3 * i], hi2[3 * i])
        a0, b0, a1, b1 = slo[2 * i], shi[2 * i], slo[2 * i + 1], shi[2 * i + 1]
        AZ = (max(0, p["m0"]) + max(0, p["m1"]), max(0, a0) + max(0, a1), max(0, b0) + max(0, b1))
        AZ2 = (max(0, slo2[2 * i]) + max(0, slo2[2 * i + 1]), max(0, shi2[2 * i]) + max(0, shi2[2 * i + 1]))
        dS1 = c1 if c1 == c2_ else "IMPRECISE (changes under cost sensitivity)"; dAZ = cls(AZ[1], AZ[2]); dAZ = dAZ if dAZ == cls(*AZ2) else "IMPRECISE (changes under cost sensitivity)"
        p2 = {k: np.mean([t[k] for t in T2]) for k in T2[0]}
        print(f"   cost sensitivity (zero-token / error-finish rows at the family max): S1 {p2['S1']:+.2f}, S0 {p2['S0']:.2f}, m0 {p2['m0']:+.2f}, m1 {p2['m1']:+.2f}, "
              f"E[V] {p2['EV']:+.2f}, H {p2['H']:.2f} (Hvis {p2['Hvis']:.2f}, Hsil {p2['Hsil']:.2f}), U ONE {p2['U_one']:.2f}, VR {p2['U_vr']:.2f}, shorter {p2['U_tok']:.2f}, acquisition {p2['acq']:.2f}; "
              f"A_Z interval [{AZ2[0]:.2f}, {AZ2[1]:.2f}]")
        print(f"   S1 {p['S1']:+.2f} [{l[0]:+.2f}, {h[0]:+.2f}] -> {dS1};  S0 {p['S0']:.2f} [{l[1]:.2f}, {h[1]:.2f}];  pi_u [{l[2]:.3f}, {h[2]:.3f}]  (sensitivity S1 [{lo2[3 * i]:+.2f}, {hi2[3 * i]:+.2f}])")
        print(f"   m0 {p['m0']:+.2f} [{a0:+.2f}, {b0:+.2f}]  m1 {p['m1']:+.2f} [{a1:+.2f}, {b1:+.2f}]  E[V] [{a0 + a1:+.2f}, {b0 + b1:+.2f}]  A_Z {AZ[0]:.2f} [{AZ[1]:.2f}, {AZ[2]:.2f}] -> {dAZ}")


def pair_terms2(att):
    """pair_terms plus the registered descriptive pieces"""
    t = pair_terms(att); acc = collections.defaultdict(float); n = 0
    for i, j in itertools.permutations(range(len(att)), 2):
        a, b = att[i], att[j]; n += 1
        acc["O2"] += max(100 * a["y"] - a["c"], 100 * max(a["y"], b["y"]) - a["c"] - b["c"])
        acc["resc"] += (1 - a["y"]) * b["y"]; acc["acq"] += b["c"]; acc["acc_one"] += a["y"]; acc["tok_one"] += a["tok"]
        vis = 1 - a["q"]; acc["acc_vr"] += b["y"] if vis else a["y"]; acc["tok_vr"] += a["tok"] + (b["tok"] if vis else 0)
        if a["y"] != b["y"]:
            right, wrong = (a, b) if a["y"] else (b, a)
            acc["dr"] += (1.0 if right["tok"] < wrong["tok"] else 0.0 if right["tok"] > wrong["tok"] else 0.5) - 0.5
    t.update({k: v / n for k, v in acc.items()}); t.setdefault("dr", 0.0)
    return t


if __name__ == "__main__":
    {"ka": ka, "run": run, "freeze": freeze}[sys.argv[1]]()
