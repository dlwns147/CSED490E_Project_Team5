"""MUTVER premise (cycle 05, Claude-2; PREREG_DIFF): are MathConstraint self-written verifiers that KILL planted mutants of their own candidate
more precise acceptors than self-written verifiers in general?  Offline, CPU only, no model, stored OWN-EF rows (seeds 1-6).
Population: every (seed, instance) whose session defines a verify / check / valid function (XEXEC's rule, imported from xexec_mcst) and whose
final parses to a JSON list / dict that its own verifier accepts (returns True).  Mutants: fixed, problem-agnostic edits of that object
(MUTANTS below, at most 8, deduplicated, never equal to the candidate); the same verifier is run on each mutant (fresh subprocess, 20 s).
kill rate = mutants returning False / mutants returning a bool.  No benchmark label is used to make or filter mutants; the benchmark grade of the
CANDIDATE (graded rows) is used only for scoring.
Registered premise (fixed before running; revised after Codex's c05 review, before any run): HIGH = kill rate >= 0.75 with >= 4 bool results
(exceptions / time-outs are no result, never a kill).  PASS needs ALL of
  P1  precision(HIGH) − precision(all self-accepted) >= +20 points, instance-bootstrap 95% lower bound > 0 (official grading);
  P2  within-instance discrimination: over (right, wrong) pairs of self-accepted candidates of the same instance (seeds 1-6) that both have >= 1
      bool mutant result (others abstain, counted), P(kill right > kill wrong) (ties 1/2) >= 0.65 with instance-bootstrap lower bound > 0.5;
  P3  coverage: instances with a HIGH candidate >= 40% of ALL instances that have an OWN-EF row (the full population, not only self-accepted).
Reported but not in the rule: the same under corrected grading (correct_fix), extraction failures (no verifier / own result None / False),
AUROC of kill rate across candidates, per-mutant-type kill rates.
Pre-flight amendments (Codex, before any run): failure reasons recorded (timeout / exception / non-bool), never kills; complete-result sensitivity
and P2 abstentions reported; valid-preserving controls ('same' object, dict key order) reported; manifest and grade joins asserted.
Scope: a PASS supports only a predictive association of mutant-killing with correctness among RECOVERABLE verifiers (XEXEC extraction: top-level
defs/imports, last verify/check/valid function); a FAIL does not falsify mutation-qualified verification in general.  Neither estimates the
method's accuracy or utility (a selection policy would add no tokens beyond its attempts; vs PHP at exactly +2 accuracy points it must spend < 4k extra tokens).
usage (gs15 container): /root/venvs/mcsbx/bin/python mutverify_mcst.py run | score      Rows: results/x44/agg/mutver_mcst.jsonl
Temporary files: every verifier call uses xexec_mcst.call (TemporaryDirectory removed when the call returns); nothing else is written."""
import json, os, sys, copy, collections
from concurrent.futures import ThreadPoolExecutor
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import xexec_mcst as X
R = X.R; OUT = f"{R}/agg/mutver_mcst.jsonl"; MANF = f"{R}/agg/mutver_mcst_manifest.json"; SEEDS = range(1, 7)


def _num_paths(o, p=()):
    if isinstance(o, bool):
        return
    if isinstance(o, (int, float)):
        yield p
    elif isinstance(o, list):
        for i, v in enumerate(o):
            yield from _num_paths(v, p + (i,))
    elif isinstance(o, dict):
        for k, v in o.items():
            yield from _num_paths(v, p + (k,))


def _set(o, p, f):
    o = copy.deepcopy(o); t = o
    for q in p[:-1]:
        t = t[q]
    t[p[-1]] = f(t[p[-1]]); return o


def _lists(o, p=()):
    if isinstance(o, list):
        yield p, o
        for i, v in enumerate(o):
            yield from _lists(v, p + (i,))
    elif isinstance(o, dict):
        for k, v in o.items():
            yield from _lists(v, p + (k,))


