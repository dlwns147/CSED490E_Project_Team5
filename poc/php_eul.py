"""PHP-EUL (PREREG_DIFF, 2026-12-01): Progressive-Hint Prompting on Project Euler, the family where the content rule says the aggregator should see the
candidates' code, not their values. Base answer = the stored S0 seed-5 attempt (RECIPE3's first Euler attempt); PHP rounds with the S0 arm of tir_submit
(unchanged), the paper's hint sentence, stop at two consecutive equal answers or after two rounds; seed 73. Compared with RECIPE3's Euler arm (S0 seeds
5 / 6 + code-shown aggregation on disagreements, seed 52). Every round's tokens are charged.
usage: TIR_ENV=1 POC_BASE_URL=... python php_eul.py run <shard> <nshards>   |   python php_eul.py score
Rows: results/x44/agg/php_eul_s73_<shard>.jsonl. Temporary files: sandboxes removed by Tool.close() inside tir_submit.solve."""
import json, os, sys, zlib, glob, collections
from concurrent.futures import ThreadPoolExecutor, as_completed
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import tir_native as T
import run_compute as RC
import ma_effort as M
SEED, MAXR = int(os.environ.get("PHPSEED", 73)), 2      # PHP-CODE2 (12-01): seed 74
HINT = "\n\n(Hint: The answer is near to {h}.)"
PHPCODE = bool(os.environ.get("PHPCODE"))      # PHP+code (12-01): the hint also shows the code behind the most recent answer
CODEH = "\nThe code that produced the most recent of these answers:{c}"

def code_block(codes, outs):
    sub = [j for j, c in enumerate(codes or []) if len(c) > 200 or "submit(" not in c][-2:]
    return "".join(f"\n```python\n{codes[j][:2000]}\n```\nIts output: {((outs or [''])[j] if j < len(outs or []) else '')[:300]}" for j in sub)

ans = lambda f: (lambda a: RC.norm(a) if a else "")(M.ans(f or "") or "")


def run(shard, nsh):
    import tir_submit as TS
    jobs = []
    for st in ("euler", "eulert"):
        P, prompt, _ = T.task(st); base = {z["id"]: z for z in map(json.loads, open(f"{T.R}/tirsub3_S0_{st}_medium_s5.jsonl"))}
        jobs += [(st, p, prompt, base[p["id"]]) for p in P if p["id"] in base]
    jobs = jobs[shard::nsh]; path = f"{T.R}/agg/php_eul_s{SEED}{'c' if PHPCODE else ''}_{shard}.jsonl"
    done = {(json.loads(l)["set"], json.loads(l)["id"]) for l in open(path)} if os.path.exists(path) else set()

    def one(j):
        st, p, prompt, b = j; gold = RC.norm(p["answer"]); hist = [ans(b.get("final"))]; rounds = []; lastc = (b.get("codes"), b.get("outs"))
        for r in range(MAXR):
            hs = ", ".join(x for x in hist if x) or "unknown"
            f = TS.solve(prompt(p) + HINT.format(h=hs) + (CODEH.format(c=code_block(*lastc)) if PHPCODE else ""), "medium", SEED * 1000 + zlib.crc32(p["id"].encode()) % 997 + 300 * r, "S0", None)
            a = ans(f["final"]) if f["finish"] == "submitted" else ""
            lastc = (f.get("codes"), f.get("outs")); rounds.append({"pred": a, "correct": bool(a) and a == gold, "tokens": f["out_tokens"], "calls": f["calls"], "finish": f["finish"]})
            same = bool(a) and a == hist[-1]; hist.append(a)
            if same:
                break
        last = next((x for x in reversed(rounds) if x["pred"]), None)
        return {"set": st, "id": p["id"], "base_pred": hist[0], "base_correct": bool(hist[0]) and hist[0] == gold, "rounds": rounds,
                "correct": last["correct"] if last else (bool(hist[0]) and hist[0] == gold), "tokens": int(b.get("out_tokens") or 0) + sum(x["tokens"] for x in rounds)}
    with ThreadPoolExecutor(int(os.environ.get("TIR_WORKERS", 24))) as ex, open(path, "a") as fo:
        for fu in as_completed([ex.submit(one, j) for j in jobs if (j[0], j[1]["id"]) not in done]):
            try:
                fo.write(json.dumps(fu.result()) + "\n"); fo.flush()
            except Exception as e:
                print("ERROR row", repr(e)[:200], flush=True)
    Z = [json.loads(l) for l in open(path)]
    print(f"PHP-EUL shard {shard}: {len(Z)} rows; base {100*sum(z['base_correct'] for z in Z)/len(Z):.1f}% -> PHP {100*sum(z['correct'] for z in Z)/len(Z):.1f}%", flush=True)


def score():
    import tir_score as S
    U = S.U; R3 = {(z["set"], z["id"]): z for z in map(json.loads, open(f"{T.R}/agg/recipe3_euler_s52.jsonl"))}
    Z = {(z["set"], z["id"]): z for f in glob.glob(f"{T.R}/agg/php_eul_s{SEED}_*.jsonl") for z in map(json.loads, open(f))}
    ks = sorted(k for k in Z if k in R3)
    print(f"PHP-EUL: {len(ks)} problems; ONE {100*sum(sum(R3[k]['cand_correct'])/2 for k in ks)/len(ks):.1f}%  RECIPE(code) {100*sum(R3[k]['correct'] for k in ks)/len(ks):.1f}%  PHP {100*sum(Z[k]['correct'] for k in ks)/len(ks):.1f}%")
    print(f"  tokens: RECIPE {sum(sum(R3[k]['att_tokens']) + R3[k]['agg_tokens'] for k in ks)/len(ks)/1000:.1f}k  PHP {sum(Z[k]['tokens'] for k in ks)/len(ks)/1000:.1f}k")
    print("  DECISIVE RECIPE(code) − PHP accuracy:", S.ci([100 * (float(R3[k]["correct"]) - float(Z[k]["correct"])) for k in ks]))
    print("  utility RECIPE − PHP:", S.ci([U(float(R3[k]["correct"]), sum(R3[k]["att_tokens"]) + R3[k]["agg_tokens"]) - U(float(Z[k]["correct"]), Z[k]["tokens"]) for k in ks]),
          "; PHP − base attempt accuracy:", S.ci([100 * (float(Z[k]["correct"]) - float(Z[k]["base_correct"])) for k in ks]))
    print("  PHP base -> final (right?):", dict(collections.Counter((Z[k]["base_correct"], Z[k]["correct"]) for k in ks)), "rounds", dict(collections.Counter(len(Z[k]["rounds"]) for k in ks)))


if __name__ == "__main__":
    score() if sys.argv[1] == "score" else run(int(sys.argv[2]), int(sys.argv[3]))
