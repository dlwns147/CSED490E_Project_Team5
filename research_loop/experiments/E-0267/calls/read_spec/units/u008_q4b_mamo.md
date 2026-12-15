# q4b mamo mamo_easy-148 seed 1 — CHEAP_RIGHT_SPEC_WRONG
gold 250 | CHEAP answer 250.0 | SPEC answer None (status re) | THINK right: True

## Problem
A shipping company operates two types of cargo ships, X and Y. Each ship type has different capacities and costs associated with it. The company needs to decide how many of each type of ship to operate in order to meet a demand for transporting at least 50 units of goods. Specifically, one unit of good can be transported by either one ship X or one ship Y. However, due to fuel consumption and maintenance requirements, the combined operation of 2 ships X and one ship Y cannot exceed 120 units.\n\nOperating a ship X costs 7 units while operating a ship Y costs 5 units. Both types of ships must be operated in whole numbers due to the indivisible nature of the ships.\n\nGiven these conditions, what is the minimum total cost for operating the ships to meet the demand for goods transportation while adhering to operational constraints? Provide your answer rounded off to nearest whole number.

## CHEAP code
```python
from ortools.linear_solver import pywraplp

def main():
    # Create the solver
    solver = pywraplp.Solver.CreateSolver('SCIP')
    if not solver:
        print("No Best Solution")
        return

    # Define variables
    x = solver.NumVar(0, solver.infinity(), "x")
    y = solver.NumVar(0, solver.infinity(), "y")

    # Objective: minimize cost
    cost_x = 7
    cost_y = 5
    solver.Minimize(solver.Sum([cost_x * x, cost_y * y]))

    # Constraint 1: total goods transported >= 50
    solver.Add(solver.Sum([x, y]) >= 50)

    # Constraint 2: combined operation of 2X and 1Y <= 120
    solver.Add(solver.Sum([2 * x, y]) <= 120)

    # Solve the problem
    result = solver.Solve()

    if result == solver.OPTIMAL:
        total_cost = int(round(solver.Objective().Value()))
        print(total_cost)
    else:
        print("No Best Solution")

if __name__ == "__main__":
    main()

```

## SPEC: the formulation it wrote
### Formulation

**Variables and domains:**
- $ x $: number of ships X, $ x \in \mathbb{Z}_{\geq 0} $
- $ y $: number of ships Y, $ y \in \mathbb{Z}_{\geq 0} $

**Objective and direction:**
- Minimize total cost: $ 7x + 5y $
- Direction: Minimization

**Constraints:**
- Transport at least 50 units: $ x + y \geq 50 $
- Combined operation of 2 ships X and 1 ship Y cannot exceed 120 units: $ 2x + y \leq 120 $
- Non-negativity and integrality: $ x, y \in \mathbb{Z}_{\geq 0} $

**Reported value:**
- Minimum total cost (in units)

---



## SPEC code
```python
from ortools.linear_solver import pywraplp

def main():
    # Create the solver
    solver = pywraplp.Solver.CreateSolver('SCIP')
    if not solver:
        print("No Best Solution")
        return

    # Variables
    x = solver.NumVar(0, solver.infinity(), 'x')
    y = solver.NumVar(0, solver.infinity(), 'y')

    # Objective: minimize 7x + 5y
    objective = solver.Objective()
    objective.SetMinimize(solver.Sum([7 * x, 5 * y]))

    # Constraints
    # 1. x + y >= 50
    solver.Add(x + y >= 50)

    # 2. 2x + y <= 120
    solver.Add(2 * x + y <= 120)

    # Solve
    result = solver.Solve()

    if result == solver.OPTIMAL:
        total_cost = 7 * x.solution_value() + 5 * y.solution_value()
        print(int(round(total_cost)))
    else:
        print("No Best Solution")

if __name__ == '__main__':
    main()

```

## SPEC stdout / error (tail)

aceback (most recent call last):
  File "/tmp/sbx_7ptt_rog/main.py", line 35, in <module>
    main()
  File "/tmp/sbx_7ptt_rog/main.py", line 16, in main
    objective.SetMinimize(solver.Sum([7 * x, 5 * y]))
    ^^^^^^^^^^^^^^^^^^^^^
AttributeError: 'Objective' object has no attribute 'SetMinimize'

