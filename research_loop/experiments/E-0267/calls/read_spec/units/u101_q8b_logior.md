# q8b logior logior-prob_066 seed 1 — CHEAP_SILENT_WRONG_THINK_RIGHT_SPEC_WRONG
gold 21922.0 | CHEAP answer 199.0 | SPEC answer 15622.0 (status ok) | THINK right: True

## Problem
A regional tobacco distribution company operates three distribution centers located in different zones of a metropolitan area to serve 15 retail outlets. The company needs to optimize its weekly delivery operations to minimize total transportation costs while satisfying regulatory constraints and customer demands.

The three distribution centers have different storage capacities and operational costs. Center A can handle up to 800 units per week with a fixed operating cost of $2,500, Center B can handle up to 600 units per week with a fixed cost of $2,000, and Center C can handle up to 500 units per week with a fixed cost of $1,800. Each retail outlet has specific weekly demand requirements ranging from 45 to 120 units, and due to regulatory compliance, each outlet must receive deliveries from exactly one distribution center to maintain proper tracking and accountability.

The transportation cost varies based on the distance between distribution centers and retail outlets, ranging from $8 to $25 per unit delivered. Additionally, there are regulatory constraints that limit the maximum number of outlets each distribution center can serve - Center A can serve at most 7 outlets, Center B can serve at most 6 outlets, and Center C can serve at most 5 outlets. The company must also ensure that the total demand assigned to each center does not exceed its capacity, and all retail outlets must be served to maintain market coverage.

| Outlet | Demand | Cost from A | Cost from B | Cost from C |
|--------|--------|-------------|-------------|-------------|
| 1      | 85     | $12         | $18         | $22         |
| 2      | 67     | $15         | $11         | $25         |
| 3      | 92     | $20         | $14         | $16         |
| 4      | 78     | $13         | $19         | $23         |
| 5      | 105    | $17         | $12         | $20         |
| 6      | 56     | $25         | $16         | $14         |
| 7      | 120    | $14         | $21         | $18         |
| 8      | 73     | $16         | $13         | $24         |
| 9      | 89     | $19         | $15         | $17         |
| 10     | 95     | $11         | $22         | $19         |
| 11     | 62     | $23         | $17         | $15         |
| 12     | 84     | $18         | $14         | $21         |
| 13     | 76     | $21         | $20         | $13         |
| 14     | 45     | $24         | $25         | $16         |
| 15     | 58     | $22         | $23         | $12         |

## CHEAP code
```python
from ortools.linear_solver import pywraplp

def main():
    # Define the problem
    solver = pywraplp.Solver.CreateSolver('SCIP')

    # Define variables
    num_outlets = 15
    num_centers = 3
    outlets = list(range(num_outlets))
    centers = list(range(num_centers))

    # Create variables: x[i][j] = 1 if outlet i is assigned to center j, else 0
    x = {}
    for i in outlets:
        for j in centers:
            x[(i, j)] = solver.IntVar(0, 1, f'x_{i}_{j}')

    # Create variables: y[j] = total demand assigned to center j
    y = {}
    for j in centers:
        y[j] = solver.IntVar(0, 10000, f'y_{j}')

    # Create variables: z[j] = 1 if center j is used, else 0
    z = {}
    for j in centers:
        z[j] = solver.IntVar(0, 1, f'z_{j}')

    # Objective function: minimize total cost (fixed + transportation)
    objective = solver.Objective()
    objective.SetMinimization()

    # Fixed operating costs
    fixed_costs = [2500, 2000, 1800]
    for j in centers:
        objective.SetCoefficient(z[j], fixed_costs[j])

    # Transportation costs
    transportation_costs = [
        [12, 18, 22],  # Outlet 1
        [15, 11, 25],  # Outlet 2
        [20, 14, 16],  # Outlet 3
        [13, 19, 23],  # Outlet 4
        [17, 12, 20],  # Outlet 5
        [25, 16, 14],  # Outlet 6
        [14, 21, 18],  # Outlet 7
        [16, 13, 24],  # Outlet 8
        [19, 15, 17],  # Outlet 9
        [11, 22, 19],  # Outlet 10
        [23, 17, 15],  # Outlet 11
        [18, 14, 21],  # Outlet 12
        [21, 20, 13],  # Outlet 13
        [24, 25, 16],  # Outlet 14
        [22, 23, 12]   # Outlet 15
    ]

    for i in outlets:
        for j in centers:
            objective.SetCoefficient(x[(i, j)], transportation_costs[i][j] * outlets_demand[i])

    # Constraints
    # Each outlet must be assigned to exactly one center
    for i in outlets:
        constraint = solver.Constraint(1, 1)
        for j in centers:
            constraint.SetCoefficient(x[(i, j)], 1)

    # Total demand assigned to a center cannot exceed its capacity
    capacities = [800, 600, 500]
    for j in centers:
        constraint = solver.Constraint(0, capacities[j])
        for i in outlets:
            constraint.SetCoefficient(x[(i, j)], outlets_demand[i])

    # Total number of outlets assigned to a center cannot exceed its limit
    outlet_limits = [7, 6, 5]
    for j in centers:
        constraint = solver.Constraint(0, outlet_limits[j])
        for i in outlets:
            constraint.SetCoefficient(x[(i, j)], 1)

    # Ensure that if a center is used, it must be assigned at least one outlet
    for j in centers:
        constraint = solver.Constraint(0, 10000)
        for i in outlets:
            constraint.SetCoefficient(x[(i, j)], 1)
        constraint.SetCoefficient(z[j], -1)

    # Solve the problem
    result_status = solver.Solve()

    # Check if a solution exists
    if result_status != pywraplp.Solver.OPTIMAL:
        print("No Best Solution")
        return

    # Calculate the total cost
    total_cost = 0
    for j in centers:
        total_cost += fixed_costs[j] * z[j].solution_value()
    for i in outlets:
        for j in centers:
            total_cost += transportation_costs[i][j] * x[(i, j)].solution_value()

    print(f"{total_cost:.2f}")

if __name__ == '__main__':
    # Define outlet demands
    outlets_demand = [85, 67, 92, 78, 105, 56, 120, 73, 89, 95, 62, 84, 76, 45, 58]
    main()

```

