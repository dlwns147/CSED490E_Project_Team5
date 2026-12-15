# Why SPEC does not work

**SPEC often succeeds at writing the mathematical requirement but fails to carry it into executable code.** It also changes how models use solver APIs, introducing failures into programs that CHEAP already solved correctly. For more complex problems, the formulation itself frequently preserves the original misunderstanding.

I examined all 26 THINK-right/SPEC-wrong units, all 10 SPEC-right units, and 45 additional units across models and tasks. The additional sample contains 36 CHEAP-right regressions and nine other silent failures.

The strongest evidence comes from three different patterns.

- **q4b MAMO** writes integer domains correctly, then creates continuous variables and calls nonexistent objective methods.
- **q8b MAMO** sometimes writes exactly the missing mathematical constraint, then translates it incorrectly. Many other records contain no extracted formulation at all.
- **goss MAMO** often writes and implements the correct mathematics, then fails when retrieving the objective value.

These call for different interventions.

## 1. Why SPEC breaks CHEAP-right programs

Counts below are conditional on the reviewed CHEAP-right/SPEC-wrong units. Runtime failures overlap with formulation and implementation defects.

| Model | Task | Reviewed | Runtime errors | Output/parsing losses | Main observation |
|---|---|---:|---:|---:|---|
| q4b | MAMO | 8 | 6 | 1 | Invented objective methods and continuous variables |
| q4b | OptiBench | 2 | 1 | 1 | Objective API and integer-domain mismatch |
| q4b | BWOR | 1 | 1 | 0 | Table lookup replaced by linear objective |
| q4b | LogiOR | 1 | 1 | 0 | Wrong display budget and nonexistent `BinaryVar` |
| q8b | MAMO | 8 | 5 | 3 | Expression retrieval and labeled output |
| q8b | OptiBench | 2 | 2 | 0 | Expression retrieval and symbolic constraint bound |
| q8b | LogiOR | 1 | 1 | 0 | Expression retrieval |
| q8b | OptC | 1 | 1 | 0 | Generator passed directly to CP-SAT `Add` |
| goss | MAMO | 4 | 3 | 0 | Retrieves value from expression or `None` |
| goss | OptiBench | 2 | 2 | 0 | CP-SAT floating-point expression handling |
| goss | BWOR | 1 | 1 | 0 | Python list indexed by solver variable |
| goss | LogiOR | 2 | 2 | 0 | Symbolic variable bound and expression retrieval |
| goss | OptC | 3 | 0 | 0 | Flow signs, penalty definition, pair weights |

### q4b MAMO

Seven of eight reviewed regressions have a substantially correct written formulation. Six nevertheless encounter runtime errors.

Five examples — u007, u008, u009, u010 and u013 — introduce nonexistent objective methods:

- `SetObjectiveCoefficient`
- `SetMinimize`
- `SetMinequality`
- `SetObjectiveValue`
- `SetObjectiveConstant`

All five also specify integer variables but instantiate `NumVar`.

This is particularly damaging because fixing the exception alone leaves a potentially incorrect optimization model. CHEAP sometimes already used continuous variables successfully because the particular instance had an integral LP optimum. SPEC preserves that weakness while adding an API failure.

### q8b MAMO

All eight reviewed regression records have an empty extracted formulation section. Five crash, including four instances of calling `.Value()` on a `SumArray`. Three produce the correct numerical answer but add explanatory text that the evaluator does not parse.

For example, u058 prints `Minimum total cost: $10720`, while the gold is `10720`.

The available records cannot establish whether the missing formulations were never generated or were lost during extraction. They do establish that there is no usable formulation artifact for these cases.

### goss MAMO

Three of four reviewed regressions have correct formulations and faithful mathematical implementations. All three fail during objective retrieval.

In particular, goss sometimes writes the equivalent of:

```python
objective = solver.Minimize(expression)
print(objective.Value())
```

The minimization call returns `None`. CHEAP instead retrieves the objective through `solver.Objective().Value()`.

