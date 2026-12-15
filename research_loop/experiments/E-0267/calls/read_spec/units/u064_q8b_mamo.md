# q8b mamo mamo_easy-274 seed 1 — CHEAP_SILENT_WRONG_THINK_RIGHT_SPEC_WRONG
gold 200 | CHEAP answer NBS | SPEC answer NBS (status ok) | THINK right: True

## Problem
A sports team is planning their training schedule for the upcoming season. The team consists of three groups, each focusing on a different aspect: Group $X$ focuses on endurance, Group $Y$ on skill development, and Group $Z$ on strategy. The coach wants to minimize the overall fatigue score while ensuring that the training is effective.\n\nEach hour of training contributes to the fatigue score differently: It's 10 for group $X$, 15 for group $Y$, and 20 for group $Z$. The total hours spent in training by all groups should not exceed 100 hours per week due to physical limitations and recovery needs.\n\nTo ensure a balanced program, the following conditions must be met:\n- The difference between the hours spent by group X and group Y should be at least 20 hours. This ensures that endurance (Group X) is given more focus than skill development (Group Y).\n- The difference between the hours spent by Group Z and Group X should not exceed 30 hours. This ensures that strategic thinking (Group Z) does not lag too far behind endurance training (Group X).\n\nThe allocation of time for each group has certain bounds due to specific constraints:\n- Group X can train from zero up to a maximum of 60 hours per week.\n- For Group Y, it's from zero up to a maximum of 50 hours per week.\n- And for Group Z, it's from zero up to a maximum of 70 hours per week.\n\nGiven these constraints, how can they minimize the total fatigue score while adhering to these conditions? Remember that training schedules need to be in whole numbers as partial-hour schedules are impractical. What is this minimum total fatigue score? Provide your answer rounded off to nearest whole number.

## CHEAP code
```python
from ortools.linear_solver import pywraplp

def main():
    # Create the solver
    solver = pywraplp.Solver.CreateSolver('SCIP')

    # Define variables for hours spent by each group
    x = solver.IntVar(0, 60, 'x')  # Group X: 0 to 60 hours
    y = solver.IntVar(0, 50, 'y')  # Group Y: 0 to 50 hours
    z = solver.IntVar(0, 70, 'z')  # Group Z: 0 to 70 hours

    # Objective function: minimize fatigue score
    # Fatigue = 10*x + 15*y + 20*z
    objective = solver.Objective()
    objective.SetCoefficient(x, 10)
    objective.SetCoefficient(y, 15)
    objective.SetCoefficient(z, 20)
    objective.SetMinimization()

    # Constraints
    # 1. Total training hours should not exceed 100
    solver.Add(x + y + z <= 100)

    # 2. |x - y| >= 20
    # This is equivalent to two constraints: x - y >= 20 or y - x >= 20
    solver.Add(x - y >= 20)
    solver.Add(y - x >= 20)

    # 3. |z - x| <= 30
    # This is equivalent to two constraints: z - x <= 30 and x - z <= 30
    solver.Add(z - x <= 30)
    solver.Add(x - z <= 30)

    # Solve the problem
    status = solver.Solve()

    # Check if a solution exists
    if status != pywraplp.Solver.OPTIMAL:
        print("No Best Solution")
        return

    # Calculate the total fatigue score
    total_fatigue = 10 * x.solution_value() + 15 * y.solution_value() + 20 * z.solution_value()
    print(round(total_fatigue))

if __name__ == '__main__':
    main()

```

## SPEC: the formulation it wrote


## SPEC code
```python
from ortools.linear_solver import pywraplp

def main():
    solver = pywraplp.Solver.CreateSolver('SCIP')
    if not solver:
        print("No Best Solution")
        return

    # Define variables
    x = solver.IntVar(0, 60, 'x')
    y = solver.IntVar(0, 50, 'y')
    z = solver.IntVar(0, 70, 'z')

    # Objective: minimize 10x + 15y + 20z
    objective = solver.Objective()
    objective.SetCoefficient(x, 10)
    objective.SetCoefficient(y, 15)
    objective.SetCoefficient(z, 20)
    objective.SetMinimization()

    # Constraints
    # Total training hours per week ≤ 100
    total_hours = solver.Constraint(0, 100, 'total_hours')
    total_hours.SetCoefficient(x, 1)
    total_hours.SetCoefficient(y, 1)
    total_hours.SetCoefficient(z, 1)

    # |x - y| ≥ 20
    # (x - y) ≥ 20 or (y - x) ≥ 20
    constraint1 = solver.Constraint(20, solver.infinity(), 'x_y_diff_low')
    constraint1.SetCoefficient(x, 1)
    constraint1.SetCoefficient(y, -1)

    constraint2 = solver.Constraint(20, solver.infinity(), 'y_x_diff_low')
    constraint2.SetCoefficient(y, 1)
    constraint2.SetCoefficient(x, -1)

    # |z - x| ≤ 30
    # -30 ≤ z - x ≤ 30
    constraint3 = solver.Constraint(-30, 30, 'z_x_diff_low')
    constraint3.SetCoefficient(z, 1)
    constraint3.SetCoefficient(x, -1)

    # Solve
    result_status = solver.Solve()

    if result_status != pywraplp.Solver.OPTIMAL:
        print("No Best Solution")
    else:
        total_fatigue = 10 * x.solution_value() + 15 * y.solution_value() + 20 * z.solution_value()
        print(int(round(total_fatigue)))

if __name__ == '__main__':
    main()

```

## SPEC stdout / error (tail)
No Best Solution


