"""EUL-LIB (PREREG_DIFF, 2026-11-30): are Project Euler's never-right problems partly missing fast primitives? The S0 arm of tir_submit (native tool,
answer submitted from the session, medium) with a small exact number-theory toolkit (poc/ntlib.py, fixed before any never-right statement was read)
importable in the sandbox and listed in the prompt (LIB), against the same arm without it (CTRL) on the same seeds.
Problems: the 57 Project Euler problems (dev 120 + fresh 50) with no right answer in the six stored S0 attempts (seeds 1-6); LIB also runs on the
other 113 (harm check, one seed). Rows: results/x44/lib/eullib_<arm>_s<seed>.jsonl.
usage: TIR_ENV=1 POC_BASE_URL=... python eul_lib.py <LIB|CTRL> <seed> <never|rest>   |   python eul_lib.py score
Temporary files: each session's sandbox (driver, ntlib.py copy) is removed by Tool.close() inside tir_submit.solve."""
import json, os, sys, zlib, shutil, collections
from concurrent.futures import ThreadPoolExecutor, as_completed
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import tir_native as T
import tir_submit as TS
import ma_effort as M
import run_compute as RC
OUT = os.path.join(T.R, "lib"); os.makedirs(OUT, exist_ok=True)
DOC = "Every function is exact (Python ints) unless a modulus is given.\n" + "\n".join(l for l in open(os.path.join(HERE, "ntlib.py")).read().split('"""')[1].split("\n") if l.startswith("  "))
LIBQ = ("\n\nIn the python tool, a module `ntlib` is importable (`import ntlib`). It provides exact, fast number-theory routines (tested):\n" + DOC +
        "\nUse it when it helps; you may also write your own code.")


class LibTool(T.Tool):
    def __init__(self):
        super().__init__()
        shutil.copy(os.path.join(HERE, "ntlib.py"), os.path.join(self.d.name, "ntlib.py"))
        open(self.f, "w").write(f"import sys as _sys\n_sys.path.insert(0, {self.d.name!r})\n" + T.DRIVER)


def ans(final):
    a = M.ans(final or "") or ""
    return RC.norm(a) if a else ""


def never():
    out = set()
    for st in ("euler", "eulert"):
        gold = {p["id"]: RC.norm(p["answer"]) for p in RC.problems(st)}; seen = collections.defaultdict(list)
        for s in range(1, 7):
            for l in open(f"{T.R}/tirsub3_S0_{st}_medium_s{s}.jsonl"):
                z = json.loads(l); seen[z["id"]].append(ans(z.get("final")) == gold[z["id"]])
        out |= {(st, k) for k, v in seen.items() if len(v) >= 6 and not any(v[:6])}
    return out


def run(arm, seed, which):
    if arm == "LIB":
        T.Tool = LibTool
    NV = never(); jobs = []
    for st in ("euler", "eulert"):
        P, prompt, _ = T.task(st)
        jobs += [(st, p, prompt) for p in P if ((st, p["id"]) in NV) == (which == "never")]
    path = f"{OUT}/eullib_{arm}_s{seed}.jsonl"; done = {(json.loads(l)["set"], json.loads(l)["id"]) for l in open(path)} if os.path.exists(path) else set()

    def one(j):
        st, p, prompt = j; gold = RC.norm(p["answer"]); sd = seed * 1000 + zlib.crc32(p["id"].encode()) % 997; err = ""
        for _ in range(2):
            try:
                z = TS.solve(prompt(p) + (LIBQ if arm == "LIB" else ""), "medium", sd, "S0", None); break
            except Exception as e:
                z = None; err = repr(e)[:300]
        if z is None:
            return {"set": st, "id": p["id"], "seed": seed, "arm": arm, "error": err, "correct": False, "out_tokens": 0}
        a = ans(z["final"]) if z["finish"] == "submitted" else ""
        uses = sum("ntlib" in c for c in z.get("codes", []))
        return {"set": st, "id": p["id"], "seed": seed, "arm": arm, "never": (st, p["id"]) in NV, "pred": a, "correct": bool(a) and a == gold,
                "out_tokens": z["out_tokens"], "calls": z["calls"], "finish": z["finish"], "ntlib_cells": uses,
                "codes": [c[:3000] for c in z.get("codes", [])], "outs": [o[:300] for o in z.get("outs", [])], "final": (z.get("final") or "")[-3000:]}
    with ThreadPoolExecutor(int(os.environ.get("TIR_WORKERS", 24))) as ex, open(path, "a") as f:
        for fu in as_completed([ex.submit(one, j) for j in jobs if (j[0], j[1]["id"]) not in done]):
            f.write(json.dumps(fu.result()) + "\n"); f.flush()
    Z = [json.loads(l) for l in open(path)]
    print(f"EUL-LIB {arm} s{seed} {which}: {sum(z['correct'] for z in Z)} right of {len(Z)}; ntlib used in {sum(z.get('ntlib_cells', 0) > 0 for z in Z)}", flush=True)