The fourth regression, u116, changes the requested minimum profit into maximum profit. It successfully solves the wrong problem.

### Other tasks

The distinction becomes more important outside MAMO.

- **goss OptiBench:** Both reviewed regressions are correct mathematical formulations followed by CP-SAT expression incompatibilities.
- **goss OptC:** None of the three reviewed regressions crashes. Two contain clear formulation defects, including a signed early/late penalty that permits negative penalties.
- **q4b BWOR and goss BWOR:** The investment problem requires a discrete lookup table. Writing a mathematical objective encourages an incorrect linearization or an unusable symbolic list lookup.

SPEC therefore introduces both executable-code regressions and genuine mathematical regressions.

## 2. Why SPEC fails on problems THINK can solve

The key-group results are more revealing than aggregate accuracy.

| Model | Task | Key units | Correct spec | Same error | Different error | Incomplete | Missing |
|---|---|---:|---:|---:|---:|---:|---:|
| q4b | MAMO | 5 | 3 | 0 | 1 | 1 | 0 |
| q4b | OptiBench | 1 | 1 | 0 | 0 | 0 | 0 |
| q4b | BWOR | 3 | 0 | 2 | 0 | 1 | 0 |
| q8b | MAMO | 7 | 3 | 1 | 0 | 0 | 3 |
| q8b | BWOR | 3 | 0 | 2 | 0 | 0 | 1 |
| q8b | LogiOR | 1 | 1 | 0 | 0 | 0 | 0 |
| goss | MAMO | 1 | 1 | 0 | 0 | 0 | 0 |
| goss | BWOR | 1 | 0 | 0 | 1 | 0 | 0 |
| goss | LogiOR | 2 | 1 | 0 | 1 | 0 | 0 |
| goss | OptC | 2 | 1 | 0 | 0 | 1 | 0 |

### q4b MAMO — correct prose does not enforce domains

In three of five key cases, SPEC identifies the essential mathematical requirement correctly.

- **u002:** It writes the correct capacity-opening implication. The code uses the wrong coefficient sign and passes a sum expression to `SetCoefficient`.
- **u011:** It explicitly requires integer vehicles. The code creates continuous variables and crashes on `SetObjectiveConstant`.
- **u012:** It explicitly requires integer man-hours. The code creates continuous variables and crashes on `SetObjectiveValue`.

All five key cases encounter runtime errors. Consequently, the observed failure to recover silent errors cannot be attributed exclusively to bad mathematical understanding.

The two remaining formulations mishandle a directional difference and omit integrality, respectively.

### q8b MAMO — the missing condition is sometimes already written correctly

The clearest counterexample to the original SPEC hypothesis is u047 and u048.

Both formulations correctly state

\[
\sum_j x_{ij}\le C_i y_i.
\]

Both programs create a row equivalent to

\[
0\le \sum_j x_{ij}-C_i y_i\le C_i.
\]

With \(y_i=0\), the center can still ship up to its full capacity. With \(y_i=1\), it must ship at least its capacity.

The result is striking.

| Unit | Gold | CHEAP | SPEC |
|---|---:|---:|---:|
| u047 | 490293 | 6812 | 6812 |
| u048 | 316282 | 4033 | 4033 |
| u049 | 273940 | 5351 | 5351 |
| u050 | 461962 | 7371 | 7371 |

The latter two have missing extracted formulations and use a positive opening coefficient, which also permits shipment without paying the opening cost.

In all four cases, the answer effectively omits the fixed opening costs.

This is a systematic failure to implement the logic of a constraint. A verifier that substitutes `open = 0` into the generated constraint would expose it immediately.

The other q8b MAMO key units show three additional mechanisms.

- u063 repeats CHEAP's maximization of a requested minimum and splits aggregate constraints into separate rows.
- u064 preserves mutually contradictory directional inequalities.
- u073 corrects CHEAP's artificial variable bounds but crashes on `cost.Value()`.

### BWOR — the formulation itself is frequently inadequate

