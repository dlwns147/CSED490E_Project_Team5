"""DISCORD-2 (rloop E-0040, registered 2026-12-02 before any outcome is read; replaces E-0039 (Codex pre-flight STOP: C-0053 direction
inverted; MathConstruct OWN-EF rows store no tool outputs); operator-delegate minimal core of loop iteration 6, whose S1
repeatedly failed to lock; claims C-0044 (difficulty-only null), C-0053 (anti-informative effort), C-0049 (visible vs silent), C-0035).
Zero GPU: stored attempt rows of E-0035 (Euler 170 x seeds 1-6; OR 2,596 x seeds 1,2,5 with or_reader; MathConstruct 276 x OWN-EF 1-12).

Model.  Within a problem i, take every unordered pair of distinct stored attempts (j, k) whose recorded correctness differs (a discordant
pair: exactly one is right).  Difficulty p_i is held fixed inside the pair, so a signal s that only reflects difficulty picks the right
attempt with probability 1/2 (C-0044: (X_j, X_k) independent of (Y_j, Y_k) given i and exchangeable attempts).  For signal s with a
direction fixed now, the pair score is 1 if the right attempt has the preferred value, 0 if the wrong one has it, 1/2 on a tie;
r_s(i) = mean over the problem's discordant pairs;  r_s = mean over problems with >= 1 discordant pair (problem-weighted).
Signals and preferred direction (fixed before reading outcomes):
  TOK   fewer output tokens                     (non-defining: not fixed by the failure type)
  CALL  more tool calls                          (non-defining; C-0053's shortcut mode has wrong attempts using FEWER calls, so it predicts
        r > 1/2; its falsifier: 'more calls = right' rate <= 1/2)
  FIN   finish == 'submitted'                    (visible-failure signal, C-0049)
  PROV  the final answer value appears in the attempt's own printed tool output (Euler / OR: or_reader / ma_effort value found among the
        numbers printed in `outs`).  MathConstruct OWN-EF rows store no `outs`, so PROV is NOT measured there (reported n/a).  (visible)
Inference: percentile bootstrap over problems (MathConstruct clustered by source problem), B = 20000, simultaneous over 4 signals x 3
families = 12 cells (quantiles 0.05/24, 1 - 0.05/24).  Recorded labels (the E-0035 scope).
Decisions:
  C-0044 (difficulty-only) is FALSIFIED on a family if TOK or CALL has a simultaneous interval excluding 1/2; it SURVIVES on a family if both
         intervals lie inside [0.45, 0.55]; otherwise IMPRECISE for that family.
  C-0053 (shortcut mode): SUPPORTED on a family if the CALL interval lies entirely above 1/2; REFUTED if its upper limit is <= 1/2
         (the claim's own falsifier); otherwise IMPRECISE.
  FIN / PROV: reported per family (the visible stratum, descriptive for C-0049).
Descriptive (no decision): number of discordant pairs and problems; the K = 2 selection utility of choosing between attempts 1 and 2 by each
signal (ties -> attempt 1, paying both) vs ONE, problem-clustered 95% interval.
Known-answer test (`ka`, must PASS; `run` refuses otherwise): synthetic families with planted within-pair accuracy 0.5 and 0.62 (truth by
construction), analysed by the registered estimator and simultaneous intervals; PASS iff the intervals jointly cover the planted values in
>= 184 / 200 replicates.  usage: python discord.py ka | run.  ka writes host/rloop/experiments/E-0040/ka_result.json; run writes nothing."""
import json, os, sys, collections, re, hashlib, itertools
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
B, SEED, Q = 20000, 20261203, 0.05 / 24
KAFILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "host", "rloop", "experiments", "E-0040", "ka_result.json")
U = lambda y, t: 100.0 * y - 0.5 * t / 1000.0
SIG = {"TOK": lambda a: -a["tok"], "CALL": lambda a: a["calls"], "FIN": lambda a: float(a["fin"]), "PROV": lambda a: float(a["prov"])}


def pair_rate(att, sig):
    sc = []
    for j, k in itertools.combinations(range(len(att)), 2):
        a, b = att[j], att[k]
        if a["y"] == b["y"]:
            continue
        r, w = (a, b) if a["y"] else (b, a); sr, sw = SIG[sig](r), SIG[sig](w)
        sc.append(1.0 if sr > sw else 0.0 if sr < sw else 0.5)
    return np.mean(sc) if sc else None


