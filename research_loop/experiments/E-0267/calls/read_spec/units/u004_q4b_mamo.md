# q4b mamo mamo_complex-168 seed 1 — CHEAP_SILENT_WRONG_SPEC_WRONG
gold 273940.0 | CHEAP answer NBS | SPEC answer None (status re) | THINK right: False

## Problem
SupplyCo is presented with a strategic conundrum to optimize its distribution network. They need to supply their four retail outlets from potential distribution centers. Each center has its own operating cost and supply capacity. Transportation costs from each center to the respective retail outlets also need to be factored in. SupplyCo's objective is to satisfy the demand at each retail outlet at the minimum possible total cost.

Here are the case specifics:

- Number of Potential Distribution Centers: 4
- Number of Retail Outlets: 4

The opening costs for each center are as follows (in dollars):

- Center 1: $151,000
- Center 2: $192,000
- Center 3: $114,000
- Center 4: $171,000

The transportation cost per unit from each distribution center to the outlets (in dollars) is as follows:

- From Center 1: $5 to Outlet 1, $5 to Outlet 2, $2 to Outlet 3, $3 to Outlet 4
- From Center 2: $3 to Outlet 1, $3 to Outlet 2, $5 to Outlet 3, $4 to Outlet 4
- From Center 3: $3 to Outlet 1, $5 to Outlet 2, $2 to Outlet 3, $4 to Outlet 4
- From Center 4: $2 to Outlet 1, $4 to Outlet 2, $5 to Outlet 3, $1 to Outlet 4

The demand at each retail outlet (in units) is:

- Outlet 1: 859 units
- Outlet 2: 713 units
- Outlet 3: 421 units
- Outlet 4: 652 units

The supply capacity of each distribution center (in units) is:

- Center 1: 1547 units
- Center 2: 1656 units
- Center 3: 1274 units
- Center 4: 1882 units

Question:
What is the optimal total cost for SupplyCo to open the distribution centers and transport goods to meet all retail outlets' demands, considering both the opening costs of the centers and the transportation costs for the goods?

## CHEAP code
```python
from ortools.linear_solver import pywraplp

def main():
    # Problem data
    num_centers = 4
    num_outlets = 4

    # Opening costs
    opening_costs = [151000, 192000, 114000, 171000]

    # Transportation costs from each center to outlets
    transport_costs = [
        [5, 5, 2, 3],  # Center 1
        [3, 3, 5, 4],  # Center 2
        [3, 5, 2, 4],  # Center 3
        [2, 4, 5, 1]   # Center 4
    ]

    # Demand at each outlet
    demands = [859, 713, 421, 652]

    # Supply capacities of each center
    supplies = [1547, 1656, 1274, 1882]

    # Create solver
    solver = pywraplp.Solver.CreateSolver('SCIP')
    if not solver:
        print("No Best Solution")
        return

    # Variables
    # x_ij: 1 if center i is opened, 0 otherwise
    # y_ijk: amount shipped from center i to outlet j via center k (but this is not needed here)
    # Instead, we can model it as a transportation problem with a binary variable for opening centers
    # and a continuous variable for shipment from each center to each outlet

    # Binary variables: whether to open a center
    open_vars = [solver.NumVar(0, 1, f'open_{i}') for i in range(num_centers)]

    # Continuous variables: amount shipped from center i to outlet j
    # We'll have a variable for each (i, j) pair
    shipment_vars = []
    for i in range(num_centers):
        for j in range(num_outlets):
            shipment_vars.append(solver.NumVar(0, solver.infinity(), f'ship_{i}_{j}'))

    # Objective function: minimize total cost (opening + transportation)
    objective = solver.Objective()
    for i in range(num_centers):
        objective.SetCoefficient(open_vars[i], opening_costs[i])
    for i in range(num_centers):
        for j in range(num_outlets):
            cost = transport_costs[i][j]
            objective.SetCoefficient(shipment_vars[i * num_outlets + j], cost)

    objective.SetMinimization()

    # Constraints

    # 1. Supply constraint: total shipped from center i <= supply capacity
    for i in range(num_centers):
        supply = supplies[i]
        total_ship = sum(shipment_vars[i * num_outlets + j] for j in range(num_outlets))
        solver.Add(total_ship <= supply)

    # 2. Demand constraint: total shipped to outlet j == demand
    for j in range(num_outlets):
        total_demand = sum(shipment_vars[i * num_outlets + j] for i in range(num_centers))
        solver.Add(total_demand == demands[j])

    # 3. If a center is not opened, no shipments can come from it
    for i in range(num_centers):
        for j in range(num_outlets):
            solver.Add(shipment_vars[i * num_outlets + j] <= open_vars[i] * solver.infinity())

    # Solve
    result_status = solver.Solve()

    if result_status == solver.OPTIMAL:
        total_cost = objective.Value()
        print(f"{total_cost:.2f}")
    else:
        print("No Best Solution")

if __name__ == "__main__":
    main()

```