## SPEC: the formulation it wrote
### Problem Formulation

**Variables and Domains:**  
- $ x_{ij} $: Binary variable indicating whether outlet $ j $ is assigned to distribution center $ i $, $ i \in \{A, B, C\}, j \in \{1, 2, ..., 15\} $, $ x_{ij} \in \{0, 1\} $  
- $ y_i $: Binary variable indicating whether distribution center $ i $ is used, $ y_i \in \{0, 1\} $  
- $ d_j $: Demand of outlet $ j $, $ d_j \in \{45, 56, 62, 67, 73, 76, 78, 84, 85, 89, 92, 95, 105, 120\} $  
- $ c_{ij} $: Transportation cost per unit from distribution center $ i $ to outlet $ j $, $ c_{ij} \in [8, 25] $  
- $ f_i $: Fixed operating cost of distribution center $ i $, $ f_A = 2500, f_B = 2000, f_C = 1800 $  
- $ \text{Capacity}_i $: Maximum capacity of distribution center $ i $, $ \text{Capacity}_A = 800, \text{Capacity}_B = 600, \text{Capacity}_C = 500 $  
- $ \text{MaxOutlets}_i $: Maximum number of outlets distribution center $ i $ can serve, $ \text{MaxOutlets}_A = 7, \text{MaxOutlets}_B = 6, \text{MaxOutlets}_C = 5 $  

**Objective and Direction:**  
Minimize total cost:  
$$
\min \sum_{i \in \{A, B, C\}} \left( f_i y_i + \sum_{j=1}^{15} c_{ij} d_j x_{ij} \right)
$$

**Constraints:**  
1. Each outlet must be assigned to exactly one distribution center:  
$$
\sum_{i \in \{A, B, C\}} x_{ij} = 1 \quad \forall j \in \{1, 2, ..., 15\}
$$  
2. Each distribution center can only serve a maximum number of outlets:  
$$
\sum_{j=1}^{15} x_{ij} \leq \text{MaxOutlets}_i \quad \forall i \in \{A, B, C\}
$$  
3. Total demand assigned to each distribution center must not exceed its capacity:  
$$
\sum_{j=1}^{15} d_j x_{ij} \leq \text{Capacity}_i \quad \forall i \in \{A, B, C\}
$$  
4. A distribution center can only be used if it serves at least one outlet:  
$$
\sum_{j=1}^{15} x_{ij} \leq \text{MaxOutlets}_i y_i \quad \forall i \in \{A, B, C\}
$$

**Reported Value:**  
- Minimum total transportation and fixed operating costs (in USD).

---



## SPEC code
```python
from ortools.linear_solver import pywraplp

def main():
    # Problem data
    outlets = 15
    centers = ['A', 'B', 'C']
    demands = [85, 67, 92, 78, 105, 56, 120, 73, 89, 95, 62, 84, 76, 45, 58]
    costs = {
        'A': [12, 15, 20, 13, 17, 25, 14, 16, 19, 11, 23, 18, 21, 24, 22],
        'B': [18, 11, 14, 19, 12, 16, 21, 13, 15, 22, 17, 14, 20, 25, 23],
        'C': [22, 25, 16, 23, 20, 14, 18, 24, 17, 19, 15, 21, 13, 16, 12]
    }
    capacities = {'A': 800, 'B': 600, 'C': 500}
    max_outlets = {'A': 7, 'B': 6, 'C': 5}
    fixed_costs = {'A': 2500, 'B': 2000, 'C': 1800}

    # Create solver
    solver = pywraplp.Solver.CreateSolver('SCIP')

    # Decision variables
    x = {}
    y = {}
    for i in centers:
        x[i] = {}
        for j in range(outlets):
            x[i][j] = solver.IntVar(0, 1, f'x_{i}_{j}')
        y[i] = solver.IntVar(0, 1, f'y_{i}')

    # Objective function
    objective = solver.Objective()
    for i in centers:
        objective.SetCoefficient(y[i], fixed_costs[i])
        for j in range(outlets):
            objective.SetCoefficient(x[i][j], costs[i][j] * demands[j])
    objective.SetMinimization()

    # Constraints
    for j in range(outlets):
        constraint = solver.Constraint(1, 1, f'assign_outlet_{j}')
        for i in centers:
            constraint.SetCoefficient(x[i][j], 1)

    for i in centers:
        constraint = solver.Constraint(0, max_outlets[i], f'max_outlets_{i}')
        for j in range(outlets):
            constraint.SetCoefficient(x[i][j], 1)
        constraint.SetCoefficient(y[i], max_outlets[i])

    for i in centers:
        constraint = solver.Constraint(0, capacities[i], f'capacity_{i}')
        for j in range(outlets):
            constraint.SetCoefficient(x[i][j], demands[j])
        constraint.SetCoefficient(y[i], capacities[i])

    # Solve
    status = solver.Solve()

    if status != pywraplp.Solver.OPTIMAL:
        print("No Best Solution")
        return

    # Print total cost
    print(f"{objective.Value():.2f}")

if __name__ == '__main__':
    main()

```

## SPEC stdout / error (tail)
15622.00


