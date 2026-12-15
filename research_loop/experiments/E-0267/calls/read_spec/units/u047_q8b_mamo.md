# q8b mamo mamo_complex-151 seed 1 — CHEAP_SILENT_WRONG_THINK_RIGHT_SPEC_WRONG
gold 490293.0 | CHEAP answer 6812.0 | SPEC answer 6812.0 (status ok) | THINK right: True

## Problem
GlobalSupply Inc. is at a strategic crossroads, looking to streamline its operations by identifying the most cost-effective way to distribute its products to six retail stores from a pool of five potential distribution centers. Each distribution center has not only a unique opening cost but also a specific supply capacity, which limits the amount of product it can dispatch. Moreover, the transport cost for shipping a unit of product from these centers to the retail stores varies, adding another layer of complexity to the decision-making process. The ultimate goal for GlobalSupply Inc. is to ensure that the demand at each retail store is met while keeping the total costs—comprising both the opening costs of the distribution centers and the transportation costs of the products—as low as possible.

Given Data:
- Number of Potential Distribution Centers: 5
- Number of Retail Stores Needing Supply: 6

Opening Costs for Each Distribution Center (in dollars):
- Center 1: $151,000
- Center 2: $192,000
- Center 3: $114,000
- Center 4: $171,000
- Center 5: $160,000

Transportation Cost Per Unit from Each Distribution Center to Retail Stores (in dollars):
- From Center 1: $5 to Store 1, $2 to Store 2, $3 to Store 3, $3 to Store 4, $3 to Store 5, $5 to Store 6
- From Center 2: $4 to Store 1, $3 to Store 2, $5 to Store 3, $2 to Store 4, $4 to Store 5, $2 to Store 6
- From Center 3: $4 to Store 1, $5 to Store 2, $1 to Store 3, $4 to Store 4, $2 to Store 5, $5 to Store 6
- From Center 4: $4 to Store 1, $1 to Store 2, $1 to Store 3, $3 to Store 4, $3 to Store 5, $2 to Store 6
- From Center 5: $4 to Store 1, $4 to Store 2, $3 to Store 3, $4 to Store 4, $4 to Store 5, $1 to Store 6

Demand of Each Retail Store (in units):
- Store 1: 530
- Store 2: 884
- Store 3: 420
- Store 4: 566
- Store 5: 673
- Store 6: 787

Supply Capacity of Each Distribution Center (in units):
- Center 1: 1400
- Center 2: 1115
- Center 3: 813
- Center 4: 1041
- Center 5: 1576

Question:
What is the optimal total cost for GlobalSupply Inc. to open the necessary distribution centers and transport goods in order to satisfy the demand of all six retail stores, including both the opening costs of the distribution centers and the transportation costs of supplying the stores?

## CHEAP code
```python
from ortools.linear_solver import pywraplp

def main():
    # Define data
    num_distribution_centers = 5
    num_retail_stores = 6

    # Opening costs for each distribution center (in dollars)
    opening_costs = [151000, 192000, 114000, 171000, 160000]

    # Transportation cost per unit from each distribution center to retail stores (in dollars)
    transportation_costs = [
        [5, 2, 3, 3, 3, 5],  # Center 1
        [4, 3, 5, 2, 4, 2],  # Center 2
        [4, 5, 1, 4, 2, 5],  # Center 3
        [4, 1, 1, 3, 3, 2],  # Center 4
        [4, 4, 3, 4, 4, 1]   # Center 5
    ]

    # Demand of each retail store (in units)
    demand = [530, 884, 420, 566, 673, 787]

    # Supply capacity of each distribution center (in units)
    supply_capacity = [1400, 1115, 813, 1041, 1576]

    # Create the linear solver
    solver = pywraplp.Solver.CreateSolver('SCIP')

    if not solver:
        print("Solver not available.")
        return

    # Decision variables
    # x[i][j]: amount shipped from distribution center i to retail store j
    x = {}
    for i in range(num_distribution_centers):
        for j in range(num_retail_stores):
            x[i, j] = solver.IntVar(0, supply_capacity[i], f'x_{i}_{j}')

    # y[i]: 1 if distribution center i is opened, 0 otherwise
    y = {}
    for i in range(num_distribution_centers):
        y[i] = solver.IntVar(0, 1, f'y_{i}')

    # Objective function: minimize total cost (opening + transportation)
    objective = solver.Objective()
    for i in range(num_distribution_centers):
        objective.SetCoefficient(y[i], opening_costs[i])
        for j in range(num_retail_stores):
            objective.SetCoefficient(x[i, j], transportation_costs[i][j])

    objective.SetMinimization()

    # Constraints
    # 1. Demand must be met for each retail store
    for j in range(num_retail_stores):
        demand_constraint = solver.Constraint(demand[j], demand[j])
        for i in range(num_distribution_centers):
            demand_constraint.SetCoefficient(x[i, j], 1)

    # 2. Supply capacity of each distribution center cannot be exceeded
    for i in range(num_distribution_centers):
        supply_constraint = solver.Constraint(0, supply_capacity[i])
        for j in range(num_retail_stores):
            supply_constraint.SetCoefficient(x[i, j], 1)

    # Solve the problem
    result_status = solver.Solve()

    if result_status != pywraplp.Solver.OPTIMAL:
        print("No Best Solution")
        return

    # Calculate and print the optimal total cost
    total_cost = objective.Value()
    print(f"{total_cost:.2f}")

if __name__ == '__main__':
    main()

```

