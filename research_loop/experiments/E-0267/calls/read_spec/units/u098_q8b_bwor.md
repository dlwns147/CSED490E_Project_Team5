# q8b bwor bwor-BWOR-029 seed 1 — CHEAP_SILENT_WRONG_SPEC_WRONG
gold 4240.0 | CHEAP answer NBS | SPEC answer 1000.0 (status ok) | THINK right: False

## Problem
A hospital operates 24 hours a day. The number of nurses required during each 4-hour shift is:$2\!:\!00\!\sim\!6\!:\!00\!\longrightarrow\!10$ nurses, $6\!:\!00\!\sim$ 10:00\!\longrightarrow\!15$ nurses, $10:00\!\sim\!14:00\!\longrightarrow\!25$ nurses, $14:00\!\sim\!18\!:\!00\!\longrightarrow\!20$ nurses, $18\,;00\!\sim\!22\!:\!00\!\longrightarrow\!18$ nurses, $22\!:\!00\!\sim\!2\!:\!00\!-\!\!\!-\!12$ nurses. Nurses work in 6 shifts, each starting at: $2:00\,,6:00\,,10:00\,,14:00\,,18:00\,,22:00$ and each nurse works 8 consecutive hours. 

Now there’s a new scenario: The hospital can hire both full-time and temporary (contract) nurses. Both types work the same 8-hour shifts. Wages: Full-time nurse = ¥10/hour. Contract nurse = ¥15/hour. Task:Should the hospital hire contract nurses? If so, how many should be hired in each shift to minimize total labor cost, while still satisfying the required nurse coverage?

## CHEAP code
```python
from ortools.linear_solver import pywraplp

def main():
    # Define time periods and required nurses
    periods = [
        (2, 6, 10),
        (6, 10, 15),
        (10, 14, 25),
        (14, 18, 20),
        (18, 22, 18),
        (22, 2, 12)
    ]

    # Define shifts (each shift is 8 hours starting at 2, 6, 10, 14, 18, 22)
    shifts = [(2, 6), (6, 10), (10, 14), (14, 18), (18, 22), (22, 2)]

    # Create a solver
    solver = pywraplp.Solver.CreateSolver('SCIP')

    # Decision variables: number of full-time nurses in each shift
    full_time = [solver.IntVar(0, solver.infinity(), f'full_time_{i}') for i in range(6)]
    # Decision variables: number of contract nurses in each shift
    contract = [solver.IntVar(0, solver.infinity(), f'contract_{i}') for i in range(6)]

    # Objective: minimize total cost
    cost = 0
    for i in range(6):
        # Full-time cost: 10 * 8 = 80 per nurse
        cost += full_time[i] * 80
        # Contract cost: 15 * 8 = 120 per nurse
        cost += contract[i] * 120
    solver.Minimize(cost)

    # Constraints: coverage for each 4-hour period
    for period in periods:
        start, end, required = period
        # Find which shifts cover this period
        # A shift covers the period if the shift starts before the period ends and ends after the period starts
        # Since shifts are 8 hours, the shift must overlap with the period
        # We'll check all shifts to see if they cover part of the period
        coverage = 0
        for shift in shifts:
            shift_start, shift_end = shift
            # Check if shift overlaps with the period
            if shift_end > start and shift_start < end:
                coverage += full_time[shifts.index(shift)] + contract[shifts.index(shift)]
        # Constraint: coverage must be >= required
        solver.Add(coverage >= required)

    # Solve the problem
    status = solver.Solve()

    # Check if a solution was found
    if status != pywraplp.Solver.OPTIMAL:
        print("No Best Solution")
        return

    # Print the optimal objective value
    print(solver.Objective().Value())

if __name__ == '__main__':
    main()

```

## SPEC: the formulation it wrote


## SPEC code
```python
from ortools.linear_solver import pywraplp

def main():
    # Define shifts and required nurses per 4-hour period
    required_nurses = [10, 15, 25, 20, 18, 12]
    shifts = 6

    # Create the solver
    solver = pywraplp.Solver.CreateSolver('SCIP')

    # Define variables
    x = [solver.IntVar(0, solver.infinity(), f'x_{i}') for i in range(shifts)]
    y = [solver.IntVar(0, solver.infinity(), f'y_{i}') for i in range(shifts)]

    # Objective: minimize total labor cost
    objective = solver.Objective()
    for i in range(shifts):
        objective.SetCoefficient(x[i], 10)
        objective.SetCoefficient(y[i], 15)
    objective.SetMinimization()

    # Add constraints for required nurse coverage
    for i in range(shifts):
        constraint = solver.Constraint(required_nurses[i], solver.infinity())
        constraint.SetCoefficient(x[i], 1)
        constraint.SetCoefficient(y[i], 1)

    # Solve the problem
    status = solver.Solve()

    if status != pywraplp.Solver.OPTIMAL:
        print("No Best Solution")
    else:
        # Calculate total cost
        total_cost = 10 * sum(x[i].solution_value() for i in range(shifts)) + 15 * sum(y[i].solution_value() for i in range(shifts))
        print(int(total_cost))

if __name__ == '__main__':
    main()

```

## SPEC stdout / error (tail)
1000


