# goss mamo mamo_easy-640 seed 1 — CHEAP_RIGHT_SPEC_WRONG
gold 2100 | CHEAP answer 2100.0 | SPEC answer 2220.0 (status ok) | THINK right: True

## Problem
An environmental management agency is planning to allocate resources across four projects: $X1$, $X2$, $X3$ and $X4$. These projects could represent different environmental initiatives such as reforestation, pollution control, wildlife conservation, and sustainable infrastructure development. Each project requires a certain amount of funding with costs being 2, 3, 4 and 5 units for $X1$, $X2$, $X3$ and $X4$ respectively.\n\nThe allocation must adhere to the following conditions due to budgetary constraints and specific project requirements:\n- The difference between twice the allocation for project X2 and the allocations for projects X1 and X3 added to the allocation for project X4 must be at least 1000 units.\n- The combined allocation for projects X1 and X3 cannot exceed half of that allocated to project X2 plus 70% of that allocated to project X4 by more than 500 units.\n- The sum of 80% of the allocation for project X1, all of that for project X3 but subtracting from it about 90% of that allocated to project X2 should not exceed 1500 units.\n- The total resource distribution across all four projects should be no less than 200 units.\n- Additionally, the difference between about three-fifths of the resources given to Project x2 from those given to Projects x1 and x3 cannot exceed 300 units.\n\nAll allocations are made in whole numbers due to accounting procedures. Moreover, each individual initiative has its specific bounds on resource allocation: \nThe resources assigned to initiatives $X1$, $X2$, $X3$ &amp; &amp; shall not be less than \$100,\$50,\$20 &amp; \$40 respectively while their maximum limits have been set at \$800,\$600,\$400 &amp; \$200 respectively.\n\nGiven these conditions and the objective function, what is the minimum total cost for the agency, given the optimal allocation of resources to the four projects within their specified bounds? Please provide your answer rounded to the nearest whole number.

## CHEAP code
```python
from ortools.linear_solver import pywraplp

def main():
    solver = pywraplp.Solver.CreateSolver('SCIP')
    if not solver:
        print('No Best Solution')
        return

    # Decision variables (whole numbers)
    x1 = solver.IntVar(100, 800, 'x1')
    x2 = solver.IntVar(50, 600, 'x2')
    x3 = solver.IntVar(20, 400, 'x3')
    x4 = solver.IntVar(40, 200, 'x4')

    # Constraints
    solver.Add(2 * x2 - x1 - x3 + x4 >= 1000)                 # 1
    solver.Add(x1 + x3 <= 0.5 * x2 + 0.7 * x4 + 500)          # 2
    solver.Add(0.8 * x1 + x3 - 0.9 * x2 <= 1500)              # 3
    solver.Add(x1 + x2 + x3 + x4 >= 200)                      # 4
    solver.Add(0.6 * x2 - (x1 + x3) <= 300)                   # 5

    # Objective: minimize total cost
    objective = solver.Minimize(2 * x1 + 3 * x2 + 4 * x3 + 5 * x4)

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

- **Variables & domains**  
  \(X_1,X_2,X_3,X_4 \in \mathbb{Z}\)  
  \(100 \le X_1 \le 800\)  
  \(50 \le X_2 \le 600\)  
  \(20 \le X_3 \le 400\)  
  \(40 \le X_4 \le 200\)

- **Objective (minimize)**  
  \(\min \; 2X_1 + 3X_2 + 4X_3 + 5X_4\)

- **Constraints**  
  1. \(2X_2 - X_1 - X_3 - X_4 \;\ge\; 1000\)  
  2. \(X_1 + X_3 \;\le\; 0.5X_2 + 0.7X_4 + 500\)  
  3. \(0.8X_1 + X_3 - 0.9X_2 \;\le\; 1500\)  
  4. \(X_1 + X_2 + X_3 + X_4 \;\ge\; 200\)  
  5. \(-300 \;\le\; 0.6X_2 - X_1 - X_3 \;\le\; 300\)

- **Reported value**  
  Optimal objective value (rounded to nearest integer) or `No Best Solution` if infeasible/unbounded.



## SPEC code
```python
from ortools.linear_solver import pywraplp

def main():
    solver = pywraplp.Solver.CreateSolver('SCIP')
    if not solver:
        print('No Best Solution')
        return

    # Variables
    X1 = solver.IntVar(100, 800, 'X1')
    X2 = solver.IntVar(50, 600, 'X2')
    X3 = solver.IntVar(20, 400, 'X3')
    X4 = solver.IntVar(40, 200, 'X4')

    # Objective: minimize cost
    cost = solver.Sum([2*X1, 3*X2, 4*X3, 5*X4])
    solver.Minimize(cost)

    # Constraint 1: 2X2 - X1 - X3 - X4 >= 1000
    solver.Add(2*X2 - X1 - X3 - X4 >= 1000)

    # Constraint 2: X1 + X3 <= 0.5X2 + 0.7X4 + 500
    solver.Add(X1 + X3 <= 0.5*X2 + 0.7*X4 + 500)

    # Constraint 3: 0.8X1 + X3 - 0.9X2 <= 1500
    solver.Add(0.8*X1 + X3 - 0.9*X2 <= 1500)

    # Constraint 4: X1 + X2 + X3 + X4 >= 200
    solver.Add(X1 + X2 + X3 + X4 >= 200)

    # Constraint 5: -300 <= 0.6X2 - X1 - X3 <= 300
    solver.Add(0.6*X2 - X1 - X3 >= -300)
    solver.Add(0.6*X2 - X1 - X3 <= 300)

    status = solver.Solve()

    if status == pywraplp.Solver.OPTIMAL:
        print(int(round(solver.Objective().Value())))
    else:
        print('No Best Solution')

if __name__ == '__main__':
    main()

```

## SPEC stdout / error (tail)
2220