def _at(o, p):
    for q in p:
        o = o[q]
    return o


def MUTANTS(a):
    """fixed edits, deterministic: (type, mutant)"""
    out = []; nums = list(_num_paths(a))
    if nums:
        for p in (nums[0], nums[len(nums) // 2], nums[-1]):
            out.append(("num+1", _set(a, p, lambda v: v + 1)))
        out.append(("num-1", _set(a, nums[len(nums) // 2], lambda v: v - 1)))
    ls = [(p, l) for p, l in _lists(a) if len(l) >= 2]
    if ls:
        p, l = max(ls, key=lambda x: len(x[1]))
        i = next((j for j in range(len(l) - 1) if l[j] != l[j + 1]), None)
        if i is not None:
            m = copy.deepcopy(a); t = _at(m, p); t[i], t[i + 1] = t[i + 1], t[i]; out.append(("swap", m))
        m = copy.deepcopy(a); _at(m, p).pop(); out.append(("drop", m))
        m = copy.deepcopy(a); t = _at(m, p); t.append(copy.deepcopy(t[0])); out.append(("dup", m))
    if isinstance(a, dict) and a:
        k = sorted(a, key=str)[0]; m = copy.deepcopy(a); m.pop(k); out.append(("dropkey", m))
    seen, res = {json.dumps(a, sort_keys=True)}, []
    for t, m in out:
        s = json.dumps(m, sort_keys=True)
        if s not in seen:
            seen.add(s); res.append((t, m))
    return res[:8]


RUNR = X.RUN.replace('print("XRES"', 'print("XTYPE", type(r).__name__); print("XRES"').replace("except TypeError:\n    r = None", "except TypeError as _e:\n    print('XTYPEERR'); r = None")
assert "XTYPEERR" in RUNR


def call(src, fn, ans):
    """X.call with a failure reason: returns (bool | None, reason)"""
    import subprocess, tempfile, re
    with tempfile.TemporaryDirectory() as d:     # removed when the call returns
        p = os.path.join(d, "x.py"); open(p, "w").write(RUNR.format(src=src, fn=fn))
        try:
            o = subprocess.run([sys.executable, p, json.dumps(ans)], capture_output=True, text=True, timeout=20, cwd=d)
        except subprocess.TimeoutExpired:
            return None, "timeout"
    m = re.findall(r"XRES (.*)", o.stdout)
    if not m:
        e = (o.stderr.strip().splitlines() or ["no output"])[-1]
        return None, "exception: " + e.split(":")[0][:40]
    v = json.loads(m[-1])
    if "XTYPEERR" in o.stdout:
        return None, "TypeError (signature / dependency)"
    return (v, "ok") if isinstance(v, bool) else (None, "non-bool " + (re.findall(r"XTYPE (\w+)", o.stdout) or ["?"])[-1])


def CONTROLS(a):
    """valid-preserving by construction: the identical object (verifier determinism) and, for dicts, the same object with keys reversed"""
    out = [("same", copy.deepcopy(a))]
    if isinstance(a, dict) and len(a) >= 2:
        out.append(("keyorder", dict(reversed(list(a.items())))))
    return out


def run():
    jobs = []
    for s in SEEDS:
        for z in map(json.loads, open(f"{R}/mcst_OWNEF_s{s}.jsonl")):
            a = X.parse(z.get("final"))
            src, fn = X.checker(z) if isinstance(a, (list, dict)) else (None, None)
            jobs.append((s, z["id"], src, fn, a))
    json.dump([[j[0], j[1]] for j in jobs], open(MANF, "w"))   # frozen manifest of raw OWN-EF rows

    def one(j):
        s, k, src, fn, a = j
        st = "no object" if not isinstance(a, (list, dict)) else "no verifier" if not src else None
        own, why = call(src, fn, a) if st is None else (None, st)
        r = {"seed": s, "id": k, "fn": fn, "status": st or (f"own verifier -> {own}" if own is not None else f"own verifier failed: {why}"), "own": own, "mut": [], "ctl": []}
        if own is True:
            r["mut"] = [dict(zip(("type", "res", "why"), (t, *call(src, fn, m)))) for t, m in MUTANTS(a)]
            r["ctl"] = [dict(zip(("type", "res", "why"), (t, *call(src, fn, m)))) for t, m in CONTROLS(a)]
        return r
    with ThreadPoolExecutor(int(os.environ.get("XW", 8))) as ex, open(OUT, "w") as f:
        for r in ex.map(one, jobs):
            f.write(json.dumps(r) + "\n")
    print("MUTVER rows", len(jobs))


def kill(r):
    b = [m["res"] for m in r["mut"] if m["res"] is not None]
    return (sum(v is False for v in b) / len(b) if b else None), len(b)


def evaluate(acc, ALL, y, tag, rule):
    """P1-P3 on a set of self-accepted candidates; y(r) -> label.  P2 estimand: pairs (right, wrong) of candidates of one instance that both
    have >= 1 bool mutant result; candidates without one abstain (counted)."""
    import random
    rng = random.Random(1); I = sorted(ALL)
    hi = [r for r in acc if kill(r)[0] is not None and kill(r)[1] >= 4 and kill(r)[0] >= 0.75]
    if not acc:
        print(f"[{tag}] no self-accepted candidates -> {'REGISTERED' if rule else 'verdict'}: FAIL"); return
    pa = sum(map(y, acc)) / len(acc); ph = sum(map(y, hi)) / len(hi) if hi else float("nan")
    A = collections.defaultdict(list); H = collections.defaultdict(list)
    for r in acc:
        A[r["id"]].append(y(r))
    for r in hi:
        H[r["id"]].append(y(r))
    bs = []
    for _ in range(4000):
        smp = [rng.choice(I) for _ in I]; a = [v for i in smp for v in A[i]]; h = [v for i in smp for v in H[i]]
        if h and a:
            bs.append(100 * (sum(h) / len(h) - sum(a) / len(a)))
    bs.sort(); lo, up = (bs[int(0.025 * len(bs))], bs[int(0.975 * len(bs)) - 1]) if bs else (float("nan"), float("nan"))
    W = collections.defaultdict(list); abst = 0
    for r in acc:
        k_ = kill(r)[0]
        if k_ is None:
            abst += 1
        else:
            W[r["id"]].append((k_, y(r)))
    mixed = {i: v for i, v in W.items() if any(t for _, t in v) and not all(t for _, t in v)}
    mixed_all = {i for i in A if len(set(A[i])) == 2}
    def pw(ids):
        num = den = 0.0
        for i in ids:
            for kr, tr in mixed[i]:
                for kw, tw in mixed[i]:
                    if tr and not tw:
                        num += 1.0 if kr > kw else 0.5 if kr == kw else 0.0; den += 1
        return num / den if den else float("nan")
    def pairs(cands):
        return sum(1 for a_ in cands for b_ in cands if a_[1] and not b_[1])
    allp = sum(pairs([(None, y(r)) for r in acc if r["id"] == i]) for i in mixed_all); elp = sum(pairs(mixed[i]) for i in mixed)
    mi = sorted(mixed); p2 = pw(mi) if mi else float("nan")
    b2 = sorted(pw([rng.choice(mi) for _ in mi]) for _ in range(2000)) if mi else [float("nan")]; l2 = b2[int(0.025 * len(b2))]
    cov = len({r["id"] for r in hi}) / max(1, len(ALL))
    ks = [(kill(r)[0], y(r)) for r in acc if kill(r)[0] is not None]
    pos = [k_ for k_, v in ks if v]; neg = [k_ for k_, v in ks if not v]
    au = sum(1.0 if q > n else 0.5 if q == n else 0.0 for q in pos for n in neg) / max(1, len(pos) * len(neg))
    print(f"[{tag}] self-accepted {len(acc)} (precision {100*pa:.1f}%); HIGH {len(hi)} (precision {100*ph:.1f}%)")
    print(f"  P1 precision(HIGH) − precision(all) {100*(ph-pa):+.1f} [{lo:+.1f}, {up:+.1f}]")
    print(f"  P2 P(kill right > kill wrong) {p2:.3f} (lower {l2:.3f}) over {len(mi)} instances; {len(mixed_all)} instances have right and wrong self-accepted candidates; {abst} candidates abstain (no bool mutant result); pairs eligible {elp} of {allp}, excluded {allp - elp}")
    print(f"  P3 coverage {100*cov:.1f}% of {len(ALL)} instances;  AUROC across candidates {au:.3f} (right {len(pos)}, wrong {len(neg)}; mean kill {sum(pos)/max(1,len(pos)):.2f} vs {sum(neg)/max(1,len(neg)):.2f})")
    ok = bool(hi) and 100 * (ph - pa) >= 20 and lo > 0 and p2 >= 0.65 and l2 > 0.5 and cov >= 0.40
    print(f"  {'REGISTERED (official grading)' if rule else 'verdict under the same rule (not registered)'}:", "PASS" if ok else "FAIL")


def score():
    GL = {s: [json.loads(l) for l in open(f"{R}/mcst_OWNEF_s{s}.graded.jsonl")] for s in SEEDS}
    assert all(len({g["id"] for g in GL[s]}) == len(GL[s]) for s in SEEDS), "duplicate graded rows"
    GR = {s: {g["id"]: g for g in GL[s]} for s in SEEDS}
    MAN = [tuple(x) for x in json.load(open(MANF))]   # manifest persisted at run time
    assert len(MAN) == len(set(MAN)), "duplicate manifest rows"
    raw = [json.loads(l) for l in open(OUT)]; keys = [(r["seed"], r["id"]) for r in raw]
    assert len(keys) == len(set(keys)) and set(keys) == set(MAN), "result rows do not match the manifest (incomplete or duplicated run)"
    assert all(k in GR[s] and "correct" in GR[s][k] and "correct_fix" in GR[s][k] for s, k in MAN), "grade join incomplete"
    rows = raw; ALL = {k for _, k in MAN}
    print(f"MUTVER rows {len(rows)} (manifest-complete); instances {len(ALL)};", dict(collections.Counter(r["status"] for r in rows).most_common()))
    acc = [r for r in rows if r["own"] is True]
    yo = lambda r: bool(GR[r["seed"]][r["id"]]["correct"]); yf = lambda r: bool(GR[r["seed"]][r["id"]]["correct_fix"])
    evaluate(acc, ALL, yo, "official", True)
    evaluate(acc, ALL, yf, "corrected grading", False)
    full = [r for r in acc if r["mut"] and all(m["res"] is not None for m in r["mut"])]
    evaluate(full, ALL, yo, "sensitivity: candidates whose every mutant returned a bool, official", False)
    print("  grading discordance among self-accepted (official != corrected):", sum(yo(r) != yf(r) for r in acc))
    cc = collections.Counter((m["type"], m["res"]) for r in acc for m in r.get("ctl", []))
    print("  valid-preserving controls (type, result):", dict(cc), "— rejecting 'same' = non-deterministic / stateful verifier")
    print("  failure reasons (own verifier):", dict(collections.Counter(r["status"] for r in rows if "failed" in r["status"]).most_common(8)))
    print("  failure reasons (mutants):", dict(collections.Counter(m["why"] for r in acc for m in r["mut"] if m["res"] is None).most_common(8)))
    by = collections.defaultdict(lambda: [0, 0, 0])
    for r in acc:
        for m in r["mut"]:
            by[m["type"]][0] += 1; by[m["type"]][1] += m["res"] is False; by[m["type"]][2] += m["res"] is None
    print("  per mutant type (n, killed, no result):", dict(by))


if __name__ == "__main__":
    run() if sys.argv[1] == "run" else score()
