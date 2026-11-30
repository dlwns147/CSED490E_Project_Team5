"""MCST-AGG20 (PREREG_DIFF, 2026-11-30): MCST-AGG with gpt-oss-20b — the 20B aggregator (code shown, mcst_agg.py unchanged) and the 20B judge
(mcst_run.judge unchanged) on the stored 20B OWN-EF pair (seeds 1 / 2, results/x44/oss20/). Only the folder differs, so no 120B row is touched.
usage: TIR_ENV=1 POC_BASE_URL=... python mcst_agg20.py agg <seed> | judge   |   python mcst_agg20.py score   (MAGG="1,2,<seed>")
Temporary files: sandboxes removed by Tool.close() / Session.close() in the called solvers."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
os.environ.setdefault("TIR_ENV", "1")
import mcst_run as M
M.R = os.path.join(M.R, "oss20"); os.makedirs(M.R, exist_ok=True)
import mcst_agg as A
A.R = M.R
import tir_native as _T
_call = _T.Tool.call


def _guarded(self, code, t):
    """amendment 2026-11-30 18:3x: a sandbox line that is not JSON (seen once in the 20B judge run) is treated like a crashed session —
    the process is restarted and the model is told so (tir_native.Tool.run does the same for EOF / OSError); nothing else changes"""
    try:
        return _call(self, code, t)
    except ValueError:
        self.kill(); return "The session produced unreadable output and was restarted; variables are lost."


_T.Tool.call = _guarded

if __name__ == "__main__":
    if sys.argv[1] == "agg":
        A.run(1, 2, int(sys.argv[2]))
    elif sys.argv[1] == "judge":
        M.judge(1, 2)
    else:
        A.score()
