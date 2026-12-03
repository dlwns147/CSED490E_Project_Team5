# Preregistration — E-0033: G1LADDER-2, depth-only ladder on stored G1 dev failures (zero GPU)

- Type: discriminative
- Target claims: C-0036, C-0037 (and C-0026)
- Replaces E-0031 (pre-flight STOP). Frozen: targets.json sha256 420d7d8d4246c993…, targets_sha.json (body hashes) b4034ec69f7611f7…, script sha256 5a4df2fa808cdf82…

## Design, KA and decision rule (verbatim from the script)
```
"""G1LADDER-2 (rloop E-0033, registered 2026-12-02 before any check; replaces E-0031, stopped at Codex pre-flight; claims C-0036 / C-0037;
untracked, dev only).  Pre-flight fixes (host/collab/reviews/preflight_e0031_by_codex.md):
  * options are APPENDED after the complete original header (imports first; the header already sets maxHeartbeats 0, kept at every
    level), and only maxRecDepth varies:  L0 = header unchanged (Lean default maxRecDepth 512);  L1 = + set_option maxRecDepth 8192;
    L2 = + set_option maxRecDepth 100000;
  * every attempt is compiled ALONE (no shared file between attempts), with one fixed wall budget T = 600 s for the compile and the same
    file carries `#print axioms <the theorem>`; full output (first 4,000 chars) is kept;
  * L0 REPRODUCES only if the process ends, the output has >= 1 error and EVERY error line is a recursion-depth error; any other L0 outcome is
    classified 'non-reproduction' (other errors), 'accepted at L0' (build drift) or 'infrastructure' (timeout / no output), and leaves the ladder;
  * ACCEPTED (any level) = return code 0, no error line, the stored body is byte-identical to the frozen target (sha256), the body has no
    native_decide / ofReduceBool / sorry / axiom / implemented_by / extern, and the `#print axioms` line for THIS theorem lists only
    propext / Classical.choice / Quot.sound (or no axioms);
  * known-answer test first (Codex's candidate): header + `def ladderProbe : Nat -> Bool | 0 => true | n + 1 => (ladderProbe n && true)`,
    theorem ka : ladderProbe 3000 = true := by decide.  KA PASSES iff L0 gives only recursion-depth errors AND L2 is ACCEPTED.  If it fails,
    the experiment is INFEASIBLE as designed (reported; no claim change);
  * decision, scoped to C-0036's note (recovery at exactly N = 10^4 with only depth raised):
      >= 1 reproduced 10^4 attempt ACCEPTED at L1 or L2  -> C-0036 SUPPORTED as an existence result (that artifact was depth-limited);
      0 recoveries at 10^4 with every eligible 10^4 check completed -> "no recovery within the frozen ladder" (neither C-0036 nor C-0037
      is decided; zero recovery does not establish invalidity);  any 10^4 check incomplete / infrastructure -> INCONCLUSIVE.
    Other N strata are reported descriptively, with statement-level denominators (attempts are clustered by statement).
usage: python g1ladder2.py ka | check <L0|L1|L2> [shard i/n] | report.   Lean scratch files are written to run_lean._TMP (node /tmp) and
deleted after each compile; results go only to this folder."""
import json, os, re, sys, hashlib, subprocess, tempfile, collections
from concurrent.futures import ThreadPoolExecutor
```

## Budget
- 0 GPU-h; <= 120 CPU-h on Slurm CPU (`--wrap`).