## SPEC: the formulation it wrote
### Formulation

**Variables and domains:**
- $ x_{ij} $: Amount of product shipped from Distribution Center $ i $ to Retail Store $ j $, where $ i \in \{1, 2, 3, 4, 5\} $, $ j \in \{1, 2, 3, 4, 5, 6\} $, and $ x_{ij} \geq 0 $.
- $ y_i $: Binary variable indicating whether Distribution Center $ i $ is opened (1) or not (0), where $ i \in \{1, 2, 3, 4, 5\} $, and $ y_i \in \{0, 1\} $.

**Objective and direction:**
- Minimize total cost:  
  $$
  \text{Minimize} \sum_{i=1}^{5} \text{OpeningCost}_i \cdot y_i + \sum_{i=1}^{5} \sum_{j=1}^{6} \text{TransportCost}_{ij} \cdot x_{ij}
  $$

**Constraints:**
1. **Demand satisfaction:**  
   $$
   \sum_{i=1}^{5} x_{ij} = \text{Demand}_j \quad \text{for each } j \in \{1, 2, 3, 4, 5, 6\}
   $$
2. **Supply capacity:**  
   $$
   \sum_{j=1}^{6} x_{ij} \leq \text{Capacity}_i \cdot y_i \quad \text{for each } i \in \{1, 2, 3, 4, 5\}
   $$
3. **Binary constraint for distribution centers:**  
   $$
   y_i \in \{0, 1\} \quad \text{for each } i \in \{1, 2, 3, 4, 5\}
   $$

**Reported value:**
- The optimal total cost, which includes both the opening costs of the distribution centers and the transportation costs to meet the demand of all six retail stores.

---



## SPEC code
```python
from ortools.linear_solver import pywraplp

def main():
    # Data
    opening_costs = [151000, 192000, 114000, 171000, 160000]
    transport_costs = [
        [5, 2, 3, 3, 3, 5],  # Center 1
        [4, 3, 5, 2, 4, 2],  # Center 2
        [4, 5, 1, 4, 2, 5],  # Center 3
        [4, 1, 1, 3, 3, 2],  # Center 4
        [4, 4, 3, 4, 4, 1],  # Center 5
    ]
    demand = [530, 884, 420, 566, 673, 787]
    capacities = [1400, 1115, 813, 1041, 1576]

    # Initialize solver
    solver = pywraplp.Solver.CreateSolver('SCIP')

    # Number of distribution centers and retail stores
    num_centers = len(opening_costs)
    num_stores = len(demand)

    # Variables
    x = {}
    y = {}

    # x[i][j] = amount shipped from center i to store j
    for i in range(num_centers):
        for j in range(num_stores):
            x[(i, j)] = solver.NumVar(0, solver.infinity(), f'x_{i}_{j}')

    # y[i] = 1 if center i is opened, 0 otherwise
    for i in range(num_centers):
        y[i] = solver.IntVar(0, 1, f'y_{i}')

    # Objective function: minimize total cost
    objective = solver.Objective()
    objective.SetMinimization()

    # Add opening costs
    for i in range(num_centers):
        objective.SetCoefficient(y[i], opening_costs[i])

    # Add transportation costs
    for i in range(num_centers):
        for j in range(num_stores):
            objective.SetCoefficient(x[(i, j)], transport_costs[i][j])

    # Constraints: demand must be met for each store
    for j in range(num_stores):
        constraint = solver.Constraint(demand[j], demand[j])
        for i in range(num_centers):
            constraint.SetCoefficient(x[(i, j)], 1)

    # Constraints: supply from each center cannot exceed its capacity if opened
    for i in range(num_centers):
        constraint = solver.Constraint(0, capacities[i])
        for j in range(num_stores):
            constraint.SetCoefficient(x[(i, j)], 1)
        constraint.SetCoefficient(y[i], -capacities[i])

    # Solve
    status = solver.Solve()

    if status != pywraplp.Solver.OPTIMAL:
        print("No Best Solution")
    else:
        total_cost = objective.Value()
        print(f"{total_cost:.2f}")

if __name__ == '__main__':
    main()

```

## SPEC stdout / error (tail)
6812.00


