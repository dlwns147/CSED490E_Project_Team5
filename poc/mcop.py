"""MCOP (collab cycle 07, Codex-3; PREREG_DIFF registration): does asking for a CONSTRUCTION RULE — base object, extension operator, validity test,
run as a chain up to the requested size — beat direct construction (OWN-EF) on MathConstruct families the model fails at every size?
Arms (same harness: tir_submit_fmt.solve = OWN-EF, the benchmark's format parser at submit; same seed 21 for both arms; gpt-oss-120b medium):
  OWN   OWN-EF unchanged (SF_EXTRA empty)
  OPER  OWN-EF + OPER_TEXT below (the only difference)
Population (frozen from stored rows before any MCOP row): HARD = every instance of the 14 families whose instances are each right in < 50% of the 12
stored OWN-EF seeds (tirsubf_OWN_mcong_medium_s1..12); CONTROL = every instance of 10 other families drawn with random.Random(109).
Registered rule (fixed before running): on HARD, OPER − OWN net right instances >= +3 AND paired accuracy and utility 95% lower bounds > 0
(bootstrap by family) -> the construction-rule interface helps; on CONTROL, OPER − OWN >= −1 net instance; otherwise not shown.
Hard stop: no new session starts after 75 min per lane (MCOP_DEADLINE_S); an incomplete panel or unknown token use -> INCONCLUSIVE.
Reported: per-arm accuracy, mean tokens, calls, utility; compliance (OPER sessions whose code defines base / extend / valid and runs a chain);
the 12-seed stored OWN-EF rate as context; failure types (format, wrong object, no submit).
Cycle 08 adds arm SWI (small-witness induction: OWN-EF + SWI_TEXT), same seed / harness / population, compared with the stored OWN rows; its rule
(registered separately in PREREG_DIFF "Registration SWI"): HARD net >= +4 with accuracy and utility lower bounds > 0, CONTROL >= -1 net.
usage (gs15, TIR_ENV=1): python mcop.py ids | run <OWN|OPER|SWI> | score  (MCOP_ARM=SWI to score SWI vs OWN)       Rows: results/x44/agg/mcop_<arm>_s21.jsonl
Temporary files: tir_submit_fmt.solve closes its Tool (sbx_tir_* removed) in a finally block; nothing else is written."""
import json, os, sys, zlib, random, collections
from concurrent.futures import ThreadPoolExecutor, as_completed
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
os.environ.setdefault("TIR_ENV", "1")
import tir_native as T
R = T.R; SEED = int(os.environ.get("MCOP_SEED", 21)); IDS = f"{R}/agg/mcop_ids.json"
OPER_TEXT = (" Build the object by a construction rule that grows with the size parameter: in the session define base() returning a valid object for "
             "the smallest size you can handle, extend(n, x) that turns a valid object x for size n into a valid object for a larger size, and valid(n, x) "
             "that tests every condition the problem states; then run the chain from base() up to the requested size, checking valid at every step, and "
             "submit the object for the requested size.")
SWI_TEXT = (" Before constructing the requested object, make smaller instances of this same problem (the same rules with a smaller value of its size "
            "parameter), find valid objects for at least two small sizes by exhaustive search checked with your own function that tests every stated "
            "condition, print the valid objects you found, look for the pattern they share, and then build the requested object from that pattern.")
fam_of = lambda i: i.rsplit("__", 1)[0]


def ids():
    rows = collections.defaultdict(dict)
    for s in range(1, 13):
        for l in open(f"{R}/tirsubf_OWN_mcong_medium_s{s}.jsonl"):
            z = json.loads(l); rows[z["id"]][s] = bool(z["correct"])
    assert len(rows) == 276 and all(len(v) == 12 for v in rows.values())
    F = collections.defaultdict(list)
    for i, d in rows.items():
        F[fam_of(i)].append((i, sum(d.values()) / 12))
    hard = sorted(f for f, v in F.items() if all(r < 0.5 for _, r in v)); assert len(hard) == 14, len(hard)
    ctrl = sorted(random.Random(109).sample(sorted(f for f in F if f not in hard), 10))
    out = {"hard": sorted(i for f in hard for i, _ in F[f]), "control": sorted(i for f in ctrl for i, _ in F[f]), "rate12": {i: sum(d.values()) / 12 for i, d in rows.items()}}
    json.dump(out, open(IDS, "w")); print("MCOP ids: hard", len(out["hard"]), "instances /", len(hard), "families; control", len(out["control"]), "/", len(ctrl))