For q4b, none of the three key formulations is fully correct. For q8b, none of the three is fully correct or available.

The missing reasoning is often structural.

- **Sequential hiring:** The decision must depend on the observed score and continuation value. A binary variable for accepting candidate one does not represent the required contingent policy.
- **Inventory planning:** Balance equations need inventory feasibility and a coherent treatment of production, demand and holding cost.
- **Machine utilization:** A requirement to operate exactly five hours becomes an upper bound.
- **Prioritized objectives:** Listing three priorities does not define how improvement of a later objective preserves the optimum of an earlier one.
- **Logical selection:** Restating an implication in English alongside an incorrect inequality gives the appearance of coverage without enforcing its truth table.

The four-field format is especially weak here. It encourages the model to name a requirement without deriving a valid representation for it.

### goss — execution, reporting and structural reasoning all matter

- **MAMO u108:** The formulation gives the correct minimum cost in cents, but the code rounds `148.6` to `149`.
- **BWOR u132:** The formulation confuses product-level inventory balance and the reported priority. The code additionally attempts to freeze an objective using its already evaluated numeric value.
- **LogiOR u147:** The shared inventories and quality constraints are correctly formulated. The code passes sums to `SetCoefficient`.
- **LogiOR u140:** The formulation double-counts material and combines distinct quality requirements. The program also imports unavailable PuLP.
- **OptC u155:** The formulation introduces reverse-order variables without consistently defining them. The implementation raises `KeyError`.
- **OptC u159:** Both programs produce the same wrong objective. The exact source of the discrepancy is unresolved from the reviewed evidence.

## 3. What the successful SPEC cases actually establish

A successful printed answer does not necessarily certify a correct formulation.

| Model | Task | SPEC-right units | Correct written formulations | Main recovery |
|---|---|---:|---:|---|
| q4b | MAMO | 1 | 0 | Removes infeasible auxiliary cost variables |
| q8b | OptiBench | 1 | 0 | Integer servings, formulation missing |
| goss | MAMO | 1 | 1 | Integer food servings |
| goss | OptiBench | 2 | 0 | Degenerate zero solution and symmetric optimum |
| goss | BWOR | 1 | 1 | Eight-hour wage multiplier |
| goss | LogiOR | 3 | 2 | Bin activation, sequencing, aggregated demand |
| goss | OptC | 1 | 1 | Employee-skill assignment and preferences |

The most informative successes are:

- **u109:** Correctly changes continuous servings to integer servings.
- **u134:** Explicitly multiplies hourly wages by eight and implements that multiplier.
- **u138:** Uses direct item-to-box assignments and capacity activation.
- **u143:** Uses complementary sequencing decisions to enforce non-overlap.
- **u151:** Represents employee-specific skill costs and qualification restrictions.

These are recoveries where the mathematical change is concrete and survives translation into code.

Several other successes deserve caution.

- **u021:** Invents an upper bound on warehouse X and still uses continuous variables. Neither affects this instance's optimum.
- **u126:** Allows an all-zero fertilizer mixture, matching gold zero without determining meaningful proportions.
- **u128:** Omits the required square cross-section. Symmetry nevertheless yields the same maximum volume.
- **u144:** Understates total demand for product A, but the minimum number of trucks remains three.

Accordingly, SPEC-right accuracy overstates the reliability of the intermediate formulation.

## 4. Five short examples

### Example 1 — q4b MAMO, u012

Problem: “all allocations are whole numbers”

Spec: `x : Number of man-hours for task X (integer, x ≥ 0)`

Code:

```python
x = solver.NumVar(0, 50, 'x')
```

The written domain is correct. The implementation relaxes it.

### Example 2 — q8b MAMO, u047

Problem: “including both the opening costs of the distribution centers and the transportation costs”

Spec: `\sum_{j=1}^{6} x_{ij} \leq \text{Capacity}_i \cdot y_i`

Code:

```python
constraint = solver.Constraint(0, capacities[i])
constraint.SetCoefficient(y[i], -capacities[i])
```

