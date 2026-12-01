"""P-PHP (PREREG_DIFF registration, cycle 15, Claude): provenance-weighted stopping inside Progressive-Hint Prompting on Project Euler.
Theory (ADOPT-FIT, HINT-DIST): a hinted re-solve copies the shown answer mostly where it cannot compute; on stored HINT-PROBE rows an agreement whose
final value appears among the numbers printed by the session's own executed code ("computed") had precision 81.4% (86), an agreement without it 24.4%
(41) — likelihood ratios ≈ 1.9 and ≈ 0.14.  PHP stops on any agreement.
One run (fresh seed 90, base = the stored S0 seed-5 attempt, PHP-EUL's hint sentence and round rule, 170 Euler problems) yields both policies:
  PHP    the paper's rule (stop at two consecutive equal answers, at most two hinted rounds)
  P-PHP  identical, except that an UNCOMPUTED agreement in round 1 triggers one independent (unhinted) attempt; its answer replaces the agreed one
         only if it was submitted AND computed; otherwise the agreed answer stands.
Every generated token is charged (base included, as in PHP-EUL).  Registered rule (fixed before running): P-PHP − PHP utility paired 95% lower bound
> 0 AND accuracy difference >= −1 point -> shown; else not shown.  Reported: trigger count, provenance precision on the new seed (out-of-sample check
of the 81% / 24% split), flips, tokens.
usage (gs15, TIR_ENV=1): python pphp_eul.py run <shard> <nshards> | score      Rows: results/x44/agg/pphp_eul_s90_<shard>.jsonl
Temporary files: tir_submit.solve closes its Tool (sbx_tir_* removed)."""
import json, os, sys, zlib, glob, collections, time
from concurrent.futures import ThreadPoolExecutor, as_completed
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import tir_native as T, run_compute as RC, ma_effort as M, hint_probe as HP
SEED, MAXR = int(os.environ.get('PP_SEED', 90)), 2
HINT = "\n\n(Hint: The answer is near to {h}.)"
ans = lambda f: (lambda a: RC.norm(a) if a else "")(M.ans(f or "") or "")


def computed(a, outs):
    """the same predicate as HINT-PROBE's pred_in_outputs (exact string equality with whole numeric tokens of the executed outputs), so the fitted
    likelihood ratios and this run use one definition"""
    return bool(a) and any(t == a for t in HP.WNUM.findall(" ".join(outs or [])))


def run(shard, nsh):
    import tir_submit as TS
    assert os.environ.get("TIR_ENV") == "1"
    jobs = []
    for st in ("euler", "eulert"):
        P, prompt, _ = T.task(st); base = {z["id"]: z for z in map(json.loads, open(f"{T.R}/tirsub3_S0_{st}_medium_s5.jsonl"))}
        jobs += [(st, p, prompt, base[p["id"]]) for p in P if p["id"] in base]
    assert len(jobs) == 170
    jobs = jobs[shard::nsh]; path = f"{T.R}/agg/pphp_eul_s{SEED}_{shard}.jsonl"
    done = {(json.loads(l)["set"], json.loads(l)["id"]) for l in open(path) if "error" not in json.loads(l)} if os.path.exists(path) else set()
    t0 = time.monotonic(); DEADLINE = float(os.environ.get("PP_DEADLINE_S", 4500))

    def one(j):
        st, p, prompt, b = j; gold = RC.norm(p["answer"])
        if time.monotonic() - t0 > DEADLINE:
            return None
        try:
            hist = [ans(b.get("final")) if b.get("finish") == "submitted" else ""]; rounds = []      # submitted-only base, as every fresh answer
            for r in range(MAXR):
                hs = ", ".join(x for x in hist if x) or "unknown"
                f = TS.solve(prompt(p) + HINT.format(h=hs), "medium", SEED * 1000 + zlib.crc32(p["id"].encode()) % 997 + 300 * r, "S0", None)
                a = ans(f["final"]) if f["finish"] == "submitted" else ""
                rounds.append({"pred": a, "correct": bool(a) and a == gold, "tokens": f["out_tokens"], "finish": f["finish"], "computed": computed(a, f.get("outs"))})
                same = bool(a) and a == hist[-1]; hist.append(a)
                if same:
                    break
            last = next((x for x in reversed(rounds) if x["pred"]), None)
            php_ok = last["correct"] if last else (bool(hist[0]) and hist[0] == gold)
            assert isinstance(b.get("out_tokens"), int) and b["out_tokens"] >= 0, "base token count missing"
            btok = b["out_tokens"]; php_tok = btok + sum(x["tokens"] for x in rounds)
            trig = len(rounds) == 1 and rounds[0]["pred"] and rounds[0]["pred"] == hist[0] and not rounds[0]["computed"]
            ind = None; pp_ok, pp_tok = php_ok, php_tok
            if trig:
                g = TS.solve(prompt(p), "medium", SEED * 1000 + zlib.crc32(p["id"].encode()) % 997 + 700, "S0", None)
                ia = ans(g["final"]) if g["finish"] == "submitted" else ""; ic = computed(ia, g.get("outs"))
                ind = {"pred": ia, "correct": bool(ia) and ia == gold, "computed": ic, "tokens": g["out_tokens"], "finish": g["finish"]}
                pp_tok = php_tok + g["out_tokens"]
                if ia and ic:
                    pp_ok = ind["correct"]
            return {"set": st, "id": p["id"], "base_pred": hist[0], "base_correct": bool(hist[0]) and hist[0] == gold, "rounds": rounds, "triggered": bool(trig),
                    "independent": ind, "php_correct": php_ok, "php_tokens": php_tok, "pphp_correct": pp_ok, "pphp_tokens": pp_tok}
        except Exception as e:
            return {"set": st, "id": p["id"], "error": repr(e)[:200]}
    with ThreadPoolExecutor(int(os.environ.get("TIR_WORKERS", 24))) as ex, open(path, "a") as fo:
        for fu in as_completed([ex.submit(one, j) for j in jobs if (j[0], j[1]["id"]) not in done]):
            if fu.result() is not None:
                fo.write(json.dumps(fu.result()) + "\n"); fo.flush()
    print("P-PHP shard", shard, "rows", sum(1 for _ in open(path)), flush=True)


