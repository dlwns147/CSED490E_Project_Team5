# q4b optibench optibench-120 seed 1 — CHEAP_RIGHT_SPEC_WRONG
gold 9666000.0 | CHEAP answer 9666666.666666666 | SPEC answer None (status ok) | THINK right: True

## Problem
Dorian Auto is considering manufacturing three types of autos: compact, midsize, and large. The resources required for, and the profits yielded by, each type of car are shown in the following Table. Currently, 10,000 tons of steel and 120,000 hours of labor are available. For production of a type of car to be economically feasible, at least 1,000 cars of that type must be produced. Maximize Dorian's profit.

Table (Resources required and profits yielded for each type of car):
| Auto Type | Steel Required (tons) | Labor Required (hours) | Profit Yielded ($) |
|-----------|-----------------------|------------------------|--------------------|
| Compact   | 1.5                   | 30                     | 2,000              |
| Midsize   | 3                     | 40                     | 3,000              |
| Large     | 5                     | 25                     | 4,000              |

## CHEAP code
```python
# Import necessary libraries
import sys
from ortools.linear_solver import pywraplp

# Initialize the solver
solver = pywraplp.Solver.CreateSolver('SCIP')

# Define variables
compact = solver.NumVar(1000, solver.infinity(), "Compact")
midsize = solver.NumVar(1000, solver.infinity(), "Midsize")
large = solver.NumVar(1000, solver.infinity(), "Large")

# Define the objective function: maximize profit
solver.Maximize(
    2000 * compact + 3000 * midsize + 4000 * large
)

# Define constraints
# Steel constraint: 1.5*compact + 3*midsize + 5*large <= 10000
solver.Add(1.5 * compact + 3 * midsize + 5 * large <= 10000)

# Labor constraint: 30*compact + 40*midsize + 25*large <= 120000
solver.Add(30 * compact + 40 * midsize + 25 * large <= 120000)

# Solve the problem
status = solver.Solve()

# Check if the solution is optimal
if status == solver.OPTIMAL:
    print(f"{solver.Objective().Value()}")
else:
    print("No Best Solution")

```

## SPEC: the formulation it wrote
**Formulation:**

- **Variables and domains:**
  - $ x_1 $: Number of compact cars produced (integer ≥ 1,000)
  - $ x_2 $: Number of midsize cars produced (integer ≥ 1,000)
  - $ x_3 $: Number of large cars produced (integer ≥ 1,000)

- **Objective and direction:**
  - Maximize profit: $ 2000x_1 + 3000x_2 + 4000x_3 $

- **Constraints:**
  - Steel constraint: $ 1.5x_1 + 3x_2 + 5x_3 \leq 10000 $
  - Labor constraint: $ 30x_1 + 40x_2 + 25x_3 \leq 120000 $
  - Minimum production for each type: $ x_1 \geq 1000 $, $ x_2 \geq 1000 $, $ x_3 \geq 1000 $

- **Reported value:**
  - Optimal total profit (in dollars)



## SPEC code
```python
import ortools.linear_solver.pywraplp as pywraplp

def main():
    # Create the solver
    solver = pywraplp.Solver.CreateSolver('SCIP')

    # Create variables
    x1 = solver.NumVar(1000, solver.infinity(), "x1")
    x2 = solver.NumVar(1000, solver.infinity(), "x2")
    x3 = solver.NumVar(1000, solver.infinity(), "x3")

    # Objective function: maximize profit
    objective = solver.Objective()
    objective.SetCoefficient(x1, 2000)
    objective.SetCoefficient(x2, 3000)
    objective.SetCoefficient(x3, 4000)
    objective.SetMaximization()

    # Steel constraint
    steel_constraint = solver.Constraint(0, 10000)
    steel_constraint.SetCoefficient(x1, 1.5)
    steel_constraint.SetCoefficient(x2, 3)
    steel_constraint.SetCoefficient(x3, 5)

    # Labor constraint
    labor_constraint = solver.Constraint(0, 120000)
    labor_constraint.SetCoefficient(x1, 30)
    labor_constraint.SetCoefficient(x2, 40)
    labor_constraint.SetCoefficient(x3, 25)

    # Solve the problem
    status = solver.Solve()

    if status == solver.OPTIMAL:
        print(f"Optimal profit: ${objective.Value():.2f}")
    else:
        print("No Best Solution")

if __name__ == "__main__":
    main()

```

## SPEC stdout / error (tail)
Optimal profit: $9666666.67


