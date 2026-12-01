"""PHP-MCST (PREREG_DIFF, 2026-12-01): Progressive-Hint Prompting on MathConstraint, completing the PHP map over the three families. Base answer = the
stored OWN-EF seed-13 attempt (RECIPE3's first MathConstraint attempt); PHP rounds = mcst_run.solve_own (unchanged) with the problem followed by the
paper's hint sentence carrying the previous answers (each cut to 1,500 characters); stop when two consecutive answers are equal (whitespace-insensitive)
or after two rounds; seed 75. Compared with RECIPE3's MathConstraint arm (OWN-EF seeds 13 / 14 + code-shown aggregation on disagreements, seed 53).
usage: TIR_ENV=1 POC_BASE_URL=... python mcst_php.py run | score   (score after mcst_grade.py has graded results/x44/mcst_PHP_s75.jsonl)
Temporary files: every session's sandbox is removed by Tool.close() inside mcst_run.solve_own."""
import json, os, re, sys, zlib, collections
from concurrent.futures import ThreadPoolExecutor, as_completed
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
os.environ.setdefault("TIR_ENV", "1")
import mcst_run as MR
R = MR.R; SEED, MAXR = 75, 2; OUT = f"{R}/mcst_PHP_s{SEED}.jsonl"
HINT = "\n\n(Hint: The answer is near to {h}.)"
norm = lambda s: re.sub(r"\s+", "", s or "").upper()


def run():
    P = {p["name"]: p for p in MR.problems()}; B = {z["id"]: z for z in map(json.loads, open(f"{R}/mcst_OWNEF_s13.jsonl"))}
    done = {json.loads(l)["id"] for l in open(OUT)} if os.path.exists(OUT) else set()

    def one(k):
        b = B[k]; hist = [(b.get("final") or "").strip()]; rounds = []
        for r in range(MAXR):
            hs = "; ".join(x[-1500:] for x in hist if x) or "unknown"
            z = MR.solve_own(P[k]["prompt"] + HINT.format(h=hs), "medium", SEED * 1000 + zlib.crc32(k.encode()) % 997 + 300 * r)
            f = (z.get("final") or "").strip(); rounds.append({"final": f[-3000:], "tokens": z["out_tokens"], "calls": z["calls"], "finish": z["finish"]})
            same = bool(f) and norm(f) == norm(hist[-1]); hist.append(f)
            if same:
                break
        last = next((x["final"] for x in reversed(rounds) if x["final"]), hist[0])
        return {"id": k, "final": last, "base_final": hist[0][-3000:], "rounds": rounds, "out_tokens": int(b.get("out_tokens") or 0) + sum(x["tokens"] for x in rounds)}
    with ThreadPoolExecutor(int(os.environ.get("TIR_WORKERS", 48))) as ex, open(OUT, "a") as fo:
        for fu in as_completed([ex.submit(one, k) for k in sorted(B) if k in P and k not in done]):
            try:
                fo.write(json.dumps(fu.result()) + "\n"); fo.flush()
            except Exception as e:
                print("ERROR row", repr(e)[:200], flush=True)
    print("PHP-MCST rows", sum(1 for _ in open(OUT)), flush=True)


def score():
    import tir_score as S
    U = S.U; G = lambda f: {g["id"]: g for g in map(json.loads, open(f"{R}/{f}.graded.jsonl"))}
    GA, GB, GZ, GP = G("mcst_OWNEF_s13"), G("mcst_OWNEF_s14"), G("mcst_AGG1314_s53"), G("mcst_PHP_s75")
    A = {z["id"]: z for z in map(json.loads, open(f"{R}/mcst_OWNEF_s13.jsonl"))}; B = {z["id"]: z for z in map(json.loads, open(f"{R}/mcst_OWNEF_s14.jsonl"))}
    Zg = {z["id"]: z for z in map(json.loads, open(f"{R}/mcst_AGG1314_s53.jsonl"))}; PH = {z["id"]: z for z in map(json.loads, open(OUT))}
    ks = sorted(k for k in GP if k in GA and k in GB); key = [k.rsplit("__", 1)[0] for k in ks]
    c = lambda g: float(bool(g["correct"]))
    rec = {k: (c(GZ[k]), A[k]["out_tokens"] + B[k]["out_tokens"] + Zg[k]["out_tokens"]) if k in Zg else (c(GA[k]), A[k]["out_tokens"] + B[k]["out_tokens"]) for k in ks}
    php = {k: (c(GP[k]), PH[k]["out_tokens"]) for k in ks}
    print(f"PHP-MCST: {len(ks)} instances; base(s13) {100*sum(c(GA[k]) for k in ks)/len(ks):.1f}%  RECIPE(code) {100*sum(rec[k][0] for k in ks)/len(ks):.1f}%  PHP {100*sum(php[k][0] for k in ks)/len(ks):.1f}%")
    print(f"  tokens: RECIPE {sum(rec[k][1] for k in ks)/len(ks)/1000:.2f}k  PHP {sum(php[k][1] for k in ks)/len(ks)/1000:.2f}k")
    print("  DECISIVE RECIPE(code) − PHP accuracy:", S.ci([100 * (rec[k][0] - php[k][0]) for k in ks], key), "; utility", S.ci([U(*rec[k]) - U(*php[k]) for k in ks], key))
    print("  PHP base -> final (right?):", dict(collections.Counter((bool(GA[k]["correct"]), bool(GP[k]["correct"])) for k in ks)), "rounds", dict(collections.Counter(len(PH[k]["rounds"]) for k in ks)))


if __name__ == "__main__":
    run() if sys.argv[1] == "run" else score()