The coefficient is placed in a row with incorrect bounds, allowing unpaid shipments.

### Example 3 — goss MAMO, u114

Problem: “minimum total cost for this company's electricity generation plan”

Spec: `Minimize total cost`

Code:

```python
print(int(round(cost.Value())))
```

The mathematical objective is correct. The expression does not support that retrieval method.

### Example 4 — q4b BWOR, u044

Problem: “the machine must operate 5 hours per day”

Spec: `x_1 + x_2 \leq 5`

Code:

```python
constraints = [x1 + x2 <= 5]
```

The code preserves the formulation's incorrect inequality.

### Example 5 — goss BWOR, u134, successful recovery

Problem: “Both types work the same 8-hour shifts.”

Spec: `\min 8\sum_{i=0}^{5}(10x_i+15y_i)`

Code:

```python
obj.SetCoefficient(x[i], 8 * 10)
```

The essential multiplier is identified and implemented. CHEAP's `530` becomes the correct `4240`.

## 5. Recommended cheap pipeline

My recommendation is **CHEAP first, followed by a separate verification call and targeted repair**. Preserve the existing code unless the verifier identifies a specific defect.

### Stage A — Generate and execute CHEAP unchanged

Retain the original program, stdout, execution status and parsed answer.

This protects the working generation path. It directly addresses the six runtime regressions among eight reviewed q4b MAMO cases, five among eight q8b MAMO cases, and three among four goss MAMO cases.

### Stage B — Apply deterministic implementation checks

High-value checks include:

| Check | Relevant evidence |
|---|---|
| Integer requirement versus `NumVar` | q4b MAMO u011, u012 |
| Expression `.Value()` | q8b MAMO u053, u056, u057, u059 |
| Assignment from `solver.Minimize()` | goss MAMO u113, u115 |
| Expressions passed to `SetCoefficient` | q4b MAMO u002, goss LogiOR u147 |
| Constraint created once per coefficient | q8b MAMO u051, u063 |
| Solver-specific expression compatibility | goss OptiBench u124, u125 |
| Numeric-only stdout | q8b MAMO u052, u055, u058 |
| Unrequested integer rounding | goss MAMO u108 |

A small AST-based checker and execution wrapper could cover many of these without another model generation.

### Stage C — Verify requirements against the existing program

Use a separate, short call that receives the original problem and CHEAP code.

A suitable prompt would be:

> Audit this optimization program against the problem. For each distinct requirement, identify the corresponding executable code and check whether it enforces the requirement. Check variable domains, objective direction, units, constraint direction, aggregation, logical activation, and reported value. For each mismatch, provide a concrete counterexample or explain the incorrect bound. Return PASS or a minimal list of necessary edits. Do not rewrite the program.

The essential change is requiring evidence that a constraint works.

For a facility-opening constraint, ask whether setting the opening variable to zero forces every corresponding shipment to zero. For integer vehicles, inspect the actual variable constructor. For sequential hiring, check whether the policy depends on the observed score.

### Stage D — Repair only demonstrated defects

Preserve solver choice, extraction method and unaffected constraints.

For example, repairing u047 should require changing the capacity row to the equivalent of:

```python
solver.Add(
    sum(x[i, j] for j in range(num_stores))
    <= capacities[i] * y[i]
)
```

There is no need to regenerate the entire program or its objective.

### Stage E — Escalate structural problems selectively

The appropriate intervention differs by model and task.

