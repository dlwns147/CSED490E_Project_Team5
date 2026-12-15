# How THINK fixes silent wrong answers

**The dominant mechanism is getting the formulation right during the initial reading.** Explicit self-correction occurs much less frequently. The distinction matters because a cheaper pipeline could reproduce some of the initial formulation work without generating a long reasoning trace.

| Finding | MAMO | OptiBench |
|---|---:|---:|
| Fixed by careful initial formulation | 31/40 | 28/40 |
| Fixed by explicit self-correction | 3/40 | 1/40 |
| Fixed through a check | 5/40 | 1/40 |
| Fixed through a different formulation or solver | 0/40 | 9/40 |
| Potentially addressable by a requirements checklist | 25/40 | 25/40 |
| Median decisive position | 12% | 12% |
| Unfixed cases mentioning the disputed element | 18/20 | 19/20 |

These are classifications of the supplied traces. The cheap-fix estimates are judgments about intervention opportunities, not experimentally measured recovery rates.

## 1. MAMO

### What the reasoning actually contributes

**Flow accounting.** CHEAP repeatedly maximizes gross departures from the source or gross arrivals at the destination. When the graph contains reverse edges, this can reward circulation. THINK usually introduces a flow-value variable and equates it to net departures and net arrivals.

**Constraint scope.** In traveling-salesperson problems, CHEAP frequently applies ordering constraints to every city, making the return to the starting city impossible. THINK often retrieves the correct formulation with the starting city excluded from the ordering constraints. This is a meaningful mathematical modeling improvement, even when it happens early.

**Conservation checks.** The clearest examples of reasoning that genuinely needs intermediate computation are the redistribution problems. THINK adds up the available and required quantities, discovers that they differ, and allows unused supplies.

**Variable domains.** Eight fixed diet problems involve changing continuous quantities to integers. The text frequently leaves serving divisibility unspecified. THINK is partly recovering the benchmark's modeling convention.

### Five examples

**u002 — Counting the complete flow**

- CHEAP: `solver.Maximize(f34)`
- THINK reasoning: “For sink node 4: inflow - outflow = flow value.”
- THINK: `solver.Maximize(flow_value)`

CHEAP omits the incoming flow from node 2.

**u012 — Reversing a difference constraint**

- CHEAP: `solver.Add(y - 4 * x <= 600)`
- THINK reasoning: “Means 4x <= y + 600?”
- THINK: `solver.Add(4 * x - y <= 600)`

The decisive interpretation occurs approximately 6% into the reasoning.

**u014 — Respecting an unusual optimization direction**

- CHEAP: `profit.SetMaximization()`
- THINK reasoning: “Goal: minimize profit?”
- THINK: `solver.Minimize(5 * x + 3 * y)`

The question explicitly requests minimum profit. CHEAP follows the more familiar business objective.

**u029 — Distinguishing capacity from mandatory utilization**

- CHEAP: `solver.Add(x + y == 100)`
- THINK reasoning: “Constraints: x + y <= 100, x >=20, y >=30.”
- THINK: `solver.Add(x + y <= 100)`

The same problem appears in u042, where THINK retains the equality and carefully derives the wrong benchmark answer.

**u036 — Allowing resources to remain in place**

- CHEAP: `solver.Add(solver.Sum(x[i,j] for j in regions if i!=j) <= supply[i])`
- THINK reasoning: “But we also could keep cars where they are.”
- THINK: `solver.Add(solver.Sum(x[i][j] for j in range(n)) == supply[i])`

The zero-cost diagonal represents cars retained in their original region.

### Where MAMO reasoning fails

The unchanged failures show that mentioning a requirement is insufficient.

- In u042, THINK explicitly fixes the total number of hires at 100 and correctly optimizes under that assumption.
- In u043, u050, u056, u057 and u059, THINK discusses subtour elimination but retains an ordering formulation that prohibits a complete tour.
- In u044, u048 and u051, the problem mentions department-specific upper bounds without supplying their numerical values. More reasoning cannot uniquely recover them.

This makes **validation of the mathematical formulation** particularly valuable for MAMO.

## 2. OptiBench

### What the reasoning actually contributes

**Objective normalization.** Five fixed software-team records share the same underlying issue. CHEAP maximizes or prints total net profit when the requested quantity is average profit per team. THINK explicitly constructs the denominator. The gadget-production problems exhibit the same pattern with profit per hour.

