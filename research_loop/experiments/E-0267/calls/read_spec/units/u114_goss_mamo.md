# goss mamo mamo_easy-181 seed 1 — CHEAP_RIGHT_SPEC_WRONG
gold 10720 | CHEAP answer 10720.0 | SPEC answer None (status re) | THINK right: False

## Problem
An energy company is planning to produce electricity from three different sources: coal, gas, and nuclear. The total production of electricity from these sources must be at least 500 MW to meet the demand. There are also additional constraints due to environmental regulations and safety requirements:\n\n- A measure calculated as half the production from coal minus a fifth of the production from gas plus the entire production from nuclear must not exceed 200.\n- Another measure computed as the production from coal minus the production from gas plus forty percent of the nuclear power generation must be at least 150.\n\nThe cost per unit of electricity produced by each source is $\$20$ for coal, $\$30$ for gas, and $\$40$ for nuclear power. The company aims to minimize its total cost while adhering to these constraints and ensuring that all productions are in whole numbers due to technical limitations in measurements.\n\nWhat is the minimum total cost for this company's electricity generation plan, rounded to the nearest dollar?

## CHEAP code
```python
from ortools.linear_solver import pywraplp

def main():
    solver = pywraplp.Solver.CreateSolver('SCIP')
    if not solver:
        print('No Best Solution')
        return

    # Decision variables: production in MW (integer)
    x = solver.IntVar(0, solver.infinity(), 'coal')
    y = solver.IntVar(0, solver.infinity(), 'gas')
    z = solver.IntVar(0, solver.infinity(), 'nuclear')

    # Constraints
    solver.Add(x + y + z >= 500)                     # total production
    solver.Add(0.5 * x - 0.2 * y + z <= 200)         # environmental safety
    solver.Add(x - y + 0.4 * z >= 150)               # safety requirement

    # Objective: minimize cost
    cost = 20 * x + 30 * y + 40 * z
    solver.Minimize(cost)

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

- **Variables and domains**:  
  \(x_{\text{coal}}\) – integer MW from coal, \(x_{\text{gas}}\) – integer MW from gas, \(x_{\text{nuclear}}\) – integer MW from nuclear; all \(\ge 0\).  
- **Objective and direction**:  
  Minimize total cost \(20x_{\text{coal}} + 30x_{\text{gas}} + 40x_{\text{nuclear}}\).  
- **Constraints**:  
  1. Total production: \(x_{\text{coal}} + x_{\text{gas}} + x_{\text{nuclear}} \ge 500\).  
  2. Environmental: \(\frac{1}{2}x_{\text{coal}} - \frac{1}{5}x_{\text{gas}} + x_{\text{nuclear}} \le 200\).  
  3. Safety: \(x_{\text{coal}} - x_{\text{gas}} + 0.4x_{\text{nuclear}} \ge 150\).  
- **Reported value**: Optimal objective value (total cost) rounded to the nearest dollar.



## SPEC code
```python
from ortools.linear_solver import pywraplp

def main():
    solver = pywraplp.Solver.CreateSolver('SCIP')
    if not solver:
        print('No Best Solution')
        return

    # Variables
    coal = solver.IntVar(0, solver.infinity(), 'coal')
    gas  = solver.IntVar(0, solver.infinity(), 'gas')
    nuclear = solver.IntVar(0, solver.infinity(), 'nuclear')

    # Constraints
    solver.Add(coal + gas + nuclear >= 500)
    solver.Add(0.5 * coal - 0.2 * gas + nuclear <= 200)
    solver.Add(coal - gas + 0.4 * nuclear >= 150)

    # Objective: minimize cost
    cost = 20 * coal + 30 * gas + 40 * nuclear
    solver.Minimize(cost)

    status = solver.Solve()

    if status == pywraplp.Solver.OPTIMAL:
        # Round to nearest dollar
        print(int(round(cost.Value())))
    else:
        print('No Best Solution')

if __name__ == '__main__':
    main()

```

## SPEC stdout / error (tail)

Traceback (most recent call last):
  File "/tmp/sbx_m99_8nsy/main.py", line 32, in <module>
    main()
  File "/tmp/sbx_m99_8nsy/main.py", line 27, in main
    print(int(round(cost.Value())))
                    ^^^^^^^^^^
AttributeError: 'SumArray' object has no attribute 'Value'