import threading
_TL = threading.local(); _orig_run = T.Tool.run


def _rec_run(self, code):
    """record every executed cell of this thread's session (tir_submit_fmt.solve does not return its codes); behaviour unchanged"""
    o = _orig_run(self, code)
    if hasattr(_TL, "log"):
        _TL.log.append((code[:3000], str(o)[:300]))
    return o


def run(arm):
    os.environ["SF_EXTRA"] = {"OPER": OPER_TEXT, "SWI": SWI_TEXT}.get(arm, "")
    T.Tool.run = _rec_run
    import tir_submit_fmt as SF, run_compute as RC
    P, prompt, grade = T.task("mcong"); X = json.load(open(IDS)); want = set(X["hard"]) | set(X["control"])
    import time
    t0 = time.monotonic(); DEADLINE = float(os.environ.get("MCOP_DEADLINE_S", 4500))   # hard stop per lane (registered): no new session starts after 75 min
    path = f"{R}/agg/mcop_{arm}_s{SEED}.jsonl"; done = {json.loads(l)["id"] for l in open(path)} if os.path.exists(path) else set()

    def one(p):
        if time.monotonic() - t0 > DEADLINE:
            return None                       # past the hard stop: not run, the panel stays incomplete (inconclusive)
        _TL.log = []
        try:
            z = SF.solve(prompt(p), "medium", SEED * 1000 + zlib.crc32(p["id"].encode()) % 997, RC._MC[p["id"]])
        except Exception as e:
            z = {"final": "", "out_tokens": None, "calls": None, "finish": "error " + repr(e)[:200], "fmt": [], "tokens_unknown": True}
        z.update(id=p["id"], arm=arm, wall_s=round(time.monotonic() - t0, 1), **grade(p, z["final"])); z["final"] = z["final"][-3000:]
        z["codes"] = [c for c, _ in _TL.log]; z["outs"] = [o for _, o in _TL.log]
        return z
    with ThreadPoolExecutor(int(os.environ.get("TIR_WORKERS", 36))) as ex, open(path, "a") as f:
        for fu in as_completed([ex.submit(one, p) for p in P if p["id"] in want and p["id"] not in done]):
            if fu.result() is not None:
                f.write(json.dumps(fu.result()) + "\n"); f.flush()
    print("MCOP", arm, "elapsed", round(time.monotonic() - t0), "s; rows", sum(1 for _ in open(path)), flush=True)