## SPEC: the formulation it wrote
### Formulation

**Variables and domains:**
- $ x_{ij} $: Binary variable indicating whether distribution center $ i $ is opened (1) or not (0), for $ i = 1, 2, 3, 4 $
- $ y_{ij} $: Continuous variable representing the amount of goods shipped from distribution center $ i $ to retail outlet $ j $, for $ i = 1, 2, 3, 4 $, $ j = 1, 2, 3, 4 $

**Objective and direction:**
- Minimize total cost: 
  $$
  \text{Total Cost} = \sum_{i=1}^4 \text{Opening Cost}_i \cdot x_i + \sum_{i=1}^4 \sum_{j=1}^4 \text{Transportation Cost}_{ij} \cdot y_{ij}
  $$
- Direction: Minimize

**Constraints:**
- **Demand satisfaction:** For each retail outlet $ j $,
  $$
  \sum_{i=1}^4 y_{ij} = \text{Demand}_j
  $$
- **Supply capacity:** For each distribution center $ i $,
  $$
  \sum_{j=1}^4 y_{ij} \leq \text{Capacity}_i \cdot x_i
  $$
- **Non-negativity and integrality:**
  $$
  x_i \in \{0, 1\}, \quad y_{ij} \geq 0
  $$

**Reported value:**
- Optimal total cost (in dollars)



## SPEC code
```python
from ortools.linear_solver import pywraplp

def main():
    # Problem data
    opening_costs = [151000, 192000, 114000, 171000]
    transportation_costs = [
        [5, 5, 2, 3],  # Center 1
        [3, 3, 5, 4],  # Center 2
        [3, 5, 2, 4],  # Center 3
        [2, 4, 5, 1]   # Center 4
    ]
    demands = [859, 713, 421, 652]
    capacities = [1547, 1656, 1274, 1882]

    # Create solver
    solver = pywraplp.Solver.CreateSolver('SCIP')
    if not solver:
        print("No Best Solution")
        return

    # Variables
    num_centers = 4
    num_outlets = 4

    # Binary variables for opening centers
    x = [solver.BoolVar(f'x_{i+1}') for i in range(num_centers)]

    # Continuous variables for shipments
    y = [[solver.NumVar(0, solver.infinity(), f'y_{i+1}_{j+1}') for j in range(num_outlets)] for i in range(num_centers)]

    # Objective function
    objective = solver.Objective()
    for i in range(num_centers):
        objective.SetCoefficient(x[i], opening_costs[i])
    for i in range(num_centers):
        for j in range(num_outlets):
            objective.SetCoefficient(y[i][j], transportation_costs[i][j])
    objective.SetMinimization()

    # Demand constraints
    for j in range(num_outlets):
        demand = demands[j]
        expr = solver.Sum(y[i][j] for i in range(num_centers))
        constraint = solver.Constraint(demand, demand)
        constraint.SetCoefficient(expr, 1)

    # Supply capacity constraints
    for i in range(num_centers):
        capacity = capacities[i]
        expr = solver.Sum(y[i][j] for j in range(num_outlets))
        constraint = solver.Constraint(0, capacity)
        constraint.SetCoefficient(expr, 1)
        # Multiply by x[i] to enforce capacity only if center is opened
        constraint.SetCoefficient(x[i], capacity)

    # Solve
    result_status = solver.Solve()

    # Check if solution is optimal
    if result_status == solver.OPTIMAL:
        total_cost = objective.ObjectiveValue()
        print(f"{total_cost:.2f}")
    else:
        print("No Best Solution")

if __name__ == "__main__":
    main()

```

## SPEC stdout / error (tail)

ges/ortools/linear_solver/pywraplp.py", line 791, in SetCoefficient
    return _pywraplp.Constraint_SetCoefficient(self, var, coeff)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
SystemError: <built-in function Constraint_SetCoefficient> returned NULL without setting an exception