**Quantity and unit translation.** THINK converts percentages, hours and resource coefficients into consistent expressions before generating code. These fixes often require little reasoning beyond writing the original mathematical relationship.

**Discrete decisions.** THINK interprets appliances, paint cans, furniture and prepared meals as countable items and selects integer variables.

**Solver and formulation selection.** This is the major difference from MAMO. Several CHEAP programs express nonlinear products or fractional objectives in a form incompatible with their chosen solver. THINK sometimes selects a nonlinear optimizer, uses product variables, or solves a sequence of linear optimization problems.

### Five examples

**u060 — Correct percentage conversion**

- CHEAP: `model.Add(g <= 3 * p)`
- THINK reasoning: “Equivalent to 2x <= 3y.”
- THINK: `model.Add(2 * x <= 3 * y)`

CHEAP's own comment contains the correct expression, but its executable constraint drops the factor of two.

**u064 — Separating resource pools**

- CHEAP: `model.Add(6 * x1 + 5 * x2 + 15 * x3 + 12 * x4 <= 1200)`
- THINK reasoning: “Day: 6*x1 + 15*x3 <= 1200”
- THINK: `model.Add(6 * x1 + 15 * x3 <= 1200)`

Day and night have separate volunteer-hour budgets.

**u073 — Maintaining consistent time units**

- CHEAP: `model.Add(12 * x + 12 * y <= 600)`
- THINK reasoning: “Time: 1.2 x1 + 1.2 x2 <= 6.”
- THINK: `solver.Add(1.2 * x1 + 1.2 * x2 <= 6)`

CHEAP permits ten times the actual production capacity.

**u085 — Choosing the appropriate variable domain**

- CHEAP: `x = solver.NumVar(0.0, solver.infinity(), 'x')`
- THINK reasoning: “The problem says "cans" so integer variables.”
- THINK: `x = solver.IntVar(0, solver.infinity(), 'x')`

The modeling decision is made approximately 6% into the reasoning.

**u095 — Reading the correct data column**

- CHEAP: `exposure = 20000 * tv + 15000 * radio + 9000 * newspaper`
- THINK reasoning: “For Radio: 2,000 exposure, cost $6,000.”
- THINK: `model.Maximize(20000 * tv + 2000 * radio + 9000 * newspaper)`

CHEAP assigns the television advertisement's cost to radio exposure.

### Where OptiBench reasoning fails

The most important finding in the unchanged OptiBench sample is the frequency of questionable reference answers.

| Unit | Evidence |
|---|---|
| u101 | Zero production violates the strict requirement that peach production exceed cherry production. |
| u103 | 75 scooters and 50 rickshaws transport 300 people and satisfy the 40% limit. |
| u104 | The initial number of apartments is missing. |
| u106 | At least 50 children's bottles and 150 adult bottles require 50,000 ml. Only 25,000 ml are available. |
| u108 | Eleven saws can cut at most 770 planks. The requirement is 1,500. |
| u111 | The question explicitly defines profit per production time. Both programs compute that ratio. |
| u113 | The maximum profit per dollar of operating expenditure is two. A $3,000 budget therefore bounds profit at $6,000. |
| u118 | The reference value of 10 is below even the cheapest warehouse's fixed opening cost of $150. |

I would separate these records before interpreting the unchanged-answer rate as evidence of reasoning failure.

## 3. What a cheaper pipeline could take over

I would implement three interventions, in the following order.

### First, require a compact mathematical specification

Before generating code, require a short structured representation containing:

- Decision variables, units, and integer or continuous domains.
- Objective direction and complete expression.
- Whether the requested quantity is a total, average, rate or ratio.
- Each constraint's scope, coefficients, direction and bound.
- Whether available resources may remain unused.

The specification should include explicit mathematical expressions. A prose paraphrase alone would miss cases like u060, where the comment already contains the correct relationship.

I classified **25 of 40 MAMO fixes** and **25 of 40 OptiBench fixes** as plausible targets for this intervention.

### Second, enforce solver and output rules

- Preserve fractional objective values unless rounding is requested.
- Avoid truncating floating-point representations of integer objectives.
- Check solver availability and distinguish execution failures from mathematical infeasibility.
- Route ordinary linear and integer-linear models to suitable solvers.
- Recognize unsupported nonlinear expressions and fractional objectives before execution.

The basic solver/output rules cover an estimated **2 of 40 MAMO fixes** and **4 of 40 OptiBench fixes**. More sophisticated nonlinear reformulation would require additional machinery.

