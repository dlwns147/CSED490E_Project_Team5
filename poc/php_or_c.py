"""PHP-OR-C (rloop E-0025, registered 2026-12-02 before any row): PHP-OR re-run under the CORRECTED OR grader, to identify the baseline the
import audit found unidentified (E-0001 / E-0005).  Identical to php_or.py (base = stored S0 seed-1 attempt; PHP hint "(Hint: The answer is
near to <previous answers>)."; stop when two consecutive answers agree or after two rounds; every round's tokens charged) except:
  * every grade — the base, the hint values and each round — uses or_regrade.grader's corrected rule (old last-number grade, else the sympy
    value of a symbolic boxed answer under the same RN.correct tolerance), so the hint carries the corrected value;
  * fresh round seeds (SEED 72) and each round's final text is stored (last 3,000 chars) so the row can be re-graded later.
usage: TIR_ENV=1 POC_BASE_URL=... python php_or_c.py run <set> [<set> ...]   |   python php_or_c.py score
Rows: results/x44/agg/php_or_c_<set>_s72.jsonl. Temporary files: sandboxes removed by Tool.close() inside tir_submit.solve."""
import json, os, sys, zlib, collections
from concurrent.futures import ThreadPoolExecutor, as_completed
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import tir_native as T
SEED, MAXR = 72, 2
HINT = "\n\n(Hint: The answer is near to {h}.)"


def cgrade(st):
    from or_regrade import grader
    P, PP, grade, g = grader(st)
    def G(p, final):
        ok, v = g(p["id"], final or "")
        return {"pred": v, "correct": bool(ok)}
    return P, G


def run(st):
    import tir_submit as TS, vsimpl_or as V
    P, G = cgrade(st); _, prompt, _ = T.task(st)
    base = {z["id"]: z for z in map(json.loads, open(f"{T.R}/tirsub3_S0_{st}_medium_s1.jsonl"))}
    path = f"{T.R}/agg/php_or_c_{st}_s{SEED}.jsonl"; done = {json.loads(l)["id"] for l in open(path)} if os.path.exists(path) else set()

    def one(p):
        b = base[p["id"]]; g0 = G(p, b.get("final")); hist = [g0["pred"]]; rounds = []
        for r in range(MAXR):
            hs = ", ".join(str(x) for x in hist if x is not None) or "unknown"
            sd = SEED * 1000 + zlib.crc32(p["id"].encode()) % 997 + 300 * r
            f = TS.solve(prompt(p) + HINT.format(h=hs), "medium", sd, "S0", None)
            g = G(p, f["final"]) if f["finish"] == "submitted" else {"pred": None, "correct": False}
            rounds.append({"pred": g["pred"], "correct": bool(g["correct"]), "tokens": f["out_tokens"], "calls": f["calls"], "finish": f["finish"], "final": (f.get("final") or "")[-3000:]})
            same = g["pred"] is not None and hist[-1] is not None and V.same({"one_pred": g["pred"]}, {"one_pred": hist[-1]})
            hist.append(g["pred"])
            if same:
                break
        last = next((x for x in reversed(rounds) if x["pred"] is not None), None)
        correct = last["correct"] if last else bool(g0["correct"])
        return {"set": st, "id": p["id"], "base_pred": g0["pred"], "base_correct": bool(g0["correct"]), "base_tokens": int(b.get("out_tokens") or 0),
                "rounds": rounds, "correct": correct, "tokens": int(b.get("out_tokens") or 0) + sum(x["tokens"] for x in rounds)}
    with ThreadPoolExecutor(int(os.environ.get("TIR_WORKERS", 24))) as ex, open(path, "a") as fo:
        for fu in as_completed([ex.submit(one, p) for p in P if p["id"] in base and p["id"] not in done]):
            try:
                fo.write(json.dumps(fu.result()) + "\n"); fo.flush()
            except Exception as e:
                print("ERROR row", st, repr(e)[:200], flush=True)
    Z = [json.loads(l) for l in open(path)]
    print(f"PHP-OR-C {st}: {len(Z)} rows; base {100*sum(z['base_correct'] for z in Z)/len(Z):.1f}% -> PHP {100*sum(z['correct'] for z in Z)/len(Z):.1f}%; rounds {collections.Counter(len(z['rounds']) for z in Z)}", flush=True)


def score():
    """Registered read: on problems with a PHP-OR-C row AND stored S0 seeds 1/2/5, corrected one attempt (seed 1), corrected ASC-2, PHP-OR-C;
    PHP − one and ASC-2 − PHP, accuracy and utility, paired bootstrap clustered by set (tir_score.ci).  Completeness: every problem of the
    stored seed-1 file must have exactly one row, else INCOMPLETE and no comparison is printed."""
    import tir_score as S, vsimpl_or as V
    from or_regrade import grader
    res = collections.defaultdict(list); key = []; seeds = (1, 2, 5)
    for st in V.SETS:
        P, PP, grade, g = grader(st)
        A = {s: {z["id"]: z for z in map(json.loads, open(f"{T.R}/tirsub3_S0_{st}_medium_s{s}.jsonl"))} for s in seeds}
        rows = [json.loads(l) for l in open(f"{T.R}/agg/php_or_c_{st}_s{SEED}.jsonl")]; c = collections.Counter(z["id"] for z in rows)
        want = {p["id"] for p in P if p["id"] in A[1]}
        if set(c) != want or any(v != 1 for v in c.values()):
            print(f"PHP-OR-C {st}: INCOMPLETE ({len(c)} unique of {len(want)})"); return
        Z = {z["id"]: z for z in rows}
        for k in sorted(want):
            if not all(k in A[s] for s in seeds):
                continue
            new = [g(k, A[s][k].get("final")) for s in seeds]; toks = [int(A[s][k].get("out_tokens") or 0) for s in seeds]
            vals = [p for _, p in new]; ok = [c for c, _ in new]; ne = lambda v: v is not None and v != ""
            if ne(vals[0]) and ne(vals[1]) and V.same({"one_pred": vals[0]}, {"one_pred": vals[1]}):
                asc = (float(ok[1]), toks[0] + toks[1])
            else:
                i = next((j for j in (2, 1, 0) if ne(vals[j])), None); asc = (float(ok[i]) if i is not None else 0.0, sum(toks))
            res["one"].append((float(ok[0]), toks[0])); res["asc"].append(asc); res["php"].append((float(Z[k]["correct"]), Z[k]["tokens"])); key.append(st)
    n = len(key); print(f"PHP-OR-C: {n} problems")
    for a in ("one", "asc", "php"):
        r = res[a]; print(f"  {a:4s} acc {100*sum(x for x,_ in r)/n:.2f}%  tokens {sum(t for _,t in r)/n/1000:.2f}k  U {sum(S.U(*x) for x in r)/n:.2f}")
    for a, b in (("php", "one"), ("asc", "php")):
        print(f"  {a} − {b}: accuracy {S.ci([100*(x[0]-y[0]) for x, y in zip(res[a], res[b])], key)}  utility {S.ci([S.U(*x)-S.U(*y) for x, y in zip(res[a], res[b])], key)}")


if __name__ == "__main__":
    run_sets = sys.argv[2:]
    if sys.argv[1] == "run":
        for st in run_sets:
            run(st)
    else:
        score()