def score():
    import math, tir_score as S
    Z = [json.loads(l) for f in sorted(glob.glob(f"{T.R}/agg/pphp_eul_s{SEED}_*.jsonl")) for l in open(f)]
    import random
    want = set()
    for st in ("euler", "eulert"):
        P, _, _ = T.task(st); base = {z["id"] for z in map(json.loads, open(f"{T.R}/tirsub3_S0_{st}_medium_s5.jsonl"))}
        want |= {(st, p["id"]) for p in P if p["id"] in base}
    ok = [z for z in Z if "error" not in z]; c = collections.Counter((z["set"], z["id"]) for z in ok)
    tokbad = [z for z in ok if not all(isinstance(z[t], (int, float)) and math.isfinite(z[t]) and z[t] >= 0 for t in ("php_tokens", "pphp_tokens"))]
    if set(c) != want or any(v != 1 for v in c.values()) or tokbad:
        print(f"P-PHP: INCONCLUSIVE — {len(c)} / 170 problems complete (dups {sum(v > 1 for v in c.values())}, error rows {len(Z) - len(ok)})"); return
    R = {(z["set"], z["id"]): z for z in ok}; ks = sorted(R); key = [k[1] for k in ks]
    for a in ("php", "pphp"):
        print(f"  {a.upper():5s} acc {100*sum(R[k][a+'_correct'] for k in ks)/170:.2f}%  tokens {sum(R[k][a+'_tokens'] for k in ks)/170/1000:.2f}k  U {sum(S.U(float(R[k][a+'_correct']), R[k][a+'_tokens']) for k in ks)/170:.2f}")
    agr = [R[k] for k in ks if len(R[k]["rounds"]) == 1 and R[k]["rounds"][0]["pred"] and R[k]["rounds"][0]["pred"] == R[k]["base_pred"]]
    for comp in (True, False):
        s = [z for z in agr if z["rounds"][0]["computed"] == comp]
        print(f"  round-1 agreements {'computed' if comp else 'NOT computed'}: {len(s)}, base right {sum(z['base_correct'] for z in s)} ({100*sum(z['base_correct'] for z in s)/max(1,len(s)):.1f}%)")
    tr = [R[k] for k in ks if R[k]["triggered"]]
    print(f"  triggered {len(tr)}: independent attempt submitted+computed {sum(bool(z['independent'] and z['independent']['pred'] and z['independent']['computed']) for z in tr)}, right {sum(bool(z['independent'] and z['independent']['correct']) for z in tr)}; flips P-PHP vs PHP: +{sum(z['pphp_correct'] and not z['php_correct'] for z in tr)} / −{sum(z['php_correct'] and not z['pphp_correct'] for z in tr)}")
    da = S.ci([100 * (float(R[k]["pphp_correct"]) - float(R[k]["php_correct"])) for k in ks], key)
    du = S.ci([S.U(float(R[k]["pphp_correct"]), R[k]["pphp_tokens"]) - S.U(float(R[k]["php_correct"]), R[k]["php_tokens"]) for k in ks], key)
    print(f"  P-PHP − PHP: accuracy {da}; utility {du}")
    acc = sum(float(R[k]["pphp_correct"]) - float(R[k]["php_correct"]) for k in ks) / 170 * 100
    ud = [S.U(float(R[k]["pphp_correct"]), R[k]["pphp_tokens"]) - S.U(float(R[k]["php_correct"]), R[k]["php_tokens"]) for k in ks]
    rng = random.Random(1); bs = sorted(sum(rng.choice(ud) for _ in ud) / len(ud) for _ in range(4000)); ulo = bs[100]
    print("  REGISTERED:", "SHOWN" if ulo > 0 and acc >= -1 else "NOT SHOWN", "(utility lower bound > 0 and accuracy >= −1)")