### Third, verify suspicious answers

For MAMO, the strongest additional opportunity is inexpensive problem-specific verification.

- For a reported infeasible complete traveling-salesperson problem, construct a simple tour and test the generated constraints against it.
- For redistribution problems, compare aggregate supply and aggregate demand.
- For network flows, recompute net source and destination flow.
- For percentage constraints, substitute the returned allocation into the original percentage expression.

For optimization problems, verification becomes substantially more effective if the program retains the decision-variable assignment internally, even when the user-facing output must contain only the objective.

### What still merits longer reasoning

The strongest candidates are unfamiliar mathematical formulations, conditional fixed costs, nonlinear products, ambiguous interpretations and situations requiring a counterexample or feasibility argument. A simple checklist cannot reliably derive these.

The early median positions suggest a useful experiment with a short formulation pass followed by code generation and targeted verification. They do **not** establish that truncating THINK after 12% of its tokens would preserve its accuracy. Later reasoning sometimes changes or validates an earlier decision.

## 4. Classification conventions and uncertainty

- **A** — THINK explicitly adopts CHEAP's mistake and subsequently corrects it.
- **B** — The first substantive formulation is correct. This includes retrieving a standard mathematical formulation while enumerating requirements.
- **C** — A calculation or feasibility check exposes the problem. I give C priority when a check causes a self-correction.
- **D** — A different solver or mathematical approach explains the recovery.
- **E** — The connection between reasoning and recovery is unclear or coincidental.
- **Y/N** — For unchanged answers, whether the reasoning mentions the disputed element. Y includes explicit discussion followed by an incorrect implementation.

Positions are approximate fractions of the reasoning text, estimated from the location of the decisive statement. They are not tokenizer-exact measurements. For unchanged cases, position indicates the relevant mention. A dash means no identifiable mention.

The cheap-fix codes are mutually exclusive judgments about the most promising intervention. A checklist can expose an ambiguity without resolving it.

I used one primary error per record. An asterisk marks an ambiguous interpretation, a suspected benchmark assumption, or a recovery that does not fully establish mathematical correctness.

The review used matching passages from the supplied problems, programs and reasoning traces under the requested file-reading restrictions. In particular, the longer records were examined through selected matches rather than unrestricted whole-file readings. I did not rerun the optimization programs.

Repeated seeds are counted as separate units, as requested. Consequently, the observations are not independent problem-level samples.

