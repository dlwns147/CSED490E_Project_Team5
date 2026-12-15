# q8b mamo mamo_easy-578 seed 1 — CHEAP_RIGHT_SPEC_WRONG
gold 7000 | CHEAP answer 7000.0 | SPEC answer None (status re) | THINK right: True

## Problem
A real estate developer is planning to invest in three different types of properties: residential (x), commercial (y), and industrial (z). The investments need to be made in whole units due to the indivisible nature of properties. The total investment across all three property types cannot exceed 50 units because of budget constraints.\n\nThe developer needs to ensure that the combined investment, calculated as twice the investment in residential plus thrice the investment in commercial plus the investment in industrial, is at least 30 units, reflecting a balanced portfolio strategy. The difference between investments in residential and commercial should not be more than 10 units, indicating a cautious approach towards market risks. Moreover, the investment in commercial properties must always be at least 5 units more than that in industrial properties due to higher expected returns.\n\nEach unit of investment incurs costs which are $500 for residential properties, $700 for commercial properties and $900 for industrial properties. Considering these conditions, while respecting the individual upper limits on each type of property:\nWhat is the minimum total cost incurred by the developer given an optimal allocation among residential, commercial and industrial properties? Please provide your answer rounded to nearest dollar.

## CHEAP code
```python
from ortools.linear_solver import pywraplp

def main():
    # Create the solver
    solver = pywraplp.Solver.CreateSolver('SCIP')

    if not solver:
        print("SCIP solver not available.")
        return

    # Define variables
    x = solver.IntVar(0, 50, 'residential')
    y = solver.IntVar(0, 50, 'commercial')
    z = solver.IntVar(0, 50, 'industrial')

    # Objective: minimize total cost
    # Cost: 500x + 700y + 900z
    objective = solver.Objective()
    objective.SetCoefficient(x, 500)
    objective.SetCoefficient(y, 700)
    objective.SetCoefficient(z, 900)
    objective.SetMinimization()

    # Constraints
    # 1. Total investment cannot exceed 50 units
    constraint1 = solver.Constraint(0, 50, 'total_investment')
    constraint1.SetCoefficient(x, 1)
    constraint1.SetCoefficient(y, 1)
    constraint1.SetCoefficient(z, 1)

    # 2. 2x + 3y + z >= 30
    constraint2 = solver.Constraint(30, solver.infinity(), 'balanced_portfolio')
    constraint2.SetCoefficient(x, 2)
    constraint2.SetCoefficient(y, 3)
    constraint2.SetCoefficient(z, 1)

    # 3. |x - y| <= 10
    # This is equivalent to: x - y <= 10 and y - x <= 10
    constraint3 = solver.Constraint(-solver.infinity(), 10, 'x_less_than_y_plus_10')
    constraint3.SetCoefficient(x, 1)
    constraint3.SetCoefficient(y, -1)

    constraint4 = solver.Constraint(-solver.infinity(), 10, 'y_less_than_x_plus_10')
    constraint4.SetCoefficient(y, 1)
    constraint4.SetCoefficient(x, -1)

    # 4. y >= z + 5
    constraint5 = solver.Constraint(-solver.infinity(), solver.infinity(), 'y_at_least_z_plus_5')
    constraint5.SetCoefficient(y, 1)
    constraint5.SetCoefficient(z, -1)
    constraint5.SetBounds(5, solver.infinity())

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
    solver = pywraplp.Solver.CreateSolver('SCIP')

    # Define variables
    x = solver.IntVar(0, 50, 'x')
    y = solver.IntVar(0, 50, 'y')
    z = solver.IntVar(0, 50, 'z')

    # Objective: minimize total cost
    cost = 500 * x + 700 * y + 900 * z
    solver.Minimize(cost)

    # Constraints
    # 1. Total investment cannot exceed 50 units
    solver.Add(x + y + z <= 50)

    # 2. Balanced portfolio requirement: 2x + 3y + z ≥ 30
    solver.Add(2 * x + 3 * y + z >= 30)

    # 3. Difference between x and y must not exceed 10
    solver.Add(x - y <= 10)
    solver.Add(y - x <= 10)

    # 4. Commercial investment must be at least 5 more than industrial
    solver.Add(y >= z + 5)

    # Solve
    status = solver.Solve()

    if status != pywraplp.Solver.OPTIMAL:
        print("No Best Solution")
        return

    # Print the optimal total cost
    print(int(cost.Value()))

if __name__ == '__main__':
    main()

```

## SPEC stdout / error (tail)

Traceback (most recent call last):
  File "/tmp/sbx__jy4es0r/main.py", line 40, in <module>
    main()
  File "/tmp/sbx__jy4es0r/main.py", line 37, in main
    print(int(cost.Value()))
              ^^^^^^^^^^
AttributeError: 'SumArray' object has no attribute 'Value'

