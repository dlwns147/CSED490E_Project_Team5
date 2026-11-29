"""EUL-T600 (PREREG_DIFF, 2026-11-29): is a wrong Project Euler attempt compute-limited or algorithm-limited?
The S0 arm of poc/tir_submit.py unchanged except the python cell limit: 600 s instead of 60 s, and the tool description says so
("time out after 600.0 seconds"). Also records the wall-clock seconds spent in tool cells per attempt (tool_s) and the number of time-outs.
Rows go to results/x44/t600/tirsub3_S0_<set>_medium_s<seed>.jsonl (the 60 s rows are not touched).
usage: TIR_ENV=1 POC_BASE_URL=... python eul_t600.py <set> <seed>      (sets: euler eulert)
Temporary files: sandboxes are removed by Tool.close() inside tir_submit.solve."""
import os, sys, threading, time
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import tir_native as T
T.TOOL_S = int(os.environ.get("T600_S", 600))
T.SYS = T.SYS.replace("time out after 60.0 seconds", f"time out after {T.TOOL_S}.0 seconds"); assert f"{T.TOOL_S}.0 seconds" in T.SYS
import tir_submit as TS
TS.R = os.path.join(T.R, "t600"); os.makedirs(TS.R, exist_ok=True)
_loc = threading.local(); _run = T.Tool.run


def run_timed(self, code):
    t0 = time.time(); o = _run(self, code)
    _loc.s = getattr(_loc, "s", 0.0) + time.time() - t0
    if isinstance(o, str) and o.startswith("Execution timed out"):
        _loc.n = getattr(_loc, "n", 0) + 1
    return o


T.Tool.run = run_timed
_solve = TS.solve


def solve_timed(*a, **k):
    _loc.s = 0.0; _loc.n = 0
    z = _solve(*a, **k); z["tool_s"] = round(_loc.s, 1); z["timeouts"] = _loc.n
    return z


TS.solve = solve_timed

if __name__ == "__main__":
    TS.main("S0", sys.argv[1], "medium", int(sys.argv[2]))
