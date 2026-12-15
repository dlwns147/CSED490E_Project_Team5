# q4b mamo mamo_easy-382 seed 1 — CHEAP_RIGHT_SPEC_WRONG
gold 44 | CHEAP answer 44.0 | SPEC answer None (status re) | THINK right: False

## Problem
In a sports training center, the management needs to schedule training hours for four groups: X, Y, Z and W. The time slots are discrete and cannot be broken down into smaller intervals. Therefore, the number of allocated time slots must be integers. Each group has different requirements in terms of skill development that result in different fatigue scores per hour of training: 2 for group X, 3 for group Y, 4 for group Z and 5 for group W.\n\nThe following constraints apply due to availability of facilities and trainers:\n- The combined training hours of groups X and Y cannot exceed 10 hours.\n- The combined training hours of groups Z and W cannot exceed 12 hours.\n- To ensure a balanced program, the sum of training hours for groups X and Z must be at least 6.\n- Similarly, the sum of training hours for groups Y and W must be at least 8.\n\nMoreover, each group has specific limits on how many hours they can train:\n- Group X can train between 0 to 5 hours,\n- Group Y can train between 0 to 5 hours,\n- Group Z can train between 0 to 6 hours,\n- Group W can train between 0 to 6 hours.\n\nGiven these conditions, what is the minimum total fatigue score that meets all these constraints when allocating the optimal number of training hours among the four groups (X,Y,Z,W)? Provide your answer rounded to nearest whole number.

## CHEAP code
```python
from ortools.linear_solver import pywraplp

def main():
    # Create the solver
    solver = pywraplp.Solver.CreateSolver('SCIP')

    # Create variables for the number of training hours for each group
    x = solver.NumVar(0, 5, 'X')
    y = solver.NumVar(0, 5, 'Y')
    z = solver.NumVar(0, 6, 'Z')
    w = solver.NumVar(0, 6, 'W')

    # Objective function: minimize total fatigue score
    # Fatigue scores: X=2, Y=3, Z=4, W=5
    objective = 2 * x + 3 * y + 4 * z + 5 * w
    solver.Minimize(objective)

    # Constraints
    # 1. X + Y <= 10
    solver.Add(x + y <= 10)

    # 2. Z + W <= 12
    solver.Add(z + w <= 12)

    # 3. X + Z >= 6
    solver.Add(x + z >= 6)

    # 4. Y + W >= 8
    solver.Add(y + w >= 8)

    # Solve the problem
    result_status = solver.Solve()

    if result_status == solver.OPTIMAL:
        # Calculate and print the minimum total fatigue score
        total_fatigue = 2 * x.solution_value() + 3 * y.solution_value() + 4 * z.solution_value() + 5 * w.solution_value()
        print(int(round(total_fatigue)))
    else:
        print("No Best Solution")

if __name__ == '__main__':
    main()

```

## SPEC: the formulation it wrote
### Problem Formulation

**Variables and domains:**
- $ x $: Training hours for group X, $ 0 \leq x \leq 5 $
- $ y $: Training hours for group Y, $ 0 \leq y \leq 5 $
- $ z $: Training hours for group Z, $ 0 \leq z \leq 6 $
- $ w $: Training hours for group W, $ 0 \leq w \leq 6 $

**Objective and direction:**
- Minimize total fatigue score: $ 2x + 3y + 4z + 5w $
- Direction: Minimize

**Constraints:**
- $ x + y \leq 10 $ (X and Y combined hours ≤ 10)
- $ z + w \leq 12 $ (Z and W combined hours ≤ 12)
- $ x + z \geq 6 $ (X and Z combined hours ≥ 6)
- $ y + w \geq 8 $ (Y and W combined hours ≥ 8)
- $ 0 \leq x \leq 5 $
- $ 0 \leq y \leq 5 $
- $ 0 \leq z \leq 6 $
- $ 0 \leq w \leq 6 $

**Reported value:**
- Minimum total fatigue score (rounded to nearest whole number)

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
    x = solver.NumVar(0, 5, 'x')
    y = solver.NumVar(0, 5, 'y')
    z = solver.NumVar(0, 6, 'z')
    w = solver.NumVar(0, 6, 'w')

    # Objective: minimize total fatigue score
    objective = solver.Objective()
    objective.SetMinimization()
    objective.SetCoefficient(x, 2)
    objective.SetCoefficient(y, 3)
    objective.SetCoefficient(z, 4)
    objective.SetCoefficient(w, 5)
    objective.SetObjectiveConstant(0)

    # Constraints
    # X + Y <= 10
    solver.Add(x + y <= 10)
    # Z + W <= 12
    solver.Add(z + w <= 12)
    # X + Z >= 6
    solver.Add(x + z >= 6)
    # Y + W >= 8
    solver.Add(y + w >= 8)

    # Solve the problem
    result = solver.Solve()

    if result == solver.OPTIMAL:
        # Calculate and round the total fatigue score
        total_fatigue = 2 * x.solution_value() + 3 * y.solution_value() + 4 * z.solution_value() + 5 * w.solution_value()
        print(round(total_fatigue))
    else:
        print("No Best Solution")

if __name__ == "__main__":
    main()

```

## SPEC stdout / error (tail)

eback (most recent call last):
  File "/tmp/sbx_robf0h9g/main.py", line 46, in <module>
    main()
  File "/tmp/sbx_robf0h9g/main.py", line 23, in main
    objective.SetObjectiveConstant(0)
    ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
AttributeError: 'Objective' object has no attribute 'SetObjectiveConstant'

