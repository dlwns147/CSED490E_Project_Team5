# q4b mamo mamo_easy-278 seed 1 — CHEAP_RIGHT_SPEC_WRONG
gold 22 | CHEAP answer 22.0 | SPEC answer None (status re) | THINK right: False

## Problem
A sports coach is planning the weekly training schedule for three groups of athletes: group X focuses on strength training, group Y on agility drills, and group Z on strategic game planning. The number of sessions assigned to each group must be a whole number due to scheduling practicalities. Furthermore, the total hours allocated per week are constrained as follows:\n\n- The combined number of sessions for strength training (group X) and agility drills (group Y) should be at least 6.\n- The difference between the number of sessions dedicated to agility drills (group Y) and strategic game planning (group Z) should not exceed 1, maintaining a balanced approach in physical and mental preparation.\n- The combined number of sessions for strength training (group X) and strategic game planning (group Z) cannot exceed 8, ensuring that athletes are not overworked.\n\nEach session with groups X, Y, and Z yields fatigue scores which affect the athletes' recovery times; these scores are respectively 4, 2, and 3 units per session. The coach aims to minimize total fatigue while adhering to all constraints mentioned above.\n\nGiven that each group has specific bounds on session allocation due to available resources: What is the minimum total fatigue score that can be achieved given optimal session allocation across the three groups? Provide your answer rounded off to the nearest whole number.

## CHEAP code
```python
from ortools.linear_solver import pywraplp

def main():
    # Create the solver
    solver = pywraplp.Solver.CreateSolver('SCIP')
    if not solver:
        print("No Best Solution")
        return

    # Variables: number of sessions for each group
    x = solver.NumVar(0, solver.infinity(), "x")
    y = solver.NumVar(0, solver.infinity(), "y")
    z = solver.NumVar(0, solver.infinity(), "z")

    # Objective: minimize total fatigue
    fatigue = 4 * x + 2 * y + 3 * z
    solver.Minimize(fatigue)

    # Constraints
    # 1. x + y >= 6
    solver.Add(x + y >= 6)

    # 2. |y - z| <= 1
    solver.Add(y - z <= 1)
    solver.Add(z - y <= 1)

    # 3. x + z <= 8
    solver.Add(x + z <= 8)

    # Solve the problem
    result_status = solver.Solve()

    if result_status == solver.OPTIMAL:
        total_fatigue = 4 * x.solution_value() + 2 * y.solution_value() + 3 * z.solution_value()
        print(int(round(total_fatigue)))
    else:
        print("No Best Solution")

if __name__ == "__main__":
    main()

```

## SPEC: the formulation it wrote
**Formulation:**

- **Variables and domains:**
  - $ x $: Number of sessions for group X (strength training), $ x \in \mathbb{Z}_{\geq 0} $
  - $ y $: Number of sessions for group Y (agility drills), $ y \in \mathbb{Z}_{\geq 0} $
  - $ z $: Number of sessions for group Z (strategic game planning), $ z \in \mathbb{Z}_{\geq 0} $

- **Objective and direction:**
  - Minimize total fatigue score: $ 4x + 2y + 3z $
  - Direction: Minimize

- **Constraints:**
  - $ x + y \geq 6 $: Combined sessions for strength and agility must be at least 6
  - $ |y - z| \leq 1 $: Difference between agility and strategic sessions should not exceed 1
  - $ x + z \leq 8 $: Combined sessions for strength and strategic must not exceed 8
  - $ x, y, z \geq 0 $: Non-negativity

- **Reported value:**
  - Minimum total fatigue score (rounded to nearest whole number)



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
    z = solver.NumVar(0, solver.infinity(), 'z')

    # Objective: minimize 4x + 2y + 3z
    objective = solver.Objective()
    objective.SetObjectiveExpression(solver.Sum([4 * x, 2 * y, 3 * z]))
    objective.Minimize()

    # Constraints
    # 1. x + y >= 6
    solver.Add(x + y >= 6)

    # 2. |y - z| <= 1
    solver.Add(y - z <= 1)
    solver.Add(z - y <= 1)

    # 3. x + z <= 8
    solver.Add(x + z <= 8)

    # Solve
    result = solver.Solve()

    if result == solver.OPTIMAL:
        total_fatigue = int(round(4 * x.solution_value() + 2 * y.solution_value() + 3 * z.solution_value()))
        print(total_fatigue)
    else:
        print("No Best Solution")

if __name__ == "__main__":
    main()

```

## SPEC stdout / error (tail)

"/tmp/sbx_xyqt0s23/main.py", line 41, in <module>
    main()
  File "/tmp/sbx_xyqt0s23/main.py", line 17, in main
    objective.SetObjectiveExpression(solver.Sum([4 * x, 2 * y, 3 * z]))
    ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
AttributeError: 'Objective' object has no attribute 'SetObjectiveExpression'

