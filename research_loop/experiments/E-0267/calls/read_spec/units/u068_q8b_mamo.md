# q8b mamo mamo_easy-378 seed 1 — CHEAP_RIGHT_SPEC_WRONG
gold 2700 | CHEAP answer 2700.0 | SPEC answer None (status re) | THINK right: True

## Problem
In a human resources scenario, a company needs to allocate staff across four different projects: $x1$, $x2$, $x3$, and $x4$. These could represent various strategic initiatives or functional areas within the organization. The total number of employees that can be allocated to projects $x1$ and $x2$ cannot exceed 40 due to space constraints in the office buildings where these projects are based. Similarly, the total number of employees that can be allocated to projects $x3$ and $x4$ is capped at 60 because of similar reasons.\n\nAdditionally, to ensure that there is sufficient manpower for each type of project, the company has stipulated that the sum of employees on project $x1$ and project $x3$ must be at least 20. Similarly, the combined number of employees on project $x2$ and project $x4$ must be at least 30.\n\nThe cost associated with each employee varies depending on their role in each project, quantified as \$50 for an employee on project $x1$, \$80 for an employee on project $x2$, \$30 for an employee on project x3$, and \$70 for an employee on project x4$. The company aims to minimize this cost while adhering to all the above-mentioned constraints. Moreover, since we cannot have fractional allocation of employees (as they represent whole individuals), values for x1, x2, x3, and x4 should all be integers.\n\nWithin these conditions and considering specific bounds for each variable ($0 \leq x1 \leq 25,\;0 \leq x2 \leq 25,\;0 \leq x3 \leq 35,\;0 \leq x4 \leq 35)$:\nWhat is the minimum total cost for the company in dollars, rounded to the nearest whole dollar?

## CHEAP code
```python
from ortools.linear_solver import pywraplp

def main():
    # Create the linear solver with SCIP
    solver = pywraplp.Solver.CreateSolver('SCIP')

    if not solver:
        print("SCIP solver not available.")
        return

    # Define variables
    x1 = solver.IntVar(0, 25, 'x1')
    x2 = solver.IntVar(0, 25, 'x2')
    x3 = solver.IntVar(0, 35, 'x3')
    x4 = solver.IntVar(0, 35, 'x4')

    # Define the cost coefficients
    cost_x1 = 50
    cost_x2 = 80
    cost_x3 = 30
    cost_x4 = 70

    # Objective: minimize total cost
    objective = solver.Objective()
    objective.SetMinimization()
    objective.SetCoefficient(x1, cost_x1)
    objective.SetCoefficient(x2, cost_x2)
    objective.SetCoefficient(x3, cost_x3)
    objective.SetCoefficient(x4, cost_x4)

    # Constraints
    # x1 + x2 <= 40
    constraint1 = solver.Constraint(0, 40, 'c1')
    constraint1.SetCoefficient(x1, 1)
    constraint1.SetCoefficient(x2, 1)

    # x3 + x4 <= 60
    constraint2 = solver.Constraint(0, 60, 'c2')
    constraint2.SetCoefficient(x3, 1)
    constraint2.SetCoefficient(x4, 1)

    # x1 + x3 >= 20
    constraint3 = solver.Constraint(20, solver.infinity(), 'c3')
    constraint3.SetCoefficient(x1, 1)
    constraint3.SetCoefficient(x3, 1)

    # x2 + x4 >= 30
    constraint4 = solver.Constraint(30, solver.infinity(), 'c4')
    constraint4.SetCoefficient(x2, 1)
    constraint4.SetCoefficient(x4, 1)

    # Solve the problem
    status = solver.Solve()

    if status == pywraplp.Solver.OPTIMAL:
        total_cost = objective.Value()
        print(int(round(total_cost)))
    else:
        print("No Best Solution")

if __name__ == '__main__':
    main()

```

## SPEC: the formulation it wrote


## SPEC code
```python
from ortools.linear_solver import pywraplp

def main():
    # Create the solver
    solver = pywraplp.Solver.CreateSolver('SCIP')

    # Define variables
    x1 = solver.IntVar(0, 25, 'x1')
    x2 = solver.IntVar(0, 25, 'x2')
    x3 = solver.IntVar(0, 35, 'x3')
    x4 = solver.IntVar(0, 35, 'x4')

    # Objective: minimize cost
    cost = 50 * x1 + 80 * x2 + 30 * x3 + 70 * x4
    solver.Minimize(cost)

    # Constraints
    solver.Add(x1 + x2 <= 40)
    solver.Add(x3 + x4 <= 60)
    solver.Add(x1 + x3 >= 20)
    solver.Add(x2 + x4 >= 30)

    # Solve the problem
    status = solver.Solve()

    # Check the solution
    if status == pywraplp.Solver.OPTIMAL:
        print(f'Minimum total cost = ${int(cost.Value())}')
    else:
        print('No Best Solution')

if __name__ == '__main__':
    main()

```

## SPEC stdout / error (tail)

t call last):
  File "/tmp/sbx_iydzp1ze/main.py", line 33, in <module>
    main()
  File "/tmp/sbx_iydzp1ze/main.py", line 28, in main
    print(f'Minimum total cost = ${int(cost.Value())}')
                                       ^^^^^^^^^^
AttributeError: 'SumArray' object has no attribute 'Value'