def score():
    import re, random, tir_score as S
    A = os.environ.get("MCOP_ARM", "OPER")       # the arm compared with OWN: OPER (MCOP) or SWI (cycle 08)
    X = json.load(open(IDS)); H, C = X["hard"], X["control"]
    assert len(H) == 38 and len(C) == 29 and not set(H) & set(C) and len({fam_of(i) for i in H}) == 14 and len({fam_of(i) for i in C}) == 10, "frozen population changed"
    L = {}
    for a in ("OWN", A):
        rows = [json.loads(l) for l in open(f"{R}/agg/mcop_{a}_s{SEED}.jsonl")]; c = collections.Counter(z["id"] for z in rows)
        assert all(v == 1 for v in c.values()), ("duplicate rows", a); L[a] = {z["id"]: z for z in rows}
    complete = all(k in L[a] for a in L for k in H + C)
    if A == "SWI":       # registered amendment: the one OWN session that crashed in the harness counts as wrong with 0 tokens (conservative against SWI)
        z = L["OWN"]["imo-shortlist-2023-a5__g6"]
        assert z.get("tokens_unknown") and z["finish"].startswith("error JSONDecodeError") and not z["correct"], "registered crash row changed"
        z["out_tokens"] = 0; z["tokens_unknown"] = False      # only this registered row; any other unknown keeps the panel INCONCLUSIVE
    unknown = any(L[a][k].get("tokens_unknown") for a in L for k in L[a])
    print(f"MCOP: complete panel {complete}; sessions with unknown token use {sum(bool(L[a][k].get('tokens_unknown')) for a in L for k in L[a])}")
    def fam_boot(ks, f, n=4000):
        rng = random.Random(1); F = collections.defaultdict(list)
        for k in ks:
            F[fam_of(k)].append(f(k))
        fs = sorted(F); m = []
        for _ in range(n):
            v = [x for g in (rng.choice(fs) for _ in fs) for x in F[g]]; m.append(sum(v) / len(v))
        m.sort(); return sum(f(k) for k in ks) / len(ks), m[int(0.025 * n)], m[int(0.975 * n) - 1]
    res = {}
    DEFECT = ("dutch-2018-2", "bulgarian-ifym-2022-d1-p6-8th", "croatian-2023-5")   # statement and checker disagree (cycle-08 premise measurement)
    groups = [("hard", H), ("control", C)] + ([("hard without the 3 statement/checker-defect families (sensitivity)", [k for k in H if fam_of(k) not in DEFECT])] if A == "SWI" else [])
    for grp, ids_ in groups:
        ks = [k for k in ids_ if k in L["OWN"] and k in L[A]]
        print(f"MCOP {grp}: {len(ks)} / {len(ids_)} instances with both arms; stored 12-seed OWN-EF rate {100*sum(X['rate12'][k] for k in ks)/max(1,len(ks)):.1f}%")
        for a in ("OWN", A):
            r = [L[a][k] for k in ks]; tk = [z["out_tokens"] or 0 for z in r]
            print(f"  {a:4s} acc {100*sum(z['correct'] for z in r)/len(r):.1f}%  tokens {sum(tk)/len(r)/1000:.2f}k  calls {sum(z.get('calls') or 0 for z in r)/len(r):.1f}  U {sum(S.U(float(z['correct']), t) for z, t in zip(r, tk))/len(r):.2f}  finish {dict(collections.Counter(z['finish'] for z in r))}  max wall {max(z.get('wall_s', 0) for z in r)} s")
        net = sum(L[A][k]["correct"] for k in ks) - sum(L["OWN"][k]["correct"] for k in ks)
        da = fam_boot(ks, lambda k: 100 * (float(L[A][k]["correct"]) - float(L["OWN"][k]["correct"])))
        du = fam_boot(ks, lambda k: S.U(float(L[A][k]["correct"]), L[A][k]["out_tokens"] or 0) - S.U(float(L["OWN"][k]["correct"]), L["OWN"][k]["out_tokens"] or 0))
        print(f"  {A} − OWN: net {net:+d}; accuracy {da[0]:+.2f} [{da[1]:+.2f}, {da[2]:+.2f}]; utility {du[0]:+.2f} [{du[1]:+.2f}, {du[2]:+.2f}] (bootstrap by family)")
        if A == "OPER":
            comp = sum(all(re.search(rf"def\s+{n}\s*\(", " ".join(L[A][k].get('codes') or [])) for n in ("base", "extend", "valid")) for k in ks)
            print(f"  OPER compliance (defines base / extend / valid): {comp} / {len(ks)}")
        else:
            comp = sum(bool(re.search(r"(?i)small", " ".join(L[A][k].get('codes') or []))) for k in ks)
            print(f"  SWI keyword proxy only (some code cell contains 'small'; not evidence of searched, checked witnesses): {comp} / {len(ks)}")
        res[grp] = (net, da, du)
    if not complete or unknown:
        print("  REGISTERED: INCONCLUSIVE (incomplete panel or unknown token use)"); return
    need = 4 if A == "SWI" else 3
    ok = res["hard"][0] >= need and res["hard"][1][1] > 0 and res["hard"][2][1] > 0 and res["control"][0] >= -1
    print("  REGISTERED:", "SHOWN" if ok else "NOT SHOWN", f"(HARD net >= +{need}, accuracy and utility lower bounds > 0; CONTROL net >= -1 instance; exploratory: {A} was designed after seeing the OWN rows)")