| Model | Task | Recommended intervention | Supporting reviewed evidence |
|---|---|---|---|
| q4b | MAMO | Domain checker, objective API checks, minimal repair | 3/5 key specs correct, 5/5 key runs crash |
| q4b | OptiBench | Domain and solver compatibility checks | 1/1 key spec correct but incompatible solver formulation |
| q4b | BWOR | Escalate structural modeling | 0/3 key specs fully correct |
| q4b | LogiOR | Verify budget aggregation | 1/1 regression has wrong budget formulation |
| q8b | MAMO | Activation tests, row construction, output wrapper | 4/7 key units reproduce opening-cost failure |
| q8b | OptiBench | Preserve working solver calls and check domains | 2/2 regressions crash |
| q8b | BWOR | Escalate logic and sequential decisions | 0/3 key specs fully correct or available |
| q8b | LogiOR | Verify activation conditions | 1/1 key unit misimplements activation |
| q8b | OptC | CP-SAT construction checks | 1/1 regression and 1/1 other silent case crash on generators |
| goss | MAMO | Objective retrieval and precision wrapper | 3/4 regressions are faithful API failures |
| goss | OptiBench | Solver compatibility and nondegeneracy checks | 2/2 regressions crash, 2/2 successes have formulation caveats |
| goss | BWOR | Verify objective priorities and units | 1/1 key failure mishandles priorities, 1/1 success fixes units |
| goss | LogiOR | Check material balance, activation and API usage | 1/2 key cases has a correct formulation |
| goss | OptC | Check signs, penalties, indexing and instance data | 2/3 regressions have identifiable formulation defects |

### Experimental implication

The next ablation should compare:

1. CHEAP unchanged.
2. CHEAP plus deterministic execution and output checks.
3. CHEAP plus independent requirement-to-code verification.
4. CHEAP plus independent verification and minimal patching.
5. THINK only for unresolved or structurally complex cases.

Measure CHEAP-right retention, silent-wrong recovery, runtime-error rate, parsing failures and additional token cost separately for every model-task combination.

The existing evidence supports testing this architecture. It does not establish the accuracy gain of a separate verifier, which requires an actual intervention experiment.

## Annotation conventions and limitations

The table below uses the numeric unit identifier from `units/INDEX.tsv`.

For failure attribution, I prioritize substantive formulation errors, then implementation deviations, then faithful runtime failures. Runtime is recorded independently so that simultaneous mathematical and API errors remain visible. Missing formulations are assigned `other` unless a clear output failure accounts for the result.

A correct numerical result is evaluated against the supplied benchmark. Formulation quality is evaluated against the problem requirements, including reasonable domain interpretations. Some benchmark answers appear sensitive to unstated integrality assumptions or degenerate formulations. Unresolved cases are marked explicitly.

THINK's source programs were not included in the unit records. The proposed THINK corrections are inferences from the problem, gold answer and observed failures. I have lower confidence in the attribution for u159 and in the exact data discrepancy for u156.

The reviewed sample is outcome-selected, so these counts describe failure mechanisms within the reviewed groups. They are not estimates of population-wide intervention effects.