def boot(vals, clusters, rng, q):
    cl = collections.defaultdict(list)
    for x, c in zip(vals, clusters):
        cl[c].append(x)
    keys = list(cl); sums = np.array([sum(cl[k]) for k in keys]); ns = np.array([len(cl[k]) for k in keys])
    idx = rng.integers(0, len(keys), size=(B, len(keys))); m = sums[idx].sum(1) / ns[idx].sum(1)
    return float(np.mean(vals)), float(np.quantile(m, q)), float(np.quantile(m, 1 - q))


def load():
    import tir_native as T, run_compute as RC, ma_effort as M, vsimpl_or as V, or_reader as OR, hint_probe as HP
    nums = lambda outs: HP.WNUM.findall(" ".join(map(str, outs or [])))
    F = {}
    gold = {(st, p["id"]): RC.norm(p["answer"]) for st in ("euler", "eulert") for p in RC.problems(st)}
    ans = lambda f: (lambda a: RC.norm(a) if a else "")(M.ans(f or "") or "")
    rows = collections.defaultdict(dict)
    for st in ("euler", "eulert"):
        for s in range(1, 7):
            for l in open(f"{T.R}/tirsub3_S0_{st}_medium_s{s}.jsonl"):
                z = json.loads(l); rows[(st, z["id"])][s] = z
    assert len(gold) == 170 and all(len(rows[k]) == 6 for k in gold)

    def eul(z, k):
        a = ans(z.get("final"))
        return {"y": bool(a) and a == gold[k], "tok": int(z["out_tokens"]), "calls": int(z.get("calls") or 0), "fin": z.get("finish") == "submitted",
                "prov": bool(a) and any(RC.norm(t) == a for t in nums(z.get("outs")))}
    F["Euler"] = ({k: [eul(rows[k][s], k) for s in range(1, 7)] for k in gold}, {k: k[1] for k in gold})
    att, clus = {}, {}
    for st in V.SETS:
        os.environ["NLOPT_SET"] = st; P, _, _ = T.task(st); PP = {p["id"]: p for p in P}
        A = {s: {z["id"]: z for z in map(json.loads, open(f"{T.R}/tirsub3_S0_{st}_medium_s{s}.jsonl"))} for s in (1, 2, 5)}
        for k in PP:
            if not all(k in A[s] for s in (1, 2, 5)):
                continue
            a = []
            for s in (1, 2, 5):
                z = A[s][k]; v, c = OR.correct(PP[k], z.get("final"))
                pv = isinstance(v, float) and any(abs(float(t) - v) <= max(1e-2, 1e-3 * abs(v)) for t in nums(z.get("outs")) if re.fullmatch(r"-?\d+\.?\d*(?:[eE][-+]?\d+)?", t))
                a.append({"y": bool(c), "tok": int(z["out_tokens"]), "calls": int(z.get("calls") or 0), "fin": z.get("finish") == "submitted", "prov": bool(pv)})
            att[(st, k)] = a; clus[(st, k)] = (st, k)
    assert len(att) == 2596
    F["OR"] = (att, clus)
    rows = collections.defaultdict(dict)
    for s in range(1, 13):
        for l in open(f"{T.R}/tirsubf_OWN_mcong_medium_s{s}.jsonl"):
            z = json.loads(l); rows[z["id"]][s] = z
    pop = {p["id"] for p in RC.problems("mcong")}; assert len(pop) == 276 and all(len(rows[k]) == 12 for k in pop)
    norm = lambda x: re.sub(r"\s+", "", x or "")

    def mc(z):
        return {"y": bool(z["correct"]), "tok": int(z.get("out_tokens") or 0), "calls": int(z.get("calls") or 0), "fin": z.get("finish") == "submitted",
                "prov": None}
    F["MathConstruct"] = ({k: [mc(rows[k][s]) for s in range(1, 13)] for k in pop}, {k: k.split("__")[0] for k in pop})
    return F


