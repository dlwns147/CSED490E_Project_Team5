# q4b mamo mamo_easy-274 seed 1 — CHEAP_SILENT_WRONG_THINK_RIGHT_SPEC_WRONG
gold 200 | CHEAP answer NBS | SPEC answer None (status re) | THINK right: True

## Problem
A sports team is planning their training schedule for the upcoming season. The team consists of three groups, each focusing on a different aspect: Group $X$ focuses on endurance, Group $Y$ on skill development, and Group $Z$ on strategy. The coach wants to minimize the overall fatigue score while ensuring that the training is effective.\n\nEach hour of training contributes to the fatigue score differently: It's 10 for group $X$, 15 for group $Y$, and 20 for group $Z$. The total hours spent in training by all groups should not exceed 100 hours per week due to physical limitations and recovery needs.\n\nTo ensure a balanced program, the following conditions must be met:\n- The difference between the hours spent by group X and group Y should be at least 20 hours. This ensures that endurance (Group X) is given more focus than skill development (Group Y).\n- The difference between the hours spent by Group Z and Group X should not exceed 30 hours. This ensures that strategic thinking (Group Z) does not lag too far behind endurance training (Group X).\n\nThe allocation of time for each group has certain bounds due to specific constraints:\n- Group X can train from zero up to a maximum of 60 hours per week.\n- For Group Y, it's from zero up to a maximum of 50 hours per week.\n- And for Group Z, it's from zero up to a maximum of 70 hours per week.\n\nGiven these constraints, how can they minimize the total fatigue score while adhering to these conditions? Remember that training schedules need to be in whole numbers as partial-hour schedules are impractical. What is this minimum total fatigue score? Provide your answer rounded off to nearest whole number.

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
    x = solver.NumVar(0, 60, 'X')
    y = solver.NumVar(0, 50, 'Y')
    z = solver.NumVar(0, 70, 'Z')

    # Objective function: minimize total fatigue
    solver.Minimize(solver.Sum([10 * x, 15 * y, 20 * z]))

    # Constraints
    # Total hours <= 100
    solver.Add(x + y + z <= 100)

    # |X - Y| >= 20
    solver.Add(x - y >= 20)
    solver.Add(y - x >= 20)

    # |Z - X| <= 30
    solver.Add(z - x <= 30)
    solver.Add(x - z <= 30)

    # Solve the problem
    result_status = solver.Solve()

    if result_status == solver.OPTIMAL:
        total_fatigue = 10 * x.solution_value() + 15 * y.solution_value() + 20 * z.solution_value()
        print(int(round(total_fatigue)))
    else:
        print("No Best Solution")

if __name__ == '__main__':
    main()

```

## SPEC: the formulation it wrote
**Formulation:**

- **Variables and domains:**
  - $ x $: Hours for Group X (0 ≤ $ x $ ≤ 60)
  - $ y $: Hours for Group Y (0 ≤ $ y $ ≤ 50)
  - $ z $: Hours for Group Z (0 ≤ $ z $ ≤ 70)

- **Objective and direction:**
  - Minimize total fatigue score: $ 10x + 15y + 20z $
  - Direction: Minimize

- **Constraints:**
  - $ x + y + z \leq 100 $ (Total training hours per week)
  - $ |x - y| \geq 20 $ (Endurance vs. skill development balance)
  - $ |z - x| \leq 30 $ (Strategy vs. endurance balance)
  - $ x, y, z \in \mathbb{Z}_{\geq 0} $ (Whole number of hours)

- **Reported value:**
  - Minimum total fatigue score (rounded to nearest whole number)



## SPEC code
```python
from ortools.linear_solver import pywraplp

def main():
    # Create the solver
    solver = pywraplp.Solver.CreateSolver('scip')
    if not solver:
        print("No Best Solution")
        return

    # Create variables
    x = solver.NumVar(0, 60, 'x')
    y = solver.NumVar(0, 50, 'y')
    z = solver.NumVar(0, 70, 'z')

    # Objective: minimize 10x + 15y + 20z
    objective = solver.Objective()
    objective.SetMinimization()
    objective.SetCoefficient(x, 10)
    objective.SetCoefficient(y, 15)
    objective.SetCoefficient(z, 20)

    # Constraint: x + y + z <= 100
    constraint_total = solver.Constraint(0, 100)
    constraint_total.SetCoefficient(x, 1)
    constraint_total.SetCoefficient(y, 1)
    constraint_total.SetCoefficient(z, 1)

    # Constraint: |x - y| >= 20
    # This is equivalent to x - y >= 20 or y - x >= 20
    constraint_diff_xy1 = solver.Constraint(20, solver.Infinity)
    constraint_diff_xy1.SetCoefficient(x, 1)
    constraint_diff_xy1.SetCoefficient(y, -1)

    constraint_diff_xy2 = solver.Constraint(-20, solver.Infinity)
    constraint_diff_xy2.SetCoefficient(x, -1)
    constraint_diff_xy2.SetCoefficient(y, 1)

    # Constraint: |z - x| <= 30
    # This is equivalent to -30 <= z - x <= 30
    constraint_diff_zx1 = solver.Constraint(-30, 30)
    constraint_diff_zx1.SetCoefficient(z, 1)
    constraint_diff_zx1.SetCoefficient(x, -1)

    # Solve the problem
    result_status = solver.Solve()

    if result_status == solver.OPTIMAL:
        total_fatigue = 10 * x.solution_value() + 15 * y.solution_value() + 20 * z.solution_value()
        print(int(round(total_fatigue)))
    else:
        print("No Best Solution")

if __name__ == "__main__":
    main()

```

## SPEC stdout / error (tail)

ototypes are:
    operations_research::MPSolver::MakeRowConstraint(double,double)
    operations_research::MPSolver::MakeRowConstraint()
    operations_research::MPSolver::MakeRowConstraint(double,double,std::string const &)
    operations_research::MPSolver::MakeRowConstraint(std::string const &)


