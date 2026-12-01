"""LADDER premise, descriptive execution of Codex's extracted brute / fast pairs (registered rule already decided by coverage: 14 / 30 < 20 -> stop).
Each pair runs in a fresh harness sandbox (tir_native.Tool), brute(n) and fast(n) at every ladder size, 60 s per call.  Reports the oracle check
against the statement's given values and the first tested size where brute != fast.  Usage (gs15): python ladder_run.py   No files kept: Tool.close()."""
import json, os, sys
from concurrent.futures import ThreadPoolExecutor
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import tir_native as T
PAIRS = "/NAS/SJ/POSTECH/nlp/host/collab/data/ladder30_pairs.json"


def call(tool, code, t=60):
    try:
        return tool.call(code, t)
    except TimeoutError:
        tool.kill(); return "TIMEOUT"
    except (BrokenPipeError, EOFError, OSError):
        tool.kill(); return "CRASH"


def one(x):
    tool = T.Tool(); res = {"id": x["id"], "rows": []}
    try:
        for n in x["ladder"]:
            row = {"n": n}
            for f in ("brute", "fast"):
                if tool.p is None or tool.p.poll() is not None:
                    tool.start(); tool.call("0", 120); call(tool, x["brute"]); call(tool, x["fast"])
                row[f] = call(tool, f"print(repr({f}({n!r})))").strip()[-200:]
            res["rows"].append(row)
    except Exception as e:
        res["error"] = type(e).__name__ + ": " + str(e)[:200]
    finally:
        tool.close()
    return res


if __name__ == "__main__":
    L = [x for x in json.load(open(PAIRS)) if x.get("usable")]
    with ThreadPoolExecutor(14) as ex:
        R = list(ex.map(one, L))
    G = {x["id"]: x for x in L}
    for r in R:
        given = {str(g.get("size")): str(g.get("value")) for g in G[r["id"]].get("given_sizes") or [] if isinstance(g, dict)}
        orc = [(row["n"], row["brute"], given[str(row["n"])]) for row in r["rows"] if str(row["n"]) in given]
        ok_orc = [b.strip("'\"") == v for _, b, v in orc]
        dis = next((row["n"] for row in r["rows"] if row["brute"] not in ("TIMEOUT", "CRASH") and row["fast"] not in ("TIMEOUT", "CRASH") and row["brute"] != row["fast"]), None)
        both = sum(row["brute"] not in ("TIMEOUT", "CRASH") and row["fast"] not in ("TIMEOUT", "CRASH") for row in r["rows"])
        print(json.dumps({"id": r["id"], "oracle_checks": len(orc), "oracle_ok": sum(ok_orc), "sizes_both_ran": both, "first_disagreement": dis, "error": r.get("error"), "rows": r["rows"]})[:900])