```result
LEGEND

Error
O = objective
K = missing or wrong constraint
V = wrong coefficient, data value or unit scale
I = integrality
X = indexing, structure or wrong model family
U = gave up / NBS despite solvability, without a more specific diagnosis
S = solver, numeric or output form
G = gold doubtful or problem underdetermined
Z = other

How
A = explicit self-correction
B = careful initial formulation
C = calculation or check
D = different formulation or solver
E = unclear
Y = mentioned disputed element, unchanged answer
N = did not mention disputed element

Cheap_fix
r = requirements checklist
s = solver/output rule
v = post-hoc verification
n = none of these reliably
* = uncertain interpretation or incomplete recovery

============================================================
MAMO — FIXED — ERROR × HOW
============================================================

error                         A   B   C   D   E   total
O objective                   0  12   0   0   1     13
K constraint                  1  12   4   0   0     17
V coefficient/data/unit       0   0   0   0   0      0
I integrality                 1   7   0   0   0      8
X structure                   0   0   0   0   0      0
U gave up                     0   0   0   0   0      0
S solver/numeric/output       1   0   1   0   0      2
G gold doubtful               0   0   0   0   0      0
Z other                       0   0   0   0   0      0
TOTAL                         3  31   5   0   1     40

MAMO — NOT_FIXED — ERROR × MENTIONED

error                       yes  no  total
O objective                   0   0      0
K constraint                  9   2     11
V coefficient/data/unit       0   0      0
I integrality                 1   0      1
X structure                   0   0      0
U gave up                     0   0      0
S solver/numeric/output       1   0      1
G gold doubtful               7   0      7
Z other                       0   0      0
TOTAL                        18   2     20

MAMO — CHEAP_FIX AND POSITIONS

group           r   s   v   n  total  median_position
FIXED          25   2  11   2     40       0.115
NOT_FIXED       3   1   7   9     20       0.155 (18 mentions)
TASK TOTAL     28   3  18  11     60

============================================================
OPTIBENCH — FIXED — ERROR × HOW
============================================================

error                         A   B   C   D   E   total
O objective                   0   9   0   0   0      9
K constraint                  0   2   0   0   0      2
V coefficient/data/unit       0   7   0   0   0      7
I integrality                 0   6   0   0   0      6
X structure                   0   4   0   3   0      7
U gave up                     0   0   0   0   0      0
S solver/numeric/output       1   0   0   6   0      7
G gold doubtful               0   0   1   0   1      2
Z other                       0   0   0   0   0      0
TOTAL                         1  28   1   9   1     40

OPTIBENCH — NOT_FIXED — ERROR × MENTIONED

error                       yes  no  total
O objective                   0   0      0
K constraint                  1   0      1
V coefficient/data/unit       0   0      0
I integrality                 4   1      5
X structure                   2   0      2
U gave up                     0   0      0
S solver/numeric/output       1   0      1
G gold doubtful              11   0     11
Z other                       0   0      0
TOTAL                        19   1     20

OPTIBENCH — CHEAP_FIX AND POSITIONS

group           r   s   v   n  total  median_position
FIXED          25   4   0  11     40       0.120
NOT_FIXED       2   1   0  17     20       0.050 (19 mentions)
TASK TOTAL     27   5   0  28     60

============================================================
PER-UNIT TABLE
============================================================

file | task | group | error | how | position | cheap_fix | note

u000_mamo.md | MAMO | FIXED | S | A | 0.67 | s | Rounded fractional cents. “print(int(round(solver.Objective().Value())))” → “Simpler: print objective value with no formatting: `print(solver.Objective().Value())`.”
u001_mamo.md | MAMO | FIXED | I | B | 0.03 | r | Fractional food counts and truncation*. “So we can decide to use integer variables for each food amount (maybe number of servings).”
u002_mamo.md | MAMO | FIXED | O | B | 0.13 | r | Counted only edge 3→4. “For sink node 4: inflow - outflow = flow value.”
u003_mamo.md | MAMO | FIXED | K | C | 0.05 | v | Exact balances prohibit excess stock. “So we have surplus of 1284-1156 = 128 units.”
u004_mamo.md | MAMO | FIXED | S | C | 0.85 | s | Manual calculation establishes fractional objective. “So cost ~148.611.”
u005_mamo.md | MAMO | FIXED | I | A | 0.72 | r | Fractional bread allowed*. “But we can treat as continuous.” → “We can treat as integer by using integer variables.”
u006_mamo.md | MAMO | FIXED | K | B | 0.04 | n | Absolute gap allows cheaper Y-heavy solution*. “x - y >= 100”
u007_mamo.md | MAMO | FIXED | O | E | 0.55 | n | Gross departures. THINK ties gross endpoints, which happens to work here*. “For sink 6: inflow = sum f[i][6].”
u008_mamo.md | MAMO | FIXED | K | C | 0.34 | v | Aggregate surplus requires slack. “To allow leftover, we can add variable for leftover at each hospital, with zero cost.”
u009_mamo.md | MAMO | FIXED | K | C | 0.14 | v | Exact demand impossible with 1363 available and 666 needed. “So there is more initial than needed.”
u010_mamo.md | MAMO | FIXED | K | B | 0.13 | v | MTZ orders the return arc. “Subtour elimination: u[i] variables for node i (except start).”
u011_mamo.md | MAMO | FIXED | I | B | 0.10 | r | Fractional athlete portions plus truncation*. “Let's assume integer (nonnegative integer).”
u012_mamo.md | MAMO | FIXED | K | B | 0.06 | r | Reversed 4X−Y cap. “Means 4x <= y + 600?”
u013_mamo.md | MAMO | FIXED | K | A | 0.19 | v | MTZ initially on every pair. “Since small, can use subtour elimination via constraints that for each pair of nodes i != j, u_i - u_j + N * x[i][j] <= N-1.” → “Then MTZ: u[i] - u[j] + N * x[i][j] <= N-1 for all i!=j, i!=0, j!=0?”
u014_mamo.md | MAMO | FIXED | O | B | 0.08 | r | Maximized requested minimum profit. “Goal: minimize profit?”
u015_mamo.md | MAMO | FIXED | I | B | 0.01 | r | Continuous diet quantities*. “Variables likely integer (quantity).”
u016_mamo.md | MAMO | FIXED | I | B | 0.06 | r | Partial servings followed by rounding*. “Typically these are integer because you can't buy fractional servings?”
u017_mamo.md | MAMO | FIXED | O | B | 0.12 | r | Gross source departures count cycles. “For source: outflow - inflow = flow value.”
u018_mamo.md | MAMO | FIXED | O | B | 0.12 | r | Gross rather than net flow. “For source: sum outflow - sum inflow = f (objective).”
u019_mamo.md | MAMO | FIXED | I | B | 0.02 | r | Fractional food quantities*. “Use integer decision variables.”
u020_mamo.md | MAMO | FIXED | O | B | 0.07 | r | Maximized requested minimum campaign returns. “We want to minimize returns?”
u021_mamo.md | MAMO | FIXED | O | B | 0.02 | r | Maximized stated revenue rates despite minimum-cost question. “But the objective says minimize total cost?”
u022_mamo.md | MAMO | FIXED | O | B | 0.11 | r | Gross sink receipts include circulation. “For source 0, outflow - inflow = f (objective).”
u023_mamo.md | MAMO | FIXED | K | C | 0.12 | v | Summed stocks reveal 545 excess units. “But if total supply > total needed, we can't satisfy all exactly unless we can discard.”
u024_mamo.md | MAMO | FIXED | K | B | 0.06 | v | Both opposite gaps required simultaneously. “But typical linear constraints: X - Y >= 10 or Y - X >= 10.”
u025_mamo.md | MAMO | FIXED | I | B | 0.07 | r | Fractional diet quantities*. “Since it's a small problem, we can treat as integer variables.”
u026_mamo.md | MAMO | FIXED | O | B | 0.31 | r | Raw material expense omitted. “Cost: raw materials: 1.2*x1 + 0.9*x2 plus overtime cost: 9*overtime.”
u027_mamo.md | MAMO | FIXED | K | B | 0.17 | v | MTZ also orders starting city. “For i!=1, j!=1, constraint”
u028_mamo.md | MAMO | FIXED | K | B | 0.03 | v | Contradictory gaps. THINK recognizes alternatives but implements one branch and drops a bound*. “Equivalent to either X - Y >= 10 or Y - X >= 10.”
u029_mamo.md | MAMO | FIXED | K | B | 0.05 | r | Hiring ceiling treated as quota. “Constraints: x + y <= 100, x >=20, y >=30.”
u030_mamo.md | MAMO | FIXED | O | B | 0.27 | r | Omitted materials and provided free assembly hours. “Profit: revenue - cost of raw materials - overtime cost.”
u031_mamo.md | MAMO | FIXED | O | B | 0.35 | r | Gross sink receipts. Later reasoning is inconsistent*. “For source: sum_out - sum_in = total_flow variable.”
u032_mamo.md | MAMO | FIXED | K | B | 0.07 | v | MTZ blocks return to city 1. “Add constraints: u[i] - u[j] + n * x[i][j] <= n-1 for all i != j, i != 1, j != 1.”
u033_mamo.md | MAMO | FIXED | K | B | 0.34 | r | Deficit origins can ship without supply caps. THINK miscalculates totals but models all origins*. “Use <= supply and >= demand.”
u034_mamo.md | MAMO | FIXED | O | B | 0.26 | r | Gross departures overstate delivery. “For source: sum outgoing - sum incoming = flow_value.”
u035_mamo.md | MAMO | FIXED | O | B | 0.11 | r | Cycles through source counted. “For source: sum outflow - sum inflow = F (objective).”
u036_mamo.md | MAMO | FIXED | K | B | 0.05 | r | Forbids retaining cars locally. “But we also could keep cars where they are.”
u037_mamo.md | MAMO | FIXED | K | B | 0.22 | v | MTZ forbids final arc back to depot. “Add constraints: u[i] - u[j] + n * x[i][j] <= n-1 for all i!=j, i,j>0?”
u038_mamo.md | MAMO | FIXED | K | B | 0.14 | r | Allegedly redundant equality forces zero sink receipts. “For source: outflow - inflow = flow value.”
u039_mamo.md | MAMO | FIXED | I | B | 0.07 | r | Continuous portions*. “Usually for such problems, we can assume integer numbers of servings.”

u040_mamo.md | MAMO | NOT_FIXED | G | Y | 0.17 | n | Four-city Hamiltonian optimum 176. Gold 160 permits paired subtours.
u041_mamo.md | MAMO | NOT_FIXED | K | N | — | v | Opposing order constraints on the same undirected edge. THINK introduces a different depot-ordering error.
u042_mamo.md | MAMO | NOT_FIXED | K | Y | 0.05 | r | Forces 100 hires. “x + y = 100”
u043_mamo.md | MAMO | NOT_FIXED | K | Y | 0.14 | v | All-pair MTZ prevents closing tour.
u044_mamo.md | MAMO | NOT_FIXED | G | Y | 0.01 | n | Missing departmental bounds and ambiguous shortfall wording.
u045_mamo.md | MAMO | NOT_FIXED | K | Y | 0.13 | n | Absolute gap versus intended signed gap*. Big-M also clips extreme gaps.
u046_mamo.md | MAMO | NOT_FIXED | K | Y | 0.03 | n | Two-sided difference cap versus apparently signed benchmark interpretation*.
u047_mamo.md | MAMO | NOT_FIXED | G | Y | 0.05 | n | Dollar budget contradicts required revenue under stated unit costs.
u048_mamo.md | MAMO | NOT_FIXED | G | Y | 0.30 | n | Unspecified departmental caps replaced with 1000.
u049_mamo.md | MAMO | NOT_FIXED | K | N | — | v | Undirected order conflicts. THINK instead applies directed MTZ to every pair.
u050_mamo.md | MAMO | NOT_FIXED | K | Y | 0.91 | v | Depot included by OR test. THINK still orders return edge.
u051_mamo.md | MAMO | NOT_FIXED | G | Y | 0.29 | n | Missing allocation bounds and unclear shortfall direction.
u052_mamo.md | MAMO | NOT_FIXED | K | Y | 0.08 | r | Forced all eight tasks. “x+y+z=8.”
u053_mamo.md | MAMO | NOT_FIXED | S | Y | 0.83 | s | Likely truncates a near-18 floating-point optimum*. “Use int(cost).”
u054_mamo.md | MAMO | NOT_FIXED | G | Y | 0.17 | n | Weighted spend cap implies revenue at most 2500 despite minimum 10000.
u055_mamo.md | MAMO | NOT_FIXED | I | Y | 0.02 | r | Whole thousands erase $500 increments*. Gold rounding also unclear.
u056_mamo.md | MAMO | NOT_FIXED | K | Y | 0.17 | v | MTZ includes every city.
u057_mamo.md | MAMO | NOT_FIXED | K | Y | 0.33 | v | No depot exemption from ordering.
u058_mamo.md | MAMO | NOT_FIXED | G | Y | 0.09 | n | Gold 120 requires (12,0), violating the eight-hour gap.
u059_mamo.md | MAMO | NOT_FIXED | K | Y | 0.35 | v | MTZ includes the closing edge.

u060_optibench.md | OptiBench | FIXED | V | B | 0.16 | r | Dropped factor two on golf-cart count. “Equivalent to 2x <= 3y.”
u061_optibench.md | OptiBench | FIXED | X | D | 0.40 | n | Bilinear acres × hours rejected. Envelope tight at minimum labor*. “Since variables are continuous and domain bounded, we could use bilinear to linear conversion with McCormick envelopes.”
u062_optibench.md | OptiBench | FIXED | G | E | 0.26 | n | CHEAP charges double layers correctly. Gold prices single layers*. “So total area = 4*s*h + 2*s^2.”
u063_optibench.md | OptiBench | FIXED | V | B | 0.12 | r | Reversed truck weights and pooled blank stocks*. “So constraint: 1* (# of T-shirt boxes) + 3* (# of sweatshirt boxes) <= 1200.”
u064_optibench.md | OptiBench | FIXED | K | B | 0.21 | r | Both shifts charged to daytime budget. “Day: 6*x1 + 15*x3 <= 1200”
u065_optibench.md | OptiBench | FIXED | O | B | 0.23 | n | Maximum batch duration versus additive processing*. “But maybe the time is additive: Each unit of A takes 30 seconds to be effective, so 30x seconds; each unit of B takes 45 seconds, so 45y seconds; total time 30x + 45y.”
u066_optibench.md | OptiBench | FIXED | S | D | 0.67 | n | Raw product violates CVXPY rules. “Use SLSQP.”
u067_optibench.md | OptiBench | FIXED | K | B | 0.07 | r | Reversed minimum paint quality. “Quality constraint: 50 x + 90 y >= 80.”
u068_optibench.md | OptiBench | FIXED | S | D | 0.09 | s | Correct integer model, probable float truncation*. “Let's use OR-Tools CP-SAT for integer programming.”
u069_optibench.md | OptiBench | FIXED | O | B | 0.04 | r | Total profit replaces hourly efficiency. “Problem: maximize profit efficiency: profit per hour of production time.”
u070_optibench.md | OptiBench | FIXED | I | B | 0.12 | r | LP permits fractional appliances. “In a business, integer.”
u071_optibench.md | OptiBench | FIXED | O | B | 0.18 | r | Total team profit printed. “Average net profit per team = (sum_i (profit_i * x_i)) / (sum_i x_i).”
u072_optibench.md | OptiBench | FIXED | S | D | 0.06 | n | Local ratio solver fails. “Another approach: use Dinkelbach's algorithm (iterative).”
u073_optibench.md | OptiBench | FIXED | V | B | 0.09 | r | Mixed time scales permit 50 keyboards. “Time: 1.2 x1 + 1.2 x2 <= 6.”
u074_optibench.md | OptiBench | FIXED | O | B | 0.05 | r | Missing per-team normalization. “Goal: maximize average net profit per team across all teams.”
u075_optibench.md | OptiBench | FIXED | S | D | 0.53 | n | Product constraint rejected by CVXPY. “optimize with method 'SLSQP' or 'trust-constr'.”
u076_optibench.md | OptiBench | FIXED | V | B | 0.22 | r | Annualized decade total without request. “So objective minimize total changes: 3*LED + 4*FLU.”
u077_optibench.md | OptiBench | FIXED | X | B | 0.06 | r | Added trucks, trips and margins instead of multiplying*. “Total profit: sum over goods of t_g * r_g * p_g.”
u078_optibench.md | OptiBench | FIXED | O | B | 0.05 | r | Unnormalized profit. “So average net profit per team = (sum_i net_i * x_i) / (sum_i x_i).”
u079_optibench.md | OptiBench | FIXED | O | B | 0.03 | r | Total across 30 teams instead of mean. “Average net profit per team = total net profit / total teams.”
u080_optibench.md | OptiBench | FIXED | O | B | 0.08 | r | Missing division. THINK uses floor division and passes tolerance*. “Average net profit per team = (sum profit_i * x_i)/30.”
u081_optibench.md | OptiBench | FIXED | I | B | 0.08 | r | Fractional pills, although text explicitly requests LP*. “Usually pills count must be integer.”
u082_optibench.md | OptiBench | FIXED | X | B | 0.06 | r | Wrong repeated box dimension. “So the box dimensions: length L, width W, height W.”
u083_optibench.md | OptiBench | FIXED | S | D | 0.80 | s | GLPK_MI exception probably hidden by NBS*. “Use OR-Tools CP-SAT.”
u084_optibench.md | OptiBench | FIXED | X | B | 0.14 | r | Repeated per-slot variables bypass media caps. “So there are maximum numbers of each: TV <= 4, Radio <=10, Newspaper <=7.”
u085_optibench.md | OptiBench | FIXED | I | B | 0.06 | r | Allowed partial cans*. “The problem says "cans" so integer variables.”
u086_optibench.md | OptiBench | FIXED | V | B | 0.19 | r | Westward movement increases residual distance. “After running, location (4 - r, 0).”
u087_optibench.md | OptiBench | FIXED | V | B | 0.09 | r | Doubled van coefficient, tightening share cap. “V <= 0.6*(A+V) because at most 60% of shifts be vans.”
u088_optibench.md | OptiBench | FIXED | G | C | 0.35 | n | Strict volume has no attained minimum*. “So infimum is 75, but not achievable if constraint strict.”
u089_optibench.md | OptiBench | FIXED | I | B | 0.02 | r | Continuous furniture production. “They didn't specify integer, but high-end furniture production counts likely integer.”
u090_optibench.md | OptiBench | FIXED | O | B | 0.23 | n | Parallel activation versus additive processing*. “We want to minimize total time: maybe total time = 30*A + 45*B.”
u091_optibench.md | OptiBench | FIXED | X | B | 0.01 | n | Charged every machine rent unconditionally. “Also machine rental decisions: maybe we need binary variables for renting each machine?”
u092_optibench.md | OptiBench | FIXED | I | B | 0.09 | r | Fractional burgers allowed*. “Usually diet problems allow fractional amounts, but since these are discrete items, we might consider integer.”
u093_optibench.md | OptiBench | FIXED | I | B | 0.06 | r | Half burgers allowed*. “Usually number of hamburgers/wraps is integer.”
u094_optibench.md | OptiBench | FIXED | S | D | 0.25 | s | GLPK failure likely*. THINK also imposes equality on a binding ratio. “We'll use OR-Tools pywraplp.”
u095_optibench.md | OptiBench | FIXED | V | B | 0.19 | r | TV cost copied into radio exposure. “For Radio: 2,000 exposure, cost $6,000.”
u096_optibench.md | OptiBench | FIXED | S | A | 0.51 | s | Printed aspect ratio, benchmark expects area despite question*. “Print ratio of vertical to horizontal dimension of printed area.” → “So we need to print optimal objective value, which is minimal poster area.”
u097_optibench.md | OptiBench | FIXED | O | B | 0.02 | r | Total profit instead of hourly rate. “But we need profit efficiency: (total profit)/(total production time).”
u098_optibench.md | OptiBench | FIXED | X | D | 0.41 | n | Bilinear epigraph and possible broadcasting error. “Let's use Dinkelbach algorithm: iterate:”
u099_optibench.md | OptiBench | FIXED | X | D | 0.41 | n | Variable times energy in CVXPY. Solar budget base also changed. “Use Dinkelbach's algorithm: iterative linearization.”

u100_optibench.md | OptiBench | NOT_FIXED | I | N | — | n | Requested LP permits fractional bags, gold appears to require whole bags*.
u101_optibench.md | OptiBench | NOT_FIXED | G | Y | 0.08 | n | Zero violates strict peach lead. “x > y (strict).”
u102_optibench.md | OptiBench | NOT_FIXED | I | Y | 0.04 | r | Fractional coffee bags. “Usually number of bags integer?”
u103_optibench.md | OptiBench | NOT_FIXED | G | Y | 0.01 | n | 75 scooters and 50 rickshaws meet both bounds.
u104_optibench.md | OptiBench | NOT_FIXED | G | Y | 0.02 | n | Initial occupancy missing. “We don't know total number of apartments.”
u105_optibench.md | OptiBench | NOT_FIXED | G | Y | 0.13 | n | Gold zero violates strict wine lead. “Wine > Kombucha: w > k”
u106_optibench.md | OptiBench | NOT_FIXED | G | Y | 0.06 | n | Minimum bottles need 50000 ml, twice available. “Means adult >= 3 * kids.”
u107_optibench.md | OptiBench | NOT_FIXED | X | Y | 0.04 | n | Each worker credited with every glue output, allocation ambiguous*. “Wait each worker on a line produces same across glue types?”
u108_optibench.md | OptiBench | NOT_FIXED | G | Y | 0.02 | n | Eleven highest-capacity saws cut at most 770 planks.
u109_optibench.md | OptiBench | NOT_FIXED | S | Y | 0.77 | s | Same local optimizer and tight tolerances. Failure reason hidden*.
u110_optibench.md | OptiBench | NOT_FIXED | G | Y | 0.03 | n | Fractional gold conflicts with discrete grill purchase and strict gap. “Since integer, we can enforce E <= G-1.”
u111_optibench.md | OptiBench | NOT_FIXED | G | Y | 0.04 | n | Gold resembles total profit. Both programs compute the explicitly requested rate.
u112_optibench.md | OptiBench | NOT_FIXED | I | Y | 0.02 | n | Fractional nut servings plausible*. “Typically servings can be fractional?”
u113_optibench.md | OptiBench | NOT_FIXED | G | Y | 0.14 | n | $3000 budget caps profit at $6000 despite trip ambiguity.
u114_optibench.md | OptiBench | NOT_FIXED | K | Y | 0.05 | r | Preference imposed as hard carrot minimum. “x >= y?”
u115_optibench.md | OptiBench | NOT_FIXED | G | Y | 0.09 | n | Feasible 14600 beats reference under stated school capacities.
u116_optibench.md | OptiBench | NOT_FIXED | I | Y | 0.04 | n | Fractional milk servings allowed*. “Variables are continuous?”
u117_optibench.md | OptiBench | NOT_FIXED | I | Y | 0.08 | n | Continuous ingredients consistent with explicitly requested LP*. “It's continuous.”
u118_optibench.md | OptiBench | NOT_FIXED | G | Y | 0.05 | n | Gold below cheapest warehouse opening cost.
u119_optibench.md | OptiBench | NOT_FIXED | X | Y | 0.12 | n | One worker contributes all three outputs*. “The table seems to indicate each worker produces that number of units of each glue type.”
```