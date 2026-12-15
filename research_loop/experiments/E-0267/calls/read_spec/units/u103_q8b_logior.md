# q8b logior logior-prob_079 seed 1 — CHEAP_RIGHT_SPEC_WRONG
gold 545000.0 | CHEAP answer 545000.0 | SPEC answer None (status re) | THINK right: False

## Problem
A specialty coffee roasting company has received shipments of two premium green coffee beans: Ethiopia Yirgacheffe (8,000 kg) and Colombia Supremo (12,000 kg). The company needs to allocate these beans to two different product lines to maximize its weekly profit:
1.  **Single-Origin Bags (SO):** High-end bags of whole beans sold to specialty cafes.
2.  **House Blend (HB):** A signature blend sold ground to retail partners.

**Economic & Quality Data:**
The profitability of each product line depends on the cost of the beans and the processing involved. Furthermore, each product line must meet a minimum average quality standard, measured by the coffee's "cupping score" (a 0-100 scale).

| Bean Origin | Available (kg) | Cupping Score |
|:-----------:|:--------------:|:-------------:|
| Ethiopia    | 8,000          | 92            |
| Colombia    | 12,000         | 87            |

| Product Line      | Revenue per kg | Processing Cost per kg | Minimum Avg. Cupping Score |
|:------------------|:--------------:|:----------------------:|:--------------------------:|
| Single-Origin (SO)| $40.00         | $5.00                  | 90                         |
| House Blend (HB)  | $28.00         | $8.50                  | 88                         |

**Operational Constraints:**
- The company's primary roaster, used for the House Blend, has a maximum weekly processing capacity of 10,000 kg.
- Due to a contract with a key client, the company must produce at least 2,000 kg of Single-Origin bags per week.

The goal is to determine the optimal quantity (in kg) of each type of green bean to allocate to each product line to maximize total weekly profit, while respecting all inventory, quality, and operational constraints.

## CHEAP code
```python
from ortools.linear_solver import pywraplp

def main():
    # Create the solver
    solver = pywraplp.Solver.CreateSolver('SCIP')

    # Define decision variables
    # x1: kg of Ethiopia beans to SO
    # x2: kg of Colombia beans to SO
    # y1: kg of Ethiopia beans to HB
    # y2: kg of Colombia beans to HB

    x1 = solver.NumVar(0, 8000, 'x1')
    x2 = solver.NumVar(0, 12000, 'x2')
    y1 = solver.NumVar(0, 8000, 'y1')
    y2 = solver.NumVar(0, 12000, 'y2')

    # Objective function: Maximize total profit
    # Profit per kg for SO: (Revenue - Processing cost) = $40 - $5 = $35
    # Profit per kg for HB: (Revenue - Processing cost) = $28 - $8.50 = $19.50

    profit_SO = 35
    profit_HB = 19.50

    objective = solver.Objective()
    objective.SetCoefficient(x1, profit_SO)
    objective.SetCoefficient(x2, profit_SO)
    objective.SetCoefficient(y1, profit_HB)
    objective.SetCoefficient(y2, profit_HB)
    objective.SetMaximization()

    # Constraints

    # Constraint 1: Total Ethiopia beans used cannot exceed 8,000 kg
    constraint1 = solver.Constraint(0, 8000, 'Constraint1')
    constraint1.SetCoefficient(x1, 1)
    constraint1.SetCoefficient(y1, 1)

    # Constraint 2: Total Colombia beans used cannot exceed 12,000 kg
    constraint2 = solver.Constraint(0, 12000, 'Constraint2')
    constraint2.SetCoefficient(x2, 1)
    constraint2.SetCoefficient(y2, 1)

    # Constraint 3: Minimum cupping score for SO (90)
    # Cupping score for SO: (92*x1 + 87*x2) / (x1 + x2) >= 90
    # => 92x1 + 87x2 >= 90(x1 + x2)
    # => 92x1 + 87x2 >= 90x1 + 90x2
    # => 2x1 - 3x2 >= 0
    constraint3 = solver.Constraint(0, solver.Infinity(), 'Constraint3')
    constraint3.SetCoefficient(x1, 2)
    constraint3.SetCoefficient(x2, -3)

    # Constraint 4: Minimum cupping score for HB (88)
    # Cupping score for HB: (92y1 + 87y2) / (y1 + y2) >= 88
    # => 92y1 + 87y2 >= 88(y1 + y2)
    # => 92y1 + 87y2 >= 88y1 + 88y2
    # => 4y1 - y2 >= 0
    constraint4 = solver.Constraint(0, solver.Infinity(), 'Constraint4')
    constraint4.SetCoefficient(y1, 4)
    constraint4.SetCoefficient(y2, -1)

    # Constraint 5: Total HB processing capacity is 10,000 kg
    constraint5 = solver.Constraint(0, 10000, 'Constraint5')
    constraint5.SetCoefficient(y1, 1)
    constraint5.SetCoefficient(y2, 1)

    # Constraint 6: At least 2,000 kg of SO must be produced
    constraint6 = solver.Constraint(2000, solver.Infinity(), 'Constraint6')
    constraint6.SetCoefficient(x1, 1)
    constraint6.SetCoefficient(x2, 1)

    # Solve the problem
    status = solver.Solve()

    if status != pywraplp.Solver.OPTIMAL:
        print("No Best Solution")
        return

    # Calculate total profit
    total_profit = objective.Value()
    print(total_profit)

if __name__ == '__main__':
    main()

```

