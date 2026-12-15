# goss mamo mamo_easy-471 seed 1 — CHEAP_SILENT_WRONG_SPEC_WRONG
gold 120 | CHEAP answer 140.0 | SPEC answer 140.0 (status ok) | THINK right: False

## Problem
A sports coach is planning the allocation of weekly training hours for two groups within the team: group $X$ focuses on strength conditioning, and group $Y$ on skill development. The objective is to optimize the team's performance by minimizing the total fatigue score, which is affected by the training intensity and duration for each group. The fatigue scores associated with each hour of training are 10 for group $X$, and 20 for group $Y$.\n\nThe team has the following constraints for their weekly training schedule:\n- The combined hours of three times strength conditioning (group $X$) and twice the skill development (group $Y$) cannot exceed 60 hours, considering the available facilities and trainers.\n- To achieve a balanced training program, at least 12 hours in total must be allocated to both groups.\n- Additionally, there should not be more than an eight-hour difference between skill development (group Y) and strength conditioning (group X).\n\nGiven these conditions and aiming for whole numbers of training hours due to scheduling practicalities, what would be the minimum total fatigue score given optimal allocation of weekly training hours among these two groups?

## CHEAP code
```python
from ortools.linear_solver import pywraplp

def main():
    # Create the solver
    solver = pywraplp.Solver.CreateSolver('SCIP')
    if not solver:
        print('No Best Solution')
        return

    # Decision variables: integer hours for each group
    x = solver.IntVar(0, solver.infinity(), 'x')  # Strength conditioning
    y = solver.IntVar(0, solver.infinity(), 'y')  # Skill development

    # Constraints
    solver.Add(3 * x + 2 * y <= 60)
    solver.Add(x + y >= 12)
    solver.Add(y - x <= 8)
    solver.Add(x - y <= 8)

    # Objective: minimize fatigue
    objective = solver.Minimize(10 * x + 20 * y)

    # Solve
    status = solver.Solve()

    if status == pywraplp.Solver.OPTIMAL:
        print(int(solver.Objective().Value()))
    else:
        print('No Best Solution')

if __name__ == '__main__':
    main()

```

## SPEC: the formulation it wrote
**Formulation**

- **Variables and domains**  
  \(x\) – integer, hours of strength conditioning (group X), \(x \ge 0\)  
  \(y\) – integer, hours of skill development (group Y), \(y \ge 0\)

- **Objective and direction**  
  Minimize total fatigue: \(10x + 20y\)

- **Constraints**  
  1. Facility capacity: \(3x + 2y \le 60\)  
  2. Minimum total training: \(x + y \ge 12\)  
  3. Difference limit: \(|y - x| \le 8\)  (equivalent to \(y - x \le 8\) and \(x - y \le 8\))

- **Reported value**  
  The optimal objective value (minimum total fatigue score).

---



## SPEC code
```python
from ortools.linear_solver import pywraplp

def main():
    solver = pywraplp.Solver.CreateSolver('SCIP')
    if not solver:
        print('No Best Solution')
        return

    # Variables
    x = solver.IntVar(0, solver.infinity(), 'x')
    y = solver.IntVar(0, solver.infinity(), 'y')

    # Constraints
    solver.Add(3 * x + 2 * y <= 60)
    solver.Add(x + y >= 12)
    solver.Add(y - x <= 8)
    solver.Add(x - y <= 8)

    # Objective: minimize 10x + 20y
    solver.Minimize(10 * x + 20 * y)

    status = solver.Solve()

    if status == pywraplp.Solver.OPTIMAL:
        print(int(solver.Objective().Value()))
    else:
        print('No Best Solution')

if __name__ == '__main__':
    main()

```

## SPEC stdout / error (tail)
140


