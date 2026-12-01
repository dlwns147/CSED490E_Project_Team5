"""PHP-OR (PREREG_DIFF, 2026-12-01): Progressive-Hint Prompting (Zheng et al., arXiv 2304.09797, ICML AI4MATH 2024) as the recent baseline for the OR
values-only recipe. Base answer = the stored S0 seed-1 attempt (the recipe's first attempt); then PHP rounds: the S0 arm of tir_submit (unchanged) with
the question followed by PHP's hint sentence "(Hint: The answer is near to <previous answers>)." — the paper's format; stop when two consecutive answers
are the same (the paper's rule) or after two rounds. Every round's tokens are charged.
usage: TIR_ENV=1 POC_BASE_URL=... python php_or.py run <set> [<set> ...]   |   python php_or.py score
Rows: results/x44/agg/php_or_<set>_s71.jsonl. Temporary files: sandboxes removed by Tool.close() inside tir_submit.solve."""
import json, os, sys, zlib, collections
from concurrent.futures import ThreadPoolExecutor, as_completed
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import tir_native as T
SEED, MAXR = 71, 2
HINT = "\n\n(Hint: The answer is near to {h}.)"
PHPCODE = bool(os.environ.get("PHPCODE"))      # PHP+code (12-01): the hint also shows the code behind the most recent answer
CODEH = "\nThe code that produced the most recent of these answers:{c}"

def code_block(codes, outs):
    sub = [j for j, c in enumerate(codes or []) if len(c) > 200 or "submit(" not in c][-2:]
    return "".join(f"\n```python\n{codes[j][:2000]}\n```\nIts output: {((outs or [''])[j] if j < len(outs or []) else '')[:300]}" for j in sub)



def run(st):
    import tir_submit as TS, vsimpl_or as V
    os.environ["NLOPT_SET"] = st; P, prompt, grade = T.task(st)
    base = {z["id"]: z for z in map(json.loads, open(f"{T.R}/tirsub3_S0_{st}_medium_s1.jsonl"))}
    path = f"{T.R}/agg/php_or_{st}_s{SEED}{'_c' if PHPCODE else ''}.jsonl"; done = {json.loads(l)["id"] for l in open(path)} if os.path.exists(path) else set()

    def one(p):
        b = base[p["id"]]; g0 = grade(p, b.get("final") or ""); hist = [g0["pred"]]; rounds = []; lastc = (b.get("codes"), b.get("outs"))
        for r in range(MAXR):
            hs = ", ".join(str(x) for x in hist if x is not None) or "unknown"
            sd = SEED * 1000 + zlib.crc32(p["id"].encode()) % 997 + 300 * r
            f = TS.solve(prompt(p) + HINT.format(h=hs) + (CODEH.format(c=code_block(*lastc)) if PHPCODE else ""), "medium", sd, "S0", None)
            g = grade(p, f["final"]) if f["finish"] == "submitted" else {"pred": None, "correct": False}
            lastc = (f.get("codes"), f.get("outs")); rounds.append({"pred": g["pred"], "correct": bool(g["correct"]), "tokens": f["out_tokens"], "calls": f["calls"], "finish": f["finish"]})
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
    print(f"PHP-OR {st}: {len(Z)} rows; base {100*sum(z['base_correct'] for z in Z)/len(Z):.1f}% -> PHP {100*sum(z['correct'] for z in Z)/len(Z):.1f}%; rounds {collections.Counter(len(z['rounds']) for z in Z)}", flush=True)


def score():
    import tir_score as S, vsimpl_or as V
    U = S.U; R3 = {(z["set"], z["id"]): z for z in map(json.loads, open(f"{T.R}/agg/recipe3_or_s51.jsonl"))}
    Z = {}
    for st in V.SETS:
        f = f"{T.R}/agg/php_or_{st}_s{SEED}.jsonl"
        if os.path.exists(f):
            Z.update({(st, z["id"]): z for z in map(json.loads, open(f))})
    ks = sorted(k for k in Z if k in R3); key = [k[0] for k in ks]
    one = {k: sum(U(float(c), t) for c, t in zip(R3[k]["cand_correct"], R3[k]["att_tokens"])) / 2 for k in ks}
    rec = {k: U(float(R3[k]["correct"]), sum(R3[k]["att_tokens"]) + R3[k]["agg_tokens"]) for k in ks}
    php = {k: U(float(Z[k]["correct"]), Z[k]["tokens"]) for k in ks}
    acc = lambda d: sum(d.values()) / len(d)
    print(f"PHP-OR: {len(ks)} problems; ONE {100*sum(sum(R3[k]['cand_correct'])/2 for k in ks)/len(ks):.2f}%  RECIPE {100*sum(R3[k]['correct'] for k in ks)/len(ks):.2f}%  PHP {100*sum(Z[k]['correct'] for k in ks)/len(ks):.2f}%")
    print(f"  tokens per problem: ONE {sum(sum(R3[k]['att_tokens'])/2 for k in ks)/len(ks)/1000:.2f}k RECIPE {sum(sum(R3[k]['att_tokens']) + R3[k]['agg_tokens'] for k in ks)/len(ks)/1000:.2f}k PHP {sum(Z[k]['tokens'] for k in ks)/len(ks)/1000:.2f}k")
    print("  DECISIVE RECIPE − PHP utility (by set):", S.ci([rec[k] - php[k] for k in ks], key), "; accuracy", S.ci([100 * (float(R3[k]['correct']) - float(Z[k]['correct'])) for k in ks], key))
    print("  PHP − ONE utility (by set):", S.ci([php[k] - one[k] for k in ks], key))
    ch = collections.Counter((Z[k]["base_correct"], Z[k]["correct"]) for k in ks); print("  PHP base -> final (right?):", dict(ch), "rounds", dict(collections.Counter(len(Z[k]["rounds"]) for k in ks)))


if __name__ == "__main__":
    score() if sys.argv[1] == "score" else [run(st) for st in sys.argv[2:]]