def score():
    import tir_score as S
    U = S.U; SEEDS = [int(x) for x in os.environ.get("LIBSEEDS", "61,62").split(",")]
    L = lambda a, s: {(json.loads(l)["set"], json.loads(l)["id"]): json.loads(l) for l in open(f"{OUT}/eullib_{a}_s{s}.jsonl")} if os.path.exists(f"{OUT}/eullib_{a}_s{s}.jsonl") else {}
    G = {(a, s): L(a, s) for a in ("LIB", "CTRL") for s in SEEDS}; NV = never()
    ks = sorted(k for k in NV if all(k in G[(a, s)] for a in ("LIB", "CTRL") for s in SEEDS))
    m = lambda a, k: sum(G[(a, s)][k]["correct"] for s in SEEDS) / len(SEEDS)
    print(f"EUL-LIB on the never-right problems: {len(ks)}; errors {sum('error' in G[(a, s)][k] for a in ('LIB', 'CTRL') for s in SEEDS for k in ks)}")
    for a in ("LIB", "CTRL"):
        for s in SEEDS:
            Z = [G[(a, s)][k] for k in ks]
            print(f"  {a} s{s}: right {sum(z['correct'] for z in Z)}, tokens {sum(z['out_tokens'] for z in Z)/len(Z)/1000:.1f}k, ntlib used {sum(z.get('ntlib_cells', 0) > 0 for z in Z)}, finish {dict(collections.Counter(z.get('finish') for z in Z))}")
    print("  DECISIVE LIB − CTRL accuracy (points, never-right, seeds pooled):", S.ci([100 * (m("LIB", k) - m("CTRL", k)) for k in ks]))
    right_lib = [(k, s) for s in SEEDS for k in ks if G[("LIB", s)][k]["correct"]]
    print(f"  LIB right answers using ntlib: {sum(G[('LIB', s)][k].get('ntlib_cells', 0) > 0 for k, s in right_lib)} of {len(right_lib)}; functions called:",
          dict(collections.Counter(fn for s in SEEDS for k in ks for c in G[("LIB", s)][k].get("codes", []) for fn in
                                   ("prime_pi", "prime_sum", "totient_sum", "mertens", "divisor_count_sum", "divisor_sum_sum", "berlekamp_massey", "linear_rec_nth", "binom_mod", "crt", "primes_upto") if "ntlib" in c and fn in c)))
    R = L("LIB", SEEDS[0])
    if R:
        rest = [k for k in R if k not in NV]
        if rest:
            import tir_score as S2
            S0 = collections.defaultdict(list)
            for st in ("euler", "eulert"):
                gold = {p["id"]: RC.norm(p["answer"]) for p in RC.problems(st)}
                for s in range(1, 7):
                    for l in open(f"{T.R}/tirsub3_S0_{st}_medium_s{s}.jsonl"):
                        z = json.loads(l); S0[(st, z["id"])].append(ans(z.get("final")) == gold[z["id"]])
            print(f"  harm check (LIB s{SEEDS[0]} on the other {len(rest)}): LIB {100*sum(R[k]['correct'] for k in rest)/len(rest):.1f}% vs stored S0 mean {100*sum(sum(S0[k][:6])/6 for k in rest)/len(rest):.1f}%;"
                  f" LIB − S0 {S2.ci([100*(R[k]['correct'] - sum(S0[k][:6])/6) for k in rest])}")


if __name__ == "__main__":
    score() if sys.argv[1] == "score" else run(sys.argv[1], int(sys.argv[2]), sys.argv[3])
