"""PHP-OR-R (rloop E-0026, registered 2026-12-02 before any row; replaces E-0025, stopped at pre-flight): PHP-OR re-run under the CORRECTED OR grader, to identify the baseline the
import audit found unidentified (E-0001 / E-0005).  Identical to php_or.py (base = stored S0 seed-1 attempt; PHP hint "(Hint: The answer is
near to <previous answers>)."; stop when two consecutive answers agree or after two rounds; every round's tokens charged) except:
  * every value — the base, the hint, agreement, and each round — is read by the gold-independent poc/or_reader.read, and graded by
    run_nlopt.correct on that value (the same reader grades one attempt and ASC-2 in score());
  * fresh round seeds (SEED 73); each round stores its boxed content and the last 3,000 chars of its final.
usage: TIR_ENV=1 POC_BASE_URL=... python php_or_r.py run <set> [<set> ...]   |   python php_or_r.py score
Rows: results/x44/agg/php_or_r_<set>_s72.jsonl. Temporary files: sandboxes removed by Tool.close() inside tir_submit.solve."""
import json, os, sys, zlib, collections
from concurrent.futures import ThreadPoolExecutor, as_completed
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import tir_native as T
SEED, MAXR = 73, 2
HINT = "\n\n(Hint: The answer is near to {h}.)"


def cgrade(st):
    import or_reader as OR
    os.environ["NLOPT_SET"] = st; P, _prompt, _g = T.task(st)
    def G(p, final):
        v, ok = OR.correct(p, final)
        return {"pred": v, "correct": bool(ok)}
    return P, G


def run(st):
    import tir_submit as TS, vsimpl_or as V
    P, G = cgrade(st); _, prompt, _ = T.task(st)
    base = {z["id"]: z for z in map(json.loads, open(f"{T.R}/tirsub3_S0_{st}_medium_s1.jsonl"))}
    path = f"{T.R}/agg/php_or_r_{st}_s{SEED}.jsonl"; done = {json.loads(l)["id"] for l in open(path)} if os.path.exists(path) else set()

    def one(p):
        b = base[p["id"]]; g0 = G(p, b.get("final")); hist = [g0["pred"]]; rounds = []
        for r in range(MAXR):
            hs = ", ".join(str(x) for x in hist if x is not None) or "unknown"
            sd = SEED * 1000 + zlib.crc32(p["id"].encode()) % 997 + 300 * r
            f = TS.solve(prompt(p) + HINT.format(h=hs), "medium", sd, "S0", None)
            g = G(p, f["final"]) if f["finish"] == "submitted" else {"pred": None, "correct": False}
            rounds.append({"pred": g["pred"], "correct": bool(g["correct"]), "tokens": f["out_tokens"], "calls": f["calls"], "finish": f["finish"], "boxed": __import__("run_compute").boxed(f.get("final") or ""), "final": (f.get("final") or "")[-3000:]})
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
    print(f"PHP-OR-R {st}: {len(Z)} rows; base {100*sum(z['base_correct'] for z in Z)/len(Z):.1f}% -> PHP {100*sum(z['correct'] for z in Z)/len(Z):.1f}%; rounds {collections.Counter(len(z['rounds']) for z in Z)}", flush=True)


def score():
    """Registered read: on problems with a PHP-OR-R row AND stored S0 seeds 1/2/5: one attempt (seed 1), ASC-2 and PHP-OR-R, all read by
    or_reader; PHP − one and ASC-2 − PHP, accuracy and utility, paired bootstrap clustered by set (tir_score.ci).  Completeness: every
    problem in task(st) with a stored seed-1 attempt has exactly one row, else INCOMPLETE and nothing is compared.  Trace reads: rounds,
    finish reasons, hint copies (PHP's final value equals a value it was shown), regressions (base right -> PHP wrong) and repairs."""
    import tir_score as S, vsimpl_or as V
    res = collections.defaultdict(list); key = []; seeds = (1, 2, 5); tr = collections.Counter(); fin = collections.Counter()
    for st in V.SETS:
        P, G = cgrade(st)
        A = {s: {z["id"]: z for z in map(json.loads, open(f"{T.R}/tirsub3_S0_{st}_medium_s{s}.jsonl"))} for s in seeds}
        rows = [json.loads(l) for l in open(f"{T.R}/agg/php_or_r_{st}_s{SEED}.jsonl")]; c = collections.Counter(z["id"] for z in rows)
        want = {p["id"] for p in P if p["id"] in A[1]}
        if set(c) != want or any(v != 1 for v in c.values()):
            print(f"PHP-OR-R {st}: INCOMPLETE ({len(c)} unique of {len(want)})"); return
        Z = {z["id"]: z for z in rows}; PP = {p["id"]: p for p in P}
        for k in sorted(want):
            if not all(k in A[s] for s in seeds):
                continue
            gr = [G(PP[k], A[s][k].get("final")) for s in seeds]; toks = [int(A[s][k].get("out_tokens") or 0) for s in seeds]
            vals = [g["pred"] for g in gr]; ok = [g["correct"] for g in gr]; ne = lambda v: v is not None and v != ""
            if ne(vals[0]) and ne(vals[1]) and V.same({"one_pred": vals[0]}, {"one_pred": vals[1]}):
                asc = (float(ok[1]), toks[0] + toks[1])
            else:
                i = next((j for j in (2, 1, 0) if ne(vals[j])), None); asc = (float(ok[i]) if i is not None else 0.0, sum(toks))
            z = Z[k]; res["one"].append((float(ok[0]), toks[0])); res["asc"].append(asc); res["php"].append((float(z["correct"]), z["tokens"])); key.append(st)
            tr[f"rounds={len(z['rounds'])}"] += 1; fin.update(r["finish"] for r in z["rounds"])
            shown = [z["base_pred"]] + [r["pred"] for r in z["rounds"][:-1]]; last = next((r for r in reversed(z["rounds"]) if r["pred"] is not None), None)
            if last is not None and any(h is not None and V.same({"one_pred": last["pred"]}, {"one_pred": h}) for h in shown):
                tr["final copies a shown value"] += 1
            tr["repair (base wrong -> PHP right)"] += (not z["base_correct"]) and z["correct"]; tr["regression (base right -> PHP wrong)"] += z["base_correct"] and not z["correct"]
    n = len(key); print(f"PHP-OR-R: {n} problems")
    for a in ("one", "asc", "php"):
        r = res[a]; print(f"  {a:4s} acc {100*sum(x for x,_ in r)/n:.2f}%  tokens {sum(t for _,t in r)/n/1000:.2f}k  U {sum(S.U(*x) for x in r)/n:.2f}")
    for a, b in (("php", "one"), ("asc", "php")):
        print(f"  {a} − {b}: accuracy {S.ci([100*(x[0]-y[0]) for x, y in zip(res[a], res[b])], key)}  utility {S.ci([S.U(*x)-S.U(*y) for x, y in zip(res[a], res[b])], key)}")
    print("  traces:", dict(tr), "finish:", dict(fin))


if __name__ == "__main__":
    run_sets = sys.argv[2:]
    if sys.argv[1] == "run":
        for st in run_sets:
            run(st)
    elif sys.argv[1] == "score":
        score()
    else:
        raise SystemExit("usage: php_or_r.py run <set> ... | score")
