# q4b mamo mamo_easy-248 seed 1 — CHEAP_RIGHT_SPEC_WRONG
gold 16 | CHEAP answer 16.0 | SPEC answer None (status re) | THINK right: False

## Problem
A company needs to schedule shifts for three types of workers: type X, Y, and Z. The total number of shifts across all types cannot exceed 24 in a day due to operational constraints. Each shift of worker type X, Y, and Z costs the company 8, 6, and 10 units respectively.\n\nThe following conditions must also be met:\n- The number of shifts for worker type X should be at least 2 more than those for worker type Y due to skill requirements.\n- The difference between the number of shifts for worker types Y and Z should not exceed 4 to maintain a balanced workforce.\n\nFurthermore, there are limits on how many shifts each type of worker can cover in a day: Worker type X can cover up to 12 shifts; Worker type Y can cover up to 8 shifts; Worker type Z can cover up to 6 shifts.\n\nGiven that the company aims to minimize the total cost while meeting all these conditions (and bearing in mind that the number of shifts has to be whole numbers), what is the minimum total cost? Provide your answer rounded off to the nearest unit.

## CHEAP code
```python
from ortools.linear_solver import pywraplp

def main():
    # Create the solver
    solver = pywraplp.Solver.CreateSolver('SCIP')
    if not solver:
        print("No Best Solution")
        return

    # Variables
    x = solver.NumVar(0, 12, 'x')  # Type X shifts
    y = solver.NumVar(0, 8, 'y')   # Type Y shifts
    z = solver.NumVar(0, 6, 'z')   # Type Z shifts

    # Objective: minimize cost
    cost_x = 8
    cost_y = 6
    cost_z = 10
    objective = cost_x * x + cost_y * y + cost_z * z
    solver.Minimize(objective)

    # Constraints
    # 1. Total shifts <= 24
    solver.Add(x + y + z <= 24)

    # 2. x >= y + 2
    solver.Add(x >= y + 2)

    # 3. |y - z| <= 4
    solver.Add(y - z <= 4)
    solver.Add(z - y <= 4)

    # 4. x <= 12
    solver.Add(x <= 12)

    # 5. y <= 8
    solver.Add(y <= 8)

    # 6. z <= 6
    solver.Add(z <= 6)

    # Solve the problem
    result_status = solver.Solve()

    if result_status == solver.OPTIMAL:
        total_cost = int(round(solver.Objective().Value()))
        print(total_cost)
    else:
        print("No Best Solution")

if __name__ == '__main__':
    main()

```

## SPEC: the formulation it wrote
### Problem Formulation

**Variables and domains:**
- $ x $: Number of shifts for worker type X, $ 0 \leq x \leq 12 $
- $ y $: Number of shifts for worker type Y, $ 0 \leq y \leq 8 $
- $ z $: Number of shifts for worker type Z, $ 0 \leq z \leq 6 $

**Objective and direction:**
- Minimize total cost: $ 8x + 6y + 10z $
- Direction: Minimize

**Constraints:**
- Total shifts: $ x + y + z \leq 24 $
- Shifts for X at least 2 more than Y: $ x \geq y + 2 $
- Difference between Y and Z not more than 4: $ |y - z| \leq 4 $
- Non-negativity and integer constraints: $ x, y, z \in \mathbb{Z}_{\geq 0} $

**Reported value:**
- Minimum total cost (rounded to nearest unit)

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

    # Create variables
    x = solver.NumVar(0, 12, 'x')
    y = solver.NumVar(0, 8, 'y')
    z = solver.NumVar(0, 6, 'z')

    # Objective: minimize cost
    objective = solver.Objective()
    objective.SetMinimization()
    objective.SetCoefficient(x, 8)
    objective.SetCoefficient(y, 6)
    objective.SetCoefficient(z, 10)
    objective.SetObjectiveConstant(0)

    # Constraint: total shifts <= 24
    solver.Add(x + y + z <= 24)

    # Constraint: x >= y + 2
    solver.Add(x >= y + 2)

    # Constraint: |y - z| <= 4
    solver.Add(y - z <= 4)
    solver.Add(z - y <= 4)

    # Solve the problem
    result = solver.Solve()

    if result == solver.OPTIMAL:
        total_cost = int(round(8 * x.solution_value() + 6 * y.solution_value() + 10 * z.solution_value()))
        print(total_cost)
    else:
        print("No Best Solution")

if __name__ == '__main__':
    main()

```

## SPEC stdout / error (tail)

eback (most recent call last):
  File "/tmp/sbx_3kon7bbb/main.py", line 43, in <module>
    main()
  File "/tmp/sbx_3kon7bbb/main.py", line 21, in main
    objective.SetObjectiveConstant(0)
    ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
AttributeError: 'Objective' object has no attribute 'SetObjectiveConstant'