```result
LEGEND
model_task:
  4M=q4b/mamo       4O=q4b/optibench    4B=q4b/bwor
  4L=q4b/logior
  8M=q8b/mamo       8O=q8b/optibench    8B=q8b/bwor
  8L=q8b/logior     8C=q8b/optc
  GM=goss/mamo      GO=goss/optibench   GB=goss/bwor
  GL=goss/logior    GC=goss/optc

group:
  B=CHEAP_RIGHT_SPEC_WRONG
  K=CHEAP_SILENT_WRONG_THINK_RIGHT_SPEC_WRONG
  S=CHEAP_SILENT_WRONG_SPEC_WRONG
  R=CHEAP_SILENT_WRONG_SPEC_RIGHT, including THINK_RIGHT_SPEC_RIGHT

spec_quality:
  C=correct
  S=same error as CHEAP
  N=different error
  I=incomplete or vague
  M=missing extracted formulation

code_vs_spec:
  F=faithful
  D=drops or changes a spec line
  A=API error while mathematically faithful
  U=unrelated or no formulation available for comparison

failure_cause:
  W=wrong or incomplete spec
  D=spec right but code deviates
  A=spec right, code faithful, API/runtime error
  P=output or parsing problem
  O=other, missing spec or unresolved discrepancy
  -=SPEC right

runtime:
  1=recorded runtime error
  0=no recorded runtime error

mention:
  Y=key requirement explicitly mentioned correctly
  P=mentioned partially, incorrectly or without sufficient operational detail
  N=absent
  -=not key group

PER_UNIT
unit|model_task|group|spec_quality|code_vs_spec|failure_cause|runtime|mention|element_or_inferred_THINK_correction
000|4M|B|N|F|W|0|-|Confuses total network flow with direct source-sink edge
001|4M|S|S|A|W|1|-|Continuous food servings instead of benchmark integer servings, invented objective method
002|4M|K|C|D|D|1|Y|THINK likely enforced shipment <= capacity times open, SPEC code wrong sign and sum coefficient
003|4M|B|C|D|D|1|-|Binary opening relaxed, wrong capacity sign, invalid INFINITY
005|4M|B|C|F|P|0|-|Correct 461962 printed with descriptive currency prefix
007|4M|B|C|D|D|1|-|Integer package allocations relaxed, nonexistent SetObjectiveCoefficient
008|4M|B|C|D|D|1|-|Integer ships relaxed, nonexistent SetMinimize
009|4M|B|C|D|D|1|-|Integer budgets relaxed, nonexistent SetMinequality
010|4M|B|C|D|D|1|-|Whole production relaxed, nonexistent SetObjectiveValue
011|4M|K|C|D|D|1|Y|THINK likely used integer vehicles, code uses NumVar and invalid SetObjectiveConstant
012|4M|K|C|D|D|1|Y|THINK likely enforced whole man-hours, code uses NumVar and invalid SetObjectiveValue
013|4M|B|C|D|D|1|-|Integer shifts relaxed, nonexistent SetObjectiveConstant
015|4M|K|N|D|W|1|P|THINK likely enforced directional X-Y>=20, spec uses absolute difference, code effectively fixes difference at 20 and relaxes domains
021|4M|R|N|D|-|0|-|Invented X upper bound and relaxed integers, removes infeasible zero-bounded cost variables
025|4M|K|I|A|W|1|P|THINK likely used complete weighted expenditure and integer allocations, spec omits integrality, invalid objective call
029|4O|S|C|D|D|0|-|Integer animals become continuous, truncation and labeled output
030|4O|B|C|D|P|0|-|LP result within apparent benchmark tolerance, labeled output, integer domains relaxed
031|4O|B|I|A|W|1|-|Strict ordering without explicit discrete domain, nonexistent objective expression method
034|4O|K|C|A|A|1|Y|THINK likely solved square-ended volume with compatible nonlinear method, CVXPY default DCP rejects product
040|4B|B|N|D|W|1|-|Discrete returns table replaced by constant marginal returns, relaxed domains and invented API
042|4B|K|S|F|W|0|P|THINK likely computed score-conditioned continuation values, fixed candidate decisions omit contingent policy
043|4B|K|I|A|W|1|P|THINK likely used inventory balance with nonnegative stock and compatible quadratic solver, stock domain omitted
044|4B|K|S|A|W|1|P|THINK likely enforced exactly five hours, spec gives <=5, invalid CVXPY variable keyword
045|4L|B|N|D|W|1|-|Per-store budget instead of aggregate display cost, relaxed quantities and nonexistent BinaryVar
046|8M|B|M|U|O|1|-|Missing formulation, expressions passed as numeric constraint bounds
047|8M|K|C|D|D|0|Y|THINK likely disabled shipments from closed centers, code places activation expression in wrong interval
048|8M|K|C|D|D|0|Y|THINK likely enforced shipment <= capacity times open, wrong row bounds permit unpaid shipment
049|8M|K|M|U|O|0|N|THINK likely linked openings to shipments, positive opening coefficient permits closed-center flow
050|8M|K|M|U|O|0|N|THINK likely linked openings to shipments, positive opening coefficient permits closed-center flow
051|8M|S|M|U|O|0|-|Separate nutrient constraint per food instead of one aggregate row
052|8M|B|M|U|P|0|-|Correct 10 printed with Optimal cost prefix
053|8M|B|M|U|O|1|-|SumArray.Value on food objective
055|8M|B|M|U|P|0|-|Correct 9 printed with Minimum cost prefix
056|8M|B|M|U|O|1|-|SumArray.Value on investment objective
057|8M|B|M|U|O|1|-|SumArray.Value on tourism objective
058|8M|B|M|U|P|0|-|Correct 10720 printed with descriptive currency prefix
059|8M|B|M|U|O|1|-|SumArray.Value on operating cost
063|8M|K|S|D|W|0|P|THINK likely minimized requested profit, spec maximizes and code separates aggregate rows
064|8M|K|M|U|O|0|N|THINK likely removed contradictory reverse difference inequality
073|8M|K|C|A|A|1|Y|THINK likely removed artificial variable upper bounds, SPEC does so but calls SumArray.Value
086|8O|S|M|U|O|0|-|Unrestricted district-school allocation reproduces 14600, likely omitted assignment restriction
087|8O|R|M|U|-|0|-|Integer nut servings recover 603
089|8O|B|M|U|O|1|-|SumArray.Value on milk-tea profit
093|8O|B|M|U|O|1|-|Symbolic upper bound passed to row constructor
096|8B|K|S|D|W|1|P|THINK likely represented inventory-adjusted shortages and priorities, spec uses hard resources and production-only deficits
097|8B|K|S|D|W|0|P|THINK likely enforced exact roster implications and position sets, spec logic wrong and code changes sets
098|8B|S|M|U|O|0|-|Missing adjacent shift coverage and eight-hour wage multiplier
099|8B|K|M|U|O|1|N|THINK likely modeled sequential conditional expectation, static candidate selection and unavailable PuLP
101|8L|K|C|D|D|0|Y|THINK likely charged active centers, code uses positive opening coefficients in upper-bound rows
103|8L|B|C|A|A|1|-|Correct blend structure, SumArray.Value
104|8C|S|M|U|O|1|-|Makespan generator passed directly to CP-SAT Add
106|8C|B|M|U|O|1|-|Generator passed directly to CP-SAT Add
108|GM|K|C|F|P|0|P|THINK likely preserved fractional cents, spec identifies cents but code rounds 148.6 to 149
109|GM|R|C|F|-|0|-|Integer servings recover 44
113|GM|B|C|A|A|1|-|Value called on return of solver.Minimize
114|GM|B|C|A|A|1|-|Value called on SumArray
115|GM|B|C|A|A|1|-|Value called on return of solver.Minimize
116|GM|B|N|F|W|0|-|Maximizes requested minimum profit
124|GO|B|C|A|A|1|-|Floating 0.4 coefficient in CP-SAT constraint
125|GO|B|C|A|A|1|-|CP-SAT Value applied to floating profit expression
126|GO|R|S|F|-|0|-|Missing positive mixture normalization, zero solution matches gold
127|GO|S|C|A|A|1|-|Literal LP formulation reasonable, benchmark suggests discrete bags, CVXPY SCIP unavailable
128|GO|R|N|F|-|0|-|Square cross-section omitted, symmetric optimum still correct
132|GB|K|N|D|W|0|P|THINK likely preserved correct priority objective and stock flow, spec sums wrong index and code freezes numeric value
133|GB|B|I|A|W|1|-|Ambiguous discrete payoff lookup, Python list indexed by IntVar
134|GB|R|C|F|-|0|-|Correct eight-hour wage factor and cyclic coverage
138|GL|R|C|F|-|0|-|Direct item-box assignment and capacity activation
139|GL|S|N|D|W|0|-|Each truck required to visit every node, pickup-delivery and depot time logic defective
140|GL|K|N|D|W|1|P|THINK likely conserved material by quality and product, spec double-counts output and pools grades, PuLP unavailable
141|GL|B|N|A|W|1|-|Overtime hours multiplied by 40 without proper cap, symbolic CP-SAT domain bound
143|GL|R|C|F|-|0|-|Complementary sequencing enforces truck and customer non-overlap
144|GL|R|N|F|-|0|-|Product A aggregate demand understated as 2 instead of 3, truck count remains correct
145|GL|B|C|A|A|1|-|Recovery expression queried with SumArray.Value
147|GL|K|C|A|A|1|Y|THINK likely enforced shared bean inventory and quality, correct spec but SetCoefficient receives sums
150|GC|B|N|F|W|0|-|Net demand assigned wrong flow-balance sign
151|GC|R|C|F|-|0|-|Employee-skill preference costs and eligible assignment model
152|GC|B|N|F|W|0|-|Signed early and late deviations allow negative penalty
153|GC|S|S|F|W|0|-|Unbalanced all-negative flow requirements make closed network infeasible
155|GC|K|I|A|W|1|P|THINK likely used consistent pair-order indexing and separation, spec references undeclared reverse variables, KeyError
156|GC|B|C|F|O|0|-|Standard pair linearization appears correct, weight or representation discrepancy unresolved
159|GC|K|C|F|O|0|P|THINK likely corrected instance data or effective machine capacity, exact discrepancy unresolved, provisional quality

SUMMARY_BY_MODEL_TASK
Columns:
B,K,S,R=reviewed group counts
C,SAME,NEW,INC,MISS=spec_quality counts
F,DEV,API,U=code_vs_spec counts
W,D,A,P,O=primary SPEC-wrong causes
RE=runtime errors across reviewed units
RIGHT=SPEC-right count

model_task|B|K|S|R|C|SAME|NEW|INC|MISS|F|DEV|API|U|W|D|A|P|O|RE|RIGHT
4M|8|5|1|1|10|1|3|1|0|2|11|2|0|4|9|0|1|0|12|1
4O|2|1|1|0|3|0|0|1|0|0|2|2|0|1|1|1|1|0|2|0
4B|1|3|0|0|0|2|1|1|0|1|1|2|0|4|0|0|0|0|3|0
4L|1|0|0|0|0|0|1|0|0|0|1|0|0|1|0|0|0|0|1|0
8M|8|7|1|0|3|1|0|0|12|0|3|1|12|1|2|1|3|9|6|0
8O|2|0|1|1|0|0|0|0|4|0|0|0|4|0|0|0|0|3|2|1
8B|0|3|1|0|0|2|0|0|2|0|2|0|2|2|0|0|0|2|2|0
8L|1|1|0|0|2|0|0|0|0|0|1|1|0|0|1|1|0|0|1|0
8C|1|0|1|0|0|0|0|0|2|0|0|0|2|0|0|0|0|2|2|0
GM|4|1|0|1|5|0|1|0|0|3|0|3|0|1|0|3|1|0|3|1
GO|2|0|1|2|3|1|1|0|0|2|0|3|0|0|0|3|0|0|3|2
GB|1|1|0|1|1|0|1|1|0|1|1|1|0|2|0|0|0|0|1|1
GL|2|2|1|3|4|0|4|0|0|3|2|3|0|3|0|2|0|0|4|3
GC|3|2|1|1|3|1|2|1|0|6|0|1|0|4|0|0|0|2|1|1

KEY_GROUP_ONLY
model_task|n|correct|same|different|incomplete|missing|code_deviation_from_correct|faithful_API_failure|output_failure|unresolved_correct|runtime
4M|5|3|0|1|1|0|3|0|0|0|5
4O|1|1|0|0|0|0|0|1|0|0|1
4B|3|0|2|0|1|0|0|0|0|0|2
8M|7|3|1|0|0|3|2|1|0|0|1
8B|3|0|2|0|0|1|0|0|0|0|2
8L|1|1|0|0|0|0|1|0|0|0|0
GM|1|1|0|0|0|0|0|0|1|0|0
GB|1|0|0|1|0|0|0|0|0|0|0
GL|2|1|0|1|0|0|0|1|0|0|2
GC|2|1|0|0|1|0|0|0|0|1|1
```