def score_pool():
    """P-PHP-R: the confirmatory verdict is seed 91 ALONE (prospective); seeds 90 + 91 pooled are reported as exploratory (seed 90 chose the replication)"""
    import math, random, tir_score as S
    want = set()
    for st in ("euler", "eulert"):
        P, _, _ = T.task(st); base = {z["id"] for z in map(json.loads, open(f"{T.R}/tirsub3_S0_{st}_medium_s5.jsonl"))}
        want |= {(st, p["id"]) for p in P if p["id"] in base}
    R = {}
    for sd in (90, 91):
        Z = [json.loads(l) for f in sorted(glob.glob(f"{T.R}/agg/pphp_eul_s{sd}_*.jsonl")) for l in open(f)]
        ok = [z for z in Z if "error" not in z]; c = collections.Counter((z["set"], z["id"]) for z in ok)
        bad = [z for z in ok if not all(isinstance(z[t], (int, float)) and math.isfinite(z[t]) and z[t] >= 0 for t in ("php_tokens", "pphp_tokens"))]
        if set(c) != want or any(v != 1 for v in c.values()) or bad:
            print(f"P-PHP-R: INCONCLUSIVE — seed {sd}: {len(c)} / {len(want)} problems, dups {sum(v > 1 for v in c.values())}, bad tokens {len(bad)}"); return
        R[sd] = {(z["set"], z["id"]): z for z in ok}
    def boot_lo(u, key):
        g = collections.defaultdict(list)
        for x, kk in zip(u, key):
            g[kk].append(x)
        gs = list(g.values()); rng = random.Random(1)
        bs = sorted(sum(sum(v) for v in s_) / sum(len(v) for v in s_) for s_ in ([rng.choice(gs) for _ in gs] for _ in range(4000))); return bs[100]
    for label, seeds in (("seed 91 (CONFIRMATORY)", (91,)), ("seeds 90 + 91 pooled (exploratory)", (90, 91))):
        rows = [(sd, k, R[sd][k]) for sd in seeds for k in sorted(want)]
        d = [100 * (float(z["pphp_correct"]) - float(z["php_correct"])) for _, _, z in rows]
        u = [S.U(float(z["pphp_correct"]), z["pphp_tokens"]) - S.U(float(z["php_correct"]), z["php_tokens"]) for _, _, z in rows]
        key = [k for _, k, _ in rows]; tr = [z for _, _, z in rows if z["triggered"]]
        agr = [z for _, _, z in rows if len(z["rounds"]) == 1 and z["rounds"][0]["pred"] and z["rounds"][0]["pred"] == z["base_pred"]]
        cp = [z for z in agr if z["rounds"][0]["computed"]]; nc = [z for z in agr if not z["rounds"][0]["computed"]]
        print(f"[{label}] n = {len(rows)}: PHP {100*sum(z['php_correct'] for _,_,z in rows)/len(rows):.2f}% @ {sum(z['php_tokens'] for _,_,z in rows)/len(rows)/1000:.2f}k; "
              f"P-PHP {100*sum(z['pphp_correct'] for _,_,z in rows)/len(rows):.2f}% @ {sum(z['pphp_tokens'] for _,_,z in rows)/len(rows)/1000:.2f}k; triggered {len(tr)}, flips +{sum(z['pphp_correct'] and not z['php_correct'] for z in tr)} / −{sum(z['php_correct'] and not z['pphp_correct'] for z in tr)}; "
              f"agreement precision computed {100*sum(z['base_correct'] for z in cp)/max(1,len(cp)):.1f}% ({len(cp)}), uncomputed {100*sum(z['base_correct'] for z in nc)/max(1,len(nc)):.1f}% ({len(nc)})")
        print(f"   P-PHP − PHP: accuracy {S.ci(d, key)}; utility {S.ci(u, key)}")
        if seeds == (91,):
            ulo = boot_lo(u, key); acc = sum(d) / len(d)
            print("   REGISTERED (P-PHP-R, seed 91 alone):", "SHOWN" if ulo > 0 and acc >= -1 else "NOT SHOWN", f"(utility lower bound {ulo:+.2f})")


if __name__ == "__main__":
    run(int(sys.argv[2]), int(sys.argv[3])) if sys.argv[1] == "run" else (score_pool() if sys.argv[1] == "score_pool" else score())
