# HAGeo-409 public-data figure-build diagnosis

Date: 2026-11-28 (Asia/Seoul). Repository baseline: `0f7b80b252a97f66d7bda7894349b8b9af4bd119`.
This is a diagnostic probe, not a benchmark or a change to the team's 284-row result.

**Environment and input**

- Existing Python 3.12.3 environment: repository `.venv`.
- Added Newclid 2.0.2, SciPy 1.18.1 and PyArrow 26.0.1, with their dependencies.
  `python -m pip check` passes. The additional direct requirements are in
  [requirements-geometry.txt](requirements-geometry.txt).
- Source: [HAGeo-IMO/HAGeo-409](https://huggingface.co/datasets/HAGeo-IMO/HAGeo-409).
  Revision: `22b9f421f641fc4aae1977221bf889dfce8aee44`.
- Download: `HAGeo-409.parquet`, 173434 bytes, SHA-256
  `6e23990b4f7b20b82d7fc44ff192a9149e430a58a7824bad266b6622d2675df9`.
- All 409 unique problem IDs and all eight requested IDs were checked.
- The AlphaGeometry field is converted by adding omitted output point names only when
  Newclid's expected arity exactly matches. Goals and construction names are unchanged.
  Conversion is idempotent on all 409 rows. The four `eq_trapezoid` constructions are
  retained and flagged as unknown; they are not replaced by a weaker construction.
- The team's original `conv.py`, frozen rows, and certificate archive are unavailable.
  These public derived rows must not be represented as the team's frozen kit.

**Method**

[h409_diagnose.py](h409_diagnose.py) calls the existing `geo_closure.figure(dsl, seed)`
with seeds 0, 1 and 2, and also builds a triangle/midpoint positive control.
Both Newclid's builder RNG and NumPy's legacy global RNG are seeded, since Newclid's
intersection selector uses both. BLAS/OpenMP threads are capped at one.

The final detailed run uses a 5-second per-worker build budget; an earlier 30-second
budget run is also preserved. The parent has a five-second termination grace period.
This bounds diagnosis, not the proving CPU budget. Trace wrappers record clause calls,
exceptions and numerical goal checks without changing construction/proof rules.
No proof search or Lean compilation was performed.

**Results (same classification on seeds 0, 1 and 2)**

| Problem ID | Existing figure-builder result | Diagnosis |
|---|---|---|
| 1999USAMOp6 | `KeyError: eq_trapezoid` | Missing construction in Newclid 2.0.2 |
| 2014ARMOg9p6 | `KeyError: eq_trapezoid` | Missing construction in Newclid 2.0.2 |
| 2017ARMOg9p2 | `KeyError: eq_trapezoid` | Missing construction in Newclid 2.0.2 |
| 2019RMMp2 | `KeyError: eq_trapezoid` | Missing construction in Newclid 2.0.2 |
| 2007USATSTp5 | Successful figure construction | Historical failure not reproduced on these public inputs |
| 2015USATSTp6 | Successful figure construction | Historical failure not reproduced on these public inputs |
| 2019KoMaLA736 | `AttributeError: 'LineNum' object has no attribute 'y'` | Point/line name collision |
| 2020POGCHAMPp2 | Timeout at 5 seconds and at the earlier 30-second budget | Repeated construction/goal rejection; see controlled probe below |

The positive control passes. The existing root hull sanity check also passes (16/16 reference results, 0/2 MR false alarms). A successful figure build is not a proof or a kit-counted row.
In particular, the historical claim that all eight fail with `IndexError` is not reproduced
in this public-input environment.

**2019KoMaLA736: confirmed name-collision diagnosis**

The failing clause is `o1 = circumcenter o1 a ab ac`.
Newclid names a line by concatenating endpoint names, while this problem also defines
points named `ab`, `ac`, `ba`, `bc`, `ca`, `cb`.
In the installed package, `symbols_graph.py`'s `add_node` and `names2points` share a
name-to-node map across node types. Construction prerequisite lookup can therefore
supply a Line where a Point is required.

A controlled variant consistently renames all point tokens to `pt0`, `pt1`, etc.,
including all references and the goal. It passes on all three seeds (about 0.18-0.22 s).
The original data and production modules remain unchanged. The name mapping is saved.
This is a confirmed diagnostic workaround, not a newly certified benchmark result.

**2020POGCHAMPp2: numerical-goal rejection, not just slow construction**

A separate `no-goal` probe disables Newclid's final goal filter while preserving all
construction clauses. It builds on all three seeds in about 0.21-0.23 s.
Evaluating the original `cyclic t a b c` goal on each resulting figure returns false.
The positive control's goal remains true.

A three-second instrumented seed-0 probe recorded 166 false goal checks and no true
goal check, alongside retries for coincident/too-distant points. Newclid retries the
whole problem when a constructed figure fails the numerical goal.

The source prose specifies an arc midpoint and an either/or intersection conclusion;
the AlphaGeometry field has less explicit branch selection and one goal.
This supports investigating translation/branch selection, but does not establish which
semantic correction is valid, nor prove the universally quantified claim false.
Disabling the goal filter is diagnostic only and must never count as a successful row.

**Reproduce from the repository root**

```bash
source .venv/bin/activate
python -m pip install -r side/requirements-geometry.txt
python side/h409_diagnose.py prepare --revision 22b9f421f641fc4aae1977221bf889dfce8aee44
python side/h409_diagnose.py run --seeds 0,1,2 --timeout 5
python side/h409_diagnose.py run --variant renamed --ids 2019KoMaLA736 --seeds 0,1,2 --timeout 15
python side/h409_diagnose.py run --variant no-goal --ids 2020POGCHAMPp2 --seeds 0,1,2 --timeout 10
```

The root PoC requirements must already be installed, as in the root README.
A repeat with the same variant/ID/seed overwrites those diagnostic files.

**Local artifacts (excluded from Git by side/.gitignore)**

Under `side/local/h409_public/`:
- `HAGeo-409.parquet`, `source.json`, `environment.txt`: original download, hash,
  revision and complete installed-package snapshot.
- `rows.jsonl`, `targets.jsonl`: normalized inputs, original AlphaGeometry strings,
  and every transformation/unsupported-construction flag.
- `diagnostics/`: final per-seed JSON, logs and summary.
- `diagnostics_30s/` and `diagnostics_initial/`: preserved earlier bounded runs.
- `diagnostics_renamed/`, `diagnostics_no-goal/`: isolated controlled variants.
- `goal_probe.json`: the three-second seed-0 goal/retry trace.

**Next work**

1. Verify the intended isosceles-trapezoid point ordering before implementing a missing
   construction or alias. Do not replace it with a generic trapezoid.
2. Design a point-name-safe adapter, preserving a reversible mapping for certificates.
3. Compare the 2020 source statement, its two intersection branches, and the team's
   frozen DSL before proposing a semantic repair.
4. Obtain the team kit and compare input strings; use its checker and soundness controls
   before claiming additional solved rows.
