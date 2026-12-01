"""MCOP (collab cycle 07, Codex-3; PREREG_DIFF registration): does asking for a CONSTRUCTION RULE — base object, extension operator, validity test,
run as a chain up to the requested size — beat direct construction (OWN-EF) on MathConstruct families the model fails at every size?
Arms (same harness: tir_submit_fmt.solve = OWN-EF, the benchmark's format parser at submit; same seed 21 for both arms; gpt-oss-120b medium):
  OWN   OWN-EF unchanged (SF_EXTRA empty)
  OPER  OWN-EF + OPER_TEXT below (the only difference)
Population (frozen from stored rows before any MCOP row): HARD = every instance of the 14 families whose instances are each right in < 50% of the 12
stored OWN-EF seeds (tirsubf_OWN_mcong_medium_s1..12); CONTROL = every instance of 10 other families drawn with random.Random(109).
Registered rule (fixed before running): on HARD, OPER − OWN net right instances >= +3 AND paired accuracy and utility 95% lower bounds > 0
(bootstrap by family) -> the construction-rule interface helps; on CONTROL, OPER − OWN accuracy must be >= −3 points; otherwise not shown.
Reported: per-arm accuracy, mean tokens, calls, utility; compliance (OPER sessions whose code defines base / extend / valid and runs a chain);
the 12-seed stored OWN-EF rate as context; failure types (format, wrong object, no submit).
usage (gs15, TIR_ENV=1): python mcop.py ids | run <OWN|OPER> | score       Rows: results/x44/agg/mcop_<arm>_s21.jsonl
Temporary files: tir_submit_fmt.solve closes its Tool (sbx_tir_* removed) in a finally block; nothing else is written."""
import json, os, sys, zlib, random, collections
from concurrent.futures import ThreadPoolExecutor, as_completed
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
os.environ.setdefault("TIR_ENV", "1")
import tir_native as T
R = T.R; SEED = 21; IDS = f"{R}/agg/mcop_ids.json"
OPER_TEXT = (" Build the object by a construction rule that grows with the size parameter: in the session define base() returning a valid object for "
             "the smallest size you can handle, extend(n, x) that turns a valid object x for size n into a valid object for a larger size, and valid(n, x) "
             "that tests every condition the problem states; then run the chain from base() up to the requested size, checking valid at every step, and "
             "submit the object for the requested size.")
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
    os.environ["SF_EXTRA"] = OPER_TEXT if arm == "OPER" else ""
    T.Tool.run = _rec_run
    import tir_submit_fmt as SF, run_compute as RC
    P, prompt, grade = T.task("mcong"); X = json.load(open(IDS)); want = set(X["hard"]) | set(X["control"])
    path = f"{R}/agg/mcop_{arm}_s{SEED}.jsonl"; done = {json.loads(l)["id"] for l in open(path)} if os.path.exists(path) else set()

    def one(p):
        _TL.log = []
        try:
            z = SF.solve(prompt(p), "medium", SEED * 1000 + zlib.crc32(p["id"].encode()) % 997, RC._MC[p["id"]])
        except Exception as e:
            z = {"final": "", "out_tokens": 0, "calls": 0, "finish": "error " + repr(e)[:200], "fmt": []}
        z.update(id=p["id"], arm=arm, **grade(p, z["final"])); z["final"] = z["final"][-3000:]
        z["codes"] = [c for c, _ in _TL.log]; z["outs"] = [o for _, o in _TL.log]
        return z
    with ThreadPoolExecutor(int(os.environ.get("TIR_WORKERS", 36))) as ex, open(path, "a") as f:
        for fu in as_completed([ex.submit(one, p) for p in P if p["id"] in want and p["id"] not in done]):
            f.write(json.dumps(fu.result()) + "\n"); f.flush()
    print("MCOP", arm, "rows", sum(1 for _ in open(path)), flush=True)


def score():
    import re, tir_score as S
    X = json.load(open(IDS)); L = {a: {z["id"]: z for z in map(json.loads, open(f"{R}/agg/mcop_{a}_s{SEED}.jsonl"))} for a in ("OWN", "OPER")}
    for grp in ("hard", "control"):
        ks = [k for k in X[grp] if k in L["OWN"] and k in L["OPER"]]; key = [fam_of(k) for k in ks]
        print(f"MCOP {grp}: {len(ks)} / {len(X[grp])} instances with both arms; stored 12-seed OWN-EF rate {100*sum(X['rate12'][k] for k in ks)/max(1,len(ks)):.1f}%")
        for a in ("OWN", "OPER"):
            r = [L[a][k] for k in ks]
            print(f"  {a:4s} acc {100*sum(z['correct'] for z in r)/len(r):.1f}%  tokens {sum(z['out_tokens'] for z in r)/len(r)/1000:.2f}k  calls {sum(z.get('calls', 0) for z in r)/len(r):.1f}  U {sum(S.U(float(z['correct']), z['out_tokens']) for z in r)/len(r):.2f}  finish {dict(collections.Counter(z['finish'] for z in r))}")
        net = sum(L["OPER"][k]["correct"] for k in ks) - sum(L["OWN"][k]["correct"] for k in ks)
        da = S.ci([100 * (float(L["OPER"][k]["correct"]) - float(L["OWN"][k]["correct"])) for k in ks], key)
        du = S.ci([S.U(float(L["OPER"][k]["correct"]), L["OPER"][k]["out_tokens"]) - S.U(float(L["OWN"][k]["correct"]), L["OWN"][k]["out_tokens"]) for k in ks], key)
        print(f"  OPER − OWN: net {net:+d} instances; accuracy {da}; utility {du}")
        comp = sum(all(re.search(rf"def\s+{n}\s*\(", " ".join(L['OPER'][k].get('codes') or [])) for n in ("base", "extend", "valid")) for k in ks)
        print(f"  OPER compliance (defines base / extend / valid): {comp} / {len(ks)}")
    print("  (registered rule read from the HARD lines: net >= +3 and both lower bounds > 0; CONTROL accuracy difference >= −3)")


if __name__ == "__main__":
    {"ids": ids, "score": score}.get(sys.argv[1], lambda: run(sys.argv[2]))()