def run():
    me = hashlib.sha256(open(os.path.abspath(__file__), "rb").read()).hexdigest()
    try:
        kr = json.load(open(KAFILE))
    except OSError:
        kr = {}
    if not (kr.get("pass") is True and kr.get("script_sha") == me):
        raise SystemExit("REFUSED: the known-answer test has not passed for this exact script (run `ka` first)")
    F = load(); rng = np.random.default_rng(SEED)
    for fam, (att, clus) in F.items():
        res = {}
        for s in SIG:
            if s == "PROV" and fam == "MathConstruct":
                continue                                   # no stored outputs: not measured (E-0039 pre-flight)
            per = {k: pair_rate(att[k], s) for k in att}; ks = [k for k in per if per[k] is not None]
            res[s] = boot([per[k] for k in ks], [clus[k] for k in ks], rng, Q)
        nd = sum(1 for k in att for j, l in itertools.combinations(range(len(att[k])), 2) if att[k][j]["y"] != att[k][l]["y"])
        print(f"[{fam}] problems with a discordant pair {len(ks)} / {len(att)}; discordant pairs {nd}")
        for s, (m, lo, hi) in res.items():
            print(f"   {s:4s} within-pair accuracy {m:.3f} [{lo:.3f}, {hi:.3f}] (simultaneous)")
        if fam == "MathConstruct":
            print("   PROV n/a (OWN-EF rows store no tool outputs)")
        t, c = res["TOK"], res["CALL"]
        v44 = ("FALSIFIED" if (t[1] > .5 or t[2] < .5 or c[1] > .5 or c[2] < .5) else
               "SURVIVES" if (.45 <= t[1] and t[2] <= .55 and .45 <= c[1] and c[2] <= .55) else "IMPRECISE")
        v53 = "SUPPORTED" if c[1] > .5 else ("REFUTED" if c[2] <= .5 else "IMPRECISE")
        print(f"   C-0044 (difficulty-only, non-defining TOK / CALL): {v44};  C-0053 (shortcut mode: more calls = right): {v53}")
        keys = sorted(att)
        for s in res:
            d = []
            for k in keys:
                a, b = att[k][0], att[k][1]; pick = b if SIG[s](b) > SIG[s](a) else a
                d.append(U(pick["y"], a["tok"] + b["tok"]) - U(a["y"], a["tok"]))
            m, lo, hi = boot(d, [clus[k] for k in keys], rng, 0.025)
            print(f"   descriptive K=2 select-by-{s} - ONE: {m:+.2f} U [{lo:+.2f}, {hi:+.2f}]")


def ka():
    rng = np.random.default_rng(3); cover = 0

    def synth(n, S, r_true, r):
        att = {}
        for i in range(n):
            p = r.beta(0.7, 0.4); row = []
            for s in range(S):
                y = r.random() < p
                good = r.random() < r_true                      # signal ranks right attempts above wrong ones with prob r_true in a pair
                row.append({"y": bool(y), "tok": 0, "calls": 0, "fin": 0, "prov": 0, "z": (1.0 if y else 0.0) if good else (0.0 if y else 1.0)})
            att[i] = row
        return att
    SIG["Z"] = lambda a: a["z"]
    for d in range(200):
        ok = True
        for (n, S, rt) in ((170, 6, 0.5), (170, 6, 0.62), (400, 3, 0.62)):
            att = synth(n, S, rt, np.random.default_rng(10 ** 5 + 1000 * S + d))
            per = {k: pair_rate(att[k], "Z") for k in att}; ks = [k for k in per if per[k] is not None]
            m, lo, hi = boot([per[k] for k in ks], ks, rng, Q)
            # truth by construction: P(score 1) = P(both draws give the ordering) ...
            truth = rt * rt + (1 - rt) * (1 - rt) * 0 + 0.5 * 2 * rt * (1 - rt)
            ok &= lo <= truth <= hi
        cover += ok
    del SIG["Z"]
    passed = cover >= 184
    print(f"KA joint coverage {cover} / 200 -> {'PASS' if passed else 'FAIL'}")
    os.makedirs(os.path.dirname(KAFILE), exist_ok=True)
    json.dump({"pass": passed, "joint": cover, "script_sha": hashlib.sha256(open(os.path.abspath(__file__), "rb").read()).hexdigest()}, open(KAFILE, "w"))


if __name__ == "__main__":
    {"ka": ka, "run": run}[sys.argv[1]]()