## SPEC: the formulation it wrote
### Problem Formulation

**Variables and domains:**
- $ x_{\text{SO\_Ethiopia}} $: kg of Ethiopia beans allocated to Single-Origin
- $ x_{\text{SO\_Colombia}} $: kg of Colombia beans allocated to Single-Origin
- $ x_{\text{HB\_Ethiopia}} $: kg of Ethiopia beans allocated to House Blend
- $ x_{\text{HB\_Colombia}} $: kg of Colombia beans allocated to House Blend

**Objective and direction:**
- Maximize total weekly profit:
  $$
  \text{Profit} = (40 - 5)(x_{\text{SO\_Ethiopia}} + x_{\text{SO\_Colombia}}) + (28 - 8.5)(x_{\text{HB\_Ethiopia}} + x_{\text{HB\_Colombia}})
  $$

**Constraints:**
1. **Bean availability constraints:**
   - $ x_{\text{SO\_Ethiopia}} + x_{\text{HB\_Ethiopia}} \leq 8000 $ (Ethiopia bean limit)
   - $ x_{\text{SO\_Colombia}} + x_{\text{HB\_Colombia}} \leq 12000 $ (Colombia bean limit)

2. **Quality constraints:**
   - For Single-Origin:
     $$
     \frac{92x_{\text{SO\_Ethiopia}} + 87x_{\text{SO\_Colombia}}}{x_{\text{SO\_Ethiopia}} + x_{\text{SO\_Colombia}}} \geq 90
     $$
   - For House Blend:
     $$
     \frac{92x_{\text{HB\_Ethiopia}} + 87x_{\text{HB\_Colombia}}}{x_{\text{HB\_Ethiopia}} + x_{\text{HB\_Colombia}}} \geq 88
     $$

3. **Processing capacity constraint for House Blend:**
   - $ x_{\text{HB\_Ethiopia}} + x_{\text{HB\_Colombia}} \leq 10000 $

4. **Minimum production constraint for Single-Origin:**
   - $ x_{\text{SO\_Ethiopia}} + x_{\text{SO\_Colombia}} \geq 2000 $

**Reported value:**
- Total weekly profit (in dollars)

---



## SPEC code
```python
from ortools.linear_solver import pywraplp

def main():
    # Create the solver
    solver = pywraplp.Solver.CreateSolver('SCIP')

    # Define variables
    x_SO_Ethiopia = solver.NumVar(0, 8000, 'x_SO_Ethiopia')
    x_SO_Colombia = solver.NumVar(0, 12000, 'x_SO_Colombia')
    x_HB_Ethiopia = solver.NumVar(0, 8000, 'x_HB_Ethiopia')
    x_HB_Colombia = solver.NumVar(0, 12000, 'x_HB_Colombia')

    # Objective function: Maximize profit
    profit_SO = (40 - 5) * (x_SO_Ethiopia + x_SO_Colombia)
    profit_HB = (28 - 8.5) * (x_HB_Ethiopia + x_HB_Colombia)
    objective = profit_SO + profit_HB
    solver.Maximize(objective)

    # Constraints
    # Bean availability
    solver.Add(x_SO_Ethiopia + x_HB_Ethiopia <= 8000)
    solver.Add(x_SO_Colombia + x_HB_Colombia <= 12000)

    # Quality constraints
    # Single-Origin: (92x_SO_Ethiopia + 87x_SO_Colombia) / (x_SO_Ethiopia + x_SO_Colombia) >= 90
    numerator_SO = 92 * x_SO_Ethiopia + 87 * x_SO_Colombia
    denominator_SO = x_SO_Ethiopia + x_SO_Colombia
    solver.Add(numerator_SO - 90 * denominator_SO >= 0)

    # House Blend: (92x_HB_Ethiopia + 87x_HB_Colombia) / (x_HB_Ethiopia + x_HB_Colombia) >= 88
    numerator_HB = 92 * x_HB_Ethiopia + 87 * x_HB_Colombia
    denominator_HB = x_HB_Ethiopia + x_HB_Colombia
    solver.Add(numerator_HB - 88 * denominator_HB >= 0)

    # Processing capacity for House Blend
    solver.Add(x_HB_Ethiopia + x_HB_Colombia <= 10000)

    # Minimum production for Single-Origin
    solver.Add(x_SO_Ethiopia + x_SO_Colombia >= 2000)

    # Solve the problem
    status = solver.Solve()

    if status != pywraplp.Solver.OPTIMAL:
        print("No Best Solution")
    else:
        print(f"{objective.Value():.2f}")

if __name__ == '__main__':
    main()

```

## SPEC stdout / error (tail)

Traceback (most recent call last):
  File "/tmp/sbx_u4ixdx5u/main.py", line 50, in <module>
    main()
  File "/tmp/sbx_u4ixdx5u/main.py", line 47, in main
    print(f"{objective.Value():.2f}")
             ^^^^^^^^^^^^^^^
AttributeError: 'SumArray' object has no attribute 'Value'

