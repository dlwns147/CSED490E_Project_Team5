# q8b mamo mamo_easy-72 seed 1 — CHEAP_RIGHT_SPEC_WRONG
gold 500 | CHEAP answer 500.0 | SPEC answer None (status re) | THINK right: True

## Problem
A farmer is planning the allocation of his limited land resources to two crops: Wheat and Corn. Each unit of land (assumed to be an integer value) allocated to Wheat and Corn yield profits of \$5 and \$3 respectively. However, due to the availability of specific farming equipment and manpower constraints, he can allocate a maximum combined total of 1000 units for both crops such that twice the amount for Wheat plus four times the amount for Corn does not exceed this limit. Furthermore, because Wheat tends to bring in higher market prices, he wants to ensure that the land allocated to Wheat exceeds that allocated to Corn by at least 100 units. Given these conditions, what is the minimum profit (in dollars) that the farmer can expect from his crop cultivation plan? Please provide your answer rounded down to the nearest dollar.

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
    wheat = solver.IntVar(0, 1000, 'wheat')
    corn = solver.IntVar(0, 1000, 'corn')

    # Objective: minimize profit = 5*wheat + 3*corn
    objective = solver.Objective()
    objective.SetCoefficient(wheat, 5)
    objective.SetCoefficient(corn, 3)
    objective.SetMinimization()

    # Constraints
    # 1. Total land <= 1000
    constraint1 = solver.Constraint(0, 1000, 'total_land')
    constraint1.SetCoefficient(wheat, 1)
    constraint1.SetCoefficient(corn, 1)

    # 2. 2*wheat + 4*corn <= 1000
    constraint2 = solver.Constraint(0, 1000, 'equipment_manpower')
    constraint2.SetCoefficient(wheat, 2)
    constraint2.SetCoefficient(corn, 4)

    # 3. wheat - corn >= 100
    constraint3 = solver.Constraint(100, solver.infinity(), 'wheat_more_than_corn')
    constraint3.SetCoefficient(wheat, 1)
    constraint3.SetCoefficient(corn, -1)

    # Solve the problem
    result_status = solver.Solve()

    if result_status != pywraplp.Solver.OPTIMAL:
        print("No Best Solution")
        return

    # Output the minimum profit
    min_profit = 5 * wheat.solution_value() + 3 * corn.solution_value()
    print(int(min_profit))

if __name__ == '__main__':
    main()

```

## SPEC: the formulation it wrote


## SPEC code
```python
from ortools.linear_solver import pywraplp

def main():
    # Create the linear solver with SCIP
    solver = pywraplp.Solver.CreateSolver('SCIP')

    # Define variables
    W = solver.IntVar(0, 1000, 'W')
    C = solver.IntVar(0, 1000, 'C')

    # Objective: maximize profit
    profit = 5 * W + 3 * C
    solver.Maximize(profit)

    # Constraints
    solver.Add(W + C <= 1000)
    solver.Add(2 * W + 4 * C <= 1000)
    solver.Add(W - C >= 100)

    # Solve the problem
    status = solver.Solve()

    # Check for solution
    if status != pywraplp.Solver.OPTIMAL:
        print("No Best Solution")
        return

    # Get and print the optimal objective value
    print(int(profit.Value()))

if __name__ == '__main__':
    main()

```

## SPEC stdout / error (tail)

Traceback (most recent call last):
  File "/tmp/sbx_ra33qm_t/main.py", line 32, in <module>
    main()
  File "/tmp/sbx_ra33qm_t/main.py", line 29, in main
    print(int(profit.Value()))
              ^^^^^^^^^^^^
AttributeError: 'SumArray' object has no attribute 'Value'