def score_pool():
    """SWI-R: SWI vs OWN pooled over the two registered fresh seeds 22 and 23, both arms fresh at each seed"""
    import re, random, math, tir_score as S
    seeds = [int(x) for x in os.environ.get("MCOP_SEEDS", "22,23").split(",")]
    assert sorted(seeds) == [22, 23], "SWI-R is registered for seeds 22 and 23 exactly once each"
    X = json.load(open(IDS)); H, C = X["hard"], X["control"]
    assert len(H) == 38 and len(C) == 29 and len(set(H)) == 38 and len(set(C)) == 29 and not set(H) & set(C) and len({fam_of(i) for i in H}) == 14 and len({fam_of(i) for i in C}) == 10, "frozen population changed"
    L = {}
    for sd in seeds:
        for a in ("OWN", "SWI"):
            f = f"{R}/agg/mcop_{a}_s{sd}.jsonl"
            rows = [json.loads(l) for l in open(f)] if os.path.exists(f) else []
            c = collections.Counter(z["id"] for z in rows); assert all(v == 1 for v in c.values()), ("duplicate rows", a, sd)
            L[(a, sd)] = {z["id"]: z for z in rows}
    z = L[("OWN", 22)].get("imo-shortlist-2023-a5__g4")      # SWI-R amendment 2: the re-run of the one crashed session; if it crashed again: wrong, 0 tokens
    if z is not None and z.get("tokens_unknown") and z["finish"].startswith("error JSONDecodeError"):
        z["out_tokens"] = 0; z["tokens_unknown"] = False; z["correct"] = False; print("  (amendment 2 applied: OWN s22 a5 g4 crashed again -> wrong, 0 tokens)")
    bad_tok = lambda z: z.get("tokens_unknown") or not isinstance(z.get("out_tokens"), (int, float)) or not math.isfinite(z["out_tokens"])
    complete = all(k in L[x] for x in L for k in H + C); unknown = sum(bool(bad_tok(z)) for x in L for z in L[x].values())
    print(f"SWI-R seeds {seeds}: complete {complete}; sessions with missing / unknown token counts {unknown}")
    if not complete or unknown:
        print("  REGISTERED: INCONCLUSIVE (incomplete panel or unknown token use)"); return
    def fam_boot(pairs, f, n=4000):
        rng = random.Random(1); F = collections.defaultdict(list)
        for p in pairs:
            F[fam_of(p[1])].append(f(p))
        fs = sorted(F); m = []
        for _ in range(n):
            v = [x for g in (rng.choice(fs) for _ in fs) for x in F[g]]; m.append(sum(v) / len(v))
        m.sort(); return sum(f(p) for p in pairs) / len(pairs), m[int(0.025 * n)], m[int(0.975 * n) - 1]
    res = {}
    for grp, ids_ in (("hard", H), ("control", C)):
        pairs = [(sd, k) for sd in seeds for k in ids_]
        for sd in seeds + ["pooled"]:
            pp = [p for p in pairs if sd == "pooled" or p[0] == sd]; line = []
            for a in ("OWN", "SWI"):
                r = [L[(a, s_)][k] for s_, k in pp]
                kw = sum(bool(re.search(r"(?i)small", " ".join(z.get("codes") or []))) for z in r)
                line.append(f"{a} {100*sum(z['correct'] for z in r)/len(r):.1f}% @ {sum(z['out_tokens'] for z in r)/len(r)/1000:.2f}k, calls {sum(z.get('calls') or 0 for z in r)/len(r):.1f}, U {sum(S.U(float(z['correct']), z['out_tokens']) for z in r)/len(r):.2f}, finish {dict(collections.Counter(z['finish'][:9] for z in r))}, 'small' keyword {kw}")
            print(f"  {grp} seed {sd}:\n    " + "\n    ".join(line))
        flips = [(s_, k, X["rate12"][k], "SWI" if L[("SWI", s_)][k]["correct"] else "OWN") for s_, k in pairs if L[("SWI", s_)][k]["correct"] != L[("OWN", s_)][k]["correct"]]
        print(f"  {grp} flips (seed, id, stored 12-seed OWN-EF rate, winner): {flips}")
        net = sum(L[("SWI", s_)][k]["correct"] for s_, k in pairs) - sum(L[("OWN", s_)][k]["correct"] for s_, k in pairs)
        da = fam_boot(pairs, lambda p: 100 * (float(L[("SWI", p[0])][p[1]]["correct"]) - float(L[("OWN", p[0])][p[1]]["correct"])))
        du = fam_boot(pairs, lambda p: S.U(float(L[("SWI", p[0])][p[1]]["correct"]), L[("SWI", p[0])][p[1]]["out_tokens"]) - S.U(float(L[("OWN", p[0])][p[1]]["correct"]), L[("OWN", p[0])][p[1]]["out_tokens"]))
        print(f"  {grp} pooled SWI − OWN: net {net:+d}; accuracy {da[0]:+.2f} [{da[1]:+.2f}, {da[2]:+.2f}]; utility {du[0]:+.2f} [{du[1]:+.2f}, {du[2]:+.2f}]")
        res[grp] = (net, da, du)
    ok = res["hard"][0] >= 6 and res["hard"][1][1] > 0 and res["hard"][2][1] > 0 and res["control"][0] >= -2
    print("  REGISTERED (SWI-R):", "SHOWN" if ok else "NOT SHOWN", "(HARD pooled net >= +6, accuracy and utility lower bounds > 0, CONTROL >= -2)")


if __name__ == "__main__":
    {"ids": ids, "score": score, "score_pool": score_pool}.get(sys.argv[1], lambda: run(sys.argv[2]))()
