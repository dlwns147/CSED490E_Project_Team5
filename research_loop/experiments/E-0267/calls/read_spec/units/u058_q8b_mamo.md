# q8b mamo mamo_easy-181 seed 1 — CHEAP_RIGHT_SPEC_WRONG
gold 10720 | CHEAP answer 10720.0 | SPEC answer None (status ok) | THINK right: True

## Problem
An energy company is planning to produce electricity from three different sources: coal, gas, and nuclear. The total production of electricity from these sources must be at least 500 MW to meet the demand. There are also additional constraints due to environmental regulations and safety requirements:\n\n- A measure calculated as half the production from coal minus a fifth of the production from gas plus the entire production from nuclear must not exceed 200.\n- Another measure computed as the production from coal minus the production from gas plus forty percent of the nuclear power generation must be at least 150.\n\nThe cost per unit of electricity produced by each source is $\$20$ for coal, $\$30$ for gas, and $\$40$ for nuclear power. The company aims to minimize its total cost while adhering to these constraints and ensuring that all productions are in whole numbers due to technical limitations in measurements.\n\nWhat is the minimum total cost for this company's electricity generation plan, rounded to the nearest dollar?

## CHEAP code
```python
from ortools.linear_solver import pywraplp

def main():
    # Create the linear solver with SCIP
    solver = pywraplp.Solver.CreateSolver('SCIP')

    if not solver:
        print("SCIP solver not available.")
        return

    # Define variables for the production from each source
    coal = solver.IntVar(0, solver.infinity(), 'coal')
    gas = solver.IntVar(0, solver.infinity(), 'gas')
    nuclear = solver.IntVar(0, solver.infinity(), 'nuclear')

    # Objective: minimize the total cost
    cost = 20 * coal + 30 * gas + 40 * nuclear
    solver.Minimize(cost)

    # Constraint 1: Total production must be at least 500 MW
    solver.Add(coal + gas + nuclear >= 500)

    # Constraint 2: (0.5 * coal) - (0.2 * gas) + nuclear <= 200
    solver.Add(0.5 * coal - 0.2 * gas + nuclear <= 200)

    # Constraint 3: coal - gas + 0.4 * nuclear >= 150
    solver.Add(coal - gas + 0.4 * nuclear >= 150)

    # Solve the problem
    status = solver.Solve()

    # Check if a solution was found
    if status == pywraplp.Solver.OPTIMAL:
        total_cost = cost.solution_value()
        print(round(total_cost))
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

    # Variables
    C = solver.IntVar(0, solver.infinity(), 'C')
    G = solver.IntVar(0, solver.infinity(), 'G')
    N = solver.IntVar(0, solver.infinity(), 'N')

    # Objective: Minimize cost
    cost = 20 * C + 30 * G + 40 * N
    solver.Minimize(cost)

    # Constraints
    # Total production must be at least 500 MW
    solver.Add(C + G + N >= 500)

    # Environmental regulation constraint
    solver.Add(0.5 * C - 0.2 * G + N <= 200)

    # Safety requirement constraint
    solver.Add(C - G + 0.4 * N >= 150)

    # Solve
    status = solver.Solve()

    if status == pywraplp.Solver.OPTIMAL:
        print(f"Minimum total cost: ${int(solver.Objective().Value())}")
    else:
        print("No Best Solution")

if __name__ == '__main__':
    main()

```

## SPEC stdout / error (tail)
Minimum total cost: $10720


