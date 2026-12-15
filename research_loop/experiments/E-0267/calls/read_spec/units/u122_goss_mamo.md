# goss mamo mamo_easy-596 seed 1 — CHEAP_RIGHT_SPEC_WRONG
gold 84000 | CHEAP answer 84000.0 | SPEC answer None (status re) | THINK right: True

## Problem
A transportation company needs to allocate its fleet of four types of vehicles: $x1$, $x2$, $x3$, and $x4$ for two major operations. The total number of vehicles available for each type are 700, 500, 600, and 800 respectively. Each type of vehicle has a different operating cost per day which is \$50, \$60, \$70, and \$80 respectively.\n\nFor the first operation, the company can only allocate a combined total of up to 1000 vehicles from types $x1$ and $x2$. For the second operation, they can allocate a combined total of up to 1200 vehicles from types $x3$ and $x4$. However, it is necessary that at least 800 vehicles come from types $x1$ or $x3$ to ensure enough heavy-duty capacity. Similarly, at least 600 vehicles must be either type $x2$ or type $x4$ for certain transportation requirements.\n\nThe company wants to minimize the total operating cost while meeting all these constraints considering that due to scheduling practicalities the number of allocated vehicles must be whole numbers. What would be this minimum daily operating cost in dollars rounded off to nearest dollar?

## CHEAP code
```python
from ortools.linear_solver import pywraplp

def main():
    solver = pywraplp.Solver.CreateSolver('SCIP')
    if not solver:
        print('No Best Solution')
        return

    # Decision variables (integer)
    x1 = solver.IntVar(0, 700, 'x1')
    x2 = solver.IntVar(0, 500, 'x2')
    x3 = solver.IntVar(0, 600, 'x3')
    x4 = solver.IntVar(0, 800, 'x4')

    # Constraints
    solver.Add(x1 + x2 <= 1000)
    solver.Add(x3 + x4 <= 1200)
    solver.Add(x1 + x3 >= 800)
    solver.Add(x2 + x4 >= 600)

    # Objective: minimize total operating cost
    objective = solver.Objective()
    objective.SetCoefficient(x1, 50)
    objective.SetCoefficient(x2, 60)
    objective.SetCoefficient(x3, 70)
    objective.SetCoefficient(x4, 80)
    objective.SetMinimization()

    status = solver.Solve()

    if status == pywraplp.Solver.OPTIMAL:
        print(round(objective.Value()))
    else:
        print('No Best Solution')

if __name__ == "__main__":
    main()

```

## SPEC: the formulation it wrote
**Formulation**

- **Variables and domains**  
  \(x_1,x_2,x_3,x_4 \in \mathbb{Z}_{\ge 0}\)  
  \(0 \le x_1 \le 700,\; 0 \le x_2 \le 500,\; 0 \le x_3 \le 600,\; 0 \le x_4 \le 800\)

- **Objective (minimize)**  
  Minimize \(50x_1 + 60x_2 + 70x_3 + 80x_4\)

- **Constraints**  
  1. \(x_1 + x_2 \le 1000\) (vehicles for operation 1)  
  2. \(x_3 + x_4 \le 1200\) (vehicles for operation 2)  
  3. \(x_1 + x_3 \ge 800\) (heavy‑duty capacity)  
  4. \(x_2 + x_4 \ge 600\) (other capacity)

- **Reported value**  
  Optimal total operating cost (rounded to nearest dollar)

---



## SPEC code
```python
from ortools.linear_solver import pywraplp

def main():
    solver = pywraplp.Solver.CreateSolver('SCIP')
    if not solver:
        print('No Best Solution')
        return

    # Decision variables
    x1 = solver.IntVar(0, 700, 'x1')
    x2 = solver.IntVar(0, 500, 'x2')
    x3 = solver.IntVar(0, 600, 'x3')
    x4 = solver.IntVar(0, 800, 'x4')

    # Constraints
    solver.Add(x1 + x2 <= 1000)
    solver.Add(x3 + x4 <= 1200)
    solver.Add(x1 + x3 >= 800)
    solver.Add(x2 + x4 >= 600)

    # Objective: minimize cost
    cost = 50 * x1 + 60 * x2 + 70 * x3 + 80 * x4
    solver.Minimize(cost)

    status = solver.Solve()

    if status == pywraplp.Solver.OPTIMAL:
        print(int(round(cost.Value())))
    else:
        print('No Best Solution')

if __name__ == '__main__':
    main()

```

## SPEC stdout / error (tail)

Traceback (most recent call last):
  File "/tmp/sbx_j3icg019/main.py", line 33, in <module>
    main()
  File "/tmp/sbx_j3icg019/main.py", line 28, in main
    print(int(round(cost.Value())))
                    ^^^^^^^^^^
AttributeError: 'SumArray' object has no attribute 'Value'